#!/usr/bin/env python3
"""provas_porta.py — MOTOR 10: AS PROVAS DA PORTA (a equipe; o contrato: projeto/etapa_310/DESENHO_EQUIPE.md, seção 2; a regra: projeto/etapa_310/regra_porta.md).

PT1  O PRIMEIRO DIA: 33 nascimentos (os onze berços, as três builds, os seis povos). Cada um tem, no próprio dia: o pedido do fio com a pergunta aberta, uma missão ao alcance e um mato (ou
     masmorra) a até 2 blocos, uma loja com prata, e a casa onde come e dorme sem pagar. Nenhuma prata nasce, e a caça do quadro se vence mesmo (medida de novo, com outro dado).
PT2  O FIO: ouvir (1 bloco, a primeira camada, e o pedido fecha) · outro dia (o relógio do inimigo anda 1, e a pessoa espera) · mandar calar (anda 1, a opinião cai, e ela não conta) · calar a
     caixa vale "outro dia" · o que a rua conta não traz número nem o nome do inimigo.
PT3  O QUADRO DE PERTO: seis caçadas inteiras, com o dado de verdade, seguindo só o que a tela aconselha (morre quem a conta dizia que morria), pagas da bolsa de quem pediu · a colheita (comprar na
     loja e entregar não vale) · sem prata no lugar, a paga é casa, matéria ou ensino, e chega · a missão de um mato aparece, e se toma, no quadro da vila encostada nele.
PT4  A ENTRADA E O ARRABALDE: num mundo de antes, todo lugar de povo passa a ter mato ao lado, a prata é a mesma, a segunda vez é recusada; quem já tinha mato não ganha outro.
PT5  A FEIRA DA SEMANA: a loja vazia volta a 30% do que devia ter, ou ao que as bolsas dão; cada um gasta no máximo metade do que sobra do pão; nenhuma prata nasce.
PT6  A CASA DE QUEM O CRIOU: cama e prato sem pagar; com mágoa, com a pessoa longe ou morta, paga-se como sempre; o prato sai do celeiro.
PT7  O JORNAL: com prata, paga prata; sem prata, casa e comida, dito na tela; sem nada, a recusa vem antes do bloco.
PT8  A PORTA BATE: os doze moldes, por todos os caminhos (faz, falha, diz não, cala, falta): a chance da tela é a do dado, a história acaba com nome de gente, a memória pesa como deve, o estado é
     inteiro e a prata é a mesma.
PT9  A NOITE DE GUARDA: de dia é recusada; de noite abre uma luta de verdade, com bicho contado; ganha, paga e tira da contagem; perdida, a casa paga; e a chance dita é a que se mede.
PT10 A VEZ E O MUNDO (N dias, duas pessoas): alguém bate a cada 6 a 12 dias, contando junto com a encomenda, e nunca há dois pedidos abertos; nenhuma loja fica em zero mais de uma semana; nenhum
     dia sem missão ao alcance; o estado é inteiro e a prata é a mesma no fim.
PT11 O BEM PELO NOME: `mercado.py comprar poção de cura Comum` é `comprar cura:0 1`, pelo mesmo preço; todo bem que a loja negocia se diz pelo nome, com maiúscula, sem acento e no plural.
PT12 SEM O MARCO: num mundo onde a porta não entrou, nada disto acontece, e nada quebra.
PT14 A CONFERÊNCIA: o que ficou aberto com o personagem que morreu acaba, e o próximo não herda pedido nem conta de briga alheia; quem pediu e foi embora solta o pedido; não se larga quem está na
     estrada com ele; a Brecha passa pela porta; a linha do lugar não nega a cama que ele tem.
PT13 A TELA: em tudo o que estas provas ouviram do motor não há travessão, nome de código à mostra, chave vazia nem contração torta; e a porta ocupa no máximo uma linha da mesa.
Uso: python3 provas_porta.py [N] [save=PASTA] [so=PT1,PT8]      (N: os dias da PT10; sem ele, 60. save: os nascimentos e a batida numa CÓPIA daquele save, e não no mundo gerado)
"""
import contextlib, copy, io, json, os, random, re, shutil, sys, tempfile
_OP = dict(x.split('=', 1) for x in sys.argv[1:] if '=' in x) if __name__ == '__main__' else {}
PASTA = tempfile.mkdtemp(prefix='m10_porta_'); os.environ['MOTOR10_MUNDO'] = PASTA + '/mundo'      # nada se lê nem se grava no mundo de verdade
if _OP.get('save'): shutil.copytree(_OP['save'], PASTA + '/mundo')
else: os.makedirs(PASTA + '/mundo')
import tabelas as T, tabelas_mundo as M, tabelas_mercado as C, tabelas_porta as P
import turno, estado, gera, peso, cria, porta, batida, caixa, missoes, mercado, caca, fio, frentes, gente, ato, oficio, teste, encomendas, luta, bichos

POVOS = list(cria.POVOS); BERCO = 'forja caça guarda mercador templo nobre torre bruxa druida botica rua'.split()      # na ordem das letras do nascimento
TELA = []          # tudo o que o motor disse durante as provas (a PT13 lê)


def _ouve(x):
    if isinstance(x, str): TELA.append(x)
    elif isinstance(x, dict) and isinstance(x.get('texto'), str): TELA.append(x['texto'])
    elif isinstance(x, (list, tuple)): TELA.extend(y for y in x if isinstance(y, str))
    return x


def quieto(f, *a, **k):
    b = io.StringIO()
    with contextlib.redirect_stdout(b): x = f(*a, **k)
    if b.getvalue(): TELA.append(b.getvalue())
    return _ouve(x)


def recusa(f, *a, **k):
    """a frase da recusa, ou None se foi aceito"""
    try: quieto(f, *a, **k)
    except SystemExit as e: _ouve(str(e)); return str(e) or 'recusado'
    return None


def diz(f, *a, **k):
    """o que o motor diz, aceite ou recuse"""
    try: x = quieto(f, *a, **k); return x if isinstance(x, str) else x.get('texto', '') if isinstance(x, dict) else '\n'.join(x or [])
    except SystemExit as e: return 'RECUSA: ' + _ouve(str(e))


def _fim(nome, R, nota=''): mau = [k for k, v in R.items() if not v]; return (nome, f"{len(R)} conferidas" + (f' ({nota})' if nota else '') + (': ERRADO: ' + ' · '.join(mau[:8]) if mau else ''), not mau)
prata = mercado.prata_do_mundo
_B = {}


def _sem_porta(E):
    """o mesmo mundo como era antes da porta: sem o marco e sem os arrabaldes dela"""
    nomes = {n for n, _ in P.ARRABALDES}; fora = [k for k, l in E['lugares'].items() if l.get('tipo') == 'ermo' and any(l['nome'].startswith(n + ' ') for n in nomes)]
    for k in fora: E['lugares'].pop(k)
    for l in E['lugares'].values():
        if isinstance(l.get('vizinhos'), list): l['vizinhos'] = [v for v in l['vizinhos'] if v not in fora]
    E['mundo']['oculto'].pop(P.MARCO, None); return E


def base(marco=True):
    """o mundo da prova: gerado (com o fio, como o save), ou a cópia do save pedido; com a porta, ou como era antes dela"""
    if marco not in _B:
        if _OP.get('save'): E = copy.deepcopy(_B.setdefault('save', None) or _B.update(save=estado.carrega()) or _B['save'])      # (lido uma vez, antes de qualquer prova escrever na pasta)
        else: E = quieto(gera.mundo, 7)[0]; quieto(peso.entrada, E); E['_novos'] = []
        if not marco: _sem_porta(E)
        elif not porta.vale(E): quieto(porta.entrada, E)
        _B[marco] = E
    return copy.deepcopy(_B[marco])


def disco_em_branco():
    """outra pasta para o que vem a seguir: a luta de uma prova grava o registro do mundo dela, e a conta de outra (quantas cabeças, quanto colheu) não o pode ler"""
    os.environ['MOTOR10_MUNDO'] = tempfile.mkdtemp(dir=PASTA)


def nascido(i, j, marco=True):
    E = base(marco); quieto(cria.nasce, E, POVOS[(i * 3 + j) % len(POVOS)], i, 'fio', 'Prova', build='abc'[j]); return E, estado.eu(E)


def descansa(E, pid): p = E['gente'][pid]; p['corpo'] = dict(fome=0, sono=0, cansaco=0); p['pv'] = estado.pv_max(p); p['feridas'] = []
def anda(E, pid, dias):
    for _ in range(dias):
        if E['gente'][pid]['estado'] == 'vivo': descansa(E, pid); quieto(ato.esperar, E, pid, 6)


def alcance(E, pid): lid = E['gente'][pid]['lugar']; return [k for k, m in missoes.abertas(E).items() if (m['onde'] == lid or porta.tambem(E, m, lid)) and porta.alcanca(E, pid, m, lid)]
def _nome_de(i, j): return f"{BERCO[i]} {'abc'[j]}"


# ---------- PT1 ----------
def pt1():
    R = {}; n = dict(fio=0, missao=0, mato=0, loja=0, casa=0); faltas = []; blocos = []; brigas = []; cacadas = []; demais = []
    for i in range(11):
        for j in range(3):
            E = base(); p0 = prata(E); quieto(cria.nasce, E, POVOS[(i * 3 + j) % len(POVOS)], i, 'fio', 'Prova', build='abc'[j]); pid = estado.eu(E); lid = E['gente'][pid]['lugar']; quem = _nome_de(i, j); m = porta._m(E, pid)
            x = (E['mundo'].get('caixa') or {}).get(m.get('fio')) or {}; q = x.get('de'); F = fio.de(E, pid) or {}; per = [z for z in E['turno']['perguntas'] if z.get('caixa') == m.get('fio')]
            ok = bool(x) and x.get('fim') is None and E['gente'][q]['lugar'] == lid and E['gente'][q]['estado'] == 'vivo' and len(per) == 1 and sorted(x['opcoes']) == ['a', 'b', 'c'] and q not in (F.get('inimigos') or []) and F['camadas'][0]['quem'] == q
            perto = alcance(E, pid); dist = [caca.longe(E, missoes.todas(E)[k]['ermo']) for k in perto if missoes.todas(E)[k].get('ermo') in E['lugares']]
            mt = [caca.longe(E, v) for v in E['lugares'][lid].get('vizinhos') or [] if (E['lugares'].get(v) or {}).get('tipo') in ('ermo', 'masmorra')]
            feito = dict(fio=ok, missao=bool(perto) and (not dist or min(dist) <= 2), mato=bool(mt) and min(mt) <= 2, loja=E['lugares'][lid]['estoque'].get('prata', 0) > 0, casa=porta.lar(E, pid) is not None)
            for k, v in feito.items():
                n[k] += bool(v)
                if not v: faltas.append(f'{quem}: {k}')
            blocos += dist and [min(dist)]
            if estado.valida(E) or prata(E) != p0: faltas.append(f'{quem}: estado {estado.valida(E)[:1]}, prata {prata(E) - p0:+}')
            if i == 1: cacadas.append(any(missoes.todas(E)[k]['tipo'] == 'caça' for k in perto))
            for k in perto:
                z = missoes.todas(E)[k]; de_quantas = z.get('briga') and z.get('perto') and estado.especie(z['alvo'])['bando'][0]
                if de_quantas and z['n'] > P.CACA[z['alvo']][0][0]: demais += [quem] if porta._todo(*z['briga'], -(-z['n'] // de_quantas)) > P.MORRE_TODO + 0.011 else []
                if z.get('briga') and j == i % 3:      # a caça do quadro se mede de novo, com outro dado: a promessa da linha é a que a luta cumpre
                    v, mo = _mede(E, pid, z['alvo'], estado.especie(z['alvo'])['bando'][0], 300); brigas.append((quem, z['alvo'], z['briga'], v, mo))
    for k, t in (('fio', 'o pedido do fio, de alguém dali, com a pergunta aberta'), ('missao', 'uma missão ao alcance, com o mato dela a até 2 blocos'), ('mato', 'um mato ou masmorra a até 2 blocos'), ('loja', 'uma loja com prata'), ('casa', 'a casa onde não paga')):
        R[f'{t}: {n[k]} de 33'] = n[k] == 33
    R['nenhuma falta' + (f': {faltas[:6]}' if faltas else '')] = not faltas; R[f'quem nasce caçador acha caça no quadro do primeiro dia ({sum(cacadas)} de 3)'] = sum(cacadas) >= 2
    R['o pedido inteiro, briga a briga, não mata em mais de 12 de 100' + (f': {demais}' if demais else '')] = not demais
    ruim = [b for b in brigas if b[3] < b[2][0] - 0.11 or b[4] > b[2][1] + 0.08]; R[f'a caça do quadro é a que se vence ({len(brigas)} medidas de novo, com outro dado)' + (f': {ruim[:3]}' if ruim else '')] = not ruim
    return _fim('PT1 O PRIMEIRO DIA', R, f"33 nascimentos: fio {n['fio']}, missão ao alcance {n['missao']}, mato {n['mato']}, loja com prata {n['loja']}, casa {n['casa']}")


def _mede(E, pid, esp, n, k):
    """k encontros de caçada com outro dado, indo atrás do sangue, como a tela conta: (em quantos derruba todas, em quantos morre)"""
    return porta.mede_caca(porta.inteiro(E, pid), bichos.bando(esp, estado.sorte_fixa(E, f'prova|{esp}'), n=n), porta._rastro(E, pid, esp), k=k, semente=977)[:2]


def _briga(A, B, k, sozinho=False):
    """k lutas com outro dado: (vence, morre) o primeiro de A, comandado e só atacando (como a tela conta); `sozinho`: guiado pela cabeça do motor, que usa as habilidades, o fôlego e o recuo"""
    guarda = luta.D; luta.semente(977); v = m = 0
    try:
        for _ in range(k): S = luta.nova(copy.deepcopy(A), copy.deepcopy(B), quieto=True) if sozinho else porta.abre(A, B); luta.corre(S, interativo=False); v += S['fim'] == 'A'; m += any(f['estado'] == 'morto' and f['nome'] == A[0]['nome'] for f in S['L'] if f['lado'] == 'A')
    finally: luta.D = guarda
    return v / k, m / k


# ---------- PT2 ----------
def pt2():
    R = {}
    def comeca(): E, pid = nascido(0, 0); xid = porta._m(E, pid)['fio']; F = fio.de(E, pid); return E, pid, xid, E['mundo']['caixa'][xid]['de'], F, (lambda: frentes.todas(E)[F['frente']]['passo']), set(E['mundo'].get('noticias') or {})
    def rua(E, n0): return [z['texto'] for k, z in (E['mundo'].get('noticias') or {}).items() if k not in n0 and 'fio' in (z.get('tags') or [])]
    E, pid, xid, q, F, passo, n0 = comeca(); p0 = passo(); t0 = estado.agora(E); s = diz(caixa.responde, E, xid, 'a')
    R['ouvir gasta 1 bloco, abre a primeira camada e fecha o pedido'] = estado.agora(E) == t0 + 1 and fio.de(E, pid)['abertas'] == 1 and E['mundo']['caixa'][xid]['fim'] == 'a' and passo() == p0 and 'PRIMEIRA CAMADA' in s and not rua(E, n0)
    E, pid, xid, q, F, passo, n0 = comeca(); ant = dict(fio.de(E, pid)['antepassado'], feito='Brarku, dos meio-orcs, desceu à a Cripta dos Miraves e voltou com o que ninguém trouxe.'); E['mundo']['oculto'][fio.chave(pid)]['antepassado'] = ant; s = diz(caixa.responde, E, xid, 'a')
    R['a frase da crônica entra limpa na tela (saía "desceu à a Cripta ... trouxe.).")'] = 'desceu à Cripta dos Miraves e voltou com o que ninguém trouxe). O erro' in s      # (o jogador de guerra)
    E, pid, xid, q, F, passo, n0 = comeca(); p0 = passo(); t0 = estado.agora(E); op0 = gente.opiniao(E, q, pid)[0]; s = diz(caixa.responde, E, xid, 'b'); r = rua(E, n0); alheios = {E['gente'][k]['nome'] for k in F['inimigos'] if k in E['gente']}
    R['outro dia: nenhum bloco, o relógio do inimigo anda 1, a opinião não muda'] = estado.agora(E) == t0 and passo() == p0 + 1 and E['mundo']['caixa'][xid]['fim'] == 'b' and gente.opiniao(E, q, pid)[0] == op0
    R['a rua conta, com o nome dele, sem número e sem o nome do inimigo'] = len(r) == 1 and 'Prova' in r[0] and not re.search(r'\d', r[0]) and not any(x in r[0] for x in alheios)
    descansa(E, pid); s = diz(fio.investigar, E, pid); R['quem ficou para outro dia espera: `fio.py investigar` abre a camada'] = fio.de(E, pid)['abertas'] == 1
    E, pid, xid, q, F, passo, n0 = comeca(); p0 = passo(); op0 = gente.opiniao(E, q, pid)[0]; diz(caixa.responde, E, xid, 'c'); s = recusa(fio.investigar, E, pid) or ''
    R['mandar calar: o relógio anda 1, a opinião cai 1, e ela não conta enquanto dura a mágoa'] = passo() == p0 + 1 and gente.opiniao(E, q, pid)[0] == op0 - 1 and fio.de(E, pid)['abertas'] == 0 and bool(s)
    E, pid, xid, q, F, passo, n0 = comeca(); p0 = passo(); anda(E, pid, P.FIO_PRAZO + 2); R['calar a caixa vale "outro dia"'] = E['mundo']['caixa'][xid]['fim'] == 'b' and passo() >= p0 + 1
    E, pid, xid, q, F, passo, n0 = comeca(); diz(fio.investigar, E, pid); R['quem vai ouvir pela porta de sempre fecha o pedido também'] = E['mundo']['caixa'][xid]['fim'] == 'a' and fio.de(E, pid)['abertas'] == 1
    E, pid, xid, q, F, passo, n0 = comeca(); estado.aplica(E, 'mestre', [['pessoa', q, 'estado', 'poe', 'morto']], texto='a prova'); anda(E, pid, 1); R['quem ia contar morreu: o pedido se fecha sozinho'] = E['mundo']['caixa'][xid]['fim'] == 'b' and not estado.valida(E)
    de_fora = 0
    for i in range(11): E, pid = nascido(i, 1); c = fio.de(E, pid)['camadas'][0]; de_fora += bool(c.get('ouviu')); R[f"{BERCO[i]}: a frase do berço"] = any(E['mundo']['caixa'][porta._m(E, pid)['fio']]['pede'] == f'um bloco da sua atenção: {v} e disse: "{d}"' for v, d in P.RECONHECE[BERCO[i]])
    R[f'a história que veio de outra boca diz de quem veio ({de_fora} de 11)'] = de_fora == 0 or 'ouviu de' in ' '.join(TELA)
    # (a conferência) o elfo de 81 anos ouvia que a mulher de 45 viera "antes de você nascer"
    E, pid = nascido(0, 0); k, q = [z for z in E['gente'] if z != pid and E['gente'][z]['estado'] == 'vivo'][:2]; c = dict(quem=k, ouviu=q); ids = lambda eu, a, b: [E['gente'][z].__setitem__('idade', n) for z, n in ((pid, eu), (k, a), (q, b))] and porta.de_quem(E, c)
    R['"antes de você nascer" só na boca de quem é mais velho que ele'] = 'antes de você nascer' in ids(20, 45, 50) and all('antes de você nascer' not in ids(*z) and 'há muitos anos' in ids(*z) for z in ((81, 45, 34), (36, 60, 34), (20, 25, 60)))
    return _fim('PT2 O FIO', R)


# ---------- PT3 ----------
def _acha(f, vale=lambda r: r):
    """o primeiro nascido (pelos berços e builds) que serve: (E, pid, r)"""
    for i in range(11):
        for j in range(3):
            E, pid = nascido(i, j); r = f(E, pid)
            if vale(r): return E, pid, r
    return None, None, None


LUTAS = []         # em quantas paradas cada luta de caça das provas acabou


def _ate_o_fim(E, pid, ordens):
    """roda a luta aberta da caçada até ela acabar, parada a parada. (o robô rodava uma vez a de quem investe, parava no meio, e a prova inteira caía mais adiante com "há uma luta aberta")"""
    n = 0
    while (caca.saida(E['gente'][pid]) or {}).get('fase') == 'luta' and n < 200: n += 1; diz(caca.luta_roda, E, pid, ordens)
    LUTAS.extend([n] * bool(n))


def _briga_toda(E, pid):
    """ataca o que apareceu, com a ordem que a tela cita e mais nada, e vai atrás do sangue do que foge ferido, até acabar"""
    p = E['gente'][pid]; o = [f"{p['nome']}: {porta.ordem_simples(porta.inteiro(E, pid))}"]; diz(caca.atacar, E, pid)
    for _ in range(12):
        s = caca.saida(E['gente'][pid])
        if not s or E['gente'][pid]['estado'] != 'vivo': break
        if s['fase'] == 'luta': _ate_o_fim(E, pid, o)
        elif s['fase'] == 'procura' and s.get('sangue'): diz(caca.sangue, E, pid)
        elif s['fase'] == 'encontro' and s['encontro'].get('perseguiu'): diz(caca.atacar, E, pid)
        else: break


def _caca_ate(E, pid, er, esp, feito, vezes=40):
    """caça como quem joga: só briga com o bando pequeno, segue o sangue, e volta para casa; descansado a cada saída. Devolve (os encontros que o rastro deu, em quantos o bando caiu inteiro)"""
    nb = estado.especie(esp)['bando'][0]; n = caiu = 0; ha = lambda: caca.bichos_de(E, er).get(esp, 0)
    for _ in range(vezes):
        if feito() or E['gente'][pid]['estado'] != 'vivo': break
        while E['relogio']['bloco'] in M.ESCUROS: quieto(ato.esperar, E, pid, 1)
        descansa(E, pid); diz(caca.sair, E, pid, er, esp)
        for _ in range(60):                                 # (a equipe, a estrada) a briga comprida também acaba antes da volta: a missão já não se entrega de dentro do mato
            s = caca.saida(E['gente'][pid])
            if not s or s['fase'] != 'encontro' or feito(): break
            e = s['encontro']; h = ha()
            if e['especie'] != esp or e['n'] > nb: diz(caca.deixar, E, pid)
            else: _briga_toda(E, pid); rastreou = e['viu'] == 'caçador'; n += rastreou; caiu += rastreou and h - ha() >= e['n']
            _ate_o_fim(E, pid, [])                          # (o que não quis deixar passar investe)
        if E['gente'][pid]['estado'] == 'vivo' and caca.saida(E['gente'][pid]): diz(caca.volta, E, pid)
    return n, caiu


def pt3():
    R = {}; daqui = lambda tipo: lambda E, pid: next((k for k in alcance(E, pid) if missoes.todas(E)[k].get('perto') and missoes.todas(E)[k]['tipo'] == tipo and not missoes.todas(E)[k].get('troca') and missoes.todas(E)[k]['de'] in E['gente']), None)
    # a caça, do quadro à paga: seis caçadas inteiras, com o dado de verdade, seguindo só o que a tela aconselha (de dia, descansado, o bando maior deixado ir)
    vez = []
    for i, j in ((1, 0), (1, 1), (2, 0), (8, 0), (1, 2), (2, 2), (6, 0), (10, 0)) + tuple((i, j) for i in range(11) for j in range(3)):
        E, pid = nascido(i, j); mid = daqui('caça')(E, pid); vez += [(E, pid, mid)] if mid else []
        if len(vez) == 2: break
    feitas = mortes = achou = caiu = venceu = 0; promessa = []; diz_que = []; erros = []
    for r in range(6 if vez else 0):
        E, pid, mid = copy.deepcopy(vez[r % len(vez)]); E['relogio']['semente'] = f"{E['relogio']['semente']}|{r}"; m = missoes.todas(E)[mid]; p0 = prata(E); promessa.append(porta._todo(*m['briga'], -(-m['n'] // estado.especie(m['alvo'])['bando'][0]))); s = diz(missoes.toma, E, pid, mid)
        if any(x not in s for x in (f"caca.py sair {m['ermo']} alvo={m['alvo']}", 'indo atrás do sangue, você', 'morre em', 'caca.py deixar', 'que foge não conta', '`caca.py sangue`')): erros.append('ao tomar, a mesa não disse o comando, a conta da briga e o que fazer com a que foge')
        if not recusa(missoes.entrega, E, pid, mid): erros.append('entregou sem caçar')
        feito = lambda: missoes.confere(E, mid, pid)[0]; x = _caca_ate(E, pid, m['ermo'], m['alvo'], feito); achou += x[0]; caiu += x[1]; diz_que += [m['briga'][0]] * x[0]
        if E['gente'][pid]['estado'] == 'vivo' and missoes.todas(E)[mid]['estado'] == 'falhou': venceu += 1; tarde = recusa(missoes.entrega, E, pid, mid) or ''; erros += [] if 'o prazo dela era o Dia' in tarde else [f'a entrega fora do prazo diz: {tarde}']; continue      # (o dado) quem se feriu muito e passou dos dez dias não é erro da paga: a prova caía assim, uma vez em cada quinze caçadas
        if E['gente'][pid]['estado'] == 'vivo' and feito():
            b0, a0 = E['gente'][pid]['moedas'], E['gente'][m['de']]['moedas']; diz(missoes.entrega, E, pid, mid); feitas += 1
            if E['gente'][pid]['moedas'] != b0 + m['paga'] or E['gente'][m['de']]['moedas'] != a0 - m['paga'] or missoes.todas(E)[mid]['estado'] != 'cumprida': erros.append('a paga não saiu da bolsa de quem pediu')
        mortes += E['gente'][pid]['estado'] != 'vivo'
        if prata(E) != p0 or estado.valida(E): erros.append(f'prata {prata(E) - p0:+}, estado {estado.valida(E)[:1]}')
    R['a caça do quadro: a mesa diz o comando e a conta da briga, não se entrega sem caçar, e a paga sai da bolsa de quem pediu' + (f': {erros[:3]}' if erros else '')] = bool(vez) and not erros
    c = [_briga([porta.inteiro(E, pid)], bichos.bando('corça', estado.sorte_fixa(E, 'prova|corça'), n=2), 80, x) for E, pid in (nascido(1, 0), nascido(1, 1), nascido(3, 0), nascido(6, 0), nascido(10, 0)) for x in (False, True)]; so_ataca, usa = ([sum(y[z] for y in c[w::2]) / 5 for z in (0, 1)] for w in (0, 1))
    R[f'quem usa mais do que só `atacar` se sai melhor, como a tela diz (cinco pessoas contra duas corças: de {100 * so_ataca[0]:.0f} a {100 * usa[0]:.0f} de vitória, de {100 * so_ataca[1]:.0f} a {100 * usa[1]:.0f} de morte)'] = usa[0] > so_ataca[0] and usa[1] < so_ataca[1]
    ma, pm = nascido(6, 0); A = porta.inteiro(ma, pm); S = luta.nova([dict(A, controla=True)], bichos.bando('corça', estado.sorte_fixa(ma, 'prova|corça'), n=1), quieto=True); o = porta.ordem_simples(A); R[f'a ordem que a tela cita (`{o}`) é uma ordem que a luta aceita, e a conta diz com que foi medida'] = o == 'lancar seta sempre' and 'só lançando seta e indo atrás do sangue, você a derruba em' in porta.aviso(ma, pm, 'corça') and porta.so_faz(E['gente'][pid]) == 'só atacando' and not recusa(luta.ordem, S, f"{A['nome']}: {o}") and f'`{o}`' in porta.aviso(ma, pm, 'corça') and f'`caca.py luta "{A["nome"]}: {o}"`' in porta.aviso(ma, pm, 'corça') and 'caca.py luta' not in porta.aviso(E, pid, 'corça')
    R[f'seis caçadas inteiras: {feitas} feitas e {mortes} mortes, onde a conta da tela esperava {sum(promessa):.1f}'] = feitas >= 2 and mortes <= sum(promessa) + 3
    R[f'dos {achou} encontros que o rastro deu, em {caiu} a fera caiu: a tela esperava {sum(diz_que):.1f}'] = achou >= 4 and caiu >= sum(diz_que) - 2.6 * max(1, sum(x * (1 - x) for x in diz_que)) ** 0.5
    R[f'toda luta de caça chega ao fim, com a ordem da tela ou sem ordem nenhuma ({len(LUTAS)} lutas, até {max(LUTAS, default=0)} paradas)'] = bool(LUTAS) and max(LUTAS) < 200
    if vez: E, pid, mid = copy.deepcopy(vez[0]); m = missoes.todas(E)[mid]; diz(missoes.toma, E, pid, mid); E['relogio']['dia'] = m['prazo'] + 1; missoes.virada(E); R['a missão que passou do prazo, na entrega, diz que o prazo passou'] = f"o prazo dela era o Dia {m['prazo']}" in (recusa(missoes.entrega, E, pid, mid) or '')
    # a colheita
    E, pid, mid = _acha(daqui('entrega')); m = missoes.todas(E)[mid]; F = copy.deepcopy(E); F['relogio']['dia'] = m['prazo']; F['relogio']['bloco'] = 5; ev = F['relogio']['eventos']; s = recusa(missoes.toma, F, pid, mid) or ''
    ok = 'não dá mais tempo' in s and F['relogio']['eventos'] == ev and 'tomou' in diz(missoes.toma, F, pid, mid, True); G = copy.deepcopy(E); d = caca.longe(G, m['ermo']); G['relogio']['dia'] = m['prazo'] - (2 * d + 6) // 6; ok = ok and 'tomou' in diz(missoes.toma, G, pid, mid)      # (o jogador de ofício)
    R['a missão que já não cabe no prazo é recusada com a conta, antes de custar a fama; a que ainda cabe se toma'] = ok
    E, pid, mid = _acha(daqui('entrega')); m = missoes.todas(E)[mid]; diz(missoes.toma, E, pid, mid); E['gente'][pid]['carga'][m['alvo']] = m['n']; s = recusa(missoes.entrega, E, pid, mid) or ''
    R['levar o comprado não é colher: a entrega é recusada, e a mesa diz quanto ele colheu'] = 'colheu 0' in s; E['gente'][pid]['carga'].pop(m['alvo'])
    for _ in range(12):
        if missoes.confere(E, mid, pid)[0]: break
        descansa(E, pid); diz(caca.coletar, E, pid, m['alvo'], m['ermo'], 4)
        E['gente'][pid]['marca'].pop('caca', None)      # (a volta para casa não é o que esta conta mede: ele pode ter parado com um bicho à frente)
    F = copy.deepcopy(E); F['gente'][pid]['marca']['caca'] = dict(ermo=m['ermo']); s = recusa(missoes.entrega, F, pid, mid) or ''; R['do meio do mato, com a saída aberta, não se entrega nada'] = 'a saída está aberta' in s and missoes.todas(F)[mid]['estado'] == 'tomada' and F['gente'][pid]['moedas'] == E['gente'][pid]['moedas']
    b0, a0, p0 = E['gente'][pid]['moedas'], E['gente'][m['de']]['moedas'], prata(E); s = diz(missoes.entrega, E, pid, mid); R['a colheita da mão dele se paga'] = E['gente'][pid]['moedas'] == b0 + m['paga'] and E['gente'][m['de']]['moedas'] == a0 - m['paga'] and prata(E) == p0
    # o lugar sem prata
    import random
    tipos = {}
    for i, j in ((0, 0), (1, 0), (4, 0), (6, 1), (9, 0), (10, 1), (3, 2), (5, 0)):
        E, pid = nascido(i, j); lid = E['gente'][pid]['lugar']; longe = next(k for k in E['lugares'] if k != lid and E['lugares'][k].get('tipo') in M.POVOADOS and k not in porta.a_um_dia(E, lid)); ef = []; tot = 0; p0 = prata(E)
        for k in porta._moradores(E, lid): v = E['gente'][k]['moedas']; ef.append(['pessoa', k, 'moedas', 'soma', -v]); tot += v
        v = E['lugares'][lid]['estoque'].get('prata', 0); ef += [['estoque', lid, 'prata', 'soma', -v], ['estoque', longe, 'prata', 'soma', tot + v]] + [['mundo', 'missoes', k, 'estado', 'poe', 'venceu'] for k, z in missoes.abertas(E, lid).items()]
        if i % 2: ef.append(['pessoa', porta._m(E, pid)['criou'], 'lugar', 'poe', longe])      # e, em metade deles, sem a casa de quem o criou (a paga em casa só vale a quem não tem onde ficar)
        estado.aplica(E, 'mestre', [x for x in ef if x[-1] != 0], texto='a prova: um lugar sem uma moeda')
        mid = porta.cria_perto(E, pid, lid); m = missoes.todas(E).get(mid) or {}
        if mid: R[f"{BERCO[i]}: num lugar sem uma moeda, a missão paga sem prata (ou paga quem recebe, noutra vila), e o quadro diz com quê"] = (bool(m.get('troca')) and m['paga'] == 0 or bool(m.get('leva')) and E['gente'][m['de']]['lugar'] != lid and int(E['gente'][m['de']]['moedas'] * P.BOLSA) >= m['paga']) and porta.paga_diz(E, m) in '\n'.join(missoes.mesa(E))
        for s in range(16):
            quem, t = porta._troca(E, lid, pid, 12, ('taverneiro', 'lavrador'), random.Random(s))
            if not t or t['k'] in tipos: continue
            X = copy.deepcopy(E); m = dict(de=quem, onde=lid, paga=0, troca=t); p = X['gente'][pid]; antes = (dict(p.get('carga') or {}), dict(p.get('treino') or {})); estado.aplica(X, 'missao', porta.paga_ef(X, m, pid), onde=lid, quem=[pid], texto='a paga da prova'); p = X['gente'][pid]
            tipos[t['k']] = (porta.lar(X, pid, lid) is not None and p['marca']['hospede'][lid]['ate'] == X['relogio']['dia'] + t['dias']) if t['k'] == 'casa' else (p['carga'].get(t['bem'], 0) == antes[0].get(t['bem'], 0) + t['n'] and X['lugares'][lid]['estoque'][t['bem']] == E['lugares'][lid]['estoque'][t['bem']] - t['n']) if t['k'] == 'materia' else (p['treino'].get(t['arte'], 0) == antes[1].get(t['arte'], 0) + t['n'])
            R[f"sem prata: {porta.paga_diz(X, m)}, e chega"] = tipos[t['k']] and not estado.valida(X) and prata(X) == p0
    R[f"as três pagas sem prata aparecem: {', '.join(sorted(tipos))}"] = len(tipos) == 3
    # duas seguidas não pedem a mesma coisa, e o porquê muda
    iguais = 0; pqs = []; E, pid = nascido(1, 0); lid = E['gente'][pid]['lugar']
    for _ in range(12):
        z = [m for m in missoes.todas(E).values() if m.get('perto') and m['onde'] == lid]; iguais += len(z) > 1 and z[-1]['alvo'] == z[-2]['alvo'] and len({b for e in porta.matos(E, lid) for b in caca.coleta_de(E, e) if b in P.COLHE}) > 1; pqs.append(z[-1]['porque'])
        estado.aplica(E, 'mestre', [['mundo', 'missoes', next(k for k, m in missoes.todas(E).items() if m is z[-1]), 'estado', 'poe', 'cumprida']], texto='a prova: feita'); porta.garante(E, pid)
    R[f'doze seguidas no mesmo lugar: nenhuma repete a anterior, e saem {len(set(pqs))} porquês'] = iguais == 0 and len(set(pqs)) >= 5
    # (o jogador de guerra) a mesma casca roída vinha da porta e, no outro dia, do quadro, e da mesma boca
    X, pid = nascido(1, 0); lid = X['gente'][pid]['lugar']; dela = P.CACA['corça'][2]; X['mundo']['caixa'] = {f'cx{i:04d}': dict(de='x', pede=f'que você mate 2 corças no mato: {y}', desde=300 + i, fim='a') for i, y in enumerate(dela[1:])}; X['mundo']['missoes'] = {}
    R['o porquê que já veio pela porta não sai no quadro (e, gastos todos, volta o mais velho)'] = {porta._pq(X, dela, random.Random(k)) for k in range(20)} == {dela[0]} and porta._pq(dict(X, mundo=dict(X['mundo'], caixa=dict(X['mundo']['caixa'], cx0099=dict(de='x', pede=dela[0], desde=400, fim='a')))), dela, random.Random(1)) == dela[1]
    mor = [k for k in porta._moradores(X, lid) if int(X['gente'][k]['moedas'] * P.BOLSA) >= 3]; R['quem acabou de bater à porta não é quem pede no quadro, se há outro'] = len(mor) < 2 or all(porta._paga_quem(X, lid, pid, 3, P.CACA_PAPEIS, random.Random(k), [None, mor[0]]) != mor[0] for k in range(20))
    # levar alguma coisa à vila vizinha: a primeira missão dele ali é sempre do mato, e depois às vezes é a estrada; quem recebe paga, lá, e quem morre antes não faz dele um faltoso
    import viagem, regiao
    disco_em_branco()
    for i, j in ((6, 0),) + tuple((i, j) for i in range(11) for j in range(3)):      # (de algumas vilas só saem estradas das piores: ali ninguém pede isso)
        E, pid = nascido(i, j); lid = E['gente'][pid]['lugar']
        if porta._leva(E, pid, lid, (), estado.sorte(E, 'a prova')) and len({x[3] for y in porta._candidatas(E, pid, lid, {}) for x in y}) >= 2: break
    memo = {}; so_mato = not any(m.get('leva') for m in missoes.todas(E).values()); kinds = []
    for _ in range(40):
        k = max((k for k, m in missoes.todas(E).items() if m.get('perto') and m['onde'] == lid), default=None); kinds.append(missoes.todas(E)[k]['alvo'])
        if missoes.todas(E)[k].get('leva') and len(kinds) > 9: break
        estado.aplica(E, 'mestre', [['mundo', 'missoes', k, 'estado', 'poe', 'cumprida']], texto='a prova: feita'); porta.cria_perto(E, pid, lid, memo)
    leva = [k for k, m in missoes.todas(E).items() if m.get('leva') and m['estado'] == 'aberta']; R[f'a primeira é do mato; depois, a estrada entra na roda ({len(set(kinds))} coisas diferentes em {len(kinds)}, a quem o mato só dava erva)'] = so_mato and len(set(kinds)) >= 4 and all(a != b for a, b in zip(kinds, kinds[1:]))
    if not leva: R['há uma missão de levar para provar'] = False
    else:
        X = copy.deepcopy(E); q = missoes.todas(X)[leva[0]]['de']; estado.aplica(X, 'mestre', [['pessoa', q, 'lugar', 'poe', lid]], texto='a prova: veio por um dia'); t = '\n'.join(missoes.mesa(X)); v = porta.alcanca(X, pid, missoes.todas(X)[leva[0]], lid); s = diz(missoes.toma, X, pid, leva[0]); s2 = diz(missoes.entrega, X, pid, leva[0])
        R['levar: se quem ia receber veio por ali, a missão segue ao alcance, a tela o diz, e ali mesmo se entrega'] = v and ' · está aqui hoje' in t and 'está aqui hoje: entregue' in s and P.LEVA_AVISO not in s and 'cumprida' in s2 and 'aqui hoje' not in str(X['mundo'].get('noticias')) and not estado.valida(X)
        mid = leva[0]; m = missoes.todas(E)[mid]; q = m['de']; la = E['gente'][q]['lugar']; mesa = '\n'.join(missoes.mesa(E)); s = diz(missoes.toma, E, pid, mid); p0 = prata(E)
        R['levar: o quadro diz o quê, a quem, onde, quanto e por quê, e o comando da estrada'] = m['alvo'] in mesa and E['gente'][q]['nome'] in mesa and m['porque'] in mesa and f"· de {E['gente'][m['com']]['nome']}" in mesa and 'de estrada' in mesa and 'de quem recebe' in s and f'`viagem.py ir {la}`' in s and P.LEVA_AVISO in s; R['levar: aqui não se entrega'] = 'espera' in (recusa(missoes.entrega, E, pid, mid) or '')
        X = copy.deepcopy(E); est = next(e for e, o in regiao.estradas(E, lid) if o == la); X['relogio']['bloco'] = 2; de_dia = viagem._chance(X, X['lugares'][est]); X['relogio']['bloco'] = 0; n = E['lugares'][est]['longe']; R['levar: a estrada não é das piores, e no escuro aparece mais'] = abs(porta.risco(E, est) - (1 - (1 - de_dia) ** n)) < 1e-9 and porta.risco(E, est) <= P.LEVA_RISCO and viagem._chance(X, X['lugares'][est]) > de_dia and m['paga'] == max(P.LEVA_MIN, P.LEVA_PAGA[E['lugares'][est]['perigo']] * n)
        X = copy.deepcopy(E); f0 = X['gente'][pid].get('fama', 0); estado.aplica(X, 'mestre', [['pessoa', q, 'estado', 'poe', 'morto']], texto='a prova: morreu'); porta.garante(X, pid); R['levar: se quem ia receber morre, a missão acaba sem culpa'] = missoes.todas(X)[mid]['estado'] == 'venceu' and X['gente'][pid].get('fama', 0) == f0 and not estado.valida(X)
        X = copy.deepcopy(E); diz(missoes.larga, X, pid, mid); R['levar: quem larga ouve de quem confiou e de quem esperava'] = _memoria(X, m['com'], pid) <= -2 and _memoria(X, q, pid) <= -2 and X['gente'][pid].get('fama', 0) < f0 and not estado.valida(X)
        orig, viagem._encontro = viagem._encontro, lambda *a, **k: None
        try: descansa(E, pid); s = diz(viagem.ir, E, pid, la); R['levar: a chegada diz quem espera e o comando de entregar'] = f'`missoes.py entrega {mid}`' in s and E['gente'][q]['nome'] in s
        finally: viagem._encontro = orig
        b0, a0 = E['gente'][pid]['moedas'], E['gente'][q]['moedas']; s = diz(missoes.entrega, E, pid, mid); R['levar: lá se entrega em mãos, e quem recebe paga e lembra'] = 'cumprida' in s and E['gente'][pid]['moedas'] == b0 + m['paga'] and E['gente'][q]['moedas'] == a0 - m['paga'] and _memoria(E, q, pid) >= 3 and _memoria(E, m['com'], pid) >= 1 and prata(E) == p0 and not estado.valida(E)
    # a quem só tem a mão da arma, o quadro pede caça bem mais vezes que lenha
    E, pid = nascido(2, 0); lid = E['gente'][pid]['lugar']; memo = {}; c, k = porta._candidatas(E, pid, lid, memo); n = 0
    for x in range(24 if c and k else 0): E['mundo']['missoes'] = {}; E['gente'][pid]['nome'] = f'Prova {x}'; mid = porta.cria_perto(E, pid, lid, memo); n += missoes.todas(E)[mid]['tipo'] == 'caça'
    if c and k: R[f'a quem só tem a mão da arma, o quadro pede caça em {n} de 24, e lenha ou erva no resto'] = 16 <= n < 24
    # o que se colhe serve a uma missão só: duas do mesmo bem pedem duas colheitas, e a loja não tapa o buraco
    disco_em_branco()
    E, pid = nascido(0, 0); a = next(k for k, m in sorted(missoes.todas(E).items()) if m.get('colhe')); m = missoes.todas(E)[a]; n = m['n']; er, bem = m['ermo'], m['alvo']; quieto(missoes.toma, E, pid, a); estado.aplica(E, 'mestre', [['mundo', 'missoes', 'm0998', 'poe', dict(m, estado='aberta', quem=None)]], texto='a prova: outra igual'); quieto(missoes.toma, E, pid, 'm0998')
    X = copy.deepcopy(E); estado.aplica(X, 'coletar', [['lugar', er, f'coleta.{bem}', 'soma', -2 * n], ['pessoa', pid, f'carga.{bem}', 'soma', 2 * n]], onde=er, quem=[pid], texto='a prova: colhe o dobro'); R[f'quem colheu o dobro lê "colheu {n} de {n}"'] = missoes.confere(X, a, pid) == (True, f'colheu {n} de {n}')      # (o jogador de ofício) dizia "colheu 10 de 6"
    colhe = lambda: estado.aplica(E, 'coletar', [['lugar', er, f'coleta.{bem}', 'soma', -n], ['pessoa', pid, f'carga.{bem}', 'soma', n]], onde=er, quem=[pid], texto='a prova: colhe'); colhe(); duas = [missoes.confere(E, k, pid)[0] for k in (a, 'm0998')]; quieto(missoes.entrega, E, pid, a)
    estado.aplica(E, 'mestre', [['pessoa', pid, f'carga.{bem}', 'soma', n]], texto='a prova: o que a loja vendeu'); falta = missoes.confere(E, 'm0998', pid); colhe(); R[f'o que se colhe serve a uma missão só ({falta[1]})'] = duas == [True, True] and not falta[0] and 'colheu 0' in falta[1] and missoes.confere(E, 'm0998', pid)[0]
    # a fama do quadro de perto tem teto: quem já tem nome recebe a paga, e a tela diz que a fama não veio
    fs = []
    for f0 in (P.PERTO_FAMA - 1, P.PERTO_FAMA):
        E, pid = nascido(0, 0); a = next(k for k, m in sorted(missoes.todas(E).items()) if m.get('colhe')); m = missoes.todas(E)[a]; E['gente'][pid]['fama'] = f0; b0 = E['gente'][pid]['moedas']; quieto(missoes.toma, E, pid, a)
        estado.aplica(E, 'coletar', [['lugar', m['ermo'], f"coleta.{m['alvo']}", 'soma', -m['n']], ['pessoa', pid, f"carga.{m['alvo']}", 'soma', m['n']]], onde=m['ermo'], quem=[pid], texto='a prova: colhe'); s = diz(missoes.entrega, E, pid, a); fs.append((E['gente'][pid]['fama'], 'fama +1' in s, 'sem fama' in s, E['gente'][pid]['moedas'] - b0 == m['paga']))
    R[f'a fama do quadro de perto para em {P.PERTO_FAMA}, a paga não, e a tela diz qual das duas veio'] = fs == [(P.PERTO_FAMA, True, False, True), (P.PERTO_FAMA, False, True, True)]
    # e o mesmo bicho não paga duas missões, nem a missão do quadro e a de quem bateu à porta
    E, pid = nascido(1, 0); a = next(k for k, m in sorted(missoes.todas(E).items()) if m.get('perto') and m['tipo'] == 'caça' and m['onde'] == E['gente'][pid]['lugar']); m = missoes.todas(E)[a]; er, esp = m['ermo'], m['alvo']; quieto(missoes.toma, E, pid, a)
    mata = lambda n: estado.aplica(E, 'coletar', [['lugar', er, f'bichos.{esp}', 'soma', -n]], onde=er, quem=[pid], texto='a prova: mata'); conta = lambda k: missoes.confere(E, k, pid)[1]; mata(1)
    estado.aplica(E, 'mestre', [['mundo', 'missoes', 'm0998', 'poe', dict(m, estado='aberta', quem=None, n=2)]], texto='a prova: outra igual'); quieto(missoes.toma, E, pid, 'm0998'); mata(m['n'] - 1) if m['n'] > 1 else None; x1 = (conta(a), conta('m0998')); quieto(missoes.entrega, E, pid, a); x2 = conta('m0998')
    mata(2); x3 = conta('m0998'); L = dict(mod='fera', de=m['de'], esp=esp, n=2, ev0=missoes.todas(E)['m0998']['ev0'], onde=m['onde'], er=er, paga=0, id='b1', ate=E['relogio']['dia'] + 5, fase='aberta', porque='a prova', desde=E['relogio']['dia'])
    estado.aplica(E, 'missao', batida._fecho(E, pid, L, 'a prova: a fera morta', ok=True)[0], onde=m['onde'], quem=[pid], texto='a prova: paga a fera'); x4 = conta('m0998')
    R[f"o mesmo bicho não se paga duas vezes ({', '.join(x1 + (x2, x3, x4))})"] = x1 == (f"{m['n']} de {m['n']}", f"{m['n'] - 1} de 2") and x2 == '0 de 2' and x3 == '2 de 2' and x4 == '0 de 2' and not estado.valida(E)
    # a que ele tomou vale pela do quadro uns dias; se não a faz, aparece outra, de outra coisa, e nunca mais de duas tomadas ali
    E, pid = nascido(1, 0); lid = E['gente'][pid]['lugar']; dali = lambda: [k for k, m in sorted(missoes.todas(E).items()) if m.get('perto') and m['onde'] == lid and m['estado'] in ('aberta', 'tomada')]; passa = lambda n: E['relogio'].update(dia=E['relogio']['dia'] + n)
    a = dali(); quieto(missoes.toma, E, pid, a[0]); porta.garante(E, pid); b = dali(); passa(P.TOMADA_DIAS); porta.garante(E, pid); c = dali(); novas = [k for k in c if k not in b]
    for k in novas: quieto(missoes.toma, E, pid, k)
    passa(P.TOMADA_DIAS); porta.garante(E, pid); R[f'a tomada vale pela do quadro por {P.TOMADA_DIAS} dias; depois vem outra, de outra coisa; e nunca uma terceira'] = b == a and len(novas) == 1 and missoes.todas(E)[novas[0]]['alvo'] != missoes.todas(E)[a[0]]['alvo'] and dali() == c
    # a chegada a outro lugar: o quadro de lá não espera a virada
    import viagem, regiao
    E, pid = nascido(3, 0); lid = E['gente'][pid]['lugar']; perto = porta.a_um_dia(E, lid); longe = next(k for k in E['lugares'] if E['lugares'][k].get('tipo') in M.POVOADOS and k not in perto and porta.matos(E, k)); estado.aplica(E, 'mestre', [['pessoa', pid, 'lugar', 'poe', longe]], texto='a prova: noutro lugar'); antes = len(alcance(E, pid)); porta.chegou(E, pid)
    R[f'num lugar longe, o quadro tem o que ele alcança logo na chegada (antes: {antes})'] = len(alcance(E, pid)) >= 1
    E, pid = nascido(3, 0); viz = next(o for e, o in regiao.estradas(E, E['gente'][pid]['lugar']) if not E['lugares'][e].get('fechada')); orig, enc = porta.chegou, viagem._encontro; foi = []
    try: porta.chegou = lambda E, k: foi.append(k) or []; viagem._encontro = lambda *a, **k: None; diz(viagem.ir, E, pid, viz)
    finally: porta.chegou, viagem._encontro = orig, enc
    R['a chegada da viagem chama a porta'] = foi == [pid] and E['gente'][pid]['lugar'] == viz
    # a missão do mato encostado, posta noutra vila
    E, pid = nascido(8, 0); lid = E['gente'][pid]['lugar']; er = porta.matos(E, lid)[0]; cap = next(k for k, l in E['lugares'].items() if l.get('tipo') == 'capital' or (l.get('tipo') == 'cidade' and k != lid)); esp = next(iter(caca.bichos_de(E, er))); de = next(k for k, g in E['gente'].items() if g.get('lugar') == cap and g['estado'] == 'vivo')
    reg = dict(de=de, onde=cap, tipo='caça', alvo=esp, n=1, paga=5, prazo=E['relogio']['dia'] + 9, frente=None, estado='aberta', quem=None, desde=E['relogio']['dia'], cat=0, ermo=er)
    estado.aplica(E, 'querer', [['mundo', 'seq', 'missao', 'soma', 1], ['mundo', 'missoes', 'm0999', 'poe', reg]], onde=cap, texto='a prova: uma missão da capital'); mesa = '\n'.join(missoes.mesa(E))
    R['a missão do mato encostado aqui aparece neste quadro, com o lugar onde foi posta'] = 'm0999' in mesa and 'posta' in mesa; R['e aqui se toma'] = recusa(missoes.toma, E, pid, 'm0999') is None and missoes.todas(E)['m0999']['quem'] == pid
    # a missão torta não entra no save
    tortas = [x for x in (['briga', [2, 0]], ['briga', 'x'], ['briga', [0.9]], ['troca', dict(k='casa')], ['troca', dict(k='materia', bem='pó de fada:0', n=2)], ['troca', dict(k='ouro', n=1)]) if not recusa(estado.aplica, E, 'mestre', [['mundo', 'missoes', 'm0999', x[0], 'poe', x[1]]], texto='a prova: uma missão torta')]
    R['a conta da briga e a paga sem prata, tortas, são recusadas pelo estado' + (f': passaram {tortas}' if tortas else '')] = not tortas and not estado.valida(E)
    return _fim('PT3 O QUADRO DE PERTO', R, f'caçadas: {feitas} feitas, {mortes} mortes' + (f', {venceu} fora do prazo' if venceu else '') + f', de 6, e a tela esperava {sum(promessa):.1f}; contra duas corças, de só atacar a usar as habilidades: vitória de {100 * so_ataca[0]:.0f} a {100 * usa[0]:.0f}, morte de {100 * so_ataca[1]:.0f} a {100 * usa[1]:.0f}')


# ---------- PT4 ----------
def pt4():
    R = {}; E = base(False); antes = {k: sorted(l.get('vizinhos') or []) for k, l in E['lugares'].items()}; sem = porta.sem_mato(E); p0 = prata(E); R[f'o mundo de antes tem lugares sem mato ao lado ({len(sem)})'] = len(sem) >= 1
    quieto(porta.entrada, E); novos = [k for k in E['lugares'] if k not in antes]; R['um arrabalde para cada um deles, e nenhum a mais'] = len(novos) == len(sem) and not porta.sem_mato(E)
    for k in novos:
        l = E['lugares'][k]; casa = l['vizinhos'][0]; R[f"{l['nome']}: a 1 bloco de {E['lugares'][casa]['nome']}, com caça miúda contada e o que se colhe"] = casa in sem and k in E['lugares'][casa]['vizinhos'] and caca.longe(E, k) == 1 and l['perigo'] == 1 and set(l['bichos']) <= {'corça', 'javali', 'ratazana'} and all(v > 0 for v in l['bichos'].values()) and bool(l['coleta']) and all(M.le_materia(b)[1] == 0 for b in l['coleta'])
    R['quem já tinha mato não ganhou outro'] = all(sorted(E['lugares'][k].get('vizinhos') or []) == v for k, v in antes.items() if k not in sem); R['a prata do mundo é a mesma, e o estado é inteiro'] = prata(E) == p0 and not estado.valida(E)
    R['a segunda vez é recusada'] = 'não roda duas vezes' in (recusa(porta.entrada, E) or ''); X = base(False); out = porta.efeitos_entrada(X)
    R['a entrada devolve (tipo, efeitos, texto, lugar), e o marco vem no primeiro evento'] = all(len(x) == 4 and x[0] in M.EVENTOS for x in out) and ['mundo', 'oculto', P.MARCO, 'poe', X['relogio']['dia']] in out[0][1]
    import etapa310; R['a porta está na lista das frentes e na dos módulos da mesa'] = 'porta' in etapa310.FRENTES and 'porta' in M.MODULOS
    return _fim('PT4 A ENTRADA E O ARRABALDE', R)


# ---------- PT5 ----------
def pt5():
    R = {}; E = base(); p0 = prata(E); lojas = [k for k, l in E['lugares'].items() if l.get('tipo') in M.POVOADOS and mercado.tem_mercado(E, k)]; cheio = pouco = 0; torto = []
    for lid in lojas:
        v = E['lugares'][lid]['estoque'].get('prata', 0); cx = next(k for k in lojas if k != lid)
        if v: estado.aplica(E, 'mestre', [['estoque', lid, 'prata', 'soma', -v], ['estoque', cx, 'prata', 'soma', v]], texto='a prova: a loja sem uma moeda')
        bolsas = {k: E['gente'][k]['moedas'] for k in porta._moradores(E, lid)}; ef, q = porta.feira(E, lid); quer = int(porta.devia(E, lid) * P.FEIRA_META + 0.5); podem = sum(int(max(0, x - P.FEIRA_SOBRA) * P.FEIRA_BOLSA) for x in bolsas.values())
        if ef: estado.aplica(E, 'semana', ef, onde=lid, texto='a feira da prova')
        if q != min(quer, podem) or E['lugares'][lid]['estoque'].get('prata', 0) != q or any(bolsas[k] - E['gente'][k]['moedas'] > max(0, bolsas[k] - P.FEIRA_SOBRA) * P.FEIRA_BOLSA for k in bolsas): torto.append(lid)
        cheio += q == quer; pouco += 0 < q < quer
    R[f'{len(lojas)} lojas esvaziadas: {cheio} voltam a 30% do que deviam ter, {pouco} ao que as bolsas dão' + (f': tortas {torto}' if torto else '')] = not torto and cheio + pouco == len(lojas)
    R['nenhuma prata nasce'] = prata(E) == p0 and not estado.valida(E); R['quem tem até o pão da semana não gasta'] = all(E['gente'][k]['moedas'] >= 0 for k in E['gente'])
    dias = {lid: [d for d in range(1, 22) if porta.e_feira(dict(E, relogio=dict(E['relogio'], dia=d)), lid)] for lid in lojas}; R['cada lugar tem um dia de feira por semana'] = all(len(v) == 3 and v[1] - v[0] == M.SEMANA == v[2] - v[1] for v in dias.values())
    E = base(); lid = lojas[0]; R['a loja que já tem a prata dela não faz feira'] = porta.feira(dict(E, lugares={**E['lugares'], lid: dict(E['lugares'][lid], estoque=dict(E['lugares'][lid]['estoque'], prata=10 ** 6))}), lid) == ([], 0)
    # (o jogador de ofício) a prata da feira não vai embora no dia seguinte: a loja de pouca prata não compra de fora o que já tem de sobra; o que lhe falta, compra; e a loja cheia compra como sempre
    import regiao, tabelas_regiao as TR; E = base(); est = next(e for e, l in sorted(E['lugares'].items()) if l.get('tipo') == 'estrada' and not l.get('fechada') and all(E['lugares'][k].get('tipo') in M.POVOADOS and mercado.tem_mercado(E, k) for k in l['ponta'])); a, b = E['lugares'][est]['ponta']; compra = {}
    for nome, cx, ha in (('pouca prata, sal de sobra', 0.1, 1.2), ('pouca prata, sal pela metade', 0.1, 0.5), ('prata de sobra, sal de sobra', 1.0, 1.2)):
        X = copy.deepcopy(E); X['lugares'] = {k: l for k, l in X['lugares'].items() if l.get('tipo') != 'estrada' or k == est}; X['lugares'][est]['bando'] = 0
        for k, v, c in ((a, cx, ha), (b, 1.0, 4.0)): X['lugares'][k]['estoque'].update({bem: int(mercado.alvo(X, k, bem) * (c if bem == 'sal' else 1)) for bem in TR.COMERCIO['bens']}, prata=int(porta.devia(X, k) * v))
        n0 = X['lugares'][a]['estoque']['sal']; p0 = prata(X); regiao._comercio(X); compra[nome] = X['lugares'][a]['estoque']['sal'] > n0; R['o comércio não cria prata'] = R.get('o comércio não cria prata', True) and prata(X) == p0
    R[f'a loja de pouca prata não gasta a da feira no que já tem de sobra, compra o que falta, e a cheia compra como sempre ({compra})'] = list(compra.values()) == [False, True, True]
    # (o jogador de ofício) no ermo a mesa dizia que ele comia e dormia em casa; a conta da coleta de quem é fraco dizia "2d20 + −6"; e as passivas da classe, juntas, "a menos na obra: 1.; o Olho"
    E, pid = nascido(0, 0); em_casa = porta.ver(E, pid).split('\n')[0]; er = next(k for k, l in sorted(E['lugares'].items()) if l.get('tipo') == 'ermo'); E['gente'][pid]['marca']['caca'] = dict(ermo=er); fora = porta.ver(E, pid).split('\n')[0]; E['gente'][pid]['marca'].pop('caca'); E['gente'][pid]['atributos'].update({a: 20 for a in ('Força', 'Vigor', 'Percepção')}); cv = '\n'.join(caca.ver(E, pid))
    R['quem está no ermo lê que está fora de casa, e a conta com pena se escreve com menos'] = ('sem pagar' in em_casa or 'se pagam' in em_casa) and 'fora de casa' in fora and 'sem pagar' not in fora and 'se pagam' not in fora and '2d20 − ' in cv and '+ −' not in cv
    import unica; R['as passivas da classe se leem sem ponto e vírgula depois do ponto'] = '.;' not in ' '.join(unica.linhas_classe(unica.da_classe('riscador'), 0))
    return _fim('PT5 A FEIRA DA SEMANA', R, f'{len(lojas)} lojas esvaziadas: {cheio} a 30%, {pouco} ao que as bolsas dão')


# ---------- PT6 e PT7 ----------
def _come(E, pid): E['gente'][pid]['corpo'] = dict(fome=5, sono=5, cansaco=5); m = E['gente'][pid]['moedas']; s = diz(ato.comer, E, pid); return m - E['gente'][pid]['moedas'], s
def _dorme(E, pid): E['gente'][pid]['corpo'] = dict(fome=0, sono=6, cansaco=6); E['gente'][pid]['marca'].pop('cama', None); m = E['gente'][pid]['moedas']; s = diz(ato.dormir, E, pid, 1); return m - E['gente'][pid]['moedas'], s


def pt6():
    R = {}; E, pid = nascido(0, 0); p = lambda: E['gente'][pid]; lid = p()['lugar']; k = porta._m(E, pid)['criou']; c0 = E['lugares'][lid]['estoque']['comida']; p0 = prata(E); g, s = _come(E, pid)
    R['o prato na casa de quem o criou não custa nada, sai do celeiro, e a tela diz de quem é a casa'] = g == 0 and E['lugares'][lid]['estoque']['comida'] == c0 - 1 and p()['corpo']['fome'] == 5 + M.REFEICAO and E['gente'][k]['nome'] in s and 'sem pagar' in s
    g, s = _dorme(E, pid); R['a cama também'] = g == 0 and 'sem pagar' in s and p()['corpo']['sono'] <= 6 + M.SONO_CAMA; mesa = '\n'.join(ato.mesa(E) if hasattr(ato, 'mesa') else []) + '\n'.join(__import__('turno')._aqui(E))
    R['a mesa diz isso no lugar do preço'] = 'comer: sem pagar' in mesa and 'cama sem pagar' in mesa
    X = copy.deepcopy(E); estado.aplica(X, 'mestre', gente.lembra(X, k, pid, 'a prova: bateu a porta e foi embora', -5) * 2, texto='a mágoa da prova')
    if gente.opiniao(X, k, pid)[0] < 0: R['quem lhe quer mal não dá prato nem cama'] = porta.lar(X, pid) is None and _come(X, pid)[0] > 0
    else: R[f'a mágoa da prova não bastou (opinião {gente.opiniao(X, k, pid)[0]})'] = False
    X = copy.deepcopy(E); outro = next(z for z in X['lugares'] if z != lid and X['lugares'][z].get('tipo') in M.POVOADOS); estado.aplica(X, 'mestre', [['pessoa', k, 'lugar', 'poe', outro]], texto='a prova: mudou-se'); R['se ela mora noutro lugar, paga-se'] = porta.lar(X, pid) is None and _come(X, pid)[0] > 0
    X = copy.deepcopy(E); estado.aplica(X, 'mestre', [['pessoa', k, 'estado', 'poe', 'morto']], texto='a prova'); R['se morreu, paga-se'] = porta.lar(X, pid) is None and _come(X, pid)[0] > 0
    X = copy.deepcopy(E); X['lugares'][lid]['estoque']['comida'] = 0; X['gente'][pid]['corpo'] = dict(fome=5, sono=0, cansaco=0); t = [z for z in turno._aqui(X) if z.startswith('- comer')]; R['celeiro vazio não dá prato nenhum, e a mesa não o promete'] = bool(recusa(ato.comer, X, pid)) and len(t) == 1 and 'não há comida' in t[0] and 'sem pagar' not in t[0]; R['a prata é a mesma'] = prata(E) == p0 and not estado.valida(E)
    X = copy.deepcopy(E); z = next(q for q in porta._moradores(X, lid) if q != k); R['a casa é do personagem: o vizinho paga o dele'] = porta.lar(X, z) is None
    return _fim('PT6 A CASA DE QUEM O CRIOU', R)


def pt7():
    R = {}
    def oficina(prata_, comida=None, mora=True):
        E, pid = nascido(0, 0); lid = E['gente'][pid]['lugar']; longe = next(z for z in E['lugares'] if z != lid and E['lugares'][z].get('tipo') in M.POVOADOS); v = E['lugares'][lid]['estoque'].get('prata', 0); ef = [['estoque', lid, 'prata', 'soma', prata_ - v], ['estoque', longe, 'prata', 'soma', v - prata_]]
        if not mora: ef.append(['pessoa', porta._m(E, pid)['criou'], 'lugar', 'poe', longe])
        estado.aplica(E, 'mestre', ef, texto='a prova: o caixa da oficina')
        if comida is not None: E['lugares'][lid]['estoque']['comida'] = comida
        descansa(E, pid)
        while E['relogio']['bloco'] != 2: quieto(ato.esperar, E, pid, 1)      # de manhã, com a jornada inteira
        descansa(E, pid); v = E['lugares'][lid]['estoque'].get('prata', 0)
        if v != prata_: estado.aplica(E, 'mestre', [['estoque', lid, 'prata', 'soma', prata_ - v], ['estoque', longe, 'prata', 'soma', v - prata_]], texto='a prova: o caixa da oficina')
        return E, pid, lid, prata(E), estado.agora(E), E['gente'][pid]['moedas']
    E, pid, lid, p0, t0, m0 = oficina(100); s = diz(oficio.jornal, E, pid, 2); ganhou = E['gente'][pid]['moedas'] - m0; R['com prata no caixa, o jornal paga prata, como sempre'] = ganhou > 0 and estado.agora(E) == t0 + 2 and prata(E) == p0; paga = ganhou // 2
    E, pid, lid, p0, t0, m0 = oficina(0); s = recusa(oficio.jornal, E, pid, 2) or ''; R['sem prata, e com casa e prato já de graça: a recusa vem antes do bloco, e diz por quê'] = 'não há quem pague' in s and 'Nada mudou' in s and estado.agora(E) == t0 and E['gente'][pid]['moedas'] == m0
    E, pid, lid, p0, t0, m0 = oficina(0, mora=False); s = diz(oficio.jornal, E, pid, 2); h = porta._hospede(E, pid, lid) or {}
    R['sem prata, e sem casa ali: paga em cama e comida, e a tela diz quem e até quando'] = bool(h) and h['ate'] > E['relogio']['dia'] and 'cama e comida' in s and E['gente'][h['de']]['nome'] in s and f"Dia {h['ate']}" in s and E['gente'][pid]['moedas'] == m0
    g, s = _come(E, pid); R['e a hospedagem vale: come sem pagar'] = g == 0 and porta.lar(E, pid)['ate'] == h['ate']; X = copy.deepcopy(E); X['relogio']['dia'] = h['ate'] + 1; R['até o dia dito, e não depois'] = porta.lar(X, pid) is None
    X = copy.deepcopy(E); la = next(z for z in X['lugares'] if z != lid and X['lugares'][z].get('tipo') in M.POVOADOS and porta.lar(X, pid, z) is None and porta._moradores(X, z)); ef = [porta._hospeda(X, pid, la, 3, porta._moradores(X, la)[0])]; estado.aplica(X, 'mestre', ef, onde=la, quem=[pid], texto='a prova: casa noutro lugar')
    R['a casa ganha noutro lugar não apaga a daqui; e juntas em cada lugar param em 14 dias'] = porta.lar(X, pid, lid)['ate'] == h['ate'] and porta.lar(X, pid, la)['ate'] == X['relogio']['dia'] + 3 and porta._hospeda(X, pid, la, 40, 'x')[4][la]['ate'] == X['relogio']['dia'] + P.HOSPEDE_MAX and not estado.valida(X)
    E, pid, lid, p0, t0, m0 = oficina(0, comida=0, mora=False); s = recusa(oficio.jornal, E, pid, 1) or ''; R['sem prata e sem comida: recusa antes do bloco'] = 'não há quem pague' in s and estado.agora(E) == t0
    E, pid, lid, p0, t0, m0 = oficina(paga); s = diz(oficio.jornal, E, pid, 2); R['prata para um bloco só: serve um, paga um, e a tela diz que o resto do dia fica livre'] = E['gente'][pid]['moedas'] == m0 + paga and estado.agora(E) == t0 + 1 and 'fica livre' in s and prata(E) == p0
    E, pid, lid, p0, t0, m0 = oficina(0, mora=False); s = diz(oficio.jornal, E, pid, 4); R['pediu a jornada inteira e só há serviço para menos: a tela diz por que sobrou'] = estado.agora(E) < t0 + 4 and 'o resto fica livre' in s
    return _fim('PT7 O JORNAL', R)


# ---------- PT8 ----------
QUEM = dict(vigia=((2, 0), (1, 0)), acompanha=((2, 0), (3, 0)), fera=((8, 0), (1, 1)), mau_olhado=((6, 1), (7, 0)), casa=((7, 0), (4, 0)), perdido=((8, 0), (1, 0)), marca=((6, 0), (7, 1)), doente=((9, 0), (4, 0)), volta=((10, 0), (3, 0)), quem_foi=((10, 0), (10, 1)), divida=((3, 0), (5, 0)), luto=((4, 0), (9, 0)))


def _motivo(E, pid, mod):
    """o mundo da prova nasce em paz: o motivo que falta (a mágoa, a morte, o furto) entra por evento, como entraria no jogo"""
    lid = E['gente'][pid]['lugar']; res = batida._res(E, pid, lid)
    if mod == 'mau_olhado': estado.aplica(E, 'mestre', gente.lembra(E, res[0], res[1], 'tomou a terra que era de casa', -4), texto='a mágoa da prova')
    if mod in ('casa', 'luto'):
        d = next((k for k in res if any(a in res for a in E['gente'][k].get('lacos') or {})), res[-1]); estado.aplica(E, 'mestre', [['pessoa', d, 'estado', 'poe', 'morto']], texto='a morte da prova')
    if mod == 'quem_foi': v = max(res, key=lambda k: E['gente'][k]['moedas']); t = next(k for k in res if k != v); n = min(12, E['gente'][v]['moedas'] - 1); estado.aplica(E, 'querer', [['pessoa', v, 'moedas', 'soma', -n], ['pessoa', t, 'moedas', 'soma', n]], onde=lid, quem=[v], texto=f"alguém furta {n} de prata de {E['gente'][v]['nome']}")


_P8 = {}
def pedido(mod):
    """(E, pid, xid) com o pedido deste molde na caixa, para alguém de mão boa nele"""
    if mod not in _P8:
        ordem = list(QUEM[mod]) + [(i, j) for i in range(11) for j in range(3) if (i, j) not in QUEM[mod]]
        for i, j in ordem:
            E, pid = nascido(i, j); _motivo(E, pid, mod); p0 = prata(E); x = quieto(batida.bate, E, pid, mod)
            if x: _P8[mod] = (E, pid, x, p0); break
        else: _P8[mod] = (None, None, None, 0)
    E, pid, x, p0 = _P8[mod]; return copy.deepcopy(E), pid, x, p0


@contextlib.contextmanager
def dado(passa=None):
    """o dado de verdade, com o resultado escolhido (para ver os dois lados de cada história), e a conta que ele recebeu"""
    orig = teste.rola; visto = []
    def rola(E, o_que, atributo, contra, mais=0, **k): r = orig(E, o_que, atributo, contra, mais=mais, **k); visto.append((atributo, contra, mais)); return r if passa is None else dict(r, passou=passa)
    teste.rola = rola
    try: yield visto
    finally: teste.rola = orig


def _memoria(E, k, de, desde=0): return sum(m['peso'] for m in E['gente'][k].get('memoria') or [] if m.get('de') == de and m.get('dia', 0) >= desde)


def _acaba(E, pid, dias=14):
    """deixa os dias passarem até a história fechar; quem ia bater de novo não bate (a prova é de uma só)"""
    for _ in range(dias):
        L = batida._L(E, pid)
        if not L or E['gente'][pid]['estado'] != 'vivo': break
        m = porta._m(E, pid); estado.aplica(E, 'mestre', [porta._poe(pid, dict(m, prox=E['relogio']['dia'] + 60))], texto='a prova'); enc = dict((E['gente'][pid]['marca'].get('encomendas') or {}), prox=10 ** 6); E['gente'][pid]['marca']['encomendas'] = enc; anda(E, pid, 1)


def _entregue():
    """o ladrão é a própria pessoa que o criou (+4 com ele, e mais 6 de favores): entregue, não perdoa, e a casa se fecha"""
    E, pid, x, p0 = pedido('quem_foi'); L = batida._L(E, pid); k = porta.criou(E, pid)[0]; diz(caixa.responde, E, x, 'a' if 'a' in E['mundo']['caixa'][x]['opcoes'] else 'b')
    if k == L['de'] or E['gente'][k]['lugar'] != L['onde']: return False
    estado.aplica(E, 'mestre', [porta._poe(pid, dict(porta._m(E, pid), L=dict(batida._L(E, pid), ladrao=k, fase='achou')))] + gente.lembra(E, k, pid, 'a prova: um favor', 3) * 2, texto='a prova: o ladrão é quem o criou'); casa = porta.lar(E, pid); m = batida.mesa(E, pid)[0]; op0 = gente.opiniao(E, k, pid)[0]
    s = diz(batida.faz, E, pid, ['denuncia']); return casa and casa['de'] == k and op0 >= 8 and 'nem lhe dá mais cama e prato' in m and len(m.encode()) <= 330 and gente.opiniao(E, k, pid)[0] <= -3 and porta.lar(E, pid) is None and 'fechou-lhe a porta' in s and prata(E) == p0 and not estado.valida(E)


def pt8():
    R = {}
    for mod, Y in P.BATE.items():
        E, pid, x, p0 = pedido(mod)
        if not x: R[f'{mod}: ninguém de 33 teve o motivo'] = False; continue
        X = E['mundo']['caixa'][x]; L = batida._L(E, pid); de = L['de']; hoje = E['relogio']['dia']; op = X['opcoes']; aceita = 'a' if 'a' in op else 'b'; bolsa = E['gente'][de]['moedas']
        R[f"{mod}: gente viva do lugar pede, com nome, prazo e resposta; a paga cabe na bolsa"] = E['gente'][de]['estado'] == 'vivo' and E['gente'][de]['lugar'] == L['onde'] and {'b', 'c'} <= set(op) and X['prazo'] > hoje and (mod == 'divida' or L['paga'] <= bolsa * P.BOLSA) and not estado.valida(E) and prata(E) == p0
        R[f'{mod}: a mesa se cala enquanto o pedido está na caixa'] = batida.mesa(E, pid) == [] and bool(recusa(batida.faz, E, pid, []))
        def segue(letra, passa=None, modo='', fim=None):
            E, pid, x, p0 = pedido(mod); L = batida._L(E, pid); out = []; n0 = set(E['mundo'].get('noticias') or {})
            if letra: out.append(diz(caixa.responde, E, x, letra))
            if letra in ('a', 'b') and passa is not None:
                M1 = batida.mesa(E, pid); TELA.extend(M1); L = batida._L(E, pid); c = batida.conta(E, pid, L, modo); quantas = 0
                with dado(passa) as visto:
                    while batida._L(E, pid) and batida._L(E, pid)['fase'] == 'aberta' and quantas < 8:
                        antes = batida.conta(E, pid, batida._L(E, pid), modo); out.append(diz(batida.faz, E, pid, [modo] if modo else [])); quantas += 1; at = visto[-1] if visto else None
                        R[f'{mod} {modo}: a conta da tela é a do dado'] = at == (antes['atributo'], antes['contra'], antes['mais']) and (quantas > 1 or batida._pc(c['chance']) in ' '.join(M1))
                        if passa or batida._L(E, pid) is None or batida._L(E, pid)['fase'] != 'aberta': break
                        descansa(E, pid)
                        if mod == 'doente': anda(E, pid, 1)
                    L2 = batida._L(E, pid)
                    if L2 and L2['fase'] in ('achou', 'cobrou') and fim != 'fica': descansa(E, pid); out.append(diz(batida.faz, E, pid, [fim or ('denuncia' if L2['fase'] == 'achou' else 'entrega')]))
            _acaba(E, pid); m = porta._m(E, pid); ruas = [z['texto'] for k, z in (E['mundo'].get('noticias') or {}).items() if k not in n0 and 'porta' in (z.get('tags') or [])]
            return E, pid, L, m, out, ruas, prata(E) - p0
        def certo(nome, letra, espera, **k):
            E, pid, L, m, out, ruas, dp = segue(letra, **k); v = _memoria(E, L['de'], pid, hoje); vivo = E['gente'][L['de']]['estado'] == 'vivo'; R[f'{mod}: {nome}: acaba, com a prata igual e o estado inteiro'] = m.get('L') is None and bool(m.get('fim')) and dp == 0 and not estado.valida(E)
            R[f'{mod}: {nome}: quem pediu lembra ({v:+})'] = not vivo or espera(v); R[f'{mod}: {nome}: corre na rua'] = bool(ruas); return E, pid, L, m, out, ruas
        certo('diz não', 'c', lambda v: v <= P.RECUSA_PESO); certo('cala', None, lambda v: v <= P.RECUSA_PESO)
        E, pid, L, m, out, ruas = certo('aceita e falta', aceita, lambda v: v <= P.FALTA_PESO)
        if mod not in P.TESTE: continue
        for modo in P.TESTE[mod]:
            E, pid, L, m, out, ruas = certo(f"faz{' ' + modo if modo else ''}", aceita, lambda v: v >= 3, passa=True, modo=modo); pagou = ' '.join(out)
            R[f'{mod} {modo}: a paga combinada chega'] = (f"{L['paga']} de prata" in pagou) if L.get('paga') and mod not in ('divida', 'quem_foi') else True
            certo(f"falha{' ' + modo if modo else ''}", aceita, lambda v: v <= 1, passa=False, modo=modo)
        if 'a' in op: E, pid, L, m, out, ruas = segue('b', passa=True)[:6]; R[f'{mod}: de graça, a pessoa lembra mais'] = E['gente'][L['de']]['estado'] != 'vivo' or _memoria(E, L['de'], pid, hoje) >= 3 + P.FIADO
        if mod == 'quem_foi': E, pid, L, m, out, ruas = certo('descobre e cala', aceita, lambda v: v <= 1, passa=True, fim='cala'); R['quem_foi: o ladrão lembra quem calou, e a rua não ouve o nome dele'] = _memoria(E, L['ladrao'], pid) >= 3 and not any(E['gente'][L['ladrao']]['nome'] in z for z in ruas); R['quem_foi: o ladrão entregue não perdoa, nem quem o criou: a tela o diz antes, a opinião cai a −3 ou pior, e a cama e o prato acabam'] = _entregue()
        if mod == 'divida': E, pid, L, m, out, ruas = certo('cobra e fica com a prata', aceita, lambda v: v <= -4, passa=True, fim='fica')
    # a companhia na estrada: o pedido diz o caminho e o perigo dele antes da resposta, a paga sobe com o perigo, e as piores estradas não se pedem
    import regiao, viagem
    E, pid, x, p0 = pedido('acompanha')
    if x:
        L = batida._L(E, pid); l = E['lugares'][L['est']]; t = porta.estrada_diz(E, L['est']); s = diz(caixa.responde, copy.deepcopy(E), x, 'a' if 'a' in E['mundo']['caixa'][x]['opcoes'] else 'b')
        R['acompanha: o caminho e o perigo dele estão no pedido e na resposta, com a hora de sair'] = t in ' '.join(E['mundo']['caixa'][x]['opcoes'].values()) and t in s and P.LEVA_AVISO[:-1] in s and regiao.perigo_diz(E, L['est']) in t and L['paga'] <= (P.BATE['acompanha']['paga'] + l['perigo'] - 1) * l['longe']
        # (o jogador de guerra) aceito o pedido, sair por aquela estrada sem ele para a ordem e pergunta; com ele, ou antes da resposta, não
        Z = copy.deepcopy(E); quieto(caixa.responde, Z, x, 'a' if 'a' in E['mundo']['caixa'][x]['opcoes'] else 'b'); f = viagem.espera_quem(Z, pid, L['destino'])
        R['acompanha: quem vai saindo sem ele para, e a tela dá as duas ordens'] = f"`viagem.py ir {L['destino']} com={L['de']}`" in f and f"`viagem.py ir {L['destino']} sozinho`" in f and not viagem.espera_quem(Z, pid, L['destino'], [L['de']]) and not viagem.espera_quem(E, pid, L['destino'])
        X = copy.deepcopy(E); X['mundo']['caixa'].pop(x); X['turno']['perguntas'] = []; X['gente'][pid]['marca']['porta'] = dict(porta._m(X, pid), L=None, quem=[])
        for e, o in regiao.estradas(X, L['onde']): X['lugares'][e]['bando'] = 40
        R['acompanha: quando todas as estradas dali são das piores, ninguém pede companhia'] = not quieto(batida.bate, X, pid, 'acompanha')
        # (a conferência) longe de quem espera, a tela mandava ir para onde ele já estava
        Y = copy.deepcopy(Z); Y['gente'][pid]['lugar'] = L['destino']; t = batida.como(Y, pid, batida._L(Y, pid)); R['acompanha: longe de quem espera, a tela manda voltar primeiro'] = 'volte lá' in t and E['lugares'][L['onde']]['nome'] in t and t.index('volte lá') < t.index('viagem.py')
    # quem sabe fazer não pede: com o lugar inteiro Treinado nisto, ninguém bate por isto
    for mod in P.SABE:
        E, pid, x, p0 = pedido(mod); L = x and batida._L(E, pid); bateu = []
        for sabem in (False, True) if x else ():
            X = copy.deepcopy(E); X['mundo']['caixa'].pop(x); X['turno']['perguntas'] = []; X['gente'][pid]['marca']['porta'] = dict(porta._m(X, pid), L=None, quem=[])
            for k in porta._moradores(X, L['onde']) if sabem else (): X['gente'][k]['maestria'] = dict(X['gente'][k].get('maestria') or {}, **{P.MAOS[P.SABE[mod]][0]: 6})
            bateu.append(bool(quieto(batida.bate, X, pid, mod)))
        R[f'{mod}: quem é Treinado nisto não pede isto'] = bateu == [True, False] and not batida._sabe(E, L['de'], mod)
    # a mão conta: mais mão, caso mais difícil; e a calma soma
    E, pid, x, p0 = pedido('marca'); L = batida._L(E, pid); a = batida.conta(E, pid, L); b = batida.conta(E, pid, L, '', True); R['a calma soma no dado e na tela'] = b['mais'] == a['mais'] + P.CALMA and b['chance'] > a['chance']
    ch = [max(batida.conta(*pedido(k)[:2], batida._L(*pedido(k)[:2]), m)['chance'] for m in P.TESTE[k]) for k in P.TESTE if pedido(k)[2] and P.CONTRA[0] < batida._L(*pedido(k)[:2])['contra'] < P.CONTRA[1]]; R[f"procuram-no para o que está ao alcance dele, no jeito em que ele é melhor: de {100 * min(ch):.0f}% a {100 * max(ch):.0f}%"] = min(ch) >= P.CHANCE_ALVO[0] - 0.001 and max(ch) <= P.CHANCE_ALVO[1] + 0.06
    # (a conferência) a conta vale pelo jeito em que ele é melhor: medida só pelo primeiro, cobrava-se a dívida pelo medo com 95%; e, com o teto em 45, o mago gnomo nascia com 83%
    alto = []
    for i in range(11):
        for j in range(2):
            E, pid = nascido(i, j); lid = E['gente'][pid]['lugar']; est = next(z for z in E['gente'] if z != pid and E['gente'][z]['lugar'] == lid)
            for k in P.TESTE:
                L = dict(mod=k, de=est, alvo=est, onde=lid, fase='aberta', ate=E['relogio']['dia'] + 5, desde=E['relogio']['dia'])
                try: L['contra'] = batida._calibra(E, pid, L, random.Random(f'{i}{j}{k}'))
                except (KeyError, TypeError, StopIteration): continue
                alto.append((max(batida.conta(E, pid, L, m)['chance'] for m in P.TESTE[k]), L['contra'], k, i, j))
    R[f'{len(alto)} pedidos de 22 personagens: no melhor jeito, até {100 * max(alto)[0]:.0f}% (número até {max(z[1] for z in alto)})'] = len(alto) >= 100 and max(alto)[0] <= P.CHANCE_ALVO[1] + 0.06
    E, pid, x, p0 = pedido('marca'); L = batida._L(E, pid)
    descansa(E, pid); c = batida.conta(E, pid, L); n = sum(teste.rola(E, 'a prova', c['atributo'], c['contra'], mais=c['mais'], quem=pid)['passou'] for _ in range(4000)) / 4000; R[f"4.000 dados: {100 * n:.1f}% onde a tela diz {100 * c['chance']:.1f}%"] = abs(n - c['chance']) < 0.03
    return _fim('PT8 A PORTA BATE PARA TODOS', R, f'{sum(1 for k in P.BATE if pedido(k)[2])} moldes de {len(P.BATE)}; chance de {100 * min(ch):.0f}% a {100 * max(ch):.0f}%')


# ---------- PT9 ----------
def pt9():
    disco_em_branco(); R = {}; E, pid, x, p0 = pedido('vigia')
    if not x: return _fim('PT9 A NOITE DE GUARDA', {'alguém de 33 é procurado para guardar uma casa': False})
    L = batida._L(E, pid); aceita = 'a' if 'a' in E['mundo']['caixa'][x]['opcoes'] else 'b'; s = diz(caixa.responde, E, x, aceita); R['ao aceitar, a mesa diz em quantas ele vence e em quantas morre'] = ('você vence' in s or ' vencem ' in s and bool(L.get('junto'))) and 'morre em' in s
    R['com alguém ao lado, os dois números dizem de quem são'] = f"você e {E['gente'][L['de']]['nome']} vencem 98, e você morre em 4" in batida.chance_diz(E, pid, dict(L, junto=L['de'], chance=0.98, risco=0.04))
    B = batida._bando(E, L); X = copy.deepcopy(E); g = X['gente'][L['de']]; g['nivel'] = 60; g['atributos'] = {k: 90 for k in g['atributos']}; quem = lambda Y: batida._a_vigia(Y, pid, L['onde'], estado.sorte(Y, 'a prova|vigia'), [L['de']]); Y = copy.deepcopy(E)
    for Z in (X, Y): Z['gente'][pid]['marca']['porta'] = dict(porta._m(Z, pid), quem=[])      # (quem bateu há pouco não bate de novo: aqui, a pergunta é outra)
    R['quem dá conta sozinho não pede companhia, e quem não dá, pede'] = not batida._da_conta(E, L['de'], B) and batida._da_conta(X, L['de'], B) and all(not r or (r['esp'], r['n']) != (L['esp'], L['n']) and not batida._da_conta(X, L['de'], batida._bando(X, r)) for r in [quem(X)]) and (quem(Y) or {}).get('de') == L['de']
    v, m = _briga([porta.inteiro(E, k) for k in (pid, L.get('junto')) if k], batida._bando(E, L), 200); R[f"a noite dita ({100 * L['chance']:.0f} e {100 * L['risco']:.0f}) é a que se mede com outro dado ({100 * v:.0f} e {100 * m:.0f})"] = abs(v - L['chance']) <= 0.13 and m <= L['risco'] + 0.09
    nota = f"dita: vence {porta.cem(L['chance'])} e morre em {porta.cem(L['risco'])}; medida de novo: {100 * v:.0f} e {100 * m:.0f}"; descansa(E, pid)
    while E['relogio']['bloco'] in M.ESCUROS: quieto(ato.esperar, E, pid, 1)
    R['de dia, a guarda é recusada, e a frase diz a hora'] = 'eles vêm de noite' in (recusa(batida.faz, E, pid, []) or '')
    while E['relogio']['bloco'] not in M.ESCUROS: quieto(ato.esperar, E, pid, 1)
    descansa(E, pid); conta0 = (E['lugares'][L['er']]['bichos'][L['esp']] if L.get('esp') else E['lugares'][L['est']]['bando']); s = diz(batida.faz, E, pid, []); L1 = batida._L(E, pid); R['de noite, abre a luta de verdade, e a ordem que a tela manda é a da conta'] = 'A LUTA ABRE' in s and f": {porta.ordem_simples(E['gente'][pid])}\"`" in s and L1['fase'] == 'luta' and bool(estado.luta_aberta(E))
    R['com a luta aberta, `faz` manda lutar'] = bool(recusa(batida.faz, E, pid, []))
    # a mesma noite, ganha e perdida: o resultado da luta é trocado na cópia, e as contas são as do jogo
    S = json.load(open(estado.arq_abre(L1['luta']), encoding='utf-8'))
    for fim in 'ABM':                                       # (M: perdida, e ele morre)
        X = copy.deepcopy(E); S1 = copy.deepcopy(S); S1['fim'] = 'A' if fim == 'A' else 'B'
        if fim == 'M': estado.aplica(X, 'mestre', [['pessoa', pid, 'estado', 'poe', 'morto']], texto='a prova: morreu de guarda')
        for f in S1['L']:
            if f['lado'] == 'B' and fim == 'A': f['estado'] = 'morto'
        X['turno']['lutas'] = []; m0 = X['gente'][L['de']]['moedas']; c0 = X['lugares'][L['onde']]['estoque'].get('comida', 0); b0 = X['gente'][pid]['moedas']; out = batida.da_luta(X, S1, estado.arq_abre(L1['luta'])); TELA.extend(out); v = _memoria(X, L['de'], pid, X['relogio']['dia'] - 1); c1 = (X['lugares'][L['er']]['bichos'].get(L['esp'], 0) if L.get('esp') else X['lugares'][L['est']]['bando'])
        if fim == 'A':
            R['ganha: a paga chega, o que veio sai da contagem, e quem pediu lembra'] = batida._L(X, pid) is None and X['gente'][pid]['moedas'] == b0 + L['paga'] and c1 == conta0 - L['n'] and v >= 3
            if L.get('esp'): R['ganha: o bicho da noite não paga também a missão do quadro'] = missoes._abates(X, pid, L['esp'], 0) == L['n'] and porta.serve(X, pid, 'caça', L['esp'], 0) == 0
        else: R['perdida: a casa paga, e a história fecha' if fim == 'B' else 'e se ele morre, também'] = (fim == 'B' or 'morreu de guarda' in ' '.join(out)) and batida._L(X, pid) is None and (X['lugares'][L['onde']]['estoque'].get('comida', 0) < c0 or X['gente'][L['de']]['moedas'] < m0) and c1 == conta0
        R[f"{dict(A='ganha', B='perdida', M='morto')[fim]}: a prata é a mesma, e o estado é inteiro"] = prata(X) == p0 and not estado.valida(X)
    for _ in range(40):                                     # e a luta de verdade, até o fim
        if json.load(open(estado.arq_abre(L1['luta']), encoding='utf-8'))['fim']: break
        diz(ato.luta_roda, E, estado.arq_abre(L1['luta']), [])
    R['a luta corrida até o fim fecha o pedido sozinha'] = batida._L(E, pid) is None and bool(porta._m(E, pid).get('fim')) and prata(E) == p0 and not estado.valida(E)
    return _fim('PT9 A NOITE DE GUARDA', R, nota)


# ---------- PT10 ----------
def pt10(N):
    R = {}; notas = []
    for i, j in ((9, 0), (0, 1)):
        E, pid = nascido(i, j); p0 = prata(E); quem = _nome_de(i, j); bateram = []; vistos = set(); juntos = semmis = 0; zero = {}; pior = {}; torto = None; hoje0 = E['relogio']['dia']; rivais = 0
        for d in range(N):
            anda(E, pid, 1); hoje = E['relogio']['dia']; L = batida._L(E, pid); enc = [y for y in (E['gente'][pid]['marca'].get('encomendas') or {}).get('L') or [] if y['fase'] in ('pedida', 'aberta')]
            if L and L['fase'] != 'sem' and L['xid'] not in vistos: vistos.add(L['xid']); bateram.append(hoje)
            for y in enc:
                if y['id'] not in vistos: vistos.add(y['id']); bateram.append(hoje)
            juntos += bool(enc) and bool(L) and L['fase'] != 'sem'; lid = E['gente'][pid]['lugar']; semmis += not alcance(E, pid)
            for xid, z in list(caixa.abertos(E)):
                if z.get('de') in E['gente'] and xid != porta._m(E, pid).get('fio'): diz(caixa.responde, E, xid, 'c' if 'c' in z['opcoes'] else z['padrao'])
            for k, l in E['lugares'].items():
                if l.get('tipo') in M.POVOADOS and mercado.tem_mercado(E, k): zero[k] = zero.get(k, 0) + 1 if l['estoque'].get('prata', 0) <= 0 else 0; pior[k] = max(pior.get(k, 0), zero[k])
            rivais += sum(1 for z in missoes.todas(E).values() if z.get('perto') and z.get('quem') and z['quem'] != pid)
            V = estado.valida(E)
            if V or prata(E) != p0 or E['gente'][pid]['estado'] != 'vivo': torto = (hoje, V[:2], prata(E) - p0, E['gente'][pid]['estado']); break
        vao = [b - a for a, b in zip(bateram, bateram[1:])]; notas.append(f"{quem}: {len(bateram)} batidas, de {min(vao, default='?')} em {max(vao, default='?')} dias"); R[f'{quem}: {N} dias, o estado inteiro e a prata igual' + (f': {torto}' if torto else '')] = not torto
        R[f'{quem}: a primeira batida no dia {bateram[0] - hoje0 if bateram else None}, e as outras a cada {vao} dias'] = bool(bateram) and bateram[0] - hoje0 <= P.PRIMEIRA[1] + 2 and all(P.INTERVALO[0] <= v <= P.INTERVALO[1] + 3 for v in vao)
        R[f'{quem}: nunca dois pedidos abertos'] = juntos == 0; R[f'{quem}: no máximo um dia em sessenta sem missão ao alcance ({semmis})'] = semmis <= max(1, N // 60);      # (a junção) quem ia receber passou o dia fora: no dia seguinte há outra
        R[f'{quem}: nenhuma loja mais de uma semana em zero (a pior: {max(pior.values())} dias)'] = max(pior.values()) <= M.SEMANA; R[f'{quem}: rival nenhum tomou a missão que é dele'] = rivais == 0
    return _fim(f'PT10 A VEZ E O MUNDO ({N} dias)', R, '; '.join(notas))


# ---------- PT11 ----------
def pt11():
    R = {}; bens = C.bens() + C.bens_magia() + C.bens_masmorra(); sem = str.maketrans('áàâãéêíóôõúç', 'aaaaeeiooouc'); maus = [b for b in bens for t in (b, estado.nome_bem(b), estado.nome_bem(b).upper(), estado.nome_bem(b).lower().translate(sem)) if porta.bem_de(t.split()) != b]
    R[f'os {len(bens)} bens da loja se dizem pelo nome' + (f': {maus[:4]}' if maus else '')] = not maus
    for t, e in (('comprar poção de cura Comum', 'comprar cura:0 1'), ('comprar 2 poções de cura comuns', 'comprar cura:0 2'), ('comprar poção de cura Comum 3', 'comprar cura:0 3'), ('vender 3 de couro Comum', 'vender couro:0 3'), ('vender couro Comum tudo', 'vender couro:0 tudo'), ('vender tudo', 'vender tudo'), ('comprar i0007', 'comprar i0007'),
                 ('preco metal Raro', 'preco metal:2 1'), ('comprar comida 5', 'comprar comida 5'), ('comprar comida 5 quem=ana', 'comprar comida 5 quem=ana'), ('funda 400', 'funda 400'), ('magia', 'magia')):
        R[f'`{t}`'] = porta.por_nome(t.split()) == e.split()
    E, pid = nascido(0, 0); E['gente'][pid]['moedas'] = 60; lid = E['gente'][pid]['lugar']; E['lugares'][lid]['estoque']['cura:0'] = max(4, E['lugares'][lid]['estoque'].get('cura:0', 0)); estado.grava(E); tem = E['gente'][pid]['carga'].get('cura:0', 0); custa = mercado.custa(E, lid, 'cura:0', 1, pid)
    quieto(mercado.main, 'comprar poção de cura Comum'.split()); X = estado.carrega(); R['pela linha de comando: compra 1, pelo preço de `cura:0`'] = X['gente'][pid]['carga'].get('cura:0', 0) == tem + 1 and X['gente'][pid]['moedas'] == 60 - custa and mercado.prata_do_mundo(X) == prata(E)
    R['vender sem dizer quantas pergunta, com o nome inteiro'] = 'poção de cura Comum' in (recusa(mercado.main, 'vender poção de cura Comum'.split()) or ''); R['o nome que a loja não conhece é recusado inteiro'] = 'poção de sorte' in (recusa(mercado.main, 'comprar poção de sorte'.split()) or '')
    R['o que é crime segue crime'] = 'crime' in (recusa(mercado.main, 'comprar veneno de lâmina Comum'.split()) or ''); return _fim('PT11 O BEM PELO NOME', R)


# ---------- PT12 ----------
def pt12():
    R = {}; E, pid = nascido(0, 0, marco=False); lid = E['gente'][pid]['lugar']; R['nascer num mundo sem a porta não põe nada na caixa nem no quadro'] = not porta._m(E, pid) and not any(z.get('perto') for z in missoes.todas(E).values()) and not (E['mundo'].get('caixa') or {})
    R['a mesa, o `ver` do Mestre e a virada ficam calados'] = porta.mesa(E) == [] and porta.so_mestre(E) == []; n = E['relogio']['eventos']; porta.virada(E); R['a virada não gera evento nenhum'] = E['relogio']['eventos'] == n
    p0 = prata(E); g, s = _come(E, pid); R['a comida se paga como sempre'] = g > 0 and 'sem pagar' not in s; E['lugares'][lid]['estoque'].pop('prata', None) if False else None
    anda(E, pid, 12); R['doze dias: ninguém bate, nenhuma missão de perto, o estado inteiro'] = not porta._m(E, pid) and not any(z.get('perto') for z in missoes.todas(E).values()) and not estado.valida(E) and prata(E) == p0
    F = fio.de(E, pid); n0 = set(E['mundo'].get('noticias') or {}); frentes.passo(E, F['frente'], 'a prova'); R['o relógio do inimigo anda calado'] = not [k for k, z in (E['mundo'].get('noticias') or {}).items() if k not in n0 and 'fio' in (z.get('tags') or [])]
    estado.grava(E); R['`porta.py ver` diz que a porta não entrou'] = 'ainda não entrou' in (recusa(porta.main, ['ver']) or ''); return _fim('PT12 SEM O MARCO', R)


# ---------- PT13 ----------
TORTO = ((r'—|–', 'travessão'), (r'\bNone\b|\bnan\b|\bTrue\b|\bFalse\b', 'palavra de máquina'), (r'\{[a-z_]*\}', 'chave sem nome'), (r'\bde (o|a|os|as) [A-ZÁÉÍÓÚÂÊÔÃÕÇ]', 'contração torta (de o)'), (r'\bem (o|a|os|as) [A-ZÁÉÍÓÚÂÊÔÃÕÇ]', 'contração torta (em o)'), (r'(?<!\.)\.\.(?!\.)', 'dois pontos finais'), (r' ,| \.(?!\w)|,,', 'espaço antes do ponto'))


def pt13():
    R = {}; txt = []
    for mod in P.BATE:
        E, pid, x, p0 = pedido(mod)
        if not x: continue
        X = E['mundo']['caixa'][x]; txt += [X['pede'], X.get('motivo') or '', *X['opcoes'].values()] + caixa.linhas(E); diz(caixa.responde, E, x, 'a' if 'a' in X['opcoes'] else 'b'); mm = batida.mesa(E, pid); txt += mm + batida.ver(E, pid) + [batida.como(E, pid, batida._L(E, pid))]
        R[f'{mod}: uma linha só na mesa ({len(mm[0].encode())} bytes)'] = len(mm) == 1 and len(mm[0].encode()) <= 330 and '\n' not in mm[0]; oculto = [E['gente'][k]['nome'] for k in (batida._L(E, pid).get('ladrao'), batida._L(E, pid).get('quem')) if k]
        R[f'{mod}: o que é do Mestre não vai à mesa'] = not any(o in ' '.join(mm + batida.ver(E, pid) + [X['pede'], X.get('motivo') or '']) for o in oculto) and (not oculto or any(o in ' '.join(batida.so_mestre(E, pid)) for o in oculto))
    todos = txt + TELA; fora = {}      # fora das crases: ali o código é o comando
    for t in todos:
        limpo = re.sub(r'— RODADA \d+ —', '', re.sub(r'`[^`]*`', '`', t))      # (o cabeçalho da rodada é da luta, de antes da porta)
        for rx, nome in TORTO:
            z = re.search(rx, limpo)
            if z: fora.setdefault(nome, limpo[max(0, z.start() - 40):z.end() + 30].replace('\n', ' / '))
        z = re.search(r'\b[a-zç]+_[a-zç_]+\b', re.sub(r'\([^)]*\.json[^)]*\)|\S*/\S*|\[[^\]]*\]', '', limpo))
        if z and 'porta' in _de_quem_e(t): fora.setdefault('nome de código', limpo[max(0, z.start() - 40):z.end() + 30].replace('\n', ' / '))
    R[f'{len(todos)} falas lidas: nada torto' + (f': {list(fora.items())[:4]}' if fora else '')] = not fora
    return _fim('PT13 A TELA', R)


def _de_quem_e(t): return 'porta' if 'porta.py' in t or 'caixa.py' in t or 'espera você' in t else ''


# ---------- PT14: o que a conferência achou ----------
def _nasce_outro(E, pid):
    """o personagem morreu sem herdeiro: nasce um estranho no mesmo mundo. O id dele"""
    if E['gente'][pid]['estado'] == 'vivo': estado.aplica(E, 'mestre', [['pessoa', pid, 'estado', 'poe', 'morto']], texto='a morte da prova')
    quieto(cria.reabre, E, True); quieto(cria.nasce, E, 'humano', 0, 'fio', 'Outro', build='a'); return estado.eu(E)


def _aceita(E, pid, x): diz(caixa.responde, E, x, 'a' if 'a' in E['mundo']['caixa'][x]['opcoes'] else 'b'); return batida._L(E, pid)


def pt14():
    disco_em_branco(); R = {}; caixa_ = lambda E: E['mundo']['caixa']
    # a cama
    E, pid = nascido(0, 0); lid = E['gente'][pid]['lugar']; E['lugares'][lid].pop('cama', None); t = '\n'.join(turno._aqui(E)); R['a linha do lugar não nega a cama que ele tem'] = porta.lar(E, pid) is not None and 'dormir: cama sem pagar' in t and 'dorme-se no chão' not in t
    # morreu com a história aberta
    for mod in ('perdido', 'doente', 'divida'):
        E, pid, x, p0 = pedido(mod)
        if not x: continue
        L = _aceita(E, pid, x); al = L['alvo']
        if mod == 'divida':
            with dado(True): diz(batida.faz, E, pid, [])
            p0 = None                                       # (a prata que ia na bolsa de quem morre segue a regra de sempre: não é conta da porta)
        velhas = [k for k, m in missoes.todas(E).items() if m.get('perto') and m.get('para') == pid and m['estado'] == 'aberta']; o = _nasce_outro(E, pid); M1 = missoes.todas(E)
        R[f'{mod}: ele morreu, e a história acabou sem ele'] = batida._L(E, pid) is None and (E['gente'][al]['estado'] == 'morto' or E['gente'][al]['lugar'] == L['onde'] and not E['gente'][al]['marca'].get('u_doente')) and len(porta._m(E, pid).get('fim') or []) >= 1 and not estado.valida(E) and p0 in (None, prata(E))
        R[f'{mod}: o que nasce depois não acha no quadro a conta da briga do morto'] = bool(velhas) and all(M1[k]['estado'] == 'venceu' for k in velhas) and any(m.get('para') == o and m['estado'] == 'aberta' for m in M1.values())
        R[f'{mod}: a caixa só tem o que é dele'] = all(z.get('fim') is not None or k == porta._m(E, o).get('fio') for k, z in caixa_(E).items())
    E, pid, x, p0 = pedido('volta')
    if x:
        estado.aplica(E, 'mestre', [['pessoa', pid, 'estado', 'poe', 'morto']], texto='a morte da prova'); s = diz(caixa.responde, E, x, 'a'); R['responder ao que pediram a um morto diz que ele morreu, e não promete nada'] = 'que morreu' in s and batida._L(E, pid) is None and caixa_(E)[x]['fim'] is not None and not estado.valida(E)
    E, pid, x, p0 = pedido('vigia')
    if x and batida._L(E, pid).get('esp'):
        L = _aceita(E, pid, x); arq = 'lutas/prova.json'; estado.aplica(E, 'mestre', [batida._com(E, pid, dict(L, fase='luta', luta=arq)), ['pessoa', pid, 'estado', 'poe', 'morto']], texto='a morte da prova'); c0 = E['lugares'][L['er']]['bichos'][L['esp']]
        s = batida.da_luta(E, dict(fim='B', L=[dict(lado='B', estado='morto')]), estado.arq_abre(arq)); R['morreu na noite de guarda: o bicho que caiu sai da contagem, e a casa ficou sem guarda'] = E['lugares'][L['er']]['bichos'].get(L['esp'], 0) == c0 - 1 and batida._L(E, pid) is None and bool(s) and not estado.valida(E)
    # quem pediu foi embora
    E, pid, x, p0 = pedido('perdido')
    if x:
        L = _aceita(E, pid, x); la = next(k for k in porta.a_um_dia(E, L['onde']) if k != L['onde']) if len(porta.a_um_dia(E, L['onde'])) > 1 else next(k for k, l in E['lugares'].items() if l.get('tipo') in M.POVOADOS and k != L['onde'])
        estado.aplica(E, 'mestre', [['pessoa', L['de'], 'lugar', 'poe', la]], texto='a mudança da prova'); op = gente.opiniao(E, L['de'], pid)[0]; anda(E, pid, 1); R['quem pediu foi morar noutra vila: o pedido se solta sem culpa, e quem se perdeu volta'] = batida._L(E, pid) is None and 'foi embora' in porta._m(E, pid)['fim'][-1] and gente.opiniao(E, L['de'], pid)[0] >= op and E['gente'][L['alvo']]['lugar'] == L['onde'] and not estado.valida(E)
    for mod in ('doente', 'volta', 'divida'):               # (a conferência) quem ele ia tratar ou cobrar foi embora, e o dado rolava ali mesmo
        E, pid, x, p0 = pedido(mod)
        if not x: continue
        L = _aceita(E, pid, x); la = next(k for k, l in E['lugares'].items() if l.get('tipo') in M.POVOADOS and k != L['onde']); estado.aplica(E, 'mestre', [['pessoa', L['alvo'], 'lugar', 'poe', la]], texto='a mudança da prova'); t0 = estado.agora(E); descansa(E, pid)
        with dado(True): s = diz(batida.faz, E, pid, [])
        R[f'{mod}: a outra pessoa se mudou: a história se solta, sem dado e sem culpa'] = 'foi embora' in s and E['gente'][L['alvo']]['nome'] in s and batida._L(E, pid) is None and estado.agora(E) == t0 and not (E['gente'][L['alvo']].get('marca') or {}).get('u_doente') and p0 == prata(E) and not estado.valida(E)
    # a paga e o prazo se negociam uma vez cada (ganha quatro vezes no mesmo dia, a paga ia de 17 a 40)
    for mod in ('casa', 'mau_olhado', 'perdido', 'marca'):
        E, pid, x, p0 = pedido(mod)
        if x and batida._L(E, pid).get('paga') and not batida._L(E, pid).get('troca'):
            E['gente'][batida._L(E, pid)['de']]['moedas'] += 500; g = porta.negocia(E, x, 'paga', 'medio'); estado.aplica(E, 'mestre', g[2], texto='a prova: a paga negociada'); g = porta.negocia(E, x, 'prazo', None); estado.aplica(E, 'mestre', g[2], texto='a prova: o prazo negociado')
            R['a paga e o prazo se negociam uma vez cada'] = all('já mudou uma vez' in (recusa(porta.negocia, E, x, k, 'grande') or '') for k in ('paga', 'prazo')) and not estado.valida(E); break
    # largar quem está na estrada com ele
    E, pid, x, p0 = pedido('acompanha')
    if x:
        import viagem
        L = _aceita(E, pid, x); enc = viagem._encontro; viagem._encontro = lambda *a, **k: None
        try:
            descansa(E, pid); diz(viagem.ir, E, pid, L['destino'], (L['de'],), (), True); na = estado.viajante(E, L['de']) == pid; R['não se larga quem está na estrada com ele'] = na and 'na estrada com você' in (recusa(batida.larga, E, pid) or '') and batida._L(E, pid) is not None
            for _ in range(12):
                if not estado.viajante(E, pid): break
                descansa(E, pid); diz(viagem.segue, E, pid)
        finally: viagem._encontro = enc
        R['quem já chegou com ele não se larga: fecha-se com `faz`'] = 'porta.py faz' in (recusa(batida.larga, E, pid) or '') and 'até' in diz(batida.faz, E, pid, []) and batida._L(E, pid) is None and not estado.valida(E)
    # as perguntas abertas dizem o que a caixa diz
    E, pid, x, p0 = pedido('perdido')
    if x:
        import fala
        da = lambda: next((q for q in E['turno']['perguntas'] if q.get('caixa') == x), None); L = batida._L(E, pid); estado.aplica(E, 'mestre', [['pessoa', L['de'], 'moedas', 'soma', 300]], texto='a bolsa da prova'); de, _, _, ef = fala._caixa_pedido(E, pid, x, 'paga', 'grande'); antes = da()['opcoes']['a']; estado.aplica(E, 'fala', ef, quem=[pid], texto='a paga da prova'); porta.em_dia(E, x); nova = batida._L(E, pid)['paga']
        R['negociada a paga, a pergunta aberta ao jogador diz a nova'] = nova > L['paga'] and f'por {nova} de prata' in da()['opcoes']['a'] and da()['opcoes']['a'] != antes
        f = porta._m(E, pid)['fio']; tem = any(q.get('caixa') == f for q in E['turno']['perguntas']); diz(fio.investigar, E, pid); anda(E, pid, 1); R['o pedido que se resolveu por outra porta sai das perguntas'] = tem and not any(q.get('caixa') == f for q in E['turno']['perguntas']) and da() is not None
        anda(E, pid, 4); R['e o que venceu também'] = caixa_(E)[x]['fim'] is not None and da() is None
    # a dívida não é mina: o devedor rico não deve quinhentos
    E, pid = nascido(3, 0); lid = E['gente'][pid]['lugar']; res = batida._res(E, pid, lid)
    for k in res: E['gente'][k]['moedas'] = 1300
    ds = [batida._a_divida(E, pid, lid, estado.sorte_fixa(E, f'prova|{i}'), res) for i in range(40)]; vs = [d['valor'] for d in ds if d]; R[f'a dívida que ele pode cobrar (e com que pode ficar) tem teto ({max(vs, default=0)} de prata, de um devedor com 1300)'] = bool(vs) and max(vs) <= 80 and max(d['quer'] for d in ds if d) <= 20
    # a Brecha
    import unica, unica_gente
    E, pid, x, p0 = pedido('divida'); g, te, cu = unica.gasta, unica_gente._tenta, []
    unica.gasta = lambda *a, **k: []; unica_gente._tenta = lambda E_, *a, **k: cu.append(1) or dict(teste.rola(E_, 'a prova', 'Vontade', 1, quem=pid), passou=True); n = dict(vale_para=('missão', 'venceu'), soma=0, opiniao_falha=-1)
    try:
        f = porta._m(E, pid)['fio']; br = lambda E_, y, l: unica_gente._brecha(E_, pid, 'brecha', n, pedido=y, letra=l); R['a Brecha não ouve o fio nem aceita pedido: recusa antes do dado'] = 'Nada mudou' in (recusa(br, E, f, 'a') or '') and 'Nada mudou' in (recusa(br, E, x, 'a') or '') and not cu and caixa_(E)[x]['fim'] is None and caixa_(E)[f]['fim'] is None
        L = batida._L(E, pid); fr = (fio.de(E, pid) or {}).get('frente'); passo = lambda: frentes.todas(E)[fr]['passo']; a = passo(); op = gente.opiniao(E, L['de'], pid)[0]; q = caixa_(E)[f]['de']; oq = gente.opiniao(E, q, pid)[0]; diz(br, E, f, 'c'); s = diz(br, E, x, 'c')
        R['pela Brecha, calar o fio não dá tempo a ninguém nem faz mágoa'] = passo() == a and gente.opiniao(E, q, pid)[0] == oq and caixa_(E)[f]['fim'] == 'c'
        R['pela Brecha, dizer não a quem bateu não custa a opinião, e a história segue sem ele'] = 'sem o custo (1 ' in s and gente.opiniao(E, L['de'], pid)[0] == op and (batida._L(E, pid) or {}).get('fase') == 'sem'
        _acaba(E, pid, 4); R['e acaba, com nome de gente'] = batida._L(E, pid) is None and bool(porta._m(E, pid).get('fim')) and not estado.valida(E)
    finally: unica.gasta, unica_gente._tenta = g, te
    return _fim('PT14 A CONFERÊNCIA', R)


PROVAS = dict(PT1=pt1, PT2=pt2, PT3=pt3, PT4=pt4, PT5=pt5, PT6=pt6, PT7=pt7, PT8=pt8, PT9=pt9, PT10=pt10, PT11=pt11, PT12=pt12, PT13=pt13)
PROVAS['PT14'] = pt14; PROVAS['PT13'] = PROVAS.pop('PT13')      # a tela lê por último o que as outras ouviram


def provas(n=60, so=()):
    out = []
    try:
        for k, f in PROVAS.items():
            if so and k not in so: continue
            os.environ['MOTOR10_MUNDO'] = PASTA + '/mundo'; r = f(n) if k == 'PT10' else f(); out.append(r)
            if __name__ == '__main__': print(f"  {'passa' if r[2] else 'FALHA'}  {r[0]}: {r[1]}", flush=True)
    finally: shutil.rmtree(PASTA, ignore_errors=True)
    return out


if __name__ == '__main__':
    res = provas(next((int(x) for x in sys.argv[1:] if x.isdigit()), 60), [x for x in (_OP.get('so') or '').split(',') if x])
    print(f"\n{sum(p for _, _, p in res)} de {len(res)} provas passam."); sys.exit(0 if all(p for _, _, p in res) else 1)
