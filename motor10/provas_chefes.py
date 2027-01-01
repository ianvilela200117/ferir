#!/usr/bin/env python3
"""provas_chefes.py — A ETAPA DA VARIEDADE, ÁREA 3: A PROVA DOS QUE TÊM NOME (chefes.py, tabelas_chefes.py; projeto/etapa_variedade/areas/03_monstros.md, seções 2.4 a 2.7, 4, 7 e 8).      (variedade)

As metas, escritas ANTES de rodar:
  CH1 A FORÇA: contra quatro homens do degrau dele, sem a resposta, o grupo vence de 25 a 45%; com ela, de 50 a 75% (o primeiro, contra dois do nível do jogador, 40 a 60% sem ela); e contra CADA um a resposta vale 8 pontos
      ou mais. Quem diz é a medida LONGA, de 1000 lutas ou mais de cada lado, sem folga, escrita em medidas_feras.json com a carimbada dos números que mediu; as poucas lutas que correm aqui são só o alarme.
  CH2 AS PARTES: cada um perde uma parte ou mais em dois jeitos de morrer ou mais; o que o caderno promete ("inteiro, se morrer por…") é o que a conta dá; a captura dá as três; a ferida grave estraga a sua.
  CH3 A LUTA GUARDADA: salva e relida no meio, segue dado por dado; sem S['var'], o corpo de sempre.
  CH3b A ORDEM DA TELA: a resposta de cada um e as seis ordens dos conjuntos, copiadas da tela, a luta aceita.
  CH4 O CONJUNTO: uma peça não faz nada, duas ligam o par, três o trio; a peça fora do corpo não conta. Os pontos: par até 4, trio até 8 (Épica), com a folga da amostra.
  CH4b NA CENA DELE: os quatro que um contra um não têm o que fazer (come-ferro, mão-leve, segura-teto, trovão-manco), em pares, cada um ganha, e na média 2 pontos ou mais; e o que eles dão que não é ponto.
  CH5 A ENTRADA E O CALENDÁRIO: um evento só, sem mudar ninguém; uma novidade por semana no máximo; o mesmo ermo só depois de 28 dias; em 360 dias, os rivais matam de 1 a 6; a virada em até 0,02 s por dia, 3 KB.
  CH6 OS QUATRO FINS: cada verbo com prazo volta ao número de antes, também quando dois mexem no mesmo campo; nenhum campo abaixo do piso; os fins abrem só com a página, e o "?" fica onde não se sabe.
  CH7 O CORPO: `enfrentar` deixa um corpo, um núcleo (nem zero nem dois; o Raro não tem) e uma morte; tira-se a parte com o bloco; a peça feita dela conta no conjunto; o save vale.
  CH7b EM CASA: os quatorze vencidos, cada um no lugar onde mora, ermo, masmorra ou outro: a luta fecha, um corpo, o núcleo certo, a conta do lugar certa.
  CH9 AS LIGAÇÕES: o par do Rescaldo com e sem (a lenha, o chão do ermo); a ferramenta no conjunto; a morte que a história pede leva alguém, e nunca do sangue do personagem; nenhum verbo mudo; as duas filas;
      o ato do personagem nos fatos do turno; o engano pela semente do mundo; dois núcleos entre duas viradas.
  CH2b A PARTE E A TABELA DOS MATERIAIS: as 43 na forma do contrato, a peça feita delas fala a essência e vale mais na luta; no mundo velho, nenhuma.
  CH8 SEM O MARCO: a virada, as telas, a oficina e o teste são os de antes.

Nada toca o save: tudo em memória, com a pasta do mundo trocada por uma temporária. Os lugares do calendário, neste mundo de prova, são cópias dos que ele tem.
Uso: python3 provas_chefes.py [forca|partes|materia|luta|tela|conjunto|na_cena|calendario|fins|corpo|casas|ligacoes|marco]     (tudo: até 60 s; semente fixa)
     python3 provas_chefes.py soma [N] [K ...]     (OBRIGATÓRIA quando a área 1 entrar: a soma inteira num corpo só, até 1,6 da melhor peça)
     python3 provas_chefes.py medir N [grava] [semente=S] [K ...]  ·  python3 provas_chefes.py medir_conjunto N [K ...]     (a medida larga)"""
import contextlib, copy, io, json, os, random, secrets, sys, tempfile, time

sys.dont_write_bytecode = True; AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI); os.chdir(AQUI)
_TMP = tempfile.TemporaryDirectory(prefix='provas_chefes_'); os.environ['MOTOR10_MUNDO'] = _TMP.name
_R = random.Random(11); secrets.randbelow = lambda n: _R.randrange(n); secrets.choice = lambda x: _R.choice(x)

import luta, bichos, feras, chefes, itens, ganchos as G, tabelas_criaturas as TC, tabelas_chefes as C, tabelas_segredo as SG, medidas_feras as MF
from pessoas import padrao, veste

FE = SG.FERAS; FALHAS = []; K = chefes.NOMES; CPU = lambda: sum(os.times()[:4]); T0 = CPU()      # o tempo que conta é o de processador (com o dos filhos): o do relógio mede a máquina cheia


def confere(ok, texto):
    print(('  passa  ' if ok else '  FALHA  ') + texto); sys.stdout.flush()
    if not ok: FALHAS.append(texto)


def _quieto(fn, *a, **k):
    with contextlib.redirect_stdout(io.StringIO()):
        try: return fn(*a, **k)
        except SystemExit as e: return 'recusa: ' + str(e)


# ---------- a força: o grupo que não sabe e o que sabe
GANHO = 8      # o piso, por chefe, do que a resposta vale
MATERIAL = {'come-ferro': {'metal:1': 2}, 'segura-teto': {'madeira:1': 2}, 'credor': {'sal': 2}}; CENA = {'segura-teto': dict(tempo=['água']), 'viuva': dict(lugar=dict(largura=2))}


def grupo(k, sabe):
    L = []; c = FE['CHEFE'][k]['cat']; carga = MATERIAL.get(k, {}) if sabe else {}
    def P(nm, nv, fam, mat, ca, ce, **mais):
        p = veste(padrao(nm, nv), arma=itens.item('arma', ce, familia=fam, efeitos=[dict(chave='nao_quebra')] if k == 'fiel' and sabe else None), armadura=(mat, ca), escudo=ce if itens.FAMILIAS[fam].get('maos', 1) == 1 else None, **mais)
        p.update(cv_carga=dict(carga), cv_sabe=[k] if sabe else [], fera_carga={}, da_var=['cv_carga', 'cv_sabe', 'fera_carga']); return p
    if k == 'come-ferro': return [P('h1', 13, 'malho', 'malha', 1, 2), P('h2', 13, 'lança', 'couro', 1, 1)]
    for i in range(4):
        som = k == 'sineiro' and sabe and i < 2; p = P(f'h{i + 1}', TC.REF[c], 'malho' if som else 'espada', 'malha', c, c, **({'elmo': None} if som else {}))
        if k == 'mao-leve' and sabe: p['cv_correia'] = True; p['da_var'].append('cv_correia')
        if k == 'trovao-manco' and sabe: p['cv_reserva'] = [dict(nome='adaga')]; p['da_var'].append('cv_reserva')
        if k in ('bolor', 'mae-do-brejo') and sabe: p['fera_carga'] = {'tocha': 4}
        if k == 'fiandeira' and i == 3: p['linha'] = 'trás'
        if k == 'rescaldo' and i > 1:      # dois magos: de raio, ou de gelo
            import tabelas_magia as TM
            q = padrao(p['nome'], TC.REF[c], 'mago'); veste(q, arma=('cajado', c) if 'cajado' in itens.FAMILIAS else None, armadura=('couro', c), foco=('varinha', c)); q.update(tradicao='arcana', linha='trás', feiticos=[f for f, x in TM.FEITICOS.items() if x.get('elem') == ('gelo' if sabe else 'raio') and x.get('tipo') == 'dano'][:3], cv_sabe=[k] if sabe else [], da_var=['cv_sabe']); p = q
        L.append(p)
    return L


def monta(k, sabe, quieto=True):
    d = dict(CENA.get(k, {})) if sabe else {}
    if k == 'trovao-manco': d['tempo'] = ['chuva']
    S = luta.nova(grupo(k, sabe), [chefes.monta(k)] + [bichos.bicho(e, nome=n, cat=c) for e, n, c in chefes.lacaios(k)], quieto=quieto, var=True, **d)
    if sabe and k in ('bolor', 'mae-do-brejo'): e = FE['CHEFE'][k]['corpo']; S['fera_sabe'] = [e, e + '@fraco']
    return S


def vence(k, sabe, n, semente=7):
    _R.seed(semente); v = 0
    for _ in range(n): S = monta(k, sabe); luta.corre(S); v += 0 if S['cv'].get('levou') else 1 if S['fim'] == 'A' else 0 if S['fim'] == 'B' else .5
    return 100 * v / n


FAIXA = lambda k: ((40, 60) if k == 'come-ferro' else (25, 45), (50, 75))      # sem a resposta; com ela
CARIMBO = lambda: MF.carimba([('chefes.py', '# O MUNDO: o que fica do corpo')], {x: v for x, v in vars(C).items() if x in LUTA}, {k: {q: x.get(q) for q in ('corpo', 'cat', 'nivel', 'ess', 'lacaios')} for k, x in FE['CHEFE'].items()}, MATERIAL, CENA, TC.REF)
LUTA = ('IMA', 'CASCA', 'CASCA_ATE', 'TETO_PV', 'TETO_CASAS', 'ESCORAS', 'RAIO_PV', 'RAIO_DESCE', 'AREIA_PARA', 'AREIA_NU', 'ESPORO', 'ESPORO_CD', 'BOCAS', 'VOLTA_CADA', 'VOLTA_ATRAS', 'AMPULHETA', 'FOGE_CASAS', 'GASTA_MAIS', 'SOPROS', 'SOPRO_ABRE', 'AGUA', 'BEBE_CADA', 'BEBE', 'OUVE_ACERTO', 'CANTA', 'SO_MAIS', 'SOM', 'RONDA_DEF', 'TRES', 'RECUO_PROT', 'SECO', 'SALGADO', 'VIGOR', 'LACAIOS')


def _um(x): return x[0], x[1], vence(*x)


def _todos(ks, n, semente=7, procs=2):
    """{K: [sem, com]}: dois de cada vez; cada um corre com a semente dele, e o resultado não depende da ordem"""
    from concurrent.futures import ProcessPoolExecutor; import multiprocessing as mp; r = {}
    with ProcessPoolExecutor(procs, mp_context=mp.get_context('fork')) as P_:
        for k, s, v in P_.map(_um, [(k, s, n, semente) for k in ks for s in (False, True)]): r.setdefault(k, []).append(v)
    return r


def fora(k, x):
    """SEM folga: na faixa sem a resposta, na faixa com ela, e a resposta vale o que promete"""
    (a, b), (c, d) = FAIXA(k); return not (a <= x['sem'] <= b and c <= x['com'] <= d and x['com'] - x['sem'] >= GANHO)


def forca(n=12):
    print('CH1 a força'); m = MF.le('chefes'); L = m.get('linhas') or {}
    confere(m.get('carimbo') == CARIMBO() and set(L) == set(K) and all(x['n'] >= 1000 for x in L.values()), 'a medida longa é a dos números de agora, com 1000 lutas ou mais de cada lado contra cada um dos quatorze (senão: `python3 provas_chefes.py medir 1000 grava`)')
    if L:
        ruim = [k for k in K if k in L and fora(k, L[k])]; a, b = ([L[k][q] for k in K if k in L] for q in ('sem', 'com')); print('      ' + ' · '.join(f"{k} {L[k]['sem']:.0f}/{L[k]['com']:.0f}" for k in K if k in L))
        confere(not ruim, f'sem folga nenhuma, cada um na faixa (de 25 a 45 sem a resposta, o primeiro de 40 a 60; de 50 a 75 com ela), e saber vale {GANHO} pontos ou mais contra CADA um ({", ".join(ruim) or "os quatorze"})'); q, z = sum(a) / len(a), sum(b) / len(b); confere(25 <= q <= 45 and 50 <= z <= 72 and z - q >= 18, f'e na média: {q:.0f}% sem, {z:.0f}% com: saber vale {z - q:.0f} pontos')
        r = _todos(K, n); f = 3.5 * 50 / n ** .5; solta = [f'{k} {v[0]:.0f}/{v[1]:.0f}' for k, v in r.items() if k in L and (abs(v[0] - L[k]['sem']) > f or abs(v[1] - L[k]['com']) > f)]; mm = [sum(v[i] for v in r.values()) / len(r) for i in (0, 1)]
        confere(not solta and abs(mm[0] - q) <= f / 14 ** .5 and abs(mm[1] - z) <= f / 14 ** .5, f'o alarme: {n} lutas de cada lado, agora, não desmentem o escrito (média {mm[0]:.0f}/{mm[1]:.0f}; {", ".join(solta) or "nenhum"})')


def medir(n, ks, semente=4242, grava=False):
    """a medida longa, SEM folga: sai com erro se algum ficar fora. Com `grava`, fica escrita em medidas_feras.json"""
    ruim = []; car = CARIMBO()
    for k in ks or K:
        a, b = _todos([k], n, semente)[k]; x = dict(sem=round(a, 1), com=round(b, 1), n=n, semente=semente); r = fora(k, x); ruim += [k] if r else []
        print(f'{k:14} sem {a:5.1f}%   com {b:5.1f}%   saber vale {b - a:+.1f}{"   FORA" if r else ""}'); sys.stdout.flush(); grava and MF.grava('chefes', car, {k: x}, so=True)
    print('fora: ' + (', '.join(ruim) or 'nenhum')); return bool(ruim)


# ---------- as partes
def partes():
    print('CH2 as partes'); js = [j for j in C.JEITO if j not in ('captura', 'sono', 'engano')]; ok = []; diz = []
    for k in K:
        t = {p for p, *_ in C.DEIXA[k][0]}; r = {j: set(chefes._partes(k, j)) for j in js}; ok.append(sum(x != t for x in r.values()) >= 2 and set(chefes._partes(k, 'captura')) == t == set(chefes._partes(k, 'sono')) and len(chefes._partes(k, 'engano')) == 1)
        for j in C.DEIXA[k][1]: diz.append((k, j, r.get(j, set(chefes._partes(k, j)) if j in C.JEITO else t) == t))
    confere(all(ok), 'cada um perde parte em dois jeitos ou mais; preso ou dormindo, as três; enganado, uma'); ruim = [f'{k}/{j}' for k, j, x in diz if not x]; confere(not ruim, f'o jeito que o caderno chama de inteiro deixa as três ({", ".join(ruim) or "todos"})')
    g = [(k, r, p) for k in K for p, *_ in C.DEIXA[k][0] for r, q in C.GRAVE.items() if q == p]; confere(g and all(p not in chefes._partes(k, 'magia' if p not in C.JEITO['magia']['estraga'] else 'corte', None, [r]) for k, r, p in g) and all(p in chefes._partes(k, 'captura', None, [r]) for k, r, p in g), 'a ferida grave estraga a parte dela; no capturado, não')
    confere(len(chefes.MATERIAL) == sum(len(C.DEIXA[k][0]) for k in K) + 1 and all(C.PARTES[p]['obra'] for k in K for p, *_ in C.DEIXA[k][0]), f'as {len(chefes.MATERIAL)} matérias de nome (com a que um deles dá curado) têm nome só delas e casa na oficina')


# ---------- a parte vira matéria de nome, na tabela da área 1
def materia():
    print('CH2b a parte e a tabela dos materiais'); import etapa_variedade, estado, essencias as ES, oficio, tabelas_essencias as TE, provas_caca as PC, tabelas_mundo as M, tabelas_materiais as TM
    meus = lambda: {m for m, x in TM.MATERIAL.items() if x['de'] == 'chefe'}
    try:
        E0, _ = mundo(marco=False); G.registra(E0); a = dele = set(TM.MATERIAL); outros = lambda: set(TM.MATERIAL) - meus(); E, eu = mundo(); G.registra(E); b = {m: x for m, x in TM.MATERIAL.items() if m in meus()}; pede = ('nome', 'base', 'cat', 'essencia', 'segunda', 'sinal', 'defeito', 'trato', 'vivo', 'onde', 'de', 'dono', 'lei', 'sobre', 'grupo')
        confere(a == outros() and set(b) == set(chefes.MATERIAL) and len(b) == 43, f'no mundo com o marco as {len(b)} entram pela porta do quadro (ganchos.registra); no velho, nenhuma')
        ruim = [(m, [c for c in pede if c not in x]) for m, x in b.items() if any(c not in x for c in pede) or x['essencia'] not in TE.E or not x['sinal'] or not x['defeito'] or set(x['trato']) != {'k', 't', 'a', 'b'} or x['base'] not in ('metal', 'couro', 'osso', 'madeira', 'erva', 'peçonha') or ES.da_peca(dict(cat=x['cat'], materia_de=m)) != [(x['essencia'], ES.nivel(x['cat']), 'matéria')]]
        confere(not ruim and len({x['sinal'] for x in b.values()}) == 43, f"cada uma na forma do contrato, com sinal só dela, e a peça feita dela fala a essência ({ruim[:2] or 'as 43'})")
        # a parte tirada serve numa obra: a presa de um deles, na bancada, pelo caminho do jogo
        mat = 'colmilho-de-coroa'; ap = lambda ef: estado.aplica(E, 'mestre', ef, texto='prova'); PC.cacador(E, eu, nivel=90, cat=3, kit='espada', mao=8); p = E['gente'][eu]; p['lugar'] = next(k for k, l in E['lugares'].items() if l.get('tipo') == 'capital'); p['maestria'].update(forja=8); p['atributos'] = {k: 200 for k in p['atributos']}
        import materiais; ap(chefes._guarda_ef(E, eu, mat, 2, 1)); ap(materiais.ensina_ef(E, eu, mat, trato=True)); tem = E['gente'][eu]['carga'].get(mat + ':2', 0)
        for m in M.MATERIAS: E['gente'][eu]['carga'].update({f'{m}:{c}': 60 for c in range(3)})
        R = _quieto(oficio.forjar, E, eu, dict(oficio.molde('arma', 2, familia='espada'), materia_de=mat, trato='a'), blocos=1)
        for _ in range(40):
            q = E['gente'][eu]; q['corpo'].update(fome=0, sono=0, cansaco=0); oid = R.get('obra') if isinstance(R, dict) else None
            if oid in E['itens']['obras']:
                if E['itens']['obras'][oid].get('apuro'): import forja_alta; _quieto(forja_alta.c_escolhe, E, eu, [oid, 'pressa' if 'pressa' in forja_alta.saidas(E['itens']['obras'][oid]['apuro']['k']) else 'b'])      # (variedade) a obra que pergunta: a pressa (ou b, onde a pressa não se oferece), e segue
                R = _quieto(oficio.continua, E, eu, oid)
        it = next((i for i in E['itens']['itens'].values() if i.get('materia_de') == mat), {})
        confere(tem == 1 and it.get('conjunto') == 'coroa-rasa' and ES.da_peca(it)[:1] == [('elo', ES.nivel(min(it.get('cat', 0), 3)), 'matéria')], f"guardada na carga como toda matéria, vira {it.get('nome', R)}: fala {ES.da_peca(it)} e conta no conjunto")
        # na luta, a peça da parte não é a comum: contra o que ela quebra
        def luta_(m, esp):
            _R.seed(9); v = 0
            for _ in range(100): S = luta.nova([veste(padrao('h', 125), arma=dict(itens.item('arma', 3, familia='espada'), **({'materia_de': m} if m else {})), armadura=('malha', 3), escudo=3)], [bichos.bicho(esp)], quieto=True, var=True); luta.corre(S); v += S['fim'] == 'A'; w = S['L'][0]['arma']
            return round(100 * v / 100), w.get('ess')
        x, y = luta_(None, 'basilisco'), luta_('bico-de-trovão', 'basilisco'); confere(not x[1] and y[1] and y[0] > x[0], f'a espada do bico contra quem o raio quebra: {x[0]}% com a comum, {y[0]}% com a dela')
        G.registra(E0); confere(set(TM.MATERIAL) == dele, 'e no mundo velho que se abre depois elas saem, sem tocar nas dos outros')
    finally: pass


# ---------- a luta guardada, e a sem var
def guardada():
    print('CH3 a luta guardada'); ruim = []
    for k in K:
        _R.seed(5); S = monta(k, True); luta.corre(S, passos=1) if 'passos' in luta.corre.__code__.co_varnames else [luta.rodada(S) for _ in range(2) if not S['fim']]
        a = copy.deepcopy(S); b = json.loads(json.dumps(S, ensure_ascii=False)); e = _R.getstate(); luta.corre(a); _R.setstate(e); luta.corre(b)
        if json.dumps(a, sort_keys=True, ensure_ascii=False) != json.dumps(b, sort_keys=True, ensure_ascii=False): ruim.append(k)
    confere(not ruim, f'salva e relida no meio, segue dado por dado ({", ".join(ruim) or "os quatorze"})')
    r = []
    for x in (False, True):
        _R.seed(8); b = bichos.bicho('lobo', nome='lobo'); b.update({'chefe_k': 'coroa-rasa'} if x else {}); S = luta.nova([veste(padrao('h', 13), arma=('espada', 1))], [b], quieto=True); luta.corre(S); r.append((S['fim'], S['r'], [(f['nome'], f['pv'], f['estado']) for f in S['L']], 'cv' in S))
    confere(r[0] == r[1] and not r[1][3], 'sem S[\'var\'], o nome não muda nada: a mesma luta, dado por dado')


def tela():
    """as ordens dos que têm nome e as dos conjuntos, copiadas da tela: a luta aceita cada uma"""
    print('CH3b a ordem da tela'); import agora; ruim = []; viu = set()
    def ve(S, quem_):
        f = luta.por_nome(S, quem_); f['controla'] = True
        for cru in [o for o in G.junta('luta.opcoes', S, f) if o['k'].startswith(('chefe/', 'conj/'))]:
            o = next(x for x in agora.opcoes(S, f) if x['k'] == cru['k']); viu.add(o['k'])
            if cru['pode'] != o['pode']: ruim.append((o['ordem'], o['porque'])); continue
            if '`' + cru['ordem'] + '`' not in '\n'.join(agora.linhas(S)): ruim.append((o['ordem'], 'não está na tela'))
            if o['pode'] and str(_quieto(luta.ordem, copy.deepcopy(S), f"{quem_}: {o['ordem']}")).startswith('recusa'): ruim.append((o['ordem'], 'recusada'))
    for k in chefes.RESPOSTA:
        for perto in (True, False):
            _R.seed(5); S = monta(k, True); chefes._arma(S); b = next(f for f in S['L'] if f.get('chefe_k')); [f.update(x=b['x'] - (1 if perto else 9)) for f in S['L'] if f['lado'] == 'A']; ve(S, S['L'][0]['nome'])
    for k in ('come-ferro', 'credor', 'viuva', 'coroa-rasa', 'fiel'):
        _R.seed(5); S = luta.nova(homens(k, 3, 'a', 2), homens(k, 0, 'b', 2), quieto=False, var=True); f = S['L'][0]; f['cv_carga'] = {'metal:1': 2}; S['itens'][f['arma']['item']]['dur'][0] = 1; ve(S, f['nome'])
    S = copy.deepcopy(S); f = S['L'][0]; f['cv_soltou'] = {'tronco': f['partes'].pop('tronco', None)}; ve(S, f['nome'])
    pede = {f'chefe/{q}' for q in chefes._DE} | {f'conj/{x}' for x in ('mastigar', 'emprestado', 'grito', 'junto', 'marcar', 'vestir')}; confere(not ruim and viu == pede, f'{len(viu)} ordens da tela, e a luta aceita cada uma ({ruim[:3] or sorted(pede - viu) or "todas"})')


# ---------- o conjunto
def homens(k, n, z, q, c=3, nu=None):
    L = []
    for i in range(q):
        p = veste(padrao(f'{z}{i + 1}', TC.REF[c]), arma=('espada', c), armadura=('malha', c), escudo=c); p.update(conj={k: n} if n and not i else {}, cv_carga={'metal:1': 3} if k == 'come-ferro' else {}, da_var=['conj', 'cv_carga']); L.append(p)
        if nu and not i: p['equip']['arma'].update(nucleo_de=nu, nucleo_cat=c, nucleo_grau=0, nucleo_humor='desperto')
    return L


def pontos(k, n, N, q=1, nu=None):
    _R.seed(5); v = 0
    for i in range(N):
        A, B = homens(k, n, 'a', q, nu=nu), homens(k, 0, 'b', q); m = 'AB'[i % 2]; S = luta.nova(*((A, B) if m == 'A' else (B, A)), quieto=True, var=True); luta.corre(S); v += 1 if S['fim'] == m else .5 if S['fim'] not in ('A', 'B') else 0
    return round(100 * v / N - 50, 1)


def medir_conjunto(N, ks):
    for q in (1, 3):
        z = pontos('sineiro', 0, N, q)
        for k in ks or K: print(f'{q} contra {q} · {k:14} par {pontos(k, 2, N, q) - z:+5.1f}   trio {pontos(k, 3, N, q) - z:+5.1f}'); sys.stdout.flush()


def conjunto():
    print('CH4 o conjunto'); r = []
    for k in K:
        S = luta.nova(homens(k, 3, 'a', 1), homens(k, 0, 'b', 1), quieto=True, var=True); f = S['L'][0]; g = f['conj']; x = []
        for n in (1, 2, 3): f['conj'] = {k: n}; x.append((chefes.par(S, f, k), chefes.trio(S, f, k)))
        f['conj'] = g; r.append(x == [(False, False), (True, False), (True, True)])
    confere(all(r), 'uma peça não faz nada; duas ligam o par; três, o trio'); N = 60; m = [(k, pontos(k, 3, N)) for k in ('sineiro', 'fiel', 'credor', 'viuva', 'mae-do-brejo', 'fiandeira')]; fo = 100 / N ** .5 * 1.3; confere(all(v <= 8 + fo for _, v in m), 'o trio, um contra um, na folga da amostra: ' + ', '.join(f'{k} {v:+}' for k, v in m))

    x = [(k, e, pontos(k, 3, N, 1, e)) for k, e in (('credor', 'hidra'), ('fiel', 'vampiro'))]; confere(all(v <= 1.6 * 9 + fo for *_, v in x), 'e o trio com um núcleo na mesma pessoa, até 1,6 do teto da melhor peça: ' + ', '.join(f'{k} com {e} {v:+}' for k, e, v in x))


# ---------- o conjunto na cena dele: quatro que um contra um, em campo limpo, não têm o que fazer
def _gasta(p, x):
    for it in [p['equip']['arma'], p['equip']['escudo']] + p['equip']['armaduras']:
        if it: it['dur'][0] = max(1, int(it['dur'][1] * x))


def _mago_de(f, c=3, nv=70):
    q = padrao('m1', nv, 'mago'); veste(q, armadura=('couro', c), foco=('cajado', c)); q.update(tradicao='arcana', feiticos=[f], linha='trás'); return q


def cena_de(k, n, par=False):
    """(quem leva, o outro lado, como a luta começa) na cena em que o conjunto de k tem o que fazer"""
    q = 1 if k in ('come-ferro', 'mao-leve') else 2; a = homens(k, n, 'a', q); d = {}; b = homens(k, 0, 'b', 1)
    if k == 'come-ferro': [_gasta(p, .05) for p in a]                                   # a peça no fim da vida
    elif k == 'mao-leve': veste(b[0], arma=('espada', 3), armadura=('placa', 3), escudo=3)      # quem vive da armadura
    elif k == 'trovao-manco': b = [_mago_de('raio')] + b; d = dict(inicio='longe')
    elif par: b = homens(k, 0, 'b', 3); veste(a[0], arma=('espada', 3), armadura=('placa', 4), escudo=4); veste(a[1], arma=('arco', 3), armadura=('couro', 1)); a[1]['equip']['escudo'] = None      # guardar um arqueiro, cercado
    else: b = [_mago_de('bola-de-fogo')] + b; d = dict(inicio='longe')
    return a, b, d


def na_cena(n=110):
    """em pares: a mesma semente com e sem o conjunto"""
    print('CH4b na cena dele')
    def corre(k, x, par):
        out = []
        for i in range(n):
            _R.seed(100 + i); a, b, d = cena_de(k, x, par); S = luta.nova(a, b, quieto=True, var=True, **d)
            if k == 'segura-teto': S['L'][0].update(guarda='a2')
            luta.corre(S); out.append(1 if S['fim'] == 'A' else 0 if S['fim'] == 'B' else .5)
        return out
    m = {}
    for k, x, par in (('come-ferro', 2, True), ('mao-leve', 3, False), ('segura-teto', 2, True), ('segura-teto', 3, False), ('trovao-manco', 2, False), ('trovao-manco', 3, False)):
        d = [p - q for p, q in zip(corre(k, x, par), corre(k, 0, par))]; u = sum(d) / n; m[f'{k}, {"par" if x == 2 else "trio"}'] = (100 * u, 100 * (sum((v - u) ** 2 for v in d)) ** .5 / n)
    v = [x for x, _ in m.values()]; confere(all(x > 0 or x + e >= 2 for x, e in m.values()) and sum(v) / len(v) >= 2 and all(x <= 8 + 2 * e for x, e in m.values()), 'na cena de cada um, em pares: ' + '; '.join(f'{k} {x:+.1f} ±{e:.1f}' for k, (x, e) in m.items()))
    # o que não é ponto: o metal da peça que ele quebra, a peça que cai no chão, o que se vê ao abrir
    ferro = chao = 0
    for i in range(40):
        _R.seed(300 + i); a, b = homens('come-ferro', 3, 'a', 1), homens('come-ferro', 0, 'b', 1); _gasta(b[0], .02); S = luta.nova(a, b, quieto=True, var=True); luta.corre(S); ferro += sum((S['L'][0].get('cv_ganhou') or {}).values()); mais_ = max(0, max((S['L'][0].get('cv_ganhou') or {'': 0}).values()) - 1)
        x, y, _ = cena_de('mao-leve', 3); S = luta.nova(x, y, quieto=False, var=True); luta.corre(S); chao += any('cai no chão' in str(z) or 'arranca' in str(z) for z in S['log'])
    x, y, _ = cena_de('mao-leve', 2); x[0]['controla'] = True; S = luta.nova(x, y, quieto=False, var=True)
    try: luta.passo(S)
    except SystemExit: pass
    vista = [z for z in S['log'] if 'o que vale mais ali' in str(z)]; confere(ferro >= 5 and not mais_ and chao >= 10 and bool(vista), f'e o que não é ponto: a peça que ele quebra rende metal ({ferro} em 40 lutas), a fivela solta a armadura no chão ({chao} em 40), e a melhor peça deles aparece ao abrir')


# ---------- a soma inteira num corpo só (contrato §5: matéria + par + trio + núcleo até 1,6 da melhor peça)
SOMA = (('credor', 'hidra'), ('fiel', 'vampiro'), ('mae-do-brejo', 'lobisomem'), ('fiandeira', 'elemental-do-fogo'))


def soma(n=400, ks=()):
    """OBRIGATÓRIA para quem junta as áreas, assim que a 1 entrar: o mesmo homem com só a matéria, só o par, o trio, só o núcleo, e tudo junto, em pares. Sem a área 1 a matéria vale o que a essência dela já vale.
    Sai com erro se a soma passa de 1,6 vez a melhor peça sozinha, com um desvio da amostra em cada ponta"""
    import types, essencias as ES
    try: import tabelas_materiais as TM; tem1 = True
    except ImportError: TM = types.ModuleType('tabelas_materiais'); TM.MATERIAL = {}; sys.modules['tabelas_materiais'] = TM; tem1 = False
    for m in chefes.MATERIAL: TM.MATERIAL.setdefault(m, chefes.material(m))
    print('a área 1 está aqui: a matéria vale o que ela diz' if tem1 else 'A ÁREA 1 AINDA NÃO ESTÁ AQUI: a matéria vale só a essência dela. Rodar outra vez quando ela entrar'); mau = []
    def corre(k, conj, mat, nu):
        out = []
        for i in range(n):
            _R.seed(500 + i); a, b = homens(k, conj, 'a', 1, nu=nu), homens(k, 0, 'b', 1); eq = a[0]['equip']; onde = dict(arma=[eq['arma']], escudo=[eq['escudo']], armadura=eq['armaduras'])
            for t, m in mat.items(): [p.update(materia_de=m) for p in onde[t] if p]
            m = 'AB'[i % 2]; S = luta.nova(*((a, b) if m == 'A' else (b, a)), quieto=True, var=True); luta.corre(S); out.append(1 if S['fim'] == m else .5 if S['fim'] not in ('A', 'B') else 0)
        return out
    for k, e in SOMA:
        if ks and k not in ks: continue
        mat = {}; tipo = lambda x: [t for t, _ in C.PARTES[x['parte']]['obra']] if isinstance(C.PARTES.get(x['parte'], {}).get('obra'), (list, tuple)) else []
        for m, x in chefes.MATERIAL.items():      # cada parte na peça dele em que ela serve
            t = next((t for t in ('arma', 'armadura', 'escudo') if x['k'] == k and t in tipo(x) and t not in mat), None); mat.update({t: m} if t else {})
        z = corre(k, 0, {}, None); r = {}
        for nm, a in (('matéria', (0, mat, None)), ('par', (2, {}, None)), ('trio', (3, {}, None)), ('núcleo', (0, {}, e)), ('tudo', (3, mat, e))): d = [p - q for p, q in zip(corre(k, *a), z)]; u = sum(d) / n; r[nm] = (100 * u, 100 * (sum((v - u) ** 2 for v in d)) ** .5 / n)
        t, et = r.pop('tudo'); mel = max(r, key=lambda x: r[x][0]); b, eb = r[mel]; lim = 1.6 * max(b + eb, 0); ok = t - et <= lim; mau += [] if ok else [k]
        print(f'{k} com {e}: ' + ' · '.join(f'{x} {v:+.1f}' for x, (v, _) in r.items()) + f' · TUDO {t:+.1f} ±{et:.1f}; a melhor é {mel}, e 1,6 dela dá {1.6 * b:+.1f}' + ('' if ok else '   PASSOU')); sys.stdout.flush()
    print('passou de 1,6: ' + (', '.join(mau) or 'nenhum')); return bool(mau)


# ---------- o mundo de prova
def povoa(E):
    """os lugares do calendário, neste mundo: cópias dos que ele tem, com a chave que o calendário usa"""
    L = E['lugares']; vil, er, ms = ([k for k, l in L.items() if f(l)] for f in (lambda l: l.get('pop'), lambda l: l.get('tipo') == 'ermo', lambda l: l.get('tipo') == 'masmorra')); es = next(l for l in L.values() if l.get('tipo') == 'estrada'); vs = [v for f in FE['FIM'].values() for v in f['matar']] + [v for n in FE['FIM_NUM'].values() for v in n['eng'][3] + n['cura'] + n['favor']] + [v for x in FE['SUCESSOR'].values() for v in x]
    nec = {x[3] for x in FE['CALENDARIO'] if x[3]} | {FE['CHEFE'][k]['onde'] for k in K} | {v[2] if v[0] == 'frente' else v[1] for v in vs if len(v) > 1 and v[0] != 'morre'} | set(FE['RUMO'])
    casas = {v for v in nec if any(x[0] in ('produz', 'adoece', 'frente', 'raio', 'inverno', 'dívida', 'ratos') and v in x[1:3] for x in vs)} | {FE['RUMO'][2]}
    ha = {'|'.join(sorted(l['ponta'])) for l in L.values() if l.get('tipo') == 'estrada'}; par = [[a, b] for a in vil for b in vil if a < b and '|'.join((a, b)) not in ha]
    for i, k in enumerate(sorted(nec)):
        if k in L: continue
        if k.startswith('estrada'): L[k] = dict(copy.deepcopy(es), nome=k, ponta=par.pop())
        elif k.startswith(('ruinas', 'mina')):
            L[k] = dict(copy.deepcopy(L[ms[i % len(ms)]]), nome=k, em='em ' + k, vizinhos=[vil[i % len(vil)]], portas={}, entrada=f'{k}_1', vagantes={'esqueleto': 3}, niveis=[dict(n=n, cat=1, salas=[f'{k}_{2 * n - 1}', f'{k}_{2 * n}']) for n in (1, 2)])
            for s in range(1, 5): L[f'{k}_{s}'] = dict(nome='sala', em='na sala', cat=1, atento=0, tipo='sala', masmorra=k, nivel=(s + 1) // 2, estoque={}, vizinhos=[f'{k}_{x}' for x in (s - 1, s + 1) if 1 <= x <= 4])
        elif k in casas: L[k] = dict(copy.deepcopy(L[vil[i % len(vil)]]), nome=k, vizinhos=[])
        else: L[k] = dict(copy.deepcopy(L[er[i % len(er)]]), nome=k, em='em ' + k, vizinhos=[vil[i % len(vil)]]); [L[k].pop(z, None) for z in ('covil', 'dragao')]
    for k in FE['CHEFE_SOLTO']:
        d = FE['CHEFE'][k]; l = L[d['onde']]
        if not __import__('estado').especie(d['corpo']): continue      # o que só existe na luta não anda na conta do lugar
        for c in (('vagantes',) if l['tipo'] == 'masmorra' else ('bichos', 'teto')): l[c][d['corpo']] = 1


def mundo(s=5, marco=True):
    import gera, etapa_variedade, cria, estado
    E = _quieto(gera.mundo, s)[0]; povoa(E); bs = cria.bercos(E)
    if marco: etapa_variedade.entra(E, frentes=('feras',))
    _quieto(cria.nasce, E, 'humano', next(i for i, b in enumerate(bs) if b['molde'] == 'caça'), 'caça', 'Prova'); G.carrega(); return E, estado.eu(E)


def calendario():
    print('CH5 a entrada e o calendário'); import estado
    E, eu = mundo(marco=False); a = copy.deepcopy(E); import etapa_variedade; etapa_variedade.entra(E, frentes=('feras',)); O = lambda: E['mundo']['oculto']; E['relogio']['eventos'] = a['relogio']['eventos']; q = {c for c in E if json.dumps(E[c], sort_keys=True, default=str) != json.dumps(a.get(c), sort_keys=True, default=str)}
    confere(all(chefes.reg(E, k).get('estado') == 'vivo' and not chefes.reg(E, k).get('acorda') for k in K) and len(O()['feras/ordem']) == len(FE['CALENDARIO']) and not q & {'gente', 'itens', 'relogio', 'lugares'}, f"os quatorze gravados, dormindo, e a fila de {len(O()['feras/ordem'])}; nem gente, nem peça, nem lugar, nem hora mudou"); n0 = len(O()['feras/ordem']); chefes.efeitos_entrada(E); confere(not any(x[0] == 'mundo' and x[2].startswith('chefe/') for t in chefes.efeitos_entrada(E) for x in t[1]), 'e a segunda entrada não os grava outra vez')
    mort = []; tempo = []; maior = 0; semana = 0; mexeu = {}; cedo = 0; d = 360; ap = estado.aplica; tam = [0]
    def espia(E_, tipo, ef, **k): tam[0] = max(tam[0], len(json.dumps(ef, ensure_ascii=False).encode()) if tipo == 'variedade' and k.get('texto', '').startswith('(segredo do Mestre) os que') else 0); return ap(E_, tipo, ef, **k)
    estado.aplica = espia
    for s in (5, 6, 8):
        E, eu = mundo(s) if s != 5 else (E, eu); O = lambda: E['mundo']['oculto']; t = time.time(); n = len(O()['feras/ordem']); ult = {}
        for _ in range(d):
            E['relogio']['dia'] += 1; chefes.virada(E); m = len(O()['feras/ordem']); semana = max(semana, n - m - (1 if any(x[0] == 'núcleo' for x in ordem_) and not any(x[0] == 'núcleo' for x in O()['feras/ordem']) else 0)) if _ and E['relogio']['dia'] % 7 == 0 else semana; n = m; ordem_ = list(O()['feras/ordem'])
            for l, x in (O().get('feras/mexeu') or {}).items():
                if ult.get(l) not in (None, x) and x - ult[l] < C.MEXIDA: cedo += 1
                ult[l] = x
        tempo.append((time.time() - t) / d); mort.append(sum(chefes.reg(E, k)['estado'] == 'morto' for k in K)); v = estado.valida(E)
        if v: confere(False, f'o save vale ({s}: {v[:2]})')
    estado.aplica = ap; confere(semana <= 1 and not cedo, f'em 360 dias de três mundos, no máximo {semana} novidade por semana, e nenhum lugar mexido duas vezes em {C.MEXIDA} dias'); confere(1 <= sum(mort) / len(mort) <= 6, f'os rivais mataram {mort} (a média entre 1 e 6)')
    confere(min(tempo) <= .02 and tam[0] <= 3072, f'a virada: {min(tempo) * 1000:.1f} ms por dia; o maior evento, {tam[0]} bytes')


def fins():
    print('CH6 os quatro fins'); import estado, caderno
    E, eu = mundo(); campos = lambda: {(l, c, b): v for l, x in E['lugares'].items() for c in ('teto', 'bichos', 'coleta_teto', 'produz', 'vagantes') for b, v in (x.get(c) or {}).items()} | {(l, 'perigo', ''): x['perigo'] for l, x in E['lugares'].items() if 'perigo' in x}; ap = lambda ef: ef and estado.aplica(E, 'variedade', ef, texto='prova')
    a = campos(); usados = 0; fica = set()
    for k in K:
        for v in FE['FIM'][k]['matar'] + FE['SUCESSOR'][k]:
            if v[0] not in C.COM_PRAZO: fica.add(v[0]); continue
            for _ in (1, 2): ap(chefes._verbos(E, k, [v], None)); usados += 1
    b = campos(); mudou = sum(b[x] != a.get(x) for x in b); neg = [x for x in b if b[x] < 0]; E['relogio']['dia'] += C.PRAZO + 1; ef = []
    for x in E['mundo']['oculto']['feras/efeitos']: ef += chefes._volta_ef(E, x, ef)
    ap(ef); c = campos(); ruim = [x for x in c if abs(c[x] - a.get(x, 0)) > .02 * max(1, a.get(x, 0))]; confere(mudou and not neg and not ruim, f'{usados} verbos com prazo, cada um duas vezes: {mudou} números mexidos, nenhum abaixo de zero, e todos de volta ({ruim[:2] or "nenhum fora"})'); E['mundo']['oculto']['feras/efeitos'] = []
    # a página, o "?" e o que ela abre
    k = 'come-ferro'; ap(chefes._acorda_ef(E, k)); t = chefes.ver(E, eu, k); d = FE['CHEFE'][k]; confere(t.count('?') >= 7 and not any(d[x] in t for x in ('habito', 'medo', 'motivo')) and not any(n in t for _, _, n, _ in C.DEIXA[k][0]) and C.CONJUNTO[k][0] not in t, 'a página mostra "?" em tudo o que ele não sabe'); confere(str(_quieto(chefes._chave, E, E['gente'][eu], 'fiandeira')).startswith('recusa') and FE['CHEFE']['fiandeira']['nome'] not in chefes.lista(E, eu), 'e o que ainda dorme não existe para ele')
    r = [str(_quieto(chefes.fim, E, eu, k, q)).startswith('recusa') for q in ('enganar', 'curar', 'aliar')]; confere(all(r), 'sem o medo não se engana, sem o porquê não se cura, e só o curado ouve proposta'); E['lugares'][d['onde']]['vizinhos'].append(E['gente'][eu]['lugar']); n0 = chefes.numero(E, eu, k)('curar')
    ap(chefes._pag(E, eu, k, 'habito') + chefes._pag(E, eu, k, 'medo') + chefes._pag(E, eu, k, 'motivo') + [chefes._marca(eu, 'coisa', {k: dict(dia=E['relogio']['dia'])})]); confere(n0 - chefes.numero(E, eu, k)('curar') == 2 * C.PAGINA_MENOS, 'cada página além da exigida baixa o número em 3')
    for x in E['gente'][eu]['atributos']: E['gente'][eu]['atributos'][x] = 90
    P = chefes._gente_de(E, k, 'vivo'); s = _quieto(chefes.fim, E, eu, k, 'curar'); mt = {**chefes._m(E['gente'][eu], 'partes'), **{b: q for b, q in E['gente'][eu]['carga'].items() if b.split(':')[0] in chefes.MATERIAL}}; import gente
    confere(chefes.reg(E, k)['estado'] == 'curado' and sum(mt.values()) == 1 and not chefes._m(E['gente'][eu], 'coisa') and (not P or gente.opiniao(E, P, eu)[0] >= 8), f'curado: a coisa se gasta, uma parte vem dada, e quem vivia dele lembra ({s[-60:]!r})')
    ap([['pessoa', eu, x, 'soma', -E['gente'][eu]['corpo'][x]] for x in ('fome', 'sono', 'cansaco') if E['gente'][eu]['corpo'][x]]); _quieto(chefes.fim, E, eu, k, 'aliar'); r = chefes.reg(E, k); ok = r['estado'] == 'aliado' and r['trato']; confere(ok, 'e o curado ouve a proposta')
    # o engano que deixa uma parte: só da primeira vez
    r = {}
    for k2 in [x for x in K if FE['FIM_NUM'][x]['eng'][1]]:
        E2, e2 = mundo(); ap2 = lambda ef: estado.aplica(E2, 'variedade', ef, texto='prova'); tot = lambda: sum(q for b, q in {**chefes._m(E2['gente'][e2], 'partes'), **{b: q for b, q in E2['gente'][e2]['carga'].items() if b.split(':')[0] in chefes.MATERIAL}}.items()); r[k2] = []
        ap2(chefes._acorda_ef(E2, k2)); ap2(chefes._pag(E2, e2, k2, 'medo')); E2['lugares'][FE['CHEFE'][k2]['onde']]['vizinhos'].append(E2['gente'][e2]['lugar']); E2['gente'][e2]['carga'].update({b: 99 for b in FE['FIM_NUM'][k2]['eng'][2]}); E2['gente'][e2]['atributos'].update({x: 400 for x in E2['gente'][e2]['atributos']})
        for _ in range(3):
            E2['gente'][e2]['corpo'].update(fome=0, sono=0, cansaco=0); a_ = tot(); t = str(_quieto(chefes.fim, E2, e2, k2, 'enganar')); r[k2].append((chefes.reg(E2, k2)['estado'], tot() - a_, FE['FIM'][k2]['de_novo'][1:] in t)); E2['mundo']['oculto']['chefe/' + k2].update(estado='vivo', volta=None)
    confere(len(r) >= 2 and all(v == [('enganado', 1, False), ('enganado', 0, True), ('enganado', 0, True)] for v in r.values()), f'o engano deixa a parte uma vez só, e a tela diz ({r})')
    if FE['FIM_NUM'][k]['trato']:
        for _ in range(3 * C.TRATO_DIAS): E['relogio']['dia'] += 1; chefes.virada(E)
        confere(chefes.reg(E, k)['estado'] in ('enganado', 'vivo') and not any(x['k'] == k for x in E['mundo']['oculto'].get('feras/efeitos') or []), 'quem falta duas vezes ao trato perde o aliado, e o favor se desfaz')


def corpo():
    print('CH7 o corpo'); import estado, ato, provas_caca as PC, oficio
    E, eu = mundo(); O = lambda: E['mundo']['oculto']; I = lambda: E['itens']['itens']; ap = lambda *ef: ef and estado.aplica(E, 'variedade', [list(e) for e in ef], texto='prova'); casa = E['gente'][eu]['lugar']; r = {}
    descansa = lambda: ap(('pessoa', eu, 'pv', 'soma', 9999), *[('pessoa', eu, x, 'soma', -E['gente'][eu]['corpo'][x]) for x in ('fome', 'sono', 'cansaco') if E['gente'][eu]['corpo'][x]])
    for k in ('come-ferro', 'viuva', 'mestre-ontem'):      # um corpo que só existe na luta, um que já andava no ermo, e um que não é bicho, com a gente dele, na masmorra
        PC.cacador(E, eu, nivel=150, cat=5, kit='espada', mao=8); lid = FE['CHEFE'][k]['onde']; ap(*chefes._acorda_ef(E, k)); E['lugares'][casa]['vizinhos'].append(lid); E['lugares'][lid]['vizinhos'].append(casa); descansa(); n0 = sum(i['tipo'] == 'nucleo' or bool(i.get('nucleo_de')) for i in E['itens']['itens'].values()); b0 = (E['lugares'][lid].get('bichos') or {}).get(FE['CHEFE'][k]['corpo'], 0); s0 = json.dumps({x: v for x, v in E['gente'][eu]['carga'].items() if 'núcleo' in x})
        t = _quieto(chefes.enfrentar, E, eu, k); arq = E['turno']['lutas'][-1]['arq'] if E['turno'].get('lutas') else None
        for _ in range(60):
            if not estado.luta_aberta(E): break
            t = _quieto(ato.luta_roda, E, estado.arq_abre(arq), [])
        if chefes.reg(E, k).get('preso'): t = _quieto(chefes.rematar, E, eu, k)      # caiu vivo: acaba-se com ele, e a conta é a mesma
        if chefes.reg(E, k)['estado'] != 'morto': print('      ' + str(t)[-600:])
        n1 = sum(i['tipo'] == 'nucleo' or bool(i.get('nucleo_de')) for i in E['itens']['itens'].values()); b1 = (E['lugares'][lid].get('bichos') or {}).get(FE['CHEFE'][k]['corpo'], 0); c = (O().get('feras/carcaca') or {}).get(k); r[k] = (chefes.reg(E, k)['estado'], n1 - n0, b0 - b1, sorted((c or {}).get('partes') or {}))
        confere(r[k][0] == 'morto' and r[k][1] == (1 if FE['CHEFE'][k]['cat'] >= 3 else 0) and r[k][2] == (1 if k == 'viuva' else 0) and bool(c) and sum(x[1] == k for x in O()['feras/depois']) == 2, f"{k}: um corpo no chão ({', '.join(r[k][3])}), {r[k][1]} núcleo, {r[k][2]} a menos na conta do lugar; a morte cobra em 20 e em 90 dias")
        tem = len((c or {}).get('partes') or {})
        for p in list((c or {}).get('partes') or {}):
            if not ((O().get('feras/carcaca') or {}).get(k) or {}).get('partes', {}).get(p): continue
            if ((O().get('feras/carcaca') or {}).get(k) or {}).get('vem'): O()['feras/carcaca'][k].pop('vem')
            descansa(); bl = chefes._agora(E); _quieto(chefes.tirar, E, eu, p); r[k, p] = chefes._agora(E) - bl
        g = {**chefes._m(E['gente'][eu], 'partes'), **{b: q for b, q in E['gente'][eu]['carga'].items() if b.split(':')[0] in chefes.MATERIAL}}; confere(all(r[k, p] == 1 for p in (c or {}).get('partes') or {} if (k, p) in r) and sum(q for b, q in g.items() if (chefes.MATERIAL.get(b.split(':')[0]) or {}).get('k') == k) >= tem - 1 and k not in (O().get('feras/carcaca') or {}), 'cada parte, um bloco; guardadas; e do corpo não sobra nada')
    k = 'fiel'; ap(*chefes._acorda_ef(E, k), *chefes._reg_ef(E, k, preso=dict(lid=FE['CHEFE'][k]['onde'], ate=E['relogio']['dia'] + 1))); n0 = sum(i['tipo'] == 'nucleo' for i in I().values()); _quieto(chefes.rematar, E, eu, k); confere(chefes.reg(E, k)['estado'] == 'morto' and len(O()['feras/carcaca'][k]['partes']) == 3 and sum(i['tipo'] == 'nucleo' for i in I().values()) - n0 == 1, 'o que estava preso dá as três partes e um núcleo')
    # na caça, sem nome nenhum dito antes: o corpo que já andava no ermo é o dele
    import caca
    k = 'sineiro'; lid = FE['CHEFE'][k]['onde']; ap(*chefes._acorda_ef(E, k)); E['lugares'][casa]['vizinhos'].append(lid); E['lugares'][lid]['vizinhos'].append(casa); PC.cacador(E, eu, nivel=150, cat=5, kit='espada', mao=8); descansa(); _quieto(caca.sair, E, eu, lid, None, 4); sd = caca.saida(E['gente'][eu]); b0 = E['lugares'][lid]['bichos'].get('lobisomem', 0)
    caca._marca(E, eu, dict(sd, fase='encontro', encontro=dict(especie='lobisomem', n=1, viu='caçador', margem=20, escuro=False, investe=False, persegue=False)), 'prova'); _quieto(caca.atacar, E, eu)
    for _ in range(40):
        sd = caca.saida(E['gente'][eu])
        if not sd or sd['fase'] != 'luta': break
        _quieto(caca.luta_roda, E, eu, [])
    confere(chefes.reg(E, k)['estado'] == 'morto' and k in (O().get('feras/carcaca') or {}) and b0 - E['lugares'][lid]['bichos'].get('lobisomem', 0) == 1, 'na caça, o bicho que tinha nome morre com o nome dele, conta uma vez, e deixa o corpo')
    # a peça feita da parte
    k = 'come-ferro'; mat, x = next((m, x) for m, x in chefes.MATERIAL.items() if x['k'] == k and C.PARTES[x['parte']]['obra'] != 'têmpera'); tp, fam = C.PARTES[x['parte']]['obra'][0]; o = dict(tipo=tp, materia_de=mat, **({'familia': fam[0]} if fam else {})); it = dict(tipo=tp); chefes._obra_nasce(E, eu, o, it); outro = next(t for t in ('arma', 'escudo', 'armadura') if t not in [a for a, _ in C.PARTES[x['parte']]['obra']])
    confere(it.get('conjunto') == k and chefes._obra_recusa(E, eu, o) is None and bool(chefes._obra_recusa(E, eu, dict(tipo=outro, familia='espada', materia_de=mat))), 'a peça feita da parte nasce com o conjunto; fora da casa dela, a bancada recusa')
    ap(('pessoa', eu, 'marca.chefes_sangue', 'poe', dict(k='sineiro', ess=next(e for p, _, _, e in C.DEIXA['sineiro'][0] if p == 'sangue'), ate=E['relogio']['dia'] + 5))); it = dict(tipo='arma', familia='espada'); chefes._obra_nasce(E, eu, dict(tipo='arma', familia='espada'), it); confere(it.get('conjunto') == 'sineiro' and it.get('liga') == 'sangue-sineiro', 'e o sangue tempera a próxima peça de metal'); w = [i for i in I().values() if i.get('dono') == eu and i.get('uso')][:3]
    for i in w: i['conjunto'] = 'fiel'
    n = chefes.conj_de(E, eu).get('fiel'); w[0]['uso'] = None; m = chefes.conj_de(E, eu).get('fiel', 0); confere(n == 3 and m == 2, 'contam as peças que ele veste, e só essas'); [i.pop('conjunto') for i in w]
    # o rival que vence: a peça dele, e nenhum corpo
    k = 'trovao-manco'; ap(*chefes._acorda_ef(E, k)); import rivais; R = sorted(rivais.rivais(E), key=lambda i: -E['gente'][i]['nivel'])[0]; n0 = len(I()); ap(*bichos.despojo_mais(E, [dict(especie=FE['CHEFE'][k]['corpo'], cat=chefes.cat(k), nome=chefes.nome(k), chefe=k)], [R], FE['CHEFE'][k]['onde'], 'rival')); nv = [i for i in list(I().values())[n0:]]; confere(chefes.reg(E, k)['por'] == R and k not in (O().get('feras/carcaca') or {}) and sum(i.get('conjunto') == k for i in nv) == 1 and sum(i['tipo'] == 'nucleo' for i in nv) == 1, 'o rival que o mata fica com uma peça do conjunto e um núcleo, e a região sente igual')
    t = chefes.mesa(E); confere(sum(len(x.encode()) for x in t) <= 250 * 2, f'a mesa diz isto em {sum(len(x.encode()) for x in t)} bytes'); v = estado.valida(E); confere(not v, f'o save vale ({v[:2]})')


TIPO = FE['ONDE_TIPO']      # onde mora, de verdade, quem não mora em ermo nem masmorra: a cópia da prova tem de ser do mesmo tipo
def casas():
    """os quatorze, cada um na casa dele, pelo `enfrentar`: a luta fecha, um corpo no chão, o número certo de núcleos, nada na conta de outro lugar. E os outros três caminhos do mesmo lugar: preso, a peça levada, os bichos em volta do corpo"""
    print('CH7b os quatorze em casa'); import estado, ato, provas_caca as PC
    E0, eu = mundo(); PC.cacador(E0, eu, nivel=250, cat=5, kit='espada', mao=8); casa = E0['gente'][eu]['lugar']; ruim = []; tipos = {}; nuc = lambda E: sum(i['tipo'] == 'nucleo' or bool(i.get('nucleo_de')) for i in E['itens']['itens'].values())
    def abre(k, fn=None):
        E = copy.deepcopy(E0); lid = FE['CHEFE'][k]['onde']; E['lugares'][lid].update({'tipo': TIPO[k]} if k in TIPO else {}); ap = lambda ef: estado.aplica(E, 'variedade', ef, texto='prova'); ap(chefes._acorda_ef(E, k)); E['lugares'][casa]['vizinhos'].append(lid); E['lugares'][lid]['vizinhos'].append(casa); return E, lid, ap
    def ferido(E, pv=40):      # o que se prova aqui é o fim da luta, não a força: ele já começa ferido, e o golpe que o mata é de verdade
        a = estado.arq_abre(E['turno']['lutas'][-1]['arq']); S = json.load(open(a, encoding='utf-8')); f = next(f for f in S['L'] if f.get('chefe_k')); f['pv'] = min(f['pv'], pv); json.dump(S, open(a, 'w', encoding='utf-8'), ensure_ascii=False); return S
    def luta_ate(E, t):
        for _ in range(80):
            if not estado.luta_aberta(E): return t
            t = _quieto(ato.luta_roda, E, estado.arq_abre(E['turno']['lutas'][-1]['arq']), [])
        return 'a luta não fecha'
    for k in K:
        E, lid, ap = abre(k); tipos[k] = E['lugares'][lid]['tipo']; n0 = nuc(E); corpo_ = FE['CHEFE'][k]['corpo']; conta = lambda: (E['lugares'][lid].get('vagantes' if tipos[k] == 'masmorra' else 'bichos') or {}).get(corpo_, 0); d0 = conta()
        try:
            t = _quieto(chefes.enfrentar, E, eu, k); ferido(E); a = estado.arq_abre(E['turno']['lutas'][-1]['arq']); t = luta_ate(E, t); r = chefes.reg(E, k); caiu = sum(f['lado'] == 'B' and f['estado'] in ('morto', 'caido', 'rendido') and (k in FE['CHEFE_SOLTO'] if f.get('chefe_k') else f.get('bicho') == corpo_) for f in json.load(open(a, encoding='utf-8'))['L'])
            if r.get('preso'): t = _quieto(chefes.rematar, E, eu, k); r = chefes.reg(E, k)
            c = (E['mundo']['oculto'].get('feras/carcaca') or {}); x = (r['estado'], nuc(E) - n0, sorted(c), (c.get(k) or {}).get('lid'), bool(estado.luta_aberta(E)), d0 - conta() == min(d0, caiu), estado.valida(E)[:1])
        except Exception as e: x = repr(e)
        if x != ('morto', int(FE['CHEFE'][k]['cat'] >= 3), [k], lid, False, True, []): ruim.append((k, tipos[k], x))
    confere(not ruim and set(TIPO.values()) <= set(tipos.values()), f"os quatorze vencidos na casa de cada um ({', '.join(f'{sum(t == u for t in tipos.values())} em {u}' for u in sorted(set(tipos.values())))}): a luta fecha, um corpo, o núcleo certo, a conta do lugar certa, o save vale ({ruim or 'todos'})")
    # no lugar que não é ermo nem masmorra: caído e preso, a peça que ele levou, e o corpo com bichos em volta
    k = next(iter(TIPO)); out = {}
    E, lid, ap = abre(k); _quieto(chefes.enfrentar, E, eu, k); S = ferido(E); E['turno']['lutas'] = []; out['a luta sabe onde está'] = S.get('cv_onde') == lid
    f = next(f for f in S['L'] if f.get('chefe_k')); f.update(estado='caido', pv=0, var_jeito='captura'); S['fim'] = 'A'; i = next(i for i, x in E['itens']['itens'].items() if x.get('dono') == eu); o = next(x for x in S['L'] if x['lado'] == 'A'); _quieto(chefes._depois, E, S); out['preso, com o lugar'] = (chefes.reg(E, k).get('preso') or {}).get('lid') == lid
    E2, _, _ = abre(k); f.update(estado='fugiu', var_jeito=None); o['cv_levou'] = dict(id=i); ef = chefes._volta(E2, S, o, eu, []); estado.aplica(E2, 'variedade', ef, texto='prova'); out['a peça levada fica lá'] = E2['itens']['itens'][i].get('onde') == lid and [i, eu] in (chefes.reg(E2, k).get('ninho') or [])
    E3, _, ap = abre(k); b = 'lobo'; ap([['mundo', 'oculto', 'feras/carcaca', 'poe', {k: dict(lid=lid, ate=chefes._agora(E3) + 6, partes={'olho': 1}, la=[chefes._agora(E3), [eu]], vem=[b, 1])}]])
    t = _quieto(chefes._abre, E3, eu, [eu], [dict(bicho=b, nome='lobo 1')], lid, 'carcaca', dict(carcaca=k), None, 'O corpo.'); t = luta_ate(E3, t); out['o corpo volta a ser seu'] = not estado.luta_aberta(E3) and 'vem' not in ((E3['mundo']['oculto'].get('feras/carcaca') or {}).get(k) or {'vem': 1})
    confere(all(out.values()), f'e ali também: {out}')
    # de longe, a recusa diz o que fazer, e o que ela diz serve: a masmorra atrás de um ermo, o ermo, e o posto que não tem vizinho com gente
    import masmorra, regiao, viagem; E = copy.deepcopy(E0); L = E['lugares']; p = E['gente'][eu]; mid, er, v = next((m, e, x) for m, l in L.items() if l['tipo'] == 'masmorra' and l.get('entrada') in L for e in L if L[e]['tipo'] == 'ermo' for x in L[e].get('vizinhos') or [] if L[x].get('pop') and regiao.caminho(E, x, casa)); out = {}
    for x in L.values(): x['vizinhos'] = [y for y in x.get('vizinhos') or [] if y not in (mid, er)]
    L[mid]['vizinhos'] = [er]; L[er]['vizinhos'] = [mid, v]; L[v]['vizinhos'].append(er); vai = lambda lid: str(_quieto(chefes._vai, E, eu, lid)); de = max((x for x in L if L[x].get('pop') and regiao.caminho(E, x, v)), key=lambda x: len(regiao.caminho(E, x, v))); p['lugar'] = de; passo = f'`viagem.py ir {regiao.caminho(E, de, v)[0][1]}`'; desce = f'`masmorra.py descer {mid}`'
    t = vai(mid); u = vai(er); w = vai(v); out['de longe'] = all(L[v]['nome'] in x and passo in x for x in (t, u, w)) and desce in t and 'descer' not in u + w and viagem._destino(E, de, regiao.caminho(E, de, v)[0][1])[0] is not None; p['lugar'] = v; t = vai(mid); out['ao pé dela, desce-se'] = desce in t and 'viagem.py' not in t and vai(v) == '' and 'recusa' not in str(_quieto(masmorra.descer, E, eu, mid)) and vai(mid) == ''
    confere(all(out.values()), f'e a recusa de longe manda pelo caminho certo: {out}')


# ---------- o que liga um dos que têm nome ao resto do motor: o par do Rescaldo, a ferramenta no conjunto, a morte que alguém paga, as duas filas, o ato que se vê
def ligacoes():
    print('CH9 as ligações'); import estado, ato, cozinha, tabelas_mundo as M, oficio, nucleos, turno, fila
    E, eu = mundo(); O = lambda: E['mundo']['oculto']; I = lambda: E['itens']['itens']; p = E['gente'][eu]; casa = p['lugar']; ermo = next(k for k, l in E['lugares'].items() if l.get('tipo') == 'ermo' and l.get('perigo')); ap = lambda ef: estado.aplica(E, 'mestre', ef, texto='prova')
    # o par do Rescaldo: a lenha da panela e o chão do ermo, com e sem, em casa e fora
    w = [i for i in I().values() if i.get('dono') == eu and i.get('uso')][:2]
    while len(w) < 2: ap([['item', 'nasce', itens.item('ferramenta', 1, oficio='forja', dono=eu)]]); w.append(max((i for i in I().values()), key=lambda x: x['id']))
    pr = next(k for k, x in cozinha.K.PRATOS.items() if x['leva'].get('lenha')); r = {}
    for com in (0, 1):
        [i.update(conjunto='rescaldo') if com else i.pop('conjunto', None) for i in w]
        for lid in (casa, ermo):
            p['marca'].pop('caca', None); p['marca'].update({'caca': dict(ermo=ermo)} if lid == ermo else {}); leva, mais = cozinha._pede(E, eu, cozinha.K.PRATOS[pr], estado.fora(E, eu)); ef = ato._bloco_dos_modulos(E, eu, 'nada', 'chao')
            r[com, lid == ermo] = (leva.get('lenha', 0) + (mais or {}).get('lenha', 0), sum(x[4] for x in ef if x[2] == 'sono'), sum(x[4] for x in ef if x[2] == 'cansaco'))
    dif = (r[1, True][1] - r[0, True][1], r[1, True][2] - r[0, True][2]); confere(r[0, False][0] >= 1 and r[0, True][0] == r[0, False][0] + cozinha.K.FOGO_FORA and r[1, False][0] == r[1, True][0] == 0, f'a panela pede {r[0, False][0]} de lenha em casa e {r[0, True][0]} no ermo; com o par, nenhuma')
    confere(dif == (M.SONO_CAMA - M.SONO_CHAO, M.CANSACO_CAMA - M.SONO_CHAO) and dif[0] < 0 and r[1, False][1:] == r[0, False][1:], f'dormir no chão do ermo com o par descansa como na cama ({dif[0]:+} de sono e {dif[1]:+} de cansaço por bloco); fora do ermo, nada muda')
    p['marca'].pop('caca', None); p['marca']['viagem'] = dict(fase='anda'); dorme = G.junta('bloco', E, eu, 'nada', 'chao'); p['marca'].pop('viagem'); [i.pop('conjunto', None) for i in w]; confere([x[4] for x in dorme if x[2] in ('sono', 'cansaco')] == list(dif), 'e na estrada, o mesmo')
    # a ferramenta conta: na carga, na bancada de onde ele está; longe ou quebrada, não
    ap([['item', 'nasce', itens.item('ferramenta', 1, oficio='forja', dono=eu)]]); f = max((i for i in I().values() if i['tipo'] == 'ferramenta' and i.get('dono') == eu), key=lambda x: x['id']); f['conjunto'] = 'segura-teto'; d = f['dur'][0]; c = []
    for onde, dur in ((None, d), (casa, d), (ermo, d), (None, 0)): f['onde'] = onde; f['dur'][0] = dur; c.append(chefes.conj_de(E, eu).get('segura-teto', 0))
    confere(c == [1, 1, 0, 0], f'a ferramenta conta no conjunto na carga e na bancada dali; longe ou quebrada, não {c}'); f['dur'][0] = d; f['onde'] = None; f.pop('conjunto')
    # a morte cobra de alguém: todo verbo que mata acha quem, e nunca do sangue dele; o mundo sem mineiro também
    perto = set(p.get('lacos') or {}) | {a for a, b in E['gente'].items() if eu in (b.get('lacos') or {})}; ruim = []; quem_ = []
    for sem in (False, True):
        E2 = copy.deepcopy(E)
        if sem:
            for q in E2['gente'].values():
                if q.get('papel') == 'mineiro': q['papel'] = 'guarda'
        for k in K:
            for v in FE['FIM'][k]['matar'] + FE['SUCESSOR'][k]:
                if v[0] != 'morre': continue
                if k in FE['QUEM_DE']: estado.aplica(E2, 'variedade', chefes._acorda_ef(E2, k), texto='(segredo do Mestre) prova')
                ef = chefes.verbo_ef(E2, k, tuple(v), None)[0]; m = [x[1] for x in ef if x[0] == 'pessoa' and x[2:] == ['estado', 'poe', 'morto']]; quem_.append(k)
                if len(ef) != 1 or any(x in perto or x == eu or x in (chefes.reg(E2, k).get('gente') or {}).values() for x in m) or (k in FE['QUEM_DE'] and (m != [chefes.reg(E2, k).get('quem')] or E2['gente'][m[0]]['lugar'] not in FE['QUEM_DE'][k])): ruim.append((k, sem, ef))
    confere(len(set(quem_)) >= 2 and not ruim, f'cada morte que a história pede leva uma pessoa, e só uma, nunca do sangue nem da casa do personagem ({ruim[:2] or "todas"})')
    for l in E['lugares'].values(): l.update({'perigo': 2} if l.get('tipo') == 'estrada' else {})      # no meio da faixa: para cima e para baixo cabe
    cala = [(k, v[0]) for k in K for v in FE['FIM'][k]['matar'] + FE['SUCESSOR'][k] if not any(chefes.verbo_ef(E, k, tuple(v), None))]; confere(not cala, f'e nenhum verbo do fim é mudo ({cala[:3] or "todos mexem no mundo"})')
    E2 = copy.deepcopy(E); v = next(((k, v) for k in K for v in FE['FIM'][k]['matar'] + FE['SUCESSOR'][k] if v[0] == 'dívida'), None); lid = v[1][1]; rico = next(i for i, q in sorted(E2['gente'].items()) if q.get('papel') == 'lavrador' and q.get('estado') == 'vivo' and i not in perto); E2['gente'][rico].update(lugar=lid, moedas=500); t0 = sum(q.get('moedas') or 0 for q in E2['gente'].values()); m0 = E2['gente'][rico]['moedas']; estado.aplica(E2, 'variedade', chefes._verbos(E2, v[0], [v[1]], None), texto='(segredo do Mestre) prova'); ef = chefes._regras(E2, []); estado.aplica(E2, 'variedade', ef, texto='(segredo do Mestre) prova')
    confere(E2['gente'][rico]['moedas'] < m0 and sum(q.get('moedas') or 0 for q in E2['gente'].values()) == t0, f"a dívida que mudou de dono tira {m0 - E2['gente'][rico]['moedas']} de prata por semana de quem tem mais ali, e a prata só muda de mão")
    # as duas filas
    E2, _ = mundo(6); g = lambda miuda: fila._r(E2, miuda).get('k'); ks = {}
    for x in FE['CALENDARIO']:
        if x[0] is None or x[1] == 'núcleo' or x[2] in FE['CONDICAO'] or x[2] in ('andeja', 'credor'): continue      # o que espera estação ou outra área fica de fora
        E3 = copy.deepcopy(E2); E3['mundo']['oculto']['feras/ordem'] = [[x[1], x[2], x[3], 0]]; ef = chefes._solta(E3); ks.setdefault(x[1], set()).add(tuple(sorted(y[2] for y in ef if y[2] in (fila.CHAVE, fila.CHAVE_MIUDA) and y[4].get('dia'))))
    E3 = copy.deepcopy(E2); a = next(x for x in FE['CALENDARIO'] if x[1] == 'chefe' and x[0]); b = next(x for x in FE['CALENDARIO'] if x[1] == 'espécie' and x[0] and x[2] not in FE['CONDICAO'] and x[2] != 'andeja'); E3['mundo']['oculto'].update({'feras/ordem': [[*a[1:4], 0], [*b[1:4], 0]], fila.CHAVE: dict(dia=E3['relogio']['dia'] - 1, area='outra', k='x', espera={})}); ef = chefes._solta(E3); passou = any(y[2] == 'feras/vem' for y in ef)
    confere(ks.get('espécie') == {(fila.CHAVE_MIUDA,)} and ks.get('chefe') == {(fila.CHAVE,)} and passou, 'a espécie nova corre na fila miúda; o que tem nome, na grande; e a grande ocupada por outro assunto não segura a espécie')
    # o que o personagem faz aparece nos fatos do turno; o que é do Mestre, não
    ev = []; ap_ = estado.aplica
    def espia(E_, tipo, ef, **k): ev.append(dict(tipo=tipo, texto=k.get('texto'), efeitos=ef, quem=k.get('quem'), dia=1, bloco=1, id=len(ev))); return ap_(E_, tipo, ef, **k)
    estado.aplica = espia
    try:
        chefes._aplica(E, [chefes._marca(eu, 'x', 1)], 'Prova seguiu um rastro', quem=[eu]); chefes._aplica(E, [chefes._marca(eu, 'x', 2)], '(segredo do Mestre) o que ele não sabe', quem=[eu]); chefes._aplica(E, [chefes._marca(eu, 'x', None)], 'o mundo andou')
        for mod in ('nucleos', 'nucleos_mundo', 'feras'): __import__(mod)._aplica(E, [chefes._marca(eu, mod, 1)], 'Prova fez por ' + mod, quem=[eu])
    finally: estado.aplica = ap_
    t = '\n'.join(turno.fatos(ev, eu=eu)); confere(all(x in t for x in ('seguiu um rastro', 'por nucleos', 'por nucleos_mundo', 'por feras')) and 'não sabe' not in t and 'mundo andou' not in t, 'o ato dele entra nos fatos do turno; o do Mestre e o do mundo, não')
    # o engano: a parte que fica é a deste mundo
    r = {tuple(tuple(chefes._partes(k, 'engano', E=e)) for k in K) for e in (dict(relogio=dict(semente=s)) for s in range(6))}; confere(len(r) >= 4 and all(chefes._partes(k, 'engano', E=E) == chefes._partes(k, 'engano', E=E) for k in K), f'a parte que o enganado deixa sai da semente do mundo ({len(r)} respostas em 6 mundos), e no mesmo mundo não muda')
    # dois núcleos que o motor deu entre duas viradas: cada um com o humor e o nome dele
    k1 = next(k for k in K if FE['CHEFE'][k]['cat'] >= 3 and nucleos.especie_de(k)); e1 = nucleos.especie_de(k1); O()['nucleos/pia'] = [dict(esp=e1, cat=3, humor='manso', dono=eu, k=k1), dict(esp='gigante', cat=3, humor='em fúria', dono=eu)]
    ap([['item', 'nasce', itens.item('nucleo', 3, 'núcleo', de='gigante', dono=eu)], ['item', 'nasce', itens.item('nucleo', 3, 'núcleo', de=e1, dono=eu)]]); O()['feras/ult'] = {}; ef = []; nucleos._batiza(E, ef); d = {x[4].get('k') or 'gigante': x[4]['humor'] for x in ef if str(x[2]).startswith('nucleo/') and x[4]['humor'] != 'desperto'}
    confere(d == {k1: 'manso', 'gigante': 'em fúria'} and ['mundo', 'oculto', 'nucleos/pia', 'poe', None] in ef, f'dois corpos entre duas viradas: cada núcleo com o humor da luta dele, e o do que tinha nome, com o nome ({d})')


def marco():
    print('CH8 sem o marco'); import teste, estado
    E, eu = mundo(marco=False); a = json.dumps(E, sort_keys=True, default=str, ensure_ascii=False); chefes.virada(E); confere(json.dumps(E, sort_keys=True, default=str, ensure_ascii=False) == a and chefes.mesa(E) == chefes.so_mestre(E) == chefes.retomar(E) == [], 'a virada não muda nada, e as telas calam')
    r = []
    for com in (0, 1):
        E2 = copy.deepcopy(E); _R.seed(2)
        if com:
            for i in [i for i in E2['itens']['itens'].values() if i.get('dono') == eu and i.get('uso')]: i['conjunto'] = 'mestre-ontem'
        r.append([teste.rola(E2, 'prova', 'Força', 60, quem=eu)['total'] for _ in range(3)])
    confere(r[0] == r[1], 'o teste rola uma vez, como sempre'); E, eu = mundo(); w = [i for i in E['itens']['itens'].values() if i.get('dono') == eu and i.get('uso')][:2]; [i.update(conjunto='mestre-ontem') for i in w]
    if len(w) == 2: x = [teste.rola(E, 'prova', 'Força', 99, quem=eu) for _ in range(3)]; confere([bool(y.get('refeito')) for y in x] == [True, False, False], 'e com o par que refaz, no mundo com o marco, uma vez por dia')


if __name__ == '__main__':
    import leitura; leitura.LIGADA = False      # o ensaio que a tela faz de cada ordem (provado em provas_leitura.py) custava mais que as lutas daqui; as ordens se provam uma a uma em `tela`
    a = sys.argv[1:]; F_ = dict(forca=forca, partes=partes, materia=materia, luta=guardada, tela=tela, conjunto=conjunto, na_cena=na_cena, calendario=calendario, fins=fins, corpo=corpo, casas=casas, ligacoes=ligacoes, marco=marco)
    if a and a[0] == 'medir': sys.exit(medir(int(a[1]) if len(a) > 1 else 1000, [x for x in a[2:] if x != 'grava' and '=' not in x], next((int(x[8:]) for x in a if x.startswith('semente=')), 4242), 'grava' in a))
    if a and a[0] == 'medir_conjunto': medir_conjunto(int(a[1]) if len(a) > 1 else 150, a[2:]); sys.exit()
    if a and a[0] == 'soma': sys.exit(soma(int(a[1]) if len(a) > 1 else 400, a[2:]))
    if a and a[0] not in F_: sys.exit(__doc__)
    for n, f in F_.items():
        if not a or n in a: t = time.time(); f(); print(f'      ({n}: {time.time() - t:.0f} s)')
    print(f'{"TUDO PASSA" if not FALHAS else str(len(FALHAS)) + " FALHA(S)"} em {CPU() - T0:.0f} s de processador'); sys.exit(bool(FALHAS))
