#!/usr/bin/env python3
"""provas_passivas_save.py — a área 9 numa CÓPIA do save de verdade, com o personagem como ele está (as marcas que o jogo sempre tem ficam onde estão). O save não é tocado: a cópia vai para uma pasta temporária.
A matriz: cada regra se aprende? cada dom da vida atravessa os dias? cada combinado se aceita, rende o que diz, dá sinal, quebra, e a quebra chega à tela?
Uso: python3 provas_passivas_save.py [DIAS]      (60 dias por grupo; menos de 1 minuto de processador)"""
import contextlib, io, json, os, pickle, random, secrets, shutil, sys, tempfile, time

sys.dont_write_bytecode = True; AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI); os.chdir(AQUI)
_TMP = tempfile.TemporaryDirectory(prefix='provas_passivas_save_'); PASTA = os.path.join(_TMP.name, 'mundo')
shutil.copytree(os.path.join(AQUI, 'mundo'), PASTA, ignore=shutil.ignore_patterns('saidas', 'eventos.jsonl', '*.md', '*.svg')); os.makedirs(os.path.join(PASTA, 'saidas')); open(os.path.join(PASTA, 'eventos.jsonl'), 'w').close()
os.environ['MOTOR10_MUNDO'] = PASTA
_R = random.Random(9); secrets.randbelow = lambda n: _R.randrange(n); secrets.choice = lambda x: _R.choice(x)

import estado, ato, itens, mercado, caderno, etapa_variedade, ganchos as G, passivas as P, passivas_renda as PR, tabelas_passivas as TP, tabelas_passivas_renda as TR, tabelas_materiais as TM
json.dump = lambda o, f, **k: f.write(json.dumps(o, ensure_ascii=False))      # o mesmo conteúdo, sem o recuo das linhas
__import__('porta').mede_caca = lambda *a, **k: (.6, .05, .7)      # a fera do quadro de missões, que a virada ensaia em dezenas de lutas (outra área): sem isto, 40% do tempo é dela
FALHAS = []; T0 = time.process_time(); DIAS = int(sys.argv[1]) if len(sys.argv) > 1 else 60


def confere(ok, texto):
    print(('  passa  ' if ok else '  FALHA  ') + texto); sys.stdout.flush()
    if not ok: FALHAS.append(texto)


def calado(fn, *a, **k):
    with contextlib.redirect_stdout(io.StringIO()):
        try: return fn(*a, **k)
        except SystemExit as e: return 'SAIU ' + str(e.code)


def cmd(*c):
    """o comando como o jogador o digita, lendo e gravando a cópia"""
    b = io.StringIO()
    try:
        with contextlib.redirect_stdout(b): P.comando(list(c))
        return True, b.getvalue().strip()
    except SystemExit as e: return False, str(e.code)


E = calado(estado.carrega)
if not G.vale(E): calado(etapa_variedade.entra, E, frentes=('passivas',))
EU = estado.eu(E); CASA = (E['gente'][EU].get('marca') or {}).get('oficina_propria') or E['gente'][EU]['lugar']; V0 = set(estado.valida(E)); estado.grava(E); BYTES = pickle.dumps(estado.carrega())
MARCAS = sorted(k for k, v in E['gente'][EU]['marca'].items() if v)


def ap(E, *ef): estado.aplica(E, 'mestre', list(ef), texto='(segredo do Mestre) da prova')
def novo(): E = pickle.loads(BYTES); estado.da_etapa_registra(E); return E
def reg(E): return PR.renda(E, EU)


def rico(E, **bens):
    """o que ele teria juntado: prata de quem tem muita, bens do celeiro da vila"""
    de = max((k for k, q in E['gente'].items() if q['estado'] == 'vivo' and k != EU), key=lambda k: E['gente'][k]['moedas']); lid = E['gente'][EU]['lugar']
    ap(E, ['pessoa', de, 'moedas', 'soma', -250], ['pessoa', EU, 'moedas', 'soma', 250]); est = E['lugares'][lid]['estoque']
    for b, n in bens.items():
        b = b.replace('_', ':'); n = int(min(n, est.get(b, 0)))
        if n: ap(E, ['estoque', lid, b, 'soma', -n], ['pessoa', EU, 'carga.' + b, 'soma', n])


print(f'S1 · cada regra, aprendida como o jogo manda, com as marcas dele no lugar ({len(MARCAS)} marcas)')
nao = []; por_mestre = 0
for K, T in TP.REGRA.items():
    me = T['ganha'].get('mestre'); E = novo(); rico(E, comida=6); p = E['gente'][EU]
    q = next((k for k in sorted(E['gente']) if P._vivo(E, k) and me and E['gente'][k].get('papel') in me['papel'] and P._tem_regra(E, k, K) and (not me['mao'] or (E['gente'][k].get('maestria') or {}).get(me['mao'][0], 0) >= me['mao'][1])), None)
    if q:
        por_mestre += 1; p['lugar'] = E['gente'][q]['lugar']
        if K == 'erro_guardado':      # o preço é a pior peça: uma que saiu abaixo
            it = itens.item('arma', 0, familia='adaga'); it.update(dono=EU, feito_por=EU); ap(E, ['item', 'nasce', it]); m = P.pas(p); m['abaixo'] = {f"i{E['itens']['seq']:04d}": dict(tipo='adaga', cat=0, d=1)}; ap(E, P.poe_pas(EU, m))
        estado.grava(E); r = [cmd('aprende', K, f'de={q}', 'blocos=8') for _ in range(4)]
    else: m = P.pas(p); m['feito'][K] = E['relogio']['dia']; ap(E, P.poe_pas(EU, m)); estado.grava(E); r = [cmd('aprende', K)]
    E = estado.carrega()
    if K not in P.pas(E['gente'][EU])['regra'] or not P.tem(E, E['gente'][EU], K) or set(estado.valida(E)) - V0: nao.append((K, q, r[-1][1][:140]))
confere(not nao, f'{len(TP.REGRA)} regras aceitas ({por_mestre} com mestre vivo no mundo), e valem {nao[:4]}')


def vida(E, n, grupo=''):
    """n dias dele, pelo ato: trabalha, senta-se na taverna no fim da tarde, dorme na oficina. Devolve as frases que a virada deu ao turno e as linhas da MESA"""
    frases = []; mesas = []; B = estado.M.BLOCOS_DIA
    for _ in range(n):
        p = E['gente'][EU]; p['corpo'].update(fome=0, sono=min(p['corpo']['sono'], 3)); E['turno']['notas'] = []
        while E['relogio']['bloco'] < B - 2: calado(ato.passa, E, EU, B - 2 - E['relogio']['bloco'], 'esperar', texto='espera', para=False)
        calado(ato.passa, E, EU, 1, 'descansar', esforco='descanso', texto='senta-se', para=False); calado(ato.passa, E, EU, 1, 'dormir', dorme='cama', texto='dorme', para=False)
        frases += E['turno']['notas']; mesas += P.mesa(E)
    return frases, mesas


print(f'S2 · os dez combinados, dois grupos de cinco, {DIAS} dias cada pela virada inteira')
arvore = __import__('arvore'); cabe = arvore.cabe
for G_, mao in ((('banco', 'parte', 'pe_fogo', 'cadeira', 'meia'), 'justo'), (('punho', 'fica', 'corvo', 'ouvido', 'bigorna_rua'), 'aperto')):
    E = novo(); E['gente'][EU]['lugar'] = CASA; rico(E, comida=60, carvão=120, metal_0=20); d = E['relogio']['dia']; E['mundo']['oculto']['passivas/ordem'] = {K: d for K in TR.RENDE}      # já lhe ofereceram os dez
    base = next((f for f, b in (('serrote', 'madeira'), ('foice', 'erva'), ('picareta', 'metal')) if any((E['lugares'][e].get('coleta') or {}).get(b + ':0', 0) >= 1 for e in E['lugares'][CASA]['vizinhos'])))
    ids = []
    for it in (itens.item('ferramenta', 1, forma=base, oficio='forja'), itens.item('arma', 3, familia='espada'), itens.item('arma', 1, familia='adaga')): it.update(dono=EU, feito_por=EU); ap(E, ['item', 'nasce', it]); ids.append(f"i{E['itens']['seq']:04d}")
    R = reg(E); R['noites'] = list(range(d - 20, d)); R['tav'] = {CASA: [(d - 1) // 7 - i for i in range(4)]}; ap(E, PR._poe_renda(EU, R))
    for q in PR._gente(E, CASA, (EU,)):      # três obras dele já andam na mão da gente da vila
        if sum(1 for it in E['itens']['itens'].values() if it.get('feito_por') == EU and it.get('dono') not in (None, EU)) >= 3: break
        it = itens.item('arma', 0, familia='espada'); it.update(dono=q, feito_por=EU); ap(E, ['item', 'nasce', it])
    pg = [f'mat/{n}@arma' for n in sorted(TM.MATERIAL)[:2]]; [ap(E, *caderno.aprende(E, EU, x)) for x in pg]
    if 'ouvido' in G_: q = next(k for k in sorted(E['gente']) if P._vivo(E, k) and E['gente'][k]['lugar'] != CASA and E['gente'][k].get('papel') in TR.PAPEL_OUVIDO); ap(E, ['pessoa', q, f'afeto.{EU}', 'soma', dict(a=40, r=0)])
    estado.grava(E)
    if 'punho' in G_: [cmd('ensina', q, x) for q, x in zip([k for k in PR._gente(E, CASA, (EU,)) if E['gente'][k].get('papel') == 'ferreiro'][:2], pg)]
    arvore.cabe = lambda p, n: None      # a vaga dele não chega para cinco: aqui se mede cada um, e a vaga tem prova própria
    r = {K: cmd('deixa', ids[1], 'mao=' + mao) if K == 'fica' else cmd('aceita', K, 'mao=' + mao) for K in G_}
    confere(all(x[0] for x in r.values()), f"aceitos por comando, com o personagem como está: {', '.join(G_)} {[(k, x[1][:150]) for k, x in r.items() if not x[0]]}")
    E = estado.carrega(); R = reg(E)
    if 'banco' in R: r = [cmd('ensina', R['banco']['com'], 'malho'), cmd('deixa', 'metal:0', 'n=8')]; confere(all(x[0] for x in r), f'a lição e o metal: {r[1][1][:90]}')
    if 'ouvido' in R: cmd('assunto', 'casa', R['ouvido']['onde'])
    E = estado.carrega(); R = reg(E); [r.update(idade=r['idade'] - 56 * 100) for r in PR.ativos(R).values()]; ap(E, PR._poe_renda(EU, R))      # a raiz velha faz o sobressalto certo: o sinal nasce pela virada
    p0 = mercado.prata_do_mundo(E); fama0 = E['gente'][EU].get('fama') or 0; cad0 = len(E['gente'][EU]['marca'].get('caderno') or {}); bens0 = dict(E['gente'][EU].get('carga') or {}); i0 = set(E['itens']['itens']); d0 = E['relogio']['dia']
    f1, m1 = vida(E, DIAS // 2); R = reg(E); tudo = ' '.join(f1)
    da = lambda K: K in R or f'{TR.RENDE[K][0]} acabou' in tudo
    rende = dict(banco=lambda: any(E['itens']['itens'][i].get('feito_por') == R['banco']['com'] for i in set(E['itens']['itens']) - i0) and E['gente'][EU]['marca'].get('prep_ajudante') == 1, parte=lambda: True, pe_fogo=lambda: R['pe_fogo'].get('fogo', 0) >= E['relogio']['dia'] - 1, cadeira=lambda: R['cadeira'].get('ultimo'),
                 meia=lambda: 'entrega a sua metade' in tudo or sum((E['gente'][EU]['carga'].get(b, 0) - bens0.get(b, 0)) for b in ('madeira:0', 'erva:0')) > 0, punho=lambda: 'mandou' in tudo, fica=lambda: E['itens']['itens'][ids[1]]['dur'][0] < E['itens']['itens'][ids[1]]['dur'][1], bigorna_rua=lambda: 'entrega o que ficou' in tudo, ouvido=lambda: 'do ouvido: ' in tudo, corvo=lambda: R['corvo']['comeu'] >= 4)
    R = reg(E); sinais = [K for K in G_ if K in R and R[K]['passo']]; ditos = [K for K in sinais if any(R[K]['sinal'][:40] in x for x in m1 + PR.ver(E, EU))]
    confere(len(sinais) >= 2 and ditos == sinais, f'o sinal nasce pela virada ({", ".join(sinais)}), e a tela o mostra')
    seco = [K for K in G_ if not da(K) or K in R and not rende[K]()]
    confere(not seco, f'em {DIAS // 2} dias cada um deu o que a tela promete {seco}')
    if 'parte' in R:      # a loja revende uma arma dele: a parte fica devida ali, e se recebe na virada
        ap(E, *([['pessoa', next(k for k in sorted(E['gente'], key=lambda k: -E['gente'][k]['moedas']) if k != EU), 'moedas', 'soma', -150], ['estoque', CASA, 'prata', 'soma', 150]]))
        for _ in range(3): PR.revendida(E, ids[2], CASA, 100)
        a = reg(E)['parte']['deve'][CASA]; f_, _ = vida(E, 7); confere(a == 900 and reg(E).get('parte', {}).get('deve', {}).get(CASA, 0) < 900 and any('a sua parte' in x for x in f_), f"a parte da marca: {a / 100:g} de prata devidos, e a loja paga na semana o que o caixa dela dá: {[x for x in f_ if 'a sua parte' in x]}"); f1 += f_
    # o segundo sinal de cada um, já sabido: a quebra vem pela virada, uma por semana, e quem cala fica com a c
    f2 = []; m2 = []; perg = []; mudo = []
    for K in G_ + (None,):
        R = reg(E)
        if K and K not in R: continue
        for k, r in PR.ativos(R).items():
            r['sem_passo_ate'] = E['relogio']['dia'] + 8      # os outros esperam a vez
            if k == K: r['idade'] = E['relogio']['dia'] - 5600; r.update(passo=2, soube=E['relogio']['dia'] - 8, sinal=PR._g_(E, r.get('com'), TR.SINAL[K][1])); r.pop('sem_passo_ate', None)
        R['ult'] = None; R['fora'] = E['relogio']['dia'] + 99; ap(E, PR._poe_renda(EU, R)); f_, m_ = vida(E, 7); f2 += f_; m2 += m_
        if K: perg.append(K); mudo += [(K, 'a pergunta', f_)] if not any(f'`passivas.py acaba {K} a|b|c`' in x for x in f_) or not any(f'acaba {K}' in x for x in m_) else []
    f_, m_ = vida(E, 2); f2 += f_; m2 += m_; R = reg(E)
    for K in perg:
        if (R.get(K) or {}).get('quebrou') or not any(x.startswith(TR.RENDE[K][0]) and 'quem cala' not in x for x in f2): mudo.append((K, 'o fim'))
    confere(len(perg) >= 4 and not mudo, f'a quebra vem pela virada, pergunta na MESA, e quem cala fica sabendo do fim: {", ".join(perg)} {mudo}')
    confere(not [x for x in f1 + f2 if 'não se fez' in x], f"nenhuma virada engolida {[x for x in f1 + f2 if 'não se fez' in x][:2]}")
    livres = [(c, x) for c in (('repara', PR._gente(E, CASA, (EU,))[0]),) for x in [None] if estado.grava(E) or not cmd(*c)[0]]
    confere(not livres and mercado.prata_do_mundo(E) == p0 and not set(estado.valida(E)) - V0, f"no Dia {E['relogio']['dia']} ({E['relogio']['dia'] - d0} depois) os comandos seguem aceitos, a prata do mundo é a mesma e o mundo vale")
    arvore.cabe = cabe


print('S3 · quem recusa por estar ocupado, com as marcas de um personagem de verdade')
E = novo(); E['gente'][EU]['lugar'] = CASA; m = P.pas(E['gente'][EU]); m['regra'] = {K: dict(d=1) for K in ('troca_palma', 'sonho_ferro', 'erro_guardado')}; m['vida'] = {K: dict(n=99, g=3, u=E['relogio']['dia'], z=0) for K in TP.VIDA}; rico(E, comida=5); ap(E, P.poe_pas(EU, m)); estado.grava(E); b_ = pickle.dumps(estado.carrega())
it = next(i for i, x in E['itens']['itens'].items() if x.get('dono') == EU and not x.get('uso')); ruim = []
for c in (['repara', PR._gente(E, CASA, (EU,))[0]], ['troca', it, 'comida'], ['fia', 'comida', '2'], ['travesseiro', it], ['pendura', it], ['julga', CASA, 'a'], ['corpo', 'fogo'], ['ver']):
    E = pickle.loads(b_); E['gente'][EU]['corpo']['sono'] = 4; estado.grava(E); ok, t = cmd(*c)
    if 'agora não' in t: ruim.append((c, t[:100]))
E = novo(); ocup = [k for k in ('viagem', 'caca', 'masmorra') if E['gente'][EU]['marca'].get(k)]
confere(not ruim and P.livre(E, EU) == (not ocup and not estado.luta_aberta(E)), f'nenhum comando se diz ocupado sem nada em aberto {ruim[:3]}')
E = novo(); m = P.pas(E['gente'][EU]); m['vida'] = {K: dict(n=TP.VIDA[K]['passos'][2], g=3, u=E['relogio']['dia'], z=0, d3=1) for K in TP.VIDA}; ap(E, P.poe_pas(EU, m)); f_, _ = vida(E, 10)
confere(not set(estado.valida(E)) - V0 and all(P.tem(E, E['gente'][EU], K) for K in TP.VIDA), f'os {len(TP.VIDA)} dons da vida juntos atravessam os dias')

print(f"{'TUDO PASSOU' if not FALHAS else str(len(FALHAS)) + ' FALHA(S)'} · {time.process_time() - T0:.0f}s de processador"); sys.exit(1 if FALHAS else 0)
