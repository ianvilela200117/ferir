#!/usr/bin/env python3
"""provas_vestes_conserto.py — área 6: o que os juízes acharam, cada um com a sua prova (nada toca o save: mundo em pasta temporária). Uso: python3 provas_vestes_conserto.py"""
import contextlib, io, json, random, sys, time, traceback
import provas_vestes_foco as P                     # monta a pasta temporária, o acaso com semente e os lutadores de foco
from provas_vestes_foco import mago, nova, calado, MATERIA
import agora, estado, gera, luta, itens, etapa_variedade, ganchos as G, tabelas_materiais as TM, tabelas_essencias as TE
import provas_vestes_porta as PO
import vestes as V, vestes_foco as F, vestes_coro as C, tabelas_vestes as TV, tabelas_vestes_foco as TF, tabelas_vestes_coro as TC, oficio, ato, cria, peso

RUINS = []; T0 = time.time()


def diz(nome, ok, mais=''):
    print(('ok     ' if ok else 'FALHA  ') + nome + (f'   {mais}' if mais != '' else ''), flush=True)
    if not ok: RUINS.append(nome)


def roupa(p, *es):
    """a veste de essência nas peças de armadura da pessoa, uma por peça"""
    a = p['equip']['armaduras'][0]; a['liga_de'] = [es[0]]; return p


def ordens_da_tela(S, f):
    """toda ordem da área que a TELA (agora.linhas) escreve é aceita por luta.ordem, digitada tal qual aparece"""
    ruins = []
    for txt in PO.ordens_da_tela(S):
        if not txt.startswith(PO.AREA): continue
        try: calado(luta.ordem, json.loads(json.dumps(S)), f"{f['nome']}: {txt}")
        except SystemExit as e: ruins.append(f'{txt}: {e}')
    return ruins


def reacoes():
    """G1: o ponto do feitiço que feriu também chega com o TEXTO de uma reação; N3: a tela só oferece o que a ordem aceita"""
    erros = []; recusas = []; lutas = 0; fs = ['raio', 'lança-de-fogo', 'aguaceiro', 'bola-de-fogo', 'faísca', 'cura', 'bênção', 'seta', 'enxame', 'mordaça']
    for i, e in enumerate(('fogo', 'raio', 'água', 'vida', 'fome', 'veneno', 'vento', 'tempo', 'sorte', 'gelo') * 2):
        try:
            P._R.seed(40 + i); luta.D = luta.Dados(400 + i)
            a = [mago('A', e, 4, feiticos=fs, controla=True), roupa(mago('C', 'raio', 4, feiticos=fs), e)]
            S = calado(nova, a, [mago('B', 'água', 4, feiticos=fs), mago('D', feiticos=fs), mago('E', feiticos=fs)], tempo=['chuva'] if i % 2 else [], quieto=False)
            for _ in range(60):
                r = calado(luta.corre, S, True)
                if r != 'parada' or S.get('vs_fim'): break
                f = S['L'][0]
                if f['estado'] == 'pe':
                    recusas += ordens_da_tela(S, f)
                    alvo = next((o['nome'] for o in S['L'] if o['lado'] == 'B' and o['estado'] == 'pe'), None)
                    if alvo:
                        try: calado(luta.ordem, S, f"A: lancar {fs[_ % 5]} em {alvo}")
                        except SystemExit: pass
            lutas += 1
        except Exception as x:
            erros.append(f'{e} {i}: {x!r} {traceback.format_exc().splitlines()[-3].strip()}')
    S = calado(nova, [mago('A', 'raio', 5)], [mago('B')])
    for texto in ('o raio pula de A', 'a água leva o raio pelo corpo todo', 'o veneno estoura', 'o raio corre para a luz'):
        try: calado(F._feiticou, S, S['L'][0], S['L'][1], 5, texto, None)
        except Exception as x: erros.append(f'{texto}: {x!r}')
    diz('G1 lutas com reações e foco de essência sem exceção', not erros and lutas == 20, erros[:3] or lutas)
    diz('N3 toda opção da roupa oferecida na tela é aceita', not recusas, recusas[:4])


def mundo(semente=7):
    E = gera.mundo(semente); E = E[0] if isinstance(E, tuple) else E; calado(cria.nasce, E, 'humano', 2, 'fio', 'Prova'); calado(peso.entrada, E); etapa_variedade.entra(E, frentes=('materiais', 'vestes'))
    eu = estado.eu(E)
    tira = [['item', x['id'], 'uso', 'poe', None] for x in E['itens']['itens'].values() if x.get('dono') == eu and x.get('uso') in ('veste', 'escudo', 'pescoco', 'foco')]
    if tira: estado.aplica(E, 'gera', tira, texto='(segredo do Mestre) prova')
    estado.grava(E); G.carrega(); return estado.carrega(), eu


def da(E, eu, tipo, cat, uso, **mais):
    it = itens.item(tipo, cat, **mais); it['dono'] = eu; iid = f"i{E['itens']['seq'] + 1:04d}"
    estado.aplica(E, 'gera', [['item', 'nasce', it]] + ([['item', iid, 'uso', 'poe', uso]] if uso else []), texto='(segredo do Mestre) prova'); return iid


def sono():
    """G3: o que é por dia cobra uma vez por noite, com 2, 4 ou 6 blocos de sono"""
    chefe = next(k for k, m in TM.MATERIAL.items() if m.get('de') == 'chefe' and m['essencia'] == 'fome')
    for n in (2, 4, 6):
        E, eu = mundo(); da(E, eu, 'armadura', 3, 'veste', material='couro', cobre=['tronco'], materia_de=chefe)
        estado.aplica(E, 'gera', [['pessoa', eu, 'carga.comida', 'soma', 20]], texto='(segredo do Mestre) prova'); estado.grava(E)
        antes = E['gente'][eu]['carga']['comida']; cobrado = 0
        for i in range(n):
            ef = G.junta('bloco', E, eu, 'nada', 'chao'); cobrado -= sum(x[4] for x in ef if x[:2] == ['pessoa', eu] and x[2] == 'carga.comida' and x[4] < 0)
            estado.aplica(E, 'gera', ef + [['relogio', 'bloco', 'soma', 1]], texto='(segredo do Mestre) prova') if False else (estado.aplica(E, 'gera', ef, texto='(segredo do Mestre) prova') if ef else None)
            r = E['relogio']; r['bloco'] += 1
            if r['bloco'] >= 6: r['bloco'] = 0; r['dia'] += 1
        diz(f'G3 sono de {n} blocos: a fome cobra 1 de comida uma vez', cobrado == 1, cobrado)


def aprende():
    """G2: o foco que age ensina a página, e o verbo passa a ter nome na tela"""
    E, eu = mundo()
    def luta_de_agora():
        P._R.seed(3); luta.D = luta.Dados(3)
        a = mago('A', 'tempo', 5, nv=60, controla=True)
        S = calado(nova, [a], [mago('B', nv=60)], quieto=False); calado(luta.corre, S, True)
        ficha = {}; F._ficha(E, E['gente'][eu], ficha); S['L'][0].update(ficha)          # o que a ficha do jogador leva do caderno
        return S
    S = luta_de_agora(); f = S['L'][0]; ops = [o for o in agora.opcoes(S, f) if str(o.get('k', '')).startswith('vs') and o['pode']]
    diz('G2 antes de saber: a tela oferece `chamar foco` com "?"', any(o['ordem'].startswith('chamar foco') and o['faz'] == '?' for o in ops), [o['ordem'] for o in ops])
    calado(luta.ordem, S, f"{f['nome']}: chamar foco"); calado(luta.corre, S, True)
    viu = [x for x in f.get('vs_viu') or () if x[0] == 'foco']
    ef = calado(G.junta, 'luta.volta', E, S, f, eu, [])
    pag = [x for x in ef if x[2] == 'marca.caderno.ess/tempo@foco']
    diz('G2 o verbo usado fica visto e vira página do foco, com o texto do que o código faz', viu and pag and pag[0][4]['t'].endswith(F.texto('tempo', viu[-1][2])), (viu, [x[4]['t'][:60] for x in pag]))
    estado.aplica(E, 'gera', pag, texto='(segredo do Mestre) prova'); estado.grava(E); E = estado.carrega()
    S = luta_de_agora(); ops = [o['ordem'] for o in agora.opcoes(S, S['L'][0]) if str(o.get('k', '')).startswith('vs') and o['pode']]
    diz('G2 noutra luta a tela já dá o nome do verbo', any(o.split()[1] in TF.VERBOS for o in ops if o.startswith('chamar ')), ops)


def sofrido():
    """G4: o `custa` levado na luta vira página, e só então a tela diz o preço"""
    E, eu = mundo(); S = calado(nova, [mago('A', nv=60)], [mago('B')]); f = S['L'][0]; f['vs_sofreu'] = ['fome']
    ef = calado(G.junta, 'luta.volta', E, S, f, eu, [])
    diz('G4 o defeito sofrido na luta fica no caderno', any(x[2] == 'marca.caderno.ess/fome@custa' for x in ef), [x[2] for x in ef])
    da(E, eu, 'armadura', 5, 'veste', material='malha', cobre=['tronco'], liga_de=['fome']); estado.grava(E); E = estado.carrega()
    it = next(x for x in E['itens']['itens'].values() if x.get('dono') == eu and x.get('liga_de') == ['fome'])
    telas = str(calado(V.c_veste, E, [])) + ' '.join(G.junta('peca.mostra', E, it, eu)) + ' '.join(V.mesa(E))
    vaza = [x for x in (TE.E['fome']['nome'], TV.VESTE['fome']['custa'], TV.VESTE['fome'][1]) if x in telas]
    diz('G4 sem página nenhuma, nem a tela da peça nem a MESA dizem nome, efeito ou preço', not vaza, vaza)


def bancada():
    """G6, N11: as 24 têm pelo menos uma voz boa na bancada, e nenhuma frase repetida"""
    boas = [e for e in TE.E if not any(n in TF.FERRAMENTA.get(e, {}) for n in (1, 2, 3))]
    textos = [TF.FERRAMENTA[e][n] for e in TF.FERRAMENTA for n in (1, 2, 3) if n in TF.FERRAMENTA[e]]
    diz('G6 toda essência tem voz boa na bancada', not boas, boas)
    diz('N11 nenhuma frase de bancada repetida', len(textos) == len(set(textos)), len(textos) - len(set(textos)))
    E, eu = mundo(); ruins = []
    pecas = dict(terra=('espada', {'metal:2': 2}), água=('espada', {'metal:2': 2}), silêncio=('espada', {}), podridão=('armadura', {'couro:2': 2}), sorte=('espada', {}), passagem=('espada', {}),
                 espinho=('arma', {}), vazio=('espada', {}), veneno=('arma', {}))
    orig = F._ban
    try:
        for e, (tipo, mat) in pecas.items():
            F._ban = lambda E_, p_, o, e=e: ('forja', {e: (1, 'x')})
            c = dict(partes=[dict(parte=q, mais=[], soma=0) for q in ('materia', 'processo', 'tecnica', 'acaso', 'paciencia')])
            F._valor(c, E, eu, dict(oficio='forja', peca=dict(tipo='arma' if tipo in ('espada', 'arma') else tipo), materia=mat, nucleo=None))
            if c.get('vs_f', 0) <= 0: ruins.append(e)
    finally: F._ban = orig
    diz('G6 as nove que somam na conta somam mesmo', not ruins, ruins)
    u = E['itens']['seq']; V_ = da(E, eu, 'ferramenta', 3, None, oficio='forja')
    for e in ('sal', 'sombra'):
        F._ban = lambda E_, p_, o, e=e: ('forja', {e: (1, V_)})
        try:
            it = dict(dur=[100, 100], sinete=eu, material='ferro'); F._nasce(E, eu, dict(oficio='forja', materia={'metal:2': 2}), it)
        finally: F._ban = orig
        diz(f'G6 {e} age na peça que nasce', (it['dur'] == [110, 110]) if e == 'sal' else 'sinete' not in it, it)


def codigo(t):
    """o texto tem coisa que não se digita nem se entende na mesa? O que vem entre crases tem de ser ordem; sigla, igual, nome de campo e "robô" não entram"""
    import re, estados_var, tabelas_magia
    cmd = [q for q in re.findall(r'`([^`]+)`', t) if 'vestes.py ' in q]; t = t if not cmd else __import__('functools').reduce(lambda x, q: x.replace(f'`{q}`', ''), cmd, t)      # o comando da mesa: o nome tem de existir
    if any(q.partition('vestes.py ')[2].split()[0] not in __import__('tabelas_palavras').PALAVRAS['vestes'] for q in cmd): return True
    if re.search(r"\b\d/[A-Zs]|/semana|\brobô|toca\(|\bfol_|\bvs_|\[|\]|_|=", t): return True
    ok = {*TV.VERBOS, *TF.VERBOS, *TF.ANTES, 'coro', 'larga', 'oferece'}; feit = set(tabelas_magia.FEITICOS)
    for q in re.findall(r'`([^`]+)`', t):
        q = q.removeprefix('chamar ').split('...')[0].strip()
        if q in feit or any(q == v or q.startswith(v + ' ') for v in ok) or q in ('ajudante', 'sim'): continue
        return True
    return False


def textos():
    """N1, N5: na tela não vai código, e o número do texto é o da conta"""
    sujos = [t for e, v in TV.VESTE.items() for t in (v[1], v[2], v[3], v['custa']) if any(x in t for x in ('[g', '1/L', '0,3 G', 'n+1', '1/O'))]
    sujos += [f'{e}: {t}' for e, v in TV.VESTE.items() for t in (v[1], v[2], v[3], v['custa']) if codigo(t)]
    sujos += [f'{e}: {t}' for e in TF.FOCO for t in [F.texto(e, n) for n in (1, 2, 3)] + [TF.dito(TF.FOCO[e]['custa'])] if codigo(t)]
    sujos += [f'{e}: {t}' for e in TF.FERRAMENTA for t in [F.texto_tool(e, n) for n in (1, 2, 3)] + [TF.dito(TF.FERRAMENTA[e]['custa'])] if codigo(t)]
    sujos += [f'{e}: {t}' for e, c in TC.COROS.items() for n in (1, 2, 3) for t in (TC.dito(c['regra'], n), TC.dito(c['dobro'], n)) if codigo(t)]
    sujos += [F.texto(e, n) for e in TF.FOCO for n in (1, 2, 3) if any(x in F.texto(e, n) for x in ('[g]', '1/L', ' G ', '1/O'))]
    sujos += [t for e, c in TC.COROS.items() for n in (1, 2, 3) for t in (TC.dito(c['regra'], n), TC.dito(c['dobro'], n)) if any(x in t for x in ('n+1', 'n+2', '×n', '÷n', '4−n', '2n ', '(2+n)'))]
    diz('N5 sem código nem fórmula na tela', not sujos, sujos[:3])
    n = TV.NUM; d = TV.DIA; c = lambda e: TV.VESTE[e]['custa']
    diz('N1 os números do defeito são os da conta', f"{round(n['tempestade'] * 100)}%" in c('raio') and f"{round(d['sangue_pv'] * 100)}%" in c('sangue') and f"custa {d['mente_sono']} de sono" in c('mente')
        and f"{d['tempo_cansa']} de cansaço" in c('tempo') and f"{round((n['agua_raio'] - 1) * 100) == 25}" and 'um quarto' in c('água') and 'um quarto' in c('sal'))


def cortes():
    """G8: o corte de armadura protege uma categoria abaixo"""
    def rd(corte):
        P._R.seed(1); p = mago('A', cat=3); a = p['equip']['armaduras'][0]
        if corte: a['corte'] = corte
        S = calado(nova, [p], [mago('B')]); return S['L'][0]['partes']['tronco']['rd']
    a, b = rd(None), rd('prego')
    diz('G8 a peça cortada protege uma categoria abaixo', 0 < b < a, (a, b))
    diz('G8 nenhum corte prometido sem código', 'penca' not in TC.CORTES)


def conjuntos():
    """N9: os conjuntos gravam o que leem, e De Uma Mão Só age"""
    E, eu = mundo(); iid = da(E, eu, 'armadura', 1, 'veste', material='couro', cobre=['tronco'])
    for _ in range(3): G.avisa('conserto', E, eu, iid, 1)
    diz('N9 cada conserto fica na peça', ((E['mundo']['oculto'].get(f'peca/{iid}') or {}).get('remendos')) == 3)
    ermo = next(k for k, l in E['lugares'].items() if l.get('tipo') == 'ermo'); calado(C._no_ermo, E, eu, ermo)
    it = dict(material='couro'); C._nasce(E, eu, {}, it)
    diz('N9 a peça de couro leva o ermo de quem a forjou', it.get('de_onde') == ermo, it)
    diz('N9 o conjunto que age vira página, uma vez', C._agiu_ja(E, eu, 'ermo') and not C._agiu_ja(E, eu, 'ermo'))
    S = calado(nova, [mago('A', cat=3)], [mago('B')]); f = S['L'][0]; f['conjunto'] = 'mao'; ks = [k for k in V._chaves(f) if k in S['itens'] and S['itens'][k].get('dur')]
    S['itens'][ks[0]]['dur'] = [1, 100]; S['itens'][ks[1]]['dur'] = [90, 100]; calado(C._uma_mao, S); a = S['itens'][ks[0]]['dur'][0]; calado(C._uma_mao, S)
    diz('N9 De Uma Mão Só: a quase rachada toma um décimo, uma vez por luta', a > 1 and S['itens'][ks[0]]['dur'][0] == a, (a, S['itens'][ks[1]]['dur']))


def varredura(n=200, semente=3, mundo_=5):
    """todos os comandos da área, de verdade (vestes.comando: grava e anda o relógio), em todo lugar, sozinho e acompanhado, com e sem página, peça de todo tipo, por mais de 90 dias"""
    import collections, caderno
    E, eu = mundo(mundo_); R = random.Random(semente); ruins = []; feito = collections.Counter(); ini = E['relogio']['dia']
    lugares = sorted(E['lugares']); esperados = [etapa_variedade.prata(E)]
    tipos = dict(foco=dict(familia=None), ferramenta={}, armadura=dict(material='couro', cobre=['tronco']), amuleto={}, arma=dict(familia='adaga', mao=1, dano='1d4'))
    uso = dict(foco='foco', armadura='veste', amuleto='pescoco')
    for i in range(n):
        E = estado.carrega(); p = E['gente'][eu]
        if p['estado'] != 'vivo': break
        if i % 7 == 0:
            e = TE.E_ORDEM[(i // 7) % len(TE.E_ORDEM)]
            for x in [k for k, v in E['itens']['itens'].items() if v.get('dono') == eu and v.get('uso') in ('veste', 'foco', 'pescoco', 'escudo')]: estado.aplica(E, 'gera', [['item', x, 'uso', 'poe', None]], texto='(segredo do Mestre) prova')
            da(E, eu, 'foco', R.choice((1, 3, 5)), 'foco', forma='cajado', nucleo_essencia=e, nucleo_de='prova'); da(E, eu, 'armadura', 5, 'veste', material='couro', cobre=['tronco'], liga_de=[e]); da(E, eu, 'ferramenta', 5, None, oficio='forja', nucleo_essencia=e, nucleo_de='prova'); da(E, eu, 'arma', 1, None, familia='adaga', mao=1, dano='1d4')
            ef = [x for u in ('veste', 'foco', 'ferramenta', 'coro') for x in V.ensina_ef(E, eu, e, u, 3 if u != 'coro' else 1)] if i % 14 == 0 else []
            if ef: estado.aplica(E, 'gera', ef, texto='(segredo do Mestre) prova')
            E['itens'].setdefault('obras', {})['o1'] = dict(id='o1', quem=eu, tipo='forjar', oficio='forja', blocos=0, pede=3, lugar=p['lugar'], peca=dict(tipo='arma'), materia={})
        meus = [k for k, v in E['itens']['itens'].items() if v.get('dono') == eu]; aqui = [k for k, q in E['gente'].items() if k != eu and q.get('lugar') == p['lugar'] and q['estado'] == 'vivo'][:5]
        alvo = R.choice(meus[-6:] + ['o1', 'x9', 'nada']); gente_ = R.choice(aqui + ['x9', eu]); lugar = R.choice(lugares)
        args = dict(veste=[[]], fala=[[alvo, 'baixo'], [alvo, 'alto']], amanhece=[[], [alvo]], atravessa=[[], ['sim']], lavra=[[e_, alvo] + s_ for e_ in F.PEDE_LAVRA for s_ in ([], ['sim'])], come=[[alvo], [alvo, 'sim']], entrega=[['comida', gente_], ['corda', gente_]],
                    caminho=[[lugar], [lugar, f'com={gente_}']], guarda=[[]], marca=[[]], abre=[[], [f'com={gente_}']], coro=[[], [gente_], [R.choice(TE.E_ORDEM)], ['elo', gente_], ['mente', gente_]], escuta=[[]], corta=[['o1', R.choice(sorted(TC.CORTES) if hasattr(TC, 'CORTES') else sorted(C.CORTES))], []],
                    cobre=[[alvo], ['nada'], []], aprende=[[], [R.choice(sorted(TC.CORTES)) if hasattr(TC, 'CORTES') else 'bico'], [R.choice(('morder', 'feltro', 'bico', 'fenda')), 'servico', 'sim'], [R.choice(('morder', 'feltro', 'bico', 'fenda')), 'sim']], brasao=[[alvo, 'Casa', 'Teste'], [alvo], [alvo] + R.choice([c['nome'] for c in E['mundo']['casas'].values()]).split()])
        q = R.choice(sorted(args) + ['dia', 'lugar', 'preso'])
        if q == 'preso':                                   # a cela e o cativeiro, pela função que prende: os comandos da área correm com ele lá dentro
            import quedas
            if quedas._cela(E, eu) or quedas._cativo(E, eu): estado.aplica(E, 'gera', [['pessoa', eu, 'marca.detido', 'poe', None], ['pessoa', eu, 'marca.cativo', 'poe', None]], texto='(segredo do Mestre) prova')
            elif R.random() < .5: calado(quedas.leva_cativo, E, eu, R.choice(('bando', 'casa', 'culto')), None, next(l for l in lugares if E['lugares'][l].get('ponta')), [k for k in aqui[:1] if k != eu])
            elif ef := quedas.prende(E, eu, p['lugar'], R.choice((1, 2, 3)), 'crime'): estado.aplica(E, 'gera', ef, texto='(segredo do Mestre) prova')
            estado.grava(E); continue
        if q == 'dia':
            E['relogio']['dia'] += R.choice((1, 9, 31)); p.update(fome=0, sede=0); p['mana'] = 8; estado.grava(E); continue
        if q == 'lugar':
            p['lugar'] = R.choice(lugares); estado.grava(E); continue
        estado.grava(E); antes = etapa_variedade.prata(estado.carrega())
        a = [q] + list(R.choice(args[q])); feito[q] += 1
        try: calado(V.comando, a)
        except SystemExit as x:
            if not isinstance(x.code, str) or 'efeito [' in x.code or 'Traceback' in x.code: ruins.append((a, str(x.code)[:160]))
        except Exception as x: ruins.append((a, repr(x)[:100], traceback.format_exc().splitlines()[-3].strip()))
        E = estado.carrega()
        if (v := estado.valida(E)): ruins.append((a, v[:2])); break
        if abs(etapa_variedade.prata(E) - antes) > 1e-6: ruins.append((a, 'prata', antes, etapa_variedade.prata(E)))
    dias = estado.carrega()['relogio']['dia'] - ini
    diz(f'varredura: {sum(feito.values())} comandos de verdade por {dias} dias, sem exceção, sem campo recusado, prata constante', not ruins and dias > 92 and len(feito) == 17, ruins[:4] or len(feito))


def prisoes():
    """`atravessa` em toda prisão que o mundo tem, posta pela função que prende (quedas.prende, quedas.leva_cativo, a corda de reinos_leis), sozinho e acompanhado, com e sem a página: o aviso vem antes e não muda nada; com `sim`, solto,
    com a conta da fuga (procurado, portaria, o companheiro que fica), estado válido e prata constante. A detenção de grau 1 e a rua recusam"""
    import quedas as Q_, reinos_leis; ruins = []; feitos = 0
    CASOS = [('cela', 2, 0), ('cela', 3, 0), ('corda', 3, 0), ('grau1', 1, 0), ('rua', 0, 0)] + [('cativo', por, c) for por in Q_.Q.PRENDE for c in (0, 1)]
    for tipo, x, comp in CASOS:
        for pag in (True, False):
            nome = f"{tipo} {x}{' com companheiro' if comp else ''}{'' if pag else ' sem a página'}"; E, eu = PO.mundo(5); poe = lambda ef: estado.aplica(E, 'gera', ef, texto='(segredo do Mestre) prova'); lid = E['gente'][eu]['lugar']
            lid = lid if Q_._senhor(E, lid) else next(l for l in sorted(E['lugares']) if Q_._senhor(E, l)); E['gente'][eu]['lugar'] = lid
            poe([['item', i, 'uso', 'poe', None] for i, v in E['itens']['itens'].items() if v.get('dono') == eu and v.get('uso') in ('arma', 'arma2')] or [['pessoa', eu, 'mana', 'soma', 0]])
            roupa_ = da(E, eu, 'armadura', 5, 'veste', nome='gibão de prova', material='couro', cobre=['tronco'], liga_de=['passagem']); capa = da(E, eu, 'amuleto', 1, 'pescoco', nome='conta de prova'); faca = da(E, eu, 'arma', 6 if x == 'bando' else 1, 'arma', nome='faca de prova', familia='adaga', mao=1, dano='1d4')
            if pag: poe(V.ensina_ef(E, eu, 'passagem', 'veste', 3))
            q = next(k for k, p in sorted(E['gente'].items()) if k != eu and p['estado'] == 'vivo' and p['lugar'] == lid and Q_._senhor(E, lid) != k); onde = next(iter(sorted(l for l, v in E['lugares'].items() if v.get('ponta')))) if tipo == 'cativo' else lid
            if tipo in ('cela', 'grau1'): poe(Q_.prende(E, eu, lid, x, 'crime'))
            elif tipo == 'corda': poe([['pessoa', eu, 'marca.detido', 'poe', dict(r=reinos_leis.ORV, onde=lid, ate=E['relogio']['dia'] + 14, desde=E['relogio']['dia'], por='corda', g=3)]])
            elif tipo == 'cativo': Q_.leva_cativo(E, eu, x, q if x in ('dono', 'jurado') else None, onde, junto=[q] if comp else [])
            estado.grava(E); E = estado.carrega(); prata = etapa_variedade.prata(E); moedas = E['gente'][eu]['moedas']; antes = json.dumps([E['gente'], E['itens'], E['relogio']], sort_keys=True)
            falas = []; cita = any('`vestes.py atravessa`' in l for l in (Q_._cela_diz(E, eu) if tipo == 'cela' else Q_._cativo_diz(E, eu) if tipo == 'cativo' else ()))
            if tipo in ('cela', 'cativo') and cita is not pag: ruins.append((nome, 'a tela da prisão ' + ('não diz' if pag else 'conta') + ' o atravessa'))
            for a in (['atravessa'], ['atravessa', 'sim']):
                tela_ = io.StringIO()
                try:
                    with contextlib.redirect_stdout(tela_): V.comando(a)
                    falas.append(tela_.getvalue().strip())
                except SystemExit as k: falas.append(f'recusa: {k}')
                except Exception as k: falas.append(f'QUEBROU {k!r} {traceback.format_exc().splitlines()[-3].strip()}')
                E = estado.carrega()
                if len(falas) == 1 and json.dumps([E['gente'], E['itens'], E['relogio']], sort_keys=True) != antes: ruins.append((nome, 'o aviso mudou o mundo'))
            feitos += 1; m = E['gente'][eu].get('marca') or {}; I = E['itens']['itens']; diz_ = lambda c, t: None if c else ruins.append((nome, t, falas))
            diz_(not any('QUEBROU' in f for f in falas), 'exceção'); diz_(not estado.valida(E), estado.valida(E)[:2]); diz_(abs(etapa_variedade.prata(E) - prata) < 1e-6, f'prata {prata} e {etapa_variedade.prata(E)}')
            if tipo in ('grau1', 'rua'):
                diz_(all(f.startswith('recusa') for f in falas), 'não há parede, e não recusou'); diz_(bool(m.get('detido')) == (tipo == 'grau1'), 'a marca mudou'); continue
            diz_(not any(f.startswith('recusa') for f in falas), 'recusou'); diz_(not m.get('detido') and not m.get('cativo'), 'não ficou solto'); diz_(I[roupa_].get('dono') == eu and I[roupa_].get('uso') == 'veste', 'perdeu o que vestia')
            diz_(pag or '?' in falas[0] and not any(w in falas[0] for w in ('cela', 'procurad', 'portaria', 'dias')), 'sem a página, o aviso conta')
            if tipo == 'cativo': diz_(bool((m.get('procurado') or {}).get(Q_.TERRA)) == (x == 'casa'), 'a casa que o procura'); diz_(not comp or bool((E['gente'][q].get('marca') or {}).get('cativo')) and E['gente'][q]['marca']['cativo'].get('com') is None, 'o companheiro saiu de graça')
            else: diz_(bool(m.get('procurado')), 'não é procurado')
            if tipo == 'cela': diz_(I[faca].get('dono') != eu and faca in (m.get('portaria') or {}).get('itens', []) and E['gente'][eu]['moedas'] == 0 and m['portaria']['prata'] == moedas, 'a portaria'); diz_(not pag or 'faca de prova' in falas[0] and 'procurados' in falas[0], 'o aviso não disse o que fica')
            if tipo == 'cela' and pag:
                for d, quer in ((27, False), (1, True)):
                    E['relogio']['dia'] += d; E['gente'][eu]['lugar'] = lid; estado.aplica(E, 'gera', [['pessoa', eu, 'marca.detido', 'poe', dict(r=reinos_leis.ORV, onde=lid, ate=E['relogio']['dia'] + 9, desde=1, por='x', g=2, viu=[])]], texto='(segredo do Mestre) prova'); estado.grava(E)
                    try: calado(V.comando, ['atravessa', 'sim']); r = True
                    except SystemExit: r = False
                    E = estado.carrega(); diz_(r is quer, f'28 dias: {d}')
    diz(f'as prisões: {feitos} travessias, cela, corda e cativeiro, sozinho e acompanhado', not ruins and feitos == 2 * len(CASOS), ruins[:4])


def nomes():
    """as ordens de dois nomes, contra gente de nome com artigo solto e com ' e '"""
    r = PO.nomes(); diz('ordens de dois nomes: "Rui o Coxo", "guarda da ponte" e "guarda da ponte e do rio"', not r, r[:3])
    r, n = PO.sobra(('foco', 'veste'), ('gelo', 'tempo', 'fogo', 'água', 'passagem')); diz('a ordem com qualquer coisa a mais atrás é recusada inteira, na roupa e no foco', not r and n > 60, r[:3] or n)


def tempo_na_bancada():
    """G9: a segunda vez de `lavra tempo` recusa em palavras, sem exceção"""
    E, eu = mundo(); iid = da(E, eu, 'ferramenta', 5, None, oficio='forja', nucleo_essencia='tempo', nucleo_de='prova')
    E['itens'].setdefault('obras', {})['o1'] = dict(id='o1', quem=eu, tipo='forjar', oficio='forja', blocos=0, pede=3, lugar=E['gente'][eu]['lugar'], peca=dict(tipo='arma'), materia={})
    E['gente'][eu]['marca'].setdefault('caderno', {}); saidas = []
    for _ in range(2):
        try: saidas.append(str(calado(F.c_lavra, E, ['tempo', 'o1', 'sim'])))
        except SystemExit as e: saidas.append('recusa: ' + str(e))
        except Exception as e: saidas.append('EXCEÇÃO ' + repr(e))
        E['itens']['obras']['o1'].pop('vs_mao', None)
    diz('G9 a segunda vez é recusada sem exceção', not any('EXCEÇÃO' in x for x in saidas) and saidas[1].startswith('recusa'), saidas)


def neutro_mundo():
    """Neutro: com o marco e nenhuma peça de essência, viagem, coleta, obra, fala e sono saem iguais, dado por dado, com e sem as vestes penduradas"""
    import shutil, viagem, oficio as O_, fala
    E, eu = mundo()
    limpa = [['item', x['id'], 'uso', 'poe', None] for x in E['itens']['itens'].values() if any(x.get(q) for q in ('liga_de', 'materia_de', 'nucleo_essencia', 'corte'))]
    if limpa: estado.aplica(E, 'gera', limpa, texto='(segredo do Mestre) prova')
    g = E['gente'][eu]; g['prata'] = 400; g['carga']['comida'] = 30; estado.grava(E); E = estado.carrega()
    lugar = E['gente'][eu]['lugar']; outro = next(k for k in sorted(E['gente']) if k != eu and E['gente'][k]['lugar'] == lugar and E['gente'][k]['estado'] == 'vivo')
    import regiao
    destino = regiao.estradas(E, lugar)[0][1]
    base = P._TMP.name; copia = base + '_neutro'; shutil.copytree(base, copia)

    def volta():
        shutil.rmtree(base); shutil.copytree(copia, base)

    def bateria():
        volta(); P._R.seed(77); saidas = []
        passos = [('fala', lambda: fala.da_gente(estado.carrega(), outro, 'pequeno', 'um favor')[1]), ('sono', lambda: _no_mundo(ato.dormir, eu, 12)),
                  ('obra', lambda: O_.main(['jornal', '3'])), ('coleta', lambda: _no_mundo(ato.trabalhar, eu, 3)), ('viagem', lambda: viagem.main(['ir', destino, 'sozinho']))]
        passos += [('estrada', lambda: viagem.main(['segue']))] * 6
        for nome, fn in passos:
            tela = io.StringIO()
            try:
                with contextlib.redirect_stdout(tela): r = fn()
            except SystemExit as e: r = 'recusa ' + str(e)
            saidas.append((nome, tela.getvalue(), str(r)))
        E = estado.carrega()
        return saidas, json.dumps(dict(g=E['gente'], i=E['itens'], r=E['relogio'], m=E['mundo']), sort_keys=True, ensure_ascii=False)

    com = bateria(); guarda = {k: list(v) for k, v in G._REG.items()}
    try:
        for k, v in list(G._REG.items()): G._REG[k] = [x for x in v if not x[1].__module__.startswith('vestes')]
        sem = bateria()
    finally: G._REG.clear(); G._REG.update(guarda)
    andou = sorted({n for n, t, r in com[0] if not r.startswith('recusa ')})
    diz('neutro: viagem, coleta, obra, fala e sono com e sem as vestes', com == sem and len(andou) >= 5, (andou, [n for (n, *a), (_, *b) in zip(com[0], sem[0]) if a != b], com[1] == sem[1]))
    volta(); shutil.rmtree(copia)


def _no_mundo(fn, *a):
    E = estado.carrega(); r = fn(E, *a); estado.grava(E); return r


if __name__ == '__main__':
    for fn in (reacoes, sono, aprende, sofrido, neutro_mundo, bancada, textos, cortes, conjuntos, tempo_na_bancada, nomes, prisoes, varredura):
        c = time.process_time()
        try: fn()
        except (Exception, SystemExit): traceback.print_exc(); diz(fn.__name__ + ' quebrou', False)
        print(f'   ({fn.__name__}: {time.process_time() - c:.0f} s de processador)', flush=True)
    print(f'{len(RUINS)} falhas em {time.time() - T0:.0f} s'); sys.exit(1 if RUINS else 0)
