#!/usr/bin/env python3
"""provas_oficio.py — MOTOR 10: O BANCO DE PROVAS DO OFÍCIO (etapa 2: forjar, consertar, ajustar).

As metas são as do contrato (projeto/ETAPA2.md, seção 5). As provas rodam em mundos de rascunho (a vila de prova do provas_mundo, com uma oficina);
nunca num save. O dado é o de verdade (teste.rola): por isso as medidas de chance trazem também a conta exata, e a escada é medida em muitas vidas.

O ROBÔ FERREIRO vive de verdade: dorme na cama e paga, come e paga, trabalha na bancada enquanto o corpo deixa (3,5 blocos por dia), vive do jornal
da oficina, e tem a matéria e o núcleo de cada obra na mão. Ele segue o caminho comum: um degrau de cada vez, e só abre a obra de um degrau quando
tem a mão que a obra pede (tabelas_oficio.MAO_DA_OBRA). Repete o degrau até a peça nascer, com matéria e núcleo novos a cada obra.
A MEDIDA DA ESCADA é o dia em que metade das vidas já tinha a peça (quem nunca a teve conta como nunca). A linha diz também quando a primeira obra fecha.
A LENDÁRIA É DIFERENTE, por decisão do jogador, e a prova dela julga DUAS coisas: (i) o dia em que a primeira OBRA fecha (a primeira tentativa: dias 300 a 450);
(ii) a peça é RARA DE PROPÓSITO: nasce até o Dia 450 em pelo menos uma vida e em menos da metade delas (RARA_DE_PROPOSITO). É isto que é só dela:
se a chance subir e a Lendária passar a nascer na metade das vidas, ou se deixar de nascer, a prova falha.
Uma linha à parte ("o ritmo da bancada") confere a outra leitura da meta: o dia em que a primeira obra de cada categoria fecha, acerte ou não.

A FORJA DE QUATRO PARTES (decisão do jogador, Dia 310; projeto/etapa_310/DESENHO.md, seção 1): a obra da forja e do couro rola quatro dados (a matéria, o processo, a técnica, e o
acaso ou a paciência), e TODO atributo de quem forja conta. As metas dela: as chances de quem forja (os PERFIS, do recém-nascido ao melhor possível), cada um dos nove atributos (Q2),
a conta da mesa e o dado de verdade (Q3), as escolhas (Q4), o peso ligado e desligado (Q5), o uso (Q6), o povo e a obra velha (Q7). O robô da ESCADA leva, em cada degrau, os
atributos do ferreiro que a meta daquela obra descreve (DEGRAU_ATR), como leva a matéria, o núcleo e as ferramentas: as janelas em dias seguem as de antes. Ao lado dele, o mesmo robô
SEM os atributos entregues: só os do berço, o que sobe de nível e o que a bancada treina.
A REVISÃO DA ETAPA (Dia 310): A PEÇA RUBRA LARGADA (quem viu os dados e larga perde a matéria e o núcleo; a mesa e a ajuda dizem antes) · O TETO DA LENDÁRIA (ninguém passa de 90% nos quatro
dados, em escolha nenhuma; a mesa diz o corte quando ele morde) · O RECÉM-NASCIDO DO BANCO (o perfil das metas é o ferreiro que o cria.py faz nascer; o aparelhado é outro, e a meta diz qual) ·
A MESA E O DONO (a oficina não promete "uma acima da matéria" a quem não tem a mão de Treinado; "os efeitos das suas ferramentas" só leva o que é delas).

A PARTE 2, FASE 1a (projeto/etapa_efeitos/DESENHO.md, seções 5 e 10): as metas B2 (a conta exata é a regra: o motor contra a regra da obra escrita
aqui de outro jeito, e contra o dado de verdade) e FJ1 a FJ10 (a faixa pela conta exata e as tabelas dela; o dado de verdade; a monotonia; o teto; o teto de efeitos e o cheio; a escolha; as ferramentas; a loja com o poupa-ferro;
o dom escondido pela faixa; a mesa). Só elas: `python3 provas_oficio.py faixa [N]`.
Uso: python3 provas_oficio.py [N]      N = o tamanho das amostras (padrão 300): N ÷ 10 vidas inteiras do robô e N ÷ 15 curtas (no mínimo 20 de cada), 2 × N obras por medida de chance
     (o `python3 provas_mundo.py` também roda este banco)
"""
import contextlib, copy, io, json, math, os, shutil, sys, tempfile
import tabelas as T
import tabelas_mundo as M
import tabelas_oficio as O
import tabelas_atributos as TA
import estado, ato, oficio, teste
import provas_mundo as PM
from itens import item
from pessoas import ficha

JANELAS = {2: (15, 30), 3: (45, 80), 4: (130, 200), 5: (300, 450)}      # o contrato: o dia em que a primeira peça de cada categoria sai
PELA_OBRA = (5,)            # DECISÃO DO JOGADOR (MUDANCAS.md, etapa 2, terceira volta): a Lendária é difícil de propósito. A chance não sobe; a meta dela é o dia em que a
                            # primeira OBRA Lendária FECHA (a primeira tentativa), acerte ou não. Nas outras categorias a meta segue sendo o dia em que a peça NASCE.
SOZINHO_EPICA = 110         # (o Dia 310) o robô sem os atributos entregues: até quando a primeira Épica dele sai (medido: do Dia 66 ao 74)
RARA_DE_PROPOSITO = (1, 0.5)        # ... e a peça Lendária é rara de propósito: até o Dia 450 nasce em pelo menos tantas vidas (1) e em MENOS desta fração delas (a metade). Medido: de 3 a 12 de 30
ROBO = dict(nivel=4, afinidade=60, alcance=5, dias=450, curta=240)       # o robô: a melhor oficina, o preparo todo, os atributos de cada degrau (DEGRAU_ATR), mão de Leigo
                                                                         # (a vida curta para na primeira Única, ou no dia `curta`: só engrossa a amostra das três primeiras metas)
MELHOR = dict(nivel=4, afinidade=100, alcance=5, mao=8)                  # o melhor ferreiro possível: Lendário, oficina 4, preparo 8 (e Afinidade 100)
VILA = dict(nivel=1, afinidade=50, mao=2, fogo=1, bigorna=1, receita=0, ajudante=0)     # um Iniciante em oficina de vila: o fogo e a bigorna da vila servem até o Incomum; a receita e o ajudante dele, ao Comum

# OS FERREIROS DAS METAS (o Dia 310: DESENHO.md da etapa_310, 1.5): os nove atributos que entram numa obra da forja (na ordem de NOVE), a mão, a oficina, o preparo (o alcance de cada
# um), a categoria do martelo e da tenaz, e os nós da árvore que somam na obra. (A mão anda de 2 em 2: o Mestre tardio, que o contrato põe entre o 7 e o 8, fica no 6, o degrau que existe)
NOVE = ('Força', 'Agilidade', 'Vigor', 'Vontade', 'Percepção', 'Afinidade', 'Inteligência', 'Sabedoria', 'Sorte')
TRES = dict(receita=1, fogo=1, bigorna=1)
BERCO = dict(receita=0, fogo=1, bigorna=1)      # o que o berço da forja dá de verdade (cria.py): a receita só até o Comum; o fogo e a bigorna da vila, até o Incomum
PERFIS = {
    'iniciante': dict(at=(50,) * 9, mao=2, nivel=1, prep={}, ferro=None, nos=()),                                       # quem não tem nada: nem preparo, nem ferramenta, nem atributo
    'recém-nascido': dict(at=(65, 50, 65, 50, 45, 65, 55, 55, 45), mao=2, nivel=1, prep=BERCO, ferro=None, nos=()),    # o berço da forja COMO O cria.py O FAZ NASCER (a revisão do Dia 310): sem martelo de forja nem tenaz,
                                                                                                                        # a receita só até o Comum. Era o de baixo, e a regra dizia dele o que só o aparelhado faz (66% na Incomum)
    'recém-nascido aparelhado': dict(at=(65, 50, 65, 50, 45, 65, 55, 55, 45), mao=2, nivel=1, prep=TRES, ferro=0, nos=()),      # o mesmo, já com o martelo de forja e a tenaz Comuns e a receita da Incomum (o perfil do contrato, DESENHO 1.5)
    'Ferord': dict(at=(69, 50, 61, 50, 54, 75, 53, 58, 39), mao=4, nivel=1, prep=TRES, ferro=0, nos=()),               # o Ferord do Dia 310
    'Treinado de build': dict(at=(75, 60, 68, 55, 62, 75, 62, 62, 52), mao=4, nivel=2, prep=dict(receita=2, fogo=2, bigorna=2), ferro=1, nos=('forja_dura',)),
    'Mestre do mundo': dict(at=(78, 65, 77, 52, 52, 41, 58, 54, 44), mao=6, nivel=3, prep=dict.fromkeys(O.PREPAROS, 5), ferro=2, nos=('forja_dura', 'forja_brasa')),
    'Mestre de build': dict(at=(82, 68, 75, 60, 68, 78, 68, 68, 58), mao=6, nivel=3, prep=dict.fromkeys(O.PREPAROS, 5), ferro=2, nos=('forja_dura', 'forja_brasa')),
    'Mestre tardio': dict(at=(88, 75, 80, 65, 75, 85, 75, 75, 65), mao=6, nivel=4, prep=dict.fromkeys(O.PREPAROS, 5), ferro=3, nos=('forja_dura', 'forja_brasa')),
    'Lendário de build': dict(at=(95, 85, 88, 70, 85, 95, 85, 82, 75), mao=8, nivel=4, prep=dict.fromkeys(O.PREPAROS, 5), ferro=4, nos=('forja_dura', 'forja_brasa', 'forja_nucleo')),
    'melhor possível': dict(at=(100,) * 9, mao=8, nivel=4, prep=dict.fromkeys(O.PREPAROS, 5), ferro=5, nos=('forja_dura', 'forja_brasa', 'forja_nucleo'))}
# O ROBÔ DA ESCADA, degrau a degrau: os atributos do ferreiro que a meta de cada obra descreve (1.5), entregues como a matéria, o núcleo e as ferramentas da categoria
DEGRAU_ATR = {0: 'recém-nascido', 1: 'recém-nascido', 2: 'Treinado de build', 3: 'Mestre de build', 4: 'Mestre tardio', 5: 'Lendário de build'}


# ---------- montar um mundo de rascunho ----------
def oficina_de_prova(semente=1, nivel=1, afinidade=50, mao=0, prata=30, fogo=None, bigorna=None, receita=None, ajudante=None, carga=None):
    """a vila de prova, com uma oficina. Atributo e grau de ofício não têm verbo no gravador: quem os dá é a mão do gerador, aqui."""
    E = PM.vila(semente, prata); eu = E['gente']['eu']; eu['atributos']['Afinidade'] = afinidade; eu['grau_oficio'] = 'aprendiz'
    ef = [['lugar', 'vila', 'oficina', 'poe', nivel]] if nivel is not None else []
    ef += [['lugar', 'vila', 'preparo.' + k, 'poe', v] for k, v in (('fogo', fogo), ('bigorna', bigorna)) if v is not None]
    ef += [['pessoa', 'eu', 'marca.prep_' + k, 'poe', v] for k, v in (('receita', receita), ('ajudante', ajudante)) if v is not None]
    if mao: ef.append(['pessoa', 'eu', 'maestria.forja', 'poe', mao])
    ef += [['pessoa', 'eu', 'carga.' + k, 'soma', n] for k, n in (carga or {}).items()]
    if ef: estado.aplica(E, 'gera', ef, onde='vila', texto='a oficina de prova')
    return E


def doze(E, valores, quem='eu'):
    """a mão do gerador: esta pessoa com os nove atributos da obra (na ordem de NOVE; ou um {atributo: valor}, e os outros em 50), num mundo que já vive pela regra dos doze (o Carisma, a Astúcia e a Empatia em 50)"""
    E['mundo'].setdefault('oculto', {})[TA.MARCO] = E['relogio']['dia']; p = E['gente'][quem]
    p['atributos'].update(dict(dict.fromkeys(NOVE, 50), **valores) if isinstance(valores, dict) else dict(zip(NOVE, valores)), Carisma=50, Astúcia=50, Empatia=50); p['pv'] = estado.pv_max(p)
    return E


def ferreiro_de(perfil, semente=1, prata=300, ajustes=None):
    """um dos ferreiros das metas (PERFIS), no mundo de prova dele. ajustes: {atributo: valor}, para mudar um só"""
    f = PERFIS[perfil]; E = oficina_de_prova(semente, nivel=f['nivel'], mao=f['mao'], prata=prata, **{k: f['prep'].get(k) for k in O.PREPAROS}); doze(E, f['at'])
    if ajustes: E['gente']['eu']['atributos'].update(ajustes)
    if f['nos']: E['gente']['eu']['arvore'] = list(f['nos'])
    if f['ferro'] is not None: estado.aplica(E, 'gera', [['item', 'nasce', item('ferramenta', f['ferro'], forma=x, dono='eu')] for x in ('martelo', 'tenaz')], onde='vila', texto='as ferramentas de prova')
    return E


def entrega(E, peca):
    """a matéria e o núcleo de uma obra, na mão de quem forja (por evento "gera"). Devolve o id do núcleo, ou None."""
    ef = [['pessoa', 'eu', 'carga.' + k, 'soma', n] for k, n in oficio.materia_de(peca).items()]
    nuc = O.pede_nucleo(peca['cat'])
    if nuc: ef.append(['item', 'nasce', dict(tipo='nucleo', cat=peca['cat'], nome=f"Núcleo {T.CATS[peca['cat']]} de prova", dur=[1, 1], dono='eu', onde=None, de='bicho de prova', historia=[])])
    estado.aplica(E, 'gera', ef, onde='vila', texto='a matéria de prova')
    return f"i{E['itens']['seq']:04d}" if nuc else None


def espada(cat, nome=None): return oficio.molde('arma', cat, nome or f'Espada {T.CATS[cat]} de prova', familia='espada')


def obra_pronta(E, cat, **escolha):
    """abre uma obra de espada desta categoria, com a matéria entregue, e põe os blocos no fim (sem viver os dias): falta só o teste. escolha: quarto=, capricho="""
    peca = espada(cat); nid = entrega(E, peca); R = oficio.forjar(E, 'eu', peca, blocos=0, nucleo=nid, **escolha)
    estado.aplica(E, 'mestre', [['obra', R['obra'], 'blocos', 'poe', O.blocos_da_obra(cat, escolha.get('quarto') or 'acaso', escolha.get('capricho'))]], texto='os blocos da prova')
    return R['obra'], nid


def mede(n, cat, **cenario):
    """n obras desta categoria, cada uma num mundo novo, com o dado de verdade: (fração que acerta, a conta exata)"""
    acertos = 0; exata = None
    for i in range(n):
        al = cenario.get('alcance'); E = oficina_de_prova(i + 1, nivel=cenario['nivel'], afinidade=cenario['afinidade'], mao=cenario.get('mao', 0), fogo=cenario.get('fogo', al), bigorna=cenario.get('bigorna', al),
                                                          receita=cenario.get('receita', al), ajudante=cenario.get('ajudante', al))
        oid, _ = obra_pronta(E, cat)
        if exata is None: exata = oficio.conta(E, 'eu', cat)
        acertos += oficio.remata(E, oid)['fim'] == 'acertou'
    return acertos / n, exata


def bate(medido, exata, n):
    """a medida com o dado de verdade concorda com a conta exata? (4 desvios e meio ponto de folga)"""
    return abs(medido - exata) <= 4 * math.sqrt(max(exata * (1 - exata), 0.01) / n) + 0.005


def recusa(f):
    try:
        with contextlib.redirect_stdout(io.StringIO()): f()
    except SystemExit as e: return str(e) or 'recusado'
    return None


def retrato(E): return json.dumps({k: E[k] for k in estado.ARQS}, sort_keys=True, ensure_ascii=False)


@contextlib.contextmanager
def dado_posto(margens):
    """SÓ PARA A PROVA DAS MARGENS: o dado de verdade é rolado e anotado, mas o total é posto à mão (o número contra, mais a margem), para conferir cada saída (o teste de passar
    e a obra de quatro partes)"""
    real, partes_ = teste.rola, teste.rola_partes; fila = list(margens)
    def poe(r): m = fila.pop(0); r['total'] = r['contra'] + m; r['passou'] = m >= 0; r['posto_a_mao'] = True; return r
    teste.rola = lambda *a, **kw: poe(real(*a, **kw)); teste.rola_partes = lambda *a, **kw: poe(partes_(*a, **kw))
    try: yield
    finally: teste.rola, teste.rola_partes = real, partes_


def repousa(E):
    """dorme três blocos na cama e come, para a prova seguir com o corpo inteiro"""
    ato.dormir(E, 'eu', 3, para=False)
    while E['gente']['eu']['corpo']['fome'] >= 2: ato.comer(E, 'eu')


# ---------- o robô ferreiro ----------
def _sobe_sozinho(E):
    """o robô que cresce sozinho põe os pontos do nível onde a forja deixa (o menor primeiro)"""
    import nivel
    while nivel.pontos(E['gente']['eu']):
        for a in sorted(('Força', 'Vigor', 'Percepção'), key=lambda a: E['gente']['eu']['atributos'][a]):
            if recusa(lambda: nivel.poe(E, 'eu', a)) is None: break
        else: return


def vida(semente, dias=None, ate=O.FORJA_ATE, entregues=True):
    """uma vida do robô ferreiro, do Dia 1 até `dias` (ou até nascer a peça da categoria `ate`). Devolve o que houve: o dia em que cada categoria nasceu, o dia em que a primeira obra de cada uma fechou, e as contas.
    entregues: os atributos de cada degrau (DEGRAU_ATR) vêm com a obra; sem isto, o robô nasce no berço da forja e só tem o que sobe (o nível, posto na forja, e o uso da bancada)."""
    dias = dias or ROBO['dias']; al = ROBO['alcance']
    E = doze(oficina_de_prova(semente, nivel=ROBO['nivel'], fogo=al, bigorna=al, receita=al, ajudante=al), PERFIS[DEGRAU_ATR[0]]['at'])
    prata0 = oficio.prata_do_mundo(E); V = dict(nasce={}, fecha={}, tentou={}, de_primeira={}, bancada=0, parou=0, pena=0, camas=0, refeicoes=0, chao=0, jejum=0)
    def bancada():
        p = E['gente']['eu']; aberta = oficio.obras_de(E, 'eu'); alvo = next((c for c in range(O.FORJA_ATE + 1) if c not in V['nasce']), None)
        if p['moedas'] < 6: R = oficio.jornal(E, 'eu', 1)                                    # o bolso acabou: a obra espera, o jornal paga a cama
        elif aberta: R = oficio.continua(E, 'eu', blocos=1)
        elif alvo is not None and oficio.mao(p) >= O.MAO_DA_OBRA[alvo] and p['moedas'] >= O.blocos(alvo) + 6:      # tem a mão que a obra pede, e prata para viver até o fim dela
            peca = espada(alvo, f'Espada {T.CATS[alvo]} do robô'); nid = entrega(E, peca); V['tentou'][alvo] = V['tentou'].get(alvo, 0) + 1
            if (oficio.valor_ferramentas(E, 'eu')[2] or -1) < alvo:                         # a Lei do Valor: o martelo e a tenaz da categoria que ele mira, entregues como a matéria e o núcleo
                estado.aplica(E, 'gera', [['item', 'nasce', item('ferramenta', alvo, forma=f_, dono='eu')] for f_ in ('martelo', 'tenaz')], onde='vila', texto='as ferramentas do robô'); V['ferramentas'] = V.get('ferramentas', 0) + 2
            if entregues: doze(E, PERFIS[DEGRAU_ATR[alvo]]['at'])                           # o Dia 310: os atributos do degrau (cada um dos nove conta na obra)
            R = oficio.forjar(E, 'eu', peca, blocos=1, nucleo=nid)
        else: R = oficio.jornal(E, 'eu', 1)
        if not entregues: _sobe_sozinho(E)
        V['bancada'] += R['feitos']; V['parou'] += bool(R['parou'])
        if R.get('fim'):
            r = R['rolagem']; alvo = R['cat'] if R.get('cat') is not None else next(c for c in range(O.FORJA_ATE + 1) if O.contra(c) == r['contra']); V['pena'] += r['pena'] != 0
            primeira = alvo not in V['fecha']; V['fecha'].setdefault(alvo, r['dia'])
            if primeira: V['de_primeira'][alvo] = R['fim'] == 'acertou'
            if R['item']: V['nasce'].setdefault(E['itens']['itens'][R['item']]['cat'], r['dia'])
    while E['relogio']['dia'] <= dias and E['gente']['eu']['estado'] == 'vivo' and ate not in V['nasce']:
        b = E['relogio']['bloco']; p = E['gente']['eu']; c = p['corpo']
        if c['fome'] >= 3 or (b in (0, 1, 5) and c['fome'] >= 2):                           # come uma vez por dia, mais ou menos
            if p['moedas'] >= M.REFEICAO_PRECO and E['lugares']['vila']['estoque'].get('comida', 0) > 0: ato.comer(E, 'eu'); V['refeicoes'] += 1; p = E['gente']['eu']; c = p['corpo']
            else: V['jejum'] += 1
        aguenta = c['cansaco'] + M.ESFORCO['pesado'] < M.LIMIARES['cansaco'][0] and c['sono'] + M.SONO_ACORDADO < M.LIMIARES['sono'][0]
        if b in (0, 1) or (b == 5 and not aguenta):                                         # dorme a madrugada e a alvorada; deita na noite quando o corpo não dá mais um bloco
            chao = not ato.cama_paga(E, 'eu') and p['moedas'] < M.CAMA_PRECO; V['chao'] += chao; tinha = p['moedas']       # a cama é por noite: paga uma vez, vale o dia inteiro
            ato.dormir(E, 'eu', (2 - b) if b < 2 else 3, chao=chao, para=False); V['camas'] += (tinha - E['gente']['eu']['moedas']) // M.CAMA_PRECO
        elif aguenta: bancada()
        else: ato.descansar(E, 'eu', 1)
        E['_novos'].clear()                                                                  # a vida de rascunho não vai para arquivo: não guarda o registro na memória
    V['at'] = dict(E['gente']['eu']['atributos']); V['nivel'] = E['gente']['eu']['nivel']; V['dia'] = E['relogio']['dia']; V['cheia'] = ate == O.FORJA_ATE; V['prata'] = oficio.prata_do_mundo(E) == prata0; V['quebrado'] = estado.valida(E); V['mao'] = oficio.mao(E['gente']['eu']); V['vivo'] = E['gente']['eu']['estado'] == 'vivo'
    solta = sum(oficio.materia_do_mundo(E).values()) - sum(sum(o.get('materia', {}).values()) for o in E['itens'].get('obras', {}).values())
    V['materia'] = solta == 0                                                                # o que foi entregue entrou em obra: nada sobra solto, nada nasce do nada
    V['nucleos'] = sum(1 for it in E['itens']['itens'].values() if it['tipo'] == 'nucleo') == sum(1 for o in E['itens'].get('obras', {}).values() if o.get('nucleo'))
    return V


def _meio(dias_ou_nada):
    """o dia em que metade das vidas já tinha a peça (quem nunca teve conta como nunca): a mediana de verdade, ou None se a metade não teve"""
    v = sorted(d if d is not None else math.inf for d in dias_ou_nada); m = v[(len(v) + 1) // 2 - 1]
    return None if m == math.inf else m


def escada(vidas):
    """as quatro metas da escada, uma linha por categoria, mais a linha das contas da vida do robô"""
    out = []; todas = vidas; fechos = {}
    for cat, (a, b) in JANELAS.items():
        vidas = [V for V in todas if V['cheia'] or cat < O.FORJA_ATE]; n = len(vidas); ate = ROBO['dias'] if cat == O.FORJA_ATE else ROBO['curta']
        nasce = [V['nasce'].get(cat) for V in vidas]; tem = [d for d in nasce if d is not None]; fecha = [V['fecha'].get(cat) for V in vidas]; m = _meio(nasce); f = _meio(fecha)
        prim = [V['de_primeira'][cat] for V in vidas if cat in V['de_primeira']]; tent = sum(V['tentou'].get(cat, 0) for V in vidas)
        deu = (f"nasce no Dia {m} (o dia em que metade das {n} vidas já a tinha)" if m is not None else f"NÃO NASCE na metade das {n} vidas até o Dia {ate}")
        deu += f"; nasceu em {len(tem)} de {n}" + (f", entre o Dia {min(tem)} e o {max(tem)}" if tem else '')
        deu += f"; a primeira obra {oficio.FEM[cat]} fecha no Dia {f}" if f is not None else f"; a primeira obra {oficio.FEM[cat]} não chega a fechar na metade das vidas"
        pior = max((V['tentou'].get(cat, 0) for V in vidas), default=0); o_que = 'núcleos' if O.pede_nucleo(cat) else 'levas de matéria'
        if prim: deu += f", e acerta de primeira em {sum(prim) / len(prim):.0%} das vidas ({tent / n:.1f} obras por vida)"
        deu += (f". COM QUE ISTO VALE: na {O.OFICINAS[ROBO['nivel']]} (+{ROBO['nivel']}), com os quatro preparos (+{O.PREPARO_MAX}) desde o Dia 1, e com matéria" + (' e núcleo novos' if O.pede_nucleo(cat) else ' nova') + f" a cada obra, com o martelo de forja e a tenaz da categoria, e com os atributos do degrau (os do {DEGRAU_ATR[cat]}): {tent / n:.1f} {o_que} por vida (a pior vida: {pior})"
                + (f". COM UM NÚCLEO SÓ, a peça nasce em {sum(prim) / len(prim):.0%} das vidas; nas outras, o núcleo se gastou ou se perdeu" if prim and O.pede_nucleo(cat) else ''))
        fechos[cat] = f
        if cat in PELA_OBRA:    # a Lendária julga DUAS coisas: a primeira TENTATIVA (o dia em que a primeira obra fecha), e a peça RARA DE PROPÓSITO (nasce em pelo menos uma vida e em menos da metade)
            lo, hi = RARA_DE_PROPOSITO; rara = lo <= len(tem) < n * hi
            deu = (f"a primeira obra {oficio.FEM[cat]} fecha no Dia {f}" if f is not None else f"a primeira obra {oficio.FEM[cat]} NÃO FECHA na metade das {n} vidas até o Dia {ate}")
            deu += f"; a peça nasceu em {len(tem)} de {n} vidas até o Dia {ate}" + (f", entre o Dia {min(tem)} e o {max(tem)}" if tem else '') + (f" (a faixa: de {lo} a menos de {n * hi:g})" if rara else f" (FORA DA FAIXA: de {lo} a menos de {n * hi:g})")
            if prim: deu += f"; acerta de primeira em {sum(prim) / len(prim):.0%} das vidas ({tent / n:.1f} obras por vida)"
            deu += (f". COM QUE ISTO VALE: na {O.OFICINAS[ROBO['nivel']]} (+{ROBO['nivel']}), com os quatro preparos (+{O.PREPARO_MAX}) desde o Dia 1, e com matéria e núcleo novos a cada obra, com o martelo de forja e a tenaz da categoria, e com os atributos do degrau (os do {DEGRAU_ATR[cat]}): {tent / n:.1f} {o_que} por vida (a pior vida: {pior})"
                    + (f". COM UM NÚCLEO SÓ, a peça nasce em {sum(prim) / len(prim):.0%} das vidas; nas outras, o núcleo se gastou ou se perdeu" if prim else ''))
            out.append((f"A ESCADA, {oficio.FEM[cat].upper()}: a primeira OBRA {oficio.FEM[cat]} do robô ferreiro FECHA entre os dias {a} e {b} (a primeira tentativa), E a peça é rara de propósito: até o Dia {ate} nasce em pelo menos {lo} e em menos da metade das vidas (na melhor oficina, com o preparo todo e com núcleo novo a cada obra)",
                        deu, f is not None and a <= f <= b and rara))
        else: out.append((f"A ESCADA, {oficio.FEM[cat].upper()}: a primeira peça {oficio.FEM[cat]} do robô ferreiro sai entre os dias {a} e {b} (na melhor oficina, com o preparo todo e com núcleo novo a cada obra: a linha diz o que isso gasta)", deu, m is not None and a <= m <= b))
    out.append(('O RITMO DA BANCADA (a outra leitura da meta da escada: o dia em que a primeira OBRA de cada categoria fecha, acerte ou não), nas mesmas janelas',
                ' · '.join(f"{oficio.FEM[c]}: Dia {fechos[c]} ({a} a {b})" if fechos[c] is not None else f"{oficio.FEM[c]}: não fecha na metade das vidas ({a} a {b})" for c, (a, b) in JANELAS.items()),
                all(fechos[c] is not None and a <= fechos[c] <= b for c, (a, b) in JANELAS.items())))
    vidas = todas; n = len(vidas); ritmo = sum(V['bancada'] for V in vidas) / max(1, sum(V['dia'] - 1 for V in vidas)); certo = all(V['prata'] and V['materia'] and V['nucleos'] and not V['quebrado'] and V['vivo'] for V in vidas)
    mal = sum(V['parou'] + V['pena'] + V['chao'] + V['jejum'] for V in vidas)
    dias = max(1, sum(V['dia'] - 1 for V in vidas))
    deu = (f"{n} vidas ({sum(V['cheia'] for V in vidas)} de até {ROBO['dias']} dias): {ritmo:.2f} blocos de bancada por dia; o jornal pago pelo que a mão vale (aprendiz, oficial, mestre), até {M.JORNADA} blocos por dia; {sum(V['camas'] for V in vidas) / dias:.2f} noite de cama e {sum(V['refeicoes'] for V in vidas) / dias:.2f} refeição pagas por dia; "
           f"noites no chão, jejuns, paradas do corpo e testes com pena: {mal}; a prata do mundo {'fecha' if all(V['prata'] for V in vidas) else 'NÃO FECHA'}; "
           f"a matéria e os núcleos entregues {'entraram todos em obra' if all(V['materia'] and V['nucleos'] for V in vidas) else 'NÃO FECHAM'}; estado {'inteiro' if not any(V['quebrado'] for V in vidas) else 'QUEBRADO'}")
    out.append(('O ROBÔ VIVE DE VERDADE: come, dorme, paga a cama, vive do jornal; a prata e a matéria fecham', deu, certo and mal == 0 and 3 <= ritmo <= 3.6))
    return out


def escada_sozinha(vidas, mais=None):
    """(o Dia 310) O MESMO ROBÔ, SEM OS ATRIBUTOS ENTREGUES: o recém-nascido do berço da forja, com a oficina, o preparo, a matéria, os núcleos e as ferramentas do outro, e só os atributos que o
    motor dá (o ponto de nível, posto na forja, e o uso da bancada). É a medida de quanto a build pesa: a Rara e a Épica saem para quem só vive da bancada; a Única pede a build.
    `mais(n)`: outras n vidas. A Única sai a cerca de um terço delas, e em 30 vidas só o acaso já dá a metade umas 5 vezes em 100: a medida que cai fora junta mais o dobro das vidas antes de julgar"""
    if mais and 2 * sum(1 for V in vidas if V['nasce'].get(4)) >= len(vidas): vidas = vidas + mais(2 * len(vidas))
    n = len(vidas); dia = {c: _meio([V['nasce'].get(c) for V in vidas]) for c in (2, 3, 4)}; tem = {c: sum(1 for V in vidas if V['nasce'].get(c)) for c in (2, 3, 4)}
    at = lambda a: sum(V['at'][a] for V in vidas) / n; ini = dict(zip(NOVE, PERFIS['recém-nascido']['at']))
    certo = all(V['prata'] and V['materia'] and V['nucleos'] and not V['quebrado'] and V['vivo'] for V in vidas)
    (a2, b2), (a3, _) = JANELAS[2], JANELAS[3]; ate3 = SOZINHO_EPICA
    return [(f"A ESCADA DE QUEM SÓ TEM A BANCADA (o mesmo robô, com os atributos do berço da forja e o que o nível e o uso dão): a Rara entre os dias {a2} e {b2}, a Épica entre o {a3} e o {ate3}, e a Única em menos da metade das vidas até o Dia {ROBO['dias']} (a de cima pede a build, não só os dias)",
             f"{n} vidas: Rara no Dia {dia[2]} ({tem[2]} de {n}), Épica no Dia {dia[3]} ({tem[3]} de {n}), Única em {tem[4]} de {n}; no fim, nível {sum(V['nivel'] for V in vidas) / n:.0f}, "
             + ', '.join(f'{a} {ini[a]} → {at(a):.0f}' for a in NOVE if at(a) - ini[a] >= 0.5) + f"; estado {'inteiro' if certo else 'QUEBRADO'}",
             dia[2] is not None and a2 <= dia[2] <= b2 and dia[3] is not None and a3 <= dia[3] <= ate3 and tem[4] < n / 2 and certo)]


# ---------- as provas ----------
def _conta_fecha(n):
    """obras Épicas de um Treinado mal preparado (quase todas falham): em cada uma, a matéria e o núcleo têm de fechar"""
    vistos = dict(acertou=0, abaixo=0, perdeu=0); erros = []
    for i in range(max(40, n // 5)):
        E = oficina_de_prova(i + 1, nivel=2, afinidade=50, mao=4, receita=3); peca = espada(3); nid = entrega(E, peca); receita = oficio.materia_de(peca)
        m0 = sum(oficio.materia_do_mundo(E).values()); p0 = oficio.prata_do_mundo(E); i0 = len(E['itens']['itens']); c0 = dict(E['gente']['eu']['carga'])
        R = oficio.forjar(E, 'eu', peca, blocos=0, nucleo=nid); oid = R['obra']
        aberta = sum(oficio.materia_do_mundo(E).values()) == m0 and all(E['gente']['eu'].get('carga', {}).get(k, 0) == c0[k] - q for k, q in receita.items()) and E['itens']['obras'][oid]['materia'] == receita
        estado.aplica(E, 'mestre', [['obra', oid, 'blocos', 'poe', O.blocos(3)]], texto='os blocos da prova')
        if i % 10 == 0:                                                                     # a Lei do Valor: com núcleo, só os três 1 perdem a obra; numa obra em dez, eles são postos
            with com_dados([1], [1], [1], [14]): F = oficio.remata(E, oid)
        else: F = oficio.remata(E, oid)
        vistos[F['fim']] += 1
        nasceu = [x for x in E['itens']['itens'].values() if x.get('feito_por') == 'eu']
        certo = (aberta and oid not in E['itens']['obras'] and sum(oficio.materia_do_mundo(E).values()) == m0 - sum(receita.values()) and nid not in E['itens']['itens'] and oficio.prata_do_mundo(E) == p0
                 and len(nasceu) == (0 if F['fim'] == 'perdeu' else 1) and len(E['itens']['itens']) == i0 - 1 + len(nasceu) and not estado.valida(E)
                 and (not nasceu or ((nasceu[0]['cat'] == 3 if F['fim'] == 'acertou' else nasceu[0]['cat'] < 3) and nasceu[0]['dia'] == E['relogio']['dia'] and nasceu[0]['dono'] == 'eu' and nasceu[0]['historia'])))
        if not certo: erros.append((i, F['fim']))
    return ('A CONTA FECHA: a matéria de uma obra falhada some do mundo, e o núcleo perdido sai do Livro de Itens',
            f"{sum(vistos.values())} obras Épicas: {vistos['perdeu']} perdidas (a matéria e o núcleo somem, nada nasce), {vistos['abaixo']} abaixo (nasce peça menor, o núcleo se gasta), {vistos['acertou']} Épicas; contas erradas: {len(erros)}; a prata não mexe",
            not erros and vistos['perdeu'] > 0)


def _margens(n):
    """(a Lei do Valor) cada total dá a categoria que o livro diz (o dado posto à mão só aqui): a maior CD alcançada, até o teto; abaixo da CD do Comum, perde;
    o núcleo se gasta em qualquer saída; os dados especiais (as faces postas no _resolve) e o poder das ferramentas"""
    al = 5; E = oficina_de_prova(nivel=2, afinidade=50, mao=4, prata=300, fogo=al, bigorna=al, receita=al, ajudante=al); L = lambda: E['itens']['itens']; ok = {}; p0 = oficio.prata_do_mundo(E); CD = O.VALOR_CD
    def obra(cat, total):
        oid, nid = obra_pronta(E, cat)
        with dado_posto([total - CD[min(cat, len(CD) - 1)]]): F = oficio.remata(E, oid)
        return F, L().get(F['item']) if F['item'] else None, nid
    for total, quer in ((CD[2], 2), (CD[2] + 40, 2), (CD[2] - 1, 1), (CD[1], 1), (CD[1] - 1, 0), (CD[0], 0), (CD[0] - 1, None)):        # a matéria Rara: o teto é o Raro
        F, it, _ = obra(2, total); ok[f'rara_{total}'] = (it['cat'] if it else None) == quer and (not it or it['dur'] == [T.DUR[it['cat']], T.DUR[it['cat']]])
    for total, quer in ((CD[1], 1), (CD[2] + 10, 1), (CD[0], 0), (CD[0] - 1, None)):                                                    # a matéria Comum: o teto é o Incomum
        F, it, _ = obra(0, total); ok[f'comum_{total}'] = (it['cat'] if it else None) == quer
    F, it, nid = obra(4, CD[4]); ok['unica'] = it['cat'] == 4 and nid not in L()
    F, it, nid = obra(4, CD[3]); ok['unica_abaixo'] = it['cat'] == 3 and nid not in L() and E['gente']['eu'].get('marca', {}).get('feito_forja', 0) >= 6      # nasce Épica: vale como feito de Mestre
    F, it, nid = obra(3, CD[0] - 1); ok['epica_perdida'] = it is None and nid not in L()                                                 # a Épica perdida: o núcleo sai do Livro
    sem_nome = oficio.molde('arma', 2, familia='arco'); entrega(E, sem_nome); R = oficio.forjar(E, 'eu', sem_nome, blocos=0); estado.aplica(E, 'mestre', [['obra', R['obra'], 'blocos', 'poe', O.blocos(2)]], texto='os blocos da prova')
    with dado_posto([CD[1] - CD[2]]): F = oficio.remata(E, R['obra'])
    caiu = L()[F['item']]['nome']; ok['nome'] = sem_nome['nome'] == 'arco Raro' and caiu == 'arco Incomum'
    Rs = lambda tot, uns, vintes, te, fc: oficio._resolve(tot, uns, vintes, te, fc)                                                         # os dados especiais (quantos abriram em 1 e em 20)
    ok['tres_1'] = Rs(CD[2] + 5, 3, 0, 2, -1)['cat'] is None and Rs(CD[2] + 5, 3, 2, 2, 2)['cat'] is None and Rs(CD[2] + 5, 3, 0, 2, 3)['cat'] == 0 and Rs(CD[2] + 5, 3, 0, 2, 3)['tosca'] and Rs(CD[2] + 5, 3, 0, 2, 3)['salva']
    ok['dois_1'] = Rs(CD[2] + 1, 2, 0, 2, -1)['cat'] == 1 and Rs(CD[1] + 1, 2, 1, 2, -1)['cat'] == 0 and Rs(CD[0] + 1, 2, 0, 2, -1)['cat'] == 0 and Rs(CD[0] + 1, 2, 0, 2, -1)['tosca'] and Rs(CD[0] - 1, 2, 0, 2, -1)['cat'] is None
    um = [oficio.conta_efeitos(Rs(t_, u_, 0, 2, -1)) for t_, u_ in ((CD[2] - 1, 0), (CD[2] - 1, 1), (CD[1], 0), (CD[1], 1))]                                 # um 1: a categoria fica, e sai um efeito a menos (nunca abaixo de zero)
    ok['um_1'] = Rs(CD[2] + 1, 1, 0, 2, -1)['cat'] == 2 and [c_['efeitos'] for c_ in um] == [4, 3, 0, 0] and um[1]['tirado'] == 1
    ok['dois_20'] = Rs(CD[1] + 1, 0, 2, 2, -1)['cat'] == 2 and Rs(CD[1] + 1, 0, 2, 2, -1)['sobe'] and Rs(CD[2] + 1, 0, 2, 2, -1)['cat'] == 2 and Rs(CD[2] + 1, 0, 2, 2, -1)['mais_efeito'] == 1 and Rs(CD[1] + 1, 0, 1, 2, -1)['cat'] == 1
    apaga = Rs(CD[1] + 1, 2, 2, 2, -1); ok['um_apaga_o_outro'] = apaga['cat'] == 1 and not apaga['sobe'] and not apaga['tosca'] and apaga['mais_efeito'] == 0
    ok['paciencia'] = oficio.le_dados([('materia', [1]), ('processo', [20, 3]), ('tecnica', [19]), ('paciencia', [1])]) == (1, 1, 1, 1) and oficio.le_dados([('materia', [19]), ('processo', [2]), ('tecnica', [20, 20, 1]), ('acaso', [20, 5])]) == (0, 2, 0, 4)
    ok['quase'] = Rs(CD[2] - 1, 0, 0, 2, 4)['quase'] and not Rs(CD[2] - 1, 0, 0, 2, 3)['quase'] and not Rs(CD[2] - 1 - O.QUASE_JANELA, 0, 0, 2, 4)['quase'] and not Rs(CD[1] + 30, 0, 0, 1, 4)['quase']
    ok['poder'] = Rs(CD[0] - O.VALOR_SEGURA, 0, 0, 2, 2)['cat'] == 0 and Rs(CD[0] - O.VALOR_SEGURA - 1, 0, 0, 2, 2)['cat'] is None and Rs(CD[0] - 40, 0, 0, 2, 3)['cat'] == 0 and Rs(CD[0] - 40, 0, 0, 2, -1)['cat'] is None
    ok['como'] = all(Rs(t_, a_, b_, 2, -1)['como'] for t_, a_, b_ in ((CD[0] - 9, 3, 0), (CD[0] - 9, 0, 0), (CD[1] + 1, 2, 0), (CD[1] + 1, 0, 2)))
    ok['porta'] = O.teto(0, 2) == 0 and O.teto(1, 2) == 1 and O.teto(0, 4) == 1 and O.teto(1, 4) == 2 and O.teto(2, 8) == 2 and O.teto(3, 2) == 3 and O.teto(3, 8, 5) == 4 and O.teto(5, 8, 5) == 5 and O.teto(2, 8, 5) == 2
    ok['soma_1'] = all(abs(sum(oficio.dist_valor(s_, t_, -1, q_, c_).values()) - 1) < 1e-9 for s_, t_ in ((40, 1), (90, 2), (220, 5)) for q_, c_ in ESCOLHAS)
    falhas = [k for k, v in ok.items() if not v]
    return ('AS MARGENS DA LEI DO VALOR (o dado posto à mão, só nesta prova): a peça sai na maior CD alcançada, até o teto (sem núcleo, uma acima da matéria e nunca acima do Raro); abaixo da CD do Comum, perde; o núcleo se gasta; os dados especiais; o poder das ferramentas',
            f"{sum(ok.values())} de {len(ok)} saídas certas" + (f"; falham: {', '.join(falhas)}" if falhas else ''), not falhas and not estado.valida(E) and oficio.prata_do_mundo(E) == p0)


def _ferreiro(nivel, afinidade, mao, prep=None, ferramentas=(), semente=1):
    """um ferreiro de prova para as metas da Lei do Valor: a oficina, a mão, o preparo (o alcance de todos os quatro; None: nenhum) e as ferramentas [(forma, cat, afinada)]"""
    al = prep; E = oficina_de_prova(semente, nivel=nivel, afinidade=afinidade, mao=mao, fogo=al, bigorna=al, receita=al, ajudante=al)
    ef = [['item', 'nasce', item('ferramenta', cat, oficio='forja', forma=forma, dono='eu', efeitos=[{'chave': 'afinada'}] if af else [])] for forma, cat, af in ferramentas]
    if ef: estado.aplica(E, 'gera', ef, onde='vila', texto='as ferramentas de prova')
    return E


METAS_QUATRO = [       # (o nome, o ferreiro (PERFIS), a categoria da obra, as faixas: [(o quê, de, até)]; o quê: uma categoria, 'k+' (ela ou melhor), 'perde')
    ('o recém-nascido do berço da forja (como nasce: sem martelo de forja nem tenaz, a receita até o Comum), matéria Comum', 'recém-nascido', 0, [('0+', 0.95, 1)]),
    ('o mesmo, matéria Incomum', 'recém-nascido', 1, [(1, 0.50, 0.70)]),
    ('o mesmo, matéria Rara', 'recém-nascido', 2, [(2, 0.06, 0.15), (1, 0.50, 1)]),
    ('o recém-nascido aparelhado (com o martelo de forja e a tenaz Comuns e a receita da Incomum), matéria Incomum', 'recém-nascido aparelhado', 1, [(1, 0.50, 0.70)]),
    ('o Treinado de build, matéria Incomum', 'Treinado de build', 1, [('1+', 0.90, 1), (2, 0.15, 0.35)]),
    ('o Treinado de build, matéria Rara', 'Treinado de build', 2, [(2, 0.70, 0.90)]),
    ('o Mestre do mundo, núcleo Épico', 'Mestre do mundo', 3, [(3, 0.25, 0.45)]),
    ('o Mestre de build, núcleo Épico', 'Mestre de build', 3, [(3, 0.70, 0.90)]),
    ('o Mestre tardio (ferramentas Épicas), núcleo Único', 'Mestre tardio', 4, [(4, 0.35, 0.60)]),
    ('o Lendário de build (ferramentas Únicas), núcleo Lendário', 'Lendário de build', 5, [(5, 0.08, 0.25)]),
    ('o melhor possível (tudo em 100, ferramentas Lendárias), núcleo Lendário', 'melhor possível', 5, [(5, 0.60, 0.85)]),
    ('um Iniciante sem nada (tudo em 50, sem preparo nem ferramenta), matéria Comum', 'iniciante', 0, [(0, 0.70, 0.85), ('perde', 0.10, 0.25)]),
    ('o Ferord do Dia 310, matéria Incomum (antes, 34%)', 'Ferord', 1, [('1+', 0.65, 0.85), (2, 0, 0.06)]),
]
# O ANÃO NA OBRA DE METAL (a junção, Dia 310): (o ferreiro, a categoria da obra, a que se olha, até quanto o anão pode fazer). A vantagem do povo é grande, e o topo segue difícil: ele passa
# da faixa do humano (é o que a oferta promete), sem fazer do núcleo Lendário uma obra certa
LENDARIA_ATE_REGRA = 0.90   # (a revisão do Dia 310) O TETO DA LENDÁRIA, escrito aqui à parte (regra_forja.md): nenhuma obra Lendária passa disto, seja de quem for; o dado conta sempre
ANAO_ATE = (('recém-nascido', 1, 1, 0.95), ('recém-nascido', 2, 2, 0.35), ('Treinado de build', 1, 2, 0.65), ('Mestre do mundo', 3, 3, 0.60), ('Mestre tardio', 4, 4, 0.75), ('Lendário de build', 5, 5, 0.35),
            ('melhor possível', 5, 5, LENDARIA_ATE_REGRA))      # o anão do topo: sem o teto, 95% (97% com todos os atributos em 100)
ESCOLHAS = (('acaso', None), ('acaso', 'materia'), ('acaso', 'tecnica'), ('acaso', 'acaso'), ('paciencia', None), ('paciencia', 'processo'), ('paciencia', 'paciencia'))


def _chance(ch, q): return sum(v for k, v in ch.items() if k is not None and k >= int(q[0])) if isinstance(q, str) and q != 'perde' else ch.get(None if q == 'perde' else q, 0)


def _valor_metas(n):
    """Q1 AS METAS DE QUEM FORJA (decisão do jogador, Dia 310: a forja estava "difícil pra caramba"; o recém-nascido da forja faz a Comum e tem a Incomum na mão, e o topo segue difícil),
    pela conta exata; e três delas medidas com o dado de verdade, obra por obra, para conferir que a conta exata é a que o remate faz (uma com a paciência e o capricho)"""
    out = []
    for nome, quem, cat, faixas in METAS_QUATRO:
        c = oficio.valor(ferreiro_de(quem), 'eu', cat); ch = c['chances']; passa = all(a - 1e-9 <= _chance(ch, q) <= b + 1e-9 for q, a, b in faixas)
        tab = ' · '.join(f"{T.CATS[k] if k is not None else 'perde'} {v:.1%}" for k, v in sorted(ch.items(), key=lambda kv: -1 if kv[0] is None else kv[0]) if v >= 0.0005)
        diz = lambda q: 'perde' if q == 'perde' else T.CATS[int(str(q)[0])] + (' ou melhor' if isinstance(q, str) and int(q[0]) < c['teto'] else '')
        out.append((f"Q1 A LEI DO VALOR EM QUATRO PARTES, {nome}: {' · '.join(f'{diz(q)} de {a:.0%} a {b:.0%}' for q, a, b in faixas)}",
                    ' '.join(f"{x['nome'].lower()} {x['soma']:+d}" for x in c['partes']) + f" = {c['soma']:+d} → {tab}", passa))
    m = max(200, n)
    for quem, cat, esc in (('recém-nascido', 1, {}), ('Mestre do mundo', 3, {}), ('Mestre tardio', 4, dict(quarto='paciencia', capricho='tecnica'))):
        vistos = 0; esperado = None; soma = set()
        for i in range(m):
            Ei = ferreiro_de(quem, semente=i + 1); oid, _ = obra_pronta(Ei, cat, **esc)
            if esperado is None: c = oficio.valor(Ei, 'eu', cat, quarto=esc.get('quarto', 'acaso'), capricho=esc.get('capricho')); esperado = c['chances'].get(cat, 0)
            F = oficio.remata(Ei, oid); vistos += F.get('sai') == cat; soma.add(sum(x['mais'] for x in F['rolagem']['partes']))
        com = ' com a paciência e o capricho na técnica' if esc else ''
        out.append((f'Q1 O DADO DE VERDADE: a fração de peças que saem na categoria {T.CATS[cat]} nas obras do {quem}{com} bate com a conta exata (4 desvios)', f"medido {vistos / m:.1%} em {m} obras; a conta exata {esperado:.1%}; o que se soma aos dados: {sorted(soma)} (a mesa: {c['soma']})",
                    bate(vistos / m, esperado, m) and soma == {c['soma']}))
    teto_ok = O.teto(0) == 1 and O.teto(1) == 2 and O.teto(2) == 2 and all(O.teto(k) == k for k in range(3, O.FORJA_ATE + 1))
    out.append(('T5 A ECONOMIA: sem núcleo a peça sobe no máximo uma categoria acima da matéria e nunca acima do Raro (a Rara não nasce de matéria Comum); com núcleo, até a categoria dele',
                f"o teto: matéria Comum → {T.CATS[O.teto(0)]}, Incomum → {T.CATS[O.teto(1)]}, Rara → {T.CATS[O.teto(2)]}; núcleo Épico → {T.CATS[O.teto(3)]}, Único → {T.CATS[O.teto(4)]}, Lendário → {T.CATS[O.teto(5)]}", teto_ok))
    return out


def anao_de(E, cem=False):
    """o ferreiro da meta com o povo dos anões por cima: o gancho da obra de metal e os atributos do povo sobre os dele. cem: os atributos que o povo mexe postos em 100 (o anão que subiu
    até o que o povo lhe tira: a maior soma que o motor deixa alguém ter)"""
    import tabelas_povos as TP
    r = TP.POVOS['anão']; p = E['gente']['eu']; p['povo'] = 'anão'
    for a, v in {**r['mods'], **r['mods_novos']}.items(): p['atributos'][a] = 100 if cem else min(100, p['atributos'].get(a, 50) + v)
    return E


def _teto_da_lendaria(n):
    """(a revisão do Dia 310) O TETO DA LENDÁRIA: o dado conta sempre. Nenhuma obra Lendária passa de 90% de chance, seja de quem for: sem ele o anão do topo tirava a Lendária em 95%
    (97% com tudo em 100, 98% com o capricho), e os quatro dados já não decidiam. O que se mede é o que o jogador vê: a chance que a mesa mostra, em toda escolha; a frase que diz o
    corte quando ele morde (e só então); o que os quatro dados de verdade somam e quantas Lendárias saem; e que as outras categorias e quem está abaixo do teto ficam como eram.
    O teto é o da conta dos QUATRO DADOS (a frase da mesa diz "nos quatro dados"): as únicas da peça rubra agem depois deles, e o `pede` diz à parte de quanto para quanto"""
    R = {}; L = len(O.VALOR_CD) - 1; ate = LENDARIA_ATE_REGRA; todas = [(q, cap) for q in O.QUARTOS for cap in (None, 'materia', 'processo', 'tecnica', q)]
    topo = (('o melhor humano', lambda: ferreiro_de('melhor possível')), ('o anão do topo', lambda: anao_de(ferreiro_de('melhor possível'))), ('o anão com tudo em 100', lambda: anao_de(ferreiro_de('melhor possível'), cem=True)))
    C = {nome: {e: oficio.valor(f(), 'eu', L, quarto=e[0], capricho=e[1]) for e in todas} for nome, f in topo}; maior = {nome: max(c['chances'].get(L, 0) for c in v.values()) for nome, v in C.items()}
    R[f'ninguém passa de {ate:.0%} na Lendária, em nenhuma escolha (o acaso e a paciência, sem capricho e com ele em cada parte)'] = all(m <= ate + 1e-12 for m in maior.values()) and getattr(O, 'LENDARIA_ATE', None) == ate
    h, a, a100 = (C[nome]['acaso', None] for nome, _ in topo)
    R['quem está abaixo do teto fica como era: o melhor humano não perde nada (81%), e o anão segue acima dele'] = (all(c.get('corte', 0) == 0 for c in C['o melhor humano'].values()) and h['chances'][L] < a['chances'][L] <= a100['chances'][L]
                                                                                                     and all(C['o anão do topo'][e]['chances'][L] >= C['o melhor humano'][e]['chances'][L] - 1e-12 for e in todas) and oficio.valor(anao_de(ferreiro_de('Lendário de build')), 'eu', L).get('corte', 0) == 0)
    justo = all(oficio.dist_valor(c['soma'], L, c['ferramenta_cat'], e[0], e[1]).get(L, 0) <= ate < oficio.dist_valor(c['soma'] + 1, L, c['ferramenta_cat'], e[0], e[1]).get(L, 0) for e, c in C['o anão com tudo em 100'].items())
    R['o corte é o menor que cabe: com 1 a mais na soma a chance já passava do teto'] = justo and all(c.get('corte', 0) > 0 and c['soma'] == c.get('soma_ate') == sum(x['soma'] for x in c['partes']) for c in C['o anão com tudo em 100'].values())
    corte = a100.get('corte', 0); mesa = oficio.diz_valor(a100); E = anao_de(ferreiro_de('melhor possível'), cem=True); pede = oficio.pede(E, 'eu', espada(L))
    R['a mesa da forja diz o teto quando ele morde (quanto não conta, e quanto os dados têm de dar), e só então'] = (all('O TETO DA LENDÁRIA' in t and f"passa de {ate:.0%} de chance nos quatro dados" in t and f"{corte} não conta" in t and f"dar {O.VALOR_CD[L] - a100['soma']} ou mais" in t and 'o teto da Lendária −' in t for t in (mesa, pede))
                                                                                                         and 'O TETO DA LENDÁRIA' not in oficio.diz_valor(h) and 'o teto da Lendária' not in oficio.diz_valor(h))
    R['o que mais paga não promete passar do teto'] = all(x[3] <= ate + 1e-12 for x in oficio.o_que_paga(a100))
    outra = oficio.valor(anao_de(ferreiro_de('melhor possível'), cem=True), 'eu', 2)
    R['as outras categorias ficam: a obra de teto abaixo da Lendária não tem corte, mesmo acima de 90%'] = outra['teto'] < L and outra.get('corte', 0) == 0 and outra.get('soma_ate') is None and outra['chances'].get(outra['teto'], 0) > ate
    E = anao_de(ferreiro_de('melhor possível'), cem=True); estado.aplica(E, 'mestre', [['pessoa', 'eu', 'marca.prep_ajudante', 'poe', 0], ['pessoa', 'eu', 'dom', 'poe', {'forja': 2}]], texto='sem o ajudante da Lendária, e um Grande Dom escondido')
    c = oficio.valor(E, 'eu', L); oid, _ = obra_pronta(E, L); F = oficio.remata(E, oid); rr = F['rolagem']
    R['o dom escondido também não passa do teto (vai no dado por fora das partes)'] = c.get('corte', 0) > 0 and c['oculto'] == 0 and not rr.get('dom') and rr['total'] == sum(sum(x['dado']) for x in rr['partes']) + c['soma'] and 'o teto da Lendária' in F['texto']
    m = max(300, n); vistos = 0; soma = set(); c = None
    for i in range(m):                                      # O DADO DE VERDADE: o anão com tudo em 100, obra por obra
        Ei = anao_de(ferreiro_de('melhor possível', semente=i + 1), cem=True); oid, _ = obra_pronta(Ei, L)
        if c is None: c = oficio.valor(Ei, 'eu', L)
        F = oficio.remata(Ei, oid); vistos += F.get('sai') == L; soma.add(sum(x['mais'] for x in F['rolagem']['partes']))
    exata = c['chances'][L]
    R['o dado de verdade soma o que a mesa mostrou, e a Lendária sai tantas vezes quanto a conta diz (4 desvios)'] = bate(vistos / m, exata, m) and soma == {c['soma']} and exata <= ate
    ruim = [k for k, v in R.items() if not v]
    return ('O TETO DA LENDÁRIA (a revisão do Dia 310): o dado conta sempre; nenhuma obra Lendária passa de 90%, seja de quem for; a mesa diz o corte quando ele morde; as outras categorias e quem está abaixo dele ficam como eram',
            (f"a maior chance em toda escolha: " + ' · '.join(f'{nome} {v:.1%}' for nome, v in maior.items()) + f"; o anão com tudo em 100 soma {a100['soma'] + corte:+d}, contam {a100['soma']:+d} (os dados têm de dar {O.VALOR_CD[L] - a100['soma']}); "
             f"com o dado de verdade, {vistos / m:.1%} de {m} obras (a conta: {exata:.1%}); " + ' · '.join(R)) if not ruim else 'ERRADO: ' + ' · '.join(ruim) + f" (a maior chance: {', '.join(f'{nome} {v:.1%}' for nome, v in maior.items())})", not ruim)


def _berco_de_verdade(n):
    """(a revisão do Dia 310) O RECÉM-NASCIDO DO BANCO É O QUE O BERÇO DÁ: a regra dizia "o recém-nascido da forja tira a Incomum em 66%", e o ferreiro que o cria.py faz nascer tirava 54%
    (o perfil medido tinha o martelo de forja, a tenaz e a receita da Incomum, que o berço não dá). Aqui nasce um de verdade (cria.nasce, num mundo do gera, nas três builds do berço da
    forja), e o que ele soma na obra FORA dos atributos (a mão, a oficina, o preparo, as ferramentas, a matéria) tem de ser o do perfil, nas três matérias; os atributos são do dado do mundo"""
    import provas_build as PB, tabelas_build as TB
    fora = lambda E, pid, cat: sum(q for x in oficio.valor(E, pid, cat)['partes'] for _, q in x['mais']); perfil = [fora(ferreiro_de('recém-nascido'), 'eu', cat) for cat in (0, 1, 2)]; vistos = {}
    for b in TB.BUILDS['forja']:
        E, eu = PB.nascido('forja', b['chave']); vistos[b['nome']] = [fora(E, eu, cat) for cat in (0, 1, 2)]
    ch = [oficio.valor(ferreiro_de('recém-nascido'), 'eu', cat)['chances'] for cat in (0, 1, 2)]; ap = oficio.valor(ferreiro_de('recém-nascido aparelhado'), 'eu', 1)['chances'].get(1, 0)
    certo = all(v == perfil for v in vistos.values()) and len(vistos) == 3 and ch[1].get(1, 0) < ap
    return ('O RECÉM-NASCIDO DO BANCO É O QUE O BERÇO DA FORJA DÁ (a revisão do Dia 310): quem nasce de verdade (cria.nasce, nas três builds do berço) soma na obra, fora dos atributos, o mesmo que o perfil das metas, na matéria Comum, Incomum e Rara',
            f"o perfil: {perfil} (Comum {1 - ch[0].get(None, 0):.1%}, Incomum {ch[1].get(1, 0):.1%}, Rara {ch[2].get(2, 0):.1%}; aparelhado, com as duas ferramentas e a receita, Incomum {ap:.1%}); os nascidos: " + ' · '.join(f'{k} {v}' for k, v in vistos.items()), certo)


def _mesa_e_dono(n):
    """(a revisão do Dia 310) A MESA DA FORJA NÃO DIZ O QUE NÃO É: (1) não promete "uma acima da matéria" a quem não tem a mão de Treinado (a porta do degrau: o Iniciante para na categoria
    da matéria); (2) no remate, "os efeitos das suas ferramentas" leva só o que é das ferramentas: o prumo de uma habilidade sai como da obra, com o nome de quem o deu"""
    R = {}; frase = 'uma acima da matéria e nunca acima'
    ini, tre = ferreiro_de('recém-nascido'), ferreiro_de('Treinado de build'); vi, vt = '\n'.join(oficio.ver(ini, 'eu')), '\n'.join(oficio.ver(tre, 'eu'))
    R['o Iniciante lê que a peça para na categoria da matéria (e o teto dele é esse); o Treinado, que sobe uma'] = (frase not in vi and f'a da matéria: subir uma pede a mão de {T.MAESTRIAS[O.PORTA_DEGRAU]}' in vi and oficio.valor(ini, 'eu', 0)['teto'] == 0
                                                                                                       and frase in vt and oficio.valor(tre, 'eu', 0)['teto'] == 1)
    def remate(prumo_na_tenaz, paciencia):
        E = ferreiro_de('iniciante'); p = E['gente']['eu']
        estado.aplica(E, 'gera', [['item', 'nasce', item('ferramenta', 1, forma='martelo', dono='eu')], ['item', 'nasce', item('ferramenta', 1, forma='tenaz', dono='eu', efeitos=[{'chave': 'prumo'}] if prumo_na_tenaz else [])]], onde='vila', texto='as ferramentas de prova')
        if paciencia: p['habilidades'] = {'paciencia': dict(grau=3, marcas=0, origem='uso', desde=1, dia_grau=None, feitos=[])}; p.setdefault('marca', {})['paciencia'] = E['relogio']['dia']
        c = oficio.valor(E, 'eu', 0); F = obra_de(E, espada(0), [12], [11], [10], [9]); return c['fx']['prumo'], oficio.efeitos_em_uso(E, 'eu')['prumo'], F['texto']
    pr, pf, t = remate(False, True)
    R['o prumo que vem só da habilidade não vai para a conta das ferramentas'] = pr > 0 and pf == 0 and 'os efeitos das suas ferramentas' not in t and f'nesta obra valeu: prumo {pr} (das habilidades)' in t
    pr, pf, t = remate(True, True)
    R['com prumo na tenaz e na habilidade: a ferramenta leva o dela, e a obra diz o todo e de quem é o resto'] = pr > pf > 0 and f'os efeitos das suas ferramentas: prumo {pf}' in t and f'nesta obra valeu: prumo {pr} ({pf} das ferramentas; o resto das habilidades)' in t
    pr, pf, t = remate(True, False)
    R['só com a ferramenta, a linha é a de sempre'] = pr == pf > 0 and f'os efeitos das suas ferramentas: prumo {pf}' in t and 'nesta obra valeu' not in t
    ruim = [k for k, v in R.items() if not v]
    return ('A MESA DA FORJA NÃO DIZ O QUE NÃO É (a revisão do Dia 310): o teto de quem não tem a mão de Treinado, e o dono de cada efeito no remate', ' · '.join(R) if not ruim else 'ERRADO: ' + ' · '.join(ruim), not ruim)


def _o_anao(n):
    """Q8 A OFERTA DO ANÃO CUMPRIDA: o que o nascimento promete ("em cada uma das três partes de trabalho da obra de metal") sai no `pede`, na conta e no dado do remate; na obra de madeira e
    na de couro, nada. E quanto ele faz, com os atributos do povo por cima dos do ferreiro da meta: acima do humano em toda linha, até ANAO_ATE"""
    import povos, tabelas_povos as TP
    g = povos.mod({'povo': 'anão'}, 'obra', oficio='forja', metal=True); linhas = []; ruins = []; oferta = ' '.join(povos.oferta('anão')); anao = anao_de
    if f'+{g} em cada uma das três partes de trabalho da obra de metal' not in oferta: ruins.append('a oferta não diz o número')
    for quem, cat, k, ate in ANAO_ATE:
        h = oficio.valor(ferreiro_de(quem), 'eu', cat)['chances'].get(k, 0); a = oficio.valor(anao(ferreiro_de(quem)), 'eu', cat)['chances'].get(k, 0); linhas.append(f'{quem}, {T.CATS[k]}: {h:.0%} o humano, {a:.0%} o anão')
        if not h < a <= ate: ruins.append((quem, k, round(h, 3), round(a, 3)))
    pecas_ = (('a espada', oficio.molde('arma', 0, 'Espada de prova', familia='espada'), 'forja', g), ('o arco', oficio.molde('arma', 0, 'Arco de prova', familia='arco'), 'forja', 0), ('a armadura de couro', oficio.molde('armadura', 0, 'Couro de prova', material='couro'), 'couro', 0))
    for nome, peca, of, quer in pecas_:
        E = ferreiro_de('Treinado de build')
        if of == 'couro': estado.aplica(E, 'mestre', [['pessoa', 'eu', 'maestria.couro', 'poe', 4]], texto='a mão de couro da prova')
        antes = oficio.valor(E, 'eu', 0, of, peca=peca)['soma']; E['gente']['eu']['povo'] = 'anão'; c = oficio.valor(E, 'eu', 0, of, peca=peca); txt = oficio.pede(E, 'eu', peca)
        F = obra_de(E, peca); dado = sum(x['mais'] for x in F['rolagem']['partes'])
        if c['soma'] - antes != 3 * quer or (f'povo +{quer}' in txt) != bool(quer) or dado != c['soma']: ruins.append((nome, antes, c['soma'], dado, txt[:80]))
    return ('Q8 A OFERTA DO ANÃO CUMPRIDA: o que o nascimento promete na obra de metal sai no `pede`, na conta e no dado (no arco e no couro, nada); e o anão faz mais que o humano em toda linha, sem fazer do topo uma obra certa',
            f'+{g} em cada parte de trabalho, +{3 * g} na soma da espada; ' + ' · '.join(linhas) + (f'; ERRADO: {ruins[:3]}' if ruins else ''), not ruins)


def _cada_atributo(n):
    """Q2 A CADA ATRIBUTO CONTA (o jogador: "nos outros saves até a Sorte que eu upava contava"): +10 em qualquer um dos nove atributos da obra sobe a chance da categoria em jogo em 3 pontos
    ou mais, de quem está no meio da régua; e a conta da mesa diz esse número (o que ela promete é o que sai de subir o atributo de verdade)"""
    ruins = []; linhas = []; faltou = set(NOVE); casos = 0
    for quem, cat, esc, of in (('recém-nascido', 1, {}, 'forja'), ('recém-nascido', 1, dict(quarto='paciencia'), 'forja'), ('Mestre do mundo', 3, {}, 'forja'), ('Mestre tardio', 4, dict(quarto='paciencia'), 'forja'), ('recém-nascido', 1, {}, 'couro')):
        E = ferreiro_de(quem)
        if of == 'couro': estado.aplica(E, 'mestre', [['pessoa', 'eu', 'maestria.couro', 'poe', 4]], texto='a mão de couro da prova')
        c = oficio.valor(E, 'eu', cat, of, **esc); paga = {(a, q): (d, ch) for a, q, d, ch in oficio.o_que_paga(c)}; alvo, hoje = oficio._alvo(c); mesa = oficio.diz_valor(c); ganhos = {}
        for (a, q), (d, promete) in paga.items():
            p = E['gente']['eu']; v = p['atributos'][a]; p['atributos'][a] = v + 10; c2 = oficio.valor(E, 'eu', cat, of, **esc); p['atributos'][a] = v
            deu = _chance(c2['chances'], f'{alvo}+'); g = deu - hoje; ganhos[a] = g; casos += 1; faltou.discard(a)
            if g < 0.03 or abs(deu - promete) > 1e-12 or c2['soma'] - c['soma'] != d or f'{a} ' not in mesa or oficio._pct(promete) not in mesa: ruins.append((quem, of, a, round(g, 4), round(promete - deu, 6)))
        com = ', a paciência' if esc else ''
        linhas.append(f"{quem} ({'couro, ' if of == 'couro' else ''}{T.CATS[alvo]} hoje {hoje:.0%}{com}): " + ', '.join(f'{a} {g * 100:+.0f}' for a, g in sorted(ganhos.items(), key=lambda kv: -kv[1])))
    return [('Q2 CADA ATRIBUTO CONTA: +10 em qualquer um dos nove atributos da obra (a Força, a Agilidade, o Vigor, a Vontade, a Percepção, a Afinidade, a Inteligência, a Sabedoria, a Sorte) sobe a chance da categoria em jogo em 3 pontos ou mais, de quem está no meio da régua; e a mesa promete o número que sai',
             ' · '.join(linhas) + f" (pontos de %); {casos} casos, {len(ruins)} fora" + (f' ({ruins[:3]})' if ruins else '') + (f"; sem prova: {', '.join(sorted(faltou))}" if faltou else ''), not ruins and not faltou)]


def _partes_fecham(n):
    """Q3 A CONTA DA MESA É A DO DADO: em obras de verdade, de ferreiros e escolhas diferentes: quatro dados, uma rolagem só no caderno do turno; cada parte = o dado + o que o pede mostrou;
    o total = a soma das quatro; o texto traz as quatro linhas; a categoria é a da cópia da regra; o estado inteiro"""
    casos = list(PERFIS.items()); erros = []; m = max(120, n // 2)
    for i in range(m):
        quem, f = casos[i % len(casos)]; q, cap = ESCOLHAS[(i // len(casos)) % len(ESCOLHAS)]; cat = i % 3 if f['mao'] < 6 else 3 + i % 3
        E = ferreiro_de(quem, semente=i + 1); oid, _ = obra_pronta(E, cat, quarto=q, capricho=cap); c = oficio.valor(E, 'eu', cat, quarto=q, capricho=cap); F = oficio.remata(E, oid); r = F['rolagem']; P = r['partes']
        s, uns, abre, v, fa = _le([(x['parte'], x['dado']) for x in P]); fc = -1 if c['ferramenta_cat'] is None else c['ferramenta_cat']; sai = _regra(s + c['soma'], uns, abre, v, fa, c['teto'], fc)[0]
        seco = [x for x in P if x['parte'] == 'paciencia']; dois = [x for x in P if 'outro' in x]
        certo = (len(E['turno']['dados']) == 1 and len(P) == 4 and [x['parte'] for x in P] == list(O.PARTES) + [q] and all(x['mais'] == y['soma'] and x['soma'] == sum(x['dado']) + x['mais'] and sum(b for _, _, b in y['atributos']) + sum(k for _, k in y['mais']) == y['soma'] for x, y in zip(P, c['partes']))
                 and r['total'] == sum(x['soma'] for x in P) == s + c['soma'] and all(f"{x['nome']:<10}" in F['texto'] and f"= {x['soma']}: {teste.palavra(x)}" in F['texto'] for x in P) and F['sai'] == sai
                 and all(len(x['dado']) == 1 for x in seco) and [x['parte'] for x in dois] == ([cap] if cap else []) and all(sum(x['dado']) >= sum(x['outro']) for x in dois)
                 and all(1 <= d <= 20 for x in P for d in x['dado']) and all(d == 20 for x in P for d in x['dado'][:-1]))
        if not certo: erros.append((quem, q, cap, cat, F['sai'], sai))
    return ('Q3 A CONTA DA MESA É A DO DADO: em cada obra de verdade, quatro dados numa rolagem só do caderno; cada parte é o dado mais o que o pede mostrou; o total é a soma das quatro; o remate mostra as quatro linhas; a categoria é a da regra escrita à parte',
            f"{m} obras de {len(casos)} ferreiros, com as {len(ESCOLHAS)} escolhas: {len(erros)} erradas" + (f' ({erros[:3]})' if erros else ''), not erros)


def _as_escolhas(n):
    """Q4 AS ESCOLHAS: a paciência e o capricho custam metade a mais dos blocos cada um (para cima, no mínimo 1), guardam-se na obra e valem no remate; a paciência não explode nem pesa no 1 e
    no 20; o que se diz torto se recusa; o encanto não as tem; o ferreiro do mundo e a obra de antes (sem os campos) ficam no acaso, sem capricho; e cada escolha muda o jogo"""
    ok = {}; b = [O.blocos(k) for k in range(6)]
    ok['blocos'] = all(O.blocos_da_obra(k) == b[k] and O.blocos_da_obra(k, 'paciencia') == O.blocos_da_obra(k, 'acaso', 'tecnica') == b[k] + max(1, -(-b[k] // 2)) and O.blocos_da_obra(k, 'paciencia', 'paciencia') == b[k] + 2 * max(1, -(-b[k] // 2)) for k in range(6)) and O.blocos_da_obra(1, 'paciencia', 'materia') == 7
    E = ferreiro_de('Treinado de build'); peca = espada(1); entrega(E, peca); R = oficio.forjar(E, 'eu', peca, blocos=0, quarto='paciência', capricho='técnica'); o = E['itens']['obras'][R['obra']]
    ok['guarda'] = o['quarto'] == 'paciencia' and o['capricho'] == 'tecnica' and o['pede'] == 7 and not estado.valida(E)
    estado.aplica(E, 'mestre', [['obra', R['obra'], 'blocos', 'poe', 5]], texto='os blocos da prova'); ok['cedo'] = bool(recusa(lambda: oficio.remata(E, R['obra'])))      # com os blocos do acaso, ainda não fecha
    estado.aplica(E, 'mestre', [['obra', R['obra'], 'blocos', 'poe', 7]], texto='os blocos da prova'); F = oficio.remata(E, R['obra']); P = {x['parte']: x for x in F['rolagem']['partes']}
    ok['vale'] = set(P) == set(O.PARTES) | {'paciencia'} and 'outro' in P['tecnica'] and P['paciencia'].get('seco') is True and 'o capricho fica com o melhor' in F['texto']
    tortas = [recusa(lambda k=k: oficio.forjar(E, 'eu', espada(0), blocos=0, **k)) or '' for k in (dict(quarto='pressa'), dict(capricho='sorte'), dict(capricho='paciencia'))]
    estado.aplica(E, 'gera', [['pessoa', 'eu', 'maestria.encanto', 'poe', 2], ['lugar', 'vila', 'runas', 'poe', 1]], onde='vila', texto='a mesa de runas da prova')
    encanto_ = recusa(lambda: oficio.forjar(E, 'eu', oficio.molde('amuleto', 0, 'Amuleto de prova'), blocos=0, quarto='paciencia')) or ''
    ok['torta'] = tortas[0].startswith('quarto= pede') and all(t.startswith('capricho= pede') for t in tortas[1:]) and 'quatro partes' in encanto_ and not E['itens']['obras']
    E2 = ferreiro_de('recém-nascido', semente=5); oid, _ = obra_pronta(E2, 1); o2 = E2['itens']['obras'][oid]; antes = copy.deepcopy(E2); o2.pop('quarto', None); o2.pop('capricho', None)      # a obra aberta antes do Dia 310
    ok['obra_velha'] = estado.valida(E2) == [] and [x['parte'] for x in oficio.remata(E2, oid)['rolagem']['partes']] == ['materia', 'processo', 'tecnica', 'acaso'] and antes['itens']['obras'][oid].get('capricho') is None and not estado.valida(E2)
    c = {(q, cap): oficio.valor(ferreiro_de('Mestre do mundo'), 'eu', 3, quarto=q, capricho=cap) for q, cap in ESCOLHAS}; ch = {k: x['chances'].get(3, 0) for k, x in c.items()}
    ok['capricho_paga'] = all(ch[(q, cap)] >= ch[(q, None)] + 0.05 for q, cap in ESCOLHAS if cap)
    seco = [teste.rola_partes(E, 'a prova da paciência', [dict(parte='paciencia', nome='PACIÊNCIA', soma=0, seco=True)], 0)['partes'][0]['dado'] for _ in range(2000)]; E['turno']['dados'].clear()
    ok['seca'] = all(len(d) == 1 for d in seco) and {d[0] for d in seco} == set(range(1, 21)) and abs(sum(d[0] for d in seco) / 2000 - 10.5) < 0.6
    ef = {q: oficio.efeitos_de(c[(q, None)])['efeitos'] for q in O.QUARTOS}; falhas = [k for k, v in ok.items() if not v]
    return ('Q4 AS ESCOLHAS DE QUEM FORJA: o acaso ou a paciência, e o capricho numa parte: metade a mais dos blocos cada um, guardadas na obra, valem no remate; a paciência não explode nem pesa no 1 e no 20; o capricho sobe a chance em 5 pontos ou mais; a obra de antes segue no acaso, sem capricho',
            f"{sum(ok.values())} de {len(ok)} conferências" + (f" (falham: {', '.join(falhas)})" if falhas else '') + '; o Mestre do mundo com um núcleo Épico: ' + ' · '.join(f"{q}{f' com capricho em {cap}' if cap else ''} {ch[(q, cap)]:.0%} em {O.blocos_da_obra(3, q, cap)} blocos" for q, cap in ESCOLHAS)
            + f"; efeito por obra: acaso {ef['acaso']:.2f}, paciência {ef['paciencia']:.2f}", not falhas)


def _peso_e_obra(n):
    """Q5 O PESO NÃO MEXE NA OBRA: com o tabelas.PESO_NOVO ligado e desligado, a conta da obra de quatro partes é a mesma; e nas obras que seguem no teste de passar (o ajuste, o encanto, a
    alquimia), o dado de verdade soma exatamente a conta que a mesa mostrou, sem dado de atributo. (A junção, Dia 310) A Inteligência da leva entra pela régua da bancada (÷ 10), e a frase do
    fim diz todas as parcelas: a Inteligência, a árvore e o povo (o gnomo soma no encanto, o meio-orc tira)"""
    import encanto, alquimia, povos, re
    def fecha(txt):                                         # as parcelas escritas depois de "(o +N:" somam N?
        m = re.search(r'\(o \+(\d+): ([^)]*)\)', txt); return bool(m) and int(m[1]) == sum(int(x.replace('−', '-')) for x in re.findall(r'−?\d+', m[2]))
    ruins = []; contas = {}; era = T.PESO_NOVO
    try:
        for liga in (False, True):
            T.PESO_NOVO = liga; E = ferreiro_de('Treinado de build', prata=900); contas[liga] = [oficio.valor(E, 'eu', k)['soma'] for k in range(6)]
            estado.aplica(E, 'gera', [['item', 'nasce', item('arma', 1, 'Espada Incomum de prova', familia='espada', dono='eu')]], onde='vila', texto='a peça do ajuste'); iid = f"i{E['itens']['seq']:04d}"
            c = oficio.conta(E, 'eu', 1, contra=O.ajuste_contra(1)); R = oficio.ajustar(E, 'eu', iid); r = R['rolagem']; at = E['gente']['eu']['atributos']
            if r['bonus'] + r['mais'] + r['pena'] != c['soma'] or r.get('d4') or c['afinidade'] != (at['Força'] + at['Agilidade']) // 20: ruins.append((liga, 'ajuste', r['bonus'], r['mais'], c['soma']))
            for of in ('encanto',):
                estado.aplica(E, 'gera', [['pessoa', 'eu', f'maestria.{of}', 'poe', 2], ['lugar', 'vila', 'runas', 'poe', 1]], onde='vila', texto='a bancada da prova'); peca = oficio.molde('amuleto', 0, 'Amuleto de prova'); c = oficio.conta(E, 'eu', 0, of)
                r = obra_de(E, peca)['rolagem']
                if r['bonus'] + r['mais'] + r['pena'] != c['soma'] or r.get('d4'): ruins.append((liga, of, r['bonus'], r['mais'], c['soma']))
            for pv in ('gnomo', 'meio-orc'):                # o povo de quem encanta, na conta e na frase
                E['gente']['eu']['povo'] = pv; c = oficio.conta(E, 'eu', 0, 'encanto'); d = oficio.diz_conta(c); R = obra_de(E, oficio.molde('amuleto', 0, 'Amuleto de prova')); v = povos.mod(E['gente']['eu'], 'encanto')
                if not v or c['povo'] != v or f"{'+' if v > 0 else '−'} o povo {abs(v)}" not in d or not fecha(R['texto']) or f"o povo {'−' if v < 0 else ''}{abs(v)}" not in R['texto']: ruins.append((liga, pv, d, R['texto'][-240:]))
            E['gente']['eu'].pop('povo'); intel = []
            for it_ in (50, 85, 30):                        # a leva: a Inteligência pela régua da bancada, a mesma com o peso ligado e desligado
                E['gente']['eu']['atributos']['Inteligência'] = it_; mat = alquimia.materia_leva('cura', 0)
                estado.aplica(E, 'gera', [['pessoa', 'eu', 'maestria.alquimia', 'poe', 2], ['lugar', 'vila', 'botica', 'poe', 1]] + [['pessoa', 'eu', 'carga.' + k, 'soma', q] for k, q in mat.items()], onde='vila', texto='a botica da prova')
                c = oficio.conta(E, 'eu', 0, 'alquimia'); intel.append(c['intel']); R = alquimia.fazer(E, 'eu', 'cura', 0); r = R['rolagem']
                if r['bonus'] + r['mais'] != c['soma'] - c['pena'] or r.get('d4') or not fecha(R['texto']): ruins.append((liga, 'leva', it_, r['bonus'], r['mais'], c['soma'], R['texto'][-240:]))
            if intel != [0, 3, -2]: ruins.append((liga, 'a Inteligência na leva', intel))
    finally: T.PESO_NOVO = era
    return ('Q5 O PESO NÃO MEXE NA OBRA: ligado ou desligado, a conta da obra de quatro partes é a mesma, e no ajuste, no encanto e na leva (o teste de passar) o dado soma a conta que a mesa mostrou (o ajuste, pela média da Força e da Agilidade; a leva, com a Inteligência pela régua da bancada), e a frase do fim diz todas as parcelas, a do povo também',
            f"as somas do Treinado de build, da matéria Comum ao núcleo Lendário: {contas[False]} sem o peso, {contas[True]} com ele; {len(ruins)} contas que não batem" + (f' ({ruins[:3]})' if ruins else ''), contas[False] == contas[True] and not ruins)


def _uso_da_obra(n):
    """Q6 A OBRA TREINA QUEM FORJA: cada parte treina, uma vez por obra fechada, o MENOR dos dois atributos dela (a Inteligência ou a Percepção; o Vigor ou a Sabedoria, e com núcleo a
    Afinidade ou a Sabedoria; a Força ou a Agilidade; a Sorte ou a Vontade); fora do mundo dos doze, nada"""
    import atributos
    def ganhou(E, cat, **esc):
        a = dict(atributos.treino(E['gente']['eu'])); oid, _ = obra_pronta(E, cat, **esc); oficio.remata(E, oid); d = atributos.treino(E['gente']['eu']); return {k: d[k] - a.get(k, 0) for k in d if d[k] != a.get(k, 0)}
    E = ferreiro_de('recém-nascido'); um = ganhou(E, 1); dois = ganhou(E, 1, quarto='paciencia'); M_ = ferreiro_de('Mestre do mundo', ajustes=dict(Afinidade=50, Sabedoria=54)); tres = ganhou(M_, 3)
    F = oficina_de_prova(3, nivel=1, mao=2); nada = ganhou(F, 0); valida = estado.valida(E) + estado.valida(M_)
    certo = um == {'Percepção': 1, 'Sabedoria': 1, 'Agilidade': 1, 'Sorte': 1} and dois == {'Percepção': 1, 'Sabedoria': 1, 'Agilidade': 1, 'Vontade': 1} and tres == {'Percepção': 1, 'Afinidade': 1, 'Agilidade': 1, 'Sorte': 1} and nada == {}
    return ('Q6 A OBRA TREINA QUEM FORJA: cada parte treina, uma vez por obra fechada, o menor dos dois atributos dela; com núcleo, a Afinidade ou a Sabedoria; com a paciência, a Vontade; fora do mundo dos doze, nada',
            f"o recém-nascido, no acaso: {um}; na paciência: {dois}; um Mestre com núcleo: {tres}; num save sem os doze: {nada or 'nada'}", certo and not valida)


def _povo_na_obra(n):
    """Q7 O POVO NA OBRA: o gancho povos.mod(p, 'obra', oficio=, metal=) soma em Matéria, em Processo e em Técnica (três vezes), dito na mesa; sem o gancho, ou com o povo que não tem nada a dizer da obra, nada"""
    import povos
    E = ferreiro_de('Mestre do mundo'); tinha = getattr(povos, 'mod', None); pedidos = []
    def mod(p, chave, **kw): pedidos.append((chave, kw.get('oficio'), kw.get('metal'))); return 3 if chave == 'obra' and kw.get('metal') else 0
    try:
        if tinha: del povos.mod
        sem = oficio.valor(E, 'eu', 1, peca=espada(1)); povos.mod = mod; com = oficio.valor(E, 'eu', 1, peca=espada(1)); arco = oficio.valor(E, 'eu', 1, peca=oficio.molde('arma', 1, familia='arco')); mesa = oficio.diz_valor(com)
        oid, _ = obra_pronta(E, 1); r = oficio.remata(E, oid)['rolagem']
    finally:
        if tinha: povos.mod = tinha
        elif hasattr(povos, 'mod'): del povos.mod
    onde = [x['parte'] for x in com['partes'] if ('povo', 3) in x['mais']]
    certo = com['soma'] == sem['soma'] + 9 and arco['soma'] == sem['soma'] and onde == list(O.PARTES) and mesa.count('povo +3') == 3 and ('obra', 'forja', True) in pedidos and ('obra', 'forja', False) in pedidos and sum(x['mais'] for x in r['partes']) == com['soma']
    return ('Q7 O POVO NA OBRA: o que o povo dá na obra de metal soma em Matéria, em Processo e em Técnica, dito na mesa e no dado; na obra de madeira, nada; sem o gancho, nada',
            f"sem o gancho +{sem['soma']}; com um povo de +3 no metal, +{com['soma']} na espada ({', '.join(O.PARTE_NOME[q] for q in onde)}) e +{arco['soma']} no arco", certo)


def _obra_aberta(n):
    d = tempfile.mkdtemp(prefix='m10_oficio_'); antes = os.environ.get('MOTOR10_MUNDO'); os.environ['MOTOR10_MUNDO'] = d
    try:
        estado.grava(oficina_de_prova(nivel=2, afinidade=50, mao=2, prata=200, carga={'metal:2': 3}))
        E = estado.carrega(); p0 = oficio.prata_do_mundo(E); R = oficio.forjar(E, 'eu', espada(2)); oid = R['obra']; estado.grava(E); o1 = copy.deepcopy(E['itens']['obras'].get(oid)); parou = (R['feitos'], R['parou'])
        E = estado.carrega(); o2 = E['itens']['obras'].get(oid); voltas = 0; sem_materia = E['gente']['eu'].get('carga', {}).get('metal:2', 0) == 0
        while not R['fim'] and voltas < 6:
            repousa(E); R = oficio.continua(E, 'eu'); estado.grava(E); E = estado.carrega(); voltas += 1
        evs = [json.loads(x) for x in open(os.path.join(d, 'eventos.jsonl'), encoding='utf-8').read().splitlines()]; blocos = sum(1 for e in evs if any(x[0] == 'obra' and x[2:4] == ['blocos', 'soma'] for x in e['efeitos']))
        certo = (parou[1] and 0 < parou[0] < O.blocos(2) and o1 == o2 and o1['blocos'] == parou[0] and sem_materia and R['fim'] in ('acertou', 'abaixo', 'perdeu') and oid not in E['itens']['obras']
                 and blocos == O.blocos(2) == E['gente']['eu']['treino']['forja'] and len(E['turno']['dados']) == 1 and E['relogio']['dia'] > 1 and not estado.valida(E) and oficio.prata_do_mundo(E) == p0)
        return ('A OBRA ABERTA: a obra de vários dias sobrevive a gravar e abrir o estado; o ato para quando o corpo cruza um limiar; o teste só sai no último bloco',
                f"a obra Rara parou no bloco {parou[0]} de {O.blocos(2)} ({parou[1]}); gravada e aberta de novo, {'igual' if o1 == o2 else 'DIFERENTE'}; fechou no Dia {E['relogio']['dia']} com {blocos} blocos e {len(E['turno']['dados'])} teste ({R['fim']})", certo)
    finally:
        os.environ.pop('MOTOR10_MUNDO', None)
        if antes is not None: os.environ['MOTOR10_MUNDO'] = antes
        shutil.rmtree(d, ignore_errors=True)


def _rubra(cat=3, quem='Mestre de build'):
    """uma obra de núcleo com os quatro dados JÁ CAÍDOS e guardados nela: o que a única da peça rubra grava (obra['dados'] e obra['rubra'], pelos mesmos eventos), com o dado de verdade.
    Devolve (o mundo, a obra, o núcleo)"""
    E = ferreiro_de(quem); oid, nid = obra_pronta(E, cat); o = E['itens']['obras'][oid]; c = oficio.valor(E, 'eu', cat, 'forja', o['lugar'], 'acaso', None, o['peca'], None)
    r = teste.rola_partes(E, 'forjar (os dados da prova)', c['partes'], c['contra'], quem='eu', pena=c['pena'], dom=c['oculto'])
    estado.aplica(E, oficio.evento_de('forja'), [['obra', oid, 'dados', 'poe', copy.deepcopy(r)], ['obra', oid, 'rubra', 'poe', dict(teto=c['teto'], fc=c['ferramenta_cat'], fx=dict(c['fx']), em=estado.agora(E))]],
                  onde=o['lugar'], quem=['eu'], texto='os quatro dados caíram, e a peça ainda está rubra')
    return E, oid, nid


def _larga_depois_dos_dados(n):
    """(a revisão do Dia 310) QUEM VIU OS DADOS E LARGA A OBRA PERDE O NÚCLEO E A MATÉRIA. Antes, a peça rubra largada devolvia o núcleo: quem tinha a única via os quatro dados, largava a
    obra ruim e rolava outra vez com o mesmo núcleo. Mede-se o que o jogador vê: o núcleo fora do Livro, a carga igual, o mesmo núcleo recusado noutra obra, e o aviso na mesa ANTES
    (a oficina e a tela da peça rubra). Largar antes dos dados segue como era (o núcleo fica; com zero blocos, a matéria volta). E a gravação e a leva com o dado que falhou guardado
    (quem tem a segunda chance): largar é fechar como o dado mandou, com o estrago e a maldição da falha na peça gravada"""
    R = {}
    E, oid, nid = _rubra(); carga = dict(E['gente']['eu']['carga'])
    aviso_mesa = next((l for l in oficio.ver(E, 'eu') if oid in l), ''); telas = [oficio.remata(E, oid), oficio.continua(E, 'eu', oid)]      # a tela em que a obra pára, e a de quem a retoma
    R['a mesa diz antes: a linha da obra na oficina, a tela em que a peça pára rubra e a de quem a retoma'] = 'largar agora perde a matéria e o núcleo' in aviso_mesa and all(t.get('rubra') and t['texto'].count('LARGAR AGORA') == 1 and 'o núcleo' in t['texto'].split('LARGAR AGORA')[1] for t in telas)
    F = oficio.larga(E, 'eu', oid); depois = dict(E['gente']['eu']['carga'])
    R['a peça rubra largada: o núcleo sai do Livro, a matéria não volta, a obra fecha, e a frase o diz'] = (nid not in E['itens']['itens'] and depois == carga and oid not in E['itens']['obras']
                                                                                              and 'o núcleo se perde' in F['texto'] and 'a matéria se perde' in F['texto'] and not estado.valida(E))
    outra = espada(3); estado.aplica(E, 'gera', [['pessoa', 'eu', 'carga.' + k, 'soma', q] for k, q in oficio.materia_de(outra).items()], onde='vila', texto='a matéria de outra tentativa')
    R['o mesmo núcleo não abre outra obra (não há segunda rolagem)'] = bool(recusa(lambda: oficio.forjar(E, 'eu', outra, blocos=0, nucleo=nid)))
    E, oid, nid = _rubra(); E['lugares']['longe'] = dict(nome='Longe', em='em Longe', tipo='ermo', estoque={}); E['gente']['eu']['lugar'] = 'longe'; A = copy.deepcopy(E)
    R['fechar de OUTRO lugar recusa e nada muda (a peça não nasce na mão de quem está longe)'] = 'é lá que se fecha' in (recusa(lambda: oficio.fecha(E, 'eu', oid)) or '') and all(E[k] == A[k] for k in ('gente', 'itens', 'lugares'))
    E, oid, nid = _rubra(); F = oficio.fecha(E, 'eu', oid)
    R['fechar a peça rubra segue igual: o teste gasta o núcleo e a peça sai (ou se perde) pelos dados guardados'] = nid not in E['itens']['itens'] and F['fim'] in ('acertou', 'abaixo', 'perdeu') and F['rolagem']['o_que'] == 'forjar (os dados da prova)'
    E = ferreiro_de('Mestre de build'); oid, nid = obra_pronta(E, 3); F = oficio.larga(E, 'eu', oid)
    R['largar ANTES dos dados, com blocos feitos: a matéria se perde e o núcleo fica (como a regra diz)'] = E['itens']['itens'].get(nid, {}).get('dono') == 'eu' and 'a matéria se perde' in F['texto'] and 'núcleo' not in F['texto']
    E = ferreiro_de('Mestre de build'); peca = espada(3); nid = entrega(E, peca); c0 = dict(E['gente']['eu']['carga']); oid = oficio.forjar(E, 'eu', peca, blocos=0, nucleo=nid)['obra']; F = oficio.larga(E, 'eu', oid)
    R['largar com zero blocos: a matéria volta e o núcleo fica'] = E['gente']['eu']['carga'] == c0 and E['itens']['itens'].get(nid, {}).get('dono') == 'eu' and 'a matéria volta' in F['texto']
    import provas_unicas_oficio as PUO, luta                # a gravação e a leva que falham na mão de quem tem a segunda chance: o dado fica guardado na obra (as cenas do banco das únicas)
    for nome, k, passos in (('a gravação', 'nome_penhorado', [PUO.feitico, PUO.falha_na('encanto', 'gravar', PUO.SP, 'prender')]), ('a leva', 'segunda_fervura', [PUO.falha_na('alquimia', 'fazer', 'cura', 'Raro')])):
        o = None; velho = luta.D
        try:
            for s_ in range(1, 13):
                luta.semente(s_ * 31); E, eu = PUO.mundo(k, 0)
                for x in passos: x(E, eu)
                o = next((o for o in E['itens']['obras'].values() if o.get('dados')), None)
                if o: break
        finally: luta.D = velho
        if not o: R[f'{nome} que falha com a segunda chance na mão: o dado fica guardado (em 12 tentativas)'] = False; continue
        R[f'{nome} que falhou diz, já ao parar, o que custa largar (uma vez só)'] = oficio.remata(copy.deepcopy(E), o['id'])['texto'].count('LARGAR AGORA') == 1
        it0 = copy.deepcopy(E['itens']['itens'].get(o.get('item'))); G = copy.deepcopy(E); H = copy.deepcopy(E); PUO.cmd(G, f"oficio fecha {o['id']}"); t = PUO.cmd(H, f"oficio larga {o['id']}")
        igual = all(G[a] == H[a] for a in ('gente', 'itens', 'lugares')); sofre = it0 is None or H['itens']['itens'][o['item']]['dur'][0] < it0['dur'][0] or bool(H['itens']['itens'][o['item']].get('maldita'))
        R[f'{nome} com o dado que falhou guardado: largar é fechar como ele mandou' + (' (a peça sofre o estrago da falha)' if it0 else '')] = igual and sofre and o['id'] not in H['itens']['obras'] and 'RECUSA' not in t and not estado.valida(H)
    ruim = [k for k, v in R.items() if not v]
    return ('A PEÇA RUBRA LARGADA (a revisão do Dia 310): quem viu os dados e larga a obra perde o núcleo e a matéria, e a mesa o diz antes; largar antes dos dados segue como era; a gravação e a leva com o dado que falhou guardado fecham como ele mandou',
            ' · '.join(R) if not ruim else 'ERRADO: ' + ' · '.join(ruim), not ruim)


def _conserto(n):
    E = oficina_de_prova(nivel=1, afinidade=50, mao=2, prata=500, carga={'metal:2': 2})
    estado.aplica(E, 'gera', [['item', 'nasce', item('arma', 2, 'Espada Rara de prova', familia='espada', dono='eu')]], texto='a peça de prova'); iid = f"i{E['itens']['seq']:04d}"
    estado.aplica(E, 'mestre', [['item', iid, 'dur', 'soma', -20]], texto='a peça gasta'); tabela = round(O.preco(2) * M.CONSERTO_PONTO * 10)
    eu0 = E['gente']['eu']['moedas']; vila0 = E['lugares']['vila']['estoque']['prata']; total0 = oficio.prata_do_mundo(E); t0 = estado.agora(E)
    R = oficio.consertar(E, 'eu', iid, pontos=10, pago=True); it = E['itens']['itens'][iid]
    pago = (R['custo'] == tabela == 216 and E['gente']['eu']['moedas'] == eu0 - tabela and E['lugares']['vila']['estoque']['prata'] == vila0 + tabela and oficio.prata_do_mundo(E) == total0 and it['dur'] == [20, 30] and estado.agora(E) - t0 == 1)
    t1 = estado.agora(E); R2 = oficio.consertar(E, 'eu', iid, pontos=10); it = E['itens']['itens'][iid]; p = E['gente']['eu']
    meu = it['dur'] == [30, 30] and estado.agora(E) - t1 == 2 and p.get('carga', {}).get('metal:2', 0) == 1 and p['moedas'] == eu0 - tabela and p['treino']['forja'] == 2 and not estado.valida(E)
    return ('O CONSERTO: 10 pontos de uma peça Rara custam o que a tabela diz (2% de 1.080 por ponto), e a prata vai para a oficina; feito por você, custa tempo e matéria',
            f"pago: {R['custo']} de prata (a tabela diz {tabela}), o dono {eu0} → {eu0 - R['custo']}, a oficina {vila0} → {E['lugares']['vila']['estoque']['prata']}, em {R['feitos']} bloco; "
            f"na sua bancada: {R2['pontos']} pontos em {R2['feitos']} blocos, com 1 de metal Raro e nenhuma prata", pago and meu)


def _sob_medida(n):
    al = 5; E = oficina_de_prova(nivel=2, afinidade=50, mao=4, prata=300, fogo=al, bigorna=al, receita=al, ajudante=al)
    E['gente']['outro'] = dict(copy.deepcopy(E['gente']['eu']), nome='Bera', jogador=False)                 # a mão do gerador: mais uma pessoa na vila
    estado.aplica(E, 'gera', [['item', 'nasce', item('arma', 2, 'Espada Rara de prova', familia='espada', dono='eu')], ['item', 'i0001', 'uso', 'poe', None]], texto='a peça de prova'); iid = f"i{E['itens']['seq']:04d}"
    estado.aplica(E, 'gera', [['item', iid, 'uso', 'poe', 'arma']], texto='o Aldric empunha a peça'); antes = ficha(estado.lutador(E, 'eu'))['arma']; fins = []; t0 = estado.agora(E); p0 = oficio.prata_do_mundo(E)
    for _ in range(40):
        t0 = estado.agora(E); R = oficio.ajustar(E, 'eu', iid); fins.append(R['fim']); gasto = estado.agora(E) - t0
        if R['fim'] == 'acertou': break
        repousa(E)
    it = E['itens']['itens'][iid]; sm = it.get('sob_medida') or {}; dono = ficha(estado.lutador(E, 'eu'))['arma']
    estado.aplica(E, 'mestre', [['item', iid, 'dono', 'poe', 'outro'], ['item', iid, 'uso', 'poe', 'arma']], texto='a peça passa para outra mão'); outro = ficha(estado.lutador(E, 'outro'))['arma']
    certo = (fins[-1] == 'acertou' and sm.get('dono') == 'Aldric' and sm.get('grau') == O.ajuste_grau(4) == 2 and gasto == O.ajuste_blocos(2) and dono['cat'] == 2 and dono['acerto'] == antes['acerto'] + 1
             and outro['cat'] == 1 and outro['mult'] * 3 == dono['mult'] and not estado.valida(E) and oficio.prata_do_mundo(E) == p0)
    return ('SOB MEDIDA: a peça ajustada rende no dono e rende uma categoria abaixo na mão de outro (pessoas.ficha)',
            f"ajuste de um Treinado numa espada Rara: {len(fins)} tentativa(s) de {O.ajuste_blocos(2)} blocos ({', '.join(fins)}); grau {sm.get('grau')}, gravada para {sm.get('dono')}; "
            f"no dono: {T.CATS[dono['cat']]}, acerto {antes['acerto']:g} → {dono['acerto']:g}, × {dono['mult']:g}; na mão de outro: {T.CATS[outro['cat']]}, acerto {outro['acerto']:g}, × {outro['mult']:g}", certo)


def _maestria(n):
    al = 5; E = oficina_de_prova(nivel=4, afinidade=60, prata=100, fogo=al, bigorna=al, receita=al, ajudante=al); I, Tr, Me, Le = (O.OFICIO_BLOCOS[g] for g in (2, 4, 6, 8)); p0 = oficio.prata_do_mundo(E)
    estado.aplica(E, 'gera', [['item', 'nasce', item('ferramenta', 3, forma=f_, dono='eu')] for f_ in ('martelo', 'tenaz')], onde='vila', texto='o martelo e a tenaz Épicos da prova')     # a Lei do Valor: sem ferramenta, a Épica sai uma vez em quinze
    estado.aplica(E, 'mestre', [['pessoa', 'eu', 'treino.forja', 'soma', I - 2]], texto='dias de bancada, para a prova'); oficio.jornal(E, 'eu', 1); a = oficio.mao(E['gente']['eu']); oficio.jornal(E, 'eu', 1); b = oficio.mao(E['gente']['eu'])
    estado.aplica(E, 'mestre', [['pessoa', 'eu', 'treino.forja', 'soma', Le]], texto='anos de bancada, para a prova'); falta = oficio.sobe(E, 'eu'); c = oficio.mao(E['gente']['eu']); obras = 0
    while oficio.mao(E['gente']['eu']) < 6 and obras < 60:                                  # o feito de Mestre: uma Épica nascida da própria mão
        oid, _ = obra_pronta(E, 3); oficio.remata(E, oid); obras += 1
    d = oficio.mao(E['gente']['eu']); feito = E['gente']['eu'].get('marca', {}).get('feito_forja'); obras2 = 0; doze(E, PERFIS['Mestre tardio']['at'])      # o Dia 310: a Única pede os atributos, não só a mão
    while oficio.mao(E['gente']['eu']) < 8 and obras2 < 80:                                 # o de Lendário: uma Única
        oid, _ = obra_pronta(E, 4); oficio.remata(E, oid); obras2 += 1
    e = oficio.mao(E['gente']['eu'])
    return ('A MAESTRIA DE FORJA sobe por blocos de bancada; de Mestre para cima, os blocos não bastam: pede uma obra nascida (Mestre: Épica; Lendário: Única)',
            f"com {I - 1} blocos: {T.MAESTRIAS[a]}; com {I}: {T.MAESTRIAS[b]}; com {I + Le} e nenhuma obra: {T.MAESTRIAS[c]}{falta.split(';')[0] + ')' if falta else ''}; depois da primeira Épica nascida ({obras} obra(s)): {T.MAESTRIAS[d]}; "
            f"depois da primeira Única ({obras2} obra(s)): {T.MAESTRIAS[e]}", (a, b, c, d, e) == (0, 2, 4, 6, 8) and feito == 6 and 'falta o feito' in falta and not estado.valida(E) and oficio.prata_do_mundo(E) == p0)


def _recusas(n):
    E = oficina_de_prova(nivel=1, afinidade=50, prata=5, carga={'metal:0': 3, 'metal:2': 3})
    estado.aplica(E, 'gera', [['item', 'nasce', dict(tipo='nucleo', cat=4, nome='Núcleo Único de prova', dur=[1, 1], dono='eu', onde=None, de='bicho de prova', historia=[])],
                              ['item', 'nasce', item('arma', 2, 'Espada Rara de prova', familia='espada', dono='eu')], ['item', 'i0001', 'dur', 'soma', -5]], texto='as peças de prova')
    S = PM.vila(); estado.aplica(S, 'gera', [['pessoa', 'eu', 'carga.metal:0', 'soma', 3]], texto='matéria sem oficina')        # uma vila sem oficina
    casos = [('forjar onde não há oficina', lambda: oficio.forjar(S, 'eu', espada(0))), ('forjar sem a matéria', lambda: oficio.forjar(E, 'eu', espada(1))),
             ('forjar uma Épica sem núcleo', lambda: oficio.forjar(E, 'eu', espada(3))), ('forjar uma Épica com um núcleo Único', lambda: oficio.forjar(E, 'eu', espada(3), nucleo='i0003')),
             ('forjar acima do Lendário', lambda: oficio.forjar(E, 'eu', oficio.molde('arma', 6, 'Espada Mítica', familia='espada'))), ('forjar as mãos', lambda: oficio.molde('arma', 0, 'Punho', familia='punho')),
             ('pôr núcleo numa obra Comum', lambda: oficio.forjar(E, 'eu', espada(0), nucleo='i0003')), ('consertar, pago, sem a prata', lambda: oficio.consertar(E, 'eu', 'i0004', pontos=10, pago=True)),
             ('consertar uma peça inteira', lambda: oficio.consertar(E, 'eu', 'i0002')), ('consertar uma Rara sem a mão (Leigo)', lambda: oficio.consertar(E, 'eu', 'i0004', pontos=5)),
             ('consertar um núcleo', lambda: oficio.consertar(E, 'eu', 'i0003')), ('ajustar sem a mão (Leigo)', lambda: oficio.ajustar(E, 'eu', 'i0001')),
             ('continuar uma obra que não existe', lambda: oficio.continua(E, 'eu')), ('servir na bancada onde não há oficina', lambda: oficio.jornal(S, 'eu', 1))]
    estado.aplica(E, 'mestre', [['item', 'i0004', 'dur', 'soma', -10]], texto='a peça gasta'); antes = retrato(E), retrato(S)
    rec = [nome for nome, f in casos if recusa(f)]; igual = antes == (retrato(E), retrato(S))
    R = oficio.forjar(E, 'eu', espada(0), blocos=0); cedo = recusa(lambda: oficio.remata(E, R['obra'])); oficio.larga(E, 'eu', R['obra']); voltou = E['gente']['eu']['carga'].get('metal:0') == 3 and not E['itens']['obras']
    estado.aplica(E, 'gera', [['pessoa', 'eu', 'moedas', 'soma', 50]], texto='prata para a prova'); peca = espada(4); nid = entrega(E, peca); m0 = sum(oficio.materia_do_mundo(E).values())
    R = oficio.forjar(E, 'eu', peca, blocos=2, nucleo=nid); oficio.larga(E, 'eu', R['obra'])                                    # largar uma obra que já foi ao fogo: a matéria se perde, o núcleo fica
    largou = sum(oficio.materia_do_mundo(E).values()) == m0 - 3 and E['itens']['itens'].get(nid, {}).get('dono') == 'eu' and not E['itens']['obras'] and E['gente']['eu']['treino']['forja'] == 2
    repousa(E); estado.aplica(E, 'mestre', [['estoque', 'vila', 'prata', 'soma', -E['lugares']['vila']['estoque']['prata']], ['pessoa', 'eu', 'moedas', 'soma', E['lugares']['vila']['estoque']['prata']]], texto='a oficina fica sem prata')
    total = oficio.prata_do_mundo(E); J = oficio.jornal(E, 'eu', 1); sem_paga = J['feitos'] == 1 and J['ganhou'] == 0 and E['gente']['eu']['treino']['forja'] == 3 and oficio.prata_do_mundo(E) == total
    M2 = oficina_de_prova(nivel=1, carga={'metal:0': 3}); estado.aplica(M2, 'gera', [['item', 'i0001', 'uso', 'poe', None], ['item', 'i0002', 'uso', 'poe', None]], texto='o Aldric tira as peças')
    oficio.forjar(M2, 'eu', espada(0), blocos=0); estado.aplica(M2, 'mestre', [['pessoa', 'eu', 'pv', 'soma', -9999], ['pessoa', 'eu', 'estado', 'poe', 'morto']], texto='o ferreiro morre, para a prova')
    L2 = M2['itens']['itens']; caiu = all(it.get('dono') is None and it.get('onde') == 'vila' and it.get('solto') for it in L2.values())
    desfez = not estado.valida(M2) and not M2['itens']['obras'] and caiu and not M2['gente']['eu'].get('carga') and M2['gente']['eu']['moedas'] == 0       # a regra da morte: a obra se desfaz NA HORA, e o que era dele cai solto onde morreu
    with contextlib.redirect_stdout(io.StringIO()) as tela: oficio.main([])
    uso = tela.getvalue().startswith('oficio.py') and 'Uso' in tela.getvalue()
    tortas = [recusa(lambda a=a: oficio.main(a)) or '' for a in (['jornal', '0'], ['jornal', 'x'], ['jornal'])]              # o número torto: UMA frase que diz o que falta, e não o uso inteiro
    uso = uso and all(t.startswith('diga quantos blocos de jornal') and len(t.splitlines()) == 1 for t in tortas)
    return ('AS RECUSAS: o que não pode abrir não abre, e nada muda pela metade; sem argumento, o script só diz o uso; o jornal com número torto ganha uma frase',
            f"{len(rec)} de {len(casos)} recusados" + ('' if len(rec) == len(casos) else f" (passaram: {', '.join(x for x, _ in casos if x not in rec)})") + f"; estado {'intacto' if igual else 'MUDOU'}; "
            f"teste antes de os blocos fecharem: {'recusado' if cedo else 'ACEITO'}; obra largada com zero blocos devolve a matéria: {'sim' if voltou else 'NÃO'}; largada com dois blocos, perde a matéria e fica com o núcleo: {'sim' if largou else 'NÃO'}; "
            f"oficina sem prata não paga o jornal, e o bloco conta: {'sim' if sem_paga else 'NÃO'}; a obra de quem morreu se desfaz na hora da morte, e o que era dele cai solto onde morreu (o estado segue inteiro): {'sim' if desfez else 'NÃO'}; sem argumento, só o uso, e `jornal 0`, `jornal x` e `jornal` com uma frase cada: {'sim' if uso else 'NÃO'}",
            len(rec) == len(casos) and igual and cedo and voltou and largou and sem_paga and desfez and uso and not estado.valida(E))


def _ferramentas(n):
    """(a Lei do Valor) O MARTELO DE FORJA E A TENAZ: cada lugar pega a melhor peça que a pessoa tem (o jogo serve nos dois), pela tabela da categoria; a de outro ofício,
    a quebrada e a de outra pessoa não valem; a afinada soma uma vez; a forja de cada uma (matéria, nome, forma); os efeitos que os dados dão; e o comando de escolher o efeito"""
    ok = {}; al = 5; VM, VT, VA = O.VALOR_MARTELO, O.VALOR_TENAZ, O.VALOR_AFINADA
    E = oficina_de_prova(nivel=2, afinidade=50, mao=4, prata=300, fogo=al, bigorna=al, receita=al, ajudante=al); L = lambda: E['itens']['itens']; p0 = oficio.prata_do_mundo(E)
    def nasce(it): estado.aplica(E, 'gera', [['item', 'nasce', it]], onde='vila', texto='a peça de prova'); return f"i{E['itens']['seq']:04d}"
    def obra(cat, margem, peca=None):
        peca = peca or espada(cat); nid = entrega(E, peca); R = oficio.forjar(E, 'eu', peca, blocos=0, nucleo=nid)
        estado.aplica(E, 'mestre', [['obra', R['obra'], 'blocos', 'poe', O.blocos(peca['cat'])]], texto='os blocos da prova')
        with dado_posto([margem]): F = oficio.remata(E, R['obra'])
        return F, L().get(F['item']) if F['item'] else None
    vf = lambda: oficio.valor_ferramentas(E, 'eu')
    sem = vf()
    ij = nasce(item('ferramenta', 0, oficio='forja', dono='eu')); com_jogo = vf()
    im = nasce(item('ferramenta', 2, forma='martelo', dono='eu')); com_martelo = vf()
    ic = nasce(item('ferramenta', 4, oficio='couro', dono='eu')); couro_na_forja = vf(); couro_no_couro = oficio.valor_ferramentas(E, 'eu', 'couro')
    at = dict(E['gente']['eu']['atributos']); estado.aplica(E, 'gera', [['pessoa', 'nasce', 'zeca', dict(nome='Zeca', nivel=1, atributos=at, lugar='vila')]], onde='vila', texto='outro ferreiro')
    nasce(item('ferramenta', 5, forma='tenaz', dono='zeca')); de_outro = vf()
    estado.aplica(E, 'mestre', [['item', im, 'dur', 'soma', -100]], texto='o martelo quebra'); quebrado = vf()
    estado.aplica(E, 'mestre', [['item', im, 'dur', 'soma', 100], ['item', im, 'efeito', 'junta', {'chave': 'afinada'}]], texto='o martelo conserta e afina'); afinado = vf()
    ok['lugares'] = (sem, com_jogo, com_martelo, couro_na_forja, couro_no_couro, de_outro, quebrado, afinado) == ((0, 0, None), (VM[0], VT[0], 0), (VM[2], VT[0], 2), (VM[2], VT[0], 2), (VM[4], VT[4], 4), (VM[2], VT[0], 2), (VM[0], VT[0], 0), (VM[2] + VA, VT[0], 2))
    c = oficio.valor(E, 'eu', 1); ok['soma'] = (c['soma'] == 4 * c['maestria'] + c['oficina'] + c['preparo'] + c['materia'] + c['nucleo'] + c['martelo'] + c['tenaz'] + sum(b for x in c['partes'] for _, _, b in x['atributos'])
                                                    and c['martelo'] == VM[2] + VA and f"martelo de forja +{VM[2] + VA}" in oficio.diz_valor(c))
    aj = oficio.conta(E, 'eu', 1, contra=O.ajuste_contra(1)); ok['ajuste'] = aj['ferramenta'] == VM[2] + VA + VT[0]                       # o ajuste (teste de passar) também soma as ferramentas
    for k in (ij, im, ic): estado.aplica(E, 'mestre', [['item', k, 'some']], texto='tira a ferramenta da prova')
    pm = oficio.molde('ferramenta', 1, oficio='martelo'); pt = oficio.molde('ferramenta', 1, oficio='tenaz'); pj = oficio.molde('ferramenta', 1, oficio='forja'); pj0 = oficio.molde('ferramenta', 0, oficio='forja')
    ok['materia'] = (oficio.materia_de(pm), oficio.materia_de(pt), oficio.materia_de(pj)) == ({M.materia('metal', 1): 2, M.materia('madeira', 1): 1}, {M.materia('metal', 1): 1, M.materia('madeira', 1): 1}, {M.materia('metal', 1): 3, M.materia('madeira', 1): 2})
    F, it = obra(1, 0, pm); ok['forja_martelo'] = it['tipo'] == 'ferramenta' and it['forma'] == 'martelo' and it['nome'] == 'martelo de forja Incomum' and it['cat'] == 1
    F, it2 = obra(1, 0, pt); ok['forja_tenaz'] = it2['forma'] == 'tenaz' and it2['nome'] == 'tenaz Incomum'
    for x in (it, it2): estado.aplica(E, 'mestre', [['item', x['id'], 'some']], texto='tira')
    ok['recusa_forma'] = bool(recusa(lambda: oficio.molde('ferramenta', 1, oficio='alquimia')))
    pv = espada(2); nv = entrega(E, pv); Rv = oficio.forjar(E, 'eu', pv, blocos=0, nucleo=nv)                                              # os efeitos que os dados dão: um 20 que abre
    estado.aplica(E, 'mestre', [['obra', Rv['obra'], 'blocos', 'poe', O.blocos(2)]], texto='os blocos da prova')
    with com_dados([20, 9], [12], [9], [8]): Fv = oficio.remata(E, Rv['obra'])
    itv = L().get(Fv['item']) if Fv['item'] else None; vinte = itv.get('efeitos_livres', 0) if itv else None
    ok['vinte'] = vinte is not None and vinte >= 1
    # (a parte 2, fase 1b) A PEÇA DE LUTA ESCOLHE PELO CATÁLOGO DE LUTA (o contrato, FASE 1b: as armas e armaduras da 1a escolhem agora): o critico_19 de antes não se escolhe
    # (a resposta 2a: o que nasceu, nasceu, e as peças novas seguem a tabela do Crítico); o Gume entra; na armadura, o Devolve entra sem número (o % sai da categoria)
    F, arma = obra(2, 0); aid = F['item']; estado.aplica(E, 'mestre', [['item', aid, 'efeitos_livres', 'poe', 2]], texto='os efeitos de prova')
    r_arma = recusa(lambda: oficio.efeito(E, 'eu', aid, 'critico_19')) or ''; oficio.efeito(E, 'eu', aid, 'gume'); a = L()[aid]
    ok['efeito_arma'] = 'não é efeito de luta que se escolha' in r_arma and a.get('efeitos') == [{'chave': 'gume'}] and a.get('efeitos_livres') == 1
    arm = oficio.molde('armadura', 2, material='malha'); F, armadura = obra(2, 0, arm); vid = F['item']; estado.aplica(E, 'mestre', [['item', vid, 'efeitos_livres', 'poe', 1]], texto='os efeitos de prova')
    oficio.efeito(E, 'eu', vid, 'devolve'); ok['efeito_armadura'] = L()[vid].get('efeitos') == [{'chave': 'devolve'}] and not L()[vid].get('efeitos_livres')
    F, tz = obra(1, 0, pt); tid = F['item']; estado.aplica(E, 'mestre', [['item', tid, 'efeitos_livres', 'poe', 2]], texto='os efeitos de prova')
    r_pesa = recusa(lambda: oficio.efeito(E, 'eu', tid, 'pesa')); r_forte = recusa(lambda: oficio.efeito(E, 'eu', tid, 'lastro'))
    oficio.efeito(E, 'eu', tid, 'prumo'); r_dup = recusa(lambda: oficio.efeito(E, 'eu', tid, 'prumo'))
    oficio.efeito(E, 'eu', tid, 'afinada'); r_fim = recusa(lambda: oficio.efeito(E, 'eu', tid, 'fagulha'))
    t_ = L()[tid]; ok['efeito_ferramenta'] = bool(r_pesa and r_forte and r_dup and r_fim) and [e['chave'] for e in t_['efeitos']] == ['prumo', 'afinada'] and 'efeitos_livres' not in t_
    F, outra = obra(0, 0, pj0); oid2 = F['item']; estado.aplica(E, 'mestre', [['item', oid2, 'efeitos_livres', 'poe', 1], ['item', oid2, 'dono', 'poe', 'zeca']], texto='a peça muda de dono')
    ok['efeito_dono'] = bool(recusa(lambda: oficio.efeito(E, 'eu', oid2, 'afinada')))
    ok['estado'] = not estado.valida(E) and oficio.prata_do_mundo(E) == p0
    falhas = [k for k, v in ok.items() if not v]
    return [('O MARTELO DE FORJA, A TENAZ E OS EFEITOS (a Lei do Valor; o dado posto à mão; da fase 1b, a arma e a armadura escolhem pelo catálogo de luta)',
             f"{sum(ok.values())} de {len(ok)} conferências certas" + (f"; falham: {', '.join(falhas)}" if falhas else '') + f" · (martelo, tenaz, categoria) sem / jogo Comum / martelo Raro / couro na forja / no couro / de outro / quebrado / afinado = {(sem, com_jogo, com_martelo, couro_na_forja, couro_no_couro, de_outro, quebrado, afinado)}",
             not falhas)]


# ---------- A PARTE 2, FASE 1a: A FAIXA DA FORJA E AS FERRAMENTAS (o contrato: projeto/etapa_efeitos/DESENHO.md, seções 5 e 10; as metas B2 e FJ1 a FJ10) ----------
# As contas exatas saem do oficio.dist_efeitos (o mesmo dado do dist_valor, agrupado); as medidas com o dado de verdade, do remate de verdade. O dado posto à mão só onde se diz.
REF = (('Ferord, matéria Comum', 68, 1, 1, 0), ('Ferord, a tenaz (matéria Incomum)', 88, 2, 1, 1), ('um Mestre, matéria Rara', 120, 2, 2, 2), ('o Mestre do mundo, núcleo Épico', 152, 3, 2, 3),
       ('o Lendário de build, núcleo Lendário', 268, 5, 5, 5))         # (quem, a soma, o teto, a maior ferramenta, a categoria da obra): os cinco ferreiros do contrato da faixa (5.6, 5.8). O Dia 310: as somas são
                                                                       # as da obra de quatro partes, com a mesma chance da categoria da obra que cada um deles tinha (a Rara do Mestre 60%, a Lendária do Lendário 20%)
INICIANTE = ('um Iniciante sem nada, matéria Comum (a porta)', 49, 0, -1, 0)
ABAIXO = (('o Mestre do mundo, matéria Comum', 99, 1, 2, 0, 3), ('o Lendário, matéria Comum', 168, 1, 5, 0, 4), ('o Lendário, matéria Rara sem núcleo', 208, 2, 5, 2, 4))     # (..., o índice em REF da obra da mão dele)
# AS CONTAS DA OBRA DE QUATRO PARTES, tiradas da calculadora do contrato (fora do motor, escrita antes dele): % por obra; cheios por 100 obras. A folga: o arredondamento e o corte do dado
# (a calculadora corta a cadeia de 20 em 3 voltas; o motor, em 4). {(soma, teto, ferramenta): {categoria: (chance, (0, 1, 2, 3, 4, 5 ou mais efeitos), cheios)}}
TABELA_FJ = {(68, 1, 1): {0: (72.4, (16.0, 22.5, 34.0, 0, 0, 0), 28.4), 1: (27.3, (12.8, 6.0, 4.7, 1.8, 1.0, 1.0), 0.9)},
             (88, 2, 1): {0: (18.7, (1.1, 2.5, 15.1, 0, 0, 0), 14.7), 1: (76.6, (41.2, 20.2, 6.6, 4.1, 4.5, 0), 2.2), 2: (4.6, (0.1, 1.9, 1.0, 0.5, 0.9, 0.3), 0.6)}}
OUTROS_FJ = ((49, 0, -1, 0.649, 50.8, 'das peças'), (120, 2, 2, 1.319, 56.3, 'por obra'), (152, 3, 2, 1.420, 70.4, 'por obra'), (268, 5, 5, 1.543, 70.0, 'por obra'), (208, 2, 5, 2.091, 99.95, 'por obra'), (168, 1, 5, 2.090, 99.95, 'por obra'))
FOLGA_FJ = 0.1              # pontos de %


# A REGRA DA OBRA, ESCRITA AQUI DE OUTRO JEITO (dos quatro dados à peça, sem as tabelas nem as funções do motor): a régua da meta B2. Mudou a regra, muda aqui também, à mão.
_CD_, _CAP_, _REGUA_, _PRUMO_ = (80, 120, 160, 204, 260, 324, 390), (2, 4, 4, 5, 5, 6), ((3, 4), (8, 3), (13, 2), (25, 1)), (0, 1, 3, 5, 7, 9)


def _regra(total, uns, abre20, vintes, faiscas, teto, fc=-1, prumo=0, lastro=False, fagulha=False, tempera=0, molde_cat=None):
    """(a cópia independente) a obra de quatro partes: o total, quantos dados abriram em 1 e em 20, os 20 (o do acaso já em dobro), os 19 do processo e da técnica. Devolve (categoria ou None, efeitos, cheios)"""
    alcancou = [c for c in range(teto + 1) if total >= _CD_[c]]
    if uns > 2: return (0, 0, 0) if fc > 2 else (None, 0, 0)
    if not alcancou: return (0, 0, 0) if fc > 2 or (fc == 2 and _CD_[0] - total <= 8) else (None, 0, 0)
    cat = alcancou[-1]; topo = cat == teto; falta = _CD_[cat + 1] - total; perto = falta - _PRUMO_[prumo]
    faixa = ([n for ate, n in _REGUA_ if perto <= ate] or [0])[0]
    if topo: faixa = 2 if falta <= 0 else min(2, faixa)
    if lastro and faixa == 0: faixa = 1
    n = faixa + vintes + (faiscas if fagulha else 0) + (1 if fc > 3 and not topo and falta < 10 else 0)
    if uns == 1 and n: n -= 1
    passou = 0
    if uns == 2 and abre20 < 2: cat = max(0, cat - 1)
    if abre20 > 1 and uns < 2: cat, passou = (cat, 1) if topo else (cat + 1, 0)
    livres = min(n, _CAP_[cat]) + passou
    return cat, livres + (1 if molde_cat is not None and cat >= molde_cat else 0), min(livres, max(0, n - _CAP_[cat]) + tempera)


def _le(dados):
    """(a cópia) o que se lê de quatro dados rolados [(parte, cadeia)]: a soma, os que abrem em 1 e em 20, os 20 (o do acaso em dobro), os 19 do processo e da técnica; a paciência só soma"""
    s = uns = abre = vintes = faiscas = 0
    for parte, cadeia in dados:
        s += sum(cadeia)
        if parte == 'paciencia': continue
        uns += cadeia[0] == 1; abre += cadeia[0] == 20; vintes += cadeia.count(20) * (2 if parte == 'acaso' else 1); faiscas += cadeia[0] == 19 and parte in ('processo', 'tecnica')
    return s, uns, abre, vintes, faiscas


def _dados_a_mao(quarto='acaso', capricho=None):
    """(a cópia) os quatro dados, face a face: cada dado é a lista das cadeias possíveis (a de 20 cortada na quinta) com a chance de cada uma; o capricho, todos os pares, fica o de maior soma"""
    if (quarto, capricho) in _dados_a_mao.__dict__.setdefault('c', {}): return _dados_a_mao.c[(quarto, capricho)]
    cadeias = [([20] * k + [f], 20.0 ** -(k + 1)) for k in range(4) for f in range(1, 20)] + [([20] * 4 + [f], 20.0 ** -5) for f in range(1, 21)]
    junto = {(0, 0, 0, 0, 0): 1.0}
    for parte in ('materia', 'processo', 'tecnica', quarto):
        um = {}
        for c, p in ([([f], 0.05) for f in range(1, 21)] if parte == 'paciencia' else cadeias): k = _le([(parte, c)]); um[k] = um.get(k, 0) + p
        if parte == capricho:                                              # os pares: ganha a maior soma (no empate, a primeira)
            dois = {}
            for ka, pa in um.items():
                for kb, pb in um.items(): k = ka if ka[0] >= kb[0] else kb; dois[k] = dois.get(k, 0) + pa * pb
            um = dois
        novo = {}
        for ka, pa in junto.items():
            for kb, pb in um.items(): k = (ka[0] + kb[0], min(3, ka[1] + kb[1]), min(2, ka[2] + kb[2]), min(20, ka[3] + kb[3]), ka[4] + kb[4]); novo[k] = novo.get(k, 0) + pa * pb
        junto = novo
    _dados_a_mao.c[(quarto, capricho)] = junto
    return junto


def _dist_a_mao(soma, teto, fc=-1, quarto='acaso', capricho=None, **kw):
    """(a cópia) {(categoria, efeitos, cheios): chance}, somando as faces uma a uma"""
    d = {}
    for (s, uns, abre, v, fa), p in _dados_a_mao(quarto, capricho).items(): k = _regra(s + soma, uns, abre, v, fa, teto, fc, **kw); d[k] = d.get(k, 0) + p
    return d


def _marg(d):
    m = {}
    for k, q in d.items(): m[k[0]] = m.get(k[0], 0) + q
    return m


def _dif(a, b): return max(abs(a.get(c, 0) - b.get(c, 0)) for c in set(a) | set(b))


def _b2(n):
    """B2 A CONTA EXATA É A REGRA (o Dia 310 trocou a regra: antes, a meta era a categoria não mudar com a faixa). O motor (o dist_valor, o dist_efeitos) contra a regra da obra escrita aqui de
    outro jeito (_regra, dos dados à peça, somando as faces), por soma, teto, ferramenta, quarto e capricho, sem e com os efeitos de ferramenta; e contra dados de verdade rolados pelo teste.d20x"""
    pior = piorv = 0.0; casos = 0; ligados = [dict()] + [dict(prumo=p) for p in range(1, 6)] + [dict(lastro=True), dict(fagulha=True)] + [dict(tempera=t) for t in (1, 2, 3)] + [dict(prumo=5, lastro=True, fagulha=True, tempera=3, molde_cat=0), dict(molde_cat=2)]
    for teto in range(6):
        for soma in range(20, 341, 13):
            q, cap = ESCOLHAS[casos % len(ESCOLHAS)]; fc = casos % 7 - 1; kw = ligados[(casos // 7) % len(ligados)]; casos += 1
            h = _dist_a_mao(soma, teto, fc, q, cap, **kw); pior = max(pior, _dif(oficio.dist_efeitos(soma, teto, fc, quarto=q, capricho=cap, **kw), h))
            piorv = max(piorv, _dif(oficio.dist_valor(soma, teto, fc, q, cap), _marg(h)))
    m = max(6000, 60 * n); fora = []; prova = 0
    for soma, teto, fc, q, cap, kw in ((88, 2, 1, 'acaso', None, {}), (152, 3, 2, 'acaso', 'tecnica', dict(fagulha=True)), (60, 1, -1, 'paciencia', None, {}), (240, 5, 4, 'paciencia', 'materia', dict(prumo=2, tempera=1))):
        viu = {}; d = oficio.dist_efeitos(soma, teto, fc, quarto=q, capricho=cap, **kw)
        for _ in range(m):
            dados = []
            for parte in ('materia', 'processo', 'tecnica', q):
                um = lambda: [teste.secrets.randbelow(20) + 1] if parte == 'paciencia' else teste.d20x()
                a = um(); b = um() if parte == cap else None; dados.append((parte, b if b and sum(b) > sum(a) else a))
            s, uns, abre, v, fa = _le(dados); k = _regra(s + soma, uns, abre, v, fa, teto, fc, **kw); viu[k] = viu.get(k, 0) + 1
        for k in set(viu) | {k for k, p in d.items() if p >= 0.01}:
            prova += 1; p = d.get(k, 0)
            if abs(viu.get(k, 0) / m - p) > 5 * math.sqrt(max(p * (1 - p), 1 / m) / m): fora.append((soma, q, cap, k, viu.get(k, 0) / m, p))
    return [('B2 A CONTA EXATA É A REGRA: a chance de cada categoria e de cada número de efeitos pelo motor contra a regra da obra de quatro partes escrita à parte, somando as faces dos quatro dados (soma de 20 a 340, teto 0 a 5, sem ferramenta e com cada uma, o acaso, a paciência, o capricho em cada parte, e os efeitos de ferramenta): diferença até 1e−12, sem exceção; e contra os dados de verdade, a 5 desvios',
             f"{casos} casos: a maior diferença {piorv:.1e} na categoria e {pior:.1e} nos efeitos; 4 obras roladas {m} vezes com o teste.d20x: {prova} saídas conferidas, {len(fora)} fora" + (f' ({fora[:2]})' if fora else ''), piorv <= 1e-12 and pior <= 1e-12 and not fora)]


def _resumo(s, t, fc, **kw): return oficio.resumo_efeitos(oficio.dist_efeitos(s, t, fc, detalhe=True, **kw))


def _fj1(n):
    """FJ1 A FAIXA, PELA CONTA EXATA: os cinco ferreiros na obra da mão, o Iniciante, e o Mestre e o Lendário abaixo da mão; e as contas da calculadora do contrato, célula por célula"""
    out = []; R = {nome: _resumo(s, t, fc) for nome, s, t, fc, oc in REF + (INICIANTE,)}
    mao = [R[x[0]] for x in REF]; ini = R[INICIANTE[0]]; ten = R[REF[1][0]]
    inc34 = sum(q for e, q in ten['cat'][1]['ef'].items() if e in (3, 4))
    ok = (all(0.55 <= r['com'] <= 0.75 and 0.8 <= r['efeitos'] <= 1.7 and 0.08 <= r['colada'] <= 0.25 for r in mao) and 0.30 <= ini['com'] <= 0.50 and ini['efeitos'] < min(r['efeitos'] for r in mao) and ini['colada'] == 0 and 0.04 <= inc34 <= 0.12)
    txt = ' · '.join(f"{x[0]} (os quatro dados + {x[1]}): {R[x[0]]['efeitos']:.2f} efeito por obra, obra com efeito {R[x[0]]['com']:.1%}, colada {R[x[0]]['colada']:.1%}" for x in REF + (INICIANTE,))
    out.append(('FJ1 A FAIXA, PELA CONTA EXATA: na obra da mão, Treinado ou melhor, a obra com efeito de 55 a 75% e de 0,8 a 1,7 efeito por obra, e a colada de 8 a 25%; o Iniciante sem nada, menos que todos eles, de 30 a 50% (antes, 10 a 30%: com quatro dados, a Comum dele passa mais folgada) e colada 0; na tenaz de Ferord, a Incomum de 3 ou 4 efeitos de 4 a 12% (antes, 2 a 6%: o 20 do acaso vale dois)',
                txt + f"; na tenaz de Ferord, a Incomum de 3 ou 4 efeitos em {inc34:.1%} das obras", ok))
    razoes = []
    for nome, s, t, fc, oc, i in ABAIXO:
        r = _resumo(s, t, fc); razoes.append((nome, s, r['efeitos'], r['efeitos'] / R[REF[i][0]]['efeitos'], REF[i][0]))
    out.append(('FJ1 ABAIXO DA MÃO NÃO É MINA: o Mestre e o Lendário com matéria abaixo da mão tiram no máximo 1,4 vez os efeitos por obra da obra da mão deles (antes, 1,2: a obra folgada leva os 2 da faixa do teto e o que os dados dão, e com o 20 do acaso valendo dois isso soma 2,1; a prata disso se mede na FJ8 e no provas_mercado)',
                ' · '.join(f"{nome} (+{s}): {ef:.2f} por obra, {rz:.2f} vez a de {mao_}" for nome, s, ef, rz, mao_ in razoes), all(rz <= 1.4 for *_, rz, _m in razoes)))
    pior = 0.0; ruins = []                                                 # as contas da calculadora do contrato, célula por célula
    for (s, t, fc), tab in TABELA_FJ.items():
        r = _resumo(s, t, fc)
        for k, (ch, efs, cheios) in tab.items():
            c = r['cat'].get(k, dict(chance=0, ef={}, cheios=0)); mine = [c['ef'].get(e, 0) * 100 for e in range(5)] + [sum(q for e, q in c['ef'].items() if e >= 5) * 100]
            for nome_, a, b in [('chance', c['chance'] * 100, ch), ('cheios', c['cheios'] * 100, cheios)] + [(f'{e} ef', mine[e], efs[e]) for e in range(6)]:
                d = abs(a - b); pior = max(pior, d)
                if d > FOLGA_FJ + 1e-9: ruins.append(f"+{s} {oficio.FEM[k]} {nome_}: {a:.2f} (a calculadora diz {b})")
    for s, t, fc, efo, com, como in OUTROS_FJ:
        r = _resumo(s, t, fc); c = r['com_peca'] if como == 'das peças' else r['com']
        if abs(r['efeitos'] - efo) > 0.006: ruins.append(f"+{s}: {r['efeitos']:.3f} efeito por obra (a calculadora diz {efo})")
        if abs(c * 100 - com) > 0.6: ruins.append(f"+{s}: {c:.1%} com efeito {como} (a calculadora diz {com}%)")
    out.append(('FJ1 AS CONTAS DA CALCULADORA DO CONTRATO BATEM: as duas tabelas de Ferord (matéria Comum e a tenaz), célula por célula, e os outros perfis (efeitos por obra, obra com efeito)',
                f"{sum(len(tab) * 8 for tab in TABELA_FJ.values()) + 2 * len(OUTROS_FJ)} conferências; a maior diferença numa célula {pior:.2f} ponto (folga {FOLGA_FJ})" + (f"; FORA: {'; '.join(ruins[:4])}" if ruins else ''), not ruins))
    return out


# NO FIO: 70 nos dados, com um 20 na matéria (com os 88 de Ferord na Incomum, 158: faltam 2 para a Rara; 4 da faixa e 1 do 20: 4 efeitos e 1 cheio)
FIO = ([20, 7], [14], [15], [14])


def ferord(semente=1, prata=300):
    """FERORD HOJE (o Dia 310): Treinado na forja, os atributos dele, forja de vila, preparo +6 até o Incomum (a receita, o fogo e a bigorna), o martelo de forja Incomum e o jogo Comum
    afinado: os quatro dados + 68 na matéria Comum, + 88 na Incomum"""
    f = PERFIS['Ferord']; E = doze(oficina_de_prova(semente, nivel=1, mao=4, prata=prata, **TRES), f['at'])
    estado.aplica(E, 'gera', [['item', 'nasce', item('ferramenta', 1, forma='martelo', dono='eu')], ['item', 'nasce', item('ferramenta', 0, oficio='forja', dono='eu', efeitos=[{'chave': 'afinada'}])]], onde='vila', texto='as ferramentas de Ferord')
    return E


@contextlib.contextmanager
def com_dados(*faces):
    """SÓ NA PROVA: o dado de verdade é rolado e anotado, mas as faces são postas à mão (as listas da cadeia de cada d20: [20, 6] é um 20 que rolou de novo e deu 6). Na obra de quatro partes,
    na ordem delas (matéria, processo, técnica, o quarto; a que faltar, [10]); no teste de passar, as duas primeiras"""
    real, partes_ = teste.rola, teste.rola_partes; quatro = [list(faces[i]) if i < len(faces) else [10] for i in range(4)]
    def rola(E_, o_que, atributo, contra, mais=0, quem=None, oculto=False, dom=0, rotulo=None, **kw):
        r = real(E_, o_que, atributo, contra, mais=mais, quem=quem, oculto=oculto, dom=dom, **kw); r['dados'] = quatro[:2]; r.pop('d4', None)      # (o peso) as faces postas à mão: sem os d4
        r['total'] = sum(map(sum, quatro[:2])) + r['bonus'] + r['pena'] + mais + dom; r['passou'] = r['total'] >= contra
        if dom: r['fez'] = r['total'] >= contra and r['total'] - dom < contra
        return r
    def rola_partes(*a, **kw):
        r = partes_(*a, **kw); dom = r.get('dom', 0); r['dados'] = [list(d) for d in quatro]
        for x, d in zip(r['partes'], quatro): x['dado'] = list(d); x['soma'] = sum(d) + x['mais']; x.pop('outro', None)
        r['total'] = sum(x['soma'] for x in r['partes']) + dom; r['passou'] = r['total'] >= r['contra']
        if dom: r['fez'] = r['passou'] and r['total'] - dom < r['contra']
        return r
    teste.rola, teste.rola_partes = rola, rola_partes
    try: yield
    finally: teste.rola, teste.rola_partes = real, partes_


def obra_de(E, peca, *faces, quem='eu', molde=None, **escolha):
    """a obra inteira, sem viver os dias: a matéria entregue, a obra aberta (molde=, se houver; quarto=, capricho=), os blocos postos, e o remate (com as faces postas, se vêm)"""
    ef = [['pessoa', quem, 'carga.' + k, 'soma', q] for k, q in oficio.materia_da_obra(E, quem, peca).items()]
    estado.aplica(E, 'gera', ef, onde=E['gente'][quem]['lugar'], texto='a matéria de prova')
    R = oficio.forjar(E, quem, peca, blocos=0, molde=molde, **escolha)
    estado.aplica(E, 'mestre', [['obra', R['obra'], 'blocos', 'poe', O.blocos_da_obra(peca['cat'], escolha.get('quarto') or 'acaso', escolha.get('capricho'))]], texto='os blocos da prova')
    if not faces: return oficio.remata(E, R['obra'])
    with com_dados(*faces): return oficio.remata(E, R['obra'])


def tira(E, iid): estado.aplica(E, 'mestre', [['item', iid, 'some']], texto='a peça sai da prova')
def tenaz(cat=1): return oficio.molde('ferramenta', cat, oficio='tenaz')
def _com_efeito(it): return bool(it and ((it.get('efeitos_livres') or 0) + len(it.get('efeitos') or [])))


def _fj2(n):
    """FJ2 O DADO DE VERDADE: 400 obras da tenaz de Ferord com o teste.rola, obra por obra (a peça nova sai da prova a cada obra, para não mudar a soma). A obra TREINA quem forja (o
    Dia 310: cada parte, o menor dos dois atributos dela), e em 400 obras a soma dele sobe: o que se espera é a média da conta exata que a mesa mostrava ANTES de cada obra"""
    E = ferord(prata=100); m = max(400, n); vistos = 0; esperado = 0.0; cats = {}; somas = []
    for i in range(m):
        c = oficio.valor(E, 'eu', 1); somas.append(c['soma']); esperado += oficio.efeitos_de(c)['com'] / m
        F = obra_de(E, tenaz()); it = E['itens']['itens'].get(F['item']) if F['item'] else None; vistos += _com_efeito(it); cats[F.get('sai')] = cats.get(F.get('sai'), 0) + 1
        if F['item']: tira(E, F['item'])
        E['_novos'].clear(); E['turno']['dados'].clear()
    saiu = ', '.join(('perde' if k is None else oficio.FEM[k]) + f' {v}' for k, v in sorted(cats.items(), key=lambda kv: -1 if kv[0] is None else kv[0]))
    return [('FJ2 O DADO DE VERDADE: a fração das obras da tenaz de Ferord que saem com efeito, em 400 obras com o teste.rola, bate com a conta exata a 4 desvios',
             f"medido {vistos / m:.1%} em {m} obras ({saiu}); a conta exata {esperado:.1%} (a média do que a mesa dizia antes de cada obra: a soma foi de {somas[0]:+d} a {somas[-1]:+d}, porque a obra treina "
             f"quem forja); o estado {'inteiro' if not estado.valida(E) else 'QUEBRADO'}", bate(vistos / m, esperado, m) and not estado.valida(E) and somas == sorted(somas))]


def _ef_faixa(t, teto, fc, **kw):
    x = oficio._resolve(t, 0, 0, teto, fc, kw.get('prumo', 0), kw.get('lastro', False))
    return x, oficio.conta_efeitos(x)


def _fj3(n):
    """FJ3 A MONOTONIA: todo total de toda faixa e teto, com e sem prumo e lastro (e a ferramenta Única): dentro da mesma categoria, mais soma nunca dá menos efeitos"""
    ruins = 0; casos = 0
    for teto in range(6):
        for k in range(teto + 1):
            for kw in (dict(), dict(prumo=1), dict(prumo=3), dict(prumo=5), dict(lastro=True), dict(prumo=2, lastro=True)):
                for fc in (-1, 4):
                    ant = -1; top = O.cd_de_cima(k) if k < teto else O.cd_de_cima(k) + 60
                    for t in range(O.VALOR_CD[k], top):
                        x, c = _ef_faixa(t, teto, fc, **kw); casos += 1
                        if x['cat'] != k: continue
                        if c['efeitos'] < ant: ruins += 1
                        ant = c['efeitos']
    return [('FJ3 A MONOTONIA: em todo total de toda faixa e teto, com e sem prumo e lastro (e com a ferramenta Única), mais soma nunca dá menos efeitos: zero inversões',
             f"{casos} totais: {ruins} inversões", ruins == 0 and casos >= 11000)]


def _fj4(n):
    """FJ4 O TETO: todo total na categoria do teto, em cada teto, com e sem prumo; o quase (a ferramenta Única) no teto"""
    passa2 = 0; acima = 0; acima_ruim = 0; quase_teto = 0; casos = 0
    for teto in range(6):
        for prumo in range(6):
            for t in range(O.VALOR_CD[teto], O.cd_de_cima(teto) + 80):
                for fc in (-1, 4, 5):
                    x = oficio._resolve(t, 0, 0, teto, fc, prumo); casos += 1
                    if x['k'] != teto: continue
                    passa2 += x['faixa'] > O.TETO_FAIXA
                    if t >= O.cd_de_cima(teto): acima += 1; acima_ruim += x['faixa'] != O.TETO_FAIXA
                    quase_teto += x['quase']
    return [('FJ4 O TETO: na categoria do teto a faixa nunca passa de 2, e o total acima da CD trancada dá sempre 2; o quase nunca age na categoria do teto',
             f"{casos} totais nos seis tetos (prumo 0 a 5, sem ferramenta, a Única e a Lendária): a faixa passou de 2 em {passa2}; acima da CD trancada, {acima} totais, {acima_ruim} fora do 2; o quase no teto: {quase_teto}",
             passa2 == 0 and acima > 0 and acima_ruim == 0 and quase_teto == 0)]


def _fj5(n):
    """FJ5 O TETO DE EFEITOS E O CHEIO: a conta (toda saída possível) e as peças nascidas e escolhidas"""
    ruins = []; casos = 0
    for teto in range(6):                                                  # (a) a conta, em toda saída: os totais, os que abrem (em 1, em 20), os 20, as fagulhas, a têmpera, o molde
        for t in range(40, 460, 4):
            for faces in ((0, 0), (1, 0), (0, 2), (2, 0), (3, 0), (2, 2)):
                x = oficio._resolve(t, faces[0], faces[1], teto, 5)
                for n20 in range(4):
                    for n19 in range(3):
                        for tp in range(4):
                            for molde, mnum in ((False, False), (True, False), (True, True)):       # o molde de número leva o primeiro cheio (o cheio cabe nele: 5.4, passo 7)
                                c = oficio.conta_efeitos(x, n20, n19, True, tp, molde, mnum); casos += 1
                                if x['cat'] is None: continue
                                fora = c['teto'] - O.efeitos_max(x['cat'])
                                if c['efeitos'] > c['teto'] or fora != x['mais_efeito'] + c['molde'] or fora > 2 or c['cheios'] > c['livres'] + (1 if c['molde'] and mnum else 0) or c['cheios'] > c['sobra'] + tp: ruins.append((teto, t, faces, n20, n19, tp, molde, mnum))
    E = ferord(prata=100); nascidas = []
    for faces, peca in ((([9], [18], [12], [12]), tenaz()), (FIO, tenaz()), (([20, 4], [19], [15], [16]), tenaz()), (([1], [18], [15], [14]), tenaz()), (([20, 20, 5], [20, 3], [10], [10]), tenaz()),
                        (([5], [3], [4], [6]), tenaz()), (FIO, oficio.molde('arma', 1, familia='espada')), (([17], [16], [10], [8]), oficio.molde('ferramenta', 0, oficio='forja'))):
        F = obra_de(E, peca, *faces)
        if F['item']: nascidas.append(F['item'])
    L = lambda: E['itens']['itens']
    for i in nascidas:                                                     # (b) as peças nascidas, antes e depois de escolher (auto, na ferramenta)
        if oficio.escolhe_agora(L()[i]) and L()[i].get('efeitos_livres'): oficio.efeito(E, 'eu', i, 'auto')
    M = _ferreiro(nivel=4, afinidade=100, mao=8, prep=5, ferramentas=())    # o molde e a obra-prima no teto: o melhor, com o martelo Lendário de molde e a tenaz Única de prumo
    estado.aplica(M, 'gera', [['item', 'nasce', item('ferramenta', 5, forma='martelo', dono='eu', efeitos=[{'chave': 'molde'}, {'chave': 'tempera'}])],
                              ['item', 'nasce', item('ferramenta', 4, forma='tenaz', dono='eu', efeitos=[{'chave': 'prumo'}])]], onde='vila', texto='as ferramentas Lendárias de prova')
    F1 = obra_de(M, tenaz(1), [20, 20, 2], [20, 1], [10], [10], molde='prumo')          # o molde de prumo numa tenaz que sai Rara (o teto), com a obra-prima no teto: 2 fora do teto
    F2 = obra_de(M, tenaz(1), [1], [1], [1], [12], molde='prumo')          # os três 1: a ferramenta Épica ou maior segura (Comum, tosca, sem efeito): o molde se perde
    pecas = [L()[i] for i in nascidas] + [M['itens']['itens'][F['item']] for F in (F1, F2) if F['item']]
    for it in pecas:
        n_ = len(it.get('efeitos') or []) + (it.get('efeitos_livres') or 0); fora = it.get('teto_efeitos', O.efeitos_max(it['cat'])) - O.efeitos_max(it['cat'])
        if n_ > it.get('teto_efeitos', O.efeitos_max(it['cat'])) or fora > 2 or (it.get('cheios_livres') or 0) > (it.get('efeitos_livres') or 0): ruins.append(it['nome'])
        for e in it.get('efeitos') or []:
            if e.get('cheio') and not O.de_numero(e['chave']): ruins.append(f"{it['nome']}: cheio em {e['chave']}")
    m1 = M['itens']['itens'][F1['item']]; m2 = M['itens']['itens'][F2['item']] if F2['item'] else None
    molde_ok = (m1['cat'] == 2 and m1.get('teto_efeitos') == O.efeitos_max(2) + 2 and {'chave': 'prumo', 'cheio': True} in m1['efeitos'] and O.valor_ferramenta('prumo', 2, True) == O.valor_ferramenta('prumo', 3)
                and m2 is not None and not m2.get('efeitos') and not m2.get('efeitos_livres'))
    estado.aplica(E, 'gera', [['item', 'nasce', item('ferramenta', 1, forma='tenaz', dono='eu', efeitos_livres=4, cheios_livres=1, teto_efeitos=4)],        # a tenaz no fio que ainda tem os seus por escolher
                              ['item', 'nasce', item('ferramenta', 1, forma='tenaz', dono='eu', efeitos_livres=1, teto_efeitos=4)]], onde='vila', texto='duas tenazes com efeitos por escolher')   # e uma sem cheio
    il = f"i{E['itens']['seq'] - 1:04d}"; ic = f"i{E['itens']['seq']:04d}"
    estado.aplica(M, 'gera', [['item', 'nasce', item('ferramenta', 5, forma='tenaz', dono='eu', efeitos=[{'chave': 'molde'}])]], onde='vila', texto='a tenaz Lendária de molde'); im = f"i{M['itens']['seq']:04d}"
    junta = [recusa(lambda: estado.aplica(E, 'mestre', [['item', nascidas[1], 'efeito', 'junta', {'chave': 'sinete'}]], texto='a mais')),                   # passa do teto (a tenaz cheia)
             recusa(lambda: estado.aplica(E, 'mestre', [['item', nascidas[0], 'efeito', 'junta', {'chave': 'lastro'}]], texto='a porta')),                  # forte na Incomum
             recusa(lambda: estado.aplica(E, 'mestre', [['item', nascidas[0], 'efeito', 'junta', {'chave': 'fagulha', 'cheio': True}]], texto='o cheio')),  # cheio sem número
             recusa(lambda: estado.aplica(E, 'mestre', [['item', il, 'efeito', 'junta', {'chave': 'sinete'}]], texto='a mais, com os por escolher')),       # o teto conta os por escolher (o evento inteiro)
             recusa(lambda: estado.aplica(E, 'mestre', [['item', ic, 'efeito', 'junta', {'chave': 'prumo', 'cheio': True}]], texto='o cheio do nada')),     # cheio sem cheio por escolher
             recusa(lambda: estado.aplica(M, 'mestre', [['item', im, 'efeito', 'junta', {'chave': 'degrau'}]], texto='dois apelões'))]                       # um apelão de regra por peça
    escolha_ok = estado.aplica(E, 'forjar', [['item', il, 'efeito', 'junta', {'chave': 'prumo', 'cheio': True}], ['item', il, 'cheios_livres', 'poe', 0], ['item', il, 'efeitos_livres', 'soma', -1]], texto='a escolha (junta, cheio, por escolher) passa') is not None
    ok = not ruins and molde_ok and all(junta) and escolha_ok and not estado.valida(E) and not estado.valida(M)
    return [('FJ5 O TETO DE EFEITOS E O CHEIO: nenhuma peça passa do teto_efeitos; o cheio só em efeito de número, com o número da categoria de cima; fora do teto, só a obra-prima e um molde',
             f"{casos} saídas da conta e {len(pecas)} peças nascidas e escolhidas: {len(ruins)} fora da regra; o molde de prumo na Rara com a obra-prima no teto: teto {m1.get('teto_efeitos')} (o da Rara, {O.efeitos_max(2)}, mais 2), "
             f"o prumo cheio vale {O.valor_ferramenta('prumo', 2, True)} (o da Épica); os três 1 com a ferramenta que segura: a peça sai sem efeito e o molde se perde: {'sim' if m2 is not None and not m2.get('efeitos') else 'NÃO'}; "
             f"o gravador recusa o efeito acima do teto (e o que passaria dele contando os por escolher), a porta errada, o cheio sem número, o cheio sem cheio por escolher e o segundo apelão de regra: {sum(bool(x) for x in junta)} de {len(junta)}; "
             f"a escolha (o efeito, o cheio e o por escolher no mesmo evento) passa: {'sim' if escolha_ok else 'NÃO'}", ok)]


def _fj6(n):
    """FJ6 A ESCOLHA: o comando, a loja e o sozinho"""
    ok = {}; E = ferord(prata=100); L = lambda: E['itens']['itens']
    F = obra_de(E, tenaz(), *FIO); i = F['item']                           # a tenaz no fio (158: faltam 2, 4 da faixa, e o 20): 4 efeitos por escolher e 1 cheio
    ev0 = E['relogio']['eventos']
    ok['porta'] = bool(recusa(lambda: oficio.efeito(E, 'eu', i, 'lastro'))) and bool(recusa(lambda: oficio.efeito(E, 'eu', i, 'molde')))
    ok['pesa'] = bool(recusa(lambda: oficio.efeito(E, 'eu', i, 'pesa')))
    oficio.efeito(E, 'eu', i, 'prumo', cheio=True); um = E['relogio']['eventos'] - ev0
    ok['repete'] = bool(recusa(lambda: oficio.efeito(E, 'eu', i, 'prumo')))
    at = dict(E['gente']['eu']['atributos']); estado.aplica(E, 'gera', [['pessoa', 'nasce', 'zeca', dict(nome='Zeca', nivel=1, atributos=at, lugar='vila')]], onde='vila', texto='outro ferreiro')
    ok['dono'] = bool(recusa(lambda: oficio.efeito(E, 'zeca', i, 'afinada')))
    ev1 = E['relogio']['eventos']; oficio.efeito(E, 'eu', i, 'afinada'); oficio.efeito(E, 'eu', i, 'fagulha'); dois = 1 + E['relogio']['eventos'] - ev1
    hist = [h for h in L()[i]['historia'] if 'deu à peça o efeito' in h]
    ok['evento'] = um == 1 and dois == 3 and len(hist) == 3 and L()[i]['efeitos'][0] == {'chave': 'prumo', 'cheio': True}
    F2 = obra_de(E, oficio.molde('arma', 1, familia='espada'), *FIO); r2 = recusa(lambda: oficio.efeito(E, 'eu', F2['item'], 'prumo')) or ''      # (fase 1b) a arma escolhe do catálogo de luta: o de ferramenta não cabe, o Gume sim
    oficio.efeito(E, 'eu', F2['item'], 'gume', cheio=bool(L()[F2['item']].get('cheios_livres'))); ok['arma'] = 'não é efeito de luta que se escolha' in r2 and L()[F2['item']]['efeitos'][0]['chave'] == 'gume'
    # a loja escolhe ao comprar (a receita do lugar: o jeito da loja, pela semente) e o mundo escolhe sozinho (o ferreiro que não é o jogador, pelo jeito dele): mesma semente, mesma escolha
    def lote(sem):
        W = ferord(sem, prata=100); i1 = obra_de(W, tenaz(), *FIO)['item']; estado.aplica(W, 'mestre', [['item', i1, 'dono', 'poe', None], ['item', i1, 'onde', 'poe', 'vila']], texto='a peça vai à loja')
        jl, fl = oficio.escolhe_sozinho(W, i1, quem='vila')
        at_ = dict(W['gente']['eu']['atributos']); estado.aplica(W, 'gera', [['pessoa', 'nasce', 'bento', dict(nome='Bento', nivel=1, atributos=at_, lugar='vila', maestria={'forja': 4})]], onde='vila', texto='o ferreiro do mundo')
        estado.aplica(W, 'gera', [['item', 'nasce', item('ferramenta', 1, forma='martelo', dono='bento')], ['item', 'nasce', item('ferramenta', 0, oficio='forja', dono='bento', efeitos=[{'chave': 'afinada'}])], ['pessoa', 'bento', 'marca.prep_receita', 'poe', 1]], onde='vila', texto='as ferramentas dele')
        Fb = obra_de(W, tenaz(), *FIO, quem='bento'); ib = Fb['item']
        return (jl, [e['chave'] for e in W['itens']['itens'][i1]['efeitos']], oficio.jeito(W, 'bento'), [e['chave'] for e in W['itens']['itens'][ib]['efeitos']], W['itens']['itens'][ib].get('efeitos_livres', 0), estado.valida(W), Fb['texto'])
    A = lote(7); B = lote(7)
    ok['semente'] = A[:5] == B[:5] and len(A[1]) == 4 and len(A[3]) == 4 and A[4] == 0 and not A[5] and 'escolhe pelo jeito' in A[6]
    jeitos = {oficio.jeito(E, f'ferreiro{k}') for k in range(40)}; ok['jeitos'] = jeitos == set(O.JEITOS)
    # O CHEIO NÃO SE PERDE CALADO (num mundo novo, para a soma não mudar): o prumo escolhido sem `cheio`, quando o cheio não teria outro lugar, leva o cheio; a escolha que jogaria o
    # cheio fora é recusada (com `perde`, entra, e a peça diz que ele se perdeu); a receita que o jogaria fora para e pergunta
    W2 = ferord(prata=100); L2 = lambda: W2['itens']['itens']
    ic = obra_de(W2, tenaz(), *FIO)['item']; r1 = oficio.efeito(W2, 'eu', ic, 'prumo')
    sozinho = L2()[ic]['efeitos'] == [{'chave': 'prumo', 'cheio': True}] and 'o cheio foi junto' in r1 and not L2()[ic].get('cheios_livres'); tira(W2, ic)
    idd = obra_de(W2, tenaz(), *FIO)['item']
    for k in ('afinada', 'fagulha', 'sinete'): oficio.efeito(W2, 'eu', idd, k)
    rec = recusa(lambda: oficio.efeito(W2, 'eu', idd, 'recobro')) or ''; r2 = oficio.efeito(W2, 'eu', idd, 'recobro', perde=True)
    perde_ok = 'perde' in rec and 'se perde' in r2 and 'se perde' in L2()[idd]['historia'][-1] and not L2()[idd].get('cheios_livres') and not L2()[idd].get('efeitos_livres'); tira(W2, idd)
    oficio.receita(W2, 'eu', 'tenaz', 'afinada,fagulha,sinete,recobro'); Fr = obra_de(W2, tenaz(), *FIO); ir = Fr['item']
    para = 'a receita para antes de recobro' in Fr['texto'] and L2()[ir].get('efeitos_livres') == 1 and L2()[ir].get('cheios_livres') == 1
    oficio.receita(W2, 'eu', 'tenaz', 'nada'); tira(W2, ir)
    ok['cheio'] = sozinho and perde_ok and para and not estado.valida(W2)
    ok['estado'] = not estado.valida(E)
    falhas = [k for k, v in ok.items() if not v]
    return [('FJ6 A ESCOLHA: a porta pela força; sem repetir; só o dono; cada escolha um evento; a arma escolhe do catálogo de luta (fase 1b); a loja e o ferreiro do mundo escolhem sozinhos pelo jeito, e a mesma semente dá a mesma escolha; 40 ferreiros mostram os 4 jeitos; o cheio não se perde calado (o prumo o leva sozinho, a escolha que o jogaria fora pede `perde`, a receita para e pergunta)',
             f"{sum(ok.values())} de {len(ok)} conferências" + (f" (falham: {', '.join(falhas)})" if falhas else '') + f"; a loja (o jeito {A[0]}): {', '.join(A[1])}; o ferreiro do mundo (o jeito {A[2]}): {', '.join(A[3])}; os jeitos de 40 ferreiros: {', '.join(sorted(jeitos))}",
             not falhas)]


def _feitio(d): r = oficio.resumo_efeitos(d); return r['feitio']


def _fj7(n):
    """FJ7 AS FERRAMENTAS: a régua de feitio de cada efeito em cada categoria que ele abre (a média dos cinco ferreiros) e o que cada um faz; o mesmo efeito em duas; o prumo de várias fontes"""
    base = {x[0]: _feitio(oficio.dist_efeitos(x[1], x[2], x[3])) for x in REF}; linhas = []; ok_regua = True
    def ganho(kw=None, soma_mais=0, molde=False):
        g = [_feitio(oficio.dist_efeitos(s + soma_mais, t, fc, molde_cat=oc if molde else None, **(kw or {}))) - base[nome] for nome, s, t, fc, oc in REF]
        return sum(g) / len(g)
    medidas = [('afinada', 0, dict(), 1, False), ('fagulha', 0, dict(fagulha=True), 0, False)] + [('prumo', c, dict(prumo=O.valor_ferramenta('prumo', c)), 0, False) for c in range(1, 6)] \
              + [('lastro', 3, dict(lastro=True), 0, False)] + [('tempera', c, dict(tempera=O.valor_ferramenta('tempera', c)), 0, False) for c in range(3, 6)] + [('molde', 5, dict(), 0, True)]
    for k, cat, kw, mais, molde in medidas:
        g = ganho(kw, mais, molde); teto = O.FORCA_FEITIO[O.forca_da_cat(cat)]; ok_regua = ok_regua and g <= teto + 1e-9 and g >= 0
        linhas.append(f"{k} {oficio.FEM[cat]}{' ' + str(kw.get('prumo', kw.get('tempera', ''))) if kw.get('prumo') or kw.get('tempera') else ''} {g:+.2f} (teto {teto:.2f})")
    ok = {'regua': ok_regua}
    # o que cada um faz, no remate e nos atos (o dado posto à mão)
    E = _ferreiro(nivel=1, afinidade=50, mao=4, prep=None, ferramentas=()); L = lambda: E['itens']['itens']
    estado.aplica(E, 'gera', [['item', 'nasce', item('ferramenta', 2, forma='tenaz', dono='eu', efeitos=[{'chave': 'recobro'}, {'chave': 'poupa_ferro'}, {'chave': 'sinete'}, {'chave': 'remendo'}])],
                              ['item', 'nasce', item('ferramenta', 1, forma='martelo', dono='eu', efeitos=[{'chave': 'mao_de_medida'}])], ['pessoa', 'eu', 'moedas', 'soma', 500]], onde='vila', texto='as ferramentas de prova')
    esp = oficio.molde('arma', 0, familia='espada'); arco = oficio.molde('arma', 0, familia='arco')
    ok['poupa_ferro'] = (oficio.materia_da_obra(E, 'eu', esp) == {M.materia('metal', 0): 2} and oficio.materia_da_obra(E, 'eu', tenaz(0)) == oficio.materia_de(tenaz(0))
                         and oficio.materia_da_obra(E, 'eu', arco) == oficio.materia_de(arco))          # o arco (3 de madeira): o poupa-ferro poupa o ferro, não a madeira
    c0 = dict(E['gente']['eu'].get('carga') or {}); F = obra_de(E, oficio.molde('arma', 0, familia='machado'), [1], [1], [1])     # machado: 2 de metal e 1 de madeira; os três 1: perde
    volta = {k: v - c0.get(k, 0) for k, v in (E['gente']['eu'].get('carga') or {}).items() if v != c0.get(k, 0)}
    mt, md = M.materia('metal', 1), M.materia('madeira', 1)                 # a metade, para cima no total, a começar pela principal: a tenaz (1 e 1) devolve 1; o martelo de forja (2 e 1), 1 e 1; a espada (3), 2
    ok['recobro'] = (F['sai'] is None and volta == {M.materia('metal', 0): 1, M.materia('madeira', 0): 1} and 'o recobro devolve' in F['texto']
                     and oficio.recobro({mt: 1, md: 1}) == {mt: 1} and oficio.recobro({mt: 2, md: 1}) == {mt: 1, md: 1} and oficio.recobro({mt: 3}) == {mt: 2} and oficio.recobro({mt: 8}) == {mt: 4})
    F = obra_de(E, esp, [12], [11], [10], [9]); it = L()[F['item']]; ok['sinete'] = it.get('sinete') == 'eu' and 'Sinete: eu' in __import__('itens').janela(it)
    em_uso = [k for k, x in L().items() if x.get('dono') == 'eu' and x.get('uso') == 'arma']                 # o sinete na notícia de um feito: a arma em uso leva o nome de quem a forjou
    estado.aplica(E, 'mestre', [['item', k, 'uso', 'poe', None] for k in em_uso] + [['item', F['item'], 'uso', 'poe', 'arma']], texto='a espada do sinete em uso')
    ok['sinete'] = ok['sinete'] and f"que leva o sinete de {E['gente']['eu']['nome']}" in __import__('noticias').sinete(E, 'eu')
    estado.aplica(E, 'mestre', [['item', F['item'], 'dur', 'soma', -8]], texto='a peça gasta'); t0 = estado.agora(E); R = oficio.consertar(E, 'eu', F['item']); repousa(E)
    ok['remendo'] = R['feitos'] == 1 and R['pontos'] == 8 and oficio.conserto_bloco(E, 'eu') == O.REMENDO_BLOCO
    ok['mao_de_medida'] = oficio.ajuste_blocos(E, 'eu', 3) == 2 and oficio.ajuste_blocos(E, 'eu', 4) == 3
    R = oficio.ajustar(E, 'eu', F['item']); ok['mao_de_medida'] = ok['mao_de_medida'] and R['rolagem']['mais'] == oficio.conta(E, 'eu', 0, contra=O.ajuste_contra(0))['mais'] + O.MEDIDA_TESTE
    # o mesmo efeito em duas não soma (vale o maior); o prumo soma até 5; o jogo nos dois lugares vale uma vez
    G = _ferreiro(nivel=1, afinidade=50, mao=4)
    def fx_com(*fs):
        for i_ in [k for k, x in G['itens']['itens'].items() if x['tipo'] == 'ferramenta']: tira(G, i_)
        estado.aplica(G, 'gera', [['item', 'nasce', item('ferramenta', c, dono='eu', **({'forma': f} if f != 'jogo' else {'oficio': 'forja'}), efeitos=e)] for f, c, e in fs], onde='vila', texto='ferramentas'); return oficio.efeitos_em_uso(G, 'eu')
    a = fx_com(('martelo', 3, [{'chave': 'tempera'}, {'chave': 'lastro'}]), ('tenaz', 4, [{'chave': 'tempera'}, {'chave': 'lastro'}]))
    b = fx_com(('martelo', 5, [{'chave': 'prumo'}]), ('tenaz', 4, [{'chave': 'prumo'}]))
    c = fx_com(('jogo', 1, [{'chave': 'prumo', 'cheio': True}]),)
    d = fx_com(('martelo', 1, [{'chave': 'prumo'}]), ('tenaz', 2, [{'chave': 'prumo'}]))
    ok['mesmo'] = a['tempera'] == 2 and a.get('lastro') is True and b['prumo'] == O.PRUMO_MAX and c['prumo'] == 2 and d['prumo'] == 3
    ok['estado'] = not estado.valida(E) and not estado.valida(G)
    falhas = [k for k, v in ok.items() if not v]
    return [('FJ7 AS FERRAMENTAS: cada efeito, no número da categoria da ferramenta, dentro do teto da força dela (0,15 · 0,30 · 0,60 · 1,20 pontos de feitio por obra, a média dos cinco ferreiros); o recobro, o poupa-ferro, o remendo, a mão de medida e o sinete fazem o que dizem; o mesmo efeito em duas não soma; o prumo para em 5',
             f"a régua: {' · '.join(linhas)}; {sum(ok.values())} de {len(ok)} conferências" + (f" (falham: {', '.join(falhas)})" if falhas else '') + f"; (têmpera em duas: {a['tempera']}; prumo Lendário + Único: {b['prumo']}; o jogo de prumo cheio nos dois lugares: {c['prumo']}; prumo 1 + 2: {d['prumo']})",
             not falhas)]


def _fj8(n):
    """FJ8 A LOJA: o ferreiro de loja do provas_mercado com uma tenaz Incomum de poupa-ferro (a meta FORJAR PARA A LOJA NÃO É MINA, as faixas de hoje)"""
    import provas_mercado as PMe
    sementes = max(PMe.MINA_SEMENTES, n // 10); media = lambda X: sum(X) / len(X); tz = item('ferramenta', 1, forma='tenaz', efeitos=[{'chave': 'poupa_ferro'}])
    R = {nome: [PMe.ferreiro_de_loja(s, cats, ferramenta=tz) for s in range(1, sementes + 1)] for nome, cats in (('só peças Comuns', (0,)), ('Comuns e Incomuns', (0, 1)))}
    m5 = {k: media([V['rende'][0] for V in vs]) for k, vs in R.items()}; p5 = {k: max(V['rende'][0] for V in vs) for k, vs in R.items()}; m30 = {k: media([V['rende'][1] for V in vs]) for k, vs in R.items()}
    todas = [V for vs in R.values() for V in vs]; fecha = all(V['prata'] and V['inteiro'] and V['vivo'] for V in todas)
    certo = max(m5.values()) <= PMe.MINA_COMECO[0] and max(p5.values()) <= PMe.MINA_COMECO[1] and max(m30.values()) <= PMe.MINA_DEPOIS and fecha
    return [(f"FJ8 A LOJA: FORJAR PARA A LOJA NÃO É MINA com uma tenaz Incomum de poupa-ferro (o mesmo ferreiro de loja da meta do provas_mercado, que segue lá sem a tenaz): nos {PMe.MINA_DIAS[0]} primeiros dias, em média no máximo {PMe.MINA_COMECO[0]} de prata por dia e no pior caso {PMe.MINA_COMECO[1]}; depois, em média no máximo {PMe.MINA_DEPOIS}",
             f"{sementes} vilas de teste por escada. " + ' · '.join(f"{k}: {m5[k]:.2f} por dia nos {PMe.MINA_DIAS[0]} primeiros dias (o pior {p5[k]:.2f}), {m30[k]:.2f} depois ({media([V['pecas'][0] + V['pecas'][1] for V in R[k]]):.1f} peças vendidas)" for k in R)
             + f"; a prata {'fecha' if all(V['prata'] for V in todas) else 'NÃO FECHA'}; estado {'inteiro' if all(V['inteiro'] for V in todas) else 'QUEBRADO'}", certo)]


def _fj9(n):
    """FJ9 O DOM ESCONDIDO: a conta (o dom de +1 e de +2 muda a categoria, ou só o número de efeitos) e o remate que o mostra pela faixa"""
    medidas = {}; minhas = {}
    for dom in (1, 2):                                                     # Ferord, matéria Comum: os quatro dados + 68, o dom dentro; o motor e a cópia independente da regra
        cat = ef = ch = 0.0
        for (uns, v2, n19, n20, td), p in oficio.dados_da_obra().items():
            x1 = oficio._resolve(td + 68, uns, v2, 1, 1); x0 = oficio._resolve(td + 68 - dom, uns, v2, 1, 1)
            c1, c0 = oficio.conta_efeitos(x1, n20), oficio.conta_efeitos(x0, n20)
            if x1['cat'] != x0['cat']: cat += p
            elif c1['efeitos'] != c0['efeitos']: ef += p
            elif c1['cheios'] != c0['cheios']: ch += p                     # (o conserto) e o dom que muda só o cheio também se mostra
        medidas[dom] = (cat, ef, ch); meu = [0.0, 0.0, 0.0]
        for (s, uns, abre, v, fa), p in _dados_a_mao().items():
            a_, b_ = _regra(s + 68, uns, abre, v, fa, 1, 1), _regra(s + 68 - dom, uns, abre, v, fa, 1, 1)
            for i_ in range(3):
                if a_[i_] != b_[i_]: meu[i_] += p; break
        minhas[dom] = meu
    conta_ok = all(abs(x - y) < 1e-9 for d_ in (1, 2) for x, y in zip(medidas[d_], minhas[d_])) and all(0.01 <= medidas[d_][0] <= 0.05 and 0.02 * d_ <= medidas[d_][1] <= 0.08 * d_ for d_ in (1, 2))
    E = ferord(prata=100); estado.aplica(E, 'mestre', [['pessoa', 'eu', 'dom', 'poe', {'forja': 1}]], texto='um dom escondido, para a prova')
    c = oficio.valor(E, 'eu', 0); vis = c['soma']                          # a mesa vê 68; o dado leva +1 escondido
    F = obra_de(E, oficio.molde('arma', 0, familia='espada'), [12], [11], [8], [7])        # 38 + 68 + 1 = 107: faltam 13, 2 efeitos; sem o dom, 106: faltam 14, 1 efeito
    it = E['itens']['itens'][F['item']]; r = F['rolagem']
    viu = (E['gente']['eu'].get('marca') or {}).get('dom_visto') is not None and r.get('fez') == 'efeitos' and 'saía com menos efeitos' in F['texto'] and it.get('efeitos_livres') == 2 and c['oculto'] == 1 and vis == 68
    E3 = ferord(prata=100); estado.aplica(E3, 'mestre', [['pessoa', 'eu', 'dom', 'poe', {'forja': 1}]], texto='um dom escondido, para a prova')
    F3 = obra_de(E3, oficio.molde('arma', 1, familia='espada'), [20, 6], [14], [14], [14])     # 68 + 88 + 1 = 157: no fio, 4 + 1 do 20 = 5: 4 efeitos e 1 cheio; sem o dom, 156: 3 + 1 = 4, sem cheio
    i3 = E3['itens']['itens'][F3['item']]
    viu_cheio = F3['rolagem'].get('fez') == 'cheio' and 'saía com menos cheios' in F3['texto'] and i3.get('efeitos_livres') == 4 and i3.get('cheios_livres') == 1 and (E3['gente']['eu'].get('marca') or {}).get('dom_visto') is not None
    return [('FJ9 O DOM ESCONDIDO se mostra pela categoria ou pela faixa: um Treinado com Dom +1 e com Grande Dom (Ferord, matéria Comum) (a categoria de 1 a 5% das obras; só os efeitos de 2 a 8% com o Dom +1 e de 4 a 16% com o Grande Dom; o motor igual à regra escrita à parte); e o remate em que só o número de efeitos muda o mostra ("sem o dom, saía com menos efeitos"), e o que só muda o cheio também ("saía com menos cheios")',
             f"Dom +1: muda a categoria em {medidas[1][0]:.1%} das obras e só os efeitos em {medidas[1][1]:.1%} (e só o cheio em mais {medidas[1][2]:.1%}); Grande Dom: {medidas[2][0]:.1%} e {medidas[2][1]:.1%} (e só o cheio em mais {medidas[2][2]:.1%}); "
             f"o remate de prova: {'mostrou' if viu else 'NÃO MOSTROU'} (a mesa via os quatro dados + {vis}; a peça saiu com {it.get('efeitos_livres')} efeitos por escolher); o remate em que só o cheio muda: {'mostrou' if viu_cheio else 'NÃO MOSTROU'}",
             conta_ok and viu and viu_cheio)]


def _fj10(n):
    """FJ10 A MESA: o pede (a régua de cada faixa até o teto), o remate ("faltaram N: X da faixa, Y dos 20"), a janela (o cheio), a receita (escolhe sem perguntar e a mesa relata), a arma da 1a"""
    import itens as IT
    ok = {}; E = ferord(prata=100); L = lambda: E['itens']['itens']
    pd = oficio.pede(E, 'eu', tenaz())
    ok['pede'] = all(x in pd for x in ('a RÉGUA DA FAIXA', 'Comum 80–94: 0', '117–119: 4', 'Incomum 120–134: 0', '135–146: 1', '157–159: 4', 'Rara (o teto desta obra: a régua para em 2)', '191 em diante: 2', 'efeito por obra', 'peça colada'))
    ok['pede_partes'] = all(x in pd for x in ('quatro partes, um dado em cada', 'MATÉRIA    d20 +36: Percepção 54 (+5), Inteligência 53 (+5), mão +4, matéria +20, receita +2', 'PROCESSO   d20 +20: Vigor 61 (+7), Sabedoria 58 (+6), mão +4, oficina +1, fogo +2',
                                            'TÉCNICA    d20 +24: Força 69 (+8), Agilidade 50 (+5), mão +4, martelo de forja +4, tenaz +1, bigorna +2', 'ACASO      d20 +8: Sorte 39 (+2, em dobro), mão +4', '+88. A peça sai na maior categoria',
                                            'A CHANCE: ', 'O QUE MAIS PAGA (10 pontos a mais', 'AS ESCOLHAS', 'quarto=paciencia capricho=paciencia'))
    es = [l for k in (1, 2, 3, 5) for l in oficio.pede(E, 'eu', oficio.molde('arma', k, familia='espada')).splitlines() if l.strip().startswith('quarto=') and oficio.FEM[k] not in l]; ok['pede_a_pedida'] = not es and 'um núcleo Épico (você não tem: fica no corpo da fera ou do chefe de masmorra de categoria Épica' in oficio.pede(E, 'eu', oficio.molde('arma', 3, familia='espada'))      # (o jogador de ofício) cada escolha diz a chance da categoria que se pediu, e não só a da que está em jogo
    E9 = ferord(prata=100); estado.aplica(E9, 'mestre', [['item', 'nasce', IT.item('nucleo', 3, 'núcleo Épico de ogro', dono='eu')], ['pessoa', 'eu', 'carga.metal:2', 'soma', 3]], texto='o banco'); es = oficio.molde('arma', 3, familia='espada'); tem = '(você tem 1)' in oficio.pede(E9, 'eu', es); oficio.forjar(E9, 'eu', es, blocos=1)
    ok['nucleo_na_obra'] = tem and 'núcleo Épico de ogro (já na obra' in '\n'.join(oficio.ver(E9, 'eu')) and 'você não tem: fica no corpo' in oficio.pede(E9, 'eu', es)      # (o jogador de ofício) o núcleo que já entrou numa obra não se conta livre
    c0 = oficio.valor(E, 'eu', 0, peca=oficio.molde('escudo', 0)); pg = oficio._diz_paga(c0); quanto = [float(x.replace(',', '.')) for x in __import__('re').findall(r'\)(?:, [^:]*)?: (\d,\d\d)', pg)]
    ok['paga_efeitos'] = oficio._pct(oficio._alvo(c0)[1]) != '100%' or 'nos efeitos por obra, hoje ' in pg and '100%' not in pg and len(quanto) >= 2 and min(quanto) > float(pg.split('hoje ')[1][:4].replace(',', '.'))      # (o jogador de ofício) com a categoria certa, a linha diz o que cada atributo dá em efeitos
    paga = lambda s: oficio._diz_paga(dict(c0, soma=s, chances=oficio.dist_valor(s, c0['teto'], 0, c0['quarto'], c0['capricho'], ()))); iguais = [s for s in range(30, 128, 2) for t in [paga(s)] if len(set(__import__('re').findall(r'\d+%|\d,\d\d', t))) < 2]
    ok['paga_diz'] = not iguais and 'quase certa' in paga(next(s for s in range(30, 128) if 0.985 <= oficio._alvo(dict(c0, chances=oficio.dist_valor(s, c0['teto'], 0, c0['quarto'], c0['capricho'], ())))[1] < 0.995))      # (o jogador de ofício) em soma nenhuma a linha repete o número de hoje em todos os atributos (dizia "hoje 99%: Vontade 99%, Força 99%")
    F = obra_de(E, tenaz(), [9], [18], [12], [12]); ok['remate'] = 'faltaram 21 para a Rara (160): o terço do meio, 1 da faixa, 0 dos 20 = 1: 1 efeito por escolher' in F['texto']; tira(E, F['item'])     # (a peça nova sai: senão ela vira a tenaz em uso e muda a soma)
    ok['remate_partes'] = all(x in F['texto'] for x in ('MATÉRIA   9 +36 = 45: firme', 'PROCESSO  18 +20 = 38: boa', 'TÉCNICA   12 +24 = 36: firme', 'ACASO     12 +8 = 20: firme', 'TOTAL     45 + 38 + 36 + 20 = 139', 'as CDs: Comum 80 · Incomum 120 · Rara 160'))
    F = obra_de(E, tenaz(), [1], [18], [20, 12], [6]); ok['remate_um'] = 'MATÉRIA   1 +36 = 37: falhou feio' in F['texto'] and 'TÉCNICA   20+12 +24 = 56: BRILHOU' in F['texto'] and 'ACASO     6 +8 = 14: fraca' in F['texto'] and '1 a menos pelo dado que abriu em 1' in F['texto']; tira(E, F['item'])
    F2 = obra_de(E, tenaz(), *FIO); ok['remate_fio'] = 'faltaram 2 para a Rara (160): no fio, 4 da faixa, 1 dos 20 = 5: 4 efeitos por escolher (o teto da Incomum: 4), e 1 cheio' in F2['texto']
    oficio.efeito(E, 'eu', F2['item'], 'prumo', cheio=True); jan = IT.janela(L()[F2['item']]); ok['janela'] = 'cheio: o número da categoria de cima' in jan and 'conta 3 a menos' in jan and 'Efeitos por escolher: 3' in jan
    pecas = ' · '.join(ato.diz_pecas(E, 'eu')); ok['pecas'] = 'prumo 2 (cheio)' in pecas
    tira(E, F2['item'])
    oficio.receita(E, 'eu', 'tenaz', 'prumo,afinada,fagulha'); F3 = obra_de(E, tenaz(), *FIO); t3 = L()[F3['item']]
    ok['receita'] = 'Pela sua receita: prumo' in F3['texto'] and [e['chave'] for e in t3['efeitos']] == ['prumo', 'afinada', 'fagulha'] and t3['efeitos'][0].get('cheio') and t3.get('efeitos_livres') == 1
    tira(E, F3['item'])
    F4 = obra_de(E, oficio.molde('arma', 1, familia='espada'), *FIO); a4 = L()[F4['item']]; dz = f"efeitos por escolher: 4 (1 cheio) (`oficio.py efeito {F4['item']}` mostra o que cabe)"     # (fase 1b) a arma da 1a escolhe agora
    ok['arma'] = ('4 efeitos por escolher (1 cheio)' in F4['texto'] and dz in ' · '.join(ato.diz_pecas(E, 'eu')) and 'Efeitos por escolher: 4 (cheios: 1)' in IT.janela(a4)
                  and 'Gume (`gume`)' in oficio.efeito(E, 'eu', F4['item']) and a4.get('efeitos_livres') == 4 and a4.get('cheios_livres') == 1)
    tira(E, F4['item'])
    # (o conserto da 1b) a receita de peça de luta: o comando grava a ordem (antes quebrava, e o save não se gravava), a arma que nasce escolhe por ela, e `nada` a apaga
    r1 = oficio.receita(E, 'eu', 'arma', 'gume,critico,certeira'); rc1 = dict((E['gente']['eu'].get('marca') or {}).get('receita') or {})
    F6 = obra_de(E, oficio.molde('arma', 1, familia='espada'), *FIO); a6 = L()[F6['item']]
    r2 = oficio.receita(E, 'eu', 'arma', 'nada'); rc2 = dict((E['gente']['eu'].get('marca') or {}).get('receita') or {})
    ok['receita_luta'] = ('A arma que nascer com efeitos escolhe por ela' in r1 and rc1.get('arma') == ['gume', 'critico', 'certeira'] and 'Pela sua receita' in F6['texto']
                          and [e['chave'] for e in a6.get('efeitos') or []] == ['gume', 'critico', 'certeira'] and (a6['efeitos'][0].get('cheio') or False)
                          and 'apagada' in r2 and 'arma' not in rc2 and rc2.get('tenaz') == ['prumo', 'afinada', 'fagulha'])
    tira(E, F6['item'])
    # (o conserto) a ferramenta Comum não diz que ganhou o cheio que se perde; o pede da ferramenta conta só o cheio que ela guarda
    F5 = obra_de(E, oficio.molde('ferramenta', 0, oficio='forja'), [12], [14], [13], [10]); c5 = L()[F5['item']]      # 49 + 68 = 117: a Comum no fio, 4 da faixa: 2 efeitos, e a sobra de 2 cheios se perde
    ok['comum_perde'] = 'a sobra de 2 cheios se perde: não há efeito de número onde cair numa ferramenta Comum' in F5['texto'] and 'e 2 cheios (' not in F5['texto'] and not c5.get('cheios_livres') and c5.get('efeitos_livres') == 2
    tira(E, F5['item']); ok['pede_cheio'] = 'cheio guardado por obra' in pd and f"{oficio._dec(oficio.efeitos_de(oficio.valor(E, 'eu', 1), ferramenta=True)['efeitos'])} efeito por obra" in pd and '1,07 efeito por obra' in pd
    ok['estado'] = not estado.valida(E)
    falhas = [k for k, v in ok.items() if not v]
    return [('FJ10 A MESA: o pede mostra as quatro partes com cada parcela, a chance, o que mais paga, as escolhas e a régua de cada faixa até o teto; o remate mostra cada parte com o dado, a soma e a palavra, e diz "faltaram N: X da faixa, Y dos 20"; a janela mostra o cheio; a receita escolhe sem perguntar e a mesa relata; a arma forjada mostra "efeitos por escolher: N" e (fase 1b) a lista do catálogo de luta; a receita de arma grava, escolhe e se apaga; a ferramenta Comum diz a sobra que se perde, e o pede da ferramenta conta o cheio que ela guarda',
             f"{sum(ok.values())} de {len(ok)} conferências" + (f" (falham: {', '.join(falhas)})" if falhas else ''), not falhas)]


def provas_faixa(n=300):
    """as metas da fase 1a (B2, FJ1 a FJ10), cada uma no seu mundo de rascunho"""
    out = []
    for nome, f in (('B2', _b2), ('FJ1', _fj1), ('FJ2', _fj2), ('FJ3', _fj3), ('FJ4', _fj4), ('FJ5', _fj5), ('FJ6', _fj6), ('FJ7', _fj7), ('FJ8', _fj8), ('FJ9', _fj9), ('FJ10', _fj10)):
        try: out.extend(f(n))
        except (SystemExit, Exception) as e:
            import traceback; out.append((f'{nome} (a fase 1a)', f'A PROVA QUEBROU: {type(e).__name__}: {e} · {traceback.format_exc().splitlines()[-3].strip()}', False))
    return out


def _sorteio(n):
    """(o jogador, Dia 323) O SORTEIO DOS EFEITOS: ligado, a peça do jogador nasce com os efeitos ao acaso, todos com a mesma chance entre os que cabem; não se escolhe nem se usa receita; desligado, segue como era"""
    import collections, itens as IT
    R = {}; L = lambda: E['itens']['itens']; liga = lambda E: estado.aplica(E, 'mestre', [['mundo', 'oculto', oficio.SORTEIO, 'poe', 1]], texto='o sorteio')
    E = ferord(); F = obra_de(E, oficio.molde('arma', 1, familia='espada'), *FIO); R['desligado, ainda se escolhe'] = L()[F['item']].get('efeitos_livres') == 4; velha = F['item']; liga(E)
    R['a chave se recusa, e a receita também'] = 'sorteado' in (recusa(lambda: oficio.efeito(E, 'eu', velha, 'gume')) or '') and 'sorteados' in (recusa(lambda: oficio.receita(E, 'eu', 'arma', 'gume')) or '')
    x = oficio.efeito(E, 'eu', velha, 'sorteia'); R['a peça de antes sorteia pelo comando'] = 'no sorteio' in x and len(L()[velha]['efeitos']) == 4 and not L()[velha].get('efeitos_livres')
    for nome, m in (('arma', oficio.molde('arma', 1, familia='espada')), ('armadura', oficio.molde('armadura', 1, material='malha')), ('escudo', oficio.molde('escudo', 1)), ('ferramenta', tenaz())):
        F = obra_de(E, m, *FIO); it = L()[F['item']]; ks = [e['chave'] for e in it['efeitos']]
        R[f'{nome}: nasce sorteada, sem repetir, sem sobra, com o cheio no número'] = 'No sorteio' in F['texto'] and len(ks) == len(set(ks)) == 4 and not it.get('efeitos_livres') and not it.get('cheios_livres') and sum(bool(e.get('cheio')) for e in it['efeitos']) == min(1, sum(oficio.de_numero(k) for k in ks)) and all(oficio.de_numero(e['chave']) for e in it['efeitos'] if e.get('cheio'))
        tira(E, F['item'])
    W = ferord(3); liga(W)                                      # a gente do mundo e a loja: sorteiam também
    estado.aplica(W, 'gera', [['pessoa', 'nasce', 'zeca', dict(nome='Zeca', nivel=30, atributos=dict(W['gente']['eu']['atributos']), lugar=W['gente']['eu']['lugar'])]], texto='o ferreiro da prova')
    def solta(dono=None):
        x = IT.item('arma', 1, familia='espada', **(dict(dono=dono) if dono else dict(onde=W['gente']['eu']['lugar']))); x.update(efeitos_livres=3, cheios_livres=1, teto_efeitos=4); estado.aplica(W, 'gera', [['item', 'nasce', x]], texto='a peça'); return f"i{W['itens']['seq']:04d}"
    a1, a2, b1 = solta('zeca'), solta(), solta('zeca'); f1 = oficio._escolhe_ao_nascer(W, 'zeca', a1); oficio.escolhe_sozinho(W, a2, quem=W['gente']['eu']['lugar']); oficio.escolhe_sozinho(W, b1, quem='zeca')
    L2 = W['itens']['itens']; R['o ferreiro do mundo e a loja também sorteiam'] = 'No sorteio' in f1 and all(len(L2[q]['efeitos']) == 3 and not L2[q].get('efeitos_livres') and 'no sorteio' in ' '.join(L2[q]['historia']) for q in (a1, a2, b1)) and len({tuple(e['chave'] for e in L2[q]['efeitos']) for q in (a1, a2, b1)}) > 1 and not estado.valida(W)
    conta = collections.Counter(); contra = collections.Counter(); m = 1500; base = IT.item('arma', 0, dono='eu', familia='malho'); base['efeitos_livres'] = 1; cabem = oficio.efeitos_que_cabem(base)
    real = oficio._escolhe; falso = dict(E, itens=dict(E['itens'], itens={}))
    def finge(E_, iid, k, contra=None, **kw): it = E_['itens']['itens'][iid]; it['efeitos'] = [dict(chave=k, contra=contra)]; it['efeitos_livres'] = 0; return k
    try:
        oficio._escolhe = finge
        for i in range(m): falso['itens']['itens'][f'p{i}'] = copy.deepcopy(base); oficio.sorteia(falso, f'p{i}', 'eu'); e = falso['itens']['itens'][f'p{i}']['efeitos'][0]; conta[e['chave']] += 1; contra[e['contra']] += e['chave'] == 'cacadora'
    finally: oficio._escolhe = real
    q = 1 / len(cabem); folga = 4 * (m * q * (1 - q)) ** 0.5
    R[f'todos os {len(cabem)} com a mesma chance (de {min(conta.values())} a {max(conta.values())} em {m}; o justo, {m * q:.0f})'] = set(conta) == set(cabem) and all(abs(v - m * q) <= folga for v in conta.values()) and sum(v > 0 for k, v in contra.items() if k) == 5
    R['o estado inteiro'] = not estado.valida(E); fora = [k for k, v in R.items() if not v]
    return ('O SORTEIO DOS EFEITOS (Dia 323)', f"{len(R) - len(fora)} de {len(R)} conferências: " + ' · '.join(R) + (f" (FALHAM: {' · '.join(fora)})" if fora else ''), not fora)


def provas(n=300):
    out = []; m = max(400, 2 * n)
    def roda(nome, f):
        try: out.extend(f())
        except (SystemExit, Exception) as e: out.append((nome or 'PROVA DO OFÍCIO', f'A PROVA QUEBROU: {type(e).__name__}: {e}', False))
    cheias = max(20, n // 10); curtas = max(20, n // 15)
    roda('A ESCADA E O ROBÔ FERREIRO', lambda: escada([vida(s + 1) for s in range(cheias)] + [vida(cheias + s + 1, dias=ROBO['curta'], ate=4) for s in range(curtas)]))
    roda('A ESCADA DE QUEM SÓ TEM A BANCADA', lambda: escada_sozinha([vida(1000 + s, entregues=False) for s in range(cheias)], mais=lambda q: [vida(2000 + s, entregues=False) for s in range(q)]))
    roda('AS METAS DA LEI DO VALOR', lambda: _valor_metas(n))
    for nome, f in (('A CONTA FECHA', lambda: [_conta_fecha(n)]), ('AS MARGENS', lambda: [_margens(n)]), ('A OBRA ABERTA', lambda: [_obra_aberta(n)]), ('A PEÇA RUBRA LARGADA', lambda: [_larga_depois_dos_dados(n)]), ('O TETO DA LENDÁRIA', lambda: [_teto_da_lendaria(n)]),
                    ('O RECÉM-NASCIDO DO BANCO', lambda: [_berco_de_verdade(n)]), ('A MESA E O DONO', lambda: [_mesa_e_dono(n)]),
                    ('O CONSERTO', lambda: [_conserto(n)]), ('SOB MEDIDA', lambda: [_sob_medida(n)]), ('A MAESTRIA', lambda: [_maestria(n)]), ('AS RECUSAS', lambda: [_recusas(n)])):
        roda(nome, f)
    for nome, f in (('AS FERRAMENTAS E A OBRA-PRIMA', lambda: _ferramentas(n)), ('Q2 CADA ATRIBUTO CONTA', lambda: _cada_atributo(n)), ('Q3 A CONTA DA MESA', lambda: [_partes_fecham(n)]), ('Q4 AS ESCOLHAS', lambda: [_as_escolhas(n)]),
                    ('Q5 O PESO E A OBRA', lambda: [_peso_e_obra(n)]), ('Q6 A OBRA TREINA', lambda: [_uso_da_obra(n)]), ('Q7 O POVO NA OBRA', lambda: [_povo_na_obra(n)]), ('Q8 O ANÃO', lambda: [_o_anao(n)])):
        roda(nome, f)
    roda('O SORTEIO DOS EFEITOS', lambda: [_sorteio(n)])
    roda('A FAIXA DA FORJA (a parte 2, fase 1a)', lambda: provas_faixa(n))
    return out


def main():
    a = sys.argv[1:]
    if a and a[0] == 'faixa':                               # só as metas da fase 1a
        n = int(a[1]) if len(a) > 1 and a[1].isdigit() else 300; res = provas_faixa(n)
        for nome, deu, passa in res: print(f"  {'passa' if passa else 'FALHA'}  {nome}: {deu}")
        print(f'\n{sum(p for _, _, p in res)} de {len(res)} provas passam.'); return all(p for _, _, p in res)
    if a and a[0] == 'sorteio': r = _sorteio(0); print(('passa' if r[2] else 'FALHA'), *r[:2]); return r[2]
    if a and not a[0].isdigit(): print(__doc__); return True
    n = int(a[0]) if a else 300
    print('BANCO DE PROVAS DO OFÍCIO · etapa 2: forjar, consertar, ajustar · a parte 2, fase 1a: a faixa da forja e as ferramentas (B2, FJ1 a FJ10)\n')
    res = provas(n)
    for nome, deu, passa in res: print(f"  {'passa' if passa else 'FALHA'}  {nome}: {deu}")
    print(f'\n{sum(p for _, _, p in res)} de {len(res)} provas passam.')
    return all(p for _, _, p in res)


if __name__ == '__main__':
    sys.exit(0 if main() else 1)
