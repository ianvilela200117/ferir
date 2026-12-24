"""ligas.py PASTA_DO_MOTOR: confere, sem rodar nada, se cada chamada a uma função do motor cabe nos argumentos dela e se o nome existe (a junção de duas frentes quebrava assim). Os guardados por hasattr aparecem, e não são defeito."""
import ast,glob,os,sys
D=sys.argv[1]; M={}
for f in glob.glob(D+'/*.py'):
    m=os.path.basename(f)[:-3]; t=ast.parse(open(f,encoding='utf-8').read()); fs={}; nomes=set()
    for n in t.body:
        if isinstance(n,ast.FunctionDef): fs.setdefault(n.name,[]).append(n)
    for n in ast.walk(t):
        if isinstance(n,(ast.FunctionDef,ast.ClassDef)): nomes.add(n.name)
        if isinstance(n,ast.Name) and isinstance(n.ctx,ast.Store): nomes.add(n.id)
        if isinstance(n,(ast.Import,ast.ImportFrom)): nomes|={(a.asname or a.name).split('.')[0] for a in n.names}
        if isinstance(n,ast.Global): nomes|=set(n.names)
    M[m]=(t,fs,nomes)
def ok(fn,c):
    a=fn.args; pos=a.posonlyargs+a.args; 
    if any(isinstance(x,ast.Starred) for x in c.args) or any(k.arg is None for k in c.keywords): return True
    if len(c.args)>len(pos) and not a.vararg: return False
    nomes={x.arg for x in pos+a.kwonlyargs}
    if not a.kwarg and any(k.arg not in nomes for k in c.keywords): return False
    dados={x.arg for x in pos[:len(c.args)]}|{k.arg for k in c.keywords}
    if len(c.args)<=len(pos) and {x.arg for x in pos[:len(c.args)]}&{k.arg for k in c.keywords}: return False
    need=[x.arg for x in pos[:len(pos)-len(a.defaults)]]+[x.arg for x,d in zip(a.kwonlyargs,a.kw_defaults) if d is None]
    return all(x in dados for x in need)
r=0
for m,(t,fs,nomes) in sorted(M.items()):
    al={}
    locais=set()
    for n in ast.walk(t):
        if isinstance(n,ast.Import):
            for a in n.names:
                if a.name in M: al.setdefault(a.asname or a.name,set()).add(a.name)
        if isinstance(n,ast.arg): locais.add(n.arg)
        if isinstance(n,ast.Name) and isinstance(n.ctx,ast.Store): locais.add(n.id)
    dentro={x.name for f in ast.walk(t) if isinstance(f,ast.FunctionDef) for x in ast.walk(f) if isinstance(x,ast.FunctionDef) and x is not f}
    def alvo(e):
        if isinstance(e,ast.Name) and e.id in al and len(al[e.id])==1 and e.id not in locais: return next(iter(al[e.id]))
        if isinstance(e,ast.Call) and isinstance(e.func,ast.Name) and e.func.id=='__import__' and e.args and isinstance(e.args[0],ast.Constant) and e.args[0].value in M: return e.args[0].value
    for n in ast.walk(t):
        if isinstance(n,ast.Attribute) and isinstance(n.ctx,ast.Load):
            x=alvo(n.value)
            if x and n.attr not in M[x][2] and not n.attr.startswith('__'): print(f"NOME  {m}.py:{n.lineno}  {x}.{n.attr}"); r+=1
        if isinstance(n,ast.Call):
            f=None
            if isinstance(n.func,ast.Name) and n.func.id in fs and n.func.id not in locais|dentro: f=fs[n.func.id]; q=m
            elif isinstance(n.func,ast.Attribute):
                x=alvo(n.func.value)
                if x: f=M[x][1].get(n.func.attr); q=x
            if f and not ok(f[-1],n): print(f"CONTA {m}.py:{n.lineno}  {q}.{f[-1].name}: {ast.unparse(n)[:140]}"); r+=1
    for k,v in fs.items():
        if len(v)>1: print('DOBRO',m,k,[x.lineno for x in v]); r+=1
print(r,'achados')
