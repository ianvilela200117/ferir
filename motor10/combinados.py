#!/usr/bin/env python3
"""combinados.py — MOTOR 10 (o conserto 1): OS COMBINADOS VIVOS e OS PRAZOS DOS PRÓXIMOS 7 DIAS.

COMBINADO é o que ficou dito e ainda vale: um favor devido, uma promessa, uma recusa, uma nota do Mestre. Entra por comando do Mestre e sai em TODO RETOMAR
até o JOGADOR mandar tirar. Mora em `combinados.json`, no save (um arquivo à parte: nenhum `fecha` o apaga).

  python3 combinados.py ver                               os combinados vivos e os prazos dos próximos 7 dias
  python3 combinados.py novo TIPO "texto" [ate DIA]       TIPO: favor · promessa · recusa · nota. Com `ate DIA`, o combinado entra também nos prazos
  python3 combinados.py sai N "o que o jogador disse"     só quando o JOGADOR mandar: o combinado N sai da lista (fica guardado, com o motivo)
  python3 combinados.py todos                             os que já saíram também

PRAZO é todo dia marcado que toca o personagem: o pedido da caixa, a encomenda aceita, a missão tomada, a promessa, o fiado, o duelo marcado e o combinado com dia.
O `turno.py fecha` RECUSA se um prazo do personagem vence em até 3 dias (VENCE_EM) sem ter virado pergunta ao jogador: a pergunta traz a chave entre colchetes
("[cx0031] ...", "[h468] ...", "[c3] ..."). Respondida a pergunta, o prazo está visto e não trava mais. A missão do quadro que ninguém tomou só aparece na lista.
"""
import json, os, sys
import estado

TIPOS = ('favor', 'promessa', 'recusa', 'nota')
DIAS = 7            # a janela da lista de prazos
VENCE_EM = 3        # o prazo que vence em até tantos dias tem de ser pergunta aberta (uma mensagem do Mestre anda no máximo 3 dias: GUIA, "A CENA E O MUNDO")


def _arq(): return os.path.join(estado.pasta(), 'combinados.json')
def le():
    if not os.path.exists(_arq()): return dict(seq=0, L=[], vistos={})
    try: d = json.load(open(_arq(), encoding='utf-8'))
    except (ValueError, OSError) as x: sys.exit(f'o arquivo combinados.json do save não abre ({x}). Rode `python3 confere.py` para conferir o save. Nada mudou.')
    d.setdefault('seq', 0); d.setdefault('L', []); d.setdefault('vistos', {}); return d
def grava(d):
    tmp = _arq() + '.tmp'; json.dump(d, open(tmp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1); os.replace(tmp, _arq())


def vivos(d=None): return [c for c in (d or le())['L'] if not c.get('fim')]
def _diz(c): return f"{c['n']}. ({c['tipo']}, Dia {c['dia']}) {c['texto']}" + (f" · até o Dia {c['ate']}" if c.get('ate') else '')
def linhas(d=None):
    """as linhas do RETOMAR: todos os vivos, sem corte"""
    return [_diz(c) for c in vivos(d)] or ['(nenhum combinado vivo)']


def novo(E, tipo, texto, ate=None):
    if tipo not in TIPOS: sys.exit(f'o tipo "{tipo}" não existe: vale {", ".join(TIPOS)}. Nada mudou.')
    if not texto.strip(): sys.exit('diga o combinado, entre aspas. Nada mudou.')
    hoje = E['relogio']['dia']
    if ate is not None and ate < hoje: sys.exit(f'o Dia {ate} já passou (hoje é o Dia {hoje}). Nada mudou.')
    d = le(); d['seq'] += 1; c = dict(n=d['seq'], tipo=tipo, texto=texto.strip(), dia=hoje, fim=None)
    if ate is not None: c['ate'] = ate
    d['L'].append(c); grava(d); return f"combinado {c['n']} guardado: sai em todo RETOMAR até o jogador mandar tirar. " + _diz(c)


def sai(E, n, porque):
    if not porque.strip(): sys.exit('o combinado só sai quando o JOGADOR mandar: diga, entre aspas, o que ele disse. Nada mudou.')
    d = le(); c = next((c for c in d['L'] if c['n'] == n and not c.get('fim')), None)
    if not c: sys.exit(f'não há o combinado {n} vivo (' + (f"os vivos: {', '.join(str(c['n']) for c in vivos(d))}" if vivos(d) else 'não há nenhum') + '). Nada mudou.')
    c['fim'] = dict(dia=E['relogio']['dia'], porque=porque.strip()); grava(d); return f"combinado {n} saiu da lista (o jogador: {porque.strip()}). Fica guardado no combinados.json."


# ---------- os prazos ----------
def prazos(E, dias=DIAS):
    """todo dia marcado que toca o personagem, de hoje a hoje + dias: [dict(dia, chave, texto, meu)]. `meu`: é do personagem (trava o fecha); o do quadro, não"""
    hoje = E['relogio']['dia']; pid = estado.eu(E); W = E.get('mundo') or {}; L = []
    def nome(k): return (E['gente'].get(k) or {}).get('nome', k)
    def poe(dia, chave, texto, meu=True):
        if isinstance(dia, int) and hoje <= dia <= hoje + dias: L.append(dict(dia=dia, chave=chave, texto=texto, meu=meu))
    p = E['gente'].get(pid) if pid else None
    if not p or p.get('estado') != 'vivo': return []
    for xid, x in (W.get('caixa') or {}).items():
        if isinstance(x, dict) and x.get('fim') is None:
            poe(x.get('prazo'), xid, f"pedido de {nome(x.get('de'))}: {x.get('pede')} (calar vale \"{(x.get('opcoes') or {}).get(x.get('padrao'), x.get('padrao'))}\")")
    m = p.get('marca') or {}
    for e in ((m.get('encomendas') or {}).get('L') or []) if isinstance(m.get('encomendas'), dict) else []:
        if isinstance(e, dict) and e.get('fase') == 'aberta': poe(e.get('ate'), e.get('id'), f"entregar a encomenda de {nome(e.get('de'))}")
    for mid, mi in (W.get('missoes') or {}).items():
        if not isinstance(mi, dict): continue
        if mi.get('quem') == pid and mi.get('estado') in ('aberta', 'tomada', 'aceita'): poe(mi.get('prazo'), mid, f"a missão que você tomou ({mi.get('nome_alvo') or mi.get('tipo')}, paga {mi.get('paga')})")
        elif mi.get('estado') == 'aberta' and not mi.get('quem') and mi.get('onde') == p.get('lugar'): poe(mi.get('prazo'), mid, f"missão no quadro daqui, sem dono ({mi.get('nome_alvo') or mi.get('tipo')}, paga {mi.get('paga')})", meu=False)
    for k, r in (W.get('oculto') or {}).items():
        if not isinstance(r, dict) or not isinstance(r.get('ate'), int): continue
        if k.startswith('promessa/') and r.get('k') != 'conserto': poe(r['ate'], 'p-' + k.split('/', 1)[1], f"a promessa que você fez a {nome(k.split('/', 1)[1])}")
        elif k.startswith('alma/fiado/'): poe(r['ate'], 'f-' + k.rsplit('/', 1)[1], f"você deve {r.get('n')} de prata a {nome(k.rsplit('/', 1)[1])}")
    du = m.get('duelo_marcado')
    if isinstance(du, dict): poe(du.get('ate'), 'duelo', f"o duelo marcado com {nome(du.get('com'))}")
    for c in vivos():
        if c.get('ate'): poe(c['ate'], f"c{c['n']}", f"combinado ({c['tipo']}): {c['texto']}")
    vistos = set()
    return sorted([x for x in L if not (x['chave'] in vistos or vistos.add(x['chave']))], key=lambda x: (x['dia'], str(x['chave'])))


def _bate(q, chave): return f'[{chave}]' in q.get('texto', '') or q.get('caixa') == chave
def _na_pergunta(t, chave): return any(_bate(q, chave) for q in t.get('perguntas') or [])
def _respondeu(t, chave): return any(_bate(r, chave) for r in t.get('respondidas') or [])      # respondida NESTE turno: o jogador já decidiu
def _visto(d, x): return d['vistos'].get(str(x['chave'])) == x['dia']      # o jogador já respondeu a pergunta DESTE prazo (se o dia mudou, é prazo novo)


def linhas_prazos(E):
    hoje = E['relogio']['dia']; d = le(); t = E['turno']; out = []
    for x in prazos(E):
        q = 'HOJE' if x['dia'] == hoje else 'amanhã' if x['dia'] == hoje + 1 else f"em {x['dia'] - hoje} dias"
        est = 'é pergunta aberta' if _na_pergunta(t, x['chave']) else 'já respondido por você' if _visto(d, x) else 'só aviso: não é seu' if not x['meu'] else 'AINDA NÃO VIROU PERGUNTA'
        out.append(f"- Dia {x['dia']} ({q}) · [{x['chave']}] {x['texto']} · {est}")
    return out or ['(nenhum prazo nos próximos 7 dias)']


def recusa_fecha(E):
    hoje = E['relogio']['dia']; d = le(); t = E['turno']
    return [f"o prazo [{x['chave']}] vence no Dia {x['dia']} ({x['texto']}) e não virou pergunta ao jogador: abra uma com a chave no texto (`turno.py pergunta \"[{x['chave']}] ...\" \"a=...\" \"b=...\"`)"
            for x in prazos(E, VENCE_EM) if x['meu'] and not _na_pergunta(t, x['chave']) and not _respondeu(t, x['chave']) and not _visto(d, x)]


def no_fecho(E, respondidas):
    """o turno fecha: o prazo cuja pergunta o jogador respondeu neste turno fica visto (não trava de novo)"""
    d = le(); mudou = False
    for x in prazos(E, 9999):
        if any(_bate(r, x['chave']) for r in respondidas) and d['vistos'].get(str(x['chave'])) != x['dia']:
            d['vistos'][str(x['chave'])] = x['dia']; mudou = True
    if mudou: grava(d)


if __name__ == '__main__':
    a = sys.argv[1:]
    if not a or a[0] not in ('ver', 'novo', 'sai', 'todos'): print(__doc__); sys.exit()
    E = estado.carrega()
    if a[0] == 'ver': print('COMBINADOS VIVOS'); print('\n'.join(linhas())); print('\nPRAZOS DOS PRÓXIMOS 7 DIAS'); print('\n'.join(linhas_prazos(E)))
    elif a[0] == 'todos':
        for c in le()['L']: print(_diz(c) + (f" · SAIU no Dia {c['fim']['dia']}: {c['fim']['porque']}" if c.get('fim') else ''))
    elif a[0] == 'novo':
        if len(a) not in (3, 5) or (len(a) == 5 and (a[3] != 'ate' or not a[4].isdigit())): sys.exit('`combinados.py novo TIPO "texto" [ate DIA]` (TIPO: ' + ', '.join(TIPOS) + '). Nada mudou.')
        print(novo(E, a[1], a[2], int(a[4]) if len(a) == 5 else None))
    elif a[0] == 'sai':
        if len(a) != 3 or not a[1].isdigit(): sys.exit('`combinados.py sai N "o que o jogador disse"`. Nada mudou.')
        print(sai(E, int(a[1]), a[2]))
