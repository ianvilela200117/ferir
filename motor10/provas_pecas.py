#!/usr/bin/env python3
"""O BANCO DA FASE 5a: AS PEÇAS DO MUNDO (MU1 a MU5: projeto/etapa_efeitos/DESENHO.md, a tabela da fase 5; a regra: projeto/etapa_pecas/regras_pecas.md, o capítulo 35).
Tudo roda em mundos gerados e em pastas de rascunho; a entrada de verdade, numa CÓPIA do mundo/: nada toca um save de verdade.
  MU1 as peças da história (a semente: mesma semente, mesmos efeitos; o teto, a porta, o tema no primeiro; sem cheio nem preço; o poder de lenda da Lendária para cima;
      a entrada: um evento, a segunda recusa, o mundo inteiro; na cópia do mundo/, a MESA quase não cresce)
  MU2 o tesouro (2.000 por categoria: a chance da categoria ±5 pontos; nunca apelão de regra; e a masmorra gerada depois da entrada)
  MU3 o rival que forja e o ferreiro do mundo (a obra pela Lei do Valor e pela faixa; o mundo escolhe pelo papel do dono ou pelo jeito de quem forjou)
  MU4 os preços (600 lutas no mundo de prova: o vidro parte-se em toda luta em que o dono cai e só nelas; a Sede anda um passo por luta em que acorda e nenhum sem ela;
      desce sem uso; a contrapeça quebra a maldição)
  MU5 os poderes de lenda (cada um no cenário dele, 2.000 lutas: de 20 a 40 pontos de vitória)
Uso: python3 provas_pecas.py [so=MU1,MU5] [lutas=2000]      (dentro do provas_mundo.py roda inteiro; o número do provas_mundo não muda os tamanhos, que são os do DESENHO)"""
import sys, os, io, copy, json, shutil, tempfile, contextlib, subprocess, random
import estado, tabelas as T, tabelas_efeitos as TE, tabelas_oficio as TO, tabelas_pecas as TP

AQUI = os.path.dirname(os.path.abspath(__file__))


def quieto(f, *a, **k):
    with contextlib.redirect_stdout(io.StringIO()): return f(*a, **k)


def recusa(f, *a, **k):
    try: quieto(f, *a, **k); return None
    except SystemExit as e: return str(e)


@contextlib.contextmanager
def rascunho():
    d = tempfile.mkdtemp(prefix='m10_pecas_'); velho = os.environ.get('MOTOR10_MUNDO'); os.environ['MOTOR10_MUNDO'] = d
    try: yield d
    finally:
        if velho is None: os.environ.pop('MOTOR10_MUNDO', None)
        else: os.environ['MOTOR10_MUNDO'] = velho
        shutil.rmtree(d, ignore_errors=True)


def mundo(s):
    import gera
    E, _ = quieto(gera.mundo, s); return E


def entra(E):
    import pecas
    return quieto(pecas.entrada, E)


def retrato(E, ks=('itens',)): return json.dumps({k: E[k] for k in ks}, sort_keys=True, ensure_ascii=False)
def sn(x): return 'sim' if x else 'NÃO'


# ---------- MU1 ----------
def mu1(sementes=30):
    import pecas, itens
    ruins = []; n = lendas = 0; difere = 0; temas = {}; poucos = 0
    for s in range(1, sementes + 1):
        E = mundo(s); sem = E['relogio']['semente']; L = E['itens']['itens']
        hist = sorted(i for i, it in L.items() if pecas.da_historia(it))
        if any(L[i].get('efeitos') for i in hist): ruins.append(f's{s}: a peça da história já tem efeito sem a entrada')
        antes = retrato(E)
        for i in hist:
            it = L[i]; t = pecas.tema(it['nome']); n += 1; temas[t] = temas.get(t, 0) + 1
            a = pecas.efeitos_da_semente(sem, it); b = pecas.efeitos_da_semente(sem, dict(copy.deepcopy(it), dono=None, onde='outro', id='i9999', historia=it['historia'][:1]))
            if a != b: ruins.append(f'{i}: a mesma semente deu outros efeitos'); continue
            if pecas.efeitos_da_semente(sem + 1000, it) != a: difere += 1
            lz = [e for e in a if e['chave'].startswith('lenda_')]; nos = [e for e in a if not e['chave'].startswith('lenda_')]
            prim = next((k for k in TP.TEMAS[t]['efeitos'] if pecas._cabe(k, it)), None)
            cabem = sum(1 for k in TE.EFEITOS if pecas._cabe(k, it)); poucos += cabem < TO.efeitos_max(it['cat'])
            if len(nos) != min(TO.efeitos_max(it['cat']), cabem): ruins.append(f"{i} {it['nome']}: {len(nos)} efeitos, o teto é {TO.efeitos_max(it['cat'])} e cabem {cabem}")
            if prim and (not nos or nos[0]['chave'] != prim): ruins.append(f"{i} {it['nome']}: o primeiro não é o do tema ({prim})")
            if len({e['chave'] for e in nos}) != len(nos): ruins.append(f'{i}: efeito repetido')
            for e in nos:
                if e.get('cheio') or e.get('emprestado') or e.get('vidro') or e['chave'] == 'sede' or TE.apelao_de_regra(e['chave']) or TE.escolhe_nao(e['chave']): ruins.append(f'{i}: {e} (cheio, preço ou apelão)')
                if TE.cabe(e['chave'], it['tipo'], it['cat'], it.get('familia')): ruins.append(f"{i}: {e['chave']} fora da porta")
            if (it['cat'] >= TP.LENDA_DESDE) != bool(lz) or (lz and lz[0]['chave'] != TP.lenda_de(t)): ruins.append(f"{i} {it['nome']}: o poder de lenda errado ({lz})")
            lendas += bool(lz)
            for e in a:
                x = itens.efeito_erro(dict(it, efeitos=[y for y in a if y is not e]), e, novo=True)
                if x: ruins.append(f'{i}: {e["chave"]}: {x}')
        if retrato(E) != antes: ruins.append(f's{s}: olhar a semente mudou o mundo')
        if s <= 6:                                          # a entrada: um evento; a segunda recusa; o mundo inteiro; duas cópias, a mesma entrada
            E2 = copy.deepcopy(E); n0 = len(E['_novos']); ev, _ = entra(E); evs = E['_novos'][n0:]
            if len(evs) != 1 or evs[0]['tipo'] != 'entrada': ruins.append(f's{s}: a entrada fez {len(evs)} eventos')
            if not recusa(entra, E): ruins.append(f's{s}: a segunda entrada não recusou')
            P = estado.valida(E)
            if P: ruins.append(f's{s}: o estado depois da entrada: {P[:2]}')
            entra(E2)
            if retrato(E2) != retrato(E): ruins.append(f's{s}: duas entradas do mesmo mundo deram outra coisa')
            if sum(1 for i in hist if E['itens']['itens'][i].get('efeitos')) != len(hist): ruins.append(f's{s}: peça da história sem efeito depois da entrada')
    mesa = _na_copia()
    certo = not ruins and n and difere > n // 2 and mesa[0]
    return [('MU1 AS PEÇAS DA HISTÓRIA: mesma semente, mesmos efeitos; cada peça com o teto de efeitos (ou todos os que cabem, se são menos), na porta, o tema do nome no primeiro; sem cheio nem preço; da Lendária para cima, o '
             'poder de lenda do tema (fora do teto); a entrada: um evento só, a segunda recusa, o estado inteiro, determinística; na cópia do mundo/, a MESA não cresce mais de 0,6 KB',
             f"{sementes} mundos, {n} peças da história ({lendas} com poder de lenda; os temas: {', '.join(f'{k} {v}' for k, v in sorted(temas.items()))}); "
             f"outra semente muda {difere} delas; {poucos} com menos que o teto (não cabem mais na porta: o amuleto) · {mesa[1]}" + (' · FALHAS: ' + ' | '.join(ruins[:4]) if ruins else ''), bool(certo))]


def _na_copia():
    """a entrada de verdade numa CÓPIA do mundo/ (pela linha de comando): roda, a segunda recusa, o estado inteiro; a MESA antes e depois (o turno.py abre, na cópia)"""
    orig = os.path.join(AQUI, 'mundo')
    if not os.path.exists(os.path.join(orig, 'relogio.json')): return True, 'sem mundo/ para copiar (a cópia não roda)'
    d = tempfile.mkdtemp(prefix='m10_pecas_copia_')
    try:
        cp = os.path.join(d, 'mundo'); shutil.copytree(orig, cp, ignore=shutil.ignore_patterns('saidas', 'lutas'))
        amb = dict(os.environ, MOTOR10_MUNDO=cp)
        roda = lambda *a: subprocess.run([sys.executable] + list(a), cwd=AQUI, env=amb, capture_output=True, text=True)
        if json.load(open(os.path.join(cp, 'mundo.json'), encoding='utf-8')).get('oculto', {}).get(TP.MARCO) is not None:
            r = roda('pecas.py', 'entrada'); return 'não roda duas vezes' in r.stderr + r.stdout, 'o mundo/ já passou pela entrada: a cópia recusa a segunda'
        a = roda('turno.py', 'abre'); r1 = roda('pecas.py', 'entrada'); r2 = roda('pecas.py', 'entrada'); v = roda('estado.py', 'valida'); b = roda('turno.py', 'abre')
        cresce = len(b.stdout.encode()) - len(a.stdout.encode()); saida = os.path.join(cp, 'saidas', 'entrada_pecas.txt')
        ok = a.returncode == 0 and r1.returncode == 0 and r2.returncode != 0 and 'inteiro' in v.stdout and b.returncode == 0 and cresce <= 600 and os.path.exists(saida)
        nl = open(saida, encoding='utf-8').read().count('\n') if os.path.exists(saida) else 0
        return ok, (f"na cópia do mundo/: a entrada {'rodou' if r1.returncode == 0 else 'QUEBROU: ' + (r1.stderr or r1.stdout)[-200:]}, a segunda {'recusou' if r2.returncode else 'NÃO RECUSOU'}, "
                    f"o estado {'inteiro' if 'inteiro' in v.stdout else 'TORTO: ' + v.stdout[-200:]}, a MESA {len(a.stdout.encode())} → {len(b.stdout.encode())} bytes ({cresce:+d}), a saída do Mestre {nl} linhas")
    finally: shutil.rmtree(d, ignore_errors=True)


# ---------- MU2 ----------
def mu2(n=2000):
    import pecas, masmorra, itens
    E = mundo(7); E['mundo']['oculto'][TP.MARCO] = E['relogio']['dia']; rs = random.Random(5200); ruins = []; linhas = []
    for cat in sorted(TP.TESOURO_CHANCE):
        com = 0
        for j in range(n):
            it = masmorra._peca(rs, cat, 'x'); novo = pecas.tesouro(E, it, f'banco|{cat}|{j}'); efs = novo.get('efeitos') or []
            if efs:
                com += 1
                if len(efs) != min(TP.TESOURO_EFEITOS[cat], TO.efeitos_max(cat)): ruins.append(f'cat {cat}: {len(efs)} efeitos')
                for e in efs:
                    if TE.apelao_de_regra(e['chave']) or e.get('cheio') or e.get('vidro') or e['chave'] == 'sede': ruins.append(f"cat {cat}: {e['chave']} (apelão ou preço)")
                    x = itens.efeito_erro(dict(novo, efeitos=[y for y in efs if y is not e]), e, novo=True)
                    if x: ruins.append(f"cat {cat}: {e['chave']}: {x}")
        p = 100 * com / n; alvo = 100 * TP.TESOURO_CHANCE[cat]; linhas.append(f"{T.CATS[cat]} {p:.1f}% (alvo {alvo:g}%)".replace('.', ','))
        if abs(p - alvo) > 5: ruins.append(f'{T.CATS[cat]}: {p:.1f}% contra {alvo:g}%')
    sem = copy.deepcopy(E['itens']['itens']['i0001']) if 'i0001' in E['itens']['itens'] else None
    E0 = mundo(7); fora = pecas.tesouro(E0, masmorra._peca(random.Random(1), 4, 'x'), 'sem')      # sem a entrada, a peça nasce como antes
    if fora.get('efeitos'): ruins.append('sem a entrada, o tesouro nasceu com efeito')
    # a masmorra gerada depois da entrada (o dado à parte: a forma dela é a mesma), e o estado inteiro
    with rascunho():
        Ea = mundo(8); Eb = copy.deepcopy(Ea); entra(Eb)
        viz = next(k for k, l in Ea['lugares'].items() if l.get('tipo') == 'vila')
        fa = masmorra.gera(Ea, 'cripta', 'a Masmorra do Banco', viz, niveis=3, cat=3); fb = masmorra.gera(Eb, 'cripta', 'a Masmorra do Banco', viz, niveis=3, cat=3)
        tira = lambda F: [[x for x in e if not isinstance(x, dict)] if e[:2] == ['item', 'nasce'] else e for e in F]
        forma = [e for e in fa if e[:2] != ['item', 'nasce']] == [e for e in fb if e[:2] != ['item', 'nasce']]
        pa = [e[2] for e in fa if e[:2] == ['item', 'nasce']]; pb = [e[2] for e in fb if e[:2] == ['item', 'nasce']]
        mesmas = [dict(a, efeitos=[]) == dict(b, efeitos=[]) for a, b in zip(pa, pb)] if len(pa) == len(pb) else [False]
        com_m = sum(1 for b in pb if b.get('efeitos')); estado.aplica(Eb, 'gera', fb, texto='a masmorra do banco'); P = estado.valida(Eb)
        if not forma or not all(mesmas): ruins.append('a masmorra depois da entrada mudou de forma')
        if P: ruins.append(f'a masmorra com o tesouro novo: {P[:2]}')
    return [('MU2 O TESOURO: a peça Rara ou melhor que nasce no tesouro sai com efeito pela chance da categoria (±5 pontos), um ou dois, nunca apelão de regra nem preço; sem a entrada, '
             'nasce como antes; a masmorra gerada depois da entrada tem a mesma forma e as mesmas peças (o dado do efeito é à parte), e o estado fica inteiro',
             f"{n} tesouros por categoria: {', '.join(linhas)} · a masmorra de prova: {len(pb)} peças, {com_m} com efeito" + (' · FALHAS: ' + ' | '.join(ruins[:4]) if ruins else ''), not ruins)]


# ---------- MU3 ----------
def mu3(sementes=6, por=10):
    import pecas, rivais, gente, oficio, itens
    ruins = []; obras = 0; nasc = {}; pelo = {'papel': 0, 'jeito': 0}; perdidas = 0; esc = 0; ferr_n = 0; ferr_perde = 0; ferr_esc = 0
    for s in range(1, sementes + 1):
        E = mundo(s); entra(E); rv = sorted(rivais.rivais(E))
        cap = next((k for k, l in E['lugares'].items() if l.get('tipo') == 'capital'), None)
        for j, pid in enumerate(rv[:por]):
            cat = 3 + j % 3; s0 = E['itens']['seq']
            estado.aplica(E, 'mestre', [['item', 'nasce', itens.item('nucleo', cat, 'núcleo do banco', dono=pid)]], texto='o banco: um núcleo')
            nid = f"i{s0 + 1:04d}"; pl = dict(alvo=nid)
            ferr = max((k for k, q in E['gente'].items() if q.get('papel') == 'ferreiro' and q['estado'] == 'vivo' and q['lugar'] == cap), key=lambda k: (E['gente'][k].get('maestria') or {}).get('forja', 0), default=None)
            emp = rivais.pecas_em_uso(E, pid); fo = next((x for x in emp if x.get('uso') == 'foco' and x.get('tipo') == 'foco'), None) if E['gente'][pid].get('tradicao') else None      # a peça que ele manda fazer é a que usa (o ferreiro anão só soma no metal: o arco não é)
            lei = pecas.obra(E, ferr, cat, cap, estado.sorte(E, f"rival|forja|{pid}|{nid}"), peca=fo or next((x for x in emp if x['tipo'] in ('arma', 'foco')), None))
            s1 = E['itens']['seq']; quieto(rivais._r_forja, E, pid, [], pl); obras += 1
            if E['itens']['seq'] == s1:
                perdidas += 1
                if lei['cat'] is not None: ruins.append(f'{pid}: a lei dava {lei["cat"]} e o núcleo se perdeu')
                continue
            it = E['itens']['itens'][f"i{s1 + 1:04d}"]; nasc[it['cat'] - cat] = nasc.get(it['cat'] - cat, 0) + 1
            if it['cat'] != lei['cat'] or it.get('teto_efeitos') != lei['teto']: ruins.append(f"{pid}: nasceu {it['cat']}/teto {it.get('teto_efeitos')}, a lei dava {lei['cat']}/{lei['teto']}")
            efs = it.get('efeitos') or []
            if len(efs) > (it.get('teto_efeitos') or 0): ruins.append(f'{pid}: {len(efs)} efeitos acima do teto')
            if it.get('efeitos_livres'): ruins.append(f"{pid}: sobraram {it['efeitos_livres']} por escolher")
            if efs:
                esc += 1; papel = TE.PAPEL_LUTA.get(E['gente'][pid].get('papel')); jt = oficio.jeito(E, ferr)
                lista = TE.RECEITA_PAPEL[papel] if papel else TE.JEITO_LUTA[jt]
                if efs[0]['chave'] in lista or not any(k in oficio.efeitos_que_cabem(dict(it, efeitos=[])) for k in lista): pelo['papel' if papel else 'jeito'] += 1
                else: ruins.append(f"{pid}: escolheu {efs[0]['chave']} fora do {'papel ' + papel if papel else 'jeito ' + jt}")
        # o ferreiro do mundo: a obra Comum pela lei, perdida leva o metal
        fs = sorted(k for k, q in E['gente'].items() if q.get('papel') == 'ferreiro' and q['estado'] == 'vivo')
        for k in fs[:4]:
            lid = E['gente'][k]['lugar']
            for _ in range(5):
                estado.aplica(E, 'mestre', [['estoque', lid, 'metal:0', 'soma', 3]], texto='o banco: metal')
                s1 = E['itens']['seq']; m0 = E['lugares'][lid]['estoque'].get('metal:0', 0)
                quieto(gente._q_forja, E, k, E['gente'][k], estado.sorte(E, f'banco|ferreiro|{k}|{ferr_n}')); ferr_n += 1
                if E['lugares'][lid]['estoque'].get('metal:0', 0) != m0 - 3: ruins.append(f'{k}: o metal não foi gasto')
                if E['itens']['seq'] == s1: ferr_perde += 1; continue
                it = E['itens']['itens'][f"i{s1 + 1:04d}"]
                if it.get('teto_efeitos') is None or it.get('feito_por') != k: ruins.append(f'{k}: a peça sem a faixa')
                if it.get('efeitos_livres'): ruins.append(f'{k}: sobraram por escolher')
                ferr_esc += bool(it.get('efeitos'))
        P = estado.valida(E)
        if P: ruins.append(f's{s}: {P[:2]}')
    # o mestre da capital com o núcleo Épico (a oficina do ferreiro do mundo: tabelas_pecas.OFICINA_MUNDO): 2.000 obras, o Épico de 25 a 45% (o Dia 310: a meta do Mestre do mundo; antes, 30 a 50%); e o jogador não ganha a tabela
    epico = 0; nmed = 2000; mundos = [mundo(s) for s in range(1, 5)]; sem_of = 0
    for i in range(nmed):
        E = mundos[i % len(mundos)]; cap = next(k for k, l in E['lugares'].items() if l.get('tipo') == 'capital')
        ferr = max((k for k, q in E['gente'].items() if q.get('papel') == 'ferreiro' and q['estado'] == 'vivo' and q['lugar'] == cap), key=lambda k: (E['gente'][k].get('maestria') or {}).get('forja', 0))
        r = random.Random(9100 + i); epico += pecas.obra(E, ferr, 3, cap, r)['cat'] == 3
        if i < 200:                                         # a mesma obra como se fosse o jogador: sem a oficina da tabela (as ferramentas dele são as do save)
            E['gente'][ferr]['jogador'] = True; sem_of += pecas.obra(E, ferr, 3, cap, random.Random(9100 + i))['cat'] == 3; E['gente'][ferr].pop('jogador')
    pe = 100 * epico / nmed; ps = 100 * sem_of / 200
    if not 25 <= pe <= 45: ruins.append(f'o mestre da capital chega ao Épico em {pe:.1f}% (a faixa: 25 a 45)')
    if ps >= pe: ruins.append('a oficina da tabela valeu para o jogador')
    return [('MU3 O RIVAL QUE FORJA (e o ferreiro do mundo): a obra pela Lei do Valor (os quatro dados e a soma do ferreiro da capital, com a oficina dele pela mão: tabelas_pecas.OFICINA_MUNDO) e pela faixa '
             '(o teto, os efeitos e os cheios da conta); o mestre da capital leva o núcleo Épico ao Épico em 25 a 45% das obras (2.000); '
             'perdida, o núcleo (ou o metal) se vai; o mundo escolhe sozinho, pelo papel do dono ou pelo jeito de quem forjou, e nada fica por escolher',
             f"o mestre da capital, núcleo Épico: Épico em {pe:.1f}% de {nmed} (sem a oficina, como o jogador sem ferramenta: {ps:.1f}% de 200) · ".replace('.', ',') +
             f"{obras} obras do rival: {perdidas} perdidas, as outras " + ', '.join(f"{'na categoria do núcleo' if d == 0 else f'{d:+d}'} {q}" for d, q in sorted(nasc.items())) +
             f"; {esc} com efeito, escolhidos pelo papel {pelo['papel']} e pelo jeito {pelo['jeito']} · o ferreiro do mundo: {ferr_n} obras, {ferr_perde} perdidas, {ferr_esc} com efeito"
             + (' · FALHAS: ' + ' | '.join(ruins[:4]) if ruins else ''), not ruins and obras > 0 and pelo['papel'] + pelo['jeito'] == esc and esc > 0)]


# ---------- MU4 ----------
def mu4(n=600):
    import ato, luta, oficio, maldicao, itens, provas_mundo as PM
    from pessoas import padrao, veste
    ruins = []; conta = dict(caiu=0, pe=0, partiu=0, sede=0, sem=0, passo=0, morto=0)
    with rascunho():
        E = quieto(PM.vila)
        arm = itens.item('armadura', 3, material='malha', dono='eu', efeitos=[dict(chave='couraca', vidro=True)])
        sw = itens.item('arma', 3, 'o Ferro do Rancor', familia='espada', dono='eu', efeitos=[dict(chave='sede')], sinete='eu')
        sw['maldita'] = oficio._sede(dict(rancor='zeca'), dict(tipo='arma'), 3, 1)
        quieto(estado.aplica, E, 'gera', [['item', 'nasce', arm], ['item', 'nasce', sw]], texto='o banco: o vidro e a Sede')
        va, vs = f"i{E['itens']['seq'] - 1:04d}", f"i{E['itens']['seq']:04d}"
        quieto(ato.vestir, E, 'eu', va); quieto(ato.vestir, E, 'eu', vs)
        m = (E['gente']['eu'].get('maldicoes') or [{}])[0]
        if m.get('nome') != 'a Sede' or m.get('anda') != 'uso': ruins.append(f'a Sede não pegou ao pôr em uso: {m}')
        D0 = luta.D; luta.semente(5400)
        try:
            for i in range(n):
                E1 = copy.deepcopy(E)
                S = luta.nova([estado.lutador(E1, 'eu')], [veste(padrao('o algoz', 10, moral='firme'), arma=('espada', 3), armadura=('malha', 3))], quieto=True); luta.corre(S)
                f = S['L'][0]; caiu = f['estado'] in ('caido', 'morto'); quieto(ato.luta_fecha, E1, S)
                tem = any(e.get('vidro') for e in E1['itens']['itens'][va].get('efeitos') or [])
                conta['caiu' if caiu else 'pe'] += 1; conta['partiu'] += not tem
                if tem == caiu: ruins.append(f"luta {i}: {'caiu e o vidro ficou' if caiu else 'de pé e o vidro partiu'}")
                if caiu and E1['itens']['itens'][va]['dur'][0] != 0: ruins.append(f'luta {i}: o vidro partiu e a peça não ficou com durabilidade 0')
                if E1['gente']['eu']['estado'] != 'vivo': conta['morto'] += 1; continue
                m1 = E1['gente']['eu']['maldicoes'][0]; d = m1['passo'] - m['passo']
                conta['sede' if f.get('sede_acesa') else 'sem'] += 1; conta['passo'] += d
                if d != (1 if f.get('sede_acesa') else 0): ruins.append(f"luta {i}: a Sede {'acordou' if f.get('sede_acesa') else 'dormiu'} e andou {d}")
                if f.get('sede_acesa') and m1.get('usada') != E1['relogio']['dia']: ruins.append(f'luta {i}: o dia da Sede não ficou')
                if i < 40 and estado.valida(E1): ruins.append(f'luta {i}: {estado.valida(E1)[:2]}')
        finally: luta.D = D0
        # sem uso, desce: 7 dias sem a Sede, um passo abaixo (a virada)
        E2 = copy.deepcopy(E); mid = m['id']; dia = E2['relogio']['dia']
        quieto(estado.aplica, E2, 'mestre', [['maldicao', 'eu', mid, 'passo', 2], ['maldicao', 'eu', mid, 'usada', dia - 8]], texto='o banco')
        p0 = E2['gente']['eu']['maldicoes'][0]['passo']; quieto(maldicao.virada, E2); desce = E2['gente']['eu']['maldicoes'][0]['passo'] - p0
        # a contrapeça: a arma Épica com sinete, na segunda mão, quebra; a Rara não; a sem sinete não
        def com(cat, sinete):
            E3 = copy.deepcopy(E); cp = itens.item('arma', cat, 'a contrapeça', familia='espada', dono='eu', **({'sinete': 'zeca'} if sinete else {}))
            quieto(estado.aplica, E3, 'gera', [['item', 'nasce', cp]], texto='o banco'); cid = f"i{E3['itens']['seq']:04d}"
            quieto(estado.aplica, E3, 'mestre', [['item', cid, 'uso', 'poe', 'arma2']], texto='o banco: a contrapeça na mão'); quieto(maldicao.confere, E3, 'eu')
            return E3
        E3 = com(3, True); quebrou = not E3['gente']['eu'].get('maldicoes') or all(x.get('quebrada') for x in E3['gente']['eu']['maldicoes'])
        quebrou = not [x for x in maldicao.minhas(E3['gente']['eu'])]; limpa = not E3['itens']['itens'][vs].get('maldita') and not any(e.get('chave') == 'sede' for e in E3['itens']['itens'][vs].get('efeitos') or [])
        fica_rara = bool(maldicao.minhas(com(2, True)['gente']['eu'])); fica_sem = bool(maldicao.minhas(com(3, False)['gente']['eu'])); P = estado.valida(E3)
        if desce != -1: ruins.append(f'7 dias sem a Sede: desceu {desce}')
        if not (quebrou and limpa and fica_rara and fica_sem) or P: ruins.append(f'a contrapeça: quebrou {quebrou}, a peça limpa {limpa}, a Rara segura {fica_rara}, a sem sinete segura {fica_sem}, {P[:1]}')
    certo = not ruins and conta['caiu'] > n // 10 and conta['pe'] > n // 10 and conta['sede'] > 20 and conta['sem'] > 20
    return [('MU4 OS PREÇOS: o vidro se parte em toda luta em que o dono cai, e só nelas (o efeito de vidro sai da peça); a Sede (o rancor) anda um passo por luta em que acorda e nenhum '
             'sem ela, e desce um a cada 7 dias sem uso; a contrapeça (a arma da mesma categoria, com sinete, na mão) quebra a maldição e a Sede sai da peça',
             f"{n} lutas: o dono caiu em {conta['caiu']} (o vidro partiu em {conta['partiu']}), de pé em {conta['pe']}; vivo depois: a Sede acordou em {conta['sede']} (andou {conta['passo']} passos), "
             f"dormiu em {conta['sem']}; 7 dias sem ela: {desce:+d}; a contrapeça: {'quebra' if quebrou and limpa else 'NÃO QUEBRA'} (a Rara e a sem sinete, não)" + (' · FALHAS: ' + ' | '.join(ruins[:4]) if ruins else ''), bool(certo))]


# ---------- MU5 ----------
def cena(k, n, seed=6100):
    """o cenário de cada poder (a vitória com o poder − 50; a mesma peça sem ele do outro lado ou no lugar dele): o duelo espelhado do banco (_pontos); as Cinzas e os Sete, o
    Lendário de 120 contra dez Únicos de 60 (o fogo que pula, os sete de uma vez); o Rei Velho, o guarda de escudo três contra três, guardando o do lado; o Silêncio, o clérigo
    contra o mago; a Última Noite, no escuro; o Juramento, contra quem ele jurou"""
    import provas as P
    from pessoas import padrao, veste
    C = P.C; fx = {'arma': {'lenda_' + k: True}}
    if k in ('cinzas', 'sete'):
        dez = P.varios(10, 60, C['unico'], C['unico'])
        um_ = lambda fx: (lambda: [veste(padrao('o um', 120, moral='firme', **({'fx_prova': fx} if fx else {})), arma=('espada', C['lendario']), armadura=('malha', C['lendario']), escudo=C['lendario'])])
        return P._delta(um_(fx), um_(None), dez, n, seed)
    if k == 'rei':
        return P._delta(lambda: [P._g('g1', {'escudo': {'lenda_rei': True}}, guarda='g2', moral='firme'), P._g('g2'), P._g('g3')], lambda: [P._g('g1', guarda='g2', moral='firme'), P._g('g2'), P._g('g3')],
                        lambda: [P._g('b1'), P._g('b2'), P._g('b3')], n, seed)
    if k == 'silencio':
        return P._delta(lambda: [P.clerigo('com', fx_prova=fx)], lambda: [P.clerigo('sem')], lambda: [P.mago('o mago')], n, seed)
    kw = dict(tempo=['escuro']) if k == 'noite' else {}
    return P._pontos(lambda: [P._g('com', fx, jurados=['sem'])], lambda: [P._g('sem')], n, seed, **kw)


def mu5(n=2000):
    res = {}
    for t in TP.TEMAS: res[t] = cena(t, n)
    fora = {t: v for t, v in res.items() if not 20 <= v <= 40}
    return [('MU5 OS PODERES DE LENDA: cada um, no cenário dele (o duelo espelhado; as Cinzas e os Sete, um contra dez; o Rei Velho, três contra três guardando o do lado; o Silêncio, '
             'contra o mago; a Noite, no escuro; o Juramento, contra quem ele jurou), de 20 a 40 pontos de vitória',
             f"{n} lutas cada: " + ', '.join(f"{TP.LENDAS[TP.lenda_de(t)]['nome']} {v:.1f}".replace('.', ',') for t, v in res.items()) + (f" · FORA: {sorted(fora)}" if fora else ''), not fora)]


def provas(n=None, so=None, lutas=2000):
    """as metas MU1 a MU5 (n: o número do provas_mundo, não usado: os tamanhos são os do DESENHO)"""
    res = []
    for k, f in (('MU1', mu1), ('MU2', mu2), ('MU3', mu3), ('MU4', mu4), ('MU5', lambda: mu5(lutas))):
        if so and k not in so: continue
        try: res += f()
        except SystemExit as e: res.append((k, f'QUEBROU: {e}', False))
    return res


def main():
    op = dict(x.split('=', 1) for x in sys.argv[1:] if '=' in x)
    so = op['so'].split(',') if op.get('so') else None
    print('O BANCO DA FASE 5a: AS PEÇAS DO MUNDO (MU1 a MU5)\n', flush=True)
    res = provas(so=so, lutas=int(op.get('lutas', 2000)))
    for nm, deu, passa in res: print(f"  {'passa' if passa else 'FALHA'}  {nm}: {deu}", flush=True)
    print(f"\n{sum(p for _, _, p in res)} de {len(res)} metas passam.")
    return all(p for _, _, p in res)


if __name__ == '__main__':
    import signal; hasattr(signal, 'SIGPIPE') and signal.signal(signal.SIGPIPE, signal.SIG_DFL)
    sys.exit(0 if main() else 1)
