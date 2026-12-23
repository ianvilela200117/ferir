#!/usr/bin/env python3
"""provas_acertos.py — A ETAPA DO DIA 310, A EQUIPE: AS PROVAS DOS ACERTOS (o contrato: projeto/etapa_310/DESENHO_EQUIPE.md, seção 13; o texto: projeto/etapa_310/regra_acertos.md).

Cada linha daqui é um defeito que o espião ou o caçador de código achou jogando: a receita dele, dada de verdade, e o que tem de acontecer. Todas caíam antes do conserto.

AC1 A ÁRVORE ENTRA NA LUTA: cada um dos nós, comprado por evento numa pessoa do mundo, muda o número que promete (a ficha da luta, a Mana máxima, a Firmeza de fora, a habilidade no grau).
AC2 A ORDEM QUE SUMIA CALADA: a única e o remate do trio, a Arte e o golpe, escritas juntas em qualquer ordem, saem as duas na luta (ou o registro diz qual não saiu e por quê); em paradas diferentes, a que cede avisa.
AC3 O NOME COMO SE FALA: `no goblin-1`, `numa corça`, `Dona Berta` ou só `Berta`, `na casa 3`, `em mim`, `na defensiva`: a ordem dá o mesmo que a escrita como a mesa a mostra; o nome de dois recusa-se.
AC8 A PALAVRA NA BOCA dura até o fim do dia (o mato fica a 2 blocos), e vai à luta.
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


# ---------- AC2 a ordem que some calada ----------
def _nua(o): return {k: v for k, v in (o or {}).items() if k not in ('antes', 'postura', 'dada')}
def _fila(S, nome): return [_nua(o) for o in luta._fila(S, luta.por_nome(S, nome))]


def ac2(n):
    import provas_unicas_luta as PL, provas_build as PB, unica_luta, tabelas_unicas as U, agora
    R = {}; mau = []; pares = lutas = quieta = 0
    # (1) a única do par e o remate do trio (na Plena), na cena da única: as duas na mesma ordem de escrita e na outra. As duas ficam na fila, e na luta saem, ou o registro diz por que não
    for b in [k for k in unica_luta.FEITIO if str(U.HABS[k].get('classe')).startswith('X:') and U.da_luta(U.HABS[k])]:
        z = next(z for z in ('haste', 'peso', 'fio') if z not in U.HABS[b]['classe'][2:].split('+')); k = f'{b}+{z}'
        for ini in (None, 'colado'):
            luta.semente(3); S0, f = PL.monta(dict(PL.cena(b), **({'inicio': ini} if ini else {})), k, 2, controla=True, seguro=1); pal = (U.palavras(U.hab(k)) or ['?'])[0]
            ods = [o['ordem'] for o in agora.opcoes(S0, f) if o['pode'] and o['ordem']]; u = next((o for o in ods if o.startswith('fazer ' + pal)), None); r = next((o for o in ods if o.startswith('fazer remate')), None)
            if not u or not r: continue
            pares += 1; nome = unica_luta._nm(b)
            for od in ((u, r), (r, u)):
                S = copy.deepcopy(S0); luta.semente(3); luta.leva(S, [f'Dono: {o}' for o in od]); fila = [(o.get('unica'), bool(o.get('remate'))) for o in _fila(S, 'Dono')]; log = list(S['log']); S['log'] = []; lutas += 1
                if (k, True) not in fila or (k, False) not in fila: mau.append(f"{b}: `{od[0]}` e `{od[1]}`: uma das duas não está na fila"); continue
                for _ in range(2):
                    if not S['fim']: luta.rodada(S)
                t = '\n'.join(log + S['log']); caiu = luta.por_nome(S, 'Dono')['estado'] != 'pe'
                saiu = nome.upper() in t.upper().replace(f'Dono: {nome}: '.upper(), '') or f'Dono: {nome}: ' in t; rem = 'o REMATE' in t or 'o remate não saiu' in t
                if not (saiu and rem) and not caiu and not S['fim']: mau.append(f"{b}: `{od[0]}` e `{od[1]}`: {'a única' if not saiu else 'o remate'} não saiu, calada")
            S = copy.deepcopy(S0); luta.leva(S, [f'Dono: {u}']); S['log'] = []; S['r'] += 1; luta.leva(S, [f'Dono: {r}']); fila = [(o.get('unica'), bool(o.get('remate'))) for o in _fila(S, 'Dono')]      # (em paradas diferentes)
            if (k, False) not in fila and not any('ficou sem efeito' in l for l in S['log']): mau.append(f'{b}: em paradas diferentes, a única some calada debaixo do remate')
            quieta += (k, False) in fila
    R[f'a única e o remate: {pares} pares, {lutas} lutas' + (': ' + '; '.join(mau[:4]) if mau else '')] = not mau and pares >= 20
    # (2) a receita do espião: o Ferreiro de Batalha escreve o Giro do Malho e o golpe no mesmo comando: na primeira rodada saem os dois, e a postura dita vale
    giro = golpe = 0; vezes = max(12, n // 5)
    for s in range(vezes):
        for od in (('fazer giro do malho', 'atacar goblin 1 firme'), ('atacar goblin 1 firme', 'fazer giro do malho')):
            import bichos
            luta.semente(100 + s); S = PB._cena('forja', 2, contra=[dict(bichos.bicho('goblin'), nome=f'goblin {j}') for j in (1, 2)]); [x.update(x=1) for x in S['L'] if x['lado'] == 'B']; S['comecou'] = True; S['quieto'] = False
            luta.leva(S, [f'Prova: {o}' for o in od]); luta.rodada(S); t = '\n'.join(S['log']); giro += 'faz o Giro do Malho' in t; golpe += any(l.startswith('  Prova golpeia goblin') and 'Giro' not in l for l in S['log'])
    R[f'a Arte e o golpe no mesmo comando: em {2 * vezes} primeiras rodadas, o Giro saiu em {giro} e o golpe em {golpe}'] = giro == 2 * vezes and golpe >= 1.5 * vezes
    # (3) o remate cujo alvo caiu antes: não se gasta, e a mesa diz
    luta.semente(3); S, f = PL.monta(PL.cena('tiro_de_aviso'), 'tiro_de_aviso+haste', 2, controla=True, seguro=1); luta.leva(S, ['Dono: fazer remate em Outro1']); x = luta.por_nome(S, 'Outro1'); x['pv'] = 0; x['estado'] = 'caido'; S['log'] = []; luta.rodada(S)
    R['o alvo caiu antes do remate: ele não se gasta, e a mesa diz'] = not f.get('uni_remate') and any('o remate não saiu' in l and 'não foi gasto' in l for l in S['log'])
    return _fim('AC2 A ORDEM QUE SUMIA CALADA', R)


# ---------- AC3 o nome como se fala ----------
def _varia(o, nome):
    """a mesma ordem como quem escreve de cabeça: o nome sem o artigo, com hífen no lugar do espaço (ou o contrário), em maiúsculas, com no, na, num, numa"""
    raso = nome.split(' ', 1)[1] if nome.split(' ')[0] in ('o', 'a') else nome; troca = raso.replace('-', ' ') if '-' in raso else raso.replace(' ', '-'); out = []
    for jeito in dict.fromkeys((raso, troca, raso.upper())):
        if f' em {nome}' in o: out += [o.replace(f' em {nome}', f' {p} {jeito}') for p in ('em', 'no', 'na', 'num', 'numa', 'em o')]
        elif o.split(' ')[0] in ('atacar', 'guardar', 'atar') and nome in o: out += [o.replace(nome, f'{p}{jeito}') for p in ('', 'o ', 'no ', 'na ', 'numa ')]
    return [x for x in dict.fromkeys(out) if x != o]


def ac3(n):
    import provas_unicas_luta as PL, provas_build as PB, unica_luta, tabelas_unicas as U, agora, bichos
    R = {}; mau = []; conta = 0; vistas = set()
    def confere(S0, quem, ods, nomes):
        nonlocal conta
        for o in ods:
            S = copy.deepcopy(S0)
            try: luta.leva(S, [f'{quem}: {o}'])
            except SystemExit: continue
            f = luta.por_nome(S, quem); certo = (_fila(S, quem), f.get('decl'), f.get('guarda')); vistas.add(o.split(' ')[0])
            for v in [v for nm in nomes for v in _varia(o, nm)]:
                S = copy.deepcopy(S0); conta += 1
                try: luta.leva(S, [f"{quem.lower() if conta % 2 else quem}: {v}"])
                except SystemExit as e: mau.append(f'`{v}` recusada: {str(e)[:90]}'); continue
                f = luta.por_nome(S, quem)
                if (_fila(S, quem), f.get('decl'), f.get('guarda')) != certo: mau.append(f'`{v}` não deu o mesmo que `{o}`')
    for j, (m, i, b) in enumerate(PB.TODAS):                # as 33 builds, contra um bicho sozinho ("o javali"), um de um bando ("goblin 2") e com uma companheira de nome composto
        S = PB._cena(m, i, contra=[dict(bichos.bicho('javali'), nome='o javali'), dict(bichos.bicho('goblin'), nome='goblin 2')], k=j, carga={'cura:0': 1}); amiga = copy.deepcopy(luta.por_nome(S, 'Prova')); amiga.update(nome='Ana-Rosa', id='x', controla=False, x=0); S['L'].append(amiga)
        for x in S['L']: x['x'] = 1 if x['lado'] == 'B' else 0; x['pv'] = min(x['pv'], x['pvmax'] - 2)
        ods = [o['ordem'] for o in agora.opcoes(S, luta.por_nome(S, 'Prova')) if o['pode'] and o['ordem'] and not o['ordem'].startswith(('sem ', 'com '))]; ods += [o.replace('o javali', 'goblin 2') for o in ods if 'em o javali' in o]
        confere(S, 'Prova', list(dict.fromkeys(ods)) + ['atacar o javali firme', 'atacar goblin 2', 'guardar Ana-Rosa', 'atar Ana-Rosa'] + [f'lancar {k} em o javali sempre' for k in ('seta', 'castigo', 'espinho') if k in (luta.por_nome(S, 'Prova').get('feiticos') or [])], ('o javali', 'goblin 2', 'Ana-Rosa'))
    for k in list(unica_luta.FEITIO)[::1 if n >= 100 else 3]:      # as únicas de luta, na cena de cada uma
        luta.semente(1); S, f = PL.monta(PL.cena(k), k, 2, controla=True, seguro=1); ods = [o['ordem'] for o in agora.opcoes(S, f) if o['pode'] and o['ordem'] and ' em ' in o['ordem']]
        for a, z in (('Outro1', 'o javali'), ('Seu2', 'Ana-Rosa')):
            if luta.por_nome(S, a): luta.por_nome(S, a)['nome'] = z; ods = [o.replace(a, z) for o in ods]
        confere(S, 'Dono', ods, ('o javali', 'Ana-Rosa'))
    R[f"{conta} jeitos de escrever ({', '.join(sorted(vistas))}) dão o mesmo que a ordem da mesa" + (': ' + '; '.join(dict.fromkeys(mau[:4])) if mau else '')] = not mau and conta > 500
    S = PB._cena('torre', 0, contra=[dict(bichos.bicho('goblin'), nome=f'goblin {j}') for j in (1, 2)]); diz_ = lambda o: recusa(luta.leva, copy.deepcopy(S), [f'Prova: {o}']); q = lambda *os_: [(lambda T_: (luta.leva(T_, [f'Prova: {o}']), _fila(T_, 'Prova'))[1])(copy.deepcopy(S)) for o in os_]
    R['`atacar goblin` com dois de pé recusa-se, com a lista'] = 'goblin 1' in (diz_('atacar goblin') or '') and 'goblin 2' in (diz_('atacar goblin') or ''); x = luta.por_nome(S, 'goblin 1'); x['estado'] = 'morto'
    a, b = q('atacar goblin', 'atacar goblin 2'); R['com um só de pé, é ele'] = a == b
    a, b, c = q('segurar na defensiva', 'segurar defensiva', 'Segurar Defensiva.'); R['`na defensiva`'] = a == b == c
    a, b = q('lancar escudo em mim', 'lancar escudo em Prova'); R['`em mim`'] = a == b
    a, b = q('lançar seta no goblin sempre', 'lancar seta em goblin 2 sempre'); R['`lançar` com acento'] = a == b
    R['a ordem sem o nome de quem faz diz a forma'] = 'NOME: O QUE FAZ' in (recusa(luta.leva, copy.deepcopy(S), ['atacar goblin 2']) or '')
    pal = lambda o, L_, **f: luta._solta_artigo(dict(L=[dict(nome=x, estado='pe', lado='B') for x in L_]), o, dict(nome='Prova', **f))
    R['a palavra da técnica não vira nome: `giro do malho` com um Malho na luta, `pele lobo` com um lobo'] = pal('fazer giro do malho', ['Malho']) == 'fazer giro do malho' and pal('fazer pele lobo', ['o lobo'], unicas={'pele_emprestada': dict(pal=['pele'])}) == 'fazer pele lobo'
    a = pal('fazer corda no goblin-1 e na corça', ['goblin 1', 'a corça']); R['dois alvos: `no goblin-1 e na corça`'] = a == 'fazer corda em goblin 1 e a corça'
    R['`na casa 3`, `até a casa 3`, o feitiço em pedaços'] = pal('lancar lança de fogo na casa 3', []) == 'lancar lança-de-fogo casa 3' and pal('fazer raio até a casa 3', []) == 'fazer raio até casa 3'
    return _fim('AC3 O NOME COMO SE FALA', R)


# ---------- AC8 a palavra na boca ----------
def ac8():
    import provas_unicas as PU, tabelas_mundo as M, unica_gente
    R = {}
    with PU.rascunho():
        for g in (0, 1, 2):
            c = PU._Cena('palavra_na_boca', g); E = c.E
            while E['relogio']['bloco'] != 2: estado.aplica(E, 'tempo', [['relogio', 'bloco', 'soma', 1]]) if False else E['relogio'].update(bloco=2)      # (de manhã)
            t = c.manda('magia_mundo', 'guarda seta'); m = unica_gente._u(c.p, 'boca'); vale = []
            for b in range(2, M.BLOCOS_DIA + 3):
                E['relogio'].update(dia=E['relogio']['dia'] + (b == M.BLOCOS_DIA), bloco=b % M.BLOCOS_DIA); vale.append(unica_gente._vale(E, m))
            fim = M.BLOCOS_DIA - 2; R[f"degrau {g}: guardada de manhã, vale os blocos todos do dia"] = all(vale[:fim]); R[f'degrau {g}: depois que o outro dia clareia, {"acabou" if g == 0 else "ainda vale até a hora em que foi guardada"}'] = vale[-1] is (g > 0) if g == 0 else vale[fim]
            R[f'degrau {g}: a frase diz quanto dura'] = PU.U.HABS['palavra_na_boca']['numeros'][PU.U.GRAUS[g]]['dura'] in t
    return _fim('AC8 A PALAVRA NA BOCA DURA O DIA', R)


PROVAS = (ac1, ac2, ac3, ac8)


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
