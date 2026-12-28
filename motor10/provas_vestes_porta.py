#!/usr/bin/env python3
"""provas_vestes_porta.py — área 6: A PORTA DO JOGADOR, o ajudante das provas da área. A luta abre como o mundo a abre (`ato.luta_nova`: comecou=True, r=0), num mundo GRAVADO em pasta temporária,
com o personagem e as peças dele; roda por `ato.luta_roda`; e as opções se leem de `agora.linhas` / `agora.opcoes`, a tela de verdade. Quem importa já pôs MOTOR10_MUNDO numa pasta temporária."""
import contextlib, io, json, os, re, traceback
import estado, gera, cria, peso, itens, ato, agora, etapa_variedade, ganchos as G, tabelas as T

PASTA = os.environ['MOTOR10_MUNDO']
assert os.path.realpath(PASTA) != os.path.realpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'mundo')), 'as provas não tocam o save'
if 'longa' not in __import__('sys').argv[1:]:      # nas curtas a tela sai inteira, menos o ensaio de lutas que põe a chance ao lado de cada ordem (dez segundos de processador por turno; tem prova própria, provas_leitura.py). A `longa` roda com ele
    import leitura; leitura.conta = lambda S, f, ops, *a, **k: [o.update(conta=None) for o in ops] and ops or ops
_BASE = {}
AREA = ('chamar ', 'coro', 'larga capa', 'suspender', 'arriscar', 'poupar')


def calado(fn, *a, **k):
    with contextlib.redirect_stdout(io.StringIO()): return fn(*a, **k)


def _arqs(): return [os.path.relpath(os.path.join(d, n), PASTA) for d, _, L in os.walk(PASTA) for n in L]


def _le():
    """o mundo inteiro da pasta, com as lutas (que moram em lutas/)"""
    return {n: open(os.path.join(PASTA, n), 'rb').read() for n in _arqs()}


def _poe(foto):
    for n in _arqs():
        if n not in foto: os.remove(os.path.join(PASTA, n))
    for n, b in foto.items():
        os.makedirs(os.path.dirname(os.path.join(PASTA, n)), exist_ok=True)
        with open(os.path.join(PASTA, n), 'wb') as f: f.write(b)


def ev(E, efs): estado.aplica(E, 'gera', efs, texto='(segredo do Mestre) prova')


def mundo(semente=7, berco='torre', povo='humano'):
    """o mundo novo com a etapa e o personagem (o mago da torre), sem peça de veste, escudo, amuleto nem foco; gerado uma vez e reposto a cada chamada. Devolve (E, eu)"""
    chave = (semente, berco, povo)
    if chave not in _BASE:
        _poe({})
        E = gera.mundo(semente); E = E[0] if isinstance(E, tuple) else E
        b = next(i for i, x in enumerate(cria.bercos(E)) if x['molde'] == berco)
        calado(cria.nasce, E, povo, b, 'fio', 'Prova'); calado(peso.entrada, E); etapa_variedade.entra(E, frentes=('materiais', 'vestes'))
        eu = estado.eu(E)
        tira = [['item', x['id'], 'uso', 'poe', None] for x in E['itens']['itens'].values() if x.get('dono') == eu and x.get('uso') in ('veste', 'escudo', 'pescoco', 'foco')]
        if tira: ev(E, tira)
        estado.grava(E); _BASE[chave] = (_le(), eu)
    foto, eu = _BASE[chave]; _poe(foto); E = estado.carrega(); G.carrega()
    return E, eu


def da(E, eu, tipo, cat, uso, **mais):
    it = itens.item(tipo, cat, efeitos=[], **mais); it['dono'] = eu; iid = f"i{E['itens']['seq'] + 1:04d}"
    ev(E, [['item', 'nasce', it]] + ([['item', iid, 'uso', 'poe', uso]] if uso else [])); return iid


def foco(E, eu, ess, cat=5): return da(E, eu, 'foco', cat, 'foco', nome='cajado de prova', forma='cajado', nucleo_essencia=ess, nucleo_de='prova')


def tres(E, eu, ess, cat=2):
    """três peças da mesma essência: o coro"""
    da(E, eu, 'armadura', cat, 'veste', nome='gibão de prova', material='couro', cobre=['tronco'], liga_de=[ess]); da(E, eu, 'armadura', cat, 'veste', nome='capuz de prova', material='couro', cobre=['cabeça'], liga_de=[ess])
    da(E, eu, 'amuleto', cat, 'pescoco', nome='amuleto de prova', liga_de=[ess])


def roupa(E, eu, ess, cat=5): return da(E, eu, 'armadura', cat, 'veste', nome='gibão de prova', material='couro', cobre=['tronco'], liga_de=[ess])


def sabe(E, eu, ess, *usos):
    ev(E, [['pessoa', eu, f'marca.caderno.ess/{ess}@{u}', 'poe', dict(d=1, n=3, t='x')] for u in usos])


ALIADA = dict(nome='Bia', nivel=20, molde='mago', controla=False)
LOBOS = (dict(bicho='lobo', nome='lobo 1'), dict(bicho='lobo', nome='lobo 2'))


def abre(E, eu, inimigos=LOBOS, aliados=(ALIADA,), inicio='perto', mais=None):
    """a luta como o mundo a abre; devolve o nome do arquivo dela"""
    estado.grava(E)
    cen = os.path.join(PASTA, 'cena_prova.json')
    json.dump(dict(A=[dict(id=eu, controla=True)] + [dict(a) for a in aliados], B=[dict(b) for b in inimigos], inicio=inicio, **(mais or {})), open(cen, 'w'))
    E = estado.carrega(); calado(ato.luta_nova, E, cen, f"l{len(E['turno']['lutas'])}.json"); estado.grava(E)
    return E['turno']['lutas'][-1]['arq']


def le(arq): return json.load(open(estado.arq_abre(arq), encoding='utf-8'))


def escreve(arq, S): json.dump(S, open(estado.arq_abre(arq), 'w', encoding='utf-8'), ensure_ascii=False)


def roda(arq, ordens):
    E = estado.carrega(); r = calado(ato.luta_roda, E, arq, list(ordens)); calado(ato._contas, E, r); estado.grava(E); return r


def meu(S): return next(f for f in S['L'] if f['lado'] == 'A' and f.get('controla'))


def tela(S): return '\n'.join(agora.linhas(S))


def ordens_da_tela(S):
    """as ordens que a tela escreve como prontas para digitar, tal qual aparecem"""
    return [m.group(1) for l in agora.linhas(S) if l.startswith('  `') for m in [re.match(r'  `([^`]+)`', l)] if m]


def _formas(S, f, ordem):
    """a mesma ordem com todo nome que há na luta: se a tela disse "não agora" e uma destas é aceita, o verbo servia"""
    verbo = re.split(r' em | (?=[A-ZÀ-Ú])', ordem)[0].replace(' NOME', '').replace(' ALIADO e INIMIGO', '').strip()
    nomes = [x['nome'] for x in S['L'] if x['estado'] != 'fugiu']
    return [verbo] + [f'{verbo} em {a}' for a in nomes] + [f'{verbo} em {a} e {b}' for a in nomes for b in nomes if a != b]


def confere(arq, so_area=False):
    """a tela desta luta, do jeito que está: (1) toda ordem escrita é aceita por ato.luta_roda, digitada tal qual; (2) nenhuma opção da roupa que serve agora cai em "não agora";
    (3) nenhuma ordem leva a palavra NOME, ALIADO ou INIMIGO. Devolve a lista dos defeitos; o mundo volta a como estava"""
    foto = _le(); S = le(arq); ruins = []
    if S.get('fim'): return ruins
    f = meu(S) if any(x.get('controla') and x['estado'] == 'pe' for x in S['L']) else None
    if not f: return ruins
    for o in ordens_da_tela(S):
        if so_area and not o.startswith(AREA): continue
        if re.search(r'\b(NOME|ALIADO|INIMIGO|FEITIÇO)\b', o): ruins.append(f'ordem com buraco na tela: {o}')
        try: roda(arq, [f"{f['nome']}: {o}"])
        except SystemExit as x: ruins.append(f'tela oferece e a luta recusa: `{o}`: {x}')
        except Exception as x: ruins.append(f'`{o}` quebrou: {x!r} {traceback.format_exc().splitlines()[-3].strip()}')
        _poe(foto)
    ruins += so_o_que_serve(S, f)
    if not S['r']: ruins += rodada_zero(S, f)
    _poe(foto)
    return ruins


def so_o_que_serve(S, f):
    """opção da área em "não agora": o verbo da veste e o do foco só se escrevem se servem, e ali é sempre defeito (a tela e a recusa podem errar juntas; por isso não basta achar outra forma que passe). O coro sabido se mostra com o
    porquê; o porquê tem de ser dele, e nunca "ação desconhecida\""""
    ruins = []
    for o in agora.opcoes(S, f):
        if not str(o.get('k', '')).startswith('vs') or o['pode']: continue
        serve = next((t for t in _formas(S, f, o['ordem']) if agora.recusa(S, f, t) is None), None)
        if serve or o['k'] != 'vs:coro' or not o['porque'] or 'ação desconhecida' in o['porque']: ruins.append(f"rodada {S['r']}: a tela oferece e diz não agora: `{o['ordem']}` ({o['porque']})" + (f'; `{serve}` é aceita' if serve else ''))
    return ruins


def ofertas(S, f): return {o['k']: (o['ordem'], o['pode']) for o in agora.opcoes(S, f) if str(o.get('k', '')).startswith('vs')}


def rodada_zero(S, f):
    """antes da rodada 1 a ficha ainda não tem f['ess']: a tela e a recusa têm de ser as mesmas da mesma luta com a conta do corpo já escrita"""
    import vestes, vestes_foco, tabelas_vestes as TV, tabelas_vestes_foco as TF
    S2 = json.loads(json.dumps(S)); f2 = next(x for x in S2['L'] if x['nome'] == f['nome'])
    for x in S2['L']: vestes.refaz(S2, x)
    a, b = ofertas(S, f), ofertas(S2, f2); ruins = [f'rodada 0: com a conta do corpo escrita a tela muda: {k}: {a.get(k)} e {b.get(k)}' for k in sorted(set(a) | set(b)) if a.get(k) != b.get(k)]
    for t in [f'chamar {v}' for v in (*TV.VERBOS, *TF.VERBOS, 'veste', 'foco')] + [*TF.ANTES, 'coro', *(f'baixar {e}' for e in __import__('tabelas_essencias').E_ORDEM)]:
        x, y = agora.recusa(S, f, t), agora.recusa(S2, f2, t)
        if x != y: ruins.append(f'rodada 0: `{t}`: {x!r}; com a conta escrita: {y!r}')
    x, y = tela(S).split('\n'), tela(S2).split('\n')      # e o resto da tela: preço, conta, efeito
    if x != y: ruins.append(f'rodada 0: a tela muda com a conta escrita: {[(p, q) for p, q in zip(x, y) if p != q][:2] or (len(x), len(y))}')
    return ruins


# o que pode não estar na tela antes da rodada 1 e estar depois, com o porquê
SO_DEPOIS = dict(relampejo='não há turno a repetir', voltar='pede um golpe levado', trocar='ninguém anda antes da rodada 1', esperar='pede quem canalize', apagar='pede campo ou quem canalize', aprender='pede ter visto lançar', erguer='pede um morto',
                 devolver='pede um caído', correr='o golpe já passou', dizer='o dado já saiu', atar='pede dois de pé', juntos='pede alcance', guardar='pede Mana', marcar='a sombra desta casa', fechar='o lugar já fechado')


def primeira_rodada(arq):
    """as ofertas da rodada 0 e as da primeira parada depois dela: cada diferença tem de ter motivo escrito em SO_DEPOIS. Anda a luta"""
    S = le(arq); f = meu(S); a = ofertas(S, f); roda(arq, [f"{f['nome']}: segurar"]); S = le(arq)
    if S.get('fim') or meu(S)['estado'] != 'pe': return []
    b = ofertas(S, meu(S))
    return [f'some depois ou falta na rodada 0 sem motivo: {k}' for k in sorted(set(a) ^ set(b)) if k[3:] not in SO_DEPOIS and not k.startswith('vs:?') and not (k in a and k not in b)]


GENTE_DE_NOME = (dict(nome='Rui o Coxo', nivel=6, molde='guerreiro'), dict(nome='guarda da ponte e do rio', nivel=6, molde='guerreiro'), dict(nome='guarda da ponte', nivel=6, molde='guerreiro'))


def nomes():
    """as ordens de dois nomes da área, escritas como a tela as escreve e com o nome sem o artigo de dentro, contra gente de nome com artigo solto e com " e ": o par lido é o par escrito. Devolve os defeitos"""
    import luta; ruins = []; ns = [x['nome'] for x in GENTE_DE_NOME]
    for ess, uso, verbo, cat in (('sangue', 'foco', 'chamar atar em ', 5), ('elo', 'foco', 'chamar juntos em ', 5), ('fogo', 'foco', 'poupar em ', 5), ('fogo', 'coro', 'coro em ', 2), ('fogo', 'coro', 'coro ', 2)):
        E, eu = mundo(); dict(foco=foco, coro=tres)[uso](E, eu, ess, cat); sabe(E, eu, ess, uso); arq = abre(E, eu, inimigos=GENTE_DE_NOME, inicio='colado'); S = le(arq)
        eu_ = meu(S)['nome']; pares = [('Bia', b) for b in ns] if 'juntos' in verbo else [(a, b) for a in ns for b in ns if a != b]
        for a, b in pares:
            for x, y in ((a, b), (a.replace(' o ', ' '), b.replace(' o ', ' ')), (a.lower(), b.lower())):
                S2 = json.loads(json.dumps(S)); t = f'{verbo}{x} e {y}'
                if uso == 'coro': S2['tempo'] = []; next(o for o in S2['L'] if o['nome'] == a)['filetes'] = [[4, 3, 'fogo', False]]      # o coro do fogo passa o fogo de um corpo a outro, e a chuva o cala
                try: calado(luta.ordem, S2, f'{eu_}: {t}')
                except SystemExit as k: ruins.append(f'`{t}`: {k}'); continue
                f = meu(S2); queima = [o['nome'] for o in S2['L'] if o['nome'] in ns and any(y[2] == 'fogo' for y in o.get('filetes') or ())]      # o coro do fogo age na hora: quem arde agora diz quem foi lido
                lido = ([a] if a not in queima else []) + queima if uso == 'coro' else (f.get('vs_pre') or {}).get('nomes') if 'poupar' in verbo else ((S2['ordens'].get(eu_) or {}).get('ac') or [0, 0, None])[2]
                if lido != [a, b]: ruins.append(f'`{t}` foi lida como {lido}')
    return ruins


def entrada(semente):
    """a etapa entra num mundo novo em memória, com metade dos humanos de corpo miúdo (há gente dos dois corpos entre quem a entrada veste). Devolve o erro, ou None"""
    E = gera.mundo(semente); E = E[0] if isinstance(E, tuple) else E
    vestido = {x.get('dono') for x in E['itens']['itens'].values() if x.get('uso') == 'veste'}
    for i, (k, p) in enumerate(E['gente'].items()):
        if i % 2 and p.get('estado') == 'vivo' and p.get('povo') in (None, 'humano') and k not in vestido: p['povo'] = 'pequenino'
    try: etapa_variedade.entra(E, frentes=('materiais', 'vestes'))
    except (SystemExit, Exception) as x: return f'{semente}: {x!r}'[:200]
    bad = estado.valida(E)
    return f'{semente}: {bad[:2]}' if bad else None


PECA = dict(foco=foco, veste=roupa, coro=tres)
HUMANOS = dict(lobos=LOBOS, magos=(dict(nome='Bento Magro', nivel=4, molde='mago'), dict(nome='Ivo o Ruivo', nivel=4, molde='mago')), guerreiros=(dict(nome='Rui o Coxo', nivel=4, molde='guerreiro'), dict(nome='guarda da ponte e do rio', nivel=4, molde='guerreiro')))


def cena(uso, e, cat, pag, inimigos=LOBOS, rodadas=0, sorte=None):
    """uma luta aberta pela porta e conferida na rodada 0 e em cada parada, até `rodadas`. Entre uma e outra o personagem faz uma das ordens da área que a tela oferece (ou segura). Devolve os defeitos e em que rodada parou"""
    try: return _cena(uso, e, cat, pag, inimigos, rodadas, sorte)
    except SystemExit as x: return [f'a cena parou numa recusa que ninguém pediu: {x} {[l.strip() for l in traceback.format_exc().splitlines() if "line" in l][-4:]}'], -1


def _cena(uso, e, cat, pag, inimigos, rodadas, sorte):
    E, eu = mundo(); PECA[uso](E, eu, e, cat)
    if pag: sabe(E, eu, e, uso)
    arq = abre(E, eu, inimigos=inimigos, aliados=(dict(ALIADA, nivel=4),) if rodadas > 1 else (ALIADA,))
    if rodadas > 1:                                        # a luta comprida: a aliada fraca e muito PV em cada um (o cajado triplica o golpe a cada categoria), para haver rodada 4 a conferir
        S = le(arq)
        for x in S['L']: q = 8 * (3 ** cat if uso == 'foco' else 1); x['pv'] *= q; x['pvmax'] *= q
        escreve(arq, S)
    ruins = confere(arq, so_area=True)
    if rodadas and pag: foto = _le(); ruins += primeira_rodada(arq); _poe(foto)
    for n in range(3 * rodadas if rodadas > 1 else rodadas):      # há rodada com mais de uma parada: conta-se a rodada, com teto de paradas
        S = le(arq)
        if rodadas > 1 and S['r'] >= rodadas or S.get('fim') or not any(x.get('controla') and x['estado'] == 'pe' for x in S['L']): break
        f = meu(S); minhas = [o for o in ordens_da_tela(S) if o.startswith(AREA)]; o = sorte.choice(minhas) if minhas and sorte.random() < .5 else 'segurar'
        try: roda(arq, [f"{f['nome']}: {o}"])
        except SystemExit as x: ruins.append(f'`{o}`: {x}'); break
        except Exception as x: ruins.append(f'`{o}` quebrou: {x!r} {traceback.format_exc().splitlines()[-3].strip()}'); break
        ruins += [f"rodada {le(arq)['r']}: {x}" for x in confere(arq, so_area=True)]
    return ruins, le(arq)['r']


def _seca(fn):
    """a tabela seca: a "conta" do leitor não muda o que se aceita, e custa caro"""
    import leitura
    era = getattr(leitura, 'LIGADA', True); leitura.LIGADA = False
    try: return fn()
    finally: leitura.LIGADA = era


def varre_porta(uso):
    """as 24 essências no uso dado (foco, veste ou coro), sem e com a página, na luta aberta pela porta e na primeira parada depois: {cena: defeitos}. As categorias 2, 3 e 5 e os inimigos se repartem entre as essências (a varredura inteira é
    `python3 provas_vestes_porta.py longa`, em segundo plano). Só as cenas com defeito"""
    import tabelas_essencias as TE, random
    ruins = {}; R = random.Random(11)

    def vai():
        for i, e in enumerate(TE.E_ORDEM):
            for pag in (False, True):
                cat = 5 if not pag else (3, 5, 2)[i % 3]; quem = list(HUMANOS)[(i + pag) % 3]
                if r := cena(uso, e, cat, pag, HUMANOS[quem], int(pag and i % 2 == 0), R)[0]: ruins[f"{uso} {e} {cat} {quem}{' sabida' if pag else ''}"] = r[:3]
            if uso == 'foco' and (r := cena(uso, e, 2, True)[0]): ruins[f'{uso} {e} 2 sabida'] = r[:3]      # o foco Incomum, que é outra lista de verbos
    _seca(vai); return ruins


def longa(usos, rodadas=4):
    """a varredura inteira: cada uso, as 24 essências, categorias 2, 3 e 5, contra lobos, magos e guerreiros, com a página (e sem ela na 5), por 4 rodadas"""
    import tabelas_essencias as TE, random, collections
    n = 0; ruins = {}; parou = collections.Counter()

    def vai():
        nonlocal n
        for uso in usos:
            for e in TE.E_ORDEM:
                for cat in (2, 3, 5):
                    for quem, L in HUMANOS.items():
                        for pag in ((True, False) if cat == 5 and quem == 'lobos' else (True,)):
                            r, rod = cena(uso, e, cat, pag, L, rodadas, random.Random(f'{uso}{e}{cat}{quem}{pag}')); n += 1; parou[rod] += 1
                            if r: ruins[f'{uso} {e} {cat} {quem} {pag}'] = r; print(f"FALHA  {uso} {e} {cat} {quem}{' sabida' if pag else ''}: {r[:3]}", flush=True)
                print(f'   {uso} {e}: {n} lutas', flush=True)
    _seca(vai); print(f'{len(ruins)} falhas em {n} lutas; rodada em que cada uma parou: {dict(sorted(parou.items()))}'); return ruins


# ---------- as ordens que a tela escreve AGEM, e não só passam ----------
def tela_leitura(S):
    """a tela que a mesa lê (leitura.linhas, sem o ensaio de cada ordem): o texto inteiro"""
    import leitura; era = leitura.conta; leitura.conta = lambda S, f, ops, *a, **k: [o.update(conta=None) for o in ops] and ops or ops
    try: return '\n'.join(leitura.linhas(S))
    finally: leitura.conta = era


def escritas(txt):
    """[[a ordem], [a ordem, a que vai junto]...] como o texto da tela as escreve: "`A` e `B`" é um par"""
    return [[a] + ([b] if b else []) for a, b in re.findall(r'`([^`]+)`(?: e `([^`]+)`)?', txt)]


def _sem_acao(S, f): return [o for o in agora.opcoes(S, f) if str(o.get('k', '')).startswith('vs') and o['pode'] and o['preco'] in ('sem ação', 'sem gastar ação', '?')]


# o que o registro diz quando a voz pedida agiu mesmo (no turno em que se pediu)
AGE = {'suspender': r'segura o feitiço no ar', 'arriscar': r'a sorte (falhou|dobra)', 'poupar': r'manda o fogo poupar', 'chamar repetir': r'o tempo repete', 'chamar dizer': r'o dado estava dito', 'chamar aprender': r' aprende ',
       'chamar marcar': r'deixa a sombra', 'chamar ler': r' lê ', 'chamar sumir': r'deixa dito', 'chamar correr': r'amolece'}
LANCOU = r'(lança|canaliza|segura o feitiço no ar|a sorte falhou)'


def prepara(S, e):
    """o que falta na cena para a voz que só serve a certa hora: ter visto lançar (mente)"""
    if e == 'mente': S['vs_visto'] = [['Bia', 'granizo']]


JUNTO = [('foco', x, 5) for x in ('gelo', 'fogo', 'sorte', 'tempo', 'sombra', 'mente')] + [('veste', x, 5) for x in ('água', 'mente', 'passagem')] + [('coro', x, 2) for x in ('sorte', 'sangue')]


def junto(cenas=JUNTO):
    """o mago sem ordem nenhuma: cada opção da área que não gasta ação, digitada como a tela a escreve (a da leitura, que a mesa lê, e a da tabela seca), faz a voz agir E não lhe custa o turno: ele lança no mesmo turno. Devolve os defeitos"""
    ruins = []; vistos = set()
    for uso, e, cat in cenas:
        for pag in (True, False):
            E, eu = mundo(); PECA[uso](E, eu, e, cat)
            if uso != 'foco': da(E, eu, 'foco', 2, 'foco', nome='cajado liso', forma='cajado')      # quem luta de longe, sem ordem, segura onde está: é ele que perdia o turno
            if pag: sabe(E, eu, e, uso)
            arq = abre(E, eu, inicio='longe'); S = le(arq); prepara(S, e)
            for x in S['L']: x['pv'] *= 20; x['pvmax'] *= 20
            m = meu(S); m['feiticos'] = list(dict.fromkeys(list(m['feiticos']) + ['seta', 'lança-de-fogo', 'bola-de-fogo'])); m['mana'] = m['mana_max'] = 60; escreve(arq, S); foto = _le()
            for nome, txt in (('leitura', tela_leitura(S)), ('tabela', tela(S))):
                pares = escritas(txt); minhas = [o['ordem'] for o in _sem_acao(S, m)]
                for o in minhas:
                    par = next((p for p in pares if p[0] == o), None)
                    if par is None: ruins.append(f'{uso} {e}: `{o}` não está na tela ({nome})'); continue
                    if nome == 'tabela' and par in [p for p in escritas(tela_leitura(S)) if p[0] == o]: continue      # escrita igual: já se provou
                    try: roda(arq, [f"{m['nome']}: {x}" for x in par])
                    except SystemExit as x: ruins.append(f'{uso} {e}: {par}: {x}'); _poe(foto); continue
                    log = '\n'.join(le(arq)['log']); quer = next((r for k, r in AGE.items() if o.startswith(k)), None); vistos.add(o.split(' em ')[0])
                    if not re.search(re.escape(m['nome']) + r'.*' + LANCOU + '|' + LANCOU, '\n'.join(l for l in log.split('\n') if m['nome'] in l or 'segura o feitiço' in l or 'a sorte falhou' in l)): ruins.append(f"{uso} {e}{' sabida' if pag else ''} ({nome}): {par}: não lançou nada no turno")
                    if quer and not re.search(quer, log): ruins.append(f"{uso} {e} ({nome}): {par}: a voz não agiu")
                    _poe(foto)
    return ruins, sorted(vistos)


def sobra(usos=('foco', 'veste', 'coro'), es=None):
    """uma ordem da área com qualquer coisa a mais atrás é recusada inteira (o motor faz o mesmo com `segurar X`), sabida ou não: nada se engole calado. Devolve (os defeitos, quantas se provaram)"""
    import tabelas_essencias as TE; ruins = []; n = 0
    for uso in usos:
        for i, e in enumerate(TE.E_ORDEM):
            if es and e not in es: continue
            E, eu = mundo(); PECA[uso](E, eu, e, 2 if uso == 'coro' else 5)
            if i % 4 or uso == 'coro': sabe(E, eu, e, uso)
            arq = abre(E, eu, inicio='longe'); S = le(arq); prepara(S, e); m = meu(S)
            S['r'] = max(S['r'], 1)
            import vestes
            for x in S['L']: vestes.refaz(S, x)
            m['vs_sal'] = 3; m['vs_capa'] = dict(esconde=['x']); m['vs_cortes'] = ['legua', 'morder']
            if e == 'fogo': S['tempo'] = []; next(o for o in S['L'] if o['nome'] == 'lobo 2')['filetes'] = [[4, 3, 'fogo', False]]
            ordens = [o['ordem'] for o in agora.opcoes(S, m) if str(o.get('k', '')).startswith('vs') and o['pode']] + ['larga capa', 'chamar oferece braço']
            if e == 'tempo' and uso == 'foco': ordens += ['chamar guardar', 'chamar guardar seta se chegar lobo 1', 'chamar guardar escudo se me acertarem', 'chamar guardar escudo se eu cair']
            if uso != 'coro' and vestes._conhece_uso(m, uso, e): ordens += [f'baixar {e}']
            for o in dict.fromkeys(ordens):
                if agora.recusa(S, m, o) is not None: continue
                for x in (', lancar seta em lobo 1', ' xis', ' e lancar seta em lobo 1', ' lobo 1 e lobo 2 e Bia'):
                    n += 1
                    if agora.recusa(S, m, o + x) is None: ruins.append(f'`{o}{x}` foi aceita, e o que sobra se perde')
    return ruins, n


def quebrou():
    """a cerca (espinho 3) mora no foco: quebrado ou largado ele, a cerca cai, o registro o diz uma vez, e o que ela segurava se aceita"""
    ruins = []
    for e, verbo, ordem in (('espinho', 'chamar cercar', 'fugir'),):
        for modo in ('dur', 'mão'):
            E, eu = mundo(); foco(E, eu, e); sabe(E, eu, e, 'foco'); arq = abre(E, eu, inicio='longe'); S = le(arq)
            for x in S['L']: x['pv'] *= 20; x['pvmax'] *= 20
            escreve(arq, S); nm = meu(S)['nome']; roda(arq, [f'{nm}: {verbo}', f'{nm}: segurar']); S = le(arq); m = meu(S)
            if not S.get('vs_lugar'): ruins.append(f'{verbo} não abriu nada: {S["log"][-6:]}'); continue
            if ordem and agora.recusa(S, m, ordem) is None: ruins.append(f'{verbo}: com o foco inteiro `{ordem}` devia ser recusada')
            if modo == 'dur': S['itens'][m['foco']]['dur'][0] = 0
            else: m['foco'] = None
            escreve(arq, S); S = le(arq); m = meu(S)
            if ordem and (q := agora.recusa(S, m, ordem)): ruins.append(f'{verbo}, foco fora ({modo}): `{ordem}` recusada: {q}')
            roda(arq, [f'{nm}: segurar']); L = le(arq)
            if L.get('vs_lugar'): ruins.append(f'{verbo}, foco fora ({modo}): a zona ficou')
            if sum('cai' in l and 'foco' in l for l in L['log']) != 1: ruins.append(f'{verbo}, foco fora ({modo}): ninguém disse que caiu: {L["log"][-5:]}')
    return ruins


def gasto():
    """o texto, a tabela e a cobrança do [g] dizem o mesmo nas 24 essências, na veste e no foco: o texto diz que a peça racha se e só se a tabela a lista, e vestes.gasta tira durabilidade se e só se a tabela a lista. E o que o foco
    faz por ordem do jogador, na luta aberta pela porta, tira mesmo. Devolve os defeitos"""
    import vestes, vestes_foco as F, tabelas_essencias as TE, tabelas_vestes as TV, tabelas_vestes_foco as TF, inspect
    ruins = []; fonte = {'veste': inspect.getsource(vestes), 'foco': inspect.getsource(F)}
    for e in TE.E_ORDEM:
        for uso, tab in (('veste', TV.GASTA), ('foco', TF.GASTA_FOCO)):
            for n in (1, 2, 3):
                if uso == 'foco' and n not in TF.FOCO[e]: continue
                txt = vestes.texto_uso(e, uso, n) or ''; diz_ = bool(re.search(r'racha|gasta a peça', txt)); esta = (e, n) in tab
                if diz_ != esta: ruins.append(f"{uso} {e} {n}: o texto {'diz' if diz_ else 'não diz'} que gasta, e a tabela {'diz' if esta else 'não diz'}")
                S = _cena_gasto(uso, e, n); f = meu(S); k = vestes.peca(S, f, uso, e)
                if k is None: ruins.append(f'{uso} {e} {n}: a cena não tem a peça'); continue
                era = S['itens'][k]['dur'][0]; vestes.gasta(S, f, uso, e, n); tirou = era - S['itens'][k]['dur'][0]
                if bool(tirou) != esta: ruins.append(f"{uso} {e} {n}: vestes.gasta tira {tirou} de durabilidade, e a tabela {'manda' if esta else 'não manda'}")
                chama = re.search(rf"gasta\([^)]*'{uso}', '{e}', {n}\b", fonte[uso]) or uso == 'foco' and any(x['ess'] == e and x['n'] == n for x in TF.VERBOS.values())
                if esta and not chama: ruins.append(f'{uso} {e} {n}: está na tabela do gasto e o código nunca cobra')
    # pela porta: o poupar, que é o que nunca cobrava
    for k_, em in (('bola-de-fogo', ' casa {x}'),):
        E, eu = mundo(); foco(E, eu, 'fogo'); sabe(E, eu, 'fogo', 'foco'); arq = abre(E, eu, inicio='longe'); S = le(arq)
        for x in S['L']: x['pv'] *= 40; x['pvmax'] *= 40
        m = meu(S); m['feiticos'] = [k_]; m['mana'] = m['mana_max'] = 90; b = next(o for o in S['L'] if o['nome'] == 'Bia'); l = next(o for o in S['L'] if o['nome'] == 'lobo 1'); b['x'] = l['x']; b['feiticos'] = []; [x.setdefault('est', {}).update(preso=9) for x in S['L'] if x is not m]; escreve(arq, S); era = S['itens'][m['foco']]['dur'][0]
        roda(arq, [f"{m['nome']}: poupar em Bia", f"{m['nome']}: lancar {k_}{em.format(x=l['x'])}"]); L = le(arq); log = list(L['log'])
        foi = any('o fogo poupa Bia' in x for x in log); tirou = era - L['itens'][m['foco']]['dur'][0]; pede = -(-S['itens'][m['foco']]['dur'][1] * 12 // 100)
        if any('em Bia' in x for x in log) and not foi: ruins.append(f'poupar: {k_} queimou Bia')
        if foi and tirou < pede: ruins.append(f'poupar: {k_} poupou Bia, e o foco perdeu {tirou} (a lei pede {pede})')
        if not foi: ruins.append(f'poupar: {k_} não chegou a Bia: {log[-6:]}')
    return ruins


_CG = {}
def _cena_gasto(uso, e, n):
    """uma luta aberta pela porta (uma só, com roupa e foco) em que a peça do uso passa a ser da essência e, na categoria que fala no nível n (cópia nova a cada vez)"""
    import vestes
    if not _CG: E, eu = mundo(); roupa(E, eu, 'gelo'); foco(E, eu, 'gelo'); _CG['S'] = json.dumps(le(abre(E, eu)))
    S = json.loads(_CG['S']); f = meu(S)
    for it in S['itens'].values():
        if it.get('nome') == 'gibão de prova': it.pop('liga_de', None); it.update({'liga_de': [e], 'cat': {1: 1, 2: 3, 3: 5}[n]} if uso == 'veste' else {})
        if it.get('nome') == 'cajado de prova': it.pop('nucleo_essencia', None); it.update({'nucleo_essencia': e, 'cat': {1: 1, 2: 3, 3: 5}[n]} if uso == 'foco' else {})
    vestes.refaz(S, f); return S


CALADO = (('silêncio', 'chamar calar o lugar'), ('vazio', 'chamar abrir o vazio'), ('terra', None), ('peso', None), ('vida', None), ('silêncio', None), ('vazio', None), ('gelo', 'suspender'))


def nao_lanca(cenas=CALADO, pags=(True, False)):
    """toda opção de feitiço que a tela oferece (pode=True) sai mesmo quando se digita: dentro do lugar calado ou vazio que ele abriu, com o foco que não deixa saltar, abençoar, envenenar ou correr. E a que não dá diz o porquê: a
    recusa vem na ordem, antes do turno. Devolve os defeitos"""
    ruins = []; n = 0; TODOS = ['seta', 'faísca', 'escudo', 'bênção', 'passo-curto', 'cura', 'enxame', 'praga', 'lança-de-fogo', 'casca']
    for e, antes_ in cenas:
        for pag in pags:
            E, eu = mundo(); foco(E, eu, e)
            if pag: sabe(E, eu, e, 'foco')
            arq = abre(E, eu, inicio='longe'); S = le(arq); m = meu(S); nm = m['nome']
            for x in S['L']: x['pv'] = x['pv'] * 20 - 5; x['pvmax'] *= 20
            m['feiticos'] = [k for k in TODOS if k in __import__('tabelas_magia').FEITICOS]; m['mana'] = m['mana_max'] = 90; escreve(arq, S)
            if antes_ and antes_ != 'suspender': roda(arq, [f'{nm}: {antes_}', f'{nm}: segurar'])
            S = le(arq); m = meu(S); foto = _le(); al = [o for o in agora.opcoes(S, m) if o.get('magia') and str(o['ordem']).startswith('lancar ')]
            if antes_ and antes_ != 'suspender' and pag and not any(not o['pode'] for o in al): ruins.append(f'{e}: dentro do lugar calado a tela oferece todos os feitiços')
            for o in al:
                if not o['pode']: continue
                n += 1
                try: roda(arq, ([f'{nm}: suspender'] if antes_ == 'suspender' else []) + [f"{nm}: {o['ordem']}"])
                except SystemExit as x:
                    if antes_ != 'suspender' or 'suspende' not in str(x): ruins.append(f"{e}: `{o['ordem']}` recusada: {x}")      # o par que não casa (`suspender` e o escudo) é recusado inteiro, antes do turno: nada se perde
                    _poe(foto); continue
                L = le(arq); log = L['log']
                if any('não lança' in x and nm in x and 'segura o feitiço no ar' not in x for x in log): ruins.append(f"{e}{' sabida' if pag else ''}{' (' + antes_ + ')' if antes_ else ''}: `{o['ordem']}` oferecida, e: {next(x for x in log if 'não lança' in x and 'segura o feitiço no ar' not in x).strip()}")
                _poe(foto)
    return ruins, n


def baixar():
    """`baixar ESSÊNCIA` duas vezes: a segunda não muda nada e é recusada; e a tela de quem sabe diz a ordem"""
    ruins = []
    for uso, e in (('foco', 'gelo'), ('veste', 'vento')):
        E, eu = mundo(); PECA[uso](E, eu, e); sabe(E, eu, e, uso); arq = abre(E, eu, inicio='longe'); S = le(arq); nm = meu(S)['nome']
        import vestes
        if f'baixar {e}' not in tela(S) + calado(vestes.c_veste, estado.carrega(), []): ruins.append(f'{uso} {e}: nenhuma tela diz `baixar {e}`')
        roda(arq, [f'{nm}: baixar {e}', f'{nm}: segurar']); foto = _le()
        try: roda(arq, [f'{nm}: baixar {e}']); ruins.append(f'{uso} {e}: baixar duas vezes foi aceita')
        except SystemExit: pass
        if _le() != foto: ruins.append(f'{uso} {e}: a recusa mudou o mundo')
        _poe(foto)
    return ruins


def mudo_do_coro():
    """sem a página, os 24 coros dizem o mesmo: a mesma linha na tela e a mesma recusa da ordem. Devolve o conjunto do que se viu"""
    import tabelas_essencias as TE, luta, agora
    vistos = set()
    for e in TE.E_ORDEM:
        E, eu = mundo(); tres(E, eu, e); arq = abre(E, eu); S = le(arq); f = meu(S)
        op = tuple((o['nome'].split(' puxa')[0], o['ordem'], o['pode'], o.get('porque', '')) for o in agora.opcoes(S, f) if o['k'].startswith('vs'))
        T_ = json.loads(json.dumps(S))
        try: calado(luta.ordem, T_, f"{f['nome']}: coro"); r = 'aceita'
        except SystemExit as x: r = str(x.code)
        vistos.add((op, r))
    return vistos


if __name__ == '__main__':
    import sys, secrets, random
    if sys.argv[1:2] != ['longa']: sys.exit('use: MOTOR10_MUNDO=PASTA_TEMPORÁRIA python3 provas_vestes_porta.py longa [foco|veste|coro]   (o resto é ajudante das provas da área)')
    _R = random.Random(5); secrets.randbelow = lambda n: _R.randrange(n); secrets.choice = lambda x: _R.choice(x)
    sys.exit(1 if longa(sys.argv[2:] or ['foco', 'veste', 'coro']) else 0)
