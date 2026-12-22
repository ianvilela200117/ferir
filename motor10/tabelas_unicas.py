#!/usr/bin/env python3
# MOTOR 10 — AS HABILIDADES ÚNICAS: O CATÁLOGO (a etapa 310, a parte 10; projeto/etapa_310/DESENHO.md, seção 10). "Já viu um RPG sem habilidade?" (o pedido do jogador)
"""Carrega dados/unicas/*.json (comuns, altas, cruzadas, variantes e o arquivo que vier depois), UMA habilidade por linha, e o guarda em memória uma vez. O NÚMERO MORA LÁ, por
degrau da classe (recebida, firmada, plena): nenhum código repete número. Este módulo só lê e monta (o trio, pela regra); quem usa é o unica.py.
  python3 tabelas_unicas.py            confere os dados: chave repetida, degrau sem número, efeito, gatilho, preço ou limite fora da lista fechada
  python3 tabelas_unicas.py CHAVE      a linha de uma habilidade
O arquivo é uma lista de habilidades, ou um dicionário com a lista em "pares" ou "unicas" (e, no cruzadas.json, os gestos, os sabores, os remates, a regra do trio e o vocabulário)."""
import json, os, re, sys, unicodedata

PASTA = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'dados', 'unicas')
GRAUS = ('recebida', 'firmada', 'plena')                    # os três degraus da classe (0, 1, 2: tabelas_classes.DEGRAUS)
QUANDOS = ('ativa', 'reação', 'passiva')                    # a ordem · a que dispara sozinha no gatilho · a que vale sempre
DOMINIOS = ('luta', 'obra', 'coleta', 'rastro', 'viagem', 'fala', 'preço', 'cura', 'manha', 'estudo', 'magia')
POR = ('luta', 'rodada', 'uso', 'dia', 'noite', 'saida', 'viagem', 'semana', 'estacao', 'obra', 'lugar', 'masmorra', 'pessoa por dia', 'dono', 'ser', 'peça', 'ferida', 'carcaça', 'fechadura',
       'vida', 'de cada vez')                               # de quanto em quanto o limite volta (o `por` dos números: o vocabulário o diz por extenso)
VIVOS = ('guarda', 'presas', 'pecas', 'unidades')              # o limite de quantos há de cada vez (os golpes guardados, a presa, as peças nomeadas, as pedras armadas)
LIMITAM = ('usos', 'a_cada_dias', 'descanso_dias', 'acerto_teto') + VIVOS
OBRIGA = ('classe', 'chave', 'nome', 'raridade', 'dominio', 'quando', 'faz', 'numeros', 'narra')
CAMPO_DO_DOMINIO = dict(luta='batalhar', obra='trabalhar', coleta='trabalhar', rastro='mover', viagem='mover', fala='convencer', cura='curar', manha='mover', estudo='copiar', magia='lançar', **{'preço': 'convencer'})      # a variedade das classes (8.4) conta o campo
FAM_DO_NUMERO = dict(atordoa='cabeça', derruba='pernas', prende='pernas', anda_menos='pernas', sangra='sangue', cura_pct='sangue', fecha_filete='sangue', medo='ânimo', coragem='ânimo', coragem_alvo='ânimo', medo_desce='ânimo',
                     exposto='exposto', defesa_alvo='exposto', mana='mana', mana_custa='mana', silencia='mana', fecha_veneno='veneno', veneno_vezes='veneno', queima='fogo', apaga_fogo='fogo')      # e a família de estado que a única toca

HABS = {}                   # chave → a habilidade (o dict da linha, com `arquivo`)
DE_CLASSE = {}              # o padrão da classe ('malhador', 'X:fio+haste', 'S:torto:*', 'L:*:fera'...) → [chaves], na ordem do arquivo
TAMBEM = {}                 # a classe que tem a passiva de outra (a linha diz em `tambem`) → [chaves]
REPETIDAS = []              # a chave que duas linhas usam (o conferidor recusa; vale a primeira)
GESTOS, SABORES, REMATES, TRIO, LIGAS, VOC = {}, {}, {}, {}, {}, {}
ARQUIVOS = []


def sem_acento(s): return ''.join(c for c in unicodedata.normalize('NFD', str(s).lower()) if unicodedata.category(c) != 'Mn')


def _carrega():
    for n in sorted(os.listdir(PASTA), key=lambda n: (n not in ('comuns.json', 'altas.json', 'cruzadas.json'), n)):      # os três primeiro: o que vier depois não toma a chave deles
        if not n.endswith('.json'): continue
        d = json.load(open(os.path.join(PASTA, n), encoding='utf-8')); ARQUIVOS.append(n)
        if isinstance(d, dict):
            for alvo, k in ((GESTOS, 'gestos'), (SABORES, 'sabores'), (REMATES, 'remates'), (TRIO, 'regra_trio'), (LIGAS, 'ligas')): alvo.update(d.get(k) or {})
            for s, v in (d.get('vocabulario') or {}).items(): VOC.setdefault(s, type(v)()); VOC[s].update(v) if isinstance(v, dict) else VOC[s].extend(v)
            d = [o for k in ('pares', 'unicas') for o in d.get(k) or []]
        for o in d:
            k = o.get('chave')
            if k in HABS: REPETIDAS.append((k, HABS[k]['arquivo'], n)); continue
            HABS[k] = dict(o, arquivo=n); DE_CLASSE.setdefault(o.get('classe'), []).append(k)
            for c in (o.get('tambem') or []) + (o.get('serve_a') or []): TAMBEM.setdefault(c, []).append(k)


_carrega()
_PASSIVAS = {k for k, o in HABS.items() if o.get('quando') == 'passiva'}
# A CHAVE VELHA (o save as tem): a passiva que mudou de nome em todo lugar (a linha diz em `substitui`; as que mudaram só numa classe leem-se pela classe). As dez LIGAS das
# cruzadas também são chave velha: P=('mao_dupla',) num save de antes lê-se como a única do par da classe (unica.chaves)
APELIDO = {HABS[k]['substitui']: k for k in sorted(_PASSIVAS) if HABS[k].get('substitui') and HABS[k]['substitui'] not in HABS}


def passiva(k): return k in _PASSIVAS
# AS DA MAGIA QUE SÃO DA LUTA: a ordem, o gatilho ou o custo delas é na luta, com os números do próprio degrau (as outras de magia são da banca, e na luta têm só o uso pequeno, em `luta_numeros`)
NA_LUTA = ('modo_rubro', 'gotas', 'acende_tudo', 'mao_feitico', 'palavra_na_boca', 'pele_emprestada', 'hora_emprestada', 'palavra_engolida', 'cerca_viva', 'nome_no_caderno', 'mao_casa', 'ps_trad_mana', 'runa_volta')
def da_luta(o): return bool(o) and (o.get('dominio') == 'luta' or o.get('chave') in NA_LUTA)
_NL = {}
def numeros_luta(o, g):
    """os números da habilidade na luta, no degrau g (0 a 2): os dela mesma, se é da luta (com o que a linha disser só para a luta); senão, os do uso pequeno. {}: não tem uso na luta"""
    if not da_luta(o): return ((o.get('luta_numeros') or {}).get(GRAUS[g])) or {}
    if not o.get('luta_numeros'): return ((o.get('numeros') or {}).get(GRAUS[g])) or {}
    k = (o['chave'], g); _NL[k] = _NL.get(k) or dict((o.get('numeros') or {}).get(GRAUS[g]) or {}, **(o['luta_numeros'].get(GRAUS[g]) or {})); return _NL[k]


def graus(o, q='numeros'): return [((o.get(q) or {}).get(g) or {}) for g in GRAUS]


def do_padrao(chave, molde=None):
    """as chaves das habilidades da classe `chave` escritas no catálogo (o trio não: é da regra), (as próprias, as passivas). A Secreta junta a do feito torto e a do caminho
    de quem fez; a Lendária da crônica, a do molde do feito (`molde`) e as de toda Lendária que servem a ela"""
    p = str(chave).split(':'); pads = [chave]
    if p[0] == 'S' and len(p) == 3: pads = [chave, f'S:{p[1]}:*', f'S:*:{p[2]}']
    if p[0] == 'L': pads = [chave] + ([f'L:*:{molde}'] if molde else [])
    ks = [k for x in pads for k in DE_CLASSE.get(x, ())]
    if p[0] == 'L': ks += [k for k in DE_CLASSE.get('L:*', ()) if not passiva(k)]
    ks += [k for x in pads + (['L:*'] if p[0] == 'L' else []) for k in TAMBEM.get(x, ()) if k not in ks]
    return tuple(k for k in ks if not passiva(k)), tuple(k for k in ks if passiva(k))


# ---------- O TRIO (cruzadas.json, regra_trio): a única de um PAR das três mães, um degrau acima, e o REMATE do caminho que sobrou ----------
def bases(maes):
    """os (par, terceiro) deste trio que têm única escrita (nunca um par do núcleo: a única dele é só dele)"""
    return [('+'.join(m for m in maes if m != z), z) for z in maes if DE_CLASSE.get('X:' + '+'.join(m for m in maes if m != z))]


def chave_do_trio(semente, maes):
    """a chave da única do trio neste mundo: um sorteio à parte, da semente (não mexe nas tiradas da ficha da classe): a do par + "+" + o caminho do remate, sem acento"""
    import tabelas_classes as TC
    bs = bases(maes); par, z = TC._r(semente, 'remate', *maes).choice(bs)
    return DE_CLASSE['X:' + par][0] + '+' + sem_acento(z)


_CAMINHO = {sem_acento(z): z for z in REMATES}
_TRIO = {}
_UM_ANTES = re.compile('Firmada|Plena')


def _um_antes(s):
    """o texto do par fala dos degraus do PAR; no trio, cada um chega um degrau antes (o que o par ganha na Plena, o trio tem na Firmada)"""
    return _UM_ANTES.sub(lambda m: dict(Firmada='Recebida', Plena='Firmada')[m.group(0)], s) if isinstance(s, str) else s


def _nome_do_trio(par, z):
    n = par.get('nome_trio') or par['nome']; ws = REMATES[z]['palavras']; tem = {sem_acento(w) for w in re.findall(r'\w+', n)}
    w = next((x for x in ws if sem_acento(x) not in tem), ws[0])
    return f"{n} e {'a' if TRIO['genero_do_remate'].get(w) == 'f' else 'o'} {w}"


def hab(k):
    """a habilidade pela chave (None: não há). A do trio ('pedagio_sangue+fe') se monta aqui, uma vez: os números do par, um degrau acima, e em `remate` o que o terceiro caminho
    põe: {caminho, palavra, faz, gancho, numeros}; na Plena, o número `remate_solto`"""
    if k in HABS: return HABS[k]
    if k in _TRIO: return _TRIO[k]
    b, _, z = str(k).partition('+'); par = HABS.get(b); z = _CAMINHO.get(z)
    if not par or not z or not str(par.get('classe')).startswith('X:') or z in par['classe'][2:].split('+'): return None
    luta = par['dominio'] == 'luta'; rm = REMATES[z]['luta' if luta else 'fora']; sobe = TRIO['numeros']; o = dict(par, chave=k, base=b, raridade='Épica', nome=_nome_do_trio(par, z))
    for q in ('numeros', 'luta_numeros'):
        if par.get(q): o[q] = {g: dict(par[q].get(sobe[g][0]) or {}) for g in GRAUS}
    if luta and b not in TRIO['so_o_remate'] and par['numeros']['recebida'].get('por') == 'luta' and 'usos' in par['numeros']['recebida']:       # (o caminho a mais dá mais um uso: sem ele, a Épica do trio valia na luta o que vale a Rara do par)
        for g in GRAUS: o['numeros'][g]['usos'] += TRIO['usos_mais']
        o['limite'] = f"{_um_antes(o['limite'])}; e {TRIO['usos_mais']} a mais, a do terceiro caminho"
    solto = 'numeros' if luta else 'luta_numeros'
    o['numeros']['plena']['remate_solto'] = 1
    o['remate'] = dict(caminho=z, palavra=REMATES[z]['palavras'][0], faz=rm['faz'], gancho=rm.get('gancho'), numeros={g: dict((rm['numeros'] or {}).get(sobe[g][1]) or {}) for g in GRAUS})
    for q in ('preco', 'limite', 'faz', 'luta_extra'):
        if o.get(q) and o[q] == par.get(q): o[q] = _um_antes(o[q])
    o['faz'] = o['faz'].rstrip() + (' E, se pegou: ' if luta else ' E, com ela feita: ') + rm['faz'].rstrip('.') + '.'
    o.pop('nome_trio', None); o.pop('classe', None); o.pop('nome_classe', None); _TRIO[k] = o
    return o


def familias(o):
    """as famílias de estado que os números dela tocam (a variedade da 8.4)"""
    ks = {x for q in ('numeros', 'luta_numeros') for d in graus(o, q) for x in d}; f = {FAM_DO_NUMERO[x] for x in ks if x in FAM_DO_NUMERO} | {d['familia'] for d in graus(o) if d.get('familia')}
    return tuple(x for x in ('cabeça', 'pernas', 'sangue', 'ânimo', 'exposto', 'mana', 'veneno', 'fogo') if x in f)


def palavras(o):
    """as palavras da ordem dela na luta (`fazer PALAVRA`), sem acento: a de `palavra`, a do uso pequeno (`palavra_luta`) e as que o texto da ordem diz"""
    if o.get('quando') == 'passiva': return ()
    ps = [o.get('palavra')] if o.get('dominio') == 'luta' or 'fazer ' in (o.get('ordem') or '') else []
    ps += [o.get('palavra_luta')] + re.findall(r'fazer ([a-zà-ú_]+)', (o.get('ordem') or '') + ' ' + (o.get('luta_extra') or ''))
    return tuple(dict.fromkeys(sem_acento(x) for x in ps if x))


LIGA = ('em', 'de', 'ate', 'na', 'no', 'casa')            # as palavras que abrem o alvo na ordem (`em ALVO`, `de ALVO`, `ate CASA`, `na CASA`, `casa N`)


def formas(o):
    """o que a ordem da luta aceita depois de `fazer PALAVRA`, antes do alvo: (as palavras dela: 'escudo', 'junta', 'frente'; se aceita uma palavra solta: uma técnica, um frasco, um nome)"""
    fixas = []; solta = False
    for m in re.finditer(r'fazer [a-zà-ú_]+ ([^;`"(]+)', (o.get('ordem') or '') + ' ; ' + (o.get('luta_extra') or '')):
        w = m.group(1).split()[0].strip('.,:')
        if sem_acento(w) in LIGA or w in ('com', 'arma'): continue      # (`fazer pedagio arma a reação`: o texto, não a ordem)
        for x in w.strip('[]').split('|'):
            if x.isupper(): solta = True
            elif re.fullmatch(r'[a-zà-ú_]+', x): fixas.append(x)
    return tuple(dict.fromkeys(fixas)), solta


# ---------- O CONFERIDOR: o que não entra ----------
def vocabulario(sec=None):
    """as chaves de número que existem: {chave: o que é} (sec: 'luta', 'fora', 'preco' ou 'limite'; None: todas)"""
    out = {}
    for s in ((sec,) if sec else ('luta', 'fora', 'preco', 'limite')):
        for k, v in (VOC.get(s) or {}).items(): out.setdefault(k, v['diz'] if isinstance(v, dict) else v)
    return out


def confere_uma(o):
    """os problemas de uma habilidade (vazia: tudo certo)"""
    P = []; k = o.get('chave'); voc = vocabulario()
    for c in OBRIGA:
        if not o.get(c): P.append(f'{k}: falta "{c}"')
    if P: return P
    if not re.fullmatch(r'[a-z0-9_]+', k): P.append(f'{k}: a chave só leva letra minúscula sem acento, número e _')
    if o['quando'] not in QUANDOS: P.append(f'{k}: quando é um de {QUANDOS} (veio "{o["quando"]}")')
    if o['dominio'] not in DOMINIOS: P.append(f'{k}: domínio desconhecido: "{o["dominio"]}"')
    if o['quando'] != 'passiva' and not (o.get('ordem') and o.get('preco') and o.get('limite')): P.append(f'{k}: a que se usa diz a ordem, o preço e o limite')
    if o['quando'] == 'reação' and not o.get('gatilho_id'): P.append(f'{k}: a reação diz o gatilho (gatilho_id)')
    for g in (o.get('gatilho_id') or []) + (o.get('gatilho_luta') or []):
        if g not in VOC['gatilhos']: P.append(f'{k}: gatilho fora da lista: "{g}"')
    for q in ('numeros', 'luta_numeros'):
        d = o.get(q)
        if d is None: continue
        if set(d) != set(GRAUS): P.append(f'{k}: {q} pede os três degraus ({", ".join(GRAUS)}): veio {sorted(d)}'); continue
        for g in GRAUS:
            if not isinstance(d[g], dict) or not d[g]: P.append(f'{k}: {q}, a {g} não tem número'); continue
            for x, v in d[g].items():
                if x not in voc: P.append(f'{k}: {q}, a {g}: "{x}" não está no vocabulário')
                if x == 'opcoes': P += [f'{k}: {q}, a {g}: a opção "{y}" tem "{z}", que não está no vocabulário' for y, e in v.items() for z in e if z not in voc]
                if v is None: P.append(f'{k}: {q}, a {g}: "{x}" sem valor')
            por = d[g].get('por')
            if por is not None and por not in POR: P.append(f'{k}: {q}, a {g}: o limite é por um de {POR} (veio "{por}")')
            if q == 'numeros' and 'usos' in d[g] and por is None and o['quando'] != 'passiva': P.append(f'{k}: a {g} tem `usos` sem `por`')
            if q == 'numeros' and o['quando'] != 'passiva' and not (set(d[g]) & set(LIMITAM)) and 'vale sempre' not in (o.get('limite') or ''): P.append(f'{k}: a {g} não tem limite (um de {", ".join(LIMITAM)}; ou o limite diz "vale sempre")')
    fx, solta = formas(o); fx = {sem_acento(x) for x in fx}
    for q in ('numeros', 'luta_numeros'):
        for y in {y for d in (o.get(q) or {}).values() if isinstance(d, dict) for y in d.get('opcoes') or {}}:
            if sem_acento(y) not in fx and not (y.isupper() and solta): P.append(f'{k}: a opção "{y}" não está na ordem (`fazer PALAVRA {y}`)')
    if o['quando'] != 'passiva' and (o['dominio'] == 'luta' or o.get('luta_numeros')) and not palavras(o) and not (o.get('gatilho_id') or o.get('gatilho_luta')): P.append(f'{k}: tem uso na luta e não há como usá-lo: nem a palavra da ordem (`fazer PALAVRA`), nem o gatilho')
    if not P and o['quando'] != 'passiva' and o['numeros']['recebida'] == o['numeros']['plena'] and (o.get('luta_numeros') or {}).get('recebida') == (o.get('luta_numeros') or {}).get('plena'): P.append(f'{k}: a Plena é igual à Recebida: não cresce')
    return P


def confere(habs=None, repetidas=None):
    """O CONFERIDOR dos dados inteiros: a lista dos problemas (vazia: tudo certo)"""
    habs = HABS if habs is None else habs; P = [f'a chave "{k}" está em {a} e em {b}' for k, a, b in (REPETIDAS if repetidas is None else repetidas)]
    for o in habs.values(): P += confere_uma(o)
    nomes = {}
    for o in habs.values():
        n = sem_acento(o.get('nome'))
        if n in nomes: P.append(f'o nome "{o["nome"]}" é de {nomes[n]} e de {o["chave"]}')
        nomes[n] = o.get('chave')
    por_classe = {}
    for o in habs.values():
        for w in palavras(o):
            d = por_classe.setdefault(o.get('classe'), {})
            if d.get(w, o['chave']) != o['chave']: P.append(f'{o["classe"]}: a palavra "{w}" é de {d[w]} e de {o["chave"]}')
            d[w] = o['chave']
    for z, r in REMATES.items():
        for q in ('luta', 'fora'):
            if set((r.get(q) or {}).get('numeros') or {}) != set(GRAUS): P.append(f'o remate de {z} ({q}) pede os três degraus')
            for g, d in ((r.get(q) or {}).get('numeros') or {}).items(): P += [f'o remate de {z} ({q}, a {g}): "{x}" não está no vocabulário' for x in d if x not in vocabulario()]
    return P


if __name__ == '__main__':
    a = sys.argv[1:]
    if a:
        o = hab(a[0]) or sys.exit(f'não há a habilidade "{a[0]}"')
        print(json.dumps(o, ensure_ascii=False, indent=1)); sys.exit(0)
    P = confere(); print(f"{len(HABS)} habilidades de {', '.join(ARQUIVOS)}: " + (f"{len(P)} problemas" if P else 'tudo certo')); print('\n'.join('  - ' + x for x in P)); sys.exit(1 if P else 0)
