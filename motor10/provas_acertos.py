#!/usr/bin/env python3
"""provas_acertos.py — A ETAPA DO DIA 310, A EQUIPE: AS PROVAS DOS ACERTOS (o contrato: projeto/etapa_310/DESENHO_EQUIPE.md, seção 13; o texto: projeto/etapa_310/regra_acertos.md).

Cada linha daqui é um defeito que o espião ou o caçador de código achou jogando: a receita dele, dada de verdade, e o que tem de acontecer. Todas caíam antes do conserto.

AC1 A ÁRVORE ENTRA NA LUTA: cada um dos nós, comprado por evento numa pessoa do mundo, muda o número que promete (a ficha da luta, a Mana máxima, a Firmeza de fora, a habilidade no grau).
AC2 A ORDEM QUE SUMIA CALADA: a única e o remate do trio, a Arte e o golpe, escritas juntas em qualquer ordem, saem as duas na luta (ou o registro diz qual não saiu e por quê); em paradas diferentes, a que cede avisa.
AC3 O NOME COMO SE FALA: `no goblin-1`, `numa corça`, `Dona Berta` ou só `Berta`, `na casa 3`, `em mim`, `na defensiva`: a ordem dá o mesmo que a escrita como a mesa a mostra; o nome de dois recusa-se.
AC4 CRESCE PELO QUE FAZ: quem venceu de feitiço põe o ponto do nível na Afinidade (ou no atributo da tradição dele), e a luta treina a tradição nas rodadas em que ele lançou; quem não lançou, igual a antes.
AC5 LARGAR A SAÍDA (a caçada, a descida, a viagem) diz o que a luta do meio já fez, sem a levar ao estado; e a luta que já acabou faz as contas dela antes, como no `ato.py luta larga`.
AC6 O QUE A MESA DIZ DO PREÇO: a ficha da Volta ao Fogo é o que ela faz (a peça sem a conta guardada); o mercado diz a parte com a única dentro, uma vez só, a folga quando ela morde, e quanto a loja compra de verdade.
AC7 OS COMANDOS DOS LIVROS (a caça): cada `x.py palavra` escrito no GUIA, no LEIA, no REGRAS e nas falas do motor, dado sozinho, com a pessoa que não existe e com o argumento torto: uma frase, nunca um erro de programa,
    nunca um None nem o registro cru, e a recusa não muda o save.
AC8 A PALAVRA NA BOCA dura até o fim do dia (o mato fica a 2 blocos), e vai à luta.
AC9 A ARENA (a caça): cada única de luta, com as ordens que a mesa oferece (com e sem `sempre`, uma ou duas por vez), contra um a quatro inimigos, até a luta voltar ao estado: nenhum erro de programa,
    nenhuma ordem oferecida e recusada, nenhum registro cru na tela, o save inteiro no fim. E as duas receitas do caçador: o Quanto te Pagam acaba a luta de pé; o `sempre` dele não quebra a rodada seguinte.
AC10 O QUE SE GASTAVA À TOA: a gazua não nasce com efeito por escolher (nenhum comando o deixava escolher); a poção de Mana não se bebe com a Mana cheia; o ponto sem trio diz onde cabe; o preço de um
    número sem tamanho recusa-se com uma frase.
AC11 A MESA SÓ OFERECE O QUE ACEITA: em vidas de berços diferentes (com fome e sem, com comida na bolsa e sem), cada comando que as telas de leitura escrevem inteiro entre crases, dado de verdade: nenhum se recusa.
AC12 DE FORA DE CASA: na caçada, na descida e na estrada, os comandos da vila e os das outras saídas dizem uma frase: nunca um erro de programa, nunca o registro do evento recusado.
AC13 A CONFERÊNCIA: o que quem não construiu achou jogando: o nó do tratar diz os dias que dá; o mercado dá ao Carisma só o que é dele; a palavra de madrugada dura um dia; o feitiço pelo nome que a mesa escreve;
    a ordem que ainda espera (a técnica longe do alvo, com o fôlego que enche debaixo dela; a atadura, o Brado e o remate que caem na ação a mais do esforço) não sai da fila sem se fazer.
Uso: python3 provas_acertos.py [N]      (N: as lutas das linhas que sorteiam; sem ele, 60)
"""
import contextlib, copy, io, json, os, random, re, shlex, shutil, subprocess, sys, tempfile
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
    # o talento que tranca (o Negado) recebe a habilidade do nó até onde pode: o evento recusava, ou o save ficava torto; e a árvore diz isso antes do ponto. (O nó de quem JÁ tem a habilidade é do CATÁLOGO)
    import tabelas_habilidades as H, tabelas_talento as TTT, habilidade
    perdido = []; torto = []; calada = []; n2 = 0
    for k, n in arvore.NOS.items():
        for h in [e[1] for e in n['ef'] if e[0] == 'hab']:
            for tem in (None, 0, 1, 2, 3):
                for negado in (False, True):
                    if negado and tem is not None and tem > 2: continue
                    E = dict(E0, gente=dict(E0['gente'])); q = E['gente'][pid] = copy.deepcopy(E0['gente'][pid]); q['arvore'] = [x for x in _caminho(k) if x != k]; g = arvore.grau_do(k, h)
                    if negado: q['talento'] = {**(q.get('talento') or {}), TTT.caminho_de(habilidade.caminho_hab(q, h)): -2}
                    if tem is not None: q['habilidades'][h] = dict(grau=tem, marcas=H.MARCAS[tem], origem='licao' if not H.apelao(h) else 'legado', desde=1, dia_grau=None, feitos=[])
                    r = arvore.recusa(q, k)
                    if r: perdido.append(f'{k}: {r}'); continue
                    diz = arvore.trancadas(q, [k])
                    n2 += 1; x = recusa(estado.aplica, E, 'arvore', arvore.efeitos_poe(E, pid, k), quem=[pid]); y = E['gente'][pid]['habilidades'].get(h) or {}
                    if x: torto.append(f'{k}: {x[:80]}'); continue
                    sobe = arvore.grau_novo(dict(q, habilidades={h: dict(grau=tem)}), k, h) if tem is not None else None      # (a junção com o catálogo) a que ele já tem sobe um grau; no teto do nó, ganha as marcas dele
                    quer = None if tem is None else H.MARCAS[sobe] if sobe > tem else H.MARCAS[max(1, g)] + H.MARCAS[tem]
                    if tem is not None and y.get('marcas') != quer: perdido.append(f"{k}: {h} com {H.MARCAS[tem]} marcas ficou com {y.get('marcas')} (devia ter {quer})")
                    e = estado._hab_reg_erro(E['gente'][pid], h, y)
                    if e: torto.append(f'{k}: {e}')
                    if tem is None and negado and (y['grau'] != min(g, 2) or (g > 2) != (f"nasce {H.GRAUS[2]}, e não {H.GRAUS[g]}" in diz.replace('nascem ', 'nasce '))): calada.append(f"{k}: {h} nasceu {H.GRAUS[y['grau']]} (o nó dá {H.GRAUS[g]}), e a árvore diz {diz!r}")
    R[f"o nó da habilidade que a pessoa já tem sobe um grau dela, ou soma as marcas dele ({n2} compras)" + (': ' + '; '.join(perdido[:4]) if perdido else '')] = not perdido
    R["o talento que tranca recebe o nó até onde pode, e o save fica direito" + (': ' + '; '.join(torto[:4]) if torto else '')] = not torto
    R['e a árvore diz isso antes do ponto' + (': ' + '; '.join(calada[:3]) if calada else '')] = not calada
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
    giro = golpe = boas = 0; vezes = max(12, n // 5)
    for s in range(vezes):
        for od in (('fazer giro do malho', 'atacar goblin 1 firme'), ('atacar goblin 1 firme', 'fazer giro do malho')):
            import bichos
            luta.semente(100 + s); S = PB._cena('forja', 2, contra=[dict(bichos.bicho('goblin'), nome=f'goblin {j}') for j in (1, 2)]); [x.update(x=1) for x in S['L'] if x['lado'] == 'B']; S['comecou'] = True; S['quieto'] = False
            luta.leva(S, [f'Prova: {o}' for o in od]); luta.rodada(S); t = '\n'.join(S['log']); fez = 'faz o Giro do Malho' in t
            if not fez and luta.por_nome(S, 'Prova')['estado'] != 'pe': continue      # (caiu antes da vez dele: a ordem não teve quem a fizesse)
            boas += 1; giro += fez; golpe += any(l.startswith('  Prova golpeia goblin') and 'Giro' not in l for l in S['log'])
    R[f'a Arte e o golpe no mesmo comando: em {boas} primeiras rodadas de pé, o Giro saiu em {giro} e o golpe em {golpe}'] = giro == boas >= 1.6 * vezes and golpe >= .75 * boas
    # (3) o remate cujo alvo caiu antes: não se gasta, e a mesa diz
    luta.semente(3); S, f = PL.monta(PL.cena('tiro_de_aviso'), 'tiro_de_aviso+haste', 2, controla=True, seguro=1); luta.leva(S, ['Dono: fazer remate em Outro1']); x = luta.por_nome(S, 'Outro1'); x['pv'] = 0; x['estado'] = 'caido'; S['log'] = []; luta.rodada(S)
    R['o alvo caiu antes do remate: ele não se gasta, e a mesa diz'] = not f.get('uni_remate') and any('o remate não saiu' in l and 'não foi gasto' in l for l in S['log'])
    # (4) duas ordens no mesmo comando, todas as duplas: a única que não gasta ação, a Arte, a técnica declarada, o feitiço, a poção, a atadura, o golpe, o fôlego. Saem as duas, ou o registro diz qual não, e por quê
    n4, mau4 = _duplas(); R[f'{n4} duplas de ordens no mesmo comando: saem as duas, ou o registro diz' + (': ' + '; '.join(mau4[:5]) if mau4 else '')] = not mau4
    # (5) a técnica declarada que errou: o registro diz que o golpe era ela (gastava o uso, e a mesa não via nada)
    S, f = _dupla_cena(None); luta.leva(S, ['Prova: fazer tranco em lobo 1']); luta.rodada(S); l = next((x for x in S['log'] if x.startswith('  Prova golpeia')), ''); R['o golpe da técnica declarada traz o nome dela, acerte ou erre'] = '(o Tranco de Luta)' in l and not f.get('decl')
    return _fim('AC2 A ORDEM QUE SUMIA CALADA', R)


_ORDENS_DA_DUPLA = {'giro': ('fazer giro do malho', r'faz o Giro do Malho'), 'tranco': ('fazer tranco em lobo 1', r'\(o Tranco de Luta\)'), 'seta': ('lancar seta em lobo 1', r'Prova lança seta|PERDE O FEITIÇO \(seta'),
                    'cura': ('lancar cura', r'Prova lança cura|Prova cura|PERDE O FEITIÇO \(cura'), 'beber': ('beber cura', r'Prova bebe '), 'atar': ('atar', r'Prova se ata'), 'atacar': ('atacar lobo 1', r'Prova golpeia lobo'), 'folego': ('folego', r'Prova toma fôlego')}
def _dupla_cena(un, seed=5):
    """o Ferreiro de Batalha que também lança, ferido e sem fôlego, com dois lobos que não caem: há o que fazer com cada ordem"""
    import provas_build as PB, provas_unicas_luta as PL, bichos
    luta.semente(seed); fa = PB.da_build('forja', 2); fa.update(nome='Prova', id='eu', controla=True, carga={'cura:1': 3}, feiticos=['seta', 'cura'], mana=60, mana_max=60)
    S = luta.nova([fa], [dict(bichos.bicho('lobo'), nome=f'lobo {j}') for j in (1, 2)], 'perto', quieto=False); f = luta.por_nome(S, 'Prova')
    for j in (1, 2): luta.por_nome(S, f'lobo {j}').update(x=j, pv=5000, pvmax=5000)
    f.update(pv=3000, pvmax=4000, fol=12, folmax=40, mana=60, mana_max=60); f['filetes'].append([8, 6, 'corte', False]); S['comecou'] = True
    if un: PL._da(S, f, un, 2)
    return S, f


def _duplas():
    import re, unica_luta, agora
    n = 0; mau = []; cede = r'ficou sem efeito|fica para o próximo golpe|é uma de cada vez'
    for un in (None, 'pendao', 'ponto_mole', 'grilhao', 'passo_raio'):
        od = dict(_ORDENS_DA_DUPLA)
        if un: S, _ = _dupla_cena(un); o = next(o['ordem'] for o in agora.opcoes(S, luta.por_nome(S, 'Prova')) if o['pode'] and o.get('unica') and o['ordem']); od['unica'] = (o, re.escape(unica_luta._nm(un)) + '|' + re.escape(unica_luta._nm(un).upper()))
        for a in od:
            for b in od:
                if a == b or un and 'unica' not in (a, b): continue
                S, f = _dupla_cena(un); luta.semente(9); n += 1; luta.leva(S, [f'Prova: {od[a][0]}', f'Prova: {od[b][0]}']); log = list(S['log'])
                for _ in range(4):
                    if not S['fim']: S['log'] = []; luta.rodada(S); log += S['log']
                t = '\n'.join(log); falta = [k for k in (a, b) if not re.search(od[k][1], t)]
                if falta and not (len(falta) == 1 and re.search(cede, t)): mau.append(f"{un or 'sem única'}, `{od[a][0]}` e `{od[b][0]}`: {' e '.join(falta)} não saiu, calada")
    return n, mau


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
            f = luta.por_nome(S, quem); certo = (_fila(S, quem), f.get('decl'), f.get('guarda')); vistas.add(o.split(' ')[0]); a, _, b = o.partition(' ')
            for v in [v for nm in nomes for v in _varia(o, nm)] + ([b, f'o {b}'] if a == 'fazer' else []) + ([f'{a} a {b}', f'{a} um {b}'] if b and a in ('fazer', 'lancar', 'beber', 'usar', 'atirar') else []):      # (e a técnica dita sem o `fazer`, e o artigo na frente do que se faz, se lança, se bebe)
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
    R['nem com o artigo na frente: `fazer o corte fundo` com um Corte na luta, `lançar a seta` com uma Seta'] = pal('fazer o corte fundo no goblin-1', ['Corte', 'goblin 1']) == 'fazer corte fundo em goblin 1' and pal('lançar a seta na raposa', ['Seta', 'a raposa']) == 'lancar seta em a raposa'
    a = pal('fazer corda no goblin-1 e na corça', ['goblin 1', 'a corça']); R['dois alvos: `no goblin-1 e na corça`'] = a == 'fazer corda em goblin 1 e a corça'
    R['`na casa 3`, `até a casa 3`, o feitiço em pedaços'] = pal('lancar lança de fogo na casa 3', []) == 'lancar lança-de-fogo casa 3' and pal('fazer raio até a casa 3', []) == 'fazer raio até casa 3'
    return _fim('AC3 O NOME COMO SE FALA', R)


# ---------- AC4 cresce pelo que faz ----------
class _Vida:
    """um personagem num mundo novo, para as lutas pela porta do ato (provas_unicas._briga)"""
    def __init__(c, berco, build, **k):
        c.E, c.eu = mundo(berco=berco, build=build, **k)
    p = property(lambda c: c.E['gente'][c.eu])


def _berco(molde):
    import gera, cria
    if 'E' not in _M: _M['E'] = quieto(gera.mundo, 1)[0]
    return [b['molde'] for b in cria.bercos(_M['E'])].index(molde)


def ac4():
    import provas_unicas as PU, nivel, dons, tabelas_atributos as TA
    R = {}; fraco = lambda q: [dict(nome=f'Rufo {i}', nivel=6, pv=1, veste=dict(arma=['adaga', 'Comum'])) for i in range(1, q + 1)]
    def vence(molde, build, ordem, q=1, xp=95, sabe=None, **k):
        for s in range(1, 30):                              # (até ele vencer: o dado é de verdade)
            c = _Vida(_berco(molde), build); estado.aplica(c.E, 'mestre', [['pessoa', c.eu, 'experiencia', 'soma', xp]], quem=[c.eu], texto='a prova'); viu = {}
            if sabe and sabe not in (c.p.get('feiticos') or []): estado.aplica(c.E, 'mestre', [['pessoa', c.eu, 'feitico', 'aprende', sabe]], quem=[c.eu], texto='a prova')
            antes = dict((c.p.get('treino_at') or {})); t = PU._briga(c, (ordem,) * 12, B=fraco(q), seed=s, olha=viu, inicio='perto', **k); m = c.p.get('marca') or {}
            if m.get('par') and 'FIM: a casa' in t: return c, t, m['par'][-1], {a: v - antes.get(a, 0) for a, v in (c.p.get('treino_at') or {}).items() if v != antes.get(a, 0)}, viu[c.p['nome']]
        return None
    with PU.rascunho():
        for molde, build, trad, feit in (('torre', 'a', 'arcano', 'seta'), ('druida', 'a', 'verde', 'espinho'), ('templo', 'a', 'fé', 'castigo'), ('bruxa', 'a', 'pacto', 'sangria')):
            f = feit; r = vence(molde, build, f'lancar {f} em Rufo 1 sempre', sabe=f)
            if not r: R[f'{trad}: uma luta vencida de feitiço'] = False; continue
            c, t, par, tre, fim = r; at = T.TRADICOES[trad]; R[f"{trad} ({f}): o ponto pode ir a {at}"] = at in par and set(TA.TRIOS[trad]) <= set(par)
            quieto(nivel.poe, c.E, c.eu, at); R[f'{trad}: `nivel.py poe {at}` aceita'] = not c.p.get('pontos'); rs = fim.get('lancou_r') or {}
            R[f'{trad}: a luta treina a tradição ({", ".join(tre)})'] = set(TA.TRIOS[trad]) <= set(tre) and dons.magia_da_luta(dict(r=1), fim)[1] >= 1
        r = vence('guarda', 'a', 'atacar'); c, t, par, tre, fim = r; R['quem não lança: o ponto e o treino da arma, como antes'] = tuple(par) == TA.TRIOS['fio'] and set(tre) == set(TA.trio_luta('fio')) and not fim.get('lancou_r')
    # as contas, sem luta: metade das rodadas é a linha; o que lançou menos segue no caminho da arma, e pode pôr o ponto no atributo da tradição; o treino soma o mesmo
    E, pid = mundo(berco=_berco('torre'), build='a'); w = dict(arma=dict(item=dict(familia='cajado'))); cam = lambda r, **l: dons._caminho_luta(dict(r=r, itens={}), dict(w, lancou_r=l))
    R['em metade das rodadas ou mais, o caminho é o da tradição; em menos, o da arma'] = [cam(4, arcano=[1, 2]), cam(4, arcano=[1]), cam(5, arcano=[1], pacto=[2, 3]), cam(1)] == ['arcano', 'peso', 'pacto', 'peso']
    import atributos
    soma = lambda **k: sum(x[4] for x in atributos.luta(E, pid, 'cajado', 5, **k) if x[2].startswith('treino_at.')); R['o treino da luta soma o mesmo'] = soma() == soma(magia=('arcano', 3)) == soma(magia=('verde', 5)) == 15
    return _fim('AC4 CRESCE PELO QUE FAZ', R)


# ---------- AC5 largar a saída ----------
def _saidas():
    """(o nome, o módulo, abre uma luta e devolve (E, quem, o caminho do arquivo), a marca, os bichos que ainda há na conta) das três saídas"""
    import caca, masmorra, viagem, regiao, provas_caca as PC, provas_masmorra as PMA, provas_regiao as PR, tabelas_regiao as RG
    def da_caca(s):
        E = PC.mundo(31 + s, fauna={'corça': 80}, prata=60, mao=8, atributos={'Percepção': 150}); return PC._ate_a_luta(E, 'eu', 'corça') and (E, 'eu')
    def da_descida(s):
        E = PMA.vila(s); com = ['tome', 'rute']; quieto(masmorra.descer, E, 'eu', 'cripta', com=com, ordem=['tome', 'eu', 'rute'], luz='tocha', quem_luz='eu'); viu = set()
        for _ in range(40):
            d = masmorra.descida(E['gente']['eu'])
            if not d: return None
            if d['fase'] == 'encontro': quieto(masmorra.atacar, E, 'eu'); return E, 'eu'
            if d['fase'] == 'armadilha': quieto(masmorra.contornar, E, 'eu'); continue
            viu.add(d['sala']); v = next((x for x in masmorra._viz(E, d['sala']) if x not in viu and not (masmorra.porta(E, d['sala'], x) or {}).get('estado') in ('trancada', 'emperrada')), None)
            if not v: return None
            quieto(masmorra.ir, E, 'eu', v)
    def da_viagem(s):
        E = PR.com_personagem(PR.mundo(2)); lid = E['gente']['eu']['lugar']; e, o = regiao.estradas(E, lid)[0]; base = dict(RG.VIAGEM['base']); bicho = RG.VIAGEM['bicho']
        RG.VIAGEM['base'] = {1: 1.0, 2: 1.0, 3: 1.0}; RG.VIAGEM['bicho'] = 0.0
        try:
            estado.aplica(E, 'mestre', [['lugar', e, 'bando', 'poe', 3], ['estoque', e, 'prata', 'soma', 30]], texto='prova'); quieto(viagem.ir, E, 'eu', o); quieto(viagem.atacar, E, 'eu')
        finally: RG.VIAGEM['base'] = base; RG.VIAGEM['bicho'] = bicho
        return E, 'eu'
    conta = lambda E: sum(int(q) for l in E['lugares'].values() for q in [*(l.get('bichos') or {}).values(), l.get('bando') or 0] if isinstance(q, (int, float)))
    return (('a caçada', caca, da_caca, 'caca', conta), ('a descida', masmorra, da_descida, 'masmorra', conta), ('a viagem', viagem, da_viagem, 'viagem', conta))


def ac5():
    import ato, mercado, provas_caca as PC, luta as LU
    R = {}; le = lambda E, arq: json.load(open(estado.arq_abre(arq), encoding='utf-8')); txt = lambda x: x['texto'] if isinstance(x, dict) else x
    with PC.rascunho():
        for nome, m, abre, marca, conta in _saidas():
            meio = fim = False; feito = 0
            for s in range(1, 25):
                if meio and fim: break
                LU.semente(100 + s); r = quieto(abre, s)
                if not r: continue
                E, eu = r; g = (E['gente'][eu]['marca'].get(marca) or {}).get('luta'); arq = estado.arq_abre(g); ordem = [f"{E['gente'][eu]['nome']}: atacar"]
                # (a) no meio: roda até alguém da casa ficar diferente, e larga
                A = copy.deepcopy(E); p0 = {q: (x['pv'], len(x.get('feridas') or ())) for q, x in A['gente'].items()}; n0 = conta(A); prata = mercado.prata_do_mundo(A); velho = open(arq, encoding='utf-8').read()
                for _ in range(6):
                    S = le(A, g)
                    if S['fim'] or any(f.get('id') in A['gente'] and f['pv'] != A['gente'][f['id']]['pv'] for f in S['L']): break
                    quieto(ato.luta_roda, A, arq, ordem)
                S = le(A, g)
                if S['fim'] or not any(f.get('id') in A['gente'] and f['pv'] != A['gente'][f['id']]['pv'] for f in S['L']):      # (a luta que acaba antes da primeira ferida: o arquivo dela, no meio, com 20 de PV a menos em alguém da casa)
                    A = copy.deepcopy(E); S = json.loads(velho); x = next(f for f in S['L'] if f.get('id') in A['gente']); x['pv'] -= 20; S['r'] = 1; open(arq, 'w', encoding='utf-8').write(json.dumps(S, ensure_ascii=False))
                if not S['fim']: t = quieto(ato.luta_larga, copy.deepcopy(A), arq, 'a cena mudou'); R[f'{nome}, no meio: o `ato.py luta larga` diz com que comando a saída fecha'] = f'{m.__name__}.py larga' in t
                if not S['fim'] and not meio:
                    feridos = [f for f in S['L'] if f.get('id') in A['gente'] and f['pv'] != A['gente'][f['id']]['pv']]; t = txt(quieto(m.larga, A, eu, 'a cena mudou'))
                    if feridos:
                        meio = True; f0 = feridos[0]; R[f'{nome}, no meio: diz o que a luta já fez'] = 'O QUE A LUTA JÁ TINHA FEITO' in t and f"PV {max(0, f0['pv'])} na luta" in t
                        R[f'{nome}, no meio: nada disso entra no estado'] = {q: (x['pv'], len(x.get('feridas') or ())) for q, x in A['gente'].items()} == p0 and conta(A) == n0
                        R[f'{nome}, no meio: a saída e a luta fecham'] = all(l['fim'] for l in A['turno']['lutas']) and not (A['gente'][eu]['marca'].get(marca)) and not estado.valida(A)
                # (b) acabada no arquivo, com o estado sem saber (a máquina caiu entre um e outro): larga, e as contas entram
                open(arq, 'w', encoding='utf-8').write(velho); B = copy.deepcopy(E)
                for _ in range(300):
                    if le(B, g)['fim']: break
                    quieto(ato.luta_roda, B, arq, ordem)
                S = le(B, g); mortos = sum(f['lado'] == 'B' and f['estado'] == 'morto' for f in S['L'])
                if S['fim'] != 'A' or not mortos: open(arq, 'w', encoding='utf-8').write(velho); continue
                fim = True
                for qual, X in (('acabada no arquivo', copy.deepcopy(E)), ('acabada, com as contas por fazer', B)):
                    n0 = conta(X); xp0 = X['gente'][eu].get('experiencia') or 0; nv = X['gente'][eu]['nivel']; prata = mercado.prata_do_mundo(X); t = txt(quieto(m.larga, X, eu, 'a cena mudou')); p = X['gente'][eu]
                    R[f'{nome}, {qual}: as contas entram ({mortos} a menos)'] = 'já tinha ACABADO' in t and conta(X) < n0 and mercado.prata_do_mundo(X) == prata
                    R[f'{nome}, {qual}: a saída e a luta fecham'] = all(l['fim'] and l['fim'] != 'largada' for l in X['turno']['lutas']) and not (p.get('marca') or {}).get(marca) and not estado.valida(X)
                    if qual == 'acabada no arquivo': f = next(x for x in S['L'] if x.get('id') == eu); R[f'{nome}, {qual}: o PV da luta volta'] = p['estado'] != 'vivo' or p['pv'] <= max(1, f['pv']) + 40 * (p['nivel'] - nv) and (len(p.get('feridas') or ()) >= len(f['feridas']) - 1)
            R[f'{nome}: a prova chegou às duas lutas'] = meio and fim
        # o arquivo que se perdeu, e a luta sem razão: como antes
        E, eu = next(r for r in (quieto(_saidas()[0][2], s) for s in range(1, 9)) if r); import caca
        R['sem o porquê, recusa'] = 'diga por que' in (recusa(lambda: caca.larga(E, eu, ' ')) or ''); os.remove(caca._arq(caca.saida(E['gente'][eu]))); t = quieto(caca.larga, E, eu, 'o arquivo se perdeu')['texto']
        R['o arquivo perdido: larga sem a conta'] = 'sem as contas' in t and not caca.saida(E['gente'][eu]) and all(l['fim'] for l in E['turno']['lutas']) and not estado.valida(E)
    return _fim('AC5 LARGAR A SAÍDA', R)


# ---------- AC6 o que a mesa diz do preço ----------
def ac6():
    import provas_unicas as PU, provas_unicas_oficio as PO, mercado, unica_gente as UG, unica_oficio as UO, tabelas_mercado as C, re, math
    R = {}; h = PO.U.HABS['volta_ao_fogo']; num = lambda t: float(t.replace('.', '').replace(',', '.')); import tabelas_atributos as TA
    def praca(k=None, g=0):                                 # a vila de prova, no mundo dos doze (o Carisma e a Astúcia valem)
        E, eu = PO.mundo(k, g) if k else PO.mundo(); E['mundo'].setdefault('oculto', {})[TA.MARCO] = 1
        for q in E['gente'].values(): [q['atributos'].setdefault(x, 50) for x in TA.NOVOS]
        return E, eu
    with PU.rascunho():
        R['a Volta ao Fogo: a ficha fala da conta guardada, e não de quem forjou'] = 'conta guardada' in h['faz'] and 'que ele não forjou' not in h['faz']
        for cat, vem in ((0, 0), (1, 0), (2, 1), (3, 1), (4, 1)):      # sem a conta (a forjada por ele antes da regra, também): a receita, uma categoria abaixo; da Épica para cima, Incomum
            for dele in (True, False):
                E, eu = PO.mundo('volta_ao_fogo', 0); i = nasce(E, eu, 'arma', cat, familia='espada')
                if not dele: E['itens']['itens'][i]['feito_por'] = None
                a = dict(E['gente'][eu]['carga']); t = quieto(UO.ordem, E, eu, 'oficio', ['derrete', i], {}); ganhou = {b: q - a.get(b, 0) for b, q in E['gente'][eu]['carga'].items() if q != a.get(b, 0)}
                R[f"a {T.CATS[cat]} sem a conta{' (dele)' if dele else ''} devolve metal {T.CATS[vem]}, e a mesa diz"] = list(ganhou) == [f'metal:{vem}'] and f'com metal {T.CATS[vem]}' in t
        E, eu = PO.mundo('volta_ao_fogo', 0); i = nasce(E, eu, 'arma', 2, familia='espada'); E['itens']['itens'][i]['obra_levou'] = {'metal:0': 10, 'madeira:0': 2}; a = E['gente'][eu]['carga'].get('metal:0', 0)
        quieto(UO.ordem, E, eu, 'oficio', ['derrete', i], {}); R['com a conta guardada: o metal que entrou'] = E['gente'][eu]['carga']['metal:0'] - a == 4
        # a mesa do mercado: a parte dita é a paga, com a única dentro uma vez só
        for k, usou in ((None, 0), ('boca_de_praca', 0), ('sabor_comercio', 0), ('sabor_comercio', 1)):
            for com, car, ast, nos in ((0, 50, 50, []), (8, 100, 100, ['com_compra']), (6, 100, 100, ['com_compra', 'com_venda']), (6, 100, 100, ['com_compra', 'com_compra2', 'com_mestre'])):
                E, eu = praca(k, 2); p = E['gente'][eu]; p['maestria']['comércio'] = com; p['atributos'].update({'Carisma': car, 'Astúcia': ast}); p['arvore'] = nos
                if usou: p['marca']['unicas'] = {'quantos_faltam': [E['relogio']['dia'], 1]}
                i = nasce(E, eu, 'arma', 1, familia='espada'); l0 = mercado.ver(E, eu)[0]; m = re.search(r'a loja paga ([\d,]+)% do preço pelos bens e ([\d,]+)% do valor pelas peças', l0); it = E['itens']['itens'][i]; ca = mercado.carisma(E, eu)
                pt, pp = mercado.parte_de(E, eu), mercado.parte_peca_de(E, eu, it); teto = mercado.teto_venda(E, eu); nome = f"{k or 'sem única'}{' usada hoje' if usou else ''}, comércio {com}, {len(nos)} nós"
                R[f'{nome}: a parte dita é a que a loja paga'] = bool(m) and abs(num(m[1]) / 100 - pt) < .0006 and abs(num(m[2]) / 100 - pp) < .0006
                R[f'{nome}: a folga aparece quando morde, e só então'] = ('a folga da loja' in l0) == (pt * (1 + ca) > teto + 1e-9)
                R[f'{nome}: a compra se lê direito'] = f"comprar custa {mercado._pct(abs(mercado.compra_vezes(E, eu) - 1))} a {'mais' if mercado.compra_vezes(E, eu) > 1 else 'menos'}" in l0 and '-' not in l0.split('comprar custa', 1)[1][:8]
                R[f"{nome}: a Astúcia só leva a culpa do que é dela"] = ('a sua Astúcia' in l0) == (ast > 50) and ('os seus nós' in l0) == bool(nos)
        # a única que cabe entre a parte da mão e o teto: a folga morde só com ela (era a que a mesa calava)
        E, eu = praca('sabor_comercio', 2); p = E['gente'][eu]; p['maestria']['comércio'] = 6; p['atributos'].update({'Carisma': 100, 'Astúcia': 100}); p['arvore'] = ['com_compra', 'com_compra2', 'manha_compra']; quieta = 'a folga da loja' in mercado.ver(E, eu)[0]
        p['marca']['unicas'] = {'quantos_faltam': [E['relogio']['dia'], 1]}; R['a folga que só morde com a única: a mesa avisa'] = not quieta and 'a folga da loja' in mercado.ver(E, eu)[0]
        # "hoje ela compra até N": N vende, com a única e com o regateio
        for usou, ps in ((0, 0), (1, 0), (0, 2), (1, 2)):
            E, eu = praca('sabor_comercio', 2); p = E['gente'][eu]; lid = p['lugar']; E['lugares'][lid]['estoque']['prata'] = 25; p['carga']['couro:0'] = 200; dia = E['relogio']['dia']
            if usou: p['marca']['unicas'] = {'quantos_faltam': [dia, 1]}
            if ps: p['marca']['regateio'] = dict(lugar=lid, dia=dia, alvo='couro:0', passos=ps)
            t = recusa(mercado.vender, E, eu, 'couro:0', 200) or ''; m = re.search(r'hoje ela compra até ([\d.]+)', t); q = int(m[1].replace('.', '')) if m else 0; prata = mercado.prata_do_mundo(E)
            R[f"a loja sem prata{', com a única' if usou else ''}{', com o regateio' if ps else ''}: o tanto que ela diz comprar, ela compra"] = q > 0 and recusa(mercado.vender, copy.deepcopy(E), eu, 'couro:0', q + 1) is not None and recusa(mercado.vender, E, eu, 'couro:0', q) is None and mercado.prata_do_mundo(E) == prata
    return _fim('AC6 O QUE A MESA DIZ DO PREÇO', R)


# ---------- AC7 a caça: os comandos dos livros, dados de verdade ----------
AQUI = os.path.dirname(os.path.abspath(__file__))
_CRU = ('relogio', 'lugares', 'gente', 'itens', 'turno', 'mundo')
_CRU_NA_TELA = r"\bNone\b|\{'|\bnan\b"        # o que nunca vai à tela: o vazio do programa e o registro como está no arquivo


def _porta(d, cmd, semente=0, limite=60):
    """o comando como o Mestre o dá (`python3 X.py ...`), num processo filho com os módulos já lidos e o dado semeado, por cima do save da pasta d: (o código de saída, o que disse). Guarda-corpos: nada se
    escreve fora de d, e nenhum programa de fora roda (o git, inclusive)"""
    import builtins, runpy, secrets, signal, traceback
    arq = d.rstrip('/') + '.saida'; sys.stdout.flush(); sys.stderr.flush(); pid = os.fork()
    if pid == 0:
        rc = 0
        try:
            h = os.open(arq, os.O_CREAT | os.O_TRUNC | os.O_WRONLY, 0o644); os.dup2(h, 1); os.dup2(h, 2)
            sys.stdout = io.TextIOWrapper(io.FileIO(1, 'w', closefd=False), encoding='utf-8', write_through=True); sys.stderr = io.TextIOWrapper(io.FileIO(2, 'w', closefd=False), encoding='utf-8', write_through=True)
            os.environ['MOTOR10_MUNDO'] = d; os.chdir(AQUI); r = random.Random(f'{semente}|' + '|'.join(cmd)); secrets.randbelow = r.randrange
            class SR(random.Random):
                def __init__(s, *a): super().__init__(r.random())
            random.SystemRandom = SR; abre0 = builtins.open; raiz = os.path.abspath(d) + os.sep
            def abre(f, mode='r', *a, **k):
                if isinstance(f, (str, os.PathLike)) and any(c in mode for c in 'wax+') and not os.path.abspath(os.fspath(f)).startswith(raiz): raise PermissionError(f'a prova não deixa escrever fora do save: {f}')
                return abre0(f, mode, *a, **k)
            def nao(*a, **k): raise PermissionError('a prova não roda programa de fora')
            builtins.open = abre; subprocess.run = subprocess.Popen = subprocess.call = subprocess.check_output = subprocess.check_call = nao; os.system = nao
            def tempo(*a): raise TimeoutError(f'passou de {limite} segundos')
            signal.signal(signal.SIGALRM, tempo); signal.alarm(limite); sys.argv = list(cmd)
            try: runpy.run_path(os.path.join(AQUI, cmd[0]), run_name='__main__')
            except SystemExit as x:
                rc = x.code if isinstance(x.code, int) else 0 if x.code is None else 1
                if isinstance(x.code, str): sys.stderr.write(x.code + '\n')
            except BaseException: traceback.print_exc(); rc = 1
            sys.stdout.flush(); sys.stderr.flush()
        except BaseException: rc = 99
        finally: os._exit(rc & 0xff)
    _, st = os.waitpid(pid, 0); return os.waitstatus_to_exitcode(st), open(arq, encoding='utf-8', errors='replace').read()


class _Mesa:
    """uma mesa parada numa pasta: dá um comando e volta ao que era"""
    def __init__(s, d, E): s.d = d; quieto(estado.grava, E); os.makedirs(os.path.join(d, 'lutas'), exist_ok=True); os.makedirs(os.path.join(d, 'saidas'), exist_ok=True); s.g = s.le()
    def le(s):
        x = {}
        for raiz, _, fs in os.walk(s.d):
            for f in fs: p = os.path.join(raiz, f); x[p] = open(p, 'rb').read()
        return x
    def cru(s, x): return {p: b for p, b in x.items() if os.path.basename(p).rsplit('.', 1)[0] in _CRU + ('eventos',) or os.sep + 'lutas' + os.sep in p}
    def da(s, cmd, semente=0, volta=True):
        """(rc, o que disse, mudou o save?)"""
        rc, t = _porta(s.d, cmd, semente); x = s.le(); mudou = s.cru(x) != s.cru(s.g)
        if volta:
            for p, b in x.items():
                if p not in s.g: os.remove(p)
                elif b != s.g[p]: open(p, 'wb').write(s.g[p])
            for p in s.g:
                if p not in x: open(p, 'wb').write(s.g[p])
        else: s.g = x
        return rc, t, mudou


_FONTE = {}
def _cru(script, t):
    """a primeira linha da tela com o registro cru ('' se nenhuma). A linha que está escrita assim mesmo no script é a ajuda dele (`nome=None` numa assinatura), e não conta"""
    import re
    if script not in _FONTE: _FONTE[script] = open(os.path.join(AQUI, script), encoding='utf-8').read()
    return next((l.strip() for l in t.splitlines() if re.search(_CRU_NA_TELA, l) and l.strip() not in _FONTE[script]), '')


def _palavras():
    """cada `x.py palavra` que os livros do Mestre e as falas do motor mandam digitar: {(script, palavra)}"""
    import re
    P = set(); arqs = ['GUIA_MUNDO.md', 'LEIA.md', 'REGRAS.md'] + [f for f in sorted(os.listdir(AQUI)) if f.endswith('.py') and not f.startswith(('provas', 'vila_teste', 'gera'))]
    for a in arqs:
        for m in re.finditer(r'`(?:python3 )?([a-z0-9_]+\.py) ([a-zà-ú_]+)', open(os.path.join(AQUI, a), encoding='utf-8').read()):
            if not m[1].startswith(('provas', 'gera', 'vila_teste')) and m[2] != 'git': P.add((m[1], m[2]))
    return sorted(P)


def _rico(E, pid):
    """a pessoa com um pouco de tudo: o comando torto passa da primeira recusa e chega à conta"""
    estado.aplica(E, 'mestre', [['pessoa', pid, 'moedas', 'soma', 3000]] + [['pessoa', pid, 'carga.' + b, 'soma', 40] for b in ('metal:0', 'metal:1', 'madeira:0', 'erva:0', 'couro:0', 'osso:0', 'comida', 'cura:0', 'mana:0', 'tocha')]
                  + [['pessoa', pid, 'maestria.' + c, 'poe', 6] for c in ('forja', 'couro', 'encanto', 'alquimia', 'comércio', 'cura', 'coleta', 'caça', 'manha')] + [['pessoa', pid, 'feitico', 'aprende', x] for x in ('cura', 'acender', 'seta')], texto='a prova')


def ac7(n):
    import re, provas_unicas as PU, turno, unica_gente, unica_oficio, unica_luta, unica, classe, dons, habilidade, fala, missoes, caixa, rivais, contrato, manha, regiao, noticias, fio, viagem, caca, masmorra, mercado, alquimia, encanto      # (lidos aqui: o filho não os lê outra vez)
    P = _palavras(); r = random.Random(7); mau = []; k = 0; sem = []
    with PU.rascunho() as raiz:
        d = os.path.join(raiz, 'mesa'); os.makedirs(d); os.environ['MOTOR10_MUNDO'] = d; E, pid = mundo(); _rico(E, pid); m = _Mesa(d, E)
        T_ = [([s, w], 'sozinho') for s, w in P] + [([s, w, 'quem=ninguem'], 'a pessoa que não existe') for s, w in P]
        tortos = [([s, w] + x, 'torto') for s, w in P for x in ([''], ['abc'], ['-1'], ['0'], ['i9999'], ['99999999'], ['abc', ''], ['comida', '-1'], ['comida', '99999999'], [pid, 'abc'], ['abc', 'abc', 'abc'], ['passos=', 'dureza=', 'blocos=x'])]
        T_ += r.sample(tortos, min(len(tortos), 6 * n))
        for cmd, como in T_:
            if not os.path.exists(os.path.join(AQUI, cmd[0])): sem.append(cmd[0]); continue
            rc, t, mudou = m.da(cmd); k += 1
            if 'Traceback (most recent' in t or rc in (99, -9): mau.append(f"`{' '.join(cmd)}`: erro de programa ({t.strip().splitlines()[-1][:90] if t.strip() else rc})")
            elif _cru(cmd[0], t): mau.append(f"`{' '.join(cmd)}`: registro cru na tela ({_cru(cmd[0], t)[:80]})")
            elif rc != 0 and mudou: mau.append(f"`{' '.join(cmd)}`: recusou e mudou o save")
            elif como == 'sozinho' and (t.count('python3 ') > 5 or t.startswith(cmd[0] + ' — ')) and not re.search(rf"['\"]{cmd[1]}['\"]", _FONTE.setdefault(cmd[0], open(os.path.join(AQUI, cmd[0]), encoding='utf-8').read())): mau.append(f"`{' '.join(cmd)}`: o livro manda digitar o que o script não conhece")
        os.environ['MOTOR10_MUNDO'] = raiz
    R = {f"{k} comandos ({len(P)} palavras)" + (f": {len(mau)} maus: " + '; '.join(mau[:12]) if mau else ''): not mau, 'todo script escrito existe' + (': ' + ', '.join(sorted(set(sem))) if sem else ''): not sem}
    return _fim(f'AC7 OS COMANDOS DOS LIVROS ({k} comandos, {len(P)} palavras)', R)


# ---------- AC8 a palavra na boca ----------
def ac8():
    import provas_unicas as PU, tabelas_mundo as M, unica_gente
    R = {}
    with PU.rascunho():
        for g in (0, 1, 2):
            c = PU._Cena('palavra_na_boca', g); E = c.E
            E['relogio'].update(bloco=2)      # (de manhã)
            t = c.manda('magia_mundo', 'guarda seta'); m = unica_gente._u(c.p, 'boca'); vale = []
            for b in range(2, M.BLOCOS_DIA + 3):
                E['relogio'].update(dia=E['relogio']['dia'] + (b == M.BLOCOS_DIA), bloco=b % M.BLOCOS_DIA); vale.append(unica_gente._vale(E, m))
            fim = M.BLOCOS_DIA - 2; R[f"degrau {g}: guardada de manhã, vale os blocos todos do dia"] = all(vale[:fim]); R[f'degrau {g}: depois que o outro dia clareia, {"acabou" if g == 0 else "ainda vale até a hora em que foi guardada"}'] = vale[-1] is (g > 0) if g == 0 else vale[fim]
            R[f'degrau {g}: a frase diz quanto dura'] = PU.U.HABS['palavra_na_boca']['numeros'][PU.U.GRAUS[g]]['dura'] in t
    return _fim('AC8 A PALAVRA NA BOCA DURA O DIA', R)


# ---------- AC9 a arena: as ordens que a mesa oferece, dadas de verdade ----------


def _na_arena(k, s, r, mau):
    """uma luta com quem tem a única k (semente s): anota em `mau` o que não podia acontecer; devolve quantas ordens deu"""
    import re, traceback, provas_unicas_oficio as PO, agora, ato, tabelas_magia as TM
    diz = lambda tipo, od, x: mau.append(f"{tipo} [{k}, semente {s}] `{od}`: {str(x)[:140]}")
    E, eu = PO.mundo(k, r.choice((0, 1, 2))); p = E['gente'][eu]; nm = p['nome']; d = os.path.join(estado.pasta(), 'lutas'); os.makedirs(d, exist_ok=True); cen, arq = os.path.join(d, 'c.json'), os.path.join(d, f'l{s}.json')
    mais = [['pessoa', eu, 'carga.' + b, 'soma', 3] for b in ('cura:0', 'fôlego:0', 'antídoto:0')] + ([['pessoa', eu, 'feitico', 'aprende', x] for x in r.sample(sorted(TM.FEITICOS), 5) if x not in (p.get('feiticos') or [])] if r.random() < .5 else [])
    estado.aplica(E, 'mestre', mais, texto='a prova'); luta.semente(s); com = [i for i, q in E['gente'].items() if i != eu and q.get('estado') == 'vivo' and q.get('lugar') == p['lugar'] and not q.get('crianca')][:r.choice((0, 1, 2))]
    B = [dict(nome=x, nivel=r.choice((3, 30, 90, 160)), veste=dict(arma=[r.choice(('espada', 'arco', 'machado', 'lança', 'adaga')), 'Comum'], armadura=[r.choice(('couro', 'malha', 'placa')), 'Comum'])) for x in ('Rufo', 'Tato', 'Beto', 'Caco')[:r.randint(1, 4)]]
    json.dump(dict(inicio=r.choice(('longe', 'perto', 'colado')), luz=r.random() < .8, A=[dict(id=eu, controla=True)] + [dict(id=x) for x in com], B=B), open(cen, 'w')); quieto(ato.luta_nova, E, cen, arq); n = 0; arq = estado.arq_abre(E['turno']['lutas'][-1]['arq'])
    for _ in range(25):
        S = json.load(open(arq)); f = luta.por_nome(S, nm)
        if S['fim']: break
        ods = [o['ordem'] for o in agora.opcoes(S, f) if o['pode'] and o['ordem']] if f['estado'] == 'pe' else []; minhas = [o for o in ods if o.startswith('fazer')]
        o = r.choice(minhas) if minhas and r.random() < .75 else r.choice(ods) if ods and r.random() < .6 else 'atacar'; oferecida = o in ods
        if oferecida and r.random() < .3 and 'sempre' not in o: o += ' sempre'; oferecida = False
        leva = ([f'{nm}: {o}'] + ([f"{nm}: {r.choice(['atacar', 'atacar agressiva', 'segurar', 'recuar', 'folego'] + ods)}"] if r.random() < .3 else [])) if f['estado'] == 'pe' else []; n += 1
        try: out = quieto(ato.luta_roda, E, arq, leva)
        except SystemExit as x:
            if oferecida and len(leva) == 1: diz('oferecida e recusada', o, x)
            quieto(ato.luta_roda, E, arq, []); continue
        except Exception as x: diz('erro de programa', ' + '.join(leva), f'{type(x).__name__}: {x} ({traceback.format_exc().splitlines()[-3].strip()[:90]})'); return n
        cru = next((l for l in out.splitlines() if re.search(_CRU_NA_TELA, l)), None)
        if cru: diz('cru na tela', ' + '.join(leva), cru)
    P = estado.valida(E)
    if P: diz('save torto', o, P[0])
    return n


def ac9(n):
    import re, provas_unicas as PU, provas_unicas_oficio as PO, tabelas_unicas as U
    R = {}; mau = []; ordens = 0; ks = [k for k, u in U.HABS.items() if u.get('luta_numeros') or re.search(r'fazer|sem |atacar|luta', (u.get('ordem') or '') + (u.get('luta_extra') or ''))]
    with PU.rascunho():
        for od in ('atacar', 'fazer bolsa em Rufo sempre'):
            c = _Vida.__new__(_Vida); c.E, c.eu = PO.mundo('quanto_te_pagam', 1)
            try: t = PU._briga(c, (od,) * 8, B=[dict(nome='Rufo', nivel=3, veste=dict(arma=['espada', 'Comum']))], seed=1)
            except Exception as x: t = f'{type(x).__name__}: {x}'
            R[f"o Quanto te Pagam, `{od}`: a luta vai ao fim e volta ao estado"] = 'VOLTOU AO ESTADO' in t
        for s in range(n):
            r = random.Random(s); k = ks[(s * 7) % len(ks)]
            try: ordens += _na_arena(k, s, r, mau)
            except Exception as x: mau.append(f'erro de programa [{k}, semente {s}]: {type(x).__name__}: {x}')
    R[f"{n} lutas, {ordens} ordens" + (f": {len(mau)} más: " + ' · '.join(mau[:6]) if mau else '')] = not mau
    return _fim(f'AC9 A ARENA ({n} lutas, {ordens} ordens)', R)


# ---------- AC10 o que se gastava à toa, calado ----------
def ac10():
    import alquimia, nivel, mercado, provas_unicas as PU
    from provas_manha import dado_posto
    R = {}
    with PU.rascunho():
        E0, pid = mundo(); _rico(E0, pid)
        for cat, m in ((0, 2), (0, 30), (0, 60), (1, 2), (1, -10)):      # a gazua não leva efeito: nascia com "2 por escolher", e nenhum comando os deixava escolher
            E = copy.deepcopy(E0)
            with dado_posto([m]): F = quieto(oficio.forjar, E, pid, oficio.molde('gazua', cat))
            it = E['itens']['itens'][F['item']]; R[f"a gazua {T.CATS[cat]} forjada com {m:+d}: sem efeito por escolher, e a mesa diz"] = not it.get('efeitos_livres') and not it.get('cheios_livres') and 'a gazua não leva efeito' in F['texto'] and 'por escolher' not in F['texto']
        E = copy.deepcopy(E0); p = E['gente'][pid]; p['maestria']['forja'] = 8
        with dado_posto([30]): F = quieto(oficio.forjar, E, pid, oficio.molde('arma', 0, familia='espada'))
        R['a espada forjada com a mesma sobra continua com o que escolher'] = E['itens']['itens'][F['item']].get('efeitos_livres') == 2
        # a poção de Mana em quem está com a Mana cheia: recusa, e nada se gasta; em quem não está, bebe-se
        E = copy.deepcopy(E0); p = E['gente'][pid]; mx = estado.mana_max(p); p['mana'] = mx; tinha = p['carga']['mana:0']; t = recusa(alquimia.beber, E, pid, 'mana:0') or ''
        R['a poção de Mana, com a Mana cheia: recusa, diz por quê e fica na bolsa'] = 'Mana cheia' in t and E['gente'][pid]['carga']['mana:0'] == tinha and not estado.hoje(E, E['gente'][pid], 'doses')
        E['gente'][pid]['mana'] = mx - 1; quieto(alquimia.beber, E, pid, 'mana:0'); p = E['gente'][pid]; R['com um a menos, bebe-se'] = p['carga']['mana:0'] == tinha - 1 and estado.mana(p) == mx
        # o ponto que o Mestre deu, sem trio escrito: vale em qualquer atributo, e a linha do nível diz (saía "por pôr: 2 ()")
        E = copy.deepcopy(E0); estado.aplica(E, 'mestre', [['pessoa', pid, 'pontos', 'soma', 2]], texto='a prova'); p = E['gente'][pid]; L = nivel.linha(E, pid)
        R['o ponto sem trio: a linha diz onde ele cabe'] = nivel.pendentes(p) == [None, None] and 'PONTOS POR PÔR: 2' in L and '()' not in L and 'qualquer' in L
        a0 = p['atributos']['Percepção']; quieto(nivel.poe, E, pid, 'Percepção'); p = E['gente'][pid]; R['e nele cabe'] = p['atributos']['Percepção'] == a0 + 1 and nivel.pontos(p) == 1
        R['a conta do preço de um número sem tamanho: uma frase, e não a máquina presa'] = '10.000' in (recusa(mercado.diz_preco, E, pid, 'comida', 99999999) or '') and recusa(mercado.diz_preco, E, pid, 'comida', 10000) is None
        R['o save inteiro'] = not estado.valida(E)
        # (o jogador de guerra) a ferida grave: a MESA diz o que ela faz, e não manda ao curandeiro que a recusa; e o `eu` que a tela escreve é o personagem de agora, não o que morreu com esse id
        import turno
        E = copy.deepcopy(E0); k = next(q for q in E['gente'] if q != pid and E['gente'][q].get('lugar') == E['gente'][pid]['lugar'] and E['gente'][q].get('estado') == 'vivo'); E['gente'][k].setdefault('maestria', {})['cura'] = 2; E['gente'][k]['nivel'] = 10      # (o velho, do nível 25 em diante, trata também a grave)
        estado.aplica(E, 'mestre', [['ferida', pid, 'abre', 'pernas', True], ['ferida', pid, 'abre', 'braços', False]], texto='a prova'); L = turno.mesa(E).split('\n'); fe = [x for x in L if x.startswith('Ferida')]; cu = [x for x in L if E['gente'][k]['nome'] in x and re.search('tratam? ferida', x)]
        R['a MESA diz o que a ferida faz'] = len(fe) == 2 and 'pernas · na luta, não sai do lugar (' in fe[0] and 'braços · −2 no acerto (' in fe[1]; R['e diz que a grave o curandeiro daqui não trata'] = bool(cu) and all('grave, não' in x.lower() for x in cu) and 'pede mão de cura de Treinado' in (recusa(magia_mundo.tratar, E, k, pid) or '')
        E['gente']['eu_2'] = dict(copy.deepcopy(E['gente'][pid])); E['gente']['eu'] = dict(copy.deepcopy(E['gente'][pid]), estado='morto'); E['gente']['eu'].pop('jogador', None); vivo = estado.eu_dito(E0, ['', 'eu'], {})[0][1]; R['o `eu` da tela é o personagem de agora'] = estado.eu(E) == 'eu_2' and estado.eu_dito(E, ['', 'eu'], {})[0][1] == 'eu_2' and estado.eu_dito(E, ['', 'eu_2'], {})[0][1] == 'eu_2' and vivo == estado.eu(E0)
    return _fim('AC10 O QUE SE GASTAVA À TOA', R)


# ---------- AC11 a mesa só oferece o que aceita ----------
_TELAS = [['turno.py', 'abre', 'inteira']] + [[x + '.py', 'ver'] for x in ('mercado', 'missoes', 'oficio', 'magia_mundo', 'arvore', 'habilidade', 'unica', 'dons', 'caca', 'masmorra', 'nivel', 'alquimia', 'classe', 'contrato', 'talento')]


def _oferecidos(t):
    """os comandos que a tela escreve inteiros entre crases (sem palavra por preencher), como se digitam"""
    import re
    buraco = re.compile(r'(?<![\w=])[A-ZÁÉÍÓÚÂÊÔÃÕÇ_]{2,}(?![\w])|=ID|Nome:|\.\.\.|…|[\[\]|<>]|\bN\b|\bX\.py'); out = []
    for c in re.findall(r'`([^`\n]+)`', t):
        c = c.strip().removeprefix('python3 ')
        if re.match(r'[a-z0-9_]+\.py\b', c) and not buraco.search(re.sub(r'"[^"]*"', '""', c)) and ' git' not in c:
            out.append([a or b for a, b in re.findall(r'"([^"]*)"|(\S+)', re.sub(r'(\w+=)"([^"]*)"', lambda m: '"' + m[1] + m[2] + '"', c))])
    return out


def ac11(n):
    import provas_unicas as PU
    mau = []; k = 0; vidas = (('guarda', 0, 0), ('torre', 5, 0), ('forja', 5, 2), ('rua', 0, 2), ('caça', 5, 2))
    with PU.rascunho() as raiz:
        for i, (molde, fome, comida) in enumerate(vidas[:max(3, n // 15)]):
            d = os.path.join(raiz, f'v{i}'); os.makedirs(d); os.environ['MOTOR10_MUNDO'] = d; E, pid = mundo(berco=_berco(molde), build='a'); p = E['gente'][pid]
            estado.aplica(E, 'mestre', [['pessoa', pid, 'fome', 'soma', fome - p['corpo']['fome']]] * (fome != p['corpo']['fome']) + [['pessoa', pid, 'carga.comida', 'soma', comida - p['carga'].get('comida', 0)]] * (comida != p['carga'].get('comida', 0)) + [['pessoa', pid, 'moedas', 'soma', 50]], texto='a prova')
            m = _Mesa(d, E); vistos = []
            for tela in _TELAS:
                rc, t, mudou = m.da(tela)
                if rc or 'Traceback (most recent' in t: mau.append(f"[{molde}] `{' '.join(tela)}`: {(t.strip().splitlines() or [rc])[-1][:120]}")
                for c in _oferecidos(t):
                    if c in vistos: continue
                    vistos.append(c); rc, t2, mudou = m.da(c); k += 1
                    if rc or 'Traceback (most recent' in t2 or t2.count('python3 ') > 5 and len(c) > 1: mau.append(f"[{molde}, fome {fome}, comida {comida}] `{' '.join(tela)}` oferece `{' '.join(c)}`: {'a ajuda do script' if not rc else (t2.strip().splitlines() or [rc])[-1][:140]}")
        os.environ['MOTOR10_MUNDO'] = raiz
    R = {f"{k} comandos oferecidos inteiros" + (f": {len(mau)} maus: " + '; '.join(mau[:8]) if mau else ''): not mau, 'a mesa oferece alguma coisa': k >= 20}
    return _fim(f'AC11 A MESA SÓ OFERECE O QUE ACEITA ({k} comandos)', R)


# ---------- AC12 de fora de casa ----------
def ac12():
    import re, caca, masmorra, viagem, regiao, luta as LU, provas_unicas as PU, tabelas_regiao as RG
    E0, pid = mundo(berco=_berco('rua'), build='a'); casa = next(l for l in E0['lugares'] if E0['lugares'][l].get('pop') and caca.ermos(E0, l) and masmorra.masmorras(E0, l) and regiao.estradas(E0, l)); ermo = caca.ermos(E0, casa)[0]
    estado.aplica(E0, 'mestre', [['pessoa', pid, 'lugar', 'poe', casa], ['pessoa', pid, 'carga.tocha', 'soma', 3], ['pessoa', pid, 'moedas', 'soma', 50]], texto='a prova')
    def cacada():
        for s in range(1, 40):
            LU.semente(s); E = copy.deepcopy(E0); quieto(caca.sair, E, pid, ermo, None, 1)
            if caca.saida(E['gente'][pid]): return E
    def descida(): E = copy.deepcopy(E0); quieto(masmorra.descer, E, pid, masmorra.masmorras(E, casa)[0], luz='tocha', quem_luz=pid); return E
    def estrada():
        E = copy.deepcopy(E0); e, o = regiao.estradas(E, casa)[0]; base, bicho = dict(RG.VIAGEM['base']), RG.VIAGEM['bicho']; RG.VIAGEM['base'] = {1: 1.0, 2: 1.0, 3: 1.0}; RG.VIAGEM['bicho'] = 0.0
        try: estado.aplica(E, 'mestre', [['lugar', e, 'bando', 'poe', 3], ['estoque', e, 'prata', 'soma', 30]], texto='a prova'); quieto(viagem.ir, E, pid, o)
        finally: RG.VIAGEM['base'] = base; RG.VIAGEM['bicho'] = bicho
        return E
    R = {}; mau = []; k = ofer = 0
    with PU.rascunho() as raiz:
        for nome, abre, marca in (('na caçada', cacada, 'caca'), ('na descida', descida, 'masmorra'), ('na estrada', estrada, 'viagem')):
            d = os.path.join(raiz, 'fora_' + marca); os.makedirs(d, exist_ok=True); os.environ['MOTOR10_MUNDO'] = d; E = abre(); R[f'{nome}: a saída está aberta'] = isinstance((E['gente'][pid].get('marca') or {}).get(marca), dict); m = _Mesa(d, E); vistos = []
            outro = next(q for q in E['gente'] if q != pid and E['gente'][q].get('lugar') == casa); longe = regiao.estradas(E, casa)[0][1]; peca = next((i for i, x in E['itens']['itens'].items() if x.get('dono') == pid), 'i0001')
            for c in (f'caca.py sair {ermo}', f'caca.py sair {ermo} blocos=1', f'caca.py coletar madeira:0 {ermo}', 'caca.py segue', 'caca.py atacar', 'caca.py volta', 'masmorra.py descer luz=tocha', 'masmorra.py sair', 'masmorra.py recuar', 'masmorra.py procurar', f'viagem.py ir {longe}', 'viagem.py segue',
                      'viagem.py acampa 1', 'ato.py dormir 1', 'ato.py comer', 'ato.py comer carga', 'ato.py trabalhar 1', 'ato.py treinar 1 espada', 'ato.py descansar 1', 'ato.py esperar 1', 'oficio.py forjar arma adaga Comum', 'oficio.py jornal 1', f'oficio.py consertar {peca}', 'encanto.py jornal 1',
                      'alquimia.py fazer cura Comum', 'mercado.py ver', 'mercado.py comprar comida 1', f'mercado.py vender {peca}', f'magia_mundo.py estudar seta com={outro} blocos=1', f'fala.py conta {outro} pequeno', 'missoes.py ver', 'contrato.py ver', f'gente.py ver {outro}', 'cura.py ver', 'turno.py abre'):
                rc, t, mudou = m.da(c.split()); k += 1; l = next((x for x in t.splitlines() if re.search(r'efeito \[', x)), '') or _cru(c.split()[0], t)
                if 'Traceback (most recent' in t or rc in (99, -9): mau.append(f"{nome}, `{c}`: erro de programa ({t.strip().splitlines()[-1][:90] if t.strip() else rc})")
                elif l: mau.append(f"{nome}, `{c}`: registro cru na tela ({l[:80]})")
                elif rc and mudou: mau.append(f"{nome}, `{c}`: recusou e mudou o save")
                if not c.endswith(('atacar', 'abre')):        # (a conferência) e o que a frase oferece ali, ali se aceita (diante do bicho, a vila oferecia `caca.py volta`, que se recusava; `atacar` oferece o que vem DEPOIS da luta)
                    for o in _oferecidos(t):
                        if o not in vistos: vistos.append(o); r2, t2, _ = m.da(o); ofer += 1; r2 and mau.append(f"{nome}, `{c}` oferece `{' '.join(o)}`, que se recusa: {(t2.strip().splitlines() or [''])[-1][:110]}")
            if marca != 'masmorra': m.da([marca + '.py', 'atacar'], volta=False); g = estado.carrega()['gente'][pid]['marca'][marca].get('luta') or 'nenhuma'; rc, t, _ = m.da(['ato.py', 'luta', 'larga', g, 'a', 'cena', 'mudou']); R[f'{nome}: `ato.py luta larga LUTA.json a cena mudou`, a razão inteira, e como a saída se fecha' + ('' if not rc else f': {t.strip()[-160:]}')] = not rc and '(a cena mudou)' in t and f'{marca}.py larga' in t
            rc, t, _ = m.da([marca + '.py', 'larga', 'a', 'cena', 'mudou'], volta=False); ev = open(os.path.join(d, 'eventos.jsonl'), encoding='utf-8').read()      # (a conferência) a razão sem aspas: guardava só a primeira palavra, ou recusava
            R[f'{nome}: `{marca}.py larga a cena mudou` fecha, e guarda a razão inteira' + ('' if not rc and 'a cena mudou' in ev else f': {t.strip()[-160:]}')] = not rc and 'a cena mudou' in ev and not isinstance((estado.carrega()['gente'][pid].get('marca') or {}).get(marca), dict)
        os.environ['MOTOR10_MUNDO'] = raiz
    R[f"{k} comandos, e {ofer} que as frases deles oferecem" + (f": {len(mau)} maus: " + '; '.join(mau[:8]) if mau else '')] = not mau
    E = estrada(); v = E['gente'][pid]['marca']['viagem']; a = recusa(viagem.segue, E, pid) or ''; v['encontro'] = dict(tipo='bicho', especie='lobo', n=2, viu='eles', escuro=False); b = recusa(viagem.segue, E, pid) or ''
    R['na estrada, o pedágio só se oferece ao bando: diante do bicho, atacar ou fugir'] = 'viagem.py pagar' in a and 'pagar' not in b and 'viagem.py atacar' in b and 'pedágio' in (recusa(viagem.pagar, E, pid) or '')
    # (o jogador de guerra) a caça não tranca a estrada; a fera, sim, e a conta da fuga vai à tela antes do dado; quem anda só não é "vocês"
    lobo = viagem.le(E, pid); v['encontro'] = dict(tipo='bicho', especie='corça', n=2, viu='eles', escuro=False); c = viagem.le(E, pid); f0 = v['feitos']; s = quieto(viagem.segue, E, pid); v2 = (E['gente'][pid].get('marca') or {}).get('viagem') or {}
    R['diante do lobo, a tela diz a conta da fuga e o que ela custa'] = bool(re.search(r'viagem.py fugir` \(a sua Agilidade, 2d20 \+ .+, contra \d+, \d+%: passando, é a volta a .+; falhando, a luta começa, e pega você desprevenido\)', lobo)) and 'viagem.py segue' not in lobo
    R['a corça não barra a estrada: `viagem.py segue` passa por ela, e ela some no mato'] = '`viagem.py segue` (é caça' in c and '2 corças (viram você primeiro)' in c and 'some no mato (2 corças)' in s and (v2.get('encontro') or {}).get('especie') != 'corça' and estado.valida(E) == []
    # o bando que fecha o caminho: as armas que a tela diz são as que a luta traz (dizia "espada ou lança" de quem vinha de arco), e o preço de perder o campo vai dito antes
    iguais = arcos = 0
    for s in range(6):
        E = estrada(); E['relogio']['dia'] += s; t = viagem.le(E, pid); dito = {a: int(q) for q, a in re.findall(r'(\d+) de (\w+)', re.search(r'nível perto de \d+; (.+?); em couro', t).group(1))}; quieto(viagem.atacar, E, pid)
        S = json.load(open(estado.arq_abre(viagem.minha(E, pid)['luta']), encoding='utf-8')); ar = [S['itens'][f['arma']['item']]['familia'] for f in S['L'] if f['lado'] == 'B']; iguais += dito == {a: ar.count(a) for a in ar} and 'metade da sua prata' in t; arcos += 'arco' in ar
    R[f'o bando da estrada traz as armas que a tela diz ({iguais} de 6, {arcos} com arco)'] = iguais == 6 and arcos > 0; v = E['gente'][pid]['marca']['viagem']; a = viagem.ver(E, pid); v['fase'] = 'anda'
    R['no meio da estrada, `viagem.py ver` diz o próximo passo'] = '`viagem.py luta' in a and '`viagem.py segue`' in viagem.ver(E, pid) and '(anda)' not in viagem.ver(E, pid)
    # o lugar a duas estradas: a recusa diz por onde se vai, com o primeiro passo que a estrada aceita; e a pista do fio, que aponta longe, diz o mesmo
    import fio, peso
    E = copy.deepcopy(E0); quieto(peso.entrada, E); longe = next(k2 for k2, n in regiao.saltos(E, casa).items() if n == 2 and regiao.povoado(E, k2)); t = recusa(viagem.ir, E, pid, longe) or ''; m = re.search(r'vai-se por (.+), (\d+) blocos de estrada \(`viagem.py ir (\w+)`\)', t)
    R['o lugar a duas estradas: por onde se vai, quantos blocos e o primeiro passo'] = bool(m) and viagem._destino(E, casa, m.group(3))[0] is not None and m.group(1) == E['lugares'][m.group(3)]['nome']
    F = fio.de(E, pid); F['camadas'][F['abertas']] = dict(k='investiga', onde=longe, contra=20); v = fio.ver(E, pid); F['camadas'][F['abertas']]['onde'] = casa; R['a pista do fio diz o caminho, e cala no lugar dela'] = bool(m) and m.group(0)[1:] in v and 'Vai-se' not in fio.ver(E, pid)
    m = re.search(r'`fio.py investigar` \(1 bloco; Percepção contra (\d+): (\d+)%', fio.ver(E, pid)); D = copy.deepcopy(E); import teste, atributos; deu = sum(teste.rola(D, 'x', 'Percepção', int(m.group(1)), mais=atributos.por_cima(D, D['gente'][pid], 'Inteligência'), quem=pid)['passou'] for _ in range(2000)) / 20 if m else -99
    R[f'e no lugar dela diz a ordem e a chance, a do dado ({m.group(2) if m else 0}% contra {deu:.0f}%), e a MESA também'] = bool(m) and abs(int(m.group(2)) - deu) < 4 and 'fio.py investigar' in fio.voce(E)[0]
    return _fim(f'AC12 DE FORA DE CASA ({k} comandos)', R)


# ---------- AC13 a conferência: o que quem não construiu achou, jogando ----------
def ac13():
    import re, mercado, unica_gente as UG, tabelas_mundo as M, tabelas_atributos as TA, provas_unicas as PU, provas_unicas_oficio as PO
    R = {}; num = lambda t: float(t.replace('.', '').replace(',', '.'))
    # o nó do tratar: a árvore diz os dias que o tratamento dá de verdade (dizia "+50% de dias de repouso a menos", e é meio dia)
    E0, pid = mundo(); _rico(E0, pid); p = E0['gente'][pid]; p['maestria']['cura'] = 8; p['moedas'] = 500; p['arvore'] = []; q = next(i for i, x in E0['gente'].items() if i != pid and x['estado'] == 'vivo' and x['lugar'] == p['lugar'])
    estado.aplica(E0, 'mestre', [['ferida', q, 'abre', 'braços', False], ['ferida', q, 'abre', 'pernas', False], ['pessoa', pid, 'carga.remédio', 'soma', 3]], texto='a prova'); mau = []; dias = {}
    for k in [None] + [k for k, n in arvore.NOS.items() if any(e[1] == 'tratar' for e in n['ef'])]:
        E = copy.deepcopy(E0); E['gente'][pid]['arvore'] = [k] if k else []; m = re.search(r'ganham ([\d,]+) dia', quieto(magia_mundo.tratar, E, pid, q)); dias[k] = num(m[1]) if m else -1; d = dias[k] - dias[None]
        if k and not (d > 0 and ('+meio dia de repouso' if d == .5 else f'+{d:g} dia') in arvore._ef_diz(arvore.NOS[k])): mau.append(f"{k}: dá {d:g} dia, e a árvore diz {arvore._ef_diz(arvore.NOS[k])!r}")
    R[f"os {len(dias) - 1} nós do tratar dizem os dias que dão" + (': ' + '; '.join(mau[:3]) if mau else '')] = not mau and len(dias) > 5
    # o talento que tranca: antes de aparecer (20 blocos no caminho), só o Mestre sabe (10.6), e a tela da árvore o marca; depois, vai à mesa
    E = copy.deepcopy(E0); y = E['gente'][pid]; y['arvore'] = []; y['talento'] = {'fio': -2}; y['maestria'] = {'espada': 4}; y['habilidades'] = {}; v = []
    for blocos in (0, 40):
        y['treino'] = {'espada': blocos}; y['marca'] = {k: x for k, x in (y.get('marca') or {}).items() if k != 'talento_base'}; v.append([l.strip() for a in A.ARVORES for l in arvore.ver_arvore(y, a).splitlines() if ' tranca: ' in l])
    R['a árvore não conta à mesa o talento escondido (só o Mestre lê), e conta o que já apareceu' + ('' if v[0] and v[1] else ': sem linha nenhuma')] = bool(v[0]) and all(l.startswith('SÓ O MESTRE') for l in v[0]) and bool(v[1]) and not any(l.startswith('SÓ O MESTRE') for l in v[1])
    # o nó de ofício muda a conta que decide a obra do ofício dele (a Medida Funda e o Traço Largo davam prumo, que a leva e a gravação não leem: não faziam nada)
    p = E0['gente'][pid]; mau = []; n = 0
    for k, no in arvore.NOS.items():
        for of in [a for a in ([no['arvore']] if no['arvore'] else no['arvores']) if a in arvore.OFICIOS_SOMA and any(e[0] == 'mod' and e[1] in ('soma', 'prumo') for e in no['ef'])]:
            fn = (lambda: oficio.valor(E0, pid, 1, of)) if of in oficio.O.VALOR_OFICIOS else (lambda: oficio.conta(E0, pid, 1, of)); p['arvore'] = []; a = fn(); p['arvore'] = [k]; b = fn(); n += 1
            if (a['soma'], a.get('fx')) == (b['soma'], b.get('fx')): mau.append(f"{k}: {arvore._ef_diz(no)}, e a conta da obra não muda")
    p['arvore'] = []; R[f'os {n} nós de ofício mudam a conta da obra' + (': ' + '; '.join(mau[:4]) if mau else '')] = not mau and n > 25
    # o mercado dá ao Carisma só o que é dele: os nós da venda têm o nome deles
    for car, nos in ((50, []), (50, ['com_venda']), (100, []), (100, ['com_venda', 'com_preco']), (20, ['com_venda'])):
        E, eu = PO.mundo(); E['mundo'].setdefault('oculto', {})[TA.MARCO] = 1; [y['atributos'].setdefault(x, 50) for y in E['gente'].values() for x in TA.NOVOS]; y = E['gente'][eu]; y['atributos']['Carisma'] = car; y['arvore'] = nos; l0 = mercado.ver(E, eu)[0]
        dito = {n: num(v) / 100 * (1 if s == 'mais' else -1) for n, v, s in re.findall(r'; (o seu Carisma|os seus nós): ([\d,]+)% a (mais|menos)', l0)}
        R[f'Carisma {car}, {len(nos)} nós da venda: cada um com o número dele'] = abs(dito.get('o seu Carisma', 0) - TA.venda(car)) < 1e-9 and abs(dito.get('os seus nós', 0) - arvore.mod(y, 'venda')) < 1e-9 and abs(sum(dito.values()) - mercado.carisma(E, eu)) < 1e-9
    # a palavra dita de madrugada: um dia, como em qualquer hora (a da Recebida durava 7 blocos, mais que a da Plena); e o feitiço pelo nome que a mesa escreve
    with PU.rascunho():
        for g in (0, 1, 2):
            c = PU._Cena('palavra_na_boca', g); c.E['relogio'].update(bloco=0); c.manda('magia_mundo', 'guarda seta'); m = UG._u(c.p, 'boca'); R[f'degrau {g}: a palavra dita de madrugada dura o dia, e não mais'] = m['f'] == 'seta' and 1 <= m['ate'] - estado.agora(c.E) <= M.BLOCOS_DIA
        c = PU._Cena('palavra_na_boca', 0); R['`guarda Seta`, como a mesa escreve o nome'] = recusa(c.manda, 'magia_mundo', 'guarda Seta') is None and UG._u(c.p, 'boca')['f'] == 'seta'
        c = PU._Cena('ps_arc_truque', 0); L, n = UG.truque_falta(c.E, c.eu); f = next(x for x in L if '-' in x or any(ord(y) > 127 for y in x)); nm = T.nome_feitico(f).replace('-', ' ').title(); R[f'`truque {nm}`, como a mesa escreve o nome'] = recusa(c.manda, 'magia_mundo', 'truque ' + nm) is None and f in c.p['feiticos']
    mau, n = _espera(); R[f'{n} ordens que esperam (o alvo longe, o fôlego que enche, a ação a mais do esforço): nenhuma sai da fila sem se fazer ou sem a mesa dizer' + (': ' + '; '.join(mau[:4]) if mau else '')] = not mau and n > 40
    R.update(_tortas()); R.update(_sem_ninguem()); R.update(_no_teto())
    # a viagem que para com fome só oferece a comida da carga a quem a leva
    import caca, masmorra, viagem, regiao, magia as magia_, tabelas_regiao as RG
    with PU.rascunho():
        base = dict(RG.VIAGEM['base']); RG.VIAGEM['base'] = {1: 0.0, 2: 0.0, 3: 0.0}; v = {}
        try:
            for leva in (0, 5):
                E, pid = mundo(); y = E['gente'][pid]; y['carga'] = {**(y.get('carga') or {}), 'comida': leva}; y['corpo'].update(fome=5, sono=0, cansaco=0); t = ''
                for e, o in regiao.estradas(E, y['lugar']):
                    E['lugares'][e]['longe'] = 9            # (longe o bastante para a fome parar no meio)
                    if not E['lugares'][e].get('fechada') and 'A viagem para' not in t: X = copy.deepcopy(E); t = quieto(viagem.ir, X, pid, o)      # (X fica na estrada)
                v[leva] = t; na_estrada = [recusa(m._minha, X, pid) or '' for m in (caca, masmorra)]
        finally: RG.VIAGEM['base'] = base
    R['a viagem que para com fome oferece `comer carga` só a quem leva comida' + ('' if all('A viagem para' in t for t in v.values()) else f': {[t[-120:] for t in v.values()]}')] = all('A viagem para' in t for t in v.values()) and 'comer carga' in v[5] and 'comer carga' not in v[0]
    v = X['gente'][pid]['marca']['viagem']; a = viagem.ver(X, pid); v['fase'] = 'luta'; b = viagem.ver(X, pid)
    R['a viagem diz o que cabe, na estrada e na luta (dizia "(anda)" e "(luta)")'] = 'viagem.py segue' in a and '(anda)' not in a and 'viagem.py luta' in b and '(luta)' not in b
    es = regiao.estradas(E, E['gente'][pid]['lugar']); torto = [nm for e, o in es for nm in (E['lugares'][o]['nome'], magia_._sem_acento(E['lugares'][o]['nome']), o, 'para ' + E['lugares'][o]['nome'].upper()) if viagem._destino(E, E['gente'][pid]['lugar'], nm) != (e, o)]
    R['o destino da viagem entra pelo nome, com acento ou sem (e o que não há se recusa)' + (f': {torto}' if torto else '')] = not torto and viagem._destino(E, E['gente'][pid]['lugar'], 'Nenhures') == viagem._destino(E, E['gente'][pid]['lugar'], '-') == (None, None)
    with PU.rascunho(): quieto(estado.grava, E); nm = next(q for q in E['gente'] if q != pid and E['gente'][q]['nome'] != q); a = estado.falta_pessoa(E['gente'][nm]['nome'].upper())
    R['escrito o nome em vez do id, a recusa diz o id'] = f'`{nm}`' in a and estado.falta_pessoa('ninguem mesmo') == 'não há a pessoa "ninguem mesmo"'
    R['na estrada, o `caca.py` e o `masmorra.py` apontam a viagem, e não o `sair` que se recusa' + ('' if all('viagem.py ver' in x for x in na_estrada) else f': {na_estrada}')] = all('viagem.py ver' in x for x in na_estrada)
    return _fim('AC13 A CONFERÊNCIA', R)


def _no_teto():
    """o teto da build engole o número do nó (o Selo da Coleta, 5 pontos, por nada): a árvore o diz antes, e o que não soma nada pede `mesmo`; o nó é para a vida"""
    import provas_unicas as PU, tabelas_talento as TTT
    R = {}; r = random.Random(4); E, pid = mundo(); p = E['gente'][pid]; mau = []; n = 0; caso = None
    p.update(nivel=300, arvore=[], maestria={(TTT.MAOS[a][0] if a in TTT.MAOS else a): 8 for a in A.ARVORES}, talento={}); base = dict(p.get('habilidades') or {})
    if arvore.engole(p, list(arvore.NOS)): mau.append('avisa quem não tem nó nenhum')
    for i in range(12):
        q = copy.deepcopy(p); arvs = r.sample(list(A.ARVORES), 2) if i else ['coleta', 'caça']
        for _ in range(26):
            ks = [k for k, x in arvore.NOS.items() if (x['arvore'] in arvs or not x['arvore']) and not any(e[0] == 'hab' for e in x['ef']) and not arvore.recusa(q, k)]
            if not ks: break
            k = r.choice(ks); av = arvore.engole(q, [k]); no = arvore.NOS[k]; d = dict(q, arvore=q['arvore'] + [k]); ar = [no['arvore']] if no['arvore'] else no['arvores']
            ganha = {e[1]: max(arvore.mod(d, e[1], (TTT.MAOS.get(a) or [None])[0], a) - arvore.mod(q, e[1], (TTT.MAOS.get(a) or [None])[0], a) for a in ar) for e in no['ef']}; falta = any(ganha[e[1]] < e[2] - 1e-9 for e in no['ef']); n += 1
            if bool(av) != falta or av and av[0][1] != (max(ganha.values()) < 1e-9): mau.append(f'{k} com {q["arvore"][-4:]}: entra {ganha}, e a árvore diz {av}')
            if av and av[0][1] and caso is None: caso = (copy.deepcopy(q), k)
            q['arvore'].append(k)
    R[f'{n} compras: a árvore diz quando o teto engole o número do nó' + (': ' + '; '.join(mau[:3]) if mau else '')] = not mau and caso is not None
    if caso:
        with PU.rascunho() as raiz:
            d = os.path.join(raiz, 'mesa'); os.makedirs(d); os.environ['MOTOR10_MUNDO'] = d; E['gente'][pid] = caso[0]; m = _Mesa(d, E); k = caso[1]; a, b = m.da(['arvore.py', 'poe', k]), m.da(['arvore.py', 'poe', k, 'mesmo']); os.environ['MOTOR10_MUNDO'] = raiz
        R[f'`arvore.py poe {k}`, que não soma nada: recusa e diz; com `mesmo`, compra' + ('' if a[0] and not b[0] else f': {a[1][-160:]!r} / {b[1][-160:]!r}')] = bool(a[0]) and not a[2] and 'mesmo' in a[1] and not b[0] and b[2]
    return R


def _sem_ninguem():
    """entre um personagem e outro (a criação aberta), cada script diz que não há personagem em jogo: dizia `não há a pessoa "None"`"""
    import provas_unicas as PU
    with PU.rascunho() as raiz:
        d = os.path.join(raiz, 'mesa'); os.makedirs(d); os.environ['MOTOR10_MUNDO'] = d; E, pid = mundo(); E['gente'][pid].pop('jogador'); m = _Mesa(d, E); mau = []
        T_ = ['ato.py comer', 'ato.py dormir 2', 'caca.py sair', 'caca.py larga "x"', 'viagem.py ver', 'masmorra.py descer', 'masmorra.py marca', 'mercado.py ver', 'mercado.py regateia', 'oficio.py ver', 'encanto.py ver', 'alquimia.py ver', 'habilidade.py ver', 'nivel.py ver', 'dons.py ver', 'manha.py ver',
              'maldicao.py ver', 'fala.py contar', 'contrato.py ver', 'magia_mundo.py ver', 'atributos.py ver', 'tempero.py ver', 'unica.py ver', 'arvore.py ver', 'classe.py ver', 'gente.py ver', 'missoes.py ver', 'missoes.py toma m1', 'corpo.py ver', 'teste.py Força 50', 'ato.py duelo', 'bancada.py agora', 'bancada.py larga', 'talento.py ver', 'talento.py mestre']
        for c in T_:
            rc, t, mudou = m.da(shlex.split(c))
            if 'Traceback (most recent' in t or rc in (99, -9) or _cru(c.split()[0], t) or rc != 0 and mudou: mau.append(f"`{c}`: {(t.strip().splitlines() or [''])[-1][:90]}")
        os.environ['MOTOR10_MUNDO'] = raiz
    return {f'{len(T_)} comandos sem personagem nascido: uma frase, sem `None`' + (': ' + '; '.join(mau[:5]) if mau else ''): not mau}


def _tortas():
    """as ordens de `fazer` tortas e as do livro das únicas que a mesa não lia: {o que se confere: passou}"""
    import provas_build as PB, provas_unicas_luta as PL, unica_luta, unica, tabelas_unicas as U, bichos
    R = {}; W = unica_luta
    def cena(k=None, g=1):
        luta.semente(2); S = PB._cena(*PB.TODAS[0][:2], contra=[dict(bichos.bicho('goblin'), nome=f'goblin {j}') for j in (1, 2)]); S.update(quieto=False, comecou=True); f = luta.por_nome(S, 'Prova'); a = copy.deepcopy(f); a.update(nome='Ana', id='x', controla=False); S['L'].append(a)
        for x in S['L']: x.update(x=2 if x['lado'] == 'B' else 0, pv=1000, pvmax=4000, moral='firme' if x['lado'] == 'B' else x.get('moral'))
        if k: PL._da(S, f, k, g)
        f.update(carga={'cura:0': 2, 'veneno:0': 2}, fol=f['folmax']); return S, f
    def tenta(k, od, g=1):
        S, f = cena(k, g)
        try: luta.leva(S, [f'Prova: {od}'])
        except SystemExit as e: return str(e), S
        except Exception as e: return 'ERRO ' + repr(e), S
        return '', S
    m = [tenta(None, od)[0] for od in ('fazer em goblin 1', 'fazer sempre', 'fazer')]; R['`fazer em goblin 1` e `fazer sempre`, sem a técnica: a mesa diz a forma' + ('' if all(x and not x.startswith('ERRO') for x in m) else f': {m}')] = all(x and not x.startswith('ERRO') for x in m)
    pal = lambda k: (U.palavras(U.HABS[k]) or [k])[0]; ps = [k for k, v in W.FEITIO.items() if v[2] == 'passiva'] + [k for k, h in U.HABS.items() if h['quando'] == 'passiva' and k not in W.FEITIO and unica.feita(k, 'luta') and not U.palavras(h)]
    mau = [k for k in ps if 'vale por si' not in tenta(k, f'fazer {pal(k)}')[0]]; R[f'{len(ps)} únicas que valem por si: mandadas, a mesa diz que não têm ordem na luta (eram aceitas caladas, e duas quebravam a rodada)' + (f': {mau[:5]}' if mau else '')] = not mau and len(ps) > 20
    fora = [k for k, v in W.FEITIO.items() if v[0] != 'casa' and k not in W.LE_CASA and U.HABS.get(k)]; mau = [f'{k}: {m[:60]!r}' for k in fora for m in [tenta(k, f'fazer {pal(k)} casa 1')[0]] if not m or m.startswith('ERRO')]
    R[f'{len(fora)} únicas que não vão numa casa: `casa 1` é recusada (era aceita, e não valia nada; no Gole, erro de programa)' + (f': {mau[:4]}' if mau else '')] = not mau and len(fora) > 200
    for od, quem, sinal in (('fazer frasco cura casa 0', ('Prova', 'Ana'), 'recupera'), ('fazer frasco veneno casa 2', ('goblin 1', 'goblin 2'), 'o vidro e o que havia nele'), ('fazer estacas', None, None)):
        k = 'frasco_atirado' if 'frasco' in od else 'estacas_na_lama'; m, S = tenta(k, od, 1)
        if k == 'estacas_na_lama': u = luta._fila(S, luta.por_nome(S, 'Prova')); R['`fazer estacas`, como o livro manda: na casa da frente' + (f': {m}' if m else '')] = not m and u[0].get('unica') == k and u[0]['casa'] == luta.por_nome(S, 'Prova')['x'] + luta.frente(luta.por_nome(S, 'Prova')); continue
        S['log'] = []
        for _ in range(8):
            if m or any('FRASCO ATIRADO' in l for l in S['log']): break
            luta.passo(S)
        R[f'`{od}`, como o livro manda: o frasco quebra em quem ele serve' + (f': {m}' if m else '')] = not m and any(sinal in l and any(q in l for q in quem) for l in S['log']) and not any(sinal in l and any(x['nome'] in l for x in S['L'] if x['nome'] not in quem) for l in S['log'])
    def toma(od, quem):                                      # (Fica na Minha Conta) o golpe que derrubaria `quem`: ele toma a parte dele?
        m, S = tenta('minha_conta', od) if od else ('', cena('minha_conta')[0]); r = copy.deepcopy(luta.por_nome(S, 'Ana')); r['nome'] = 'Rui'; S['L'].append(r); return not m and W._minha_conta(S, luta.por_nome(S, 'goblin 1'), luta.por_nome(S, quem), 5000) < 5000
    def ve(od, quem):                                        # (a Lição Virada) a técnica de `quem`: ele a responde?
        m, S = tenta('licao_virada', od) if od else ('', cena('licao_virada')[0]); f, e = luta.por_nome(S, 'Prova'), luta.por_nome(S, quem); f['x'] = e['x']; e['_uni_tec'] = ['corta_fivela', {}]; S['log'] = []; W._licao(S, f, 'licao_virada', unica.luta_n(f, 'licao_virada'), 'inimigo_golpeia', de=e, w=luta.arma_de(S, e), alvo=f); return not m and any('CONHECE' in l.upper() for l in S['log'])
    v = [toma('', 'Rui'), toma('fazer conta', 'Rui'), toma('fazer conta em Ana', 'Ana'), not toma('fazer conta em Ana', 'Rui')]; R['`fazer conta em Ana` escolhe por quem, como o livro diz (o nome dito não valia nada)' + ('' if all(v) else f': {v}')] = all(v)
    v = [ve('', 'goblin 1'), ve('fazer licao', 'goblin 1'), ve('fazer licao em goblin 2', 'goblin 2'), not ve('fazer licao em goblin 2', 'goblin 1')]; R['`fazer licao em goblin 2` espera por um só, como o livro diz (idem)' + ('' if all(v) else f': {v}')] = all(v)
    v = []
    for x, est in ((-4, 'pe'), (0, 'caido'), (0, 'pe')):     # quem ele ia atar anda para longe, cai, ou fica
        m, S = tenta(None, 'atacar goblin 1'); luta.leva(S, ['Prova: atar Ana']); a = luta.por_nome(S, 'Ana'); a['filetes'].append([8, 6, 'corte', False]); luta.por_nome(S, 'Prova')['filetes'].append([8, 6, 'corte', False]); a.update(x=x, estado=est); S['log'] = []; S['paradas'] = []
        for _ in range(12):
            if any('Prova ' in l and 'ata ' in l for l in S['log']): break
            luta.passo(S); a.update(x=x, estado=est)
        t = ' '.join(S['log']); v.append('Prova ata Ana' in t if (x, est) == (0, 'pe') else 'Prova não ata Ana' in t and 'Prova se ata' not in t and any('atadura de Prova não pôde' in q for q in S['paradas']))
    R['`atar Ana`, e Ana andou ou caiu antes da vez dele: a mesa diz, e ele não se ata no lugar' + ('' if all(v) else f': {v}')] = all(v)
    m, S = tenta('hoje_nao', 'fazer hoje'); S['log'] = []; [luta.passo(S) for _ in range(5)]; R['`fazer hoje` sem dizer por quem: a mesa diz por quem ele vela (saía da fila calada)'] = not m and any('Hoje Não' in l for l in S['log'])
    return R


def _espera():
    """a ordem que ainda não pode sair, com outra debaixo dela que acaba antes: (o que sumiu calado, quantas conferidas)"""
    import provas_build as PB, unica_luta, tabelas_unicas as U, agora, habilidade
    mau = []; n = 0
    def roda(S, nome, od, sinal, quem, vezes=6):            # cada ordem de uma vez (pela ação dela) ainda está na fila, ou tem o sinal dela no registro ou numa parada
        nonlocal n; luta.leva(S, [f'{nome}: {o}' for o in od]); log = list(S['log']); f = luta.por_nome(S, nome); fica = [(x, x['acao']) for x in luta._fila(S, f) if luta.de_uma_vez(x)]; n += 1
        for _ in range(vezes):
            if S['fim'] or f['estado'] != 'pe': return
            S['log'] = []; S['paradas'] = []; luta.rodada(S); log += S['log'] + S['paradas']; f = luta.por_nome(S, nome); t = '\n'.join(log); fila = luta._fila(S, f)
            for x, a in fica:                                # (a que muda de ação dentro da fila também se perdeu)
                if a in sinal and not (x['acao'] == a and any(x is y for y in fila)) and sinal[a].lower() not in t.lower(): mau.append(f"{quem}: `{od}`: a de {a} sumiu calada na rodada {S['r']}"); return
    # (1) a Arte que espera o alcance, em cima do fôlego que enche: virava `segurar`, e a Arte se perdia
    for m, i, b in PB.TODAS:
        S0 = _longe(m, i)
        for arte in dict.fromkeys(o['ordem'].replace('goblin 1', 'goblin 2') for o in agora.opcoes(S0, luta.por_nome(S0, 'Prova')) if o['pode'] and o['ordem'] and o['ordem'].startswith('fazer') and ' em goblin' in o['ordem']):
            S = copy.deepcopy(S0); luta.semente(4); od = ['folego', arte]; T_ = copy.deepcopy(S)
            if recusa(luta.leva, T_, [f'Prova: {arte}']): continue      # (a que pede dois alvos diferentes)
            x = luta._fila(T_, luta.por_nome(T_, 'Prova'))[0]
            if x['acao'] == 'fazer': roda(S, 'Prova', od, {'fazer': habilidade.nome(x['hab']).split(' ', 1)[-1]}, f'{m} {i}')
    # (2) as de uma vez que caem na ação a mais do esforço (ela só golpeia): saíam da fila sem se fazer
    for od, sinal in ((['atar', 'beber cura'], {'atar': 'Prova se ata', 'beber': 'Prova bebe '}), (['fazer brado', 'beber cura'], {'fazer': 'BRADO'}), (['fazer brado', 'atar'], {'fazer': 'BRADO', 'atar': 'Prova se ata'})):
        for s in range(8):
            S, f = _dupla_cena(None, 5 + s); f['hab']['brado'] = 2; f['chao'] = True; luta.semente(s); roda(S, 'Prova', od, sinal, 'a ação a mais', 3)
    b = next(k for k in unica_luta.FEITIO if str(U.HABS[k].get('classe')).startswith('X:') and 'peso' in U.HABS[k]['classe'] and U.da_luta(U.HABS[k])); un = f"{b}+{next(z for z in ('haste', 'fio') if z not in U.HABS[b]['classe'])}"
    for s in range(8):                                      # (o remate do trio, que a pessoa da prova ganha)
        S, f = _dupla_cena(un, 5 + s); luta.semente(s); roda(S, 'Prova', ['fazer remate em lobo 1', 'atar', 'beber cura'], {'unica': 'emate', 'atar': 'Prova se ata', 'beber': 'Prova bebe '}, 'o remate na ação a mais', 3)
    return mau, n


def _longe(m, i):
    """uma build a 6 casas de dois goblins que não caem, com o fôlego cheio"""
    import provas_build as PB, bichos
    luta.semente(2); S = PB._cena(m, i, contra=[dict(bichos.bicho('goblin'), nome=f'goblin {j}') for j in (1, 2)]); S.update(quieto=False, comecou=True); f = luta.por_nome(S, 'Prova'); f.update(fol=f['folmax'], pv=4000, pvmax=4000)
    for j in (1, 2): luta.por_nome(S, f'goblin {j}').update(x=f['x'] + 6, pv=4000, pvmax=4000)
    return S


def ac_paga():
    """o pedido da caixa muda a paga uma vez e o prazo uma vez: antes, cada conversa ganha subia mais"""
    import caixa, fala
    E, pid = mundo(); de = next(i for i, x in E['gente'].items() if i != pid and x['estado'] == 'vivo' and x['lugar'] == E['gente'][pid]['lugar'])
    xid = caixa.nova(E, de, 'levar um recado', E['relogio']['dia'] + 5, dict(a='leva', b='não'), dict(a=[['pessoa', de, 'moedas', 'soma', -20], ['pessoa', pid, 'moedas', 'soma', 20]]), 'b')
    paga = lambda: E['mundo']['caixa'][xid]['efeitos']['a'][1][4]; R = {}
    for o, d in (('paga', 'grande'), ('prazo', None)):
        _, _, _, ef = fala._caixa_pedido(E, pid, xid, o, d); estado.aplica(E, 'fala', ef, texto='a prova: a conversa ganha')
        try: fala._caixa_pedido(E, pid, xid, o, d); R[o] = 'mudou outra vez'
        except SystemExit as e: R[o] = str(e)
    bom = paga() == 30 and all('já mudou uma vez' in x for x in R.values()) and not estado.valida(E)
    return 'AC14 O PEDIDO SE NEGOCIA UMA VEZ: a paga e o prazo do pedido da caixa mudam uma vez cada (a paga subia a cada conversa ganha)', f"a paga de 20 foi a {paga()} e parou; {R['paga']}", bom


PROVAS = (ac1, ac2, ac3, ac4, ac5, ac6, ac7, ac8, ac9, ac10, ac11, ac12)
PROVAS += (ac13, ac_paga)


def main(N=60, so=None):
    import provas_unicas
    ruim = 0
    for f in PROVAS:
        if so and f.__name__ not in so: continue
        try:
            with provas_unicas.rascunho(): nome, txt, bom = f(N) if f.__code__.co_argcount else f()      # (cada prova na pasta de rascunho dela: nenhuma grava no save da árvore, nem por descuido)
        except BaseException as e:
            import traceback; nome, txt, bom = f.__name__.upper(), f'quebrou: {type(e).__name__}: {e} ({traceback.format_exc().splitlines()[-2].strip()[:120]})', False
        ruim += not bom; print(f"  {'passa' if bom else 'FALHA'}  {nome}: {txt}", flush=True)
    n = len([f for f in PROVAS if not so or f.__name__ in so]); print(f"{n - ruim} de {n} passam."); return ruim


if __name__ == '__main__':
    a = sys.argv[1:]; n = next((int(x) for x in a if x.isdigit()), 60); sys.exit(1 if main(n, [x.lower() for x in a if not x.isdigit()] or None) else 0)
