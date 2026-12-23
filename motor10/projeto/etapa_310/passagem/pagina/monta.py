import json, sys
S='/tmp/ferir_obra/ficha/'
t=open(S+'modelo.html',encoding='utf-8').read(); d=json.load(open(S+'dados.json',encoding='utf-8'))
j=json.dumps(d,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
assert t.count('/*DADOS*/null')==1; open(S+'nascer.html','w',encoding='utf-8').write(t.replace('/*DADOS*/null',j)); print(len(t.encode())+len(j.encode()),'bytes')
