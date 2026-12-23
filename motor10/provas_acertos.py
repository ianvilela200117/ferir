#!/usr/bin/env python3
"""provas_acertos.py — A ETAPA DO DIA 310, A EQUIPE: AS PROVAS DOS ACERTOS (o contrato: projeto/etapa_310/DESENHO_EQUIPE.md, seção 13; o texto: projeto/etapa_310/regra_acertos.md).

Cada linha daqui é um defeito que o espião ou o caçador de código achou jogando: a receita dele, dada de verdade, e o que tem de acontecer. Todas caíam antes do conserto.

AC1 A ÁRVORE ENTRA NA LUTA: cada um dos nós, comprado por evento numa pessoa do mundo, muda o número que promete (a ficha da luta, a Mana máxima, a Firmeza de fora, a habilidade no grau).
Uso: python3 provas_acertos.py [N]      (N: as lutas das linhas que sorteiam; sem ele, 60)
"""
import contextlib, copy, io, json, os, random, shutil, subprocess, sys, tempfile
import tabelas as T, tabelas_arvore as A, tabelas_talento as TT, tabelas_habilidades as TH
import estado, arvore, pessoas, luta, magia, magia_mundo, oficio
from itens import item


def quieto(f, *a, **k):
    with contextlib.redirect_stdout(io.StringIO()): return f(*a, **k)
def diz(f, *a, **k):
    """o que a função escreve na tela"""
    s = io.StringIO()
    with contextlib.redirect_stdout(s): f(*a, **k)
    return s.getvalue()
def recusa(f, *a, **k):
    try: quieto(f, *a, **k)
    except SystemExit as e: return str(e) or 'recusado'
    return None
def _fim(nome, R):
    mau = [k for k, v in R.items() if not v]; return (nome, f"{len(R)} conferidas" + (': ERRADO: ' + ' · '.join(mau[:8]) + (f' (e mais {len(mau) - 8})' if len(mau) > 8 else '') if mau else ''), not mau)


_M = {}
def mundo(povo='humano', berco=2, inc='fio', build=None):
    """um mundo novo com personagem (uma cópia: cada prova mexe na sua)"""
    k = (povo, berco, inc, build)
    if k not in _M:
        import gera, cria
        E = quieto(gera.mundo, 1)[0]; quieto(cria.nasce, E, povo, berco, inc, 'Prova', build=build); _M[k] = E
    E = copy.deepcopy(_M[k]); return E, estado.eu(E)
def nasce(E, pid, tipo, cat, **k): estado.aplica(E, 'gera', [['item', 'nasce', item(tipo, cat, dono=pid, feito_por=pid, **k)]], texto='obra da prova'); return f"i{E['itens']['seq']:04d}"
def empunha(E, pid, iid, onde='arma'):
    estado.aplica(E, 'vestir', [['item', i, 'uso', 'poe', None] for i, y in E['itens']['itens'].items() if y.get('dono') == pid and y.get('uso') in ('arma', 'arma2', 'escudo')] + [['item', iid, 'uso', 'poe', onde]], quem=[pid])


# ---------- AC1 a árvore ----------
def _caminho(k):
    """os nós que a compra de k pede antes dele (o I, um do II, o III; o selo, dois ramos inteiros; o cruzamento, o II nas duas)"""
    n = arvore.NOS[k]; degrau = lambda arv, ri, d: A.ARVORES[arv]['ramos'][ri]['nos'][d][0]['chave']
    if n['tipo'] == 'no': return [degrau(n['arvore'], n['ramo'], d) for d in range(1, n['degrau'])]
    if n['tipo'] == 'selo': return [degrau(n['arvore'], ri, d) for ri in (0, 1) for d in (1, 2, 3, 4)]
    return [degrau(arv, 0, d) for arv in n['arvores'] for d in (1, 2)]


def _familia(n):
    """a arma que põe o nó para valer: a primeira família da árvore de arma dele (a do cruzamento também); nas outras, a espada"""
    arvs = [n['arvore']] if n['arvore'] else list(n['arvores']); return next((TT.MAOS[a][0] for a in arvs if a in TT.MAOS), TT.MAOS['fio'][0])


def _numeros(E, pid):
    """os números que os ganchos da luta prometem, lidos de quem os usa: a ficha que vai à luta e o estado"""
    p = E['gente'][pid]; F = pessoas.ficha(estado.lutador(E, pid)); w = F['arma']
    return dict(acerto=w['acerto'], dano=w['mult'], defesa=F['def_fixa'], pv=F['pvmax'], folego=F['folmax'], ini=F['ini_mod'], coragem=F.get('coragem') or 0, firmeza=F['firmeza'], mana=F['mana_max'],
                conjura=pessoas.conj_ficha(F)[1], _pv=estado.pv_max(p), _mana=estado.mana_max(p), _firmeza=estado.firmeza(E, pid), _conjura=magia_mundo.conjuracao(E, pid, 'arcano') if hasattr(magia_mundo, 'conjuracao') else 0), F


def ac1():
    R = {}; E0, pid = mundo(); p = E0['gente'][pid]; mau = []; conta = dict(luta=0, fora=0, hab=0)
    p.update(nivel=500, arvore=[], habilidades={}); p['marca'].pop('nascenca', None); p['maestria'] = {c: 8 for c in T.FAMILIAS if c != 'punho'} | {c: 8 for c in A.ARVORES if c not in TT.MAOS}
    p['atributos'].update({'Afinidade': 90, 'Vontade': 80}); p['pv'] = estado.pv_max(p); arma = {}
    for fam in sorted({TT.MAOS[a][0] for a in TT.MAOS}): arma[fam] = nasce(E0, pid, 'arma', 0, familia=fam)
    for k, n in arvore.NOS.items():
        E = dict(E0, gente=dict(E0['gente'])); E['gente'][pid] = copy.deepcopy(E0['gente'][pid]); E = copy.deepcopy(E) if n['tipo'] != 'no' else E
        fam = _familia(n); w = arma[fam]
        E['itens'] = dict(E0['itens'], itens={i: (dict(y, uso='arma' if i == w else None) if y.get('dono') == pid and y.get('uso') in ('arma', 'arma2', 'escudo') or i == w else y) for i, y in E0['itens']['itens'].items()})
        for x in _caminho(k):
            if arvore.recusa(E['gente'][pid], x) is None: estado.aplica(E, 'arvore', arvore.efeitos_poe(E, pid, x), quem=[pid])
        antes, _ = _numeros(E, pid); tinha = {g: arvore.mod(E['gente'][pid], g, familia=fam, oficio=o) for g in A.GANCHOS_LUTA + A.GANCHOS_FORA for o in [next((a for a in ([n['arvore']] if n['arvore'] else n['arvores']) if a in arvore.OFICIOS_SOMA), None)]}
        r = arvore.recusa(E['gente'][pid], k)
        if r: mau.append(f'{k}: {r}'); continue
        estado.aplica(E, 'arvore', arvore.efeitos_poe(E, pid, k), quem=[pid]); depois, F = _numeros(E, pid); q = E['gente'][pid]
        for e in n['ef']:
            if e[0] == 'hab':
                conta['hab'] += 1; g = (q['habilidades'].get(e[1]) or {}).get('grau')
                if g != arvore.grau_do(k, e[1]): mau.append(f'{k}: {e[1]} nasceu no grau {g}')
                continue
            g, v = e[1], e[2]; quer = min(A.TETO[g], tinha[g] + sum(x[2] for x in n['ef'] if x[0] == 'mod' and x[1] == g)) - tinha[g]
            if g in A.GANCHOS_FORA:
                conta['fora'] += 1; o = next((a for a in ([n['arvore']] if n['arvore'] else n['arvores']) if a in arvore.OFICIOS_SOMA), None)
                if abs(arvore.mod(q, g, oficio=o) - tinha[g] - quer) > 1e-9: mau.append(f'{k}: {g} não soma {quer}')
                continue
            conta['luta'] += 1
            if g == 'dano': foi = depois['dano'] / antes['dano'] * (1 + tinha['dano']) - (1 + tinha['dano'])
            elif g == 'pv': b = T.pv_max(q['atributos']['Vigor'], q['nivel']); foi, quer = depois['pv'] - antes['pv'], int(b * (1 + tinha['pv'] + quer)) - int(b * (1 + tinha['pv']))
            else: foi = depois[g] - antes[g]
            if abs(foi - quer) > 1e-6: mau.append(f'{k}: {A.GANCHO_DIZ[g]} devia mudar {quer:g} e mudou {foi:g}')
            if g in ('mana', 'firmeza', 'conjura') and abs(depois['_' + g] - antes['_' + g] - quer) > 1e-6: mau.append(f'{k}: fora da luta, {A.GANCHO_DIZ[g]} devia mudar {quer:g} e mudou {depois["_" + g] - antes["_" + g]:g}')
        if depois['pv'] != depois['_pv'] or depois['mana'] != depois['_mana']: mau.append(f"{k}: a ficha e o estado não dizem o mesmo (PV {depois['pv']} e {depois['_pv']}, Mana {depois['mana']} e {depois['_mana']})")
    R[f"os {len(arvore.NOS)} nós ({conta['luta']} números de luta, {conta['fora']} de fora, {conta['hab']} habilidades)" + (': ' + '; '.join(mau[:5]) if mau else '')] = not mau
    return _fim('AC1 A ÁRVORE ENTRA NA LUTA', R)


PROVAS = (ac1,)


def main(N=60, so=None):
    ruim = 0
    for f in PROVAS:
        if so and f.__name__ not in so: continue
        try: nome, txt, bom = f(N) if f.__code__.co_argcount else f()
        except BaseException as e:
            import traceback; nome, txt, bom = f.__name__.upper(), f'quebrou: {type(e).__name__}: {e} ({traceback.format_exc().splitlines()[-2].strip()[:120]})', False
        ruim += not bom; print(f"  {'passa' if bom else 'FALHA'}  {nome}: {txt}", flush=True)
    n = len([f for f in PROVAS if not so or f.__name__ in so]); print(f"{n - ruim} de {n} passam."); return ruim


if __name__ == '__main__':
    a = sys.argv[1:]; n = next((int(x) for x in a if x.isdigit()), 60); sys.exit(1 if main(n, [x.lower() for x in a if not x.isdigit()] or None) else 0)
