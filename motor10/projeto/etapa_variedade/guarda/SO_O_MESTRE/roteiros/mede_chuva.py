import sys,random,json; sys.path.insert(0,'.')
import provas_estados_var as P, batida
TX=P.TX if hasattr(P,'TX') else __import__('tabelas_estados_var'); L=P.L
w=json.loads(sys.argv[1]); TX.JEITO['estrada na água']={(None if k=='nada' else k):v for k,v in w.items()}; n=int(sys.argv[2]); T=[0,0]; Q={}
for s in (1,2,3,4,5,6):
    E,gente,ficha=P._gente_do_mundo(s); r=random.Random(s)
    for i in range(n):
        j=r.randrange(len(gente)-8); q=r.sample(gente[j:j+8],4); b=[batida._monta(d) for d in batida._salteadores(2+(i%3==0),q[0][0],r)]
        S=P._abre_ali(E,[ficha(k) for _,k in q[:2]],b,'estrada na chuva',900+i,1+i%300); L.corre(S); v=P._houve(S); T[0]+=bool(v); T[1]+=1
        for k in v: Q[k]=Q.get(k,0)+1
t=sum(Q.values()); o=sorted(Q.items(),key=lambda x:-x[1]); print(w,f'{100*T[0]/T[1]:.1f}% de {T[1]}',[(k,round(100*v/t)) for k,v in o[:4]],'duas',round(100*(o[0][1]+o[1][1])/t))
