#!/usr/bin/env python3
"""provas_vestes_vozes.py — área 6: a voz prometida AGE quando se pede pela ordem de verdade (luta.ordem + luta.corre), e a tela diz o que custa sem dizer o que ele não sabe.
Nada toca o save: mundo em pasta temporária. Uso: python3 provas_vestes_vozes.py            (menos de 1 minuto)
     python3 provas_vestes_vozes.py forca [N] [ESSÊNCIA...] [CATEGORIA...]   (o foco contra o mesmo foco sem essência, em pares espelhados, sem o defeito e com ele; lenta, em segundo plano)"""
import ast, collections, json, os, sys, time, traceback
import provas_vestes_conserto as K                   # monta a pasta temporária, o mundo de prova e os lutadores
from provas_vestes_conserto import P, mago, nova, calado, mundo, da, roupa, MATERIA
import agora, estado, luta, magia, ganchos as G, essencias as ES, tabelas as T, tabelas_magia as TMg, tabelas_materiais as TM, tabelas_essencias as TE
import vestes as V, vestes_foco as F, vestes_coro as C, tabelas_vestes as TV, tabelas_vestes_foco as TF, missoes, materiais as A
from pessoas import padrao, veste

RUINS = []; T0 = time.time()


def diz(nome, ok, mais=''):
    print(('ok     ' if ok else 'FALHA  ') + nome + (f'   {mais}' if mais != '' else ''), flush=True)
    if not ok: RUINS.append(nome)


def guerreiro(nome, e=None, cat=5, nv=60, **mais):
    p = veste(padrao(nome, nv, molde='guerreiro'), arma=('espada', min(cat, 3)), armadura=('malha', cat)); p['atributos']['Vontade'] = 200
    if e: p['equip']['armaduras'][0]['liga_de'] = [e]
    p.update(mais); return p


def dado(n): P._R.seed(n); luta.D = luta.Dados(n)
def log(S): return '\n'.join(map(str, S.get('log') or []))


def ate(S, vez, quando=40):
    """roda a luta parando a cada rodada, e chama vez(S) em cada parada; para quando ela devolve algo"""
    for _ in range(quando):
        if calado(luta.corre, S, True) != 'parada' or S.get('fim'): return None
        if (x := vez(S)) is not None: return x


# ---------- 1. a função de nome repetido ----------
def nomes():
    """o ganchos guarda UMA função por (módulo, nome): a segunda de mesmo nome apaga a primeira, calada. E o que um def repetido apaga, nem o gancho vê"""
    rep = []; soltas = []
    for arq in sorted(x for x in os.listdir('.') if x.startswith(('vestes', 'tabelas_vestes')) and x.endswith('.py')):
        t = ast.parse(open(arq, encoding='utf-8').read()); m = arq[:-3]
        c = collections.Counter(n.name for n in t.body if isinstance(n, (ast.FunctionDef, ast.ClassDef))); rep += [f'{m}.{k}' for k, v in c.items() if v > 1]
        for n in t.body:
            for d in getattr(n, 'decorator_list', ()):
                if isinstance(d, ast.Call) and isinstance(d.func, ast.Attribute) and d.func.attr == 'em':
                    ponto = d.args[0].value
                    if not any(f.__module__ == m and f.__name__ == n.name and f.__code__.co_firstlineno in range(n.lineno - len(n.decorator_list) - 1, n.lineno + 1) for _, f in G._REG.get(ponto, ())): soltas.append(f'{m}.{n.name} em {ponto}')
    diz('nenhuma função de mesmo nome num módulo da área, e todo gancho escrito está no registro', not rep and not soltas, (rep + soltas)[:5])


# ---------- 2. sombra 3, podridão 1 e o que já se viu: dois alvos, luta inteira ----------
def dois_alvos():
    import bichos
    def leva(e, cat, tempo, inim, n=14):
        """(os golpes em quem veste, os golpes no companheiro), com os dois ao alcance, refeitos a cada rodada. Só conta o golpe que ESCOLHE (o livre cai em quem se descobriu) e, na sombra, só com ele escondido"""
        d = [0, 0]; era = luta.golpe
        def espia(S, a, e_, w, livre='', extra=None):
            x, c = S['L'][:2]; al = w.get('alcance', 1)
            if a['lado'] == 'B' and not livre and extra is None and S['r'] and c['estado'] == x['estado'] == 'pe' and luta.dist(a, x) <= al and luta.dist(a, c) <= al and (e != 'sombra' or x.get('vs_oculto')): d[e_ is c] += 1
            return era(S, a, e_, w, livre, extra)
        luta.golpe = espia
        for i in range(n):
            dado(900 + i); a = mago('A', None, cat, nv=60, controla=True); a['equip']['armaduras'][0].update(cat=cat, **({'liga_de': [e]} if e else {})); a['atributos']['Vontade'] = 200      # quem só cura: não anda nem bate
            S = calado(nova, [a, guerreiro('C', None, cat)], inim(), tempo=list(tempo), quieto=False); par = S['L'][:2]
            for o in S['L'][2:]: o['pv'] = o['pvmax'] = 90000
            def vez(S):
                for f in par: f['pv'] = f['pvmax']
                if par[1]['estado'] != 'pe': return True
                par[0]['pv'] //= 2; par[0]['mana'] = par[0]['mana_max']
                for q in ('bênção', 'escudo', 'cura'):
                    try: calado(luta.ordem, S, f'A: lancar {q} em C'); break
                    except SystemExit: pass
                return True if S['r'] >= 7 else None
            ate(S, vez)
        luta.golpe = era
        return d
    lobos = lambda: [bichos.bicho('lobo', 'lobo 1', nivel=60, coragem=99), bichos.bicho('lobo', 'lobo 2', nivel=60, coragem=99)]; gente = lambda: [guerreiro('B', cat=3), guerreiro('D', cat=3)]
    r = {}
    for nome, e, cat, tempo, quem in (('sombra 3', 'sombra', 5, ['escuro'], gente), ('podridão 1', 'podridão', 2, [], lobos)):
        sem = leva(None, cat, tempo, quem); com = leva(e, cat, tempo, quem); r[nome] = dict(sem=sem, com=com)
        parte = lambda x: x[0] / max(1, sum(x))
        diz(f'{nome}: com dois alvos ao alcance, os golpes vão para o outro', sem[0] >= 10 and com[1] >= 10 and com[0] == 0, r[nome])


# ---------- 3. repetir e devolver pela ordem de verdade ----------
def repetir():
    saiu = pedidas = 0; ruins = []; meio = []
    for i in range(12):
        dado(300 + i); k = ('seta', 'lança-de-fogo', 'raio')[i % 3]
        S = calado(nova, [mago('A', 'tempo', 5, nv=60, controla=True, feiticos=['seta', 'lança-de-fogo', 'raio'])], [mago('B', None, 3, nv=60)], quieto=False); a, b = S['L']; b['pv'] = b['pvmax'] = 90000
        def um(S):
            a['pv'] = a['pvmax']; b['pv'] = b['pvmax']; a['mana'] = a['mana_max']; b['mana'] = 0      # sem Mana ele não corta a palavra (área 7): aqui se mede só o repetir
            calado(luta.ordem, S, 'A: chamar repetir'); calado(luta.ordem, S, f'A: lancar {k} em B'); return True
        if not ate(S, um): continue
        pedidas += 1; m0 = len(S['log'])
        def dois(S): a['pv'] = a['pvmax']; b['pv'] = b['pvmax']; b['mana'] = 0; return True if 'o tempo repete' in log(S) or S['r'] > 9 else None
        ate(S, dois, 9); t = log(S); q = t[t.find('o tempo repete'):] if 'o tempo repete' in t else ''
        if q and f'lança {magia.nome(k)}' in q.replace(magia._que(k), magia.nome(k)): saiu += 1
        else: ruins.append((k, q[:200]))
    diz('repetir: a segunda vez sai, no curto e no longo, pela ordem do jogador', pedidas == 12 and saiu == 12, f'{saiu} de {pedidas} {ruins[:1]}')


def devolver():
    fraco = lambda n: veste(padrao(n, 20, molde='guerreiro'), arma=('espada', 1), armadura=('couro', 1))
    quedas = de_pe = 0; ruins = []
    for i in range(40):
        dado(500 + i); S = calado(nova, [mago('A', 'vida', 5, nv=60, controla=True), mago('C', None, 1, nv=30)], [fraco('B'), fraco('D')], quieto=False); a, c = S['L'][0], S['L'][1]; S['L'][2]['pv'] = S['L'][3]['pv'] = S['L'][2]['pvmax'] = S['L'][3]['pvmax'] = 90000
        def vez(S):
            a['pv'] = a['pvmax']
            if c['estado'] != 'caido' or c.get('vs_caiu_r') != S['r']: return None
            a['mana'] = a['mana_max']; calado(luta.ordem, S, 'A: chamar devolver em C'); return True
        if not ate(S, vez, 25) or max(c['morte']) >= 3: continue
        quedas += 1; calado(luta.corre, S, True)
        if 'devolve C' in log(S): de_pe += 1
        elif c['estado'] == 'morto': quedas -= 1      # morreu no chão antes da vez dele: não há a quem devolver
        else: ruins.append(log(S)[-300:])
        if quedas >= 10: break
    diz('devolver: quem caiu levanta, também na rodada que virou', quedas >= 6 and de_pe == quedas, f'{de_pe} de {quedas} {ruins[:1]}')


# ---------- 4. a missão paga a quem vai vestido ----------
def missao():
    out = {}
    for quem in ('ninguém', 'quem vai', 'quem pede'):
        E, eu = mundo(); de = next(k for k, q in sorted(E['gente'].items()) if q['estado'] == 'vivo' and not q.get('jogador'))
        estado.aplica(E, 'gera', [['pessoa', de, 'moedas', 'soma', 4000]], texto='(segredo do Mestre) prova')
        mid = missoes.posta(E, de, E['gente'][de]['lugar'], 'matar', 'x', paga=100, nome_alvo='um bicho'); m = E['mundo']['missoes'][mid]; m.update(vs_pede='gelo', vs_boca=TV.VESTE['gelo']['pede'])
        if quem != 'ninguém': da(E, eu if quem == 'quem vai' else de, 'armadura', 3, 'veste', material='malha', cobre=['tronco'], liga_de=['gelo'])
        a = E['gente'][eu]['moedas']; paga = m['paga']; calado(missoes.cumpre, E, mid, eu); out[quem] = E['gente'][eu]['moedas'] - a - paga; nota = ' '.join(map(str, E['turno'].get('notas') or []))
        if quem == 'quem vai': dita = 'de prata a mais' in nota
        ruim = estado.valida(E)
    diz('missão: o quarto a mais é de quem cumpre vestido do que se pediu, e a tela o diz', out == {'ninguém': 0, 'quem vai': int(paga * .25), 'quem pede': 0} and dita and not ruim, (out, paga))


# ---------- 5. o defeito dito com o número ----------
def ditos():
    chefe = lambda e: next(k for k, m in TM.MATERIAL.items() if m.get('de') == 'chefe' and m['essencia'] == e)
    def com(nm, e, **mais): p = guerreiro(nm, None, **mais); p['equip']['armaduras'][0].update(nucleo_essencia=e, nucleo_de='prova'); return p
    arq = lambda nm, e=None: (lambda p: (p['equip']['armaduras'][0].update(nucleo_essencia=e, nucleo_de='prova') if e else None, p)[1])(veste(padrao(nm, 60, molde='arqueiro'), arma=('arco', 3), armadura=('couro', 3)))
    vistos = {}
    for i in range(6):
        dado(70 + i); S = calado(nova, [com('A', 'fogo')], [arq('B')], tempo=['escuro'], inicio='longe', quieto=False); calado(luta.corre, S); vistos['fogo'] = vistos.get('fogo', 0) + log(S).count('o tiro contra ele tem +2')
        dado(70 + i); S = calado(nova, [arq('A', 'passagem')], [guerreiro('B')], inicio='longe', quieto=False); calado(luta.corre, S); vistos['passagem'] = vistos.get('passagem', 0) + log(S).count('−1 no tiro')
        dado(70 + i); S = calado(nova, [com('A', 'terra')], [arq('B')], inicio='longe', quieto=False); calado(luta.corre, S); vistos['terra'] = vistos.get('terra', 0) + log(S).count('anda 1 casa a menos')
    diz('o defeito que mexe na conta se diz com o número (fogo no tiro, passagem no tiro, terra no passo)', all(vistos.get(e) for e in ('fogo', 'passagem', 'terra')), vistos)
    casas = []
    for e in (None, 'terra'):
        dado(5); S = P.aberta([com('A', e) if e else guerreiro('A')], [arq('B')], inicio='longe', quieto=False); f = S['L'][0]; S['anda'] = 'A'; antes = json.dumps(S, sort_keys=True, default=str)
        casas.append(luta._passo(S, f))
        if S.pop('anda') and e is None and json.dumps(dict(S, anda='A'), sort_keys=True, default=str) != antes: diz('perguntar o passo não escreve', False)
        antes = json.dumps(S, sort_keys=True, default=str); luta._passo(S, f)
        if json.dumps(S, sort_keys=True, default=str) != antes: diz('perguntar o passo não escreve', False)
    diz('terra: avançando também anda uma casa a menos', casas[1] == casas[0] - 1 and casas[1] >= 1, casas)


# ---------- 6. a Firmeza com a categoria do foco ----------
def firmeza():
    chaves = []; orig = V.firmeza_x
    def espia(S, f, k, alvo): chaves.append((k == f.get('foco') and k in S['itens'], S['itens'].get(k, {}).get('cat'))); return orig(S, f, k, alvo)
    V.firmeza_x = espia; ruins = []; pct = []
    try:
        for v in ('dobrar', 'calar', 'roubar a sorte', 'atar'):
            x = TF.VERBOS[v]
            for cat in ((3, 4, 5) if x['n'] < 3 else (5,)):
                pega = n = 0
                for i in range(60):
                    dado(i); S = P.aberta([mago('A', x['ess'], cat)], [mago('B', None, 3), mago('D', None, 3)]); f, b, d = S['L']; S['r'] = 1; esp = F.chance(S, f, b)
                    calado(F.faz, S, f, v, [b, d][:x['alvos']]); n += 1; pega += bool(b.get('vs_dobrado') or f.get('vs_roubou') or b.get('vs_atado') or V._R().esta(S, b, 'calado'))
                esp = esp ** 2 if v == 'atar' else esp; pct.append(f'{v} {cat}: {pega}/{n} (conta {esp:.0%})')
                if abs(pega / n - esp) > .2: ruins.append(pct[-1])
        for i in range(8):
            dado(i); S = calado(nova, [mago('A', 'peso', 3)], [mago('B', None, 3)], quieto=True); calado(luta.corre, S)
            dado(i); S = calado(nova, [mago('A', 'mente', 3)], [mago('B', None, 3)], quieto=True); calado(luta.corre, S)
    finally: V.firmeza_x = orig
    diz('toda conta de Firmeza do foco leva a peça de verdade, e pega o que a tela diz', chaves and all(k for k, _ in chaves) and not ruins, (len(chaves), ruins or pct))
    S = P.aberta([mago('A', 'peso', 3)], [mago('B', None, 3)]); b = S['L'][1]; q = [round(V.chance_2d20(2 + 4 * c, magia.firmeza(S, b)), 3) for c in (1, 2, 3, 4, 5)]
    diz('a chance sobe a cada categoria', all(x < y for x, y in zip(q, q[1:])), q)
    try: V.firmeza_x(S, S['L'][0], None, b); diz('sem a peça a conta não corre calada', False)
    except KeyError: diz('sem a peça a conta não corre calada', True)


# ---------- 7. `chamar foco` ensina, em toda essência que tem verbo ----------
def ensina():
    ruins = []; feitos = []
    for e in sorted({x['ess'] for x in TF.VERBOS.values()}):
        n = max(x['n'] for x in TF.VERBOS.values() if x['ess'] == e)
        for cat, alvo_n in ((3, 2), (5, n)):
            if not any(x['ess'] == e and x['n'] == alvo_n for x in TF.VERBOS.values()): continue
            aprendeu = False; telas = []
            for i in range(6):
                dado(40 + i); fs = ['seta', 'lança-de-fogo', 'raio', 'escudo', 'cura']
                S = calado(nova, [mago('A', e, cat, nv=60, controla=True, feiticos=fs), mago('C', None, 1, nv=30)], [mago('B', None, 3, nv=60, feiticos=fs + ['bola-de-fogo']) if e != 'vida' else veste(padrao('B', 20, molde='guerreiro'), arma=('espada', 1), armadura=('couro', 1)), veste(padrao('D', 20, molde='guerreiro'), arma=('espada', 1), armadura=('couro', 1))], quieto=False)
                a, c, b, d = S['L']; a['vs_tempestade'] = True; b['pvmax'] = d['pvmax'] = b['pv'] = d['pv'] = 90000
                def vez(S):
                    a['pv'] = a['pvmax']; a['mana'] = a['mana_max']
                    for o in agora.opcoes(S, a):
                        if not o['pode'] or not o['ordem'].startswith('chamar foco'): continue
                        telas.append(o['ordem'])
                        if any(w in str(o) for w in (e, *[v for v, x in TF.VERBOS.items() if x['ess'] == e])): ruins.append(f'{e}: a tela diz o que ele não sabe: {o}')
                        try: calado(luta.ordem, S, 'A: ' + o['ordem'])
                        except SystemExit as x: ruins.append(f"{e}: a tela oferece `{o['ordem']}` e a luta recusa: {x}")
                        break
                    return True if any(x[0] == 'foco' and x[1] == e and x[2] == alvo_n for x in a.get('vs_viu') or ()) else None
                if ate(S, vez, 25): aprendeu = True; break
            feitos.append(f'{e} {alvo_n}'); 
            if not aprendeu: ruins.append(f'{e} {alvo_n}: a página não vem; a tela deu {sorted(set(telas))}')
    diz('`chamar foco` ensina a página em toda essência que tem verbo, e a tela não diz nada antes', not ruins, ruins[:4] or len(feitos))
    dado(3); S = P.aberta([mago('A', 'tempo', 3, controla=True)], [mago('B')]); f = S['L'][0]; S['r'] = 1; f['vs_sabe_foco'] = ['tempo/2']; o = [x['ordem'] for x in F.opcoes(S, f)]
    try: calado(luta.ordem, S, 'A: ' + o[0]); ok = S['ordens']['A']['ac'][1] == 'guardar'
    except (SystemExit, IndexError, KeyError) as x: ok = repr(x)
    diz('sabida a página, a tela escreve a ordem de guardar inteira, e ela se digita como está', ok is True, (o, ok))


def passivas():
    """a voz que age sozinha se diz quando age, e só então ensina a página: lançar outra coisa não ensina"""
    ruins = []; vistas = set()
    for e in TF.FOCO:
        for cat in (1, 3, 5):
            for i in range(4):
                dado(60 + i); fs = ['seta', 'lança-de-fogo', 'raio', 'escudo', 'cura', 'bênção', 'granizo']; S = calado(nova, [mago('A', e, cat, nv=60, feiticos=fs), mago('C', None, 1, nv=30)], [mago('B', None, 3, nv=60, feiticos=fs), guerreiro('D', cat=3, nv=60)], tempo=['chuva'], quieto=False)
                S['L'][0]['pv'] = S['L'][0]['pvmax'] = 900; S['L'][2]['pv'] = S['L'][2]['pvmax'] = S['L'][3]['pv'] = S['L'][3]['pvmax'] = 4000; calado(luta.corre, S)
                for u, x, n in S['L'][0].get('vs_viu') or ():
                    if u == 'foco': vistas.add((x, n))
    for e in ('silêncio', 'veneno', 'som', 'vazio', 'podridão', 'sal'):      # o verbo de nível 3 só se aprende usando
        dado(3); S = P.aberta([mago('A', e, 5, controla=True)], [mago('B')], quieto=False); a, b = S['L']; S['r'] = 1; calado(magia.lanca, S, a, 'seta', b)
        if any(x[0] == 'foco' and x[2] == 3 for x in a.get('vs_viu') or ()): ruins.append(f'{e}: um feitiço qualquer ensinou a lei')
    for e, cat, faz in (('raio', 3, lambda S, a, b: F._feiticou(S, a, b, 40, 'raio', None)), ('gelo', 5, lambda S, a, b: F._feitico(100, S, b, a, 'seta', None)), ('fome', 5, lambda S, a, b: F._feitico(100, S, b, a, 'seta', None)),
                        ('terra', 3, lambda S, a, b: magia.lanca(S, a, 'escudo')), ('gelo', 3, lambda S, a, b: (a.update(vs_pre=dict(v='suspender', t=99)), magia.lanca(S, a, 'granizo', b['nome']))),
                        ('sangue', 1, lambda S, a, b: (a.update(mana=0), magia.lanca(S, a, 'lança-de-fogo', b)))):      # as que o robô raras vezes põe em cena
        dado(3); S = P.aberta([mago('A', e, cat)], [guerreiro('B', cat=3), guerreiro('D', cat=3)], quieto=False); a, b, d = S['L']; S['r'] = 1; b['x'] = d['x'] = a['x'] + 2; calado(faz, S, a, b); vistas |= {(x[1], x[2]) for x in a.get('vs_viu') or () if x[0] == 'foco'}
    for x in (('raio', 2), ('terra', 2), ('tempo', 1), ('peso', 2), ('elo', 2), ('vento', 3), ('vida', 2), ('espinho', 2), ('gelo', 2), ('gelo', 3), ('fome', 3), ('sangue', 1)):
        if x not in vistas: ruins.append(f'{x} não se disse em luta nenhuma')
    diz('a voz do foco se diz quando age, e só o que agiu vira página', not ruins, ruins or len(vistas))


# ---------- 8. a recusa não gasta ----------
def recusa():
    ruins = []
    for e, txt in (('som', 'chamar esperar em B'), ('vida', 'chamar devolver em C'), ('podridão', 'chamar erguer em B'), ('água', 'chamar apagar'), ('tempo', 'chamar guardar nada'), ('sombra', 'chamar trocar')):
        dado(3); S = P.aberta([mago('A', e, 5, controla=True), mago('C')], [mago('B')]); f = S['L'][0]; S['r'] = 1; f['vs_sabe_foco'] = [f'{e}/3', f'{e}/2']; antes = json.dumps(S, sort_keys=True, default=str)
        try: calado(luta.ordem, S, 'A: ' + txt); ruins.append(f'{txt}: aceita')
        except SystemExit as x:
            if json.dumps(S, sort_keys=True, default=str) != antes: ruins.append(f'{txt}: recusou e mexeu')
            if 'Nada mudou' not in str(x.code): ruins.append(f'{txt}: {x.code}')
    diz('o verbo que não serve agora é recusado na ordem, antes do turno, e nada muda', not ruins, ruins[:3])
    # a cena muda entre a ordem e a vez: a ação volta, e o turno segue com ela
    dado(8); S = P.aberta([mago('A', 'som', 5, controla=True)], [mago('B')]); f = S['L'][0]; S['r'] = 1; S['quieto'] = False
    calado(F.faz, S, f, 'esperar', ['B']); diz('recusado na hora, a ação volta e a tela o diz', f.get('_uni_mais') == 1 and 'a ação volta' in log(S) and not (f.get('vs_uso') or {}), log(S)[-90:])
    g = json.loads(json.dumps(S)); g['L'][0].pop('_uni_mais'); g['L'][0]['controla'] = False; calado(F.faz, g, g['L'][0], 'esperar', ['B']); diz('quem o jogador não comanda não ganha ação', '_uni_mais' not in g['L'][0])


# ---------- 9 e 10. o que ele não sabe ----------
def segredo():
    dado(3); erros = set(); por = {}
    for e in (None, 'raio'):
        S = P.aberta([guerreiro('A', e, controla=True)], [mago('B')]); f = S['L'][0]; S['r'] = 1; antes = json.dumps(S, sort_keys=True, default=str)
        for q in ('raio', 'terra', 'xarope'):
            try: calado(luta.ordem, S, f'A: baixar {q}'); erros.add('aceita')
            except SystemExit as x: erros.add(str(x.code).replace(q, 'X')); por.setdefault(q, set()).add(str(x.code))
        for v in ('relampejo', 'fincar', 'ler em B'):
            try: calado(luta.ordem, S, f'A: chamar {v}') if e is None else None
            except SystemExit as x: erros.add(str(x.code).replace('chamar ' + v, 'X').replace('baixar X', 'X').replace(v, 'X'))
    diz('`baixar ESSÊNCIA` sem página responde igual, tenha a peça ou não', 'aceita' not in erros and all(len(x) == 1 for x in por.values()) and por['raio'] == por['terra'], por)
    S = P.aberta([guerreiro('A', 'raio', controla=True)], [mago('B')]); S['r'] = 1; S['L'][0]['vs_sabe'] = [['raio', 1]]
    try: calado(luta.ordem, S, 'A: baixar raio'); diz('com a página só do nível 1, a peça de nível maior não se entrega pelo `baixar`', False)
    except SystemExit as x: diz('com a página só do nível 1, a peça de nível maior não se entrega pelo `baixar`', str(x.code) in por['raio'], x.code)
    S['L'][0]['vs_sabe'] = [['raio', 3]]; calado(luta.ordem, S, 'A: baixar raio'); diz('com a página, baixa', S['L'][0].get('vs_baixo') == ['raio'])
    E, eu = mundo(); orig = F._ban; ruins = []; sabe = [set(), set()]
    for pag in (False, True):
        for e in TE.E_ORDEM:
            if pag: E['gente'][eu]['marca'].setdefault('caderno', {})[f'ess/{e}@ferramenta'] = dict(d=1, n=3, t='x')
            F._ban = lambda E_, p_, o, e=e: ('forja', {e: (3, 'x')}); era = F.custa_tool; F.custa_tool = lambda *a, **k: {e: 'x'}
            try:
                for tipo, mat, nuc in (('arma', {'metal:2': 2}, None), ('armadura', {'couro:2': 2}, None), ('amuleto', {'metal:2': 2}, 'x')):
                    c = dict(partes=[dict(parte=q, mais=[], soma=0) for q in ('materia', 'processo', 'tecnica', 'acaso', 'paciencia')]); F._valor(c, E, eu, dict(oficio='forja', peca=dict(tipo=tipo), materia=mat, nucleo=nuc, vs_mao=True))
                    t = json.dumps(c['partes'], ensure_ascii=False)
                    if not pag and TE.E[e]['nome'].lower() in t.lower().replace('a mão de cima', ''): ruins.append(f'{e}: {t[:120]}')
                    if f'de {e}' in t or 'ferramenta: ?' in t or 'cobra: ?' in t: sabe[pag].add(e)
            finally: F._ban = orig; F.custa_tool = era
    diz('a conta da obra só diz o nome da ferramenta a quem tem a página', not ruins and sabe[0] == sabe[1] and len(sabe[1]) >= 15, ruins[:2] or [len(x) for x in sabe])
    E, eu = mundo()
    ids = [da(E, eu, 'armadura', 3, 'veste', material='malha', cobre=[c], liga_de=['sorte']) for c in ('tronco', 'pernas')]
    nm = next(k for k, m in TM.MATERIAL.items() if m['essencia'] == 'sorte'); o = dict(quem=eu, oficio='forja', tipo='forjar', peca=dict(tipo='armadura'), materia={nm + ':3' if ':' not in nm else nm: 2})
    t = ' '.join(map(str, C._mostra(E, eu, o))); diz('a terceira peça igual não diz a essência a quem não sabe', 'igual no corpo' in t and 'sorte' not in t, t)
    ruins = [x for e in TE.E_ORDEM for n in (1, 2, 3) for x in [F.texto_tool(e, n)] if '1/O' in x or '[g]' in x]; diz('a tela da obra escreve o texto tratado', not ruins and 'TF.FERRAMENTA[e][n]}' not in open('vestes_foco.py', encoding='utf-8').read(), ruins[:2])


# ---------- 11. as sete vozes de nível 3 que faltavam ----------
FS = ['seta', 'lança-de-fogo', 'raio', 'cura', 'bênção', 'escudo', 'bola-de-fogo']


def refaz(S): S2 = json.loads(json.dumps(S)); S2['quieto'] = False; return S2


def gemeas(S, n=3):
    """salvar e abrir: a mesma luta dali em diante, com os mesmos dados"""
    a, b = refaz(S), refaz(S); fins = []
    for x in (a, b):
        dado(77)
        for _ in range(n):
            if x.get('fim'): break
            if x is b: x = json.loads(json.dumps(x))
            calado(luta.corre, x, True)
        fins.append(json.dumps({k: v for k, v in x.items() if k != 'log'}, sort_keys=True, default=str))
    return fins[0] == fins[1]


def altas():
    # gelo 3: o feitiço fica no ar, salva e abre, e cai na casa duas rodadas depois
    ok = 0; casos = 0; foi = ''; gem = []
    for i in range(12):
        dado(i); S = calado(nova, [mago('A', 'gelo', 5, nv=60, feiticos=FS, controla=True)], [mago('B', None, 5, nv=60, feiticos=['raio', 'lança-de-fogo'])], inicio='longe', quieto=False); a = S['L'][0]; a['pv'] = a['pvmax'] = 5000
        if not ate(S, lambda S: True if S.get('vs_gelado') else None, 12): continue
        casos += 1; casa, r, dano, quem, k = S['vs_gelado'][0]; gem.append(gemeas(S)); a['x'] = casa; pv = a['pv']; n0 = len(S['log'])
        S['r'] = r; calado(F.fecha, S) if callable(getattr(F, 'fecha', None)) else calado(G.avisa, 'luta.fecha', S); ok += not S.get('vs_gelado') and a['pv'] < pv; foi = '\n'.join(S['log'][n0:])[-160:]
    diz('gelo 3: o feitiço fica no ar e cai na casa, uma vez por luta; salvar e abrir não muda', casos >= 6 and ok == casos and all(gem), (casos, ok, foi))
    S = P.aberta([mago('A', 'gelo', 5, feiticos=FS)], [mago('B', None, 5)]); a, b = S['L']; S['r'] = 1; S['vs_gelado'] = [[a['x'], 3, 40, 'B', 'raio']]; x0 = a['x']; a['x'] += 6; pv = a['pv']; S['r'] = 3; calado(F.fecha, S); diz('gelo 3: quem saiu da casa não leva', a['pv'] == pv and not S['vs_gelado'])

    # raio 3: sem tempestade guardada não há verbo; com ela, chove 5 rodadas e o salto vai inteiro
    S = P.aberta([mago('A', 'raio', 5, controla=True, feiticos=FS)], [mago('B', None, 3), mago('D', None, 3)]); a, b, d = S['L']; S['r'] = 1; a['vs_sabe_foco'] = ['raio/3', 'raio/2']; antes = [o['ordem'] for o in F.opcoes(S, a)]
    a['vs_tempestade'] = True; depois = [o['ordem'] for o in F.opcoes(S, a)]; b['x'] = d['x'] = a['x'] + 2; S['quieto'] = False
    calado(luta.ordem, S, 'A: chamar tempestade'); calado(F.faz, S, a, 'tempestade', []); pvs = [b['pv'], d['pv']]; calado(F._feiticou, S, a, b, 40, 'raio', None); inteiro = pvs[1] - d['pv']; chove = 'chuva' in S['tempo']; g = gemeas(S)
    S['r'] = S['vs_tempest'][0]; calado(F.fecha, S); diz('raio 3: solta uma vez, chove, o salto vai inteiro, e a chuva passa', not any('tempestade' in o for o in antes) and any('tempestade' in o for o in depois) and chove and inteiro == 40 and 'chuva' not in S['tempo'] and not a.get('vs_tempestade') and a.get('vs_trovejou') and g, (antes, depois, inteiro, chove, g))

    # terra 3: nem surpresa, nem quem some
    r = []
    for tempo in ([], ['água']):
        S = calado(nova, [mago('A', 'terra', 5), mago('C')], [mago('B')], tempo=tempo, quieto=False); S['surpresa'] = 'A'; calado(G.avisa, 'luta.abre', S); a, c, b = S['L']; viu = bool(a.get('sono_viu') and c.get('sono_viu')); b['uni_some'] = True; b['x'] = a['x'] + 12; S['r'] = 1; calado(F.turno, S, a) if hasattr(F, 'turno') else calado(G.avisa, 'luta.turno', S, a); r.append((viu, not b.get('uni_some')))
    diz('terra 3: o lado não é pego de surpresa e o que some aparece; em água, nada', r == [(True, True), (False, False)], r)

    # sorte 3: o dado dito vale no golpe e no feitiço; o de amanhã sai pior
    vinte = pior = 0
    for i in range(20):
        dado(i); S = P.aberta([mago('A', 'sorte', 5, feiticos=FS)], [mago('B', None, 5)], quieto=False); a, b = S['L']; b['pv'] = b['pvmax'] = 90000; a['mana'] = a['mana_max'] = 99; S['r'] = 1; calado(F.faz, S, a, 'dizer', []); ficou = bool(a.get('vs_dito')); n0 = len(S['log'])
        calado(magia.lanca, S, a, 'seta', b) if i % 2 else calado(luta.golpe, S, a, b, luta.arma_de(S, a)); t = '\n'.join(S['log'][n0:]); vinte += ficou and 'o dado estava dito: 18' in t and not a.get('vs_dito')
        a['vs_azar'] = True; n0 = len(S['log']); calado(magia.lanca, S, a, 'seta', b); pior += 'fica o pior' in '\n'.join(S['log'][n0:]) and a.get('vs_azar_foi') is True
    diz('sorte 3: o 18 dito sai no golpe e no feitiço, e o dado de ontem se paga uma vez', vinte == 20 and pior == 20, (vinte, pior))

    # elo 3: dois num feitiço só
    ok = n = 0; ruins = []
    for i in range(12):
        dado(i); S = P.aberta([mago('A', 'elo', 5, feiticos=['seta', 'lança-de-fogo'], controla=True), mago('C', None, 3, feiticos=['seta', 'raio'])], [mago('B', None, 3, nv=60)], quieto=False); a, c, b = S['L']; S['r'] = 1; m = a['mana'] + c['mana']
        a['vs_sabe_foco'] = ['elo/3']; calado(luta.ordem, S, 'A: chamar juntos em C e B'); n0 = len(S['log']); calado(F.faz, S, a, 'juntos', ['C', 'B']); t = '\n'.join(S['log'][n0:]); n += 1
        if a['mana'] + c['mana'] < m and (S.get('ess_gasto') or a.get('vs_uso') or a.get('mat_conta')): ok += 1
        else: ruins.append(t[-300:])
        try: calado(luta.ordem, S, 'A: chamar juntos em C e B'); ruins.append('segunda aceita')
        except SystemExit: pass
    diz('elo 3: os dois num feitiço, a Mana dos dois, uma vez por luta', ok == n and not ruins, (ok, n, ruins[:1]))

    # mente 3: aprende o que viu, a 1 a mais; só o foco o guarda
    dado(4); S = P.aberta([mago('A', 'mente', 5, feiticos=['seta'], controla=True)], [mago('B', None, 3, feiticos=['granizo'])], quieto=False); a, b = S['L']; S['r'] = 1; a['vs_sabe_foco'] = ['mente/3']
    nada = [o['ordem'] for o in F.opcoes(S, a)]; calado(magia.lanca, S, b, 'granizo', a); era = magia.custo_mana(a, 'granizo') if hasattr(magia, 'custo_mana') else TMg.FEITICOS['granizo'].get('mana')
    calado(luta.ordem, S, 'A: chamar aprender'); calado(F.faz, S, a, 'aprender', []); diz('mente 3: aprende o último que viu outro lançar', 'granizo' in a['feiticos'] and a.get('vs_aprendido') == 'granizo' and not any('aprender' in o for o in nada) and gemeas(S), (nada, a.get('feiticos')))

    # passagem 3: na luta fala a de baixo
    S = P.aberta([mago('A', 'passagem', 5)], [mago('B')]); diz('passagem 3: na luta fala a de nível 2', F.lin(S, S['L'][0], 'passagem', resposta=False) == 2)


# ---------- 12. as leis do mundo: guardar, marcar, abrir, o dado de ontem, o que se aprendeu ----------
def leis():
    import ceu, tabelas_mundo as M
    def poe(E, eu, ess, cat=5): iid = da(E, eu, 'foco', cat, 'foco', forma='cajado', nucleo_essencia=ess, nucleo_de='prova'); estado.grava(E); return estado.carrega(), iid
    E, eu = mundo(); r = {}; so = _so
    for v in ('guarda', 'marca', 'abre'): r[v] = so(v)
    diz('sem o foco, as três recusas são a mesma e não dizem o que falta', len({str(x) for x in r.values()}) == 1 and all('Nada mudou' in str(x) for x in r.values()), r)
    E = estado.carrega(); E, iid = poe(E, eu, 'raio'); lid = E['gente'][eu]['lugar']; era = F._ceu
    mudas = set()
    try:
        for c in ('limpo', 'chuva'):
            F._ceu = lambda E, l: c
            if c == 'limpo': mudas.add(str(so('guarda')))
    finally: F._ceu = era
    mudas |= {str(so('marca')), str(so('abre'))}
    diz('com o foco e sem a página, a recusa não conta a condição', all('responde a isso agora' in x for x in mudas), mudas)
    def pagina(ess): E = estado.carrega(); estado.aplica(E, 'gera', V.ensina_ef(E, eu, ess, 'foco', 3), texto='(segredo do Mestre) prova'); estado.grava(E)
    pagina('raio'); E = estado.carrega()
    try:
        F._ceu = lambda E, l: 'limpo'; seco = str(so('guarda')); F._ceu = lambda E, l: 'chuva'; ok = str(so('guarda')); de_novo = str(so('guarda')); E = estado.carrega(); fi = {}; F._ficha(E, dict(E['gente'][eu], id=eu), fi); cheio = fi.get('vs_tempestade')
        ef = calado(F.volta_ef, E, S_(), dict(foco='foco', vs_trovejou=True), eu, []) if callable(getattr(F, 'volta_ef', None)) and F.volta_ef.__code__.co_argcount == 5 else [['pessoa', eu, 'marca.vs_tempestade', 'poe', None]]
        estado.aplica(E, 'gera', ef, texto='(segredo do Mestre) prova'); estado.grava(E); tr = str(so('guarda')); E = estado.carrega(); E['relogio']['dia'] += 31; estado.grava(E); volta = str(so('guarda'))
    finally: F._ceu = era
    diz('raio 3 no mundo: só chovendo, uma vez a cada 30 dias, e a luta a encontra', 'não chove' in seco and 'guardado' in ok.lower() and 'já está' in de_novo and cheio and '30 dias' in tr and 'guardado' in volta.lower() and not estado.valida(estado.carrega()), (seco[:60], ok[:60], de_novo[:50], cheio, tr[:60], volta[:50]))
    E, eu = mundo(); E, iid = poe(E, eu, 'passagem'); pagina('passagem'); E = estado.carrega(); lid = E['gente'][eu]['lugar']; outro = next(k for k in E['lugares'] if k != lid and E['lugares'][k].get('nome')); so('marca'); meio = str(so('abre')); E = estado.carrega()
    bloco = (E['relogio']['dia'], E['relogio']['bloco']); estado.aplica(E, 'gera', [['pessoa', eu, 'lugar', 'poe', outro], ['pessoa', eu, 'mana', 'poe', 8]], texto='(segredo do Mestre) prova'); estado.grava(E); m2 = str(so('marca')); E = estado.carrega(); E['gente'][eu]['mana'] = 8; estado.grava(E)
    ab = str(so('abre')); E = estado.carrega(); foi = E['gente'][eu]['lugar'], E['gente'][eu].get('mana'); outra = str(so('abre')); E = estado.carrega()
    diz('passagem 3: duas marcas, um bloco cada; abre, leva a Mana toda, e só dali a 30 dias', 'faltam as duas' in meio and 'pronto' in m2 and foi == (lid, 0) and 'Nada mudou' in outra and (E['relogio']['dia'], E['relogio']['bloco']) != bloco and not estado.valida(E), (meio[:70], m2[:60], ab[:200], foi, outra[:60]))
    pag = [k for k in E['gente'][eu]['marca'].get('caderno', {}) if k == 'ess/passagem@foco']; diz('usar a lei escreve a página', bool(pag))
    # sorte e mente: o dado de ontem e o aprendido entram na ficha e saem dela
    E, eu = mundo(); E, iid = poe(E, eu, 'sorte'); estado.aplica(E, 'gera', V.usa_ef(E, iid, 'foco/sorte/3'), texto='(segredo do Mestre) prova'); dias = []
    for k in range(4): fi = {}; F._ficha(E, dict(E['gente'][eu], id=eu), fi); dias.append(bool(fi.get('vs_azar'))); E['relogio']['dia'] += 1
    diz('sorte 3: o dado se paga no dia seguinte, e só nele', dias == [False, True, False, False], dias)
    E, eu = mundo(); E, iid = poe(E, eu, 'mente'); E['gente'][eu]['marca']['vs_aprendido'] = dict(k='granizo', iid=iid); fi = dict(feiticos=['seta']); F._ficha(E, dict(E['gente'][eu], id=eu), fi); com = 'granizo' in fi['feiticos']
    estado.aplica(E, 'gera', [['item', iid, 'uso', 'poe', None]], texto='(segredo do Mestre) prova'); fi = dict(feiticos=['seta']); F._ficha(E, dict(E['gente'][eu], id=eu), fi); diz('mente 3: é dele enquanto o foco está na mão', com and fi['feiticos'] == ['seta'])


def _so(*a):
    import contextlib, io
    b = io.StringIO()
    try:
        with contextlib.redirect_stdout(b): r = V.comando(list(a))
        return b.getvalue().strip() or str(r)
    except SystemExit as x: return f'SAIU {x.code}'


def S_(): return dict(itens={}, tempo=[], L=[], r=1)


# ---------- 13. quem comanda de verdade, por dias ----------
def varre():
    E, eu = mundo(11); R = P._R; R.seed(9); erros = []; feito = collections.Counter(); recusas = []; ini = E['relogio']['dia']; NA = {e: 0 for e in TE.E_ORDEM}
    for i in range(90):
        E = estado.carrega()
        if E['gente'][eu]['estado'] != 'vivo': break
        if i % 9 == 0:
            for x in [k for k, v in E['itens']['itens'].items() if v.get('dono') == eu and v.get('uso') == 'foco']: estado.aplica(E, 'gera', [['item', x, 'uso', 'poe', None]], texto='(segredo do Mestre) prova')
            da(E, eu, 'foco', 5, 'foco', forma='cajado', nucleo_essencia=('raio', 'passagem', 'sorte', 'mente')[i // 9 % 4], nucleo_de='prova'); estado.grava(E)
        q = R.choice(('guarda', 'marca', 'marca', 'abre', 'abre', 'veste', 'caminho', 'entrega', 'come', 'lavra', 'dia', 'dia', 'lugar'))
        try:
            if q == 'dia':
                E['relogio']['dia'] += R.choice((2, 5, 11)); E['gente'][eu].update(fome=0, sede=0); E['gente'][eu]['mana'] = 8; estado.grava(E); ef = G.junta('bloco', E, eu, 'nada', 'chao'); 
                if ef: estado.aplica(E, 'gera', ef, texto='(segredo do Mestre) prova'); estado.grava(E)
                continue
            if q == 'lugar': E['gente'][eu]['lugar'] = R.choice(sorted(E['lugares'])[:3]); estado.grava(E); continue
            r = str(_so(*[q] + ([R.choice(sorted(E['gente'])[:9])] if q == 'entrega' else []))); feito[q] += 1
            if 'SAIU' in r:
                recusas.append(r)
                if any(__import__('re').search(rf'\b{e}\b', r) and e not in ('luz', 'água', 'elo') and not V.conhecida(E, eu, e) for e in TE.E_ORDEM): erros.append(f'{q}: a recusa diz a essência: {r[:100]}')
        except SystemExit as x: recusas.append(str(x.code))
        except Exception as x: erros.append(f'{q}: {x!r} {traceback.format_exc().splitlines()[-3].strip()}')
        ru = estado.valida(estado.carrega())
        if ru: erros.append(f'{q}: {ru[:2]}'); break
    E = estado.carrega(); diz(f'comandos de verdade por {E["relogio"]["dia"] - ini} dias, sem exceção nem campo recusado', not erros and E['relogio']['dia'] - ini > 60, erros[:3] or dict(feito))


# ---------- a força, em pares espelhados (a conta: provas_vestes_foco.par) ----------
par = P.par; TETO = P.TETO


def porta():
    """pela porta do jogador: a cerca que cai com o foco, e o `baixar` repetido"""
    import provas_vestes_porta as PO
    r = PO.quebrou(); diz('a cerca cai com o foco que a abriu, o registro o diz, e `fugir` se aceita', not r, r[:3])
    r = PO.baixar(); diz('`baixar` duas vezes é recusada sem mudar nada, e `vestes.py veste` diz a ordem', not r, r[:3])


def forca(n=1000, es=(), cats=(1, 2, 3, 4, 5)):
    for e in es or TE.E_ORDEM:
        for cat in cats: print(f'{e} {cat}: limpo {par(e, cat, n, "limpo"):+.1f} custa {par(e, cat, n, "custa"):+.1f} matéria {par(e, cat, n, "materia"):+.1f} (teto +{TETO[cat]})', flush=True)


if __name__ == '__main__':
    if sys.argv[1:2] == ['forca']: forca(int((sys.argv[2:] or [1000])[0]), [x for x in sys.argv[3:] if not x.isdigit()], [int(x) for x in sys.argv[3:] if x.isdigit()] or (1, 2, 3, 4, 5)); sys.exit()
    for fn in (nomes, dois_alvos, repetir, devolver, missao, ditos, firmeza, ensina, passivas, recusa, segredo, altas, leis, porta, varre):
        t = time.time()
        try: fn()
        except (Exception, SystemExit): traceback.print_exc(); diz(fn.__name__ + ' quebrou', False)
        if '-t' in sys.argv: print(f'   ({fn.__name__} {time.time() - t:.1f} s)')
    print(f'{len(RUINS)} falhas em {time.time() - T0:.0f} s'); sys.exit(1 if RUINS else 0)
