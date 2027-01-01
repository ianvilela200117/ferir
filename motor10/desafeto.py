#!/usr/bin/env python3
"""desafeto.py — MOTOR 10, O INIMIGO QUE VOLTA. Quem escapa de uma luta com você pode ganhar nome, uma cicatriz, um medo e uma lição, e volta com homens para cobrar.

POR QUE EXISTE: o salteador que fugia sumia no nada, e a luta não deixava ninguém. Agora ela deixa: o que você fez nele aparece na cara dele, e o jeito de você lutar também.

  COMO NASCE: no fim de uma luta contra gente (o salteador, o bandido da cena) ou goblin, o mais forte dos que fugiram, saíram ou foram soltos vira uma pessoa do mundo, com nome (um a cada 75 dias, no mais; e no máximo 3 vivos).
  Não escapou ninguém: serve quem caiu e não morreu, se o campo ficou com eles. Na luta da cena com o campo seu, o caído que respira (ou o que se rendeu) está na sua mão: a caixa pergunta o que fazer dele.
  Ele sai da conta de onde veio (o bando da estrada, o ermo, a sala da masmorra) e leva só a parte dele da prata que já era do bando. Traz:
    a CICATRIZ   a pior ferida que se abriu nele: metade da pena dela, para sempre (no acerto, na Defesa, no fôlego ou na iniciativa)
    o MEDO       do que mais lhe tirou PV (uma arma, o fogo, o feitiço): −4 na coragem quando alguém do seu lado traz aquilo
    a LIÇÃO      +2 na Defesa contra a arma (ou o feitiço) com que você o feriu: mudar de arma vale
  COMO VOLTA: de 7 a 28 dias depois, 2 níveis acima (e nunca abaixo de três quartos do seu). Vem do jeito que acha que basta: sozinho; com até 3 homens tirados do bando da estrada (junta gente do lugar, se o bando é pouco) ou dos goblins de
  onde veio; ou mais bem armado (até o Raro, e nunca melhor do que o que você usa). Espera na estrada, e você o encontra na primeira viagem: não quer prata, quer você (`viagem.py atacar`, ou `viagem.py fugir`). A sua chance vai dita antes. Volta
  até três vezes. Enquanto não volta, o rancor já age (gente.py).
  SE ELE CAI NA SUA MÃO (caído ou rendido, e o campo é seu), a caixa pergunta: solto (e ele volta), entrego à guarda (a forca, e a fama; 1 em 5 ele foge antes), ou acabo com ele ali (e a fama paga).
  Solto pela segunda vez, 1 em 4 jura a vida a você: vira companheiro, com querer e ganância como qualquer outro. Morto, fica morto.

  python3 desafeto.py ver                 quem lhe quer mal: a cicatriz, o medo, a lição (o que você sabe dele)
  python3 desafeto.py mestre              SÓ O MESTRE: quando cada um volta

A LUTA NÃO MUDA para quem não tem desafeto: os ganchos do luta.py só acordam com a conta do dano da luta do mundo (sem dado nenhum) e com quem traz `licao`.
O estado mora na pessoa, em marca.desafeto = {de, dia, ferida, medo, licao, arma, armadura, linha, especie, estrada, ermo, volta, voltas, solto, pronto, cadeia, fim}."""
import copy, json, os, sys, zlib
import tabelas as T
import tabelas_mundo as M
import tabelas_regiao as R
import tabelas_duelo as X
import estado, duelo

NA_MAO, LADO, CANSOU = 'na mão', 'mudou de lado', 'desistiu'      # os fins (fim None: ele volta)


def _dia(E): return E['relogio']['dia']
def _m(p): x = (p.get('marca') or {}).get('desafeto') if isinstance(p, dict) else None; return x if isinstance(x, dict) else None
def _poe(d, m): return ['pessoa', d, 'marca.desafeto', 'poe', m]
def _dela(p): import gente; return gente._dela(p)


def todos(E, fim=False):
    """os desafetos vivos do personagem, o mais velho primeiro (com fim=True, também os que já não voltam)"""
    eu = estado.eu(E)
    return sorted((k for k, p in E['gente'].items() if isinstance(p, dict) and p.get('estado') == 'vivo' and _m(p) and _m(p).get('de') == eu and (fim or not _m(p).get('fim'))), key=lambda k: (_m(E['gente'][k])['dia'], k))


# ==================== NA LUTA: o que tirou PV de quem, e a lição ====================
def _fonte(S, w=None, k=None):
    """o nome do que feriu: a família da arma, o fogo, ou o feitiço"""
    if k is not None: import magia; return 'fogo' if magia.de_fogo(k) else 'feitiço'
    if not isinstance(w, dict): return None
    if w.get('golpe') in ('sopro', 'fogo') or w.get('queima'): return 'fogo'
    it = S['itens'].get(w['item']) if isinstance(w.get('item'), str) else w.get('item')
    return it.get('familia') if isinstance(it, dict) else None


def tirou(S, a, e, dano, w=None, k=None):
    """(luta.golpe, magia.fere) a conta de quem tirou quanto, e com quê: só na luta do mundo, e sem dado"""
    if a.get('lado') == e.get('lado') or e.get('bicho'): return
    q = _fonte(S, w, k)
    if q: c = e.setdefault('tirou', {}).setdefault(a['nome'], {}); c[q] = c.get(q, 0) + dano


def guarda(S, e, w=None, k=None):
    """(luta.golpe, magia.defesa) a lição: a Defesa a mais de quem já apanhou daquilo"""
    return X.LICAO if e.get('licao') and e['licao'] == _fonte(S, w, k) else 0


def _mostra(S, f, q):
    """este lutador traz à vista o que ele teme? (a arma na mão ou na cinta, o fogo, o feitiço)"""
    import magia
    if f.get('estado') != 'pe': return False
    if q == 'fogo': return any(magia.de_fogo(x) for x in f.get('feiticos') or [])
    if q == 'feitiço': return bool(f.get('feiticos'))
    return any(_fonte(S, w) == q for w in (f.get('arma'), f.get('arma2')) if w)


def _mais(*fs, de=None):
    """o que mais tirou PV destes lutadores (só o que veio de `de`, se dito); None se nada tirou"""
    c = {}
    for f in fs:
        for quem, por in (f.get('tirou') or {}).items():
            for q, v in por.items() if de in (None, quem) else (): c[q] = c.get(q, 0) + v
    return max(c, key=lambda q: (c[q], q), default=None)


def tempera(S, nome, m):
    """põe no lutador `nome` a cicatriz, a lição e, se o outro lado traz o que ele teme, o medo. Devolve se o medo pegou"""
    import luta
    f = luta.por_nome(S, nome); fe = m.get('ferida')
    c = X.CICATRIZ[fe[0]][1 if fe[1] else 0][3] if fe else {}
    for w in (f.get('arma'), f.get('arma2'), f.get('punho')):
        if w and c.get('acerto'): w['acerto'] += c['acerto']
    f['def_fixa'] += c.get('defesa', 0); f['ini_mod'] = f.get('ini_mod', 0) + c.get('iniciativa', 0)
    if c.get('folego'): f['folmax'] = max(T.FOLEGO_MIN, f['folmax'] + c['folego']); f['fol'] = min(f['fol'], f['folmax'])
    if c.get('acoes'): f['atordoado'] = max(f['atordoado'], c['acoes'])
    if m.get('licao'): f['licao'] = m['licao']
    pegou = bool(m.get('medo')) and any(_mostra(S, o, m['medo']) for o in S['L'] if o['lado'] != f['lado'])
    if pegou: f['coragem'] = f.get('coragem', 0) + X.MEDO
    return pegou


def quadro(S):
    """(luta.situacao) a linha dele no quadro da luta"""
    d = S['desafeto']; return f"{d['nome'].upper()}: {d['diz']}" + (f". O medo pegou: {X.MEDO} na coragem {'dela' if d.get('ela') else 'dele'}".replace('-', '−') if d.get('medo') else '')


# ==================== COMO NASCE (o fim da luta) ====================
def _serve(f, fora=(), estados=('fugiu', 'saiu')):
    """quem pode ganhar nome: gente sem nome no mundo, ou goblin, que fugiu, saiu ou foi solto (o chefe, não)"""
    if f.get('quite'): return False      # (variedade) quem saiu por acordo (a área 11) não fica devendo
    n = f['nome']; return not f.get('id') and not f.get('bicho') and f['estado'] in estados and f.get('povo') in (None, 'goblin') and n not in fora and 'morto' not in n and not n.startswith('a imagem')


def _de_onde(E, eu):
    """de que conta ele sai, e onde fica: (o lugar da conta, o campo dela, o lugar onde se esconde, a estrada em que vai esperar). A viagem, a caça, a masmorra; na luta da cena, conta nenhuma"""
    m = E['gente'][eu].get('marca') or {}; Ls = E['lugares']; v, c, d = m.get('viagem'), m.get('caca'), m.get('masmorra'); mora, est = _ermo_perto(E, E['gente'][eu]['lugar'])
    if isinstance(v, dict) and v.get('estrada') in Ls:
        l = Ls[v['estrada']]; enc = v.get('encontro') or {}; est = v['estrada']; mora = l.get('passa') if l.get('passa') in Ls else mora
        return (est, 'bando', mora, est) if enc.get('tipo') == 'bando' else (enc.get('ermo'), 'bichos.goblin', mora, est)
    if isinstance(c, dict) and c.get('ermo') in Ls: return c['ermo'], 'bichos.goblin', c['ermo'], est
    if isinstance(d, dict) and (d.get('encontro') or {}).get('sala') in Ls: return d['encontro']['sala'], 'bichos.goblin', mora, est
    return None, None, mora, est


def _ermo_perto(E, lid):
    """(o ermo mais à mão do lugar, a estrada que passa por ele)"""
    import regiao
    es = sorted(e for e, _ in regiao.estradas(E, lid)); com = [(E['lugares'][e]['passa'], e) for e in es if E['lugares'][e].get('passa') in E['lugares']]
    return com[0] if com else (lid, es[0] if es else None)


def _molde(f, S):
    """a gente que ele é: a arma, a armadura e o posto com que lutou (o que volta com ele; não é peça do Livro de Itens)"""
    it = lambda w: S['itens'].get(w['item']) if w and isinstance(w.get('item'), str) else (w or {}).get('item')
    a = it(f.get('arma')) or {}; ar = next((i for i in (S['itens'].get(s['item']) if isinstance(s.get('item'), str) else s.get('item') for s in f.get('fontes') or []) if isinstance(i, dict) and i.get('tipo') == 'armadura'), None)
    return dict(arma=[a['familia'], a['cat']] if a.get('familia') and a['familia'] != 'punho' else ['adaga', 0], armadura=[ar['material'], ar['cat']] if ar and ar.get('material') else None, linha=f.get('linha') if f.get('linha') == 'trás' else None)


def nasce(E, S, arq=None):
    """(ato.luta_fecha, a última coisa) o mais forte dos que escaparam ganha nome. Devolve as linhas da mesa"""
    import nomes, pessoas, talento, vila_teste, gente, luta
    eu = estado.eu(E)
    if not eu or not duelo.vale(E) or S.get('duelo') or S.get('desafeto') or E['gente'][eu].get('estado') != 'vivo': return []
    meu = next((f for f in S['L'] if f.get('id') == eu), None); hoje = _dia(E); O = (E['mundo'].get('oculto') or {})
    if not meu or len(todos(E)) >= X.VIVOS or hoje < (O.get('desafeto/ult') or -99) + X.ENTRE: return []
    import caca; m = E['gente'][eu].get('marca') or {}; enc = (m.get('masmorra') or {}).get('encontro') or {}; fora = caca._nomes_chefes() | {enc.get('chefe_nome'), enc.get('dragao_nome')}
    onde, campo, mora, est = _de_onde(E, eu); seu = S.get('fim') == meu['lado']; cs = [f for f in S['L'] if f['lado'] != meu['lado'] and _serve(f, fora)]; caiu = not cs
    if caiu and (not onde or not seu): cs = [f for f in S['L'] if f['lado'] != meu['lado'] and _serve(f, fora, ('caido', 'rendido'))]      # quem caiu e não morreu: os dele o levantam, ou (na luta da cena) está na sua mão. Na estrada, no ermo e na masmorra, o caído de quem perdeu o campo é rematado (a conta de lá)
    if S.get('var'):      # (variedade) quem não respira está morto; quem caiu lá embaixo é do `cena.py desce`; o cabeça do bando é o chefe
        cs = [f for f in cs if not f.get('caiu_em') and not (f['estado'] == 'caido' and (f.get('morte') or (0, 0))[1] >= 3) and f['nome'] != (S.get('ind') or {}).get('cabo')]
    if not cs: return []
    na_mao = caiu and seu
    f = max(cs, key=lambda f: (bool(f.get('uni_solto')), f['nivel'], f['pvmax'] - f['pv'], f['nome'])); r = estado.sorte(E, f"desafeto|quem|{f['nome']}")
    fs = f['feridas'][f['feridas_antes']:]; pior = max(fs, key=lambda x: (bool(x[1]), x[0]), default=None); povo = 'goblin' if f.get('povo') == 'goblin' else None
    N = nomes.Nomes(r, usados=[g['nome'] for g in E['gente'].values()]); dado = N.gente('meio-orc' if povo else 'humano').split()[0]
    cic = X.CICATRIZ[pior[0]][1 if pior[1] else 0] if pior else None; ela = _dela(dict(nome=dado, povo=povo or 'humano')); alc = (cic[2 if ela else 1] if cic else X.SEM_CICATRIZ[1 if ela else 0]); nome = f'{dado} {alc}'
    pid = 'desafeto_' + nomes._sem_acento(dado).replace(' ', '_')
    while pid in E['gente']: pid += '_'
    mol = _molde(f, S); arqueiro = mol['arma'][0] == 'arco'; at = pessoas.padrao(nome, f['nivel'], molde='arqueiro' if arqueiro else 'guerreiro')['atributos']
    medo = _mais(f) or _mais(*(x for x in S['L'] if x['lado'] == f['lado'])); licao = _mais(f, de=meu['nome'])      # o que mais tirou PV dele; de quem escapou inteiro, o que ele viu tirar dos seus. A lição, só de quem levou o seu golpe
    mao = max(1, min(8, int(f.get('maestria') or 2))); ma = {mol['arma'][0]: mao}
    m = dict(de=eu, dia=hoje, ferida=[pior[0], bool(pior[1])] if pior else None, medo=medo, licao=licao, especie=povo, estrada=est, ermo=onde if campo == 'bichos.goblin' else None,
             volta=hoje + r.randint(*X.VOLTA), voltas=0, solto=1 if f.get('uni_solto') else 0, pronto=False, fim=None, **mol)
    if na_mao: m.update(fim=NA_MAO, ate=hoje + X.DECIDE + 1, para=E['gente'][eu]['lugar'], guarda=any(x in f['nome'].lower() for x in X.PROCURADOS))
    if na_mao and S.get('var'): f['com_nome'] = pid; m['luta'] = __import__('cena_fala').da_luta(E, S, eu, f)      # (variedade) este corpo se decide na caixa, e não entre os presos
    reg = talento.nasce(E, pid, dict(nome=nome, nivel=f['nivel'], atributos=at, lugar=mora, grau_oficio='oficial', maestria=ma, treino=vila_teste.treino_da_mao(ma), moedas=0, papel='ladino',
                                     sobre=('goblin' if povo else 'ladino') + f"; escapou de {E['gente'][eu]['nome']}, e não esquece", marca=dict(desafeto=m)))
    ef = [['pessoa', 'nasce', pid, reg], ['pessoa', pid, f'afeto.{eu}', 'soma', dict(a=0, r=X.RANCOR)], ['mundo', 'oculto', 'desafeto/ult', 'poe', hoje]]
    if onde in E['lugares'] and campo:                      # ele sai da conta de que veio, e leva a parte dele da prata (a da estrada)
        l = E['lugares'][onde]; n = l.get('bando', 0) if campo == 'bando' else (l.get('bichos') or {}).get(campo.split('.', 1)[1], 0)
        if n > 0:
            ef.append(['lugar', onde, campo, 'soma', -1]); v = int((l.get('estoque') or {}).get('prata', 0) / n) if campo == 'bando' else 0
            if v: ef += [['estoque', onde, 'prata', 'soma', -v], ['pessoa', pid, 'moedas', 'soma', v]]
    como = 'foi solto' if f.get('uni_solto') else 'saiu vivo' if caiu else 'escapou'
    estado.aplica(E, 'mestre', ef, onde=mora, quem=[pid], texto=f"{nome} {como} da luta contra {E['gente'][eu]['nome']}, e não vai esquecer")
    if not na_mao: f['estado'] = 'saiu'                     # as contas que vêm depois (o bando, o ermo, a sala) já não o contam: ele saiu delas aqui
    if arq: luta.salva(S, arq)
    if not na_mao: E['turno']['notas'].append(f"(só o Mestre) {nome} volta no Dia {m['volta']}")
    marca = f"levou {cic[0]}" if cic and not cic[0].startswith('manca') else 'sai mancando, e vai mancar para sempre' if cic else ('escapou ' if not caiu else 'vai sarar ') + ('inteira' if ela else 'inteiro')
    cab = 'UM DELES FOI SOLTO' if f.get('uni_solto') else 'UM DELES SE RENDEU' if na_mao and f['estado'] == 'rendido' else 'UM DOS CAÍDOS AINDA RESPIRA' if na_mao else 'UM DOS CAÍDOS VIVEU' if caiu else 'UM DELES ESCAPOU'
    era = f" (era {f['nome']})" if S.get('var') else ''
    return [f"{cab}, e tem nome: {nome}{era}. {marca[:1].upper() + marca[1:]}, e não vai esquecer" + (f" ({_sabe(m)})" if _sabe(m) else '') + '.'] + (decide(E, eu, dict(desafeto=pid)) if na_mao else [])


def _sabe(m):
    """o que se sabe dele: o que teme, e de que já sabe se guardar"""
    med, li = m.get('medo'), m.get('licao')
    if med and med == li: return f'teme {med}, e já aprendeu a se guardar de {li}'
    return '; '.join(x for x in (f'teme {med}' if med else '', f'já sabe se guardar de {li}' if li else '') if x)


def diz(E, d, espera=False):
    """a frase dele na mesa: a cicatriz, o medo, a lição"""
    m = _m(E['gente'][d]); c = X.CICATRIZ[m['ferida'][0]][1 if m['ferida'][1] else 0][0] if m.get('ferida') else None
    return '; '.join(x for x in ('goblin' if m.get('especie') else '', c, _sabe(m), 'fugiu da cadeia' if espera and m.get('cadeia') and not m.get('pronto') else '', 'já espera na estrada' if espera and m.get('pronto') else '') if x)


# ==================== COMO VOLTA ====================
def _atributos(p, m, nivel):
    import pessoas; at = pessoas.padrao(p['nome'], nivel, molde='arqueiro' if m['arma'][0] == 'arco' else 'guerreiro')['atributos']; return {k: max(v, p['atributos'].get(k, 0)) for k, v in at.items() if k in T.ATRIBUTOS}


def _cresce(E, d):
    """chegou o dia: ele sobe os níveis da volta, com os atributos que o nível dá, e espera na estrada"""
    p = E['gente'][d]; m = _m(p); eu = estado.eu(E); novo = max(p['nivel'] + X.NIVEIS, int(E['gente'][eu]['nivel'] * X.PERTO_DO_SEU)); at = _atributos(p, m, novo)      # (o ódio treina: nunca abaixo de três quartos do seu)
    ef = [['pessoa', d, 'nivel', 'soma', novo - p['nivel']]] + [['pessoa', d, f'atributos.{k}', 'poe', v] for k, v in at.items() if k in T.ATRIBUTOS and v > p['atributos'].get(k, 0)]
    est = m.get('estrada'); l = E['lugares'].get(est) or {}; falta = X.HOMENS[1] - l.get('bando', 0) if not m.get('especie') and l.get('tipo') == 'estrada' else 0
    if falta > 0:                                           # o bando da estrada dele é pouco: junta gente do lugar maior da ponta (o povo diminui, o bando cresce: a mesma conta do faminto que vira salteador)
        import regiao
        lid = max((x for x in l['ponta'] if regiao.povoado(E, x)), key=lambda x: (E['lugares'][x].get('pop') or 0, x), default=None); pop = (E['lugares'].get(lid) or {}).get('pop') or 0
        if pop > X.POVO_MIN: ef += [['lugar', est, 'bando', 'soma', falta], ['lugar', lid, 'pop', 'soma', -falta]] + [['lugar', lid, 'produz.' + k, 'poe', v] for k, v in regiao._escala_produz(E['lugares'][lid], (pop - falta) / pop)]
    estado.aplica(E, 'mestre', ef + [_poe(d, {k: x for k, x in dict(m, pronto=True).items() if k != 'guarda'})], quem=[d], texto=f"{p['nome']} juntou quem o seguisse, e espera na estrada")
    p = E['gente'][d]; falta = estado.pv_max(p) - p['pv']
    if falta > 0 or p.get('feridas'): estado.aplica(E, 'mestre', ([['pessoa', d, 'pv', 'soma', falta]] if falta > 0 else []) + [['ferida', d, 'sara', i] for i in reversed(range(len(p.get('feridas') or [])))], quem=[d], texto=f"{p['nome']} está inteiro outra vez")


def virada(E):
    """o dia virou: quem tem o dia marcado fica pronto, e espera"""
    if not (E.get('mundo') or {}).get('meta') or not duelo.vale(E) or not estado.eu(E) or estado.luta_aberta(E): return
    if __import__('ganchos').vale(E): _sem_mao(E)      # (variedade)
    for d in todos(E):
        m = _m(E['gente'][d])
        if not m.get('pronto') and _dia(E) >= m['volta']: _cresce(E, d)
    for d, p in sorted(E['gente'].items()):                 # o que o mundo decidiu de quem você soltou ou entregou: a mesa fica sabendo no dia seguinte
        m = _m(p); q = m.get('dizer') if m else None
        if not q or (p['estado'] != 'vivo' and (p.get('morte') or {}).get('dia') != _dia(E) - 1): continue
        if p['estado'] == 'vivo': estado.aplica(E, 'mestre', [_poe(d, {k: x for k, x in m.items() if k not in ('dizer', 'onde')})], quem=[d], texto=f"{p['nome']}: a notícia chegou")
        E['turno']['notas'].append('(à mesa) ' + dict(jurou=f"{p['nome']} jurou a vida a você, e espera {estado.em(E, p['lugar'])}: anda com você quando você chamar.", fugiu=f"{p['nome']} fugiu da cadeia {estado.de(E, m['onde']) if m.get('onde') in E['lugares'] else ''} antes da forca.".replace('  ', ' '),
                                                      forca=f"{p['nome']} foi para a forca {estado.em(E, p['lugar'])}.")[q])


def _homem(i, nivel, r):
    b = dict(nome=f'salteador {i + 1}', nivel=nivel, molde=r.choice(['guerreiro', 'guerreiro', 'arqueiro']), veste=dict(arma=[r.choice(['espada', 'lança', 'machado', 'adaga']), T.CATS[0]], armadura=['couro', T.CATS[0]]))
    if b['molde'] == 'arqueiro': b['veste']['arma'] = ['arco', T.CATS[0]]; b['linha'] = 'trás'
    return b


def _lado_dele(E, d, n, nivel, r, veste=None, sara=1):
    """o lado B da volta, como o cenário o pede: ele, com o que veste (`veste`: as categorias da arma e da armadura com que voltou), e n homens (os do bando, ou goblins)"""
    import itens, criaturas
    p = E['gente'][d]; m = _vestido(_m(p), veste); nm = p['nome']; faz = lambda t, x, **k: itens.item(t, x[1], f'{x[0]} de {nm}', **k)
    if m.get('especie'):
        c = criaturas.criatura('goblin', nome=nm, nivel=p['nivel'], posto=dict(arco='arqueiro').get(m['arma'][0], 'lanceiro' if m['arma'][0] == 'lança' else 'faca')); ele = dict(id=d, **{k: c[k] for k in ('povo', 'equip', 'atributos', 'maestria', 'linha') if k in c}); ele['atributos'] = dict(p['atributos'], **{k: max(v, (v + p['atributos'].get(k, 0)) // 2) for k, v in c['atributos'].items()})      # (o corpo do goblin, a meio caminho do homem que o nível daria: quem volta cresceu)
        eq = ele['equip'] = dict(ele['equip']); ele['maestria'] = p['maestria']      # (a mão, a arma e a armadura são as dele, na categoria desta volta: o posto só dá o escudo e o corpo)
        if m['arma'] != [eq['arma'].get('familia'), eq['arma'].get('cat')]: eq['arma'] = faz('arma', m['arma'], familia=m['arma'][0])
        if m.get('armadura') and m['armadura'][1]: eq['armaduras'] = [faz('armadura', m['armadura'], material=m['armadura'][0])]
        homens = [criaturas.no_cenario(b) if hasattr(criaturas, 'no_cenario') else b for b in criaturas.bando('goblin', r, n=n)] if n else []
        if n == 1: homens[0]['nome'] = 'goblin 1'
    else:
        arm = [faz('armadura', m['armadura'], material=m['armadura'][0])] if m.get('armadura') else []
        ele = dict(id=d, equip=dict(arma=faz('arma', m['arma'], familia=m['arma'][0]), arma2=None, escudo=None, armaduras=arm)); homens = [_homem(i, nivel, r) for i in range(n)]
    ele['lider'] = True
    if sara < 1: ele['pv'] = max(1, round(p['pv'] * sara))      # (quem sozinho já seria demais para o personagem veio antes de sarar de todo)
    if m.get('linha'): ele['linha'] = m['linha']
    return [ele] + homens


def _vestido(m, veste):
    """a marca dele com a arma e a armadura desta volta (quem não tinha armadura arranja uma de couro)"""
    if not veste: return m
    return dict(m, arma=[m['arma'][0], max(m['arma'][1], veste[0])], armadura=[m['armadura'][0], max(m['armadura'][1], veste[1])] if m.get('armadura') else ['couro', veste[1]] if veste[1] else None)


def _armas_da_volta(E, pid, m):
    """as vestes com que ele pode voltar, da mais fraca à mais forte (a armadura pesa menos que a arma), até a categoria do que o personagem usa e nunca acima de VESTE"""
    eq = estado.pecas(E, pid); a0, b0 = m['arma'][1], m['armadura'][1] if m.get('armadura') else 0; ta = min(X.VESTE, (eq['arma'] or {}).get('cat', 0)); tb = min(X.VESTE, max([x.get('cat', 0) for x in eq['veste']] + [0]))
    return sorted(((a, b) for a in range(a0, max(a0, ta) + 1) for b in range(b0, max(b0, tb) + 1) if (a, b) != (a0, b0)), key=lambda x: (3 * (x[0] - a0) + 2 * (x[1] - b0), x))


def _lado_seu(E, pid, v): return [pid] + [c for c in v.get('com', []) if (E['gente'].get(c) or {}).get('estado') == 'vivo']


def _ensaia(E, ids, B, m, escuro, semente, n=X.ENSAIOS_VOLTA):
    """a chance de o seu lado vencer esta luta, em n lutas corridas com dado à parte, todos no automático"""
    import luta, pessoas, itens, criaturas, bichos
    def faz(b):
        b = copy.deepcopy(b)
        if 'id' in b: return estado.lutador(E, b.pop('id'), **b)
        if isinstance(b.get('bicho'), str): esp = b.pop('bicho'); b.pop('nivel', None); return bichos.bicho(esp, **b)
        if 'veste' not in b: return b
        ve = b.pop('veste'); p = pessoas.padrao(b.pop('nome'), b.pop('nivel'), molde=b.pop('molde', 'guerreiro'), **b); g = lambda x: (x[0], itens.cat_i(x[1])); return pessoas.veste(p, arma=g(ve['arma']), armadura=g(ve['armadura']))
    A = [estado.lutador(E, k) for k in ids]; B = [faz(b) for b in B]; nome = B[0]['nome']; D0 = luta.D; v = 0.0
    try:
        luta.semente(semente)
        for _ in range(n):
            S = luta.nova(copy.deepcopy(A), copy.deepcopy(B), inicio='perto', tempo=['escuro'] if escuro else [], quieto=True); duelo._ceu(E, S, ids[0]); tempera(S, nome, m); luta.corre(S); v += 1 if S['fim'] == 'A' else 0 if S['fim'] == 'B' else 0.5
    finally: luta.D = D0
    return v / n


def _espera(E): return next((d for d in todos(E) if _m(E['gente'][d]).get('pronto')), None)


def no_caminho(E, pid, v, enc, L):
    """(viagem.anda, depois do encontro do bloco) quem o espera na estrada toma o lugar do encontro, num dos blocos do caminho"""
    if pid != estado.eu(E) or not duelo.vale(E): return enc
    d = _espera(E)
    if d and v['feitos'] >= estado.sorte_fixa(E, f"desafeto|{d}|{_m(E['gente'][d])['volta']}|{v['estrada']}").randrange(max(1, v['longe'])): return _encontro(E, pid, v, d)
    return enc


def _encontro(E, pid, v, d):
    """o encontro com ele: sozinho, se já pode com você; senão com homens (até 3, do que o bando daqui ou o ermo dele tem); se um homem a mais já é gente demais, ou se nem três bastam, vem mais bem armado. A sua chance, medida"""
    m = _m(E['gente'][d]); est = v['estrada']; l = E['lugares'][est]; r = estado.sorte(E, f'desafeto|volta|{d}'); escuro = E['relogio']['bloco'] in M.ESCUROS; ids = _lado_seu(E, pid, v)
    if m.get('especie'): conta = (m['ermo'], 'bichos.goblin') if m.get('ermo') in E['lugares'] else None; tem = int((E['lugares'][conta[0]].get('bichos') or {}).get('goblin', 0)) if conta else 0
    else:
        conta = next(((x, 'bando') for x in (est, m.get('estrada')) if x in E['lugares'] and E['lugares'][x].get('bando', 0) > 0), None); tem = E['lugares'][conta[0]]['bando'] if conta else 0
    lo, hi = R.VIAGEM['nivel'].get(l.get('perigo', 1), (3, 8)); s = zlib.crc32(f'{d}|{_dia(E)}'.encode()); tentou = []
    piso = X.ALVO - X.ALVO_FOLGA; W = E; w = duelo._com_o_melhor(E, pid)
    if w:                                                   # (quem guarda na bolsa coisa melhor do que veste: ele junta gente contra o que o personagem TEM; se veste menos, a chance que se diz, no fim, é a do que está vestido)
        B = _lado_dele(E, d, 0, 0, estado.sorte(E, f'desafeto|homens|{d}')); W = max((E, w), key=lambda x: _ensaia(x, ids, B, m, escuro, s + 50))
    def mede(n, nivel, veste=None, sara=1):                         # a chance DELE; a melhor das tentadas é a mais perto do alvo. O ensaio curto aponta; perto do alvo, o comprido, com outro dado, é que vale
        B = _lado_dele(E, d, n, nivel, estado.sorte(E, f'desafeto|homens|{d}'), veste, sara); i = 2 * len(tentou); c = 1 - _ensaia(W, ids, B, m, escuro, s + i)
        if (c <= X.SOBRA + X.ALVO_FOLGA if sara < 1 else c >= piso - X.ALVO_FOLGA) or not tentou: c = 1 - _ensaia(W, ids, B, m, escuro, s + i + 1, X.ENSAIOS_CERTOS)
        tentou.append((abs(c - X.ALVO), len(tentou), n, nivel, veste, sara, c)); return c
    c = mede(0, 0); com = [(n, nv) for n in range(1, min(X.HOMENS[1], tem) + 1) for nv in ((0,) if m.get('especie') else (min(X.NOVATO, lo), lo, hi))]
    if c < piso:
        for x in com:
            c = mede(*x)
            if c >= piso: break
        if c < piso or c > X.SOBRA:                         # nem com todos os homens que há (vem com eles), ou um homem a mais já é demais (vem sozinho): a arma e a armadura melhores
            x = com[-1] if com and c < piso else (0, 0)
            for veste in _armas_da_volta(W, pid, m):
                if mede(*x, veste) >= piso: break
    elif c > X.SOBRA:                                       # sozinho já é demais (quem começou por baixo, ou vive de ofício): a pressa o traz antes de sarar
        for x in X.MAL_SARADO:
            if mede(0, 0, None, x) <= X.ALVO + X.ALVO_FOLGA: break
    _, _, n, nivel, veste, sara, c = min(tentou)
    if len(tentou) > 1 or W is not E: c = 1 - _ensaia(E, ids, _lado_dele(E, d, n, nivel, estado.sorte(E, f'desafeto|homens|{d}'), veste, sara), m, escuro, s + 99, X.ENSAIOS_CERTOS)      # (escolhida entre várias, a sorte do ensaio a favoreceu: a que vai à mesa é medida outra vez, com outro dado)
    return dict(tipo='bando', n=1 + n, nivel=nivel, taxa=0, viu='eles', escuro=escuro, desafeto=d, conta=list(conta) if conta and n else None, chance=round(1 - c, 3), **({'veste': list(veste)} if veste else {}), **({'sara': sara} if sara < 1 else {}))


def encontro_diz(E, enc):
    """(viagem._diz_enc) a linha curta"""
    q = enc['n'] - 1; g = bool(_m(E['gente'][enc['desafeto']]).get('especie')); p = 'goblins' if g and q > 1 else 'goblin' if g else 'homens' if q > 1 else 'homem'
    return f"{E['gente'][enc['desafeto']]['nome']} fecha o caminho" + (f', com {q} {p}' if q else ', sozinha' if _dela(E['gente'][enc['desafeto']]) else ', sozinho')


def le(E, enc, v, fuga):
    """(viagem.le) o que se vê, a chance medida e as ordens"""
    d = enc['desafeto']; m = _m(E['gente'][d]); q = enc['n'] - 1; w = _vestido(m, enc.get('veste')); arm = w.get('armadura')
    traz = f" Traz {w['arma'][0]} ({T.CATS[w['arma'][1]]})" + (f" e {arm[0]} ({T.CATS[arm[1]]})" if arm else '') + (': veio mais bem armado' if enc.get('veste') else '') + '.' + (f" Veio antes de sarar: está com {round(100 * enc['sara'])}% do PV." if enc.get('sara') else '')
    return (f"NA ESTRADA ({v['feitos']} de {v['longe']} blocos): {encontro_diz(E, enc).upper()}. Nível {E['gente'][d]['nivel']}" + (f", {'os outros' if q > 1 else 'o outro'} no {enc['nivel']}" if q and enc['nivel'] else '') + f".{traz} Não quer prata: quer você. {diz(E, d)[:1].upper() + diz(E, d)[1:]}.\n"
            f"A sua chance, medida em {X.ENSAIOS_CERTOS} lutas de ensaio: {duelo.diz_chance(enc['chance'])}. `viagem.py atacar` · `viagem.py fugir` ({fuga}); fugir não {'a' if _dela(E['gente'][d]) else 'o'} tira da estrada.")


def lado_b(E, enc):
    """(viagem._luta_abre) o lado B da luta, no lugar dos salteadores de sempre"""
    return _lado_dele(E, enc['desafeto'], enc['n'] - 1, enc['nivel'], estado.sorte(E, f"desafeto|homens|{enc['desafeto']}"), enc.get('veste'), enc.get('sara', 1))


def abre(E, enc, arq):
    """(viagem._luta_abre, com a luta já aberta) põe nele a cicatriz, o medo e a lição, e diz no quadro"""
    import luta
    S = json.load(open(arq, encoding='utf-8')); d = enc['desafeto']; p = E['gente'][d]; medo = tempera(S, p['nome'], _m(p)); S['desafeto'] = dict(id=d, nome=p['nome'], diz=diz(E, d), medo=medo, ela=_dela(p)); luta.salva(S, arq)
    return luta.situacao(S)


# ==================== O FIM DA VOLTA ====================
def contas(E, pid, v, enc, S, campo, ficaram, mortos):
    """(viagem.acerta) as contas da luta com ele: (os efeitos, as linhas, quantos do bando DESTA estrada morreram). Os mortos que vieram de outra conta saem dela aqui"""
    import noticias
    d = enc['desafeto']; p = E['gente'][d]; m = _m(p); nm = p['nome']; f = next(x for x in S['L'] if x.get('id') == d); hoje = _dia(E); ef = []; L = []; est = v['estrada']; r = estado.sorte(E, f'desafeto|fim|{d}')
    cairam = sum(1 for x in S['L'] if x['lado'] == 'B' and x is not f and (x['estado'] == 'morto' or (campo and x['estado'] in ('caido', 'rendido')))); conta = enc.get('conta'); daqui = 0
    if cairam and conta and conta[0] in E['lugares']:
        if tuple(conta) == (est, 'bando'): daqui = cairam
        else:
            l = E['lugares'][conta[0]]; n = min(cairam, l.get('bando', 0) if conta[1] == 'bando' else (l.get('bichos') or {}).get('goblin', 0))
            if n: ef.append(['lugar', conta[0], conta[1], 'soma', -n]); L.append(f"{estado.tantos(n, 'dos homens dela' if _dela(p) else 'dos homens dele', 'dos homens dela' if _dela(p) else 'dos homens dele') if not m.get('especie') else estado.tantos(n, 'goblin')} a menos.")
    morto = p['estado'] != 'vivo'; na_mao = not morto and campo and f['estado'] in ('caido', 'rendido')
    if (morto or na_mao) and campo and ficaram:             # a bolsa dele é de quem ficou com o campo
        n = (p.get('morte') or {}).get('prata', 0) if morto else p.get('moedas', 0); lm = (p.get('morte') or {}).get('onde'); n = min(n, E['lugares'][lm]['estoque'].get('prata', 0)) if morto and lm in E['lugares'] else n if not morto else 0
        if n > 0:
            ef.append(['estoque', lm, 'prata', 'soma', -n] if morto else ['pessoa', d, 'moedas', 'soma', -n]); cada, resto = divmod(n, len(ficaram))
            ef += [['pessoa', q, 'moedas', 'soma', cada + (1 if i < resto else 0)] for i, q in enumerate(ficaram) if cada + (1 if i < resto else 0)]; L.append(f"A bolsa de {nm}: {n} de prata.")
    voltas = m['voltas'] + 1
    if morto: L.append(f"{nm} não volta mais."); ef += noticias.nova(E, est, f"{E['gente'][pid]['nome']} acabou com {nm}, que o caçava na estrada", 1, ('estrada',), ja=ef, quem=pid if E['gente'][pid]['estado'] == 'vivo' else None)
    elif na_mao: ef.append(_poe(d, dict(m, voltas=voltas, pronto=False, fim=NA_MAO, ate=hoje + X.DECIDE + 1, para=v['para'], **(dict(luta=__import__('cena_fala').da_luta(E, S, pid, f)) if S.get('var') else {})))); L.append(f"{nm} está {'viva' if _dela(p) else 'vivo'}, e na sua mão: a caixa pergunta o que fazer {'dela' if _dela(p) else 'dele'} (`caixa.py ver`).")
    elif not campo and (E['gente'][pid]['estado'] != 'vivo' or voltas >= X.VOLTAS): ef += [_poe(d, dict(m, voltas=voltas, pronto=False, fim=CANSOU))] + _esfria(E, d, pid); L.append(f"{nm} cobrou o que veio cobrar. Não volta mais.")
    elif voltas >= X.VOLTAS: ef += [_poe(d, dict(m, voltas=voltas, pronto=False, fim=CANSOU))] + _esfria(E, d, pid); L.append(f"{nm} escapou pela última vez: desistiu de você.")
    else:
        li = _mais(f, de=E['gente'][pid]['nome']) or m.get('licao'); novo = dict(m, voltas=voltas, pronto=False, volta=hoje + r.randint(*X.VOLTA), licao=li)
        ef.append(_poe(d, novo)); L.append(f"{nm} " + ('fica com o campo' if not campo else 'escapou outra vez') + f", e volta" + (f"; agora já sabe se guardar de {li}" if li and li != m.get('licao') else '') + '.'); E['turno']['notas'].append(f"(só o Mestre) {nm} volta no Dia {novo['volta']}")
    return ef, L, daqui


def _esfria(E, d, pid):
    """o rancor de quem se deu por satisfeito, foi preso ou mudou de lado"""
    r = ((E['gente'][d].get('afeto') or {}).get(pid) or {}).get('r', 0); return [['pessoa', d, f'afeto.{pid}', 'soma', dict(a=0, r=X.RANCOR_PAGO - r)]] if r > X.RANCOR_PAGO else []


def decide(E, pid, enc):
    """(viagem.acerta, depois das contas; nasce, na luta da cena) quem caiu na sua mão: a caixa pergunta. Solto, entregue à guarda (a forca), ou morto ali. O dado do mundo é rolado aqui, uma vez; a chance vai dita na letra.
    A guarda não quer goblin, nem quem não é procurado (o da cena que não é salteador): aí são duas letras"""
    import caixa, dons
    d = enc['desafeto']; p = E['gente'].get(d) or {}; m = _m(p)
    if not m or m.get('fim') != NA_MAO or p.get('estado') != 'vivo' or E['gente'][pid]['estado'] != 'vivo': return []
    hoje = _dia(E); r = estado.sorte(E, f'desafeto|solto|{d}'); solto = m.get('solto', 0) + 1; jura = solto >= 2 and r.random() < X.LADO; foge = r.random() < X.FOGE; base = {k: x for k, x in m.items() if k not in ('ate', 'para', 'guarda', 'luta')}; rendeu = bool((m.get('luta') or {}).get('rendeu'))
    para = m.get('para') if (E['lugares'].get(m.get('para')) or {}).get('pop') else E['gente'][pid]['lugar']; mais = m['voltas'] < X.VOLTAS; fama = (E['gente'][pid].get('fama') or 0) >= 1
    volta_ = lambda **k: [_poe(d, dict(base, fim=None, volta=hoje + r.randint(*X.VOLTA), **k) if mais else dict(base, fim=CANSOU, **k))] + ([] if mais else _esfria(E, d, pid))
    ef_s = [_poe(d, dict(base, solto=solto, fim=LADO, dizer='jurou')), ['pessoa', d, 'lugar', 'poe', para]] + _esfria(E, d, pid) + [['pessoa', d, f'afeto.{pid}', 'soma', dict(a=X.AFETO_DEVE, r=0)], ['pessoa', d, f'lacos.{pid}', 'poe', 'jurado'], ['pessoa', pid, f'lacos.{d}', 'poe', 'jurado']] if jura else volta_(solto=solto)
    ela = _dela(p); El = 'ela' if ela else 'ele'; So = 'solta' if ela else 'solto'; fim = f'e {El} volta' if mais else f'e {El} não volta mais'; morre = [['pessoa', d, 'estado', 'poe', 'morto']]; forca = [['pessoa', d, 'lugar', 'poe', para]] + morre; paga = [['pessoa', pid, 'fama', 'soma', X.FAMA_MATA]] if fama else []
    solta = f'{So} (' + (f'1 em 4 de jurar a vida a você, e vir junto; senão, {fim[2:]}' if solto >= 2 else fim) + ')'; mata = f'acabo com {El} ali' + (f' (custa {-X.FAMA_MATA} de fama: matou quem já não lutava)' if fama else '')
    nao = 'b'
    if rendeu:      # (variedade) matar quem se rendeu é a palavra quebrada, pelo mesmo preço dos presos
        import cena_fala
        q_, mata = cena_fala.mata_rendido(E, pid, m['luta'].get('lid'), m['luta'].get('ja')); paga = q_; mata = f'acabo com {El} ali' + mata
    if m.get('especie'): op = dict(a=solta, b=mata if rendeu else f'acabo com {El}'); ef = dict(a=ef_s, b=morre + (paga if rendeu else [])); nao = 'a' if rendeu else nao      # (ninguém chora por um goblin)
    elif m.get('guarda') is False: op = dict(a=solta, b=mata); ef = dict(a=ef_s, b=morre + paga); nao = 'a'
    else:
        op = dict(a=solta, b=f"entrego à guarda {estado.de(E, para)}: a forca{'' if dons.calado(E, pid) else f', e +{X.FAMA_PRESO} de fama'} (1 em 5 {El} foge da cadeia antes" + (', e volta)' if mais else ')'), c=mata)
        ef = dict(a=ef_s, b=(volta_(cadeia=True, dizer='fugiu', onde=para) if foge else [_poe(d, dict(base, dizer='forca'))] + forca) + dons.fama(E, pid, X.FAMA_PRESO), c=morre + paga)
    x = caixa.nova(E, d, f"a vida: {'se rendeu' if rendeu else 'caiu'} na luta, está {'desarmada' if ela else 'desarmado'} e na sua mão", hoje + X.DECIDE, op, ef, nao, motivo=diz(E, d))
    if x and m.get('luta'): __import__('cena_fala').iguala(E, d); op = E['mundo']['caixa'][x]['opcoes']      # (variedade) o preço é um por luta
    return [f"{x}: " + ' · '.join(f'{k}) {t}' for k, t in op.items())] if x else []


# ---------- (variedade) preso com você, e solto depois ----------
def preso_ef(E, pid, d):
    """(quedas.leva_preso) enquanto está preso com você, ele não caça ninguém"""
    m = _m(E['gente'][d])
    if not m or m.get('de') != pid or m.get('fim') not in (None, NA_MAO): return []
    return [_poe(d, dict({k: x for k, x in m.items() if k not in ('ate', 'para', 'guarda', 'luta', 'dizer')}, fim=NA_MAO, pronto=False))]


def solto_ef(E, pid, d, de_graca=False):
    """(os efeitos, a frase) de quem estava na sua mão e já não está: volta a caçar você. De graça, conta como solto: na segunda vez, 1 em 4 jura a vida a você"""
    p = E['gente'][d]; m = _m(p)
    if not m or m.get('de') != pid or m.get('fim') != NA_MAO or p.get('estado') != 'vivo': return [], ''
    r = estado.sorte(E, f'desafeto|livre|{d}'); El = 'ela' if _dela(p) else 'ele'; solto = m.get('solto', 0) + (1 if de_graca else 0); base = dict({k: x for k, x in m.items() if k not in ('ate', 'para', 'guarda', 'luta')}, solto=solto, pronto=False)
    if de_graca and solto >= 2 and r.random() < X.LADO:
        return [_poe(d, dict(base, fim=LADO)), ['pessoa', d, 'lugar', 'poe', E['gente'][pid]['lugar']]] + _esfria(E, d, pid) + [['pessoa', d, f'afeto.{pid}', 'soma', dict(a=X.AFETO_DEVE, r=0)], ['pessoa', d, f'lacos.{pid}', 'poe', 'jurado'], ['pessoa', pid, f'lacos.{d}', 'poe', 'jurado']], f' Na porta, {El} se vira e jura a vida a você: anda com você quando você chamar.'
    if m['voltas'] >= X.VOLTAS: return [_poe(d, dict(base, fim=CANSOU))] + _esfria(E, d, pid), f' E {El} não volta mais.'
    return [_poe(d, dict(base, fim=None, volta=_dia(E) + r.randint(*X.VOLTA)))], f' Mas não esquece: {El} ainda volta a caçar você.'


def _sem_mao(E):
    """quem ficou marcado como na sua mão, sem pedido aberto e sem estar preso (fugiu, outro o soltou, o pedido não pôde nascer): segue a vida dele"""
    import cena_fala
    eu = estado.eu(E)
    for d, p in sorted(E['gente'].items()):
        m = _m(p)
        if not m or m.get('fim') != NA_MAO or p.get('estado') != 'vivo' or _dia(E) <= m.get('ate', 0) or cena_fala.destino_de(E, d) is not None: continue
        ef, t = solto_ef(E, eu, d)
        if ef: estado.aplica(E, 'mestre', ef, quem=[d], texto=f"{p['nome']} já não está na mão de ninguém"); E['turno']['notas'].append(f"(à mesa) {p['nome']} já não está na sua mão.{t}")


# ==================== A MESA ====================
def mesa(E):
    """uma linha, e só quando importa: quem já o espera na estrada, e quem escapou nesta semana (os outros, no `desafeto.py ver`)"""
    eu = estado.eu(E)
    if not eu or E['gente'][eu].get('estado') != 'vivo' or not duelo.vale(E): return []
    L = [f"{E['gente'][d]['nome']} ({diz(E, d, True)})" for d in todos(E) if _m(E['gente'][d]).get('pronto') or _dia(E) - _m(E['gente'][d])['dia'] < M.SEMANA]
    return ['**Quem lhe quer mal:** ' + ' · '.join(L)] if L else []


def so_mestre(E):
    if not estado.eu(E) or not duelo.vale(E): return []
    L = [f"{E['gente'][d]['nome']} (nível {E['gente'][d]['nivel']}, volta {_m(E['gente'][d])['voltas'] + 1} de {X.VOLTAS}) " + ('espera na estrada' if _m(E['gente'][d]).get('pronto') else f"fica pronto no Dia {_m(E['gente'][d])['volta']}") for d in todos(E)]
    return ['desafetos: ' + ' · '.join(L)] if L else []


if __name__ == '__main__':
    a = sys.argv[1:]
    if a in (['ver'], ['mestre']):
        E_ = estado.carrega(); ds = todos(E_, a == ['mestre'])
        for d in ds: print(f"{E_['gente'][d]['nome']}: {diz(E_, d, True)}" + (f" · nível {E_['gente'][d]['nivel']} · volta no Dia {_m(E_['gente'][d])['volta']} · voltas {_m(E_['gente'][d])['voltas']} de {X.VOLTAS} · {_m(E_['gente'][d]).get('fim') or 'em aberto'}" if a == ['mestre'] else ''))
        if not ds: print('ninguém que tenha escapado de você anda à sua procura.')
    else: print(__doc__)
