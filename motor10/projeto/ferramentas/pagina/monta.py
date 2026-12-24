"""monta a página "Nascer em Belogar": python3 monta.py PASTA   (PASTA tem o dados.json do extrai.py; o nascer.html sai nela)"""
import json, os, sys
P = sys.argv[1]; aqui = os.path.dirname(os.path.abspath(__file__))
t = open(os.path.join(aqui, 'modelo.html'), encoding='utf-8').read(); d = json.load(open(os.path.join(P, 'dados.json'), encoding='utf-8'))
j = json.dumps(d, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
assert t.count('/*DADOS*/null') == 1; open(os.path.join(P, 'nascer.html'), 'w', encoding='utf-8').write(t.replace('/*DADOS*/null', j)); print(os.path.join(P, 'nascer.html'))
