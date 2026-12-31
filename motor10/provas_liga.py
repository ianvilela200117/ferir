#!/usr/bin/env python3
"""provas_liga.py: toda chamada de um módulo a outro acerta o nome e o número de argumentos (lido do código, sem rodar o jogo). O que está atrás de um `hasattr` na mesma frase ou na de cima não conta."""
import ast,glob,importlib,inspect,sys,os
sys.path.insert(0,os.getcwd()); mods={f[:-3] for f in glob.glob('*.py') if not f.startswith('provas')}
def modde(v):
    if isinstance(v,ast.Call) and v.args and isinstance(v.args[0],ast.Constant) and v.args[0].value in mods and ast.unparse(v.func).split('.')[-1] in('_mod','_m','import_module','__import__','modulo','_modulo'): return v.args[0].value
    if isinstance(v,ast.Name): return None
MAU=[]; N=0
for f in sorted(mods):
    FONTE=open(f+'.py').read(); LN=FONTE.split('\n'); T=ast.parse(FONTE)
    def al(no):
        A={}
        for n in ast.walk(no):
            if isinstance(n,ast.Import):
                for a in n.names:
                    if a.name in mods:A[a.asname or a.name]=a.name
            alvo=n.targets[0] if isinstance(n,ast.Assign) else n.target if isinstance(n,ast.NamedExpr) else None
            if isinstance(alvo,ast.Name) and (m:=modde(n.value)):A[alvo.id]=m
        return A
    top={}
    for n in T.body:
        if isinstance(n,(ast.Import,ast.Assign,ast.Try,ast.If)): top.update(al(n))
        if isinstance(n,ast.FunctionDef):
            for r in ast.walk(n):
                if isinstance(r,ast.Import) and len(r.names)==1 and r.names[0].name in mods and any(isinstance(q,ast.Return) and isinstance(q.value,ast.Name) and q.value.id==(r.names[0].asname or r.names[0].name) for q in n.body): top[n.name+'()']=r.names[0].name
    seen=set()
    fs=[n for n in ast.walk(T) if isinstance(n,ast.FunctionDef)]
    for fn in fs:
        A={**top}; loc=al(fn)
        for n in ast.walk(fn):
            if isinstance(n,ast.Name) and isinstance(n.ctx,ast.Store) and n.id in A and n.id not in loc:A.pop(n.id)
            if isinstance(n,ast.arg) and n.arg in A:A.pop(n.arg)
        A.update(loc)
        for n in ast.walk(fn):
            if isinstance(n,ast.Assign) and isinstance(n.targets[0],ast.Name) and isinstance(n.value,ast.Call) and ast.unparse(n.value) in top:A[n.targets[0].id]=top[ast.unparse(n.value)]
        for n in ast.walk(fn):
            if not(isinstance(n,ast.Call) and isinstance(n.func,ast.Attribute)):continue
            b=n.func.value; m=A.get(b.id) if isinstance(b,ast.Name) else top.get(ast.unparse(b)) if isinstance(b,ast.Call) and not b.args else modde(b)
            if not m or (n.lineno,n.col_offset) in seen:continue
            seen.add((n.lineno,n.col_offset)); N+=1
            try:M=importlib.import_module(m)
            except Exception as e:MAU.append(f'{m}: {e}');continue
            g=getattr(M,n.func.attr,None)
            if g is None:
              if 'hasattr' not in LN[n.lineno-1]+LN[n.lineno-2]:MAU.append(f'{f}.py:{n.lineno} {m}.{n.func.attr} NÃO EXISTE | {ast.unparse(n)[:110]}')
              continue
            if any(isinstance(a,ast.Starred) for a in n.args) or any(k.arg is None for k in n.keywords) or not inspect.isfunction(g):continue
            try:inspect.signature(g).bind(*n.args,**{k.arg:0 for k in n.keywords})
            except TypeError as e:MAU.append(f'{f}.py:{n.lineno} {m}.{n.func.attr}: {e} | {ast.unparse(n)[:110]}')
print(*MAU,sep='\n') if MAU else None
print(f'{N} chamadas entre módulos lidas, {len(MAU)} erradas'); sys.exit(bool(MAU))
