#!/usr/bin/env python3
"""guia.py — MOTOR 10 (o conserto 4): O GUIA POR BUSCA. A cola curta é o GUIA_MUNDO.md (até 8 KB); os capítulos inteiros moram no GUIA_CAPITULOS.md e saem por busca.

  python3 guia.py                    a lista dos capítulos
  python3 guia.py PALAVRA [OUTRA]    o capítulo cujo TÍTULO tem a palavra, inteiro; se nenhum título tem, as linhas de qualquer capítulo que têm todas as palavras
  python3 guia.py linhas PALAVRA     só as linhas (de qualquer capítulo) que têm a palavra
"""
import os, sys, unicodedata
AQUI = os.path.dirname(os.path.abspath(__file__))


def _chao(x): return ''.join(c for c in unicodedata.normalize('NFD', x.lower()) if unicodedata.category(c) != 'Mn')      # sem acento e sem maiúscula: "criacao" acha "A criação"


def capitulos():
    arq = os.path.join(AQUI, 'GUIA_CAPITULOS.md')
    try: txt = open(arq, encoding='utf-8').read()
    except OSError: sys.exit('não achei o GUIA_CAPITULOS.md ao lado do guia.py.')
    out = []; titulo = None; corpo = []
    for l in txt.splitlines():
        if l.startswith('## '):
            if titulo: out.append((titulo, corpo))
            titulo, corpo = l[3:].strip(), []
        elif titulo is not None: corpo.append(l)
    if titulo: out.append((titulo, corpo))
    return out


def busca(palavras, so_linhas=False):
    C = capitulos(); ws = [_chao(w) for w in palavras]
    if not so_linhas:
        tit = [(t, c) for t, c in C if all(w in _chao(t) for w in ws)]
        if tit: return '\n\n'.join(f'## {t}\n' + '\n'.join(c).strip() for t, c in tit)
    L = []
    for t, c in C:
        achou = [l for l in c if l.strip() and all(w in _chao(l) for w in ws)]
        if achou: L.append(f'## {t}\n' + '\n'.join(achou))
    return '\n\n'.join(L) or f'nada no guia com "{" ".join(palavras)}". Os capítulos:\n' + '\n'.join('- ' + t for t, _ in C)


if __name__ == '__main__':
    a = sys.argv[1:]
    if not a: print('OS CAPÍTULOS DO GUIA (`python3 guia.py PALAVRA`):\n' + '\n'.join(f'- {t} ({sum(len(x.encode()) for x in c) // 1000 + 1} KB)' for t, c in capitulos()))
    elif a[0] == 'linhas' and len(a) > 1: print(busca(a[1:], so_linhas=True))
    else: print(busca(a))
