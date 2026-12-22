#!/usr/bin/env python3
# A prova dos três JSON das únicas. Só lê (os JSON daqui e as tabelas do motor, por import).
# uso: python3 confere.py [resumo|nomes|chaves|palavras|efeitos|cobre|funcoes|graus|motor|lingua]
import json,re,sys,os,unicodedata,difflib,collections,ast,glob
D=os.path.dirname(os.path.abspath(__file__)); M='/home/user/ferir/motor10'
sys.dont_write_bytecode=True
sys.path.insert(0,M)
def ab(n): return json.load(open(os.path.join(D,n+'.json'),encoding='utf-8'))
def lista(d):
    if isinstance(d,list): return d
    return d.get('pares') or d.get('unicas') or [x for v in d.values() if isinstance(v,list) for x in v]
C,A,X=ab('comuns'),ab('altas'),ab('cruzadas')
CO,AL,PA=lista(C),lista(A),lista(X)
TUDO=[('comuns',o) for o in CO]+[('altas',o) for o in AL]+[('cruzadas',o) for o in PA]
def sa(s): return ''.join(c for c in unicodedata.normalize('NFD',str(s).lower()) if unicodedata.category(c)!='Mn')
ART={'o','a','os','as','de','do','da','dos','das','e','no','na','em','que','um','uma','ao','com','sem','por','para','quem','se','mais'}
def nucleo(n): return [w for w in re.findall(r'[a-z]+',sa(n)) if w not in ART]
ARTES=['o Corte de Brasa','a Lâmina de Vento','o Passo Fantasma','a Dança das Lâminas','o Arco de Aço','o Ciclone','a Estocada Longa','a Lança de Luz','o Gancho','o Varrer da Terra','a Guarda de Ponta','o Muro de Pontas','o Giro do Malho','o Martelo que Volta','o Empurrão','o Trovão do Malho','a Pele de Ferro','o Golpe da Terra','o Tiro Firme','o Tiro que Não Erra','o Tiro Andando','a Chuva de Setas','a Flecha de Brasa','a Flecha que Prende']
import tabelas_classes as TC, tabelas_habilidades as TH
def palavra(o):
    if o.get('palavra'): return [o['palavra']]
    return sorted(set(re.findall(r'`?fazer ([a-z_]+)',sa(o.get('ordem') or ''))))
def palavras_lx(o): return sorted(set(re.findall(r'`fazer ([a-z_]+)',sa(json.dumps(o.get('luta_extra') or '',ensure_ascii=False)))))
def nomes_hab():
    r={}
    for nm in ('HABILIDADES',):
        for k,v in getattr(TH,nm).items(): r[k]=(v.get('nome') if isinstance(v,dict) else (v[0] if isinstance(v,(tuple,list)) else str(v)))
    return r
def nomes_tc():
    r={}
    for nm in ('PROPRIAS','PASSIVAS'):
        t=getattr(TC,nm,{})
        for k,v in t.items(): r[k]=(v.get('nome') if isinstance(v,dict) else (v[0] if isinstance(v,(tuple,list)) else str(v)))
    return r
def chaves():
    c=collections.defaultdict(list)
    for a,o in TUDO: c[o['chave']].append((a,o['classe'],o.get('quando')))
    print('repetidas entre os três:',{k:v for k,v in c.items() if len(v)>1})
    h,t=nomes_hab(),nomes_tc()
    print('na HABILIDADES:',{k:v for k,v in c.items() if k in h})
    print('na PROPRIAS/PASSIVAS:',{k:(v,next(o.get('substitui') for a,o in TUDO if o['chave']==k)) for k,v in c.items() if k in t})
    ruim=[k for k in c if not re.fullmatch(r'[a-z0-9_]+',k)]; print('chave malfeita:',ruim)
def nomes(lim=0.8):
    N=[(o['nome'],a+':'+o['chave']) for a,o in TUDO]+[(n,'ARTE') for n in ARTES]+[(n,'HAB:'+k) for k,n in nomes_hab().items()]
    for z,v in X['remates'].items():
        pass
    vis=set()
    for i,(n,q) in enumerate(N):
        for m,p in N[i+1:]:
            if q.startswith('HAB') and p.startswith('HAB'): continue
            a,b=sa(n),sa(m); na,nb=set(nucleo(n)),set(nucleo(m))
            r=difflib.SequenceMatcher(None,a,b).ratio()
            if a==b or r>=lim or (na and nb and (na==nb)): print(f'{r:.2f}',n,'|',q,' <> ',m,'|',p)
def nucleos():
    c=collections.defaultdict(list)
    for a,o in TUDO:
        if o.get('quando')=='passiva' and a!='cruzadas': continue
        for w in nucleo(o['nome']): c[w].append(o['nome'])
    for w,v in sorted(c.items(),key=lambda x:-len(x[1])):
        if len(v)>2: print(w,len(v),v)
def ordens():
    c=collections.defaultdict(list)
    for a,o in TUDO:
        for w in palavra(o): c[w].append((a[:2],o['chave'],'ordem'))
        for w in palavras_lx(o): c[w].append((a[:2],o['chave'],'lx'))
    velhas=set('roda fecho sanha tranco corte rasteira brado varrida mira voto rito ferro sopro bigorna atar lancar beber usar mover atacar nada folego esperar levantar trocar'.split())
    for w,v in sorted(c.items()):
        if len({x[1] for x in v})>1 or w in velhas: print(w,v,'(VELHA)' if w in velhas else '')
def assin(o,quem='numeros'):
    p=(o.get(quem) or {}).get('plena') or {}
    r=(o.get(quem) or {}).get('recebida') or {}
    fora={'usos','acao','turnos','casas','mana_custa','sem_acao','por','por_dia','dias','blocos','durabilidade','pv','paga_em_cansaco','pessoas','alvos','ate','por_noite','por_saida','a_cada_dias','limite','fol','mana'}
    return frozenset(k for k in set(p)|set(r) if k not in fora)
def efeitos():
    c=collections.defaultdict(list)
    for a,o in TUDO:
        for q in ('numeros','luta_numeros'):
            s=assin(o,q)
            if s: c[s].append(f"{a[:2]}:{o['chave']}{'(lx)' if q!='numeros' else ''}")
    for s,v in sorted(c.items(),key=lambda x:-len(x[1])):
        if len(v)>1: print(sorted(s),v)
def motor():
    c=collections.defaultdict(lambda:[0,0,[]])
    for a,o in TUDO:
        for i,q in enumerate(('numeros','luta_numeros')):
            ks=set()
            for g in ('recebida','firmada','plena'): ks|=set(((o.get(q) or {}).get(g) or {}))
            for k in ks: c[k][i]+=1; c[k][2].append(o['chave'])
    print(len(c),'chaves de número')
    so1=[(k,v[2][0]) for k,v in c.items() if v[0]+v[1]==1]
    print('usadas:',' '.join(f"{k}={v[0]+v[1]}" for k,v in sorted(c.items(),key=lambda x:-(x[1][0]+x[1][1])) if v[0]+v[1]>1))
    print('de uma só:',len(so1)); print(' '.join(f'{k}<{b}>' for k,b in sorted(so1,key=lambda x:x[1])))
def graus():
    for a,o in TUDO:
        n=o.get('numeros') or {}
        r,f,p=(n.get(g) for g in ('recebida','firmada','plena'))
        if o.get('quando')=='passiva' and a!='cruzadas': continue
        if not r or not f or not p: print('SEM GRAU',a,o['chave'],[bool(r),bool(f),bool(p)]);continue
        if f==p: print('PLENA=FIRMADA',a,o['chave'])
        if r==f: print('FIRMADA=RECEBIDA',a,o['chave'])
        for k in ('ordem','preco','limite','faz','narra','como','dominio','nome','raridade'):
            if not o.get(k): print('FALTA',k,a,o['chave'])
def funcoes():
    defs={}
    for f in glob.glob(M+'/*.py'):
        m=os.path.basename(f)[:-3]
        try: t=ast.parse(open(f,encoding='utf-8').read())
        except Exception as e: print('ERRO',m,e); continue
        s=set()
        for n in ast.walk(t):
            if isinstance(n,(ast.FunctionDef,ast.ClassDef)): s.add(n.name)
            if isinstance(n,ast.Assign):
                for g in n.targets:
                    for y in ast.walk(g):
                        if isinstance(y,ast.Name): s.add(y.id)
            if isinstance(n,ast.alias): s.add(n.asname or n.name)
        defs[m]=s
    falta=collections.defaultdict(list)
    def olha(txt,q):
        for m,fn in re.findall(r'\b([a-z_]+[0-9]?)\.([A-Za-z_][A-Za-z_0-9çãéíóúâê]*)',txt):
            if m in defs and fn!='py' and fn not in defs[m]: falta[m+'.'+fn].append(q)
    for a,o in TUDO: olha(json.dumps(o.get('como'),ensure_ascii=False),a[:2]+':'+o['chave'])
    for s in ('gestos','sabores','remates','ligas','vocabulario'): olha(json.dumps(X[s],ensure_ascii=False),'X.'+s)
    for k,v in sorted(falta.items()): print(k,len(v),v[:6])
def cobre():
    cat=TC.catalogo(5); 
    ks=list(cat) if isinstance(cat,dict) else [c if isinstance(c,str) else c.get('chave') or c.get('k') for c in cat]
    tem=collections.defaultdict(list)
    for a,o in TUDO: tem[o['classe']].append(o['chave'])
    pr=collections.Counter(k.split(':')[0] if ':' in k else 'nucleo' for k in ks); print('catálogo',len(ks),dict(pr))
    trios=X['regra_trio']['lista_semente_5']
    def pad(k):
        q=k.split(':')
        if q[0]=='S': return f'S:{q[1]}:*' in tem and f'S:*:{q[2]}' in tem
        if q[0]=='L': return f'L:*:{q[2]}' in tem or 'L:*' in tem
        return False
    falta=[k for k in ks if k not in tem and k not in trios and not pad(k)]
    print('sem única própria:',len(falta),falta[:60])
    print('classes nos JSON fora do catálogo:',[k for k in tem if k not in set(ks)][:60])
    for k,v in trios.items():
        if v[0] not in {o['classe'][2:] for o in PA}: print('trio com base ruim',k,v)
def lingua():
    ruins=re.compile(r'\b(voce|nao|tambem|ate|so|alem|ninguem|alguem|ferao|agua|oleo|pocao|maldicao|forca|cabeca|braco|laco)\b|  |\(\)| ,| \.|\bhá há\b|\b(\w{3,}) \2\b',re.I)
    for a,o in TUDO:
        for k in ('nome','nome_classe','faz','preco','limite','gatilho','narra','luta_extra'):
            v=o.get(k)
            if isinstance(v,str):
                s=re.sub(r'`[^`]*`','',v)
                for m in ruins.finditer(s): print(a[:2],o['chave'],k,repr(s[max(0,m.start()-20):m.end()+20]))
                if '—' in v or '–' in v: print('TRAVESSÃO',o['chave'],k)
        f=o.get('faz') or ''
        if re.search(r'\b[Hh]oje\b|texto de|motor|código|JSON|TETO|unica\.',f+str(o.get('luta_extra') or '')): print('NOTA NO FAZ',a[:2],o['chave'],re.findall(r'.{0,40}(?:[Hh]oje|texto de|motor|código|TETO|unica\.).{0,40}',f+' || '+str(o.get('luta_extra') or ''))[:2])
if __name__=='__main__':
    q=sys.argv[1:] or ['chaves','cobre','graus']
    for x in q: print('=====',x); globals()[x if x!='palavras' else 'ordens']()
