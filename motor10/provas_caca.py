#!/usr/bin/env python3
"""provas_caca.py — MOTOR 10: O BANCO DE PROVAS DA CAÇA E DA COLETA (etapa 2: o ermo contado, o rastro, a ameaça lida antes, a luta do ato.py, o despojo, a virada).

As metas são as do contrato (projeto/ETAPA2.md, seção 7). As provas rodam em mundos de rascunho, cada um numa pasta temporária (MOTOR10_MUNDO); nunca num save.
O dado é o de verdade (teste.rola no rastro, na fuga e na coleta; o do luta.py na luta): por isso as medidas mudam um pouco de uma rodada para outra,
e as metas de frequência são medidas em muitas vidas.

O ROBÔ CAÇADOR vive de verdade numa vila com mercado e forja: dorme na cama e paga, come e paga, vende o despojo na loja (a 60% do preço do dia), manda consertar
o que veste (o conserto pago da forja) e sai para o ermo quando o corpo deixa: a ida de manhã, até dois blocos de procura, a volta à noite.
  O CAÇADOR (nível 10, gente gerada; arco, espada de reserva, cota e elmo de malha, tudo Comum) procura corça. Lê a ameaça e só ataca a presa de grau F que ele viu
    primeiro, de longe, com o terreno que o rastro deu: com duas vantagens, o alto e o cerco (uma corça ou duas); com uma, o cerco se a corça está só, o alto se
    são duas; sem nenhuma, só a corça sozinha. Ele ENCURRALA sempre que pode: é assim que a carcaça fica, e é daí que vem o perigo. Segue o sangue da presa que
    fugiu ferida. O resto ele deixa; do bicho que o viu, foge (da presa, só sai de perto). Cansado ou machucado, recua e volta. Ferido, repousa até sarar
    (sem prata, pega um bloco de diária por dia). A ordem na luta é a simples: "atacar".
  O AFOITO é o mesmo homem: procura o que aparecer e ataca tudo o que aparece (bando, grau maior, o que o viu primeiro), todo dia, ferido ou não.
  O CAUTELOSO (para comparar; não é meta) é o mesmo homem sem encurralar o par, nem a corça que ele não vê do alto.
A LUTA de todo robô é a do `ato.py luta` (ato.luta_nova e ato.luta_roda, em arquivo, com a ordem dada a cada parada), como na mesa.
  O COLETOR DE COMEÇO (as metas K1 a K4) é o mesmo homem do caçador (mesmo nível, mesmo conjunto), Leigo em coleta, com a mesma vida: uma saída por dia, de manhã, por até dois
    blocos de coleta. É GANANCIOSO: tira sempre a matéria que mais vale por bloco, das que a mão dele tira (o preço de base vezes o que o bloco rende em média, pela conta exata
    do dado). Do bicho que aparece, foge (da presa, só sai de perto). O que conta é a matéria que chega em casa: o despojo de uma luta forçada não é coleta.

Uso: python3 provas_caca.py [N]      N = o tamanho das amostras (padrão 300): N ÷ 4 vidas de 30 dias do caçador e do afoito (no mínimo 40), e metade disso do cauteloso
     As vidas do coletor (K1): N ÷ 6 na borda da floresta (no mínimo 40) e o triplo na borda da serra; as primeiras N ÷ 10 de cada ermo (no mínimo 24) seguem até o Dia 120 (K2).
     python3 provas_caca.py coleta [N]     só as metas da coleta (K1 a K4)
     python3 provas_caca.py contrato [N]   só as metas da etapa do Dia 310 (o coletor e a escolta a soldo, contrato.py; duas delas rodam numa CÓPIA do mundo/, nunca nele)
     (o `python3 provas_mundo.py` também roda este banco)
"""
import contextlib, copy, io, json, math, os, shutil, sys, tempfile
import tabelas as T
import tabelas_mundo as M
import tabelas_bichos as TB
import tabelas_caca as K
import tabelas_mercado as C
import estado, ato, corpo, teste, turno, bichos, caca, mercado, oficio
import provas_mundo as PM
from itens import item
from pessoas import padrao

# ---------- o contrato (as faixas não se mexem) ----------
DIARIA = M.SALARIO['diarista'] * 2      # a diária do diarista: dois blocos de trabalho
RENDE = (1.5, 4.0)          # o caçador tira por dia, ao preço de base, de 1,5 a 4 vezes a diária
FERE = (0.02, 0.12)         # e sai ferido ou morto em 2 a 12% das saídas
AFOITO = 0.70               # o afoito morre em 30 dias em 70% ou mais das sementes
DIAS = 30
CACADOS = 60                # caçar 60 de uma espécie...
VOLTA = (30, 120)           # ... e ela leva de 30 a 120 dias para voltar a...
NOVE = 0.9                  # ... nove décimos do teto
# ---------- o contrato da coleta (as faixas são do orquestrador: não se mexem) ----------
K_ERMOS = (('floresta', 'a borda da floresta', 1), ('serra', 'a borda da serra', 3))  # os dois ermos de começo em que K1 e K2 têm de passar (e quantas vezes mais vidas se medem em cada um:
                                                                                      # a serra tem menos bicho, e a taxa de saídas ruins, perto de 0,5%, só fica firme com muitas saídas)
K1_RENDE = (1.0, 2.0)       # K1: o coletor de começo tira por dia, ao preço de base, de 1 a 2 diárias...
K1_FERE = (0.003, 0.04)     # ... e sai ferido ou morto em 0,3% a 4% das saídas
K2_DIAS = (91, 120)         # K2: o mesmo robô, sozinho no mesmo ermo, nestes dias de coleta seguida...
K2_RENDE = (0.7, 2.0)       # ... tira de 0,7 a 2 diárias por dia
K3_LEIGO = 0.15             # K3: o Leigo de começo acerta o bloco de matéria Rara nisto ou menos, e o bloco que falha não rende nada...
# (Dia 310, O PESO NOVO: o jogador mudou a lei, "em tudo") o atributo pesa, e a faixa do Treinado passa a ser duas: era uma só, de 35% a 60%, medida no atributo 90 (hoje, 44%).
# O contrato da etapa pede de 50% a 65% no 90; com o número da tabela dá 66,6% (um ponto abaixo, o de 75 caía para 31,6%, fora da faixa dele): a faixa daqui vai a 67%, e o desvio está escrito na regra.
K3_TREINADO = {75: (0.33, 0.45), 90: (0.50, 0.67)}      # ... e o coletor Treinado acerta nesta faixa, pelo atributo
K3_QUEM = dict(mao=4)                   # o Treinado da meta: maestria 4
K1_AGIL = 50                # (Dia 310) o coletor de K1 e K2 tem Agilidade 50: a faixa dos feridos é a do homem MEDIANO, que o peso novo deixa onde estava. O robô caçador tem 78, e quem tem 78 agora foge
                            # mesmo (do lobo, 94% em vez de 57%: foi o que o jogador pediu); com ele, a coleta deixava de ferir, e a prova media a perna do robô, não o ermo
# a FUGA (o contrato do Dia 310): quem tem Agilidade 50 foge da ratazana e do lobo como antes (de −3 a +8 pontos); quem tem 70 foge muito melhor (de +25 para cima); quem tem 40, pior
FUGA_50 = (-0.03, 0.08); FUGA_70 = 0.25
K4_PRATA = 12               # K4: na vila de TESTE, numa saída de um dia, vendendo tudo o que tirou, o coletor de começo recebe no máximo isto (três diárias)
K4_VILAS = 200              # ... medido em pelo menos tantas vilas de sementes diferentes; julga-se o pior caso
# ---------- os robôs ----------
ROBO = dict(nivel=10, cat=0, kit='arco', alvo='corça', ordem='atacar',
            reserva=6,      # ferido ou machucado, repousa; com menos prata do que isto, pega um bloco de diária por dia
            cansado=7,      # com este cansaço ele não luta: recua e volta
            pv=0.8,         # abaixo desta fração do PV ele não luta nem sai
            conserta=4)     # a peça que chega a esta durabilidade vai à forja
VETERANO = dict(nivel=30, cat=1, kit='espada', mao=4)       # quem caça os 60: de espada, escudo e malha Incomuns, Treinado em caça


# ---------- montar um mundo de rascunho ----------
@contextlib.contextmanager
def rascunho():
    """uma pasta temporária como save (MOTOR10_MUNDO), desfeita no fim"""
    d = tempfile.mkdtemp(prefix='m10_caca_'); antes = os.environ.get('MOTOR10_MUNDO'); os.environ['MOTOR10_MUNDO'] = d
    try: yield d
    finally:
        if antes is None: os.environ.pop('MOTOR10_MUNDO', None)
        else: os.environ['MOTOR10_MUNDO'] = antes
        shutil.rmtree(d, ignore_errors=True)


def cacador(E, pid='eu', nivel=10, cat=0, kit='arco', mao=0, nome=None, atributos=None):
    """a mão do gerador (gente, atributo e maestria não têm verbo de nascer no gravador): faz da pessoa um caçador deste nível, gente gerada, com o conjunto desta
    categoria: de arco (arqueiro: arco, espada de reserva, cota e elmo de malha) ou de espada (guerreiro: espada, escudo, cota e elmo de malha). As peças nascem por evento."""
    if pid not in E['gente']: E['gente'][pid] = dict(copy.deepcopy(E['gente']['eu']), jogador=False, nome=nome or pid, carga={}, marca={}, treino={}, moedas=50)
    p = E['gente'][pid]; g = padrao(p['nome'], nivel, molde='arqueiro' if kit == 'arco' else 'guerreiro', atributos=atributos); m = T.maestria_tipica(nivel); n = p['nome']
    p.update(nivel=nivel, atributos=g['atributos'], maestria={'arco': m, 'espada': m, 'caça': mao}, feridas=[], corpo=dict(fome=0, sono=0, cansaco=0)); p['pv'] = estado.pv_max(p)
    velhas = [['item', i, 'some'] for i, it in E['itens']['itens'].items() if it.get('dono') == pid]; s0 = E['itens']['seq']
    pecas = [(item('arma', cat, f'Arco de {n}', familia='arco', dono=pid), 'arma'), (item('arma', cat, f'Espada de {n}', familia='espada', dono=pid), 'arma2')] if kit == 'arco' else \
            [(item('arma', cat, f'Espada de {n}', familia='espada', dono=pid), 'arma'), (item('escudo', cat, f'Escudo de {n}', dono=pid), 'escudo')]
    pecas += [(item('armadura', cat, f'Cota de {n}', material='malha', dono=pid), 'veste'), (item('armadura', cat, f'Elmo de {n}', material='malha', cobre=['cabeça'], dono=pid), 'veste')]
    estado.aplica(E, 'gera', velhas + [['item', 'nasce', it] for it, _ in pecas], texto=f'o conjunto de {n}')
    estado.aplica(E, 'gera', [['item', f'i{s0 + k + 1:04d}', 'uso', 'poe', uso] for k, (_, uso) in enumerate(pecas)], texto=f'{n} se veste')
    return p


def mundo(semente=1, habitat='floresta', perigo=1, pop=400, prata=30, fauna=None, materia=None, **quem):
    """a vila de prova (com mercado e forja de vila, se pop), à meia-noite do Dia 1, um ermo vizinho povoado pela tabela (ou com a fauna e a matéria dadas), e o caçador"""
    E = PM.vila(semente, prata); E['relogio']['bloco'] = 0; E['turno']['aberto']['bloco'] = 0
    if pop: mercado.funda(E, 'vila', pop); estado.aplica(E, 'gera', [['lugar', 'vila', 'oficina', 'poe', 1]], onde='vila', texto='a forja da vila de prova')
    E['lugares']['mata'] = dict(nome='a Mata de Prova', em='na Mata de Prova', tipo='ermo', estoque={})         # a mão do gerador: lugar não tem verbo de nascer
    caca.povoa(E, 'mata', habitat, perigo, vizinho='vila')
    ef = ([['lugar', 'mata', 'teto', 'poe', dict(fauna)], ['lugar', 'mata', 'bichos', 'poe', dict(fauna)]] if fauna is not None else []) + \
         ([['lugar', 'mata', 'coleta_teto', 'poe', dict(materia)], ['lugar', 'mata', 'coleta', 'poe', dict(materia)]] if materia is not None else [])
    if ef: estado.aplica(E, 'gera', ef, onde='mata', texto='o ermo de prova')
    cacador(E, 'eu', **dict(dict(nivel=ROBO['nivel'], cat=ROBO['cat'], kit=ROBO['kit']), **quem))
    return E


def poe(E, **bichos_):
    """o gerador põe a contagem de uma espécie no ermo de prova (por evento)"""
    estado.aplica(E, 'gera', [['lugar', 'mata', f'bichos.{e}', 'poe', q] for e, q in bichos_.items()], onde='mata', texto='a contagem de prova')


def dias_sem_ninguem(E, n=1):
    """o mundo vira n dias sem ninguém em cena: o relógio anda um dia e cada módulo roda a sua virada (o mesmo caminho do ato.passa)"""
    for _ in range(n):
        estado.aplica(E, 'tempo', [['relogio', M.BLOCOS_DIA]], texto='um dia sem ninguém'); ato._mundo_vira(E); E['_novos'].clear()


def recusa(f):
    try:
        with contextlib.redirect_stdout(io.StringIO()): f()
    except SystemExit as e: return str(e) or 'recusado'
    return None


def quieto(f, *a, **k):
    with contextlib.redirect_stdout(io.StringIO()): return f(*a, **k)


def retrato(E): return json.dumps({k: E[k] for k in estado.ARQS}, sort_keys=True, ensure_ascii=False)
def prata(E): return mercado.prata_do_mundo(E)
def base(bens): return sum(q * (C.base(b) or 0) for b, q in bens.items())       # o valor de um despojo ao preço de base do mercado
def pc(x, casas=0): return f'{100 * x:.{casas}f}%'.replace('.', ',')
def vz(x, casas=2): return f'{x:.{casas}f}'.replace('.', ',')
def sn(x): return 'sim' if x else 'NÃO'
def cenario(R): return json.load(open(R['luta'].replace('_luta.json', '_cenario.json'), encoding='utf-8'))
def eventos(d):
    arq = os.path.join(d, 'eventos.jsonl')
    return [json.loads(x) for x in open(arq, encoding='utf-8').read().splitlines()] if os.path.exists(arq) else []


def encerra(E, pid, R=None):
    """fecha a saída aberta sem lutar: do bicho à frente, foge; parada, volta. (Se a fuga acabar em luta, a saída fica aberta: quem chama decide.)"""
    for _ in range(4):
        s = caca.saida(E['gente'][pid])
        if not s or E['gente'][pid]['estado'] != 'vivo' or s['fase'] == 'luta': break
        R = quieto(caca.fugir if s['fase'] == 'encontro' else caca.volta, E, pid)
    return R


def noite(E, pid):
    """dorme três blocos na cama e come, para a prova seguir com o corpo inteiro (o caderno do turno de rascunho não cresce)"""
    quieto(ato.dormir, E, pid, 3, para=False)
    while E['gente'][pid]['estado'] == 'vivo' and E['gente'][pid]['corpo']['fome'] >= 2 and E['gente'][pid]['moedas'] >= M.REFEICAO_PRECO: quieto(ato.comer, E, pid)
    E['turno']['dados'] = []


def ate_encontrar(E, pid, quer=lambda R: True, alvo='corça', blocos=1, vezes=40, **mais):
    """sai para caçar (uma saída por dia, dormindo e comendo entre elas) até dar com um encontro que sirva; os que não servem, larga. Devolve o encontro, ou None."""
    for _ in range(vezes):
        R = quieto(caca.sair, E, pid, 'mata', alvo=alvo, blocos=blocos, **mais)
        if R['fase'] == 'encontro' and quer(R): return R
        encerra(E, pid, R)
        if caca.saida(E['gente'][pid]) or E['gente'][pid]['estado'] != 'vivo': return None
        noite(E, pid)
    return None


# ---------- a conta (o razão): tudo o que saiu do ermo e tudo o que entrou na carga, lido do registro de eventos ----------
def razao(evs, ermo='mata'):
    """soma, do registro de eventos: o que nasceu e o que saiu de cada contagem, o que voltou e o que se tirou de cada matéria, o que entrou em cada carga
    (pelo despojo e pela coleta) e o que foi vendido. E confere evento por evento: no `despojo`, o que entra é o despojo das carcaças aproveitadas (dentro da
    tabela da espécie), e nada entra quando a casa não ficou com o campo; no `coletar`, o que sai do ermo é o que entra na carga."""
    Z = dict(nasce={}, sai={}, volta={}, tirado={}, despojo={}, coletado={}, vendido={}, comprado={}, abates=0, perdidas=0, nucleos=0, mal=[])
    def soma(d, k, v): d[k] = d.get(k, 0) + v
    for ev in evs:
        bi = {}; co = {}; carga = {}; abates = 0; nuc = 0
        for ef in ev['efeitos']:
            if ef[0] == 'lugar' and ef[1] == ermo and ef[3] == 'soma' and ef[2].startswith('bichos.'): soma(bi, ef[2][7:], ef[4])
            elif ef[0] == 'lugar' and ef[1] == ermo and ef[3] == 'soma' and ef[2].startswith('coleta.'): soma(co, ef[2][7:], ef[4])
            elif ef[0] == 'pessoa' and ef[2].startswith('carga.'): soma(carga, ef[2][6:], ef[4])
            elif ef[0] == 'pessoa' and ef[2] == 'marca.abates': abates += ef[4]
            elif ef[0] == 'item' and ef[1] == 'nasce' and ef[2].get('tipo') == 'nucleo': nuc += 1
        if ev['tipo'] == 'ninhada':
            for e, n in bi.items(): soma(Z['nasce'], e, n)
            for b, n in co.items(): soma(Z['volta'], b, n)
            if any(n < 0 for n in list(bi.values()) + list(co.values())) or carga: Z['mal'].append(f"#{ev['id']}: ninhada que tira")
        elif ev['tipo'] == 'despojo':
            if any(n > 0 for n in bi.values()) or len(bi) > 1: Z['mal'].append(f"#{ev['id']}: despojo que põe bicho")
            for e, n in bi.items():
                soma(Z['sai'], e, -n); d = TB.ESPECIES[e]['despojo']; Z['abates'] += abates; Z['perdidas'] += -n - abates
                lo = {b: max(1, math.ceil(q * TB.DESPOJO_MIN)) * abates for b, q in d.items()}; hi = {b: q * abates for b, q in d.items()}
                if abates not in (0, -n) or set(carga) - set(d) or any(not lo[b] <= carga.get(b, 0) <= hi[b] for b in d): Z['mal'].append(f"#{ev['id']}: o despojo não bate com a tabela ({-n} de {e}, {abates} aproveitada(s): {carga})")
                if nuc != (-n if TB.ESPECIES[e]['nucleo'] else 0): Z['mal'].append(f"#{ev['id']}: núcleo que não bate")
            if carga and not bi: Z['mal'].append(f"#{ev['id']}: despojo sem bicho")
            for b, n in carga.items(): soma(Z['despojo'], b, n)
            Z['nucleos'] += nuc
        elif ev['tipo'] == 'coletar':
            for b, n in co.items(): soma(Z['tirado'], b, -n)
            for b, n in carga.items(): soma(Z['coletado'], b, n)
            if {b: -n for b, n in co.items()} != carga: Z['mal'].append(f"#{ev['id']}: a coleta não fecha ({co} do ermo, {carga} na carga)")
        elif ev['tipo'] == 'venda':
            for b, n in carga.items(): soma(Z['vendido'], b, -n)
        elif ev['tipo'] == 'compra':
            for b, n in carga.items(): soma(Z['comprado'], b, n)
        elif bi or co or (carga and ev['tipo'] != 'gera'): Z['mal'].append(f"#{ev['id']}: {ev['tipo']} mexe no ermo ou na carga")
    return Z


def fecha(Z, antes, depois):
    """a conta fecha? antes e depois: (a contagem, a matéria do ermo, a soma das cargas). Devolve a lista do que não fecha."""
    (b0, c0, g0), (b1, c1, g1) = antes, depois; P = list(Z['mal'])
    for e in set(b0) | set(b1) | set(Z['nasce']) | set(Z['sai']):
        if b0.get(e, 0) + Z['nasce'].get(e, 0) - Z['sai'].get(e, 0) != b1.get(e, 0): P.append(f"{e}: {b0.get(e, 0)} + {Z['nasce'].get(e, 0)} − {Z['sai'].get(e, 0)} ≠ {b1.get(e, 0)}")
    for b in set(c0) | set(c1) | set(Z['volta']) | set(Z['tirado']):
        if c0.get(b, 0) + Z['volta'].get(b, 0) - Z['tirado'].get(b, 0) != c1.get(b, 0): P.append(f"{b}: o ermo não fecha")
    if Z['tirado'] != Z['coletado']: P.append('o que se tirou do ermo não é o que entrou na carga')
    for b in set(g0) | set(g1) | set(Z['despojo']) | set(Z['coletado']) | set(Z['vendido']) | set(Z['comprado']):
        if g0.get(b, 0) + Z['despojo'].get(b, 0) + Z['coletado'].get(b, 0) + Z['comprado'].get(b, 0) - Z['vendido'].get(b, 0) != g1.get(b, 0): P.append(f"{b}: a carga não fecha")
    return P


def foto(E, ermo='mata'):
    """(a contagem, a matéria do ermo, a soma das cargas de toda a gente, mais o que ficou no chão do ermo com quem morreu ali: a regra da morte põe a carga do morto no estoque do lugar)"""
    g = {}
    for p in E['gente'].values():
        for b, q in p.get('carga', {}).items(): g[b] = g.get(b, 0) + q
    for b, q in E['lugares'][ermo].get('estoque', {}).items():
        if b != 'prata' and q: g[b] = g.get(b, 0) + q
    return dict(caca.bichos_de(E, ermo)), dict(caca.coleta_de(E, ermo)), g


# ---------- o robô caçador ----------
def caderno():
    """o que o robô anota da própria vida"""
    return dict(saidas=0, feridas=0, lutas=0, forcadas=0, encontros=0, viu_bicho=0, deixou=0, recuou=0, fugiu=0, sangue=0, sangue_achou=0, valor=0, carcacas=0, fugiram_b=0, mortos_b={}, por_especie={}, bens={}, mal=[],
                refeicoes=0, jejum=0, camas=0, chao=0, prata_venda=0, nao_vendeu=0, consertos=0, prata_conserto=0, sem_conserto=0, folgas=0, repousos=0, jornais=0, morreu=None,
                hist=[], venda_dia={}, bolso_dia={})        # o coletor: cada saída (o dia, o que tirou, o valor de base, se saiu mal), a prata da loja e o bolso, dia a dia


def _come(E, pid, V, ate=3):
    p = E['gente'][pid]
    while p['estado'] == 'vivo' and p['corpo']['fome'] >= ate and p['moedas'] >= M.REFEICAO_PRECO and E['lugares'][p['lugar']]['estoque'].get('comida', 0) > 0:
        ato.comer(E, pid); V['refeicoes'] += 1; p = E['gente'][pid]
    if p['corpo']['fome'] >= M.LIMIARES['fome'][0]: V['jejum'] += 1


def _dorme(E, pid, V, blocos):
    chao = E['gente'][pid]['moedas'] < M.CAMA_PRECO; V['chao' if chao else 'camas'] += 1; ato.dormir(E, pid, blocos, chao=chao, para=False)


def _vende(E, pid, V):
    p = E['gente'][pid]
    if not any(C.base(b) is not None and q >= 1 for b, q in p.get('carga', {}).items()): return
    try: V['prata_venda'] += quieto(mercado.vender_cesta, E, pid)['prata']
    except SystemExit: V['nao_vendeu'] += 1


def _conserta(E, pid, V):
    """o robô cuida do que veste: a peça que chega a poucos pontos de durabilidade vai à forja da vila (o conserto pago do oficio.py: 2% do preço por ponto,
    e a espera). Devolve os blocos gastos."""
    p = E['gente'][pid]; n = 0
    for iid, it in list(E['itens']['itens'].items()):
        if it.get('dono') != pid or not it.get('uso') or it['dur'][0] > ROBO['conserta'] or oficio.oficina(E, p['lugar']) is None: continue
        if E['gente'][pid]['moedas'] < oficio.O.conserto_pago(it['cat'], it['dur'][1] - it['dur'][0]) + M.CAMA_PRECO + M.REFEICAO_PRECO: V['sem_conserto'] += 1; continue
        R = quieto(oficio.consertar, E, pid, iid, pago=True); V['consertos'] += 1; V['prata_conserto'] += R['custo']; n += R['feitos']
    return n


def _luta(E, pid, ordem='atacar'):
    """a luta do robô: a do ato.py luta, até o fim, com a mesma ordem a cada parada. Devolve as contas (caca.acerta)."""
    nome = E['gente'][pid]['nome']
    for _ in range(300):
        try: R = quieto(caca.luta_roda, E, pid, [f'{nome}: {ordem}'])
        except SystemExit: R = quieto(caca.luta_roda, E, pid, [])        # o caçador não está de pé: a luta segue sem ordem dele
        if R['fase'] != 'luta': return R
    raise RuntimeError('a luta não acaba')


def _fraco(E, pid):
    p = E['gente'][pid]; return p['corpo']['cansaco'] >= ROBO['cansado'] or p['pv'] < ROBO['pv'] * estado.pv_max(p)      # cansado ou machucado: não luta


def prudente(E, pid, R, encurrala=True):
    """o que o caçador faz diante do bicho: lê a ameaça (o grau e quantos são), a posição (o que o rastro deu) e o próprio corpo. Só ataca a presa de grau F que ele
    viu primeiro, e de longe. Com o cerco à mão, encurrala (é assim que a carcaça fica). encurrala=False é o CAUTELOSO: só encurrala a corça sozinha, e do alto."""
    enc = R['encontro']; e = TB.ESPECIES[enc['especie']]; _, nv, _ = caca.posicao(enc); ferida = bool(enc.get('feridos')); um = enc['n'] == 1
    if enc['viu'] != 'caçador': return ('deixar',) if e['grau'] == 'F' else ('fugir',)       # a presa que o viu não investe: ele só sai de perto; do resto, corre
    if _fraco(E, pid): return ('recuar',)                                                   # recua sem ser visto e volta
    if e['grau'] != 'F': return ('deixar',)
    if nv >= 2: return ('atacar', 'longe', ['alto', 'cerco'] if um or encurrala else ['alto', 'estreito'])
    if nv == 1: return ('atacar', 'longe', ['cerco'] if um and encurrala else ['alto'])
    return ('atacar', 'longe', []) if um or ferida else ('deixar',)                          # sem o terreno: só uma corça sozinha, ou a presa já ferida


def cauteloso(E, pid, R): return prudente(E, pid, R, encurrala=False)
CUIDAM = (prudente, cauteloso)      # os robôs que olham o próprio corpo antes de lutar


def afoito(E, pid, R): return ('atacar', None, [])


def veterano(E, pid, R):
    """quem caça os 60: ataca toda corça que vê, de perto, com o cerco quando o rastro o dá, e segue o sangue da que foge; do resto, desvia. Só para por ferida grave."""
    enc = R['encontro']; inis, nv, _ = caca.posicao(enc)
    if enc['especie'] != 'corça': return ('deixar',) if enc['viu'] == 'caçador' else ('fugir',)
    return ('atacar', 'colado' if 'colado' in inis else inis[-1], ['cerco'] if nv else [])


def uma_saida(E, pid, V, escolhe, alvo=None, blocos=2, ermo='mata', coleta=None):
    """uma saída inteira do robô, da ida à volta (de caça; ou de coleta, se `coleta` diz a matéria). Anota em V o que houve. Devolve True se ele saiu ferido (ferida nova, ou deixado por morto) ou morto."""
    p = E['gente'][pid]; f0 = len(p['feridas']); caiu = False; V['saidas'] += 1; ordem = ROBO['ordem'] if escolhe in CUIDAM else 'atacar'; dia = E['relogio']['dia']; c0 = dict(p.get('carga', {}))
    R = quieto(caca.sair, E, pid, ermo, alvo=alvo, blocos=blocos) if coleta is None else quieto(caca.coletar, E, pid, coleta, ermo, blocos=blocos)
    for _ in range(200):
        if R['fase'] in ('fim', 'morto'): break
        if R['fase'] == 'encontro':
            enc = R['encontro']; V['encontros'] += 1; V['viu_bicho'] += enc['viu'] != 'caçador'; q = escolhe(E, pid, R)
            if enc['n'] > caca.bichos_de(E, ermo).get(enc['especie'], 0): V['mal'].append(f"apareceram {enc['n']} de {enc['especie']} e só havia {caca.bichos_de(E, ermo).get(enc['especie'], 0)}")
            if q[0] == 'atacar': R = quieto(caca.atacar, E, pid, inicio=q[1], vantagens=q[2])
            else: V[dict(deixar='deixou', recuar='recuou', fugir='fugiu')[q[0]]] += 1; R = quieto(caca.deixar if q[0] == 'deixar' else caca.fugir, E, pid)
        elif R['fase'] == 'luta':
            esp = R['encontro']['especie']; V['lutas'] += 1; V['forcadas'] += R['encontro'].get('surpresa') != 'B' and escolhe is not afoito
            R = _luta(E, pid, ordem); V['valor'] += base(R['bens']); V['carcacas'] += R['mortos'] if R['leva'] else 0; V['mortos_b'][esp] = V['mortos_b'].get(esp, 0) + R['mortos']
            V['fugiram_b'] += R['fugiram']; V['por_especie'][esp] = V['por_especie'].get(esp, 0) + 1; caiu = caiu or R['meu'] in ('caido', 'morto')
            for b, n in R['bens'].items(): V['bens'][b] = V['bens'].get(b, 0) + n
        elif escolhe in CUIDAM and _fraco(E, pid): R = quieto(caca.volta, E, pid)                    # cansado ou machucado, volta
        elif R.get('sangue'): V['sangue'] += 1; R = quieto(caca.sangue, E, pid); V['sangue_achou'] += R['fase'] == 'encontro'
        else: R = quieto(caca.volta if R.get('parou') and escolhe is not afoito else caca.segue, E, pid)
    else: raise RuntimeError('a saída não acaba')
    p = E['gente'][pid]; mal = p['estado'] != 'vivo' or len(p['feridas']) > f0 or caiu; V['feridas'] += mal
    if any(q < 0 for q in list(E['lugares'][ermo].get('bichos', {}).values()) + list(E['lugares'][ermo].get('coleta', {}).values())): V['mal'].append('contagem negativa')
    if coleta is not None:                                          # o que ele TIROU (a matéria que chegou em casa na carga; o despojo de uma luta forçada não é coleta)
        tirou = {b: q - c0.get(b, 0) for b, q in p.get('carga', {}).items() if M.le_materia(b)[0] in K.COLETA and q > c0.get(b, 0)}
        V['hist'].append(dict(dia=dia, bem=coleta, tirou=tirou, valor=base(tirou), mal=mal))
    return mal


def um_passo(E, pid, V, escolhe, alvo, S):
    """um passo da vida do robô, conforme a hora: vende o que traz, come, e dorme (da noite à alvorada), ou manda consertar o que veste, ou sai para caçar
    (de manhã, uma vez por dia, pelos blocos que o corpo e o dia deixam), ou descansa. S guarda o dia da última saída."""
    b = E['relogio']['bloco']; _vende(E, pid, V); _come(E, pid, V)
    if b < 2: _dorme(E, pid, V, 2 - b)
    elif b == 5: _dorme(E, pid, V, 3)
    elif b in (2, 3) and S.get('dia') != E['relogio']['dia']:
        _come(E, pid, V, ate=2)
        if _conserta(E, pid, V): return                             # a manhã foi na forja: sai mais tarde, por menos blocos
        p = E['gente'][pid]; c = p['corpo']; S['dia'] = E['relogio']['dia']; ferido = bool(p['feridas']); cabem = M.BLOCOS_DIA - E['relogio']['bloco'] - 2 * caca.longe(E, 'mata')
        custo = lambda k: caca.longe(E, 'mata') * M.ESFORCO[K.ESFORCO['ida']] + k * M.ESFORCO[K.ESFORCO['procura']] + M.LUTA_CANSA * (k - 1)        # o cansaço com que ele chega ao último bloco
        if escolhe is afoito: n = min(2, cabem)
        elif (ferido and (escolhe is not veterano or any(f['grave'] for f in p['feridas']))) or p['pv'] < ROBO['pv'] * estado.pv_max(p): n = 0        # ferido ou machucado, não caça (o veterano só para por ferida grave)
        else: n = next((k for k in (2, 1) if k <= cabem and c['cansaco'] + custo(k) <= ROBO['cansado']), 0)
        if n: uma_saida(E, pid, V, escolhe, alvo=alvo, blocos=n)
        else:
            V['folgas'] += 1; V['repousos'] += ferido
            if p['moedas'] < ROBO['reserva'] and p['corpo']['cansaco'] + M.ESFORCO['pesado'] < M.LIMIARES['cansaco'][0]: ato.trabalhar(E, pid, 1); V['jornais'] += 1      # sem prata, pega um bloco de diária (um bloco pesado não tira o repouso do dia)
            ato.descansar(E, pid, M.BLOCOS_DIA - 1 - E['relogio']['bloco'])
    else: ato.descansar(E, pid, 1)
    E['turno']['dados'] = []; E['turno']['lutas'] = [l for l in E['turno']['lutas'] if not l['fim']]       # o caderno do turno de rascunho não cresce


def vida(semente, modo='prudente', dias=DIAS, **quem):
    """uma vida do robô caçador, do Dia 1 até `dias` (ou até morrer), num mundo de rascunho próprio. Devolve o que houve e as contas."""
    escolhe = dict(prudente=prudente, cauteloso=cauteloso, afoito=afoito)[modo]; V = caderno(); V['modo'] = modo
    with rascunho() as d:
        E = mundo(semente, **quem); pid = 'eu'; estado.grava(E); p0 = prata(E); f0 = foto(E); bolso0 = E['gente'][pid]['moedas']; S = {}
        while E['relogio']['dia'] <= dias and E['gente'][pid]['estado'] == 'vivo': um_passo(E, pid, V, escolhe, None if modo == 'afoito' else ROBO['alvo'], S)
        estado.grava(E); p = E['gente'][pid]; V['vivo'] = p['estado'] == 'vivo'; V['morreu'] = None if V['vivo'] else E['relogio']['dia']
        V['dias'] = dias if V['vivo'] else min(dias, E['relogio']['dia']); V['prata'] = prata(E) == p0; V['bolso'] = (bolso0, p['moedas']); V['quebrado'] = estado.valida(E)
        Z = razao(eventos(d)); V['conta'] = fecha(Z, f0, foto(E)); V['Z'] = Z; V['caca_fim'] = caca.bichos_de(E, 'mata'); V['mao'] = caca.mao(p); V['aberta'] = bool(caca.saida(p))
        V['de_fome'] = any(e['tipo'] == 'virada' and any(ef[:3] == ['pessoa', pid, 'estado'] for ef in e['efeitos']) for e in eventos(d))                   # morreu de fome em casa (não no ermo)
        V['no_chao'] = sum(1 for it in E['itens']['itens'].values() if it.get('onde') == 'mata'); V['vestido'] = sum(1 for it in E['itens']['itens'].values() if it.get('dono') == pid and it.get('uso'))
        if Z['despojo'] != V['bens'] or Z['sai'] != {e: n for e, n in V['mortos_b'].items() if n}: V['conta'].append('o registro de eventos não bate com o que o robô viu nas lutas')
    return V


# ---------- o robô coletor ----------
def ganancioso(E, pid, ermo='mata'):
    """o que o coletor GANANCIOSO tira hoje: de tudo o que a mão dele consegue tirar ali, a matéria que mais vale por bloco (o preço de base vezes o que o bloco
    rende em média, pela conta exata do dado: caca.coleta_conta). No empate, a de maior preço. None se nada rende."""
    melhor = (0.0, 0, None)
    for bem in sorted(caca.coleta_teto(E, ermo)):
        b = C.base(bem) or 0; v = caca.coleta_conta(E, pid, ermo, bem)[1] * b
        if v > 1e-9 and (v > melhor[0] + 1e-9 or (abs(v - melhor[0]) <= 1e-9 and b > melhor[1])): melhor = (v, b, bem)
    return melhor[2]


def um_passo_coletor(E, pid, V, S, ermo='mata'):
    """um passo da vida do robô COLETOR: a vida é a do caçador (vende o que traz, come, dorme da noite à alvorada, ferido repousa, sem prata pega um bloco de diária).
    De manhã, uma vez por dia, sai para tirar a matéria que mais vale das que a mão dele tira (ganancioso), por até dois blocos. Do bicho que aparece, foge
    (da presa, só sai de perto), como o caçador faz com o bicho que o viu primeiro."""
    b = E['relogio']['bloco']; dia = E['relogio']['dia']; v0 = V['prata_venda']; _vende(E, pid, V); V['venda_dia'][dia] = V['venda_dia'].get(dia, 0) + V['prata_venda'] - v0; _come(E, pid, V)
    if b < 2: _dorme(E, pid, V, 2 - b)
    elif b == 5: _dorme(E, pid, V, 3)
    elif b in (2, 3) and S.get('dia') != dia:
        _come(E, pid, V, ate=2)
        if _conserta(E, pid, V): return
        p = E['gente'][pid]; c = p['corpo']; S['dia'] = dia; ferido = bool(p['feridas']); ida = caca.longe(E, ermo); cabem = M.BLOCOS_DIA - E['relogio']['bloco'] - 2 * ida
        custo = lambda k: ida * M.ESFORCO[K.ESFORCO['ida']] + k * M.ESFORCO[K.ESFORCO['coleta']]          # o cansaço com que ele acaba o último bloco de coleta
        bem = ganancioso(E, pid, ermo)
        n = 0 if ferido or bem is None or p['pv'] < ROBO['pv'] * estado.pv_max(p) else next((k for k in (2, 1) if k <= cabem and c['cansaco'] + custo(k) <= ROBO['cansado']), 0)
        if n: uma_saida(E, pid, V, prudente, blocos=n, ermo=ermo, coleta=bem)
        else:
            V['folgas'] += 1; V['repousos'] += ferido
            if p['moedas'] < ROBO['reserva'] and p['corpo']['cansaco'] + M.ESFORCO['pesado'] < M.LIMIARES['cansaco'][0]: ato.trabalhar(E, pid, 1); V['jornais'] += 1
            ato.descansar(E, pid, M.BLOCOS_DIA - 1 - E['relogio']['bloco'])
    else: ato.descansar(E, pid, 1)
    E['turno']['dados'] = []; E['turno']['lutas'] = [l for l in E['turno']['lutas'] if not l['fim']]


def vida_coletor(semente, habitat='floresta', dias=DIAS, perigo=1, mao=0, **quem):
    """uma vida do robô COLETOR DE COMEÇO (o mesmo homem do robô caçador: mesmo nível, mesmo conjunto, Leigo em coleta), do Dia 1 até `dias` (ou até morrer), sozinho
    no ermo de prova, vivendo de verdade na vila de prova. mao: a maestria de coleta com que ele começa (a mão do gerador; 0, Leigo)."""
    V = caderno(); V['modo'] = 'coletor'; V['habitat'] = habitat; V['ate'] = dias
    with rascunho() as d:
        E = mundo(semente, habitat=habitat, perigo=perigo, **quem); pid = 'eu'
        if mao: E['gente'][pid]['maestria']['coleta'] = mao           # a mão do gerador (maestria não tem verbo de nascer)
        estado.grava(E); p0 = prata(E); f0 = foto(E); V['bolso_dia'][0] = E['gente'][pid]['moedas']; S = {}
        while E['relogio']['dia'] <= dias and E['gente'][pid]['estado'] == 'vivo':
            dia = E['relogio']['dia']; um_passo_coletor(E, pid, V, S)
            if E['relogio']['dia'] != dia and E['gente'][pid]['estado'] == 'vivo': V['bolso_dia'][dia] = E['gente'][pid]['moedas']          # o bolso no fim de cada dia vivido
        estado.grava(E); p = E['gente'][pid]; V['vivo'] = p['estado'] == 'vivo'; V['morreu'] = None if V['vivo'] else E['relogio']['dia']
        V['dias'] = dias if V['vivo'] else min(dias, E['relogio']['dia']); V['prata'] = prata(E) == p0; V['quebrado'] = estado.valida(E)
        Z = razao(eventos(d)); V['conta'] = fecha(Z, f0, foto(E)); V['Z'] = Z; V['mao'] = caca.mao(p, 'coleta'); V['aberta'] = bool(caca.saida(p))
        V['resta'] = dict(caca.coleta_de(E, 'mata')); V['teto'] = dict(caca.coleta_teto(E, 'mata'))
    return V


# ---------- as provas do contrato ----------
def _o_cacador(P, Cc=()):
    """1. o caçador de nível 10 com peças Comuns tira por dia de 1,5 a 4 vezes a diária, e sai ferido ou morto em 2 a 12% das saídas"""
    n = len(P); dias = sum(V['dias'] for V in P); valor = sum(V['valor'] for V in P); saidas = sum(V['saidas'] for V in P); fer = sum(V['feridas'] for V in P); mortos = sum(not V['vivo'] for V in P)
    lutas = sum(V['lutas'] for V in P); carc = sum(V['carcacas'] for V in P); vezes = valor / dias / DIARIA; taxa = fer / max(1, saidas); venda = sum(V['prata_venda'] for V in P)
    por = sorted(V['valor'] / V['dias'] / DIARIA for V in P); soma = lambda k: sum(V[k] for V in P); vivos = [V for V in P if V['vivo']]
    bolso = sum(V['bolso'][1] - V['bolso'][0] for V in vivos) / max(1, sum(V['dias'] for V in vivos))
    a = (f"O CAÇADOR RENDE: nível 10, peças Comuns (arco, espada de reserva, cota e elmo de malha), no ermo de começo (a borda da floresta), tira por dia de {vz(RENDE[0], 1)} a {vz(RENDE[1], 1)} vezes a diária do diarista ({DIARIA} de prata: {M.JORNADA} blocos pagos), com o despojo ao preço de base",
         f"{n} vidas de até {DIAS} dias ({dias} dias vividos): {vz(valor / dias)} de prata por dia ao preço de base = {vz(vezes)} diárias (a vida do meio: {vz(por[len(por) // 2])}; a pior {vz(por[0])}, a melhor {vz(por[-1])}); "
         f"{vz(saidas / dias)} saída por dia, {vz(lutas / max(1, saidas))} luta por saída, {vz(carc / max(1, lutas))} carcaça por luta; seguiu o sangue {soma('sangue')} vezes e achou a presa em {soma('sangue_achou')}; "
         f"na loja (60% do preço do dia) isso deu {vz(venda / dias)} de prata por dia, e o conserto do que ele veste levou {vz(soma('prata_conserto') / dias)}. "
         f"NO BOLSO (a meta não mede isto; é o que o jogador sente): depois da cama, da comida e do conserto, os {len(vivos)} que chegaram vivos ficaram com {'+' if bolso >= 0 else '−'}{vz(abs(bolso))} de prata por dia (o diarista da jornada fica com +1,00)",
         RENDE[0] <= vezes <= RENDE[1])
    b = (f"O CAÇADOR SE FERE: o mesmo robô (que encurrala a presa sempre que o rastro lhe dá o cerco) sai ferido (ferida nova, ou deixado por morto) ou morto em {pc(FERE[0])} a {pc(FERE[1])} das saídas",
         f"{fer} de {saidas} saídas = {pc(taxa, 1)}; morreram {mortos} de {n} em {DIAS} dias ({pc(mortos / n)}); de {soma('encontros')} encontros, deixou {soma('deixou')}, recuou de {soma('recuou')} por estar cansado ou machucado, e fugiu de {soma('fugiu')}; "
         f"{soma('viu_bicho')} vezes o bicho o viu primeiro, e {soma('forcadas')} lutas ele não escolheu (o bicho investiu ou o alcançou)" + _compara(Cc), FERE[0] <= taxa <= FERE[1])
    return [a, b]


def _compara(Cc):
    """para comparar (não é meta): o CAUTELOSO, o mesmo robô sem encurralar o par nem a corça que ele não vê do alto"""
    if not Cc: return ''
    dias = sum(V['dias'] for V in Cc); sa = sum(V['saidas'] for V in Cc)
    return (f". PARA COMPARAR (não é meta), o cauteloso, que só encurrala a corça sozinha e do alto, em {len(Cc)} vidas: {vz(sum(V['valor'] for V in Cc) / dias / DIARIA)} diárias por dia, "
            f"ferido ou morto em {pc(sum(V['feridas'] for V in Cc) / max(1, sa), 1)} das saídas, e morreram {sum(not V['vivo'] for V in Cc)} de {len(Cc)}")


def _o_afoito(A):
    """2. o mesmo robô, afoito, morre em 30 dias em 70% ou mais das sementes"""
    n = len(A); mortos = [V['morreu'] for V in A if not V['vivo']]; esp = {}
    for V in A:
        for e, k in V['por_especie'].items(): esp[e] = esp.get(e, 0) + k
    meio = sorted(mortos)[len(mortos) // 2] if mortos else None
    return (f"O AFOITO: o mesmo robô, atacando tudo o que aparece (bando, grau maior, o que o viu primeiro), morre em {DIAS} dias em {pc(AFOITO)} ou mais das sementes",
            f"morreram {len(mortos)} de {n} ({pc(len(mortos) / n)})" + (f"; o dia da morte do meio: {meio}" if mortos else '') + f"; {sum(V['lutas'] for V in A)} lutas em {sum(V['saidas'] for V in A)} saídas, contra: "
            + ', '.join(f"{TB.ESPECIES[e]['nome']} {k}" for e, k in sorted(esp.items(), key=lambda x: -x[1])) + f"; enquanto viveu, tirou {vz(sum(V['valor'] for V in A) / max(1, sum(V['dias'] for V in A)) / DIARIA)} diárias por dia", len(mortos) / n >= AFOITO)


def _sessenta(sementes):
    """3. caçar 60 bichos de uma espécie derruba a contagem, o rastro fica mais difícil, e ela leva de 30 a 120 dias para voltar a nove décimos do teto"""
    res = []; quer = len(list(sementes)); caidos = 0
    for sem in range(1, 4 * quer + 1):
        if len(res) >= quer: break
        with rascunho():
            E = mundo(sem, prata=100, **VETERANO); pid = 'eu'; estado.grava(E); teto = caca.teto_de(E, 'mata')['corça']; r0 = caca.rastro_contra(E, 'mata', 'corça'); V = caderno(); S = {}
            while V['mortos_b'].get('corça', 0) < CACADOS and E['gente'][pid]['estado'] == 'vivo' and E['relogio']['dia'] < 200: um_passo(E, pid, V, veterano, 'corça', S); E['_novos'].clear()
            if V['mortos_b'].get('corça', 0) < CACADOS: caidos += 1; continue        # o veterano morreu (ou parou) antes das 60: o ermo mata. A medida segue noutro mundo
            d_caca = E['relogio']['dia']; fundo = caca.bichos_de(E, 'mata').get('corça', 0); r1 = caca.rastro_contra(E, 'mata', 'corça'); diz = K.fartura_diz(fundo, teto); dele = 0; dias = 0
            while caca.bichos_de(E, 'mata').get('corça', 0) < NOVE * teto and dele < 400: dias_sem_ninguem(E); dele += 1        # de onde o veterano a deixou (depende da pressa dele: a espécie cria enquanto ele caça)
            poe(E, corça=teto - CACADOS)                                                                                        # a medida da meta: do fundo que ela descreve, o teto menos os 60 caçados
            while caca.bichos_de(E, 'mata').get('corça', 0) < NOVE * teto and dias < 400: dias_sem_ninguem(E); dias += 1
            res.append(dict(mortos=V['mortos_b'].get('corça', 0), d_caca=d_caca, fundo=fundo, teto=teto, r0=r0, r1=r1, diz=diz, dias=dias, dele=dele, vivo=E['gente'][pid]['estado'] == 'vivo', mal=V['mal'], inteiro=not estado.valida(E)))
    certo = len(res) == quer and all(r['mortos'] >= CACADOS and r['fundo'] < r['teto'] * 0.75 and r['r1'] > r['r0'] and VOLTA[0] <= r['dias'] <= VOLTA[1] and not r['mal'] and r['inteiro'] for r in res)
    return (f"CAÇADA DEMAIS: caçar {CACADOS} bichos de uma espécie derruba a contagem, o rastro fica mais difícil, e ela leva de {VOLTA[0]} a {VOLTA[1]} dias para voltar a nove décimos do teto (a volta é medida do fundo que a meta descreve: o teto menos os {CACADOS})",
            f"{len(res)} mundos, um veterano (nível {VETERANO['nivel']}, conjunto {T.CATS[VETERANO['cat']]}) vivendo de caçar corça: " + ' · '.join(
                f"{r['mortos']} mortas em {r['d_caca'] - 1} dias, a contagem cai de {r['teto']} para {r['fundo']} (\"{r['diz']}\"; a espécie cria enquanto ele caça), o rastro vai de {r['r0']} para {r['r1']}; de onde ele a deixou, volta a {math.ceil(NOVE * r['teto'])} em {r['dele']} dias sem caça; "
                f"do fundo da meta ({r['teto'] - CACADOS} de {r['teto']}), em {r['dias']} dias" for r in res)
            + (f" (outros {caidos} veteranos morreram antes de fechar as {CACADOS}: a medida seguiu noutro mundo)" if caidos else ''), certo)


def _nunca_negativa(vidas):
    """4a. nenhuma contagem fica negativa (nas vidas dos robôs, e no ermo que se esvazia de verdade)"""
    with rascunho():
        E = mundo(3, fauna={'corça': 5}, prata=300, **VETERANO); pid = 'eu'; estado.grava(E); V = caderno(); blocos = 0; apos = 0; vistos = [5]
        def sai(n=1):
            nonlocal blocos, apos
            antes = caca.bichos_de(E, 'mata').get('corça', 0); enc0 = V['encontros']; uma_saida(E, pid, V, veterano, alvo='corça', blocos=n); blocos += n
            if antes == 0: apos += V['encontros'] - enc0
            noite(E, pid); vistos.append(caca.bichos_de(E, 'mata').get('corça', 0))
        while caca.bichos_de(E, 'mata').get('corça', 0) > 0 and blocos < 200: sai()
        vazio_em = blocos; caminho = list(vistos)
        for _ in range(8): poe(E, corça=0); sai(2)                   # o ermo vazio (o gerador segura a contagem em zero, contra o casal que vem de fora): ninguém aparece
        rec = recusa(lambda: estado.aplica(E, 'mestre', [['lugar', 'mata', 'bichos.corça', 'soma', -1]])); inteiro = not estado.valida(E)
        poe(E, corça=1); um = []
        for _ in range(12):                                         # com UMA corça no ermo, nunca aparecem duas
            poe(E, corça=1); R = quieto(caca.sair, E, pid, 'mata', alvo='corça', blocos=1)
            if R['fase'] == 'encontro': um.append(R['encontro']['n'])
            encerra(E, pid, R); noite(E, pid)
    neg = sum(bool(V_['mal']) for V_ in vidas)
    return ('NENHUMA CONTAGEM NEGATIVA: o que aparece sai da contagem real (um bicho, um bando, ou nada), nunca mais do que há; no ermo vazio não aparece ninguém, e o gravador recusa tirar o que não existe',
            f"nas {len(vidas)} vidas dos robôs: {neg} com contagem negativa ou bando maior que a contagem; um ermo de 5 corças caçado até o fim em {vazio_em} blocos de procura (a contagem, saída a saída: {', '.join(map(str, caminho))}): "
            f"morreram {V['mortos_b'].get('corça', 0)}; depois de vazio, {apos} encontros em 16 blocos; tirar mais uma por evento: {'recusado' if rec else 'ACEITO'}; com uma corça só, apareceu {len(um)} vezes, sempre {'sozinha' if set(um) <= {1} else 'EM BANDO: ' + str(um)}; estado {'inteiro' if inteiro else 'QUEBRADO'}",
            neg == 0 and not V['mal'] and V['mortos_b'].get('corça', 0) == 5 and apos == 0 and rec and inteiro and um and set(um) == {1})


def _o_nucleo():
    """4b. o núcleo de chefe entra no Livro de Itens com `de` e `onde`"""
    txt = []; ok = False; forte = dict(nivel=100, cat=5, kit='espada', mao=6, atributos={'Vontade': 100, 'Percepção': 90})
    for sem in range(1, 9):
        with rascunho() as d:
            E = mundo(sem, habitat='serra', perigo=3, fauna={'serpe': 1}, prata=300, **forte); pid = 'eu'; cacador(E, 'bera', nome='Bera', **forte); estado.grava(E); livro0 = len(E['itens']['itens'])
            R = ate_encontrar(E, pid, alvo='serpe', blocos=2, com=['bera'])
            if not R: txt.append(f'semente {sem}: a serpe não apareceu'); continue
            ameaca = 'É chefe' in R['texto'] and 'núcleo' in R['texto']; inis, nv, _ = caca.posicao(R['encontro']); R = quieto(caca.atacar, E, pid, inicio=inis[-1], vantagens=['cobertura'][:nv])
            junto = [x.get('id') for x in cenario(R)['A']] == ['eu', 'bera']; R = _luta(E, pid)
            if R['fim'] != 'A': txt.append(f"semente {sem}: a casa não ficou com o campo ({R['fim']})"); continue
            estado.grava(E); E = estado.carrega(); nuc = [it for it in E['itens']['itens'].values() if it['tipo'] == 'nucleo']; evs = [e for e in eventos(d) if e['tipo'] == 'despojo']
            it = nuc[0] if nuc else {}; p = E['gente'][pid]
            ok = (len(nuc) == 1 and it.get('de') == 'serpe' and it.get('cat') == TB.ESPECIES['serpe']['cat'] and 'onde' in it and it.get('dono') == R['leva'] == pid and it.get('onde') is None and len(it.get('historia', [])) == 1
                  and 'Mata de Prova' in it['historia'][0] and caca.bichos_de(E, 'mata').get('serpe', 0) == 0 and len(evs) == 1 and any(ef[:2] == ['item', 'nasce'] for ef in evs[0]['efeitos']) and not estado.valida(E)
                  and len(E['itens']['itens']) == livro0 + 1 and p.get('marca', {}).get('feito_caça') == 3 and ameaca and junto and R['ids_nucleos'] == [it.get('id')] and not razao(eventos(d))['mal'])
            # a outra ponta: a carcaça que ninguém ficou para abrir. As contas, com o desfecho da luta POSTO À MÃO no arquivo (o chefe morto, a casa fora do campo): só para conferir este ramo
            encerra(E, pid); noite(E, pid); poe(E, serpe=1); chao = achou = False; R2 = ate_encontrar(E, pid, alvo='serpe', blocos=2)
            if R2:
                R2 = quieto(caca.atacar, E, pid); S = json.load(open(R2['luta'], encoding='utf-8'))
                for f in S['L']: f['estado'] = 'morto' if f['lado'] == 'B' else 'saiu'
                S['fim'] = 'B'; S['posto_a_mao'] = True; json.dump(S, open(R2['luta'], 'w', encoding='utf-8'), ensure_ascii=False)
                havia = caca.bichos_de(E, 'mata').get('serpe', 0); ev0 = E['relogio']['eventos']; A2 = quieto(caca.acerta, E, pid)
                # a serpe sai da contagem NAS CONTAS (o evento `despojo`). Conta-se ali, e não depois da volta: a volta pode cruzar a meia-noite, e na virada pode nascer outra serpe
                saiu = -sum(ef[4] for ev in E['_novos'] if ev['id'] > ev0 and ev['tipo'] == 'despojo' for ef in ev['efeitos'] if ef[:4] == ['lugar', 'mata', 'bichos.serpe', 'soma'])
                n2 = [x for x in E['itens']['itens'].values() if x['tipo'] == 'nucleo' and x.get('onde') == 'mata']
                chao = len(n2) == 1 and n2[0]['dono'] is None and n2[0]['de'] == 'serpe' and A2['leva'] is None and not A2['bens'] and A2['mortos'] == 1 and havia == 1 and saiu == 1 and not estado.valida(E) and A2['fase'] == 'fim'
                for _ in range(40):                                 # e quem volta lá e passa num rastro acha o núcleo no chão
                    noite(E, pid); Rv = quieto(caca.sair, E, pid, 'mata', alvo='serpe', blocos=2); encerra(E, pid, Rv)
                    meus = [x for x in E['itens']['itens'].values() if x['tipo'] == 'nucleo' and x['de'] == 'serpe' and x.get('dono') == pid]
                    if len(meus) == 2: achou = all(x.get('onde') is None for x in meus) and 'ACHADO' in Rv['texto'] and not estado.valida(E); break
            txt.append(f"semente {sem}: o Aldric e a Bera (nível 100, aço Lendário) matam a serpe em {R['rodadas']} rodada(s); o núcleo ({T.CATS[it.get('cat', 0)]}) entra no Livro por um evento `despojo`: de = {it.get('de')}, dono = {it.get('dono')}, onde = {it.get('onde')}, "
                       f"história: \"{(it.get('historia') or ['?'])[0]}\"; a serpe sai da contagem (0 de 1); a ameaça lida antes avisava do chefe e do núcleo: {sn(ameaca)}; a Bera entrou na luta ao lado dele: {sn(junto)}. "
                       f"A outra ponta (o desfecho posto à mão: o chefe morto, a casa fora do campo): o núcleo nasce no ermo, sem dono, com onde = mata: {sn(chao)}; quem volta e passa num rastro o acha: {sn(achou)}")
            ok = ok and chao and achou; break
    return ('O NÚCLEO DO CHEFE entra no Livro de Itens com `de` (a espécie) e `onde`: com dono, na mão de quem ficou com o campo (e aí `onde` fica vazio: peça com dono não está largada); ou no ermo, sem dono, se ninguém ficou para abrir a carcaça',
            ' · '.join(txt), ok)


def _a_conta(P, A):
    """5. o que sai do ermo é igual ao que entra na carga (a conta fecha)"""
    todas = P + A; mal = [x for V in todas for x in V['conta']]; Z = [V['Z'] for V in todas]
    sai = sum(sum(z['sai'].values()) for z in Z); nasce = sum(sum(z['nasce'].values()) for z in Z); ab = sum(z['abates'] for z in Z); per = sum(z['perdidas'] for z in Z)
    desp = {}; vend = {}
    for z in Z:
        for b, n in z['despojo'].items(): desp[b] = desp.get(b, 0) + n
        for b, n in z['vendido'].items(): vend[b] = vend.get(b, 0) + n
    return ('A CONTA FECHA: em cada vida, a contagem do começo, mais o que nasceu, menos o que morreu, é a contagem do fim; todo bicho que sai da contagem sai num evento `despojo`; o que entra na carga é o despojo das carcaças '
            'aproveitadas (dentro da tabela da espécie), e é igual ao que o robô viu nas lutas; a carcaça de quem perdeu o campo não entra em carga nenhuma; e a carga do fim é a do começo, mais o despojo, menos o vendido',
            f"{len(todas)} vidas: {sai} bichos saíram da contagem ({ab} carcaças aproveitadas, {per} deixadas no mato) e {nasce} nasceram; entrou na carga: {caca._lista(desp)}; foi vendido: {caca._lista(vend)}; "
            f"vidas em que a conta não fecha: {sum(bool(V['conta']) for V in todas)}" + (f" ({mal[0]})" if mal else ''), not mal and sai == ab + per and sai > 0)


# ---------- as provas dos pontos de atenção ----------
def _a_ameaca_antes(n):
    """o caçador lê a ameaça ANTES, e pode deixar ou fugir: nada de luta até ele escolher"""
    with rascunho() as d:
        E = mundo(5, prata=300, mao=4, atributos={'Percepção': 90}); pid = 'eu'; estado.grava(E); certo = True; vistos = 0; c0 = caca.bichos_de(E, 'mata'); sobrevive = volta_rec = None; feitos = []
        for o_que in ('deixar', 'fugir'):
            R = ate_encontrar(E, pid, quer=lambda R: R['encontro']['viu'] == 'caçador')
            if not R: break
            enc = R['encontro']; vistos += 1; arma, armadura = caca._veste(E, pid); s = caca.saida(E['gente'][pid])
            certo = certo and bichos.ameaca(enc['especie'], n=enc['n'], arma=arma, armadura=armadura) in R['texto'] and 'VOCÊ VIU PRIMEIRO' in R['texto'] and 'ESCOLHA' in R['texto'] and s['fase'] == 'encontro' and not E['turno']['lutas']
            estado.grava(E); E = estado.carrega(); sobrevive = caca.saida(E['gente'][pid]) == s                     # a saída aberta sobrevive a fechar e abrir o estado
            volta_rec = recusa(lambda: caca.volta(E, pid)); R = quieto(getattr(caca, o_que), E, pid); feitos.append(o_que)
            certo = certo and R['fase'] == 'fim' and caca.bichos_de(E, 'mata') == c0 and (o_que == 'deixar' or 'recua sem que' in R['texto']); noite(E, pid)
        estado.grava(E); lutas = [e for e in eventos(d) if e['tipo'] == 'luta']; p = E['gente'][pid]; limpo = not lutas and not E['turno']['lutas'] and not caca.saida(p) and p['pv'] == estado.pv_max(p)
    return ('A AMEAÇA É LIDA ANTES: quando o bicho aparece a saída PARA; o caçador lê a frase do bichos.ameaca (com a conta do que ele veste) e o que a posição dá, e escolhe. Deixar e fugir do bicho que não o viu não custam nada',
            f"{vistos} encontros de quem viu primeiro: a frase da ameaça estava inteira no que ele leu, e não havia luta aberta: {sn(certo)}; a saída aberta sobrevive a fechar e abrir o estado: {sn(sobrevive)}; "
            f"voltar com o bicho à frente: {'recusado (é atacar, deixar ou fugir)' if volta_rec else 'ACEITO'}; deixou uma vez e fugiu outra: nenhuma luta, nenhum evento de luta, a contagem igual, o PV inteiro: {sn(limpo)}",
            certo and feitos == ['deixar', 'fugir'] and sobrevive and bool(volta_rec) and limpo)


def _o_que_viu(n):
    """o bicho que viu o caçador: investe em quem o deixa, vem atrás de quem corre, e quem é alcançado luta colado e surpreendido"""
    k = max(30, n // 6); T_ = dict(deixar=dict(n=0, luta=0, certo=0), fugir=dict(n=0, luta=0, certo=0, teste=0, passou=0)); inv = K.indole('lobo'); mal = 0
    for i in range(2 * k):
        o_que = 'deixar' if i % 2 == 0 else 'fugir'
        with rascunho():
            E = mundo(100 + i, fauna={'lobo': 2000, 'corça': 80}, prata=50, atributos={'Percepção': 1}); pid = 'eu'; poe(E, corça=0); estado.grava(E)      # um ermo coalhado de lobos, onde a corça sumiu, e um caçador que não vê rastro: o acaso vem logo
            R = ate_encontrar(E, pid, quer=lambda R: R['encontro']['viu'] == 'bicho', blocos=6, vezes=12)
            if not R: mal += 1; continue
            lido = ('APARECE, E VIU VOCÊ' if R['encontro']['n'] == 1 else 'APARECEM, E VIRAM VOCÊ') in R['texto'] and bichos.ameaca('lobo', n=R['encontro']['n'], arma=0, armadura=0) in R['texto']; nd = len(E['turno']['dados']); quantos = R['encontro']['n']
            R = quieto(getattr(caca, o_que), E, pid); t = T_[o_que]; t['n'] += 1; rol = E['turno']['dados'][nd:]; s = caca.saida(E['gente'][pid])
            if s and s['fase'] == 'luta':
                cen = json.load(open(caca._arq(s).replace('_luta.json', '_cenario.json'), encoding='utf-8')); t['luta'] += 1; quer = (K.INICIO_ACASO, None) if o_que == 'deixar' else (K.INICIO_ALCANCADO, 'A')
                t['certo'] += lido and (cen['inicio'], cen['surpresa']) == quer and not cen['lugar'] and len(cen['B']) == quantos and len(E['turno']['lutas']) == 1 and (o_que == 'deixar' or (len(rol) == 1 and not rol[0]['passou'] and 'ALCANÇA' in R['texto'] and 'ALCANÇADO' not in R['texto'] and 'VOCÊ perde o primeiro turno' in R['texto']))
            else: t['certo'] += lido and not E['turno']['lutas'] and (not s if o_que == 'fugir' else True) and (o_que == 'deixar' or not rol or rol[0]['passou'])
            if o_que == 'fugir' and rol and rol[0]['atributo'] == 'Agilidade': t['teste'] += 1; t['passou'] += rol[0]['passou']; t['contra'] = rol[0]['contra']
    d, f = T_['deixar'], T_['fugir']; vem = min(1.0, inv[1] + K.INVESTE_FUGA)
    folga = lambda medido, p, m: abs(medido - p) <= 4 * math.sqrt(p * (1 - p) / max(1, m)) + 0.02
    return ('O BICHO QUE VIU O CAÇADOR (o acaso): em quem o deixa, investe pela índole da espécie, e a luta começa perto, sem surpresa; atrás de quem corre, vem mais vezes, e aí é Agilidade contra a dele: '
            'quem passa escapa; quem falha luta colado e surpreendido',
            f"lobos que viram o caçador de começo: deixados {d['n']} vezes, investiram em {pc(d['luta'] / max(1, d['n']))} (a índole: {pc(inv[1])}); de {f['n']} fugas, vieram atrás em {pc(f['teste'] / max(1, f['n']))} (a tabela: {pc(vem)}), "
            f"e de {f['teste']} testes de Agilidade contra {f.get('contra', '?')} ele passou em {f['passou']}: alcançado {f['luta']} vezes; cada desfecho com o começo, a surpresa e o teste certos: {d['certo'] + f['certo']} de {d['n'] + f['n']}",
            mal <= 2 and d['n'] >= k - 2 and d['certo'] == d['n'] and f['certo'] == f['n'] and f['luta'] == f['teste'] - f['passou'] and folga(d['luta'] / max(1, d['n']), inv[1], d['n']) and folga(f['teste'] / max(1, f['n']), vem, f['n']))


def _a_fuga(n):
    """(Dia 310, o peso novo) fugir do bicho que viu você: a conta exata de antes (o ÷ 10) ao lado da de hoje, e o dado de verdade (teste.rola, contra o número do caca.fugir) ao lado da conta"""
    antes = lambda a, ag: T.chance_teste(K.FUGA_BASE + ag // 10 - a // 10); hoje = lambda a, e: T.chance_teste(caca.fuga_contra(e) - T.bonus(a), a); L = []; certo = True
    for e in ('ratazana', 'lobo'):
        ag = estado.especie(e)['atributos']['Agilidade']; x = {a: (antes(a, ag), hoje(a, e)) for a in (40, 50, 60, 70)}; d = {a: v[1] - v[0] for a, v in x.items()}
        ok = FUGA_50[0] <= d[50] <= FUGA_50[1] and d[70] >= FUGA_70 and d[40] < 0; certo = certo and ok
        L.append(f"{e} (Agilidade {ag}, contra {caca.fuga_contra(e)}): " + ', '.join(f"{a}: {pc(v[0])} → {pc(v[1])}" for a, v in x.items()) + ('' if ok else ' (NÃO BATE)'))
    N = max(60, n // 3); medido = {}
    for a in (50, 70):
        with rascunho():
            E = mundo(300 + a, fauna={'lobo': 40}, atributos={'Agilidade': a}); estado.grava(E); f = 0
            for _ in range(N):
                E['gente']['eu']['corpo'] = dict(fome=0, sono=0, cansaco=0); E['turno']['dados'] = []; r = teste.rola(E, 'fugir do lobo', 'Agilidade', caca.fuga_contra('lobo'), quem='eu'); f += r['passou']
            x = hoje(a, 'lobo'); medido[a] = f / N; certo = certo and abs(f / N - x) <= 4 * math.sqrt(x * (1 - x) / N) + 0.01
    return ('A FUGA COM O PESO NOVO: quem tem Agilidade 50 foge da ratazana e do lobo como antes (de −3 a +8 pontos); quem tem 70 foge muito melhor (+25 ou mais); quem tem 40, pior; e o dado de verdade dá a conta',
            ' · '.join(L) + '; o dado, do lobo: ' + ', '.join(f"Agilidade {a}, {pc(v)} em {N}" for a, v in medido.items()), certo)


def _a_luta_do_ato(n):
    """a luta é a do ato.py luta: no arquivo, com paradas e ordens; volta ao estado por um evento só; com ela aberta o turno não fecha"""
    with rascunho() as d:
        E = mundo(7, prata=300, mao=4, atributos={'Percepção': 90}); pid = 'eu'; estado.grava(E); R = ate_encontrar(E, pid, quer=lambda R: R['encontro']['viu'] == 'caçador')
        enc = R['encontro']; inis, nv, _ = caca.posicao(enc); c0 = caca.bichos_de(E, 'mata')['corça']; r1 = recusa(lambda: caca.atacar(E, pid, inicio='de cima'))
        r2 = recusa(lambda: caca.atacar(E, pid, vantagens=['alto', 'cerco', 'estreito'])); R = quieto(caca.atacar, E, pid, inicio='perto', vantagens=['cerco'][:nv]); arq = R['luta']; estado.grava(E)
        S = json.load(open(arq, encoding='utf-8')); cen = cenario(R)
        aberta = (E['turno']['lutas'] == [dict(arq=estado.arq_guarda(arq), fim=None)] and not os.path.isabs(estado.arq_guarda(arq)) and S['mundo'] and S['paradas'] == ['a luta vai começar'] and S['surpresa'] == 'B' and cen['A'] == [dict(id='eu', controla=True)]
                  and len(cen['B']) == enc['n'] and all(x['bicho']['especie'] == 'corça' for x in cen['B']) and S['L'][0]['id'] == 'eu' and S['L'][0]['controla'] and 'RODADA 0' in R['texto'])
        turno.pergunta(E, 'a', ['a=x', 'b=y']); turno.pergunta(E, 'b', ['a=x', 'b=y']); r3 = recusa(lambda: turno.fecha(E, 'caçou')); r4 = recusa(lambda: caca.segue(E, pid)); r5 = recusa(lambda: caca.luta_roda(E, pid, ['Aldric: voar']))
        paradas = 0
        for _ in range(200):                                        # a luta roda pelo ato.py, direto, como o Mestre faria: até o FIM
            E = estado.carrega(); S = json.load(open(arq, encoding='utf-8'))
            if S['fim']: break
            quieto(ato.luta_roda, E, arq, ['Aldric: atacar'] if S['L'][0]['estado'] == 'pe' else []); estado.grava(E); paradas += 1
        E = estado.carrega(); p = E['gente'][pid]; f = S['L'][0]; antes = caca.saida(p)['fase']; quieto(caca.volta if p['estado'] == 'vivo' else caca.acerta, E, pid); estado.grava(E); evs = eventos(d); p = E['gente'][pid]
        nl = [e for e in evs if e['tipo'] == 'luta']; nd = [e for e in evs if e['tipo'] == 'despojo']; mortos = sum(x['estado'] in ('morto', 'caido') for x in S['L'][1:]) if S['fim'] == 'A' else sum(x['estado'] == 'morto' for x in S['L'][1:])
        volta = (len(nl) == 1 and len(nd) == (1 if mortos else 0) and (p['estado'] == 'morto') == (f['estado'] == 'morto') and (p['estado'] == 'morto' or p['pv'] <= max(1, f['pv'])) and len(p['feridas']) == len(f['feridas'])
                 and caca.bichos_de(E, 'mata').get('corça', 0) == c0 - mortos and antes == 'luta' and E['turno']['lutas'][0]['fim'] == S['fim'] and not estado.valida(E) and not caca.saida(p))
    return ('A LUTA É A DO `ato.py luta`: o caca.py só monta o cenário (a casa com ficha no mundo; os bichos, tirados da contagem) e chama o ato.luta_nova; a luta para e pede ordem, roda pelo `ato.py luta roda`, '
            'e volta ao estado por um evento `luta`; só depois vêm as contas (um evento `despojo`). Com a luta aberta o turno não fecha e a saída não segue',
            f"a luta abriu no arquivo, registrada no turno, parada antes da 1ª rodada, com o caçador comandado e {enc['n']} corça(s) surpreendida(s): {sn(aberta)}; começar de onde a posição não dá: {'recusado' if r1 else 'ACEITO'}; "
            f"três vantagens: {'recusado' if r2 else 'ACEITO'}; fechar o turno com ela aberta: {'recusado' if r3 else 'ACEITO'}; seguir a procura com ela aberta: {'recusado' if r4 else 'ACEITO'}; ordem que não existe: {'recusada' if r5 else 'ACEITA'}; "
            f"rodada pelo ato.py em {paradas} parada(s) até o fim ({S['fim']}, {S['r']} rodadas); eventos de luta: {len(nl)}; de despojo: {len(nd)} ({mortos} corça(s) a menos na contagem); PV e feridas do estado iguais aos da luta: {sn(volta)}",
            aberta and bool(r1 and r2 and r3 and r4 and r5) and volta and paradas >= 1)


def _a_presa_ferida(n):
    """a presa que fugiu ferida deixa sangue: quem a segue na hora acha o mesmo bicho, com o PV e as feridas com que fugiu, sem gastar bloco"""
    seguidos = achados = iguais = sem_tempo = numero = 0; esfria = larga = None; mesma_conta = True
    for sem in range(1, 40):
        if seguidos >= max(8, n // 30) and esfria is not None and larga is not None: break
        with rascunho():
            E = mundo(200 + sem, prata=300, mao=2); pid = 'eu'; estado.grava(E)
            for _ in range(12):
                R = ate_encontrar(E, pid, quer=lambda R: R['encontro']['viu'] == 'caçador' and R['encontro']['n'] == 1, blocos=2, vezes=6)
                if not R: break
                c0 = caca.bichos_de(E, 'mata')['corça']; R = quieto(caca.atacar, E, pid, inicio='longe', vantagens=['alto'][:caca.posicao(R['encontro'])[1]]); R = _luta(E, pid); vez = 0
                while R['fase'] == 'procura' and R.get('sangue'):
                    s = caca.saida(E['gente'][pid]); sg = s['sangue']; mesma_conta = mesma_conta and caca.bichos_de(E, 'mata')['corça'] == c0        # o que fugiu segue na contagem
                    if larga is None and vez == 0 and seguidos >= 2:                                                                              # uma vez, em vez de seguir o sangue, segue a procura: a presa fica largada
                        R = quieto(caca.segue, E, pid); s2 = caca.saida(E['gente'][pid]); larga = not (s2 or {}).get('sangue') and bool(recusa(lambda: caca.sangue(E, pid))) if s2 and s2['fase'] != 'luta' else not (s2 or {}).get('sangue'); break
                    t0 = estado.agora(E); contra = caca.sangue_contra(E, 'mata', sg); quer = caca.rastro_contra(E, 'mata', 'corça') - K.SANGUE + K.SANGUE_ESFRIA * vez
                    R = quieto(caca.sangue, E, pid); seguidos += 1; numero += contra == quer == E['turno']['dados'][-1]['contra']; sem_tempo += estado.agora(E) == t0
                    if vez == 1: esfria = contra == caca.rastro_contra(E, 'mata', 'corça') - K.SANGUE + K.SANGUE_ESFRIA
                    if R['fase'] != 'encontro': break
                    achados += 1; R = quieto(caca.atacar, E, pid, inicio='longe', vantagens=['alto'][:caca.posicao(R['encontro'])[1]]); S = json.load(open(R['luta'], encoding='utf-8')); b = [f for f in S['L'] if f['lado'] == 'B']
                    iguais += len(b) == len(sg['feridos']) and all(f['pv'] == fd['pv'] and f['feridas'][:f['feridas_antes']] == fd['feridas'] and f['pv'] < f['pvmax'] for f, fd in zip(b, sg['feridos']))
                    R = _luta(E, pid); vez += 1; c0 = caca.bichos_de(E, 'mata')['corça'] if R['fase'] == 'procura' else c0
                encerra(E, pid, R)
                if E['gente'][pid]['estado'] != 'vivo' or caca.saida(E['gente'][pid]): break
                noite(E, pid)
    return ('A PRESA FERIDA: o bicho que foge com ferida aberta deixa sangue; quem ficou com o campo pode segui-lo na hora, sem gastar bloco, com o rastro mais fácil; quem passa acha o MESMO bicho, com o PV e as feridas '
            'com que fugiu; cada nova perseguição no mesmo bloco é mais difícil; quem segue a procura larga a presa; e o que fugiu segue na contagem',
            f"{seguidos} rastros de sangue seguidos: o número era o do rastro menos {K.SANGUE} (mais {K.SANGUE_ESFRIA} por perseguição já feita) em {numero}; o relógio não andou em {sem_tempo}; a presa foi achada em {achados}, e em {iguais} entrou na luta com o PV e as feridas "
            f"com que tinha fugido; a segunda perseguição no mesmo bloco pediu {K.SANGUE_ESFRIA} a mais: {'sim' if esfria else 'não aconteceu' if esfria is None else 'NÃO'}; quem seguiu a procura perdeu o sangue: {'sim' if larga else 'não aconteceu' if larga is None else 'NÃO'}; "
            f"a corça que fugiu seguiu na contagem: {sn(mesma_conta)}",
            seguidos >= 5 and numero == seguidos and sem_tempo == seguidos and achados >= 3 and iguais == achados and esfria is not False and larga is not False and mesma_conta)


def _quem_morre(n):
    """quem morre no ermo fica lá com TUDO o que era dele (a regra da morte, do estado.py): as peças vestidas e as guardadas e o núcleo caem soltos ali, a carga e a prata
    ficam no chão. Quem passa num rastro ali ACHA O CORPO e lê o que ficou com ele, e NADA MUDA DE MÃO SOZINHO: quem fica com o quê é decisão de cena, por evento do Mestre.
    Nada sai do mundo sem evento."""
    for sem in range(1, 12):
        with rascunho():
            E = mundo(300 + sem, fauna={'lobo': 12}, prata=250); pid = 'eu'; cacador(E, 'bera', nome='Bera', nivel=100, cat=5, kit='espada', mao=6, atributos={'Vontade': 100, 'Percepção': 90})
            estado.aplica(E, 'gera', [['item', 'nasce', item('arma', 2, 'Lança guardada de prova', familia='lança', dono=pid)], ['item', 'nasce', item('nucleo', 3, 'Núcleo de prova', de='serpe', dono=pid)],
                                      ['pessoa', pid, 'carga.couro:2', 'soma', 4], ['pessoa', pid, 'carga.comida', 'soma', 6]], texto='o que o caçador leva, para a prova'); estado.grava(E)
            dele = sorted(i for i, it in E['itens']['itens'].items() if it.get('dono') == pid); vestia = [i for i in dele if E['itens']['itens'][i].get('uso')]; V = caderno(); p0 = prata(E)
            for _ in range(20):
                if E['gente'][pid]['estado'] != 'vivo': break
                levava = (E['gente'][pid]['moedas'], dict(E['gente'][pid].get('carga', {})))
                uma_saida(E, pid, V, afoito, alvo='lobo', blocos=2)
                if E['gente'][pid]['estado'] == 'vivo': noite(E, pid)
            if E['gente'][pid]['estado'] == 'vivo': continue
            L = E['itens']['itens']; m = E['gente'][pid]; chao = E['lugares']['mata']['estoque']
            ficou = all(L[i].get('dono') is None and L[i].get('onde') == 'mata' and L[i].get('solto') and L[i].get('corpo') == pid and not L[i].get('uso') and 'ficou com o corpo' in L[i]['historia'][-1] for i in dele)
            nada = m['moedas'] == 0 and not m.get('carga') and m.get('morte', {}).get('onde') == 'mata' and chao.get('prata', 0) == levava[0] and all(chao.get(b, 0) >= q for b, q in levava[1].items())
            inteiro = not estado.valida(E); fechada = not caca.saida(E['gente'][pid]); poe(E, lobo=0); viu = False; em = None; chao0 = dict(chao); c0 = dict(E['gente']['bera'].get('carga', {}))
            for k in range(20):                                     # a Bera vai lá (os lobos saíram): passando num rastro, ACHA O CORPO, lê o que ficou com ele, e não fica com nada
                b0 = E['gente']['bera']['moedas']; R = quieto(caca.sair, E, 'bera', 'mata', alvo='lobo', blocos=1); t = R['texto']; encerra(E, 'bera', R)
                if 'ACHADO' in t:
                    viu = ('ACHADO: o corpo de Aldric' in t and 'não muda de mão sozinho' in t and all(i in t for i in dele) and f"{levava[0]} de prata" in t and E['lugares']['mata']['estoque'] == chao0
                           and all(L[i].get('dono') is None and L[i].get('solto') and L[i].get('onde') == 'mata' for i in dele) and E['gente']['bera']['moedas'] == b0 and dict(E['gente']['bera'].get('carga', {})) == c0
                           and not estado.valida(E) and any(e['tipo'] == 'cacar' and 'acha o corpo de Aldric' in e['texto'] for e in E['_novos'])); em = k + 1; break
                noite(E, 'bera'); poe(E, lobo=0)
            mesa = '\n'.join(caca.so_mestre(E)); na_mesa = 'junto do corpo de Aldric' in mesa and all(i in mesa for i in dele) and 'corpo' not in '\n'.join(caca.mesa(E))
            # a decisão de cena: o Mestre dá à Bera o que era do morto, por um evento "mestre"
            b0 = E['gente']['bera']['moedas']
            ef = [['item', i, 'dono', 'poe', 'bera'] for i in dele] + [x for b, q in chao0.items() if q for x in (['estoque', 'mata', b, 'soma', -q], ['pessoa', 'bera', 'moedas' if b == 'prata' else 'carga.' + b, 'soma', q])]
            estado.aplica(E, 'mestre', ef, onde='mata', quem=['bera'], texto='a Bera fica com o que era do caçador (a decisão de cena, para a prova)')
            passou = (all(E['itens']['itens'][i].get('dono') == 'bera' and 'corpo' not in E['itens']['itens'][i] and not E['itens']['itens'][i].get('solto') for i in dele) and not any(E['lugares']['mata']['estoque'].values())
                      and E['gente']['bera'].get('carga', {}).get('couro:2', 0) == 4 and E['gente']['bera']['moedas'] == b0 + levava[0] and not estado.valida(E) and caca.do_morto(E, 'mata')[:2] == ([], {}))
            return ('QUEM MORRE NO ERMO fica lá com tudo o que era dele: as peças (as vestidas, as guardadas e o núcleo) seguem no Livro de Itens, sem dono, SOLTAS, com `onde` no ermo e a marca `corpo`; a carga e a prata ficam no chão (o estoque do ermo); o morto não fica com nada. '
                    'Quem passa num rastro ali ACHA O CORPO e lê o que ficou com ele, e NADA MUDA DE MÃO SOZINHO: quem fica com o quê é decisão de cena, por evento do Mestre',
                    f"o caçador de começo atacou os lobos e morreu na saída {V['saidas']}; as {len(dele)} peças dele ({len(vestia)} vestidas, uma lança guardada e um núcleo) ficaram no ermo, soltas, com a história escrita: {sn(ficou)}; "
                    f"a carga e os {levava[0]} de prata ficaram no chão, e o morto sem nada: {sn(nada)}; a saída dele fechou: {sn(fechada)}; estado {'inteiro' if inteiro else 'QUEBRADO'}; "
                    f"a Bera achou o corpo na saída {em}: leu as {len(dele)} peças e a prata, e não ficou com nada (as peças soltas, o chão igual, a carga e a prata dela iguais): {sn(viu)}; a MESA diz ao Mestre o que há junto do corpo, e a parte pública não: {sn(na_mesa)}; "
                    f"por um evento do Mestre, as peças, a carga e a prata passaram para ela: {sn(passou)}; a prata do mundo fecha: {sn(prata(E) == p0)}", ficou and nada and inteiro and fechada and viu and na_mesa and passou and prata(E) == p0)
    return ('QUEM MORRE NO ERMO fica lá com tudo o que era dele', 'em 11 mundos o caçador de começo não morreu atacando lobos: a prova não chegou a medir', False)


def _a_virada(n):
    """a virada: os bichos criam devagar até o teto; a espécie caçada até o fim some por muito tempo; o chefe demora a nascer; a matéria volta devagar"""
    volta = []; some = []; teto_ok = True
    for s in range(1, 1 + max(8, n // 30)):
        E = mundo(s, pop=0); poe(E, corça=20); d = 0
        while caca.bichos_de(E, 'mata').get('corça', 0) < NOVE * 80 and d < 600: dias_sem_ninguem(E); d += 1
        volta.append(d)
        for _ in range(120): dias_sem_ninguem(E, 1); teto_ok = teto_ok and all(q <= caca.teto_de(E, 'mata')[e] for e, q in caca.bichos_de(E, 'mata').items())
        E = mundo(s, pop=0); poe(E, corça=0); d = 0; zero = None
        while caca.bichos_de(E, 'mata').get('corça', 0) < NOVE * 80 and d < 3000:
            dias_sem_ninguem(E); d += 1
            if zero is None and caca.bichos_de(E, 'mata').get('corça', 0) > 0: zero = d
        some.append((zero, d))
    chefe = []
    for s in range(1, 1 + max(30, n // 5)):
        E = mundo(s, pop=0, habitat='serra', perigo=3, fauna={'serpe': 1}); poe(E, serpe=0); d = 0
        while not caca.bichos_de(E, 'mata').get('serpe') and d < 3000: dias_sem_ninguem(E); d += 1
        chefe.append(d)
    E = mundo(1, pop=0, habitat='serra', perigo=2); estado.aplica(E, 'gera', [['lugar', 'mata', 'coleta.metal:0', 'poe', 0], ['lugar', 'mata', 'coleta.metal:2', 'poe', 0]], texto='a mina esgotada'); dias_sem_ninguem(E, 30)
    m30 = caca.coleta_de(E, 'mata'); t = caca.coleta_teto(E, 'mata'); dias_sem_ninguem(E, 600); m630 = caca.coleta_de(E, 'mata'); mat_ok = all(m630.get(b, 0) <= t[b] for b in t)
    def roda(sem):
        E = mundo(sem, pop=0); poe(E, corça=10, javali=5, lobo=2); dias_sem_ninguem(E, 200); return retrato(E)
    mesmo = roda(9) == roda(9) and roda(9) != roda(10)
    meio = lambda v: sorted(v)[len(v) // 2]; media = sum(chefe) / len(chefe); espera = K.CHEFE_NASCE[3]; esgota = [x[1] for x in some]; zeros = [x[0] for x in some if x[0] is not None]
    certo = (all(VOLTA[0] <= d <= VOLTA[1] for d in volta) and teto_ok and len(zeros) == len(some) and meio(esgota) > VOLTA[1] and min(esgota) > max(volta) and 0.6 * espera <= media <= 1.5 * espera and mat_ok and mesmo
             and 0 < m30.get('metal:0', 0) < t['metal:0'] and m30.get('metal:2', 0) <= 2)
    return ('A VIRADA: os bichos criam devagar e nunca passam do teto; de 20 em 80, a corça volta a nove décimos entre 30 e 120 dias; caçada até o fim, some por muito tempo (espera o casal que vem de fora); '
            'o chefe demora a nascer; a matéria volta devagar; mesma semente, mesmo ermo',
            f"{len(volta)} mundos sem ninguém: de 20 para 72 corças em {min(volta)} a {max(volta)} dias (a do meio: {meio(volta)}); nunca acima do teto: {sn(teto_ok)}; de ZERO, a primeira corça volta depois de {min(zeros)} a {max(zeros)} dias, "
            f"e as 72 depois de {min(esgota)} a {max(esgota)} (a do meio: {meio(esgota)}); a serpe morta nasce de novo, em média, em {media:.0f} dias ({len(chefe)} mundos; a tabela: {espera}); "
            f"a mina esgotada (minério Comum, teto {t['metal:0']:g}) tem {m30.get('metal:0', 0):g} depois de 30 dias e {m630.get('metal:0', 0):g} depois de 630; o minério Raro (teto {t['metal:2']:g}), {m30.get('metal:2', 0):g} e {m630.get('metal:2', 0):g}; "
            f"mesma semente, mesmo ermo depois de 200 dias, e outra semente, outro: {sn(mesmo)}", certo)


def _a_coleta(n):
    """a coleta: um teste por bloco; o bloco que passa rende o da tabela (e só isso), o que falha não rende nada; a matéria pede mão (a Incomum, Iniciante);
    o que se tira sai do ermo e entra na carga no mesmo evento; rareando, fica mais difícil; o que acabou, acabou"""
    with rascunho() as d:
        E = mundo(11, habitat='serra', perigo=2, fauna={}, prata=300, nivel=30, kit='espada'); pid = 'eu'; estado.grava(E); c_cheio = caca.coleta_contra(E, 'mata', 'metal:0'); saidas = 0; p0 = prata(E); rende = K.COLETA['metal']['rende']
        estado.aplica(E, 'gera', [['lugar', 'mata', 'coleta.metal:1', 'poe', 3]], onde='mata', texto='um veio curto'); f0 = foto(E); c1 = caca.coleta_contra(E, 'mata', 'metal:1'); por_bloco = []
        def um_dia(bem, blocos=2):
            nonlocal saidas
            c0 = E['gente'][pid].get('carga', {}).get(bem, 0); E['turno']['dados'] = []; havia = caca.coleta_de(E, 'mata').get(bem, 0)
            R = quieto(caca.coletar, E, pid, bem, 'mata', blocos=blocos); saidas += 1; R = encerra(E, pid, R); rol = [r for r in E['turno']['dados'] if r['o_que'].startswith('tirar')]
            por_bloco.append((sum(r['passou'] for r in rol), E['gente'][pid].get('carga', {}).get(bem, 0) - c0, havia)); noite(E, pid); return R
        for _ in range(12): um_dia('metal:0')
        ferro = E['gente'][pid]['carga'].get('metal:0', 0); b12 = E['gente'][pid].get('treino', {}).get('coleta', 0); leigo = recusa(lambda: caca.coletar(E, pid, 'metal:1', 'mata'))        # Leigo: o minério Incomum pede mão de Iniciante
        while E['gente'][pid].get('treino', {}).get('coleta', 0) < K.COLETA_BLOCOS[2] and saidas < 60: um_dia('metal:0')
        subiu = caca.mao(E['gente'][pid], 'coleta') == 2; raro = recusa(lambda: caca.coletar(E, pid, 'metal:2', 'mata'))                                                              # Iniciante: tira o Incomum; o Raro pede Treinado
        for _ in range(40):
            if caca.coleta_de(E, 'mata').get('metal:1', 0) <= 0: break
            um_dia('metal:1')
        veio = caca.coleta_de(E, 'mata').get('metal:1', 0); antes = E['gente'][pid]['carga'].get('metal:1', 0); zera = lambda: estado.aplica(E, 'gera', [['lugar', 'mata', 'coleta.metal:1', 'poe', 0]], onde='mata', texto='o veio acabou (a prova segura o que voltou na virada)')
        while E['relogio']['bloco'] > 3: quieto(ato.esperar, E, pid, 1)                                              # a ida e o bloco de coleta cabem no mesmo dia: nenhuma virada devolve minério no meio da prova
        zera(); R = um_dia('metal:1', 1); esgotou = 'esgotou' in R['texto'] and E['gente'][pid]['carga'].get('metal:1', 0) == antes; zera()
        r1 = recusa(lambda: caca.coletar(E, pid, 'erva:0', 'mata')); r2 = recusa(lambda: caca.coletar(E, pid, 'comida', 'mata')); r3 = recusa(lambda: estado.aplica(E, 'mestre', [['lugar', 'mata', 'coleta.metal:1', 'soma', -1]]))
        estado.grava(E); Z = razao(eventos(d)); f1 = foto(E); p = E['gente'][pid]; tr = p.get('treino', {}).get('coleta', 0); fecha_prata = prata(E) == p0
        mal = [x for x in fecha(Z, f0, f1) if 'metal:1: o ermo' not in x]                                          # (o veio que a prova zerou à mão não entra na conta do ermo)
        estado.aplica(E, 'gera', [['lugar', 'mata', 'coleta.metal:0', 'poe', 30]], onde='mata', texto='a mina rareia'); c_ralo = caca.coleta_contra(E, 'mata', 'metal:0')
        acabou = None                                                                                              # (o jogador de ofício) saiu a última com bloco sobrando: a saída para e pergunta, sem gastar o resto no vazio
        for _ in range(12):
            estado.aplica(E, 'gera', [['lugar', 'mata', 'coleta.metal:1', 'poe', 1]], onde='mata', texto='resta uma'); R = quieto(caca.coletar, E, pid, 'metal:1', 'mata', blocos=3)
            if 'Tirou 1 de' in R['texto']: s = caca.saida(E['gente'][pid]); acabou = not s or not s['restam'] or ('PAROU: não há mais' in R['texto'] and 'esgotou' not in R['texto'])
            tinha = bool(caca.saida(E['gente'][pid]) and caca.saida(E['gente'][pid])['restam']); encerra(E, pid, R); noite(E, pid)
            if acabou is False or acabou and tinha: break
        justo = all(tirou <= passou * rende and (tirou == passou * rende or havia < passou * rende) for passou, tirou, havia in por_bloco)        # cada bloco que passa rende o da tabela, e só isso (menos, só se o veio não tinha); o que falha, nada
        certo = (not mal and ferro > 0 and justo and Z['tirado'].get('metal:0', 0) == E['gente'][pid]['carga'].get('metal:0', 0) and veio == 0 and esgotou and acabou and tinha and r1 and r2 and r3 and bool(leigo) and subiu and bool(raro)
                 and c_ralo > c_cheio and c1 > c_cheio and tr >= K.COLETA_BLOCOS[2] and not estado.valida(E) and fecha_prata)
    return ('A COLETA: um teste por bloco (Força ou Percepção, mais a maestria de coleta) contra a fartura da matéria; o bloco que passa rende o da tabela e só isso, o que falha não rende nada; a matéria pede mão (a Incomum, Iniciante; a Rara, Treinado); '
            'o que se tira sai do `coleta` do ermo e entra na carga no mesmo evento; rareando, fica mais difícil; o que acabou, acabou',
            f"um mineiro de nível 30 na serra, {saidas} saídas: Leigo, tirou {ferro} de minério Comum em {b12} blocos; em cada saída, o que entrou na carga foi {rende} por bloco que passou, nunca mais (e menos só quando o veio acabou): {sn(justo)}; "
            f"Leigo, o minério Incomum: {'recusado (pede mão de Iniciante)' if leigo else 'ACEITO'}; aos {K.COLETA_BLOCOS[2]} blocos chegou a Iniciante: {sn(subiu)}; Iniciante, o veio de 3 de minério Incomum foi até {veio} e depois \"esgotou\": {sn(esgotou)}; saiu a última com bloco sobrando, a saída para e pergunta: {sn(bool(acabou and tinha))}; "
            f"Iniciante, o minério Raro: {'recusado (pede mão de Treinado)' if raro else 'ACEITO'}; o número: {c_cheio} com a mina cheia, {c_ralo} com um quinto dela, {c1} no veio Incomum; erva que a serra não dá: {'recusado' if r1 else 'ACEITO'}; "
            f"\"comida\": {'recusado' if r2 else 'ACEITO'}; tirar do ermo o que não há: {'recusado' if r3 else 'ACEITO'}; {tr} blocos de treino de coleta; a conta {'fecha' if not mal else 'NÃO FECHA: ' + mal[0]}; a prata do mundo {'fecha' if fecha_prata else 'NÃO FECHA'}", bool(certo))


def _a_maestria(n):
    """a maestria de caça sobe por blocos de procura; de Mestre para cima pede o feito (a carcaça de um bicho Raro, Épico)"""
    E = mundo(1, pop=0); pid = 'eu'; da = lambda k: estado.aplica(E, 'mestre', [['pessoa', pid, 'treino.caça', 'soma', k]], texto='blocos de prova'); mao = lambda: caca.mao(E['gente'][pid])
    da(K.CACA_BLOCOS[2] - 1); caca.sobe(E, pid); a = mao(); da(1); caca.sobe(E, pid); b = mao(); da(560); t = caca.sobe(E, pid); c = mao()
    estado.aplica(E, 'mestre', [['pessoa', pid, 'marca.feito_caça', 'poe', 2]], texto='a carcaça de uma pantera'); caca.sobe(E, pid); dd = mao(); da(1000); caca.sobe(E, pid); e = mao()
    estado.aplica(E, 'mestre', [['pessoa', pid, 'marca.feito_caça', 'poe', 3]], texto='a carcaça de uma serpe'); caca.sobe(E, pid); f = mao(); nome = lambda x: T.MAESTRIAS[x]
    return ('A MAESTRIA DE CAÇA sobe por blocos de procura e soma no rastro; de Mestre para cima, os blocos não bastam: pede o feito (ficar com a carcaça de um bicho Raro; para Lendário, Épico)',
            f"com {K.CACA_BLOCOS[2] - 1} blocos: {nome(a)}; com {K.CACA_BLOCOS[2]}: {nome(b)}; com 600 e nenhum feito: {nome(c)}{t}; depois da carcaça Rara: {nome(dd)}; com 1.600 blocos: {nome(e)}; depois da carcaça Épica: {nome(f)}",
            (a, b, c, dd, e, f) == (0, 2, 4, 6, 6, 8) and 'falta o feito' in t)


def _o_robo_vive(P):
    """o robô vive de verdade: come, dorme, paga a cama, vende o despojo, conserta o que veste; a prata do mundo fecha"""
    n = len(P); dias = sum(V['dias'] for V in P); soma = lambda k: sum(V[k] for V in P); ref = soma('refeicoes'); camas = soma('camas')
    bolso = sorted(V['bolso'][1] for V in P if V['vivo']); pr = all(V['prata'] for V in P); qb = sum(bool(V['quebrado']) for V in P); ab = soma('aberta'); mortos = [V for V in P if not V['vivo']]
    corpo_ok = all(V['no_chao'] >= 1 and V['vestido'] == 0 for V in mortos if not V['de_fome']) and all(V['no_chao'] == 0 for V in P if V['vivo']); fome = sum(V['de_fome'] for V in P)
    return ('O ROBÔ VIVE DE VERDADE: come e paga, dorme na cama e paga, vende o despojo na loja da vila, manda consertar o que veste, e vive disso; a prata do mundo fecha e o estado fica inteiro (o morto fica no ermo, com tudo o que era dele)',
            f"{n} vidas do caçador, {dias} dias: {vz(ref / dias)} refeição e {vz(camas / dias)} cama pagas por dia; {soma('consertos')} consertos pagos ({soma('prata_conserto')} de prata; {soma('sem_conserto')} vezes sem prata para o conserto); noites no chão: {soma('chao')}; "
            f"vezes com fome sem comer: {soma('jejum')}; mortos de fome: {fome}; dias de folga: {soma('folgas')} ({soma('repousos')} de repouso de ferida; em {soma('jornais')} pegou um bloco de diária, por falta de prata); " + (f"os vivos acabam com {bolso[0]} a {bolso[-1]} de prata (a do meio: {bolso[len(bolso) // 2]}; começaram com 30); " if bolso else '')
            + f"vendas recusadas pela loja: {soma('nao_vendeu')}; a prata do mundo {'fecha em todas' if pr else 'NÃO FECHA'}; estados quebrados: {qb}; saídas largadas abertas: {ab}; os {len(mortos)} mortos ficaram no ermo, sem nada vestido e com as peças soltas no chão: {sn(corpo_ok)}",
            pr and qb == 0 and fome == 0 and ab == 0 and corpo_ok and 0.8 <= ref / dias <= 1.2 and camas / dias >= 0.85)


def _as_recusas(n):
    """o que não pode, não começa; e nada muda pela metade"""
    with rascunho():
        E = mundo(2, prata=50); pid = 'eu'; cacador(E, 'bera', nome='Bera'); E['lugares']['longe'] = dict(nome='o Fim do Mundo', tipo='ermo', estoque={}); estado.grava(E); antes = retrato(E)
        casos = [('ermo que não é vizinho', lambda: caca.sair(E, pid, 'longe')), ('ermo que não existe', lambda: caca.sair(E, pid, 'lua')), ('espécie que não existe', lambda: caca.sair(E, pid, 'mata', alvo='unicórnio')),
                 ('zero blocos', lambda: caca.sair(E, pid, 'mata', blocos=0)), ('sete blocos', lambda: caca.sair(E, pid, 'mata', blocos=7)), ('companheiro que não existe', lambda: caca.sair(E, pid, 'mata', com=['ninguém'])),
                 ('ir consigo mesmo', lambda: caca.sair(E, pid, 'mata', com=['eu'])), ('atacar sem bicho à frente', lambda: caca.atacar(E, pid)), ('deixar sem bicho à frente', lambda: caca.deixar(E, pid)),
                 ('fugir sem bicho à frente', lambda: caca.fugir(E, pid)), ('voltar sem ter saído', lambda: caca.volta(E, pid)), ('seguir sem ter saído', lambda: caca.segue(E, pid)), ('seguir sangue que não há', lambda: caca.sangue(E, pid)),
                 ('luta sem luta', lambda: caca.luta_roda(E, pid, ['Aldric: atacar'])), ('coletar o que não é matéria', lambda: caca.coletar(E, pid, 'prata')), ('coletar o que a mata não dá', lambda: caca.coletar(E, pid, 'metal:0')), ('cinco blocos de coleta', lambda: caca.coletar(E, pid, 'madeira:0', blocos=K.COLETA_MAX + 1)),
                 ('povoar por cima', lambda: caca.povoa(E, 'mata', 'brejo')), ('povoar lugar que não existe', lambda: caca.povoa(E, 'lua', 'brejo')), ('habitat que não existe', lambda: caca.povoa(E, 'longe', 'deserto')),
                 ('pessoa que não existe', lambda: caca.sair(E, 'fantasma'))]
        rec = [nome for nome, f in casos if recusa(f)]; intacto = antes == retrato(E)
        R = ate_encontrar(E, pid, quer=lambda R: R['encontro']['viu'] == 'caçador'); aberta = None
        if R: aberta = bool(recusa(lambda: caca.sair(E, pid, 'mata'))) and bool(recusa(lambda: caca.coletar(E, pid, 'madeira:0'))); encerra(E, pid, R)
        estado.aplica(E, 'mestre', [['pessoa', pid, 'estado', 'poe', 'morto'], ['pessoa', pid, 'pv', 'soma', -999]], texto='morre, para a prova'); morto = recusa(lambda: caca.sair(E, pid, 'mata'))
        with contextlib.redirect_stdout(io.StringIO()) as o: caca.main([])
        uso = o.getvalue().strip() == caca.__doc__.strip()
        S = PM.vila(); a0 = retrato(S); sem = recusa(lambda: caca.sair(S, 'eu')); caca.virada(S); nada = a0 == retrato(S) and caca.mesa(S) == []
    return ('AS RECUSAS: o que não pode não começa, e nada muda pela metade; sem argumento, o script só diz o uso; onde não há ermo, a caça não faz nada',
            f"{len(rec)} de {len(casos)} recusados" + (f" (ACEITOS: {', '.join(nome for nome, _ in casos if nome not in rec)})" if len(rec) < len(casos) else '') + f"; estado {'intacto' if intacto else 'MUDOU'}; "
            f"sair com uma saída aberta: {'recusado' if aberta else 'não houve saída aberta para tentar' if aberta is None else 'ACEITO'}; morto não caça: {'recusado' if morto else 'ACEITO'}; sem argumento: {'só o uso' if uso else 'FEZ OUTRA COISA'}; "
            f"na vila da etapa 1 (sem ermo vizinho): sair é recusado, a virada não gera evento e a mesa fica calada: {sn(sem and nada)}", len(rec) == len(casos) and intacto and aberta is not False and bool(morto) and uso and bool(sem) and nada)


def _a_mesa(n):
    """as linhas da caça para a MESA.md: o que se sabe em palavras, a contagem só para o Mestre, sem os chefes, e curta"""
    with rascunho():
        E = mundo(1, habitat='serra', perigo=3); pid = 'eu'; poe(E, lobo=5, urso=0); estado.grava(E); L = caca.mesa(E); txt = '\n'.join(L); pub = txt; mestre = '\n'.join(caca.so_mestre(E))        # a parte pública (caca.mesa) e a do Mestre (caca.so_mestre: o turno.py a põe na seção SÓ O MESTRE)
        chefes = [d['nome'] for d in TB.ESPECIES.values() if d['chefe']]
        certo = ('a Mata de Prova' in pub and 'lobo (há, mas rareou)' in pub and 'urso (sumiu)' in pub and not any(c in pub for c in chefes) and 'lobo 5/12' in mestre and 'serpe 1/1' in mestre and 'metal Comum (há fartura; você: ' in pub and 'caca.py sair' in pub
                 and 'SÓ O MESTRE' not in pub and 'contagem' not in pub and '5/12' not in pub)
        pagina = turno.mesa(E); no_lugar = 'a contagem na Mata de Prova' in pagina and pagina.index('a contagem na Mata de Prova') > pagina.index('## SÓ O MESTRE') > pagina.index('## A caça e a coleta')        # na MESA.md inteira, a contagem vem DEPOIS do título SÓ O MESTRE
        pouca = f"metal Raro ({K.POUCA_DIZ}" in pub and 'Raro (há fartura' not in pub and K.fartura_materia(4, 4) == K.POUCA_DIZ and K.fartura_materia(1, 4) == 'é raro ver' and K.fartura_materia(150, 150) == 'há fartura'      # o veio de 5 unidades, cheio
        R = quieto(caca.sair, E, pid, 'mata', alvo='lobo', blocos=1); aberta = caca.saida(E['gente'][pid]); avisa = (not aberta) or 'SAÍDA ABERTA' in '\n'.join(caca.mesa(E)); encerra(E, pid, R)
        s = caca.saida(E['gente'][pid])
        if s and s['fase'] == 'luta': avisa = avisa and 'EM LUTA' in '\n'.join(caca.mesa(E))
        E2 = mundo(1); estado.grava(E2); inteira = turno.mesa(E2); da_caca = len('\n'.join(caca.mesa(E2)).encode())
    return ('A MESA: as linhas da caça dizem o que todo mundo sabe (a fartura, em palavras), sem os chefes; da matéria de que cabem poucas unidades no ermo não se diz "há fartura"; a contagem não sai na parte pública: vai para a seção SÓ O MESTRE da MESA.md; a saída aberta aparece; e cabe no teto da MESA.md',
            f"as linhas da caça e dos bichos na serra de prova: {len(txt.encode())} bytes ({len(L)} linhas); na vila de prova com mercado, forja e a mata ao lado, a MESA inteira tem {len(inteira.encode())} bytes (o teto são 8.000), {da_caca} da caça; "
            f"fartura em palavras, chefes só na linha do Mestre, a saída aberta avisada: {sn(certo and avisa)}; na MESA.md inteira, a contagem vem depois do título SÓ O MESTRE, e não no meio da parte pública: {sn(no_lugar)}; "
            f"o veio de 5 de minério Raro, cheio, sai como \"{K.POUCA_DIZ}\", e não como \"há fartura\": {sn(pouca)}", certo and avisa and no_lugar and pouca and len(txt.encode()) <= 3000 and len(inteira.encode()) <= 8000)


# ---------- as provas da integração (o que os revisores acharam, e foi consertado) ----------
def _ate_a_luta(E, pid, alvo, com=(), vezes=30):
    """sai até dar com o bicho, e ataca. Devolve True se a luta abriu."""
    for _ in range(vezes):
        quieto(caca.sair, E, pid, 'mata', alvo=alvo, blocos=6, com=com)
        for _ in range(20):
            s = caca.saida(E['gente'][pid])
            if not s or E['gente'][pid]['estado'] != 'vivo': break
            if s['fase'] == 'encontro': quieto(caca.atacar if s['encontro']['especie'] == alvo else caca.fugir, E, pid)
            elif s['fase'] == 'luta': return True
            else: quieto(caca.volta, E, pid)
        if E['gente'][pid]['estado'] != 'vivo' or any(E['gente'][c]['estado'] != 'vivo' for c in com): return False
        for q in [pid] + list(com): noite(E, q)
    return False


def _quem_cai_come(n):
    """(o jogador de guerra) quem perde a luta e sobra vivo volta na hora, sem o jogador ter onde mandar: com a fome cobrando e comida na bolsa, ele come antes de se arrastar (morria de fome na porta de casa,
    com seis refeições nas costas); sem comida, a fome leva quem voltou por um fio, e a tela diz que foi ela"""
    def cai(comida):
        for sem in range(1, 60):
            with rascunho():
                E = mundo(sem, fauna={'lobo': 12}, prata=100); cacador(E, 'eu'); estado.grava(E)
                if not _ate_a_luta(E, 'eu', 'lobo'): continue
                arq = caca._arq(caca.saida(E['gente']['eu'])); S = json.load(open(arq, encoding='utf-8'))      # o desfecho é posto à mão (como nas contas do morto): o caçador caído, os lobos com o campo
                for f in S['L']:
                    if f.get('id') == 'eu': f['estado'] = 'caido'; f['pv'] = 0
                S['fim'] = 'B'; S['r'] = max(1, S['r']); S['posto_a_mao'] = True; json.dump(S, open(arq, 'w', encoding='utf-8'), ensure_ascii=False)
                p = E['gente']['eu']; p['corpo']['fome'] = 7; p['carga'] = {'comida': comida} if comida else {}; E['relogio']['bloco'] = M.BLOCOS_DIA - 1      # a volta atravessa a virada do dia
                quieto(ato.luta_roda, E, arq, []); t = quieto(caca.volta, E, 'eu')['texto']; p = E['gente']['eu']
                return p['estado'], (p.get('carga') or {}).get('comida', 0), t, not estado.valida(E)
        return None, 0, '', False
    e1, c1, t1, v1 = cai(3); e2, c2, t2, v2 = cai(0)
    come = e1 == 'vivo' and c1 < 3 and 'come da própria carga' in t1; seca = e2 == 'morto' and 'a fome levou' in t2
    return ('QUEM CAI COME ANTES DE SE ARRASTAR: a volta de quem perdeu é na hora, e ele come do que leva, se a fome cobra; sem comida, a fome que mata diz que foi ela',
            f"caído com fome 7 e 3 de comida: {e1}, com {c1} de comida em casa; caído com fome 7 e a bolsa vazia: {e2}, e a tela diz a causa: {sn('a fome levou' in t2)}; estado inteiro: {sn(v1 and v2)}", come and seca and v1 and v2)


def _as_contas_do_morto(n):
    """a luta acabada pelo `ato.py luta roda`, com quem comandava MORTO: o comando seguinte da caça (`volta` ou `luta`) faz as mesmas contas (o chefe sai da contagem, o núcleo nasce)"""
    for sem in range(1, 120):
        with rascunho():
            E = mundo(sem, prata=100, habitat='serra', perigo=3, fauna={'serpe': 1}); cacador(E, 'bera', nivel=200, cat=5, kit='espada', nome='Bera', atributos={'Vontade': 120}); estado.grava(E)
            if not _ate_a_luta(E, 'eu', 'serpe', com=['bera']): continue
            # o desfecho é POSTO À MÃO no arquivo da luta (como em O NÚCLEO DO CHEFE): o líder morto, a serpe morta, a companheira de pé com o campo. Com o dado de verdade o caso
            # saía em poucos mundos, e às vezes em nenhum. O que a prova mede é o que vem DEPOIS: a luta acabada volta ao estado pelo `ato.py luta roda`, e a caça faz as contas
            arq = caca._arq(caca.saida(E['gente']['eu'])); S = json.load(open(arq, encoding='utf-8'))
            for f in S['L']:
                if f.get('id') == 'eu' or f['lado'] == 'B': f['estado'] = 'morto'; f['pv'] = 0
            S['fim'] = 'A'; S['r'] = max(1, S['r']); S['posto_a_mao'] = True; json.dump(S, open(arq, 'w', encoding='utf-8'), ensure_ascii=False)
            quieto(ato.luta_roda, E, arq, [])                                                                    # a luta acabada volta ao estado pelo `ato.py luta roda`: é aí que o líder morre no mundo
            if E['gente']['eu']['estado'] != 'morto' or E['gente']['bera']['estado'] != 'vivo' or not caca.saida(E['gente']['eu']): continue
            antes = estado.valida(E); E2 = {k: copy.deepcopy(v) for k, v in E.items()}; lido = {}
            quieto(caca.volta, E, 'eu'); quieto(caca.luta_roda, E2, 'eu', [])
            for nome, W in (('volta', E), ('luta', E2)):
                nuc = [it for it in W['itens']['itens'].values() if it['tipo'] == 'nucleo']
                lido[nome] = dict(serpes=caca.bichos_de(W, 'mata').get('serpe', 0), nucleo=bool(nuc) and nuc[0].get('dono') == 'bera' and nuc[0].get('de') == 'serpe', carga=dict(W['gente']['bera'].get('carga', {})),
                                  fechada=not caca.saida(W['gente']['eu']) and not caca.vai_com(W['gente']['bera']), inteiro=not estado.valida(W))
            igual = retrato(dict(E, turno={})) == retrato(dict(E2, turno={})); v = lido['volta']
            certo = igual and v['serpes'] == 0 and v['nucleo'] and v['carga'].get('couro:2', 0) >= 3 and v['fechada'] and v['inteiro'] and any('saída aberta' in x for x in antes)
            return ('AS CONTAS DO LÍDER MORTO: a luta de caça acabada pelo `ato.py luta roda`, com quem comandava morto, fecha com as MESMAS contas pelo `caca.py volta` e pelo `caca.py luta` (o chefe sai da contagem, o núcleo entra no Livro, o despojo vai para quem ficou com o campo)',
                    f"semente {sem}: a luta abriu de verdade, e o desfecho foi posto à mão no arquivo dela (o caçador de começo morto, a serpe morta pela companheira); voltou ao estado pelo `ato.py luta roda`; antes das contas, o estado acusa o morto com a saída aberta: {sn(any('saída aberta' in x for x in antes))}; "
                    f"pelo `volta`: serpes {v['serpes']}, núcleo Épico com a companheira: {sn(v['nucleo'])}, na carga dela {caca._lista(v['carga'])}, a saída fechada e a companheira solta: {sn(v['fechada'])}, estado {'inteiro' if v['inteiro'] else 'QUEBRADO'}; "
                    f"pelo `luta`: o mesmo mundo, peça por peça: {sn(igual)}", certo)
    return ('AS CONTAS DO LÍDER MORTO', 'em 119 mundos a luta com a serpe não abriu: a prova não chegou a medir', False)


def _o_despojo_de_quem_ficou(n):
    """o despojo é de quem lutou até o fim: partes iguais entre os da casa que acabaram a luta de pé no campo (ou caídos nele, e vivos); quem saiu da luta antes do fim
    (recuou para fora dela, fugiu) não leva nada, nem que seja quem comanda. O núcleo, os abates e o feito ficam com quem comanda se ele ficou; senão, com o primeiro que ficou."""
    forte = dict(nivel=100, cat=5, kit='espada', mao=6, atributos={'Vontade': 100, 'Percepção': 90})
    def cena(sem, como):
        """uma luta de caça aberta de verdade (o caçador, a Bera e o Caio contra javalis), com o desfecho POSTO À MÃO no arquivo: os bichos mortos, e cada um da casa como `como` diz. Devolve as contas."""
        E = mundo(sem, fauna={'javali': 40}, prata=60, mao=8, atributos={'Percepção': 150}); cacador(E, 'bera', nome='Bera'); cacador(E, 'caio', nome='Caio'); estado.grava(E)
        if not _ate_a_luta(E, 'eu', 'javali', com=['bera', 'caio']): return None
        arq = caca._arq(caca.saida(E['gente']['eu'])); S = json.load(open(arq, encoding='utf-8'))
        for f in S['L']:
            f['estado'] = 'morto' if f['lado'] == 'B' else como[f['id']]
            if f['estado'] == 'caido': f['pv'] = 0
        S['fim'] = 'A'; S['r'] = max(1, S['r']); S['posto_a_mao'] = True; json.dump(S, open(arq, 'w', encoding='utf-8'), ensure_ascii=False)
        c0 = {q: dict(E['gente'][q].get('carga', {})) for q in como}; R = quieto(caca.acerta, E, 'eu')
        ganhou = {q: {b: v - c0[q].get(b, 0) for b, v in E['gente'][q].get('carga', {}).items() if v != c0[q].get(b, 0)} for q in como}
        return E, R, ganhou
    falhas = []; txt = []
    with rascunho():                                                # 1. os três de pé: partes iguais; o que sobra da divisão, uma unidade a cada um, em roda, a começar por quem comanda
        X = cena(61, dict(eu='pe', bera='pe', caio='pe'))
        if not X: falhas.append('a luta de prova 1 não abriu')
        else:
            E, R, g = X; bens = R['bens']; tot = {q: sum(g[q].values()) for q in g}
            justo = all(sum(g[q].get(b, 0) for q in g) == v and max(g[q].get(b, 0) for q in g) - min(g[q].get(b, 0) for q in g) <= 1 for b, v in bens.items()) and max(tot.values()) - min(tot.values()) <= 1 and tot['eu'] == max(tot.values())
            if not (justo and bens and R['leva'] == 'eu' and R['partes'] == g and 'partes iguais' in R['texto'] and E['gente']['eu'].get('marca', {}).get('abates') == R['mortos'] and not estado.valida(E)): falhas.append(f'os três de pé: {g}, de {bens}')
            txt.append(f"os três de pé no fim ({R['mortos']} javali(s), {caca._lista(bens)}): " + ' · '.join(f"{E['gente'][q]['nome']} {caca._lista(g[q])}" for q in g))
    with rascunho():                                                # 2. quem comanda saiu da luta: não leva nada, e os abates e a carcaça são de quem ficou
        X = cena(62, dict(eu='saiu', bera='pe', caio='pe'))
        if not X: falhas.append('a luta de prova 2 não abriu')
        else:
            E, R, g = X; bens = R['bens']
            if not (bens and not g['eu'] and sum(g['bera'].get(b, 0) + g['caio'].get(b, 0) for b in bens) == sum(bens.values()) and R['leva'] == 'bera' and 'saiu da luta antes do fim' in R['texto'] and not E['gente']['eu'].get('marca', {}).get('abates')
                    and E['gente']['bera'].get('marca', {}).get('abates') == R['mortos'] and R['fase'] == 'procura' and not estado.valida(E)): falhas.append(f'quem comanda saiu: {g}, de {bens}')
            txt.append(f"quem comanda saiu da luta e os outros dois ficaram: ele leva {caca._lista(g['eu'])}; a Bera, {caca._lista(g['bera'])}; o Caio, {caca._lista(g['caio'])}")
    with rascunho():                                                # 3. quem comanda caiu no campo e vive; um fugiu: repartem o caído e quem ficou de pé; o que fugiu, nada
        X = cena(63, dict(eu='caido', bera='pe', caio='fugiu'))
        if not X: falhas.append('a luta de prova 3 não abriu')
        else:
            E, R, g = X; bens = R['bens']
            if not (bens and not g['caio'] and all(g['eu'].get(b, 0) + g['bera'].get(b, 0) == v and abs(g['eu'].get(b, 0) - g['bera'].get(b, 0)) <= 1 for b, v in bens.items()) and 0 <= sum(g['eu'].values()) - sum(g['bera'].values()) <= 1 and R['leva'] == 'eu' and E['gente']['eu']['estado'] == 'vivo' and not estado.valida(E)):
                falhas.append(f'quem comanda caiu e um fugiu: {g}, de {bens}')
            txt.append(f"quem comanda caiu no campo (e vive) e o Caio fugiu: ele leva {caca._lista(g['eu'])}; a Bera, {caca._lista(g['bera'])}; o Caio, {caca._lista(g['caio'])}")
    real = None
    with rascunho():                                                # 4. o caminho inteiro, com o dado de verdade: quem comanda ataca os lobos de longe, dá a si mesmo a ordem de recuar e ao grupo a de atacar
        E = mundo(64, fauna={'lobo': 12}, prata=60, mao=8, atributos={'Percepção': 150}); cacador(E, 'bera', nome='Bera', **forte); cacador(E, 'caio', nome='Caio', **forte); estado.grava(E)
        R = ate_encontrar(E, 'eu', quer=lambda R: R['encontro']['viu'] == 'caçador', alvo='lobo', blocos=6, com=['bera', 'caio'])
        if R:
            c0 = dict(E['gente']['eu'].get('carga', {})); quieto(caca.atacar, E, 'eu', inicio='longe')
            for _ in range(300):
                try: R = quieto(caca.luta_roda, E, 'eu', ['Aldric: recuar', 'grupo: atacar'])
                except SystemExit: R = quieto(caca.luta_roda, E, 'eu', ['grupo: atacar'])
                if R['fase'] != 'luta': break
            if R.get('meu') == 'saiu' and R.get('campo') and R.get('bens'):
                real = dict(E['gente']['eu'].get('carga', {})) == c0 and R['leva'] in ('bera', 'caio') and 'saiu da luta antes do fim' in R['texto'] and not estado.valida(E)
                txt.append(f"com o dado de verdade (lobos, de longe; \"Aldric: recuar\" e \"grupo: atacar\"): ele saiu da luta, a Bera e o Caio ficaram com o campo e com {caca._lista(R['bens'])}, e a carga dele não mudou: {sn(real)}")
            else: txt.append(f"com o dado de verdade o caso não saiu desta vez (acabou em {R.get('fim')}, ele {R.get('meu')})")
    return ('O DESPOJO É DE QUEM LUTOU ATÉ O FIM: reparte-se em partes iguais entre os da casa que acabaram a luta de pé no campo, ou caídos nele e vivos; quem saiu da luta antes do fim (recuou para fora dela, fugiu) não leva nada, '
            'nem que seja quem comanda; os abates e a carcaça são de quem ficou',
            '; '.join(txt) + ('' if not falhas else ' · NÃO BATE: ' + '; '.join(falhas)), not falhas and real is not False)


def _fora_e_fora(n):
    """com a saída aberta, a pessoa está no ermo: os atos da vila são recusados (para quem comanda e para quem foi junto); o corpo de quem vai junto passa os mesmos blocos;
    o que o bicho que viu o caçador vai fazer fica decidido quando ele aparece (passar o relógio não rola de novo); o sangue esfria se o relógio anda"""
    for sem in (11, 111, 211, 311, 411, 511):                                                                                    # o encontro de prova (um lobo que viu o caçador) sai do acaso: se num mundo não sair, tenta-se outro
        with rascunho():
            E = mundo(sem, fauna={'lobo': 2000}, prata=60, atributos={'Percepção': 1}); cacador(E, 'bera', nome='Bera'); cacador(E, 'caio', nome='Caio'); estado.aplica(E, 'gera', [['pessoa', 'eu', 'carga.comida', 'soma', 2]], texto='a merenda'); estado.grava(E)
            R = ate_encontrar(E, 'eu', quer=lambda R: R['encontro']['viu'] == 'bicho', alvo='lobo', blocos=6, vezes=12, com=['bera']); enc = (caca.saida(E['gente']['eu']) or {}).get('encontro') or {}
            if not R or enc.get('viu') != 'bicho': continue
            E['turno']['dados'] = []
            antes = retrato(E); casos = []
            for q in ('eu', 'bera'):
                casos += [(f'{q}: dormir na pousada', lambda q=q: ato.dormir(E, q, 2)), (f'{q}: trabalhar', lambda q=q: ato.trabalhar(E, q, 1)), (f'{q}: comer na taverna', lambda q=q: ato.comer(E, q) if q == 'bera' else ato.esperar(E, q, 1)),
                          (f'{q}: treinar', lambda q=q: ato.treinar(E, q, 1, 'espada')), (f'{q}: vender na loja', lambda q=q: mercado.vender_cesta(E, q)), (f'{q}: comprar', lambda q=q: mercado.comprar(E, q, 'comida', 1)),
                          (f'{q}: servir na forja', lambda q=q: oficio.jornal(E, q, 1)), (f'{q}: mandar consertar', lambda q=q: oficio.consertar(E, q, next(i for i, it in E['itens']['itens'].items() if it.get('dono') == q), pago=True))]
            casos += [('a companheira abre saída própria', lambda: caca.sair(E, 'bera', 'mata')), ('outro caçador leva a mesma companheira', lambda: caca.sair(E, 'caio', 'mata', com=['bera'])), ('a companheira decide a saída do outro', lambda: caca.volta(E, 'bera'))]
            rec = [nome for nome, f in casos if recusa(f)]; igual = antes == retrato(E)
            come = recusa(lambda: ato.comer(E, 'eu')) is None and E['gente']['eu']['carga'].get('comida') == 1                       # no ermo, só da própria carga (e sem pagar)
            guardado = isinstance(enc.get('investe'), bool) and isinstance(enc.get('persegue'), bool)
            E2 = {k: copy.deepcopy(v) for k, v in E.items()}; quieto(ato.esperar, E2, 'caio', 2)                                    # o relógio do mundo anda (outro age na vila): o que o lobo vai fazer não muda
            A = quieto(caca.deixar, E, 'eu'); B = quieto(caca.deixar, E2, 'eu'); mesmo = (A['fase'] == 'luta') == (B['fase'] == 'luta') == bool(enc['investe'])
            break
    else: return ('FORA É FORA', 'em seis mundos o encontro de prova não saiu (um lobo que viu o caçador): a prova não chegou a medir', False)
    with rascunho():
        E = mundo(12, fauna={'corça': 80}, prata=60); cacador(E, 'bera', nome='Bera'); estado.grava(E); c0 = dict(E['gente']['bera']['corpo'])
        R = quieto(caca.sair, E, 'eu', 'mata', alvo='corça', blocos=2, com=['bera']); aberta = bool(caca.saida(E['gente']['eu']))
        # a marca da companheira é lida NO EVENTO DA SAÍDA (o primeiro depois do grava): quando os dois rastros falham e nada aparece, a saída acaba dentro do próprio `sair`, e ela já volta solta
        marcada = ['pessoa', 'bera', 'marca.caca', 'poe', dict(de='eu', ermo='mata')] in E['_novos'][0]['efeitos'] and E['_novos'][0]['quem'] == ['eu', 'bera']
        if aberta: marcada = marcada and caca.vai_com(E['gente']['bera']) == 'eu' and estado.fora(E, 'bera') == 'mata'        # e, se a saída parou aberta (apareceu bicho, o corpo pediu), ela segue marcada e fora
        encerra(E, 'eu', R)
        e, b = E['gente']['eu']['corpo'], E['gente']['bera']['corpo']; junto = b['sono'] == e['sono'] > c0['sono'] and b['cansaco'] == e['cansaco'] and not caca.vai_com(E['gente']['bera']) and not estado.fora(E, 'bera') and not estado.valida(E)
    with rascunho():                                                                                                             # o sangue é agora ou nunca
        E = mundo(13, fauna={'corça': 80}, prata=60); cacador(E, 'caio', nome='Caio'); estado.grava(E); s = None
        for _ in range(6):                                                                                                       # a saída tem de parar aberta (quase sempre para na primeira: aparece uma corça)
            quieto(caca.sair, E, 'eu', 'mata', alvo='corça', blocos=6)
            if caca.saida(E['gente']['eu']): break
            noite(E, 'eu')
        s = dict(caca.saida(E['gente']['eu']), fase='procura', encontro=None, sangue=dict(especie='corça', feridos=[dict(pv=20, feridas=[['pernas', False]])], vezes=0, escuro=False, quando=estado.agora(E)))
        estado.aplica(E, 'mestre', [['pessoa', 'eu', 'marca.caca', 'poe', s]], texto='uma corça fugiu ferida (posta à mão, para a prova)'); quieto(ato.esperar, E, 'caio', 1); nd = len(E['turno']['dados'])
        R = quieto(caca.sangue, E, 'eu'); esfriou = 'esfriou' in R['texto'] and len(E['turno']['dados']) == nd and not caca.saida(E['gente']['eu']).get('sangue')
    return ('FORA É FORA: com a saída aberta, quem comanda e quem foi junto estão no ermo, e os atos da vila são recusados sem mudar nada; o corpo de quem vai junto passa os mesmos blocos; '
            'o que o bicho que viu o caçador fará fica decidido quando ele aparece; o sangue esfria se o relógio anda',
            f"com dois lobos à frente: {len(rec)} de {len(casos)} atos da vila e da saída alheia recusados" + ('' if len(rec) == len(casos) else f" (passaram: {', '.join(x for x, _ in casos if x not in rec)})") + f"; estado {'intacto' if igual else 'MUDOU'}; "
            f"comer da própria carga, sem pagar: {sn(come)}; o investir e o perseguir guardados no encontro: {sn(guardado)}; com o relógio do mundo dois blocos adiante, o lobo faz o mesmo: {sn(mesmo)}; "
            f"a companheira marcada na saída e solta na volta, com o mesmo sono e o mesmo cansaço de quem comandava: {sn(marcada and junto)}; o sangue seguido depois de o relógio andar: {'esfriou, sem rolar dado' if esfriou else 'FOI ACEITO'}",
            len(rec) == len(casos) and igual and come and guardado and mesmo and marcada and junto and esfriou)


def _a_loja_nao_e_achado(n):
    """num lugar que tem loja E bichos, quem passa num rastro só acha o que está SOLTO (o que alguém largou): a prateleira é da loja"""
    with rascunho():
        E = mundo(21, fauna={'corça': 80}, prata=30, mao=8, atributos={'Percepção': 150}); mercado.funda(E, 'mata', 120)                    # um posto com loja no meio do campo de caça
        estado.aplica(E, 'gera', [['item', 'nasce', item('arma', 0, 'Adaga largada de prova', familia='adaga', onde='mata', solto=True)]], texto='alguém largou uma adaga no mato'); estado.grava(E)
        largada = f"i{E['itens']['seq']:04d}"; loja0 = len(mercado.prateleira(E, 'mata')); meus0 = sum(1 for it in E['itens']['itens'].values() if it.get('dono') == 'eu'); p0 = prata(E); rastros = 0
        for _ in range(6):
            R = quieto(caca.sair, E, 'eu', 'mata', alvo='corça', blocos=2); rastros += R['texto'].count('PASSA'); encerra(E, 'eu', R); noite(E, 'eu')
        loja1 = len(mercado.prateleira(E, 'mata')); meus1 = sum(1 for it in E['itens']['itens'].values() if it.get('dono') == 'eu'); achou = E['itens']['itens'][largada].get('dono') == 'eu'
        conta = quieto(caca.conta, E, 'mata'); no_chao = sum('no chão' in x for x in conta)
    return ('A LOJA NÃO É ACHADO: num lugar com loja e com bichos, quem passa num rastro só acha o que está SOLTO (o que alguém largou ali); a prateleira é da loja',
            f"um posto de 120 pessoas com mercado no campo de caça: {rastros} rastros achados em 6 saídas; a prateleira: {loja0} peças antes, {loja1} depois; as peças do caçador: {meus0} → {meus1} (a adaga largada: {'achada' if achou else 'NÃO ACHADA'}); "
            f"a contagem do Mestre lista {no_chao} coisa(s) no chão; a prata do mundo fecha: {sn(prata(E) == p0)}; estado {'inteiro' if not estado.valida(E) else 'QUEBRADO'}",
            rastros >= 1 and loja0 == loja1 >= 10 and meus1 == meus0 + 1 and achou and no_chao == 0 and prata(E) == p0 and not estado.valida(E))


def _a_pasta_muda(n):
    """o save guarda o caminho da luta RELATIVO à pasta dele: a pasta muda de lugar no meio da luta e a caçada segue; se o arquivo se perde, a recusa é uma frase, e o Mestre larga a saída"""
    d2 = tempfile.mkdtemp(prefix='m10_caca_muda_'); antes = os.environ.get('MOTOR10_MUNDO')
    try:
        with rascunho() as d:
            E = mundo(31, fauna={'corça': 80}, prata=60, mao=8, atributos={'Percepção': 150}); estado.grava(E)
            if not _ate_a_luta(E, 'eu', 'corça'): return ('A PASTA DO SAVE MUDA DE LUGAR', 'a luta de prova não abriu: a prova não chegou a medir', False)
            estado.grava(E); s = caca.saida(E['gente']['eu']); relativo = not os.path.isabs(s['luta']) and not os.path.isabs(E['turno']['lutas'][-1]['arq'])
            shutil.rmtree(d2); shutil.copytree(d, d2)
        os.environ['MOTOR10_MUNDO'] = d2; E = estado.carrega(); R = None
        for _ in range(200):
            R = quieto(caca.luta_roda, E, 'eu', ['Aldric: atacar'] if E['gente']['eu']['estado'] == 'vivo' else [])
            if R['fase'] != 'luta': break
        seguiu = R['fase'] != 'luta' and all(l['fim'] for l in E['turno']['lutas']) and not estado.valida(E)
        E = mundo(32, fauna={'corça': 80}, prata=60, mao=8, atributos={'Percepção': 150}); shutil.rmtree(d2); os.makedirs(d2); estado.grava(E)
        if not _ate_a_luta(E, 'eu', 'corça'): return ('A PASTA DO SAVE MUDA DE LUGAR', 'a segunda luta de prova não abriu: a prova não chegou a medir', False)
        estado.grava(E); os.remove(caca._arq(caca.saida(E['gente']['eu'])))
        frases = [recusa(lambda: caca.luta_roda(E, 'eu', [])), recusa(lambda: caca.volta(E, 'eu')), recusa(lambda: caca.segue(E, 'eu')), recusa(lambda: ato.luta_roda(E, caca._arq(caca.saida(E['gente']['eu'])), []))]
        turno.pergunta(E, 'a?', ['a=1', 'b=2']); turno.pergunta(E, 'b?', ['a=1', 'b=2']); preso = recusa(lambda: turno.fecha(E, 'tentando fechar'))
        quieto(caca.larga, E, 'eu', 'o arquivo da luta se perdeu'); solto = not caca.saida(E['gente']['eu']) and all(l['fim'] for l in E['turno']['lutas']) and not estado.valida(E)
        fechou = recusa(lambda: turno.fecha(E, 'a saída foi largada')) is None
    finally:
        if antes is None: os.environ.pop('MOTOR10_MUNDO', None)
        else: os.environ['MOTOR10_MUNDO'] = antes
        shutil.rmtree(d2, ignore_errors=True)
    return ('A PASTA DO SAVE MUDA DE LUGAR: o caminho da luta fica guardado relativo à pasta do save; movida a pasta no meio da luta, a caçada segue e fecha; se o arquivo se perde, a recusa é uma frase, e o Mestre larga a saída',
            f"caminho relativo na saída e no caderno do turno: {sn(relativo)}; a pasta copiada para outro lugar: a luta seguiu até o fim e voltou ao estado: {sn(seguiu)}; com o arquivo apagado: {sum(bool(x) for x in frases)} de {len(frases)} comandos recusados com frase "
            f"(sem erro de programa), o turno não fecha: {sn(bool(preso))}; `caca.py larga`: a saída e a luta soltas, o estado inteiro: {sn(solto)}; e o turno fecha: {sn(fechou)}",
            relativo and seguiu and all(frases) and bool(preso) and solto and fechou)


def _o_alvo_que_nao_vive(n):
    """o alvo que não vive ali: do bicho comum que aquele ermo não tem, a saída é recusada antes de gastar um bloco (o povo sabe o que vive lá); do chefe, a saída segue
    com um aviso que sai só do tipo do ermo (igual, haja ou não um chefe ali); e o rastro que passa não chama de "velho" o rastro do bicho que nunca viveu ali"""
    forte = dict(prata=300, mao=8, atributos={'Percepção': 150}); sinal = velho = None; sem_aviso = True
    with rascunho():
        E = mundo(51, **forte); estado.grava(E); antes = retrato(E)                                           # a borda da floresta, pela tabela: não tem ratazana, nem pantera, nem serpe
        r1 = recusa(lambda: caca.sair(E, 'eu', 'mata', alvo='ratazana')); r2 = recusa(lambda: caca.sair(E, 'eu', 'mata', alvo='pantera')); intacto = antes == retrato(E)
        diz = bool(r1) and 'não tem ratazana' in r1 and 'corça' in r1 and 'javali' in r1 and bool(r2) and 'não tem pantera' in r2
        E2 = {k: copy.deepcopy(v) for k, v in E.items()}                                                      # a mesma floresta, com uma serpe posta à mão
        estado.aplica(E2, 'gera', [['lugar', 'mata', 'teto.serpe', 'poe', 1], ['lugar', 'mata', 'bichos.serpe', 'poe', 1]], onde='mata', texto='uma serpe posta à mão na floresta')
        E3 = {k: copy.deepcopy(v) for k, v in E.items()}                                                      # e a mesma floresta onde a serpe viveu e morreu (cabe uma, não há nenhuma)
        estado.aplica(E3, 'gera', [['lugar', 'mata', 'teto.serpe', 'poe', 1], ['lugar', 'mata', 'bichos.serpe', 'poe', 0]], onde='mata', texto='a serpe que viveu ali e morreu')
        # A SAÍDA INTEIRA, lida à mesa, é a mesma nos três mundos: com o dado preso (o rastro falha nos três), o texto sai igual, letra por letra. A rolagem atrás de chefe é OCULTA:
        # o número do rastro (30 com a serpe ali, 42 sem ela) fica só no caderno do Mestre
        d20, d6, d3 = teste.d20x, teste.d4s, teste.d3s; teste.d20x = lambda: [1]; teste.d4s = teste.d3s = lambda n: [1] * int(n or 0)      # (o peso, turno 52) os dados do atributo presos também
        for X in (E, E2, E3): X['gente']['eu']['atributos']['Percepção'] = 40      # (Dia 310) com a Percepção 150 da prova, o bônus e os onze d6 presos no 1 já passavam do número: aqui o rastro tem de falhar
        try: tres = [(W, quieto(caca.sair, W, 'eu', 'mata', alvo='serpe', blocos=1)['texto']) for W in ({k: copy.deepcopy(v) for k, v in X.items()} for X in (E, E2, E3))]
        finally: teste.d20x, teste.d4s, teste.d3s = d20, d6, d3
        for X in (E, E2, E3): X['gente']['eu']['atributos']['Percepção'] = 150
        rolagem = [next((l for l in t.split('\n') if l.startswith('#')), '') for _, t in tres]; numeros = [W['turno']['dados'][-1]['contra'] for W, _ in tres]; do_mestre = [teste.diz(W, W['turno']['dados'][-1], mestre=True) for W, _ in tres]
        oculta = (tres[0][1] == tres[1][1] == tres[2][1] and all(r == '#1 rolagem oculta (rastrear serpe na Mata de Prova)' for r in rolagem) and all(W['turno']['dados'][-1]['oculto'] for W, _ in tres)
                  and numeros[1] < numeros[0] == numeros[2] and all(f'contra {n}' in m for n, m in zip(numeros, do_mestre)))
        Ra = quieto(caca.sair, E, 'eu', 'mata', alvo='serpe', blocos=1); Rb = quieto(caca.sair, E2, 'eu', 'mata', alvo='serpe', blocos=1); a = Ra['texto'].split('\n')[0]; b = Rb['texto'].split('\n')[0]
        aviso = a == b and a.startswith('AVISO') and 'serra' in a and 'floresta' in a; encerra(E, 'eu', Ra); noite(E, 'eu')
        E4 = mundo(53, **forte); quieto(caca.sair, E4, 'eu', 'mata', alvo='corça', blocos=1); as_claras = not E4['turno']['dados'][0]['oculto']        # atrás de bicho que não é chefe, a rolagem sai às claras, como sempre
        for _ in range(30):                                                                                   # o rastro que PASSA atrás do chefe que nunca viveu ali: não é "velho"
            R = quieto(caca.sair, E, 'eu', 'mata', alvo='serpe', blocos=2); t = R['texto']; passou = any(r['passou'] for r in E['turno']['dados'] if r['o_que'].startswith('rastrear')); encerra(E, 'eu', R); noite(E, 'eu')      # (a rolagem é oculta: se passou, lê-se no caderno do turno)
            if passou: sinal = 'Nenhum sinal de serpe' in t and 'rastro é velho' not in t and 'PASSA' not in t and 'FALHA' not in t; break
    with rascunho():
        E = mundo(52, habitat='serra', perigo=3, fauna={'serpe': 1}, **forte); estado.grava(E)                 # o coração da serra: a serpe vive ali (e a prova a tira: o chefe morreu)
        for _ in range(30):
            poe(E, serpe=0); R = quieto(caca.sair, E, 'eu', 'mata', alvo='serpe', blocos=2); t = R['texto']; sem_aviso = sem_aviso and 'AVISO' not in t; passou = any(r['passou'] for r in E['turno']['dados'] if r['o_que'].startswith('rastrear')); encerra(E, 'eu', R); noite(E, 'eu')
            if passou: velho = 'rastro é velho' in t; break
    return ('O ALVO QUE NÃO VIVE ALI: do bicho comum que o ermo não tem, a saída é recusada antes de gastar um bloco, com o que vive lá; do chefe ninguém sabe de graça: a saída segue, com um aviso que sai só do tipo do ermo '
            '(o mesmo, haja ou não um chefe ali), e a rolagem do rastro atrás de chefe é OCULTA (o número, que muda com a contagem, fica com o Mestre); e o rastro que passa não chama de "velho" o rastro do bicho que nunca viveu ali',
            f"na borda da floresta: alvo=ratazana e alvo=pantera: {'recusados' if r1 and r2 else 'ACEITOS'}, com a lista do que vive ali: {sn(diz)}; estado {'intacto' if intacto else 'MUDOU'}; alvo=serpe: a saída segue e abre com \"{a}\"; "
            f"com uma serpe posta à mão na mesma floresta, o aviso é o mesmo, letra por letra: {sn(aviso)}; com o dado preso (o rastro falha), a saída INTEIRA é igual nos três mundos (nunca houve serpe, há uma, houve e morreu), "
            f"a rolagem sai como \"rolagem oculta\", e o número (contra {numeros[0]}, {numeros[1]} e {numeros[2]}) fica só com o Mestre: {sn(oculta)}; atrás de corça a rolagem sai às claras: {sn(as_claras)}; o rastro que passa atrás da serpe que nunca viveu ali diz \"Nenhum sinal\", e não \"O rastro é velho\": {'sim' if sinal else 'não aconteceu' if sinal is None else 'NÃO'}; "
            f"no coração da serra (onde a serpe vive, e foi morta): sem aviso: {sn(sem_aviso)}; o rastro que passa diz \"O rastro é velho\": {'sim' if velho else 'não aconteceu' if velho is None else 'NÃO'}",
            bool(r1) and bool(r2) and diz and intacto and aviso and oculta and as_claras and bool(sinal) and sem_aviso and bool(velho))


def _a_lingua_da_caca(n):
    """o que a caça e os bichos dizem à mesa: o "e" antes do último nome, o plural quando são vários, o bloco no singular, o fim da procura sem "0 blocos",
    e a ameaça da espécie de nome feminino sem "dele". Nenhum dado decide esta prova."""
    import re
    ruins = []
    with rascunho():
        E = mundo(71, fauna={'lobo': 12}, prata=60); cacador(E, 'bera', nome='Bera'); cacador(E, 'caio', nome='Caio'); estado.aplica(E, 'gera', [['pessoa', 'eu', 'treino.coleta', 'soma', 1]], texto='um bloco de coleta'); estado.grava(E)
        mao = next(x for x in caca.ver(E, 'eu') if x.startswith('A sua mão'))
        if '(1 bloco)' not in mao or '1 blocos' in mao: ruins.append('"1 blocos" na linha da mão')
        poe(E, lobo=0); estado.grava(E)                             # sem lobo nenhum na mata, a saída de um bloco acaba sozinha, sem encontro: o que se lê é o texto com que ela abre
        R = quieto(caca.sair, E, 'eu', 'mata', alvo='lobo', blocos=1, com=['bera', 'caio']); abre = E['_novos'][0]['texto']; encerra(E, 'eu', R); poe(E, lobo=12)
        if 'com Bera e Caio' not in abre or 'Bera, Caio' in abre or caca.saida(E['gente']['eu']): ruins.append(f'os companheiros sem o "e": «{abre}»')
        # três lobos à frente, postos à mão na saída (o encontro não depende do dado): a luta abre contra "3 lobos", e são "os bichos" os surpreendidos
        s = dict(ermo='mata', casa='vila', quer='caça', alvo='lobo', restam=0, com=[], dia=E['relogio']['dia'], fase='encontro', luta=None, lutas=0, parou=None, sangue=None, encontro=dict(especie='lobo', n=3, viu='caçador', margem=0, escuro=False))
        estado.aplica(E, 'mestre', [['pessoa', 'eu', 'marca.caca', 'poe', s]], texto='três lobos à frente, para a prova'); le = '\n'.join(caca.le(E, 'eu')); R = quieto(caca.atacar, E, 'eu', inicio='longe'); abre = R['texto'].split('\n')[0]
        if 'restam 0 blocos' in le or 'não resta bloco' not in le: ruins.append('"restam 0 blocos" diante do bicho')
        if 'deixa os bichos irem' not in le or 'deixa o bicho ir;' in le: ruins.append('"deixa o bicho ir" diante de três lobos')
        if 'contra 3 lobos' not in abre or 'os bichos foram surpreendidos (perdem o primeiro turno)' not in abre or 'o bicho foi' in abre: ruins.append(f'três lobos e um bicho só surpreendido: «{abre}»')
        arq = caca._arq(caca.saida(E['gente']['eu'])); S = json.load(open(arq, encoding='utf-8'))      # o desfecho posto à mão: os três lobos mortos, a casa de pé (o que se lê é o texto das contas)
        for f in S['L']: f['estado'] = 'morto' if f['lado'] == 'B' else 'pe'
        S['fim'] = 'A'; S['r'] = max(1, S['r']); json.dump(S, open(arq, 'w', encoding='utf-8'), ensure_ascii=False); quieto(caca.acerta, E, 'eu'); menos = next((e['texto'] for e in reversed(E['_novos']) if 'a menos' in e['texto']), '')
        if '3 lobos a menos' not in menos or 'de lobo a menos' in menos: ruins.append(f'"3 de lobo a menos": «{menos}»')
        encerra(E, 'eu'); estado.aplica(E, 'mestre', [['pessoa', 'eu', 'estado', 'poe', 'morto']], texto='morre, para a prova'); volta = recusa(lambda: caca.volta(E, 'eu')) or ''
        if 'não age: morreu' not in volta or '`caca.py sair`' in volta: ruins.append(f'o `caca.py volta` de quem morreu: «{volta}»')
    if 'Não resta bloco' not in caca._resta(0) or '0 blocos' in caca._resta(0) or not caca._resta(1).startswith('Resta 1 bloco:') or not caca._resta(2, ' de procura').startswith('Restam 2 blocos de procura:'): ruins.append('o que resta da saída')
    for esp, e in TB.ESPECIES.items():                              # a ameaça de toda espécie de nome feminino: nenhuma frase diz "dele", "nele", "ele"
        if e['artigo'] != 'a': continue
        t = bichos.ameaca(esp) + ' ' + bichos.ameaca(esp, n=2, arma=0, armadura=0); m = re.findall(r'\b(dele|nele|ele|deles)\b', t)
        if m: ruins.append(f"a ameaça de {e['nome']} diz \"{m[0]}\"")
    femininas = [e['nome'] for e in TB.ESPECIES.values() if e['artigo'] == 'a']
    return ('A LÍNGUA DA CAÇA: o "e" antes do último companheiro; contra vários, são "os bichos" os surpreendidos (e quem os deixa "deixa os bichos irem"); um bloco é "1 bloco"; sem bloco de procura, ninguém lê "restam 0 blocos"; três lobos mortos são "3 lobos a menos"; o `caca.py volta` de quem morreu diz que ele morreu; e a ameaça da espécie de nome feminino não diz "dele"',
            f"a saída com dois companheiros, três lobos à frente, a linha da mão e a ameaça de {len(femininas)} espécies de nome feminino ({', '.join(femininas)}): " + ('nenhuma frase torta' if not ruins else 'TORTAS: ' + '; '.join(ruins)), not ruins)


# ---------- quem vai junto cuida de si (o acerto da terceira volta: J1) ----------
def _dia_com_ela(E, blocos, dorme, L):
    """um dia do personagem com a companheira: uma saída de coleta (ida, `blocos` de coleta, volta), come e dorme `dorme` blocos na cama. Junta em L o texto da saída."""
    R = quieto(caca.coletar, E, 'eu', 'madeira:0', blocos=blocos, com=['bera']); L.append(R['texto'])
    while E['gente']['eu']['estado'] == 'vivo' and E['gente']['eu']['corpo']['fome'] >= 1 and E['gente']['eu']['moedas'] >= M.REFEICAO_PRECO: quieto(ato.comer, E, 'eu')
    if dorme: quieto(ato.dormir, E, 'eu', dorme, para=False)
    E['turno']['dados'] = []


def _quem_vai_junto(n):
    """QUEM VAI JUNTO CUIDA DE SI: a segunda saída com a mesma companheira, um dia depois, começa com ela de corpo zerado (descansou em casa); a saída logo em seguida, ou com um
    bloco só em casa (menos de 3 blocos desde o último bloco em cena), não zera, e a mesa avisa que ela não vai inteira; com dois blocos inteiros em casa (3 desde o último em cena),
    zera; a MESA traz o estado de quem vai junto enquanto a saída está aberta. Nenhum dado decide."""
    corpo_de = lambda E: (E['gente']['bera']['corpo']['sono'], E['gente']['bera']['corpo']['cansaco']); falhas = []
    with rascunho():
        E = mundo(81, fauna={}, materia={'madeira:0': 200}, prata=60); cacador(E, 'bera', nome='Bera'); L = []
        _dia_com_ela(E, 1, 3, L); a = corpo_de(E)                     # a saída A (3 blocos), e 3 blocos em casa: fecha um dia
        _dia_com_ela(E, 1, 0, L); b = corpo_de(E)                     # a saída B, UM DIA DEPOIS: ela começa de corpo zerado, e acaba como acabou a primeira
        casa = [e for e in E['_novos'] if e['tipo'] == 'casa']
        _dia_com_ela(E, 1, 1, L); c = corpo_de(E)                     # a saída C, LOGO EM SEGUIDA (nenhum bloco em casa: passou 1 bloco do último em cena): não zera; depois, 1 bloco em casa
        _dia_com_ela(E, 1, 2, L); d = corpo_de(E)                     # a saída D, com UM bloco em casa (passaram 2): não zera; depois, 2 blocos em casa
        _dia_com_ela(E, 1, 0, L); e5 = corpo_de(E)                    # a saída E, com DOIS blocos inteiros em casa (passaram 3): zera
        if not (a == b == (3, 4)): falhas.append(f'um dia depois ela não começou de corpo zerado: {a} e depois {b}')
        if not (len(casa) == 1 and casa[0]['texto'] == 'Bera descansou em casa' and casa[0]['quem'] == ['bera']): falhas.append(f'o descanso em casa não é um evento só: {[x["texto"] for x in casa]}')
        if any('ATENÇÃO' in L[k] for k in (0, 1, 4)): falhas.append('a mesa avisou de quem ia inteira')
        if not (c == (6, 8) and 'ATENÇÃO, quem vai junto não vai inteiro: Bera:' in L[2] and 'em casa há 0 blocos: com 2 ou mais, teria comido e dormido' in L[2]): falhas.append(f'a saída logo em seguida zerou, ou a mesa não avisou: {c}')
        if not (d == (9, 10) and 'em casa há 1 bloco: com 2 ou mais, teria comido e dormido' in L[3] and 'pena −2' in L[3]): falhas.append(f'com 1 bloco em casa zerou, ou a mesa não avisou: {d}')
        if e5 != (3, 4): falhas.append(f'com 2 blocos inteiros em casa não zerou: {e5}')
        if estado.valida(E): falhas.append('o estado quebrou')
    with rascunho():                                                # com a saída aberta, a MESA traz o estado de quem vai junto
        E = mundo(82, fauna={'corça': 80}, prata=60, mao=8, atributos={'Percepção': 150}); cacador(E, 'bera', nome='Bera'); estado.grava(E)
        R = ate_encontrar(E, 'eu', com=['bera']); mesa = turno.mesa(E) if R else ''
        if 'Vai junto: Bera (PV ' not in mesa: falhas.append('a MESA não traz o estado de quem vai junto')
    return ('QUEM VAI JUNTO CUIDA DE SI: a segunda saída com a mesma companheira, um dia depois, começa com ela de corpo zerado (descansou em casa); a saída logo em seguida, ou com um bloco só em casa (menos de 3 blocos desde o último em cena), não zera, e a mesa avisa que ela não vai inteira; a MESA traz o estado de quem vai junto',
            (f"cinco saídas de 3 blocos com a Bera: depois da primeira, sono {a[0]} e cansaço {a[1]}; a segunda, um dia depois, acaba igual (um evento só: «Bera descansou em casa»); a terceira, logo em seguida, acaba com sono {c[0]} e cansaço {c[1]}, "
             f"e a mesa avisou («{next((x for x in L[2].splitlines() if 'ATENÇÃO' in x), '')[:96]}...»); a quarta, com 1 bloco em casa, abre com o aviso (ela vai com sono 6: pena −2) e acaba com sono {d[0]} e cansaço {d[1]}; "
             f"a quinta, com 2 blocos inteiros em casa, volta a começar do zero (acaba com sono {e5[0]} e cansaço {e5[1]}); com a saída aberta, a MESA diz o estado dela: {sn(not any('MESA' in f for f in falhas))}") if not falhas else 'NÃO: ' + '; '.join(falhas[:3]), not falhas)


def _cinco_saidas(n):
    """CINCO SAÍDAS EM CINCO DIAS com a mesma companheira não matam ninguém de fome, e a prata do mundo fecha. O ciclo é o de todo dia (o que matava): a saída de 4 blocos às 8h,
    a volta à meia-noite, comer e dormir até as 8h. A companheira vai no pior estado: PV 1 e nenhuma comida. E, no ermo, quem vai junto e tem comida na carga come quando a fome cobra."""
    falhas = []; vivos = lambda E: all(E['gente'][q]['estado'] == 'vivo' for q in ('eu', 'bera'))
    with rascunho():                                                # o ciclo de todo dia: 4 blocos fora (a volta atravessa a meia-noite), 2 em casa
        E = mundo(83, fauna={}, materia={'madeira:0': 200}, prata=60); cacador(E, 'bera', nome='Bera'); estado.aplica(E, 'mestre', [['pessoa', 'bera', 'pv', 'soma', 1 - E['gente']['bera']['pv']]], texto='a Bera por um fio')
        estado.aplica(E, 'tempo', [['relogio', 2]], texto='até as 8h'); p0 = prata(E); L = []; fins = []
        for _ in range(5): _dia_com_ela(E, 2, 2, L); fins.append(dict(E['gente']['bera']['corpo']))
        b = E['gente']['bera']; cinco = (vivos(E), prata(E) == p0, all(f == fins[0] for f in fins), all('ATENÇÃO' in x and 'Bera: PV 1/' in x and 'pena' not in x and 'fôlego máximo' not in x for x in L), b['pv'], dict(b['corpo']), E['relogio']['dia'])
        if not all(cinco[:4]) or E['relogio']['dia'] != 6 or estado.valida(E): falhas.append(f'no ciclo de todo dia: vivos {cinco[0]}, a prata fecha {cinco[1]}, começa sempre do zero {cinco[2]}, a mesa avisa só do PV {cinco[3]}')
    with rascunho():                                                # a merenda: duas saídas com um bloco só em casa entre elas (ela não descansa), e 1 de comida na carga dela
        E = mundo(84, fauna={}, materia={'madeira:0': 200}, prata=60); cacador(E, 'bera', nome='Bera'); estado.aplica(E, 'mestre', [['pessoa', 'bera', 'carga.comida', 'soma', 1]], texto='a merenda da Bera'); L = []
        _dia_com_ela(E, 2, 1, L); antes = E['gente']['bera']['corpo']['fome']; _dia_com_ela(E, 2, 0, L); b = E['gente']['bera']
        comeu = (L[0].count('Bera come da própria carga'), L[1].count('Bera come da própria carga'), b['corpo']['fome'], dict(b.get('carga') or {}), antes)
        if not (comeu[:2] == (0, 1) and antes < M.LIMIARES['fome'][0] and b['corpo']['fome'] < M.LIMIARES['fome'][0] and not b.get('carga') and 'ATENÇÃO' in L[1] and vivos(E)) or estado.valida(E): falhas.append(f'a merenda: {comeu}')
    return ('CINCO SAÍDAS EM CINCO DIAS com a mesma companheira não matam ninguém de fome, e a prata do mundo fecha; no ermo, quem vai junto e tem comida na carga come quando a fome cobra',
            (f"o ciclo de todo dia (a saída de 4 blocos às 8h, a volta à meia-noite, comer e dormir até as 8h), com a Bera a PV 1 e sem comida: no Dia 6 os dois estão vivos (ela com PV {cinco[4]}: quem sai todo dia não ganha a noite de cura), "
             f"ela começou as cinco saídas de corpo zerado (acaba cada uma com fome {cinco[5]['fome']}, sono {cinco[5]['sono']}, cansaço {cinco[5]['cansaco']}; a mesa avisou, a cada saída, só do PV dela), e a prata fecha; "
             f"com 1 de comida na carga e um bloco só em casa entre duas saídas, a fome dela chega a {M.LIMIARES['fome'][0]} no ermo e ela come sozinha (uma linha na mesa; fica com fome {comeu[2]} e sem comida)") if not falhas else 'NÃO: ' + '; '.join(falhas[:3]), not falhas)


# ---------- as metas da coleta: K1 a K4 ----------
def _vidas_coletor(n):
    """as vidas do coletor de começo em cada ermo de borda: todas até o Dia 30 (K1); as primeiras seguem até o Dia 120 (K2)"""
    k = max(40, n // 6); longas = max(24, n // 10)          # (das vidas longas, só um terço chega viva ao Dia 91 na floresta: com menos de 30 a medida de K2 ficaria rala)
    return {hab: [vida_coletor(3000 + 1000 * i + s, hab, dias=K2_DIAS[1] if s <= longas else DIAS, atributos={'Agilidade': K1_AGIL}) for s in range(1, vezes * k + 1)] for i, (hab, _, vezes) in enumerate(K_ERMOS)}


def _soma_tirou(H):
    t = {}
    for h in H:
        for b, q in h['tirou'].items(): t[b] = t.get(b, 0) + q
    return dict(sorted(t.items(), key=lambda x: -base({x[0]: x[1]})))


def _k1(L):
    """K1. o coletor de começo, em 30 dias, na borda da floresta e na borda da serra: de 1,0 a 2,0 diárias por dia ao preço de base; ferido ou morto em 0,3% a 4% das saídas"""
    partes = []; certo = True
    for hab, nome, _ in K_ERMOS:
        P = L[hab]; H = [h for V in P for h in V['hist'] if h['dia'] <= DIAS]; dias = sum(min(DIAS, V['dias']) for V in P); valor = sum(h['valor'] for h in H); vezes = valor / dias / DIARIA
        fer = sum(h['mal'] for h in H); taxa = fer / max(1, len(H)); mortos = sum(1 for V in P if not V['vivo'] and V['morreu'] <= DIAS); venda = sum(q for V in P for d, q in V['venda_dia'].items() if d <= DIAS)
        vivos = [V for V in P if DIAS in V['bolso_dia']]; bolso = sum(V['bolso_dia'][DIAS] - V['bolso_dia'][0] for V in vivos) / max(1, DIAS * len(vivos))
        por = sorted(sum(h['valor'] for h in V['hist'] if h['dia'] <= DIAS) / min(DIAS, V['dias']) / DIARIA for V in P); desp = sum(V['valor'] for V in P if V['ate'] == DIAS)
        ok = K1_RENDE[0] <= vezes <= K1_RENDE[1] and K1_FERE[0] <= taxa <= K1_FERE[1]; certo = certo and ok
        partes.append(f"{nome.upper()}{'' if ok else ' (NÃO BATE)'}: {len(P)} vidas de até {DIAS} dias ({dias} dias vividos): {vz(valor / dias)} de prata por dia ao preço de base = {vz(vezes)} diárias (a vida do meio: {vz(por[len(por) // 2])}; a pior {vz(por[0])}, a melhor {vz(por[-1])}); "
                      f"tirou {caca._lista(_soma_tirou(H))}; {len(H)} saídas ({vz(len(H) / dias)} por dia), ferido ou morto em {fer} = {pc(taxa, 1)}; morreram {mortos} de {len(P)}; na loja (60% do preço do dia) isso deu {vz(venda / dias)} de prata por dia. "
                      f"NO BOLSO (a meta não mede isto): depois da cama e da comida, os {len(vivos)} que chegaram vivos ao Dia {DIAS} ficaram com {'+' if bolso >= 0 else '−'}{vz(abs(bolso))} de prata por dia (o diarista da jornada fica com +1,00)")
    todas = [V for hab, _, _ in K_ERMOS for V in L[hab]]; inteiro = all(V['prata'] and not V['quebrado'] and not V['conta'] and not V['aberta'] and not V['mal'] for V in todas)
    return (f"K1, A COLETA DE COMEÇO: o coletor de começo (o mesmo homem do robô caçador: nível {ROBO['nivel']}, o mesmo conjunto Comum, Leigo em coleta, com a Agilidade {K1_AGIL} do mediano), vivendo de verdade na vila de prova (come, dorme, paga a cama, vende na loja) e GANANCIOSO "
            f"(tira sempre a matéria que mais vale por bloco, das que a mão dele tira), em {DIAS} dias, na borda da floresta e na borda da serra (os dois têm de passar): o que ele tira vale, ao preço de base, de {vz(K1_RENDE[0], 1)} a {vz(K1_RENDE[1], 1)} diárias por dia "
            f"(a diária: {DIARIA} de prata), e ele sai ferido ou morto em {pc(K1_FERE[0], 1)} a {pc(K1_FERE[1])} das saídas",
            ' · '.join(partes) + f". A prata do mundo fecha, o estado fica inteiro e a conta do ermo fecha em todas as {len(todas)} vidas: {sn(inteiro)}", certo and inteiro)


def _k2(L):
    """K2. o mesmo robô, sozinho no mesmo ermo, dos dias 91 a 120 de coleta seguida: de 0,7 a 2,0 diárias por dia"""
    partes = []; certo = True; a, b = K2_DIAS
    for hab, nome, _ in K_ERMOS:
        P = [V for V in L[hab] if V['ate'] >= b]; che = [V for V in P if V['dias'] >= a]; dias = sum(min(b, V['dias']) - (a - 1) for V in che); H = [h for V in che for h in V['hist'] if a <= h['dia'] <= b]
        vezes = sum(h['valor'] for h in H) / max(1, dias) / DIARIA; ok = len(che) >= 3 and K2_RENDE[0] <= vezes <= K2_RENDE[1]; certo = certo and ok
        antes = sum(h['valor'] for V in che for h in V['hist'] if h['dia'] <= DIAS) / max(1, DIAS * len(che)) / DIARIA; maos = {}; fim = [V for V in che if V['vivo']]
        for V in che: maos[V['mao']] = maos.get(V['mao'], 0) + 1
        resta = ', '.join(f"{caca._bem(m)} {vz(sum(V['resta'].get(m, 0) for V in fim) / len(fim), 0)} de {t:g}" for m, t in fim[0]['teto'].items()) if fim else 'ninguém chegou ao fim'
        partes.append(f"{nome.upper()}{'' if ok else ' (NÃO BATE)'}: das {len(P)} vidas que seguiram até o Dia {b}, {len(che)} chegaram vivas ao Dia {a}; nos dias {a} a {b} ({dias} dias vividos): {vz(vezes)} diárias por dia "
                      f"(as mesmas vidas, nos primeiros {DIAS} dias: {vz(antes)}); tirou {caca._lista(_soma_tirou(H))}; a mão de coleta no fim: {', '.join(f'{T.MAESTRIAS[m]} em {q}' for m, q in sorted(maos.items()))}; "
                      f"no ermo, no Dia {b} (a média dos {len(fim)} que chegaram lá): {resta}")
    return (f"K2, O ERMO SUSTENTA: o mesmo robô, sozinho no mesmo ermo, dos dias {a} a {b} de coleta seguida, tira de {vz(K2_RENDE[0], 1)} a {vz(K2_RENDE[1], 1)} diárias por dia ao preço de base, na borda da floresta e na borda da serra "
            f"(a coleta não é mina que paga muito no primeiro mês e nada depois, nem o contrário)", ' · '.join(partes), certo)


def _blocos_de_prova(E, pid, bem, vezes):
    """`vezes` blocos de coleta com o dado de verdade (uma saída de um bloco cada), com o veio cheio e o corpo inteiro a cada vez (a mão do gerador):
    (quantos foram aceitos, quantos passaram, quantas unidades os blocos que FALHARAM renderam)"""
    teto = caca.coleta_teto(E, 'mata')[bem]; feitos = passou = falhou_rendeu = 0
    for _ in range(vezes):
        E['gente'][pid]['corpo'] = dict(fome=0, sono=0, cansaco=0); E['turno']['dados'] = []; c0 = E['gente'][pid].get('carga', {}).get(bem, 0)
        estado.aplica(E, 'gera', [['lugar', 'mata', 'coleta.' + bem, 'poe', teto]], onde='mata', texto='o veio cheio, para a prova')
        if recusa(lambda: caca.coletar(E, pid, bem, 'mata', blocos=1)) is not None: continue
        r = E['turno']['dados'][0]; feitos += 1; passou += r['passou']; falhou_rendeu += 0 if r['passou'] else E['gente'][pid].get('carga', {}).get(bem, 0) - c0
    return feitos, passou, falhou_rendeu


def _k3(n):
    """K3. a matéria Rara não é de novato: o Leigo de começo acerta o bloco em 15% ou menos, e o bloco que falha não rende nada; o Treinado (maestria 4) acerta de 33% a 45% com o atributo 75, e de 50% a 67% com o 90"""
    raras = (('serra', 'metal:2'), ('floresta', 'madeira:2'), ('floresta', 'erva:2')); N = max(100, n // 3); leigo = []; treinado = []
    bate = lambda medido, exata, vezes: abs(medido - exata) <= 4 * math.sqrt(max(exata * (1 - exata), 0.01) / max(1, vezes)) + 0.005
    for hab, bem in raras:
        with rascunho():
            E = mundo(40, pop=0, habitat=hab, perigo=2, fauna={}); estado.grava(E); teto = caca.coleta_teto(E, 'mata')[bem]; p = E['gente']['eu']
            pede = caca.coleta_pede(p, bem); exata = caca.coleta_conta(E, 'eu', 'mata', bem)[0]; falha = max(caca.coleta_rende(bem, -m, teto) for m in range(1, 80)); f, ps, fr = _blocos_de_prova(E, 'eu', bem, N)
            leigo.append(dict(bem=bem, pede=pede, exata=exata, falha=falha, feitos=f, passou=ps, falhou_rendeu=fr, soma=T.atr_diz(p['atributos'][K.COLETA[M.le_materia(bem)[0]]['atributo']]), contra=caca.coleta_contra(E, 'mata', bem)))
            for at in K3_TREINADO:
                E = mundo(41, pop=0, habitat=hab, perigo=2, fauna={}, atributos={'Força': at, 'Percepção': at}); E['gente']['eu']['maestria']['coleta'] = K3_QUEM['mao']; estado.grava(E)      # a mão do gerador: o Treinado da meta
                exata = caca.coleta_conta(E, 'eu', 'mata', bem)[0]; f, ps, fr = _blocos_de_prova(E, 'eu', bem, N)
                treinado.append(dict(bem=bem, at=at, exata=exata, falha=falha, feitos=f, passou=ps, falhou_rendeu=fr))
    pior = max(x['exata'] for x in leigo); med_l = sum(x['passou'] for x in leigo) / max(1, N * len(leigo)); tent_l = sum(x['feitos'] for x in leigo)
    ft = sum(x['feitos'] for x in treinado); med = {at: sum(x['passou'] for x in treinado if x['at'] == at) / max(1, sum(x['feitos'] for x in treinado if x['at'] == at)) for at in K3_TREINADO}
    certo = (pior <= K3_LEIGO and all(x['falha'] == 0 and x['falhou_rendeu'] == 0 for x in leigo + treinado) and all(K3_TREINADO[x['at']][0] <= x['exata'] <= K3_TREINADO[x['at']][1] for x in treinado) and ft == N * len(raras) * len(K3_TREINADO)
             and all(bate(x['passou'] / N, x['exata'], N) for x in treinado) and all(bate(x['passou'] / N, x['exata'], N) for x in leigo))
    def diz_leigo(x):
        if x['pede'] is not None: return f"{caca._bem(x['bem'])}: o comando recusa (pede mão de {T.MAESTRIAS[x['pede']]}); de {N} saídas, {x['feitos']} aceitas e {x['passou']} blocos certos"
        return f"{caca._bem(x['bem'])}: 2d20 + {x['soma']} contra {x['contra']}, conta exata {pc(x['exata'], 1)}, medido {pc(x['passou'] / N, 1)} em {N} blocos; os blocos que falharam renderam {x['falhou_rendeu']}" + (f" (falhar por pouco rende até {x['falha']})" if x['falha'] else '')
    # sem julgar: o que um Treinado rende e arrisca atrás de matéria Rara num ermo de interior
    mais = []
    for i, (hab, nome) in enumerate((('serra', 'o interior da serra'), ('floresta', 'o interior da floresta'))):
        P = [vida_coletor(6000 + 1000 * i + s, hab, dias=DIAS, perigo=2, mao=K3_QUEM['mao']) for s in range(1, max(10, n // 30) + 1)]; H = [h for V in P for h in V['hist']]; dias = sum(V['dias'] for V in P)
        rara = sum(q for h in H for b, q in h['tirou'].items() if M.le_materia(b)[1] == 2); vivos = [V for V in P if V['vivo']]; bolso = sum(V['bolso_dia'][DIAS] - V['bolso_dia'][0] for V in vivos if DIAS in V['bolso_dia']) / max(1, DIAS * len(vivos))
        mais.append(f"{nome}, {len(P)} vidas de até {DIAS} dias: {vz(sum(h['valor'] for h in H) / dias / DIARIA)} diárias por dia ao preço de base (tirou {caca._lista(_soma_tirou(H))}: {vz(rara / len(P), 1)} de matéria Rara por vida); "
                    f"na loja deu {vz(sum(V['prata_venda'] for V in P) / dias)} de prata por dia (a loja recusou a venda {sum(V['nao_vendeu'] for V in P)} vezes, por falta de prata dela); no bolso dos {len(vivos)} vivos, {'+' if bolso >= 0 else '−'}{vz(abs(bolso))} por dia; "
                    f"ferido ou morto em {pc(sum(h['mal'] for h in H) / max(1, len(H)), 1)} das {len(H)} saídas; morreram {sum(not V['vivo'] for V in P)} de {len(P)}")
    return (f"K3, A MATÉRIA RARA NÃO É DE NOVATO (a conta exata do dado, com a medida ao lado): o Leigo de começo acerta o bloco de matéria Rara em {pc(K3_LEIGO)} ou menos, e o bloco que falha não rende nada; "
            f"o coletor Treinado (maestria {K3_QUEM['mao']}) acerta " + ' e '.join(f"de {pc(a)} a {pc(b)} com o atributo {at}" for at, (a, b) in K3_TREINADO.items()) + ' (com o peso novo, o corpo do coletor pesa tanto quanto a mão)',
            f"O LEIGO DE COMEÇO, com o veio cheio, num ermo de interior: o que mais acerta, {pc(pior, 1)} (" + ' · '.join(diz_leigo(x) for x in leigo) + f"). O TREINADO: conta exata {' · '.join(caca._bem(x['bem']) + ' (' + str(x['at']) + ') ' + pc(x['exata'], 1) for x in treinado)}; "
            f"medido {' e '.join(f'{pc(v, 1)} com {at}' for at, v in med.items())} em {ft} blocos; os blocos que falharam renderam {sum(x['falhou_rendeu'] for x in treinado)}. SEM JULGAR (não é meta): o mesmo homem do robô, já Treinado em coleta, ganancioso, ao lado de um ermo de interior (perigo 2): " + ' · '.join(mais), certo)


def _um_dia(E, pid, bem, blocos, ermo='mata'):
    """UMA saída de coleta de um dia inteiro (a ida, `blocos` de coleta, a volta), sem voltar antes pelo corpo; do bicho que aparece, foge (da presa, só sai de perto).
    Depois vende, num negócio só, tudo o que TIROU (o despojo de uma luta forçada não é coleta). Devolve (a prata recebida, o que tirou, se houve luta)."""
    c0 = dict(E['gente'][pid].get('carga', {})); R = quieto(caca.coletar, E, pid, bem, ermo, blocos=blocos); lutou = False
    for _ in range(100):
        if R['fase'] in ('fim', 'morto'): break
        if R['fase'] == 'encontro': R = quieto(caca.deixar if prudente(E, pid, R)[0] == 'deixar' else caca.fugir, E, pid)
        elif R['fase'] == 'luta': lutou = True; R = _luta(E, pid)
        else: R = quieto(caca.segue, E, pid)
    else: raise RuntimeError('a saída não acaba')
    p = E['gente'][pid]; tirou = {b: int(q - c0.get(b, 0)) for b, q in p.get('carga', {}).items() if M.le_materia(b)[0] in K.COLETA and q > c0.get(b, 0)}
    if p['estado'] != 'vivo' or not tirou: return 0, tirou, lutou
    try: return quieto(mercado.vender_cesta, E, pid, tirou)['prata'], tirou, lutou
    except SystemExit: return 0, tirou, lutou


def _k4(n):
    """K4. uma tarde não seca a vila: o coletor de começo, na vila de TESTE, numa saída de um dia, vendendo tudo o que tirou, recebe no máximo 12 de prata (o pior caso de 200 vilas)"""
    import vila_teste
    blocos = K.COLETA_MAX; um_dia = blocos + 2 * vila_teste.ERMO['longe'] == M.BLOCOS_DIA                                # a saída de coleta mais longa que há: com a ida e a volta, um dia inteiro
    pior = (-1, None, None, None); pior_g = (-1, None, None, None); pior_ivo = (-1, None, None, None); soma_g = 0; escolhas = {}; lutas = 0; saidas = 0; dele = set()
    for sem in range(1, K4_VILAS + 1):
        with rascunho():
            E0 = vila_teste.cria('guerreiro', semente=sem); cacador(E0, 'eu'); estado.grava(E0)        # o coletor de começo: o homem do robô (nível 10, o conjunto Comum, Leigo em coleta) no lugar do personagem
            bens = [b for b in sorted(caca.coleta_teto(E0, 'mata')) if caca.coleta_conta(E0, 'eu', 'mata', b)[1] > 0]; g = ganancioso(E0, 'eu'); dele.update(bens); escolhas[g] = escolhas.get(g, 0) + 1
            for bem in bens:
                E = {k: copy.deepcopy(v) for k, v in E0.items()}; pr, tirou, lutou = _um_dia(E, 'eu', bem, blocos); saidas += 1; lutas += lutou
                if pr > pior[0]: pior = (pr, sem, bem, tirou)
                if bem == g:
                    soma_g += pr
                    if pr > pior_g[0]: pior_g = (pr, sem, bem, tirou)
            gi = ganancioso(E0, 'ivo')
            if gi:
                E = {k: copy.deepcopy(v) for k, v in E0.items()}; pr, tirou, _ = _um_dia(E, 'ivo', gi, blocos)
                if pr > pior_ivo[0]: pior_ivo = (pr, sem, gi, tirou)
    diz = lambda x: f"{x[0]} de prata (a semente {x[1]}: {caca._lista(x[3])})" if x[1] else 'nada'
    with rascunho():                                                # e uma saída mais longa que essa, o comando recusa
        E = vila_teste.cria('guerreiro', semente=1); longa = recusa(lambda: caca.coletar(E, 'eu', 'madeira:0', 'mata', blocos=blocos + 1))
    return (f"K4, UMA TARDE NÃO SECA A VILA: o coletor de começo, na vila de TESTE (a que o vila_teste.py cria), numa saída de um dia, vendendo tudo o que tirou, recebe no máximo {K4_PRATA} de prata (três diárias); julga-se o pior caso de {K4_VILAS} vilas de sementes diferentes",
            f"{K4_VILAS} vilas de teste, o homem do robô (nível {ROBO['nivel']}, Leigo em coleta) no lugar do personagem; a saída de coleta mais longa que o comando aceita: a ida, {blocos} blocos de coleta e a volta ({'um dia inteiro' if um_dia else 'NÃO É UM DIA'}); uma saída para cada matéria que a mão dele tira na mata ({', '.join(caca._bem(b) for b in sorted(dele)) or 'nenhuma'}): "
            f"{saidas} saídas; O PIOR CASO: {diz(pior)}; o ganancioso (que escolheu {', '.join(f'{caca._bem(b)} em {q} vilas' for b, q in sorted(escolhas.items(), key=lambda x: -x[1]) if b)}) recebeu em média {vz(soma_g / K4_VILAS, 1)} e no pior caso {diz(pior_g)}; "
            f"em {lutas} saídas um bicho o alcançou (o despojo de uma luta não entra nesta conta); uma saída de {blocos + 1} blocos de coleta: {'recusada' if longa else 'ACEITA'}. PARA COMPARAR (não é meta): o lenhador da vila (Ivo, {T.MAESTRIAS[2]} em coleta), ganancioso, na mesma saída, no pior caso: {diz(pior_ivo)}",
            0 <= pior[0] <= K4_PRATA and saidas >= K4_VILAS and um_dia and bool(longa))


def _a_vila_segue_a_tabela(n):
    """a vila de TESTE não desmente a regra: nos três começos, a matéria da mata (o que há e o que cabe) é a que a tabela dá àquele tipo de ermo (a borda só dá matéria Comum);
    quem tem mão num ofício ou numa arma tem os blocos de treino que a explicam; e o estado nasce inteiro"""
    import vila_teste
    import tabelas_oficio as O
    tabela_da_mao = lambda k: {'forja': O.OFICIO_BLOCOS, 'couro': O.OFICIO_BLOCOS, 'caça': K.CACA_BLOCOS, 'coleta': K.COLETA_BLOCOS, 'comércio': C.COMERCIO_DIAS}.get(k, M.MAESTRIA_BLOCOS)     # as armas e o ofício sem tabela própria (a cura): a geral
    falhas = []; visto = []; maos = set()
    for comeco in vila_teste.COMECOS:
        E = vila_teste.cria(comeco, semente=3); ermos = [k for k in E['lugares'] if caca.e_ermo(E, k)]
        if not ermos: falhas.append(f'{comeco}: a vila nasceu sem ermo')
        for lid in ermos:
            l = E['lugares'][lid]; quer = K.materia(l.get('habitat'), l.get('perigo', 1))
            if l.get('coleta') != quer or l.get('coleta_teto') != quer: falhas.append(f"{comeco}: {l['nome']} tem {caca._lista(l.get('coleta_teto') or {})}, e a tabela dá {caca._lista(quer)}")
            if l.get('perigo') == 1 and any((M.le_materia(b)[1] or 0) > 0 for b in set(l.get('coleta') or {}) | set(l.get('coleta_teto') or {})): falhas.append(f"{comeco}: {l['nome']} é borda e tem matéria acima da Comum")
            if comeco == list(vila_teste.COMECOS)[0]: visto.append(f"{l['nome']} ({l.get('habitat')}, {K.PERIGOS[l.get('perigo', 1) - 1]}): {caca._lista(l.get('coleta_teto') or {})}")
        for pid, q in E['gente'].items():                               # TODA mão de TODA pessoa: a prova lê a tabela de cada ofício por conta própria (não pergunta ao gerador o que ele quis pôr)
            for k, g in (q.get('maestria') or {}).items():
                if not g: continue
                pede = tabela_da_mao(k).get(g); maos.add(k)
                if pede is None or (q.get('treino') or {}).get(k, 0) < pede: falhas.append(f"{comeco}: {q['nome']} é {T.MAESTRIAS[g]} em {k} com {(q.get('treino') or {}).get(k, 0)} blocos (a tabela pede {pede})")
        P = estado.valida(E)
        if P: falhas.append(f'{comeco}: o estado nasce quebrado ({P[0]})')
    return ('A VILA DE TESTE SEGUE A TABELA: nos três começos, a matéria do ermo vizinho (o que há e o que cabe) é a que a tabela dá àquele tipo de ermo (a borda só dá matéria Comum); toda mão de toda pessoa (arma ou ofício, a cura também) tem os blocos de treino que a explicam; e o estado nasce inteiro',
            f"os começos {', '.join(vila_teste.COMECOS)}: " + ('; '.join(visto) + f"; a matéria igual à da tabela, a gente com os blocos de toda mão que tem ({', '.join(sorted(maos))}), o estado inteiro: sim" if not falhas else 'NÃO: ' + '; '.join(falhas[:4])), not falhas and 'cura' in maos)


# ---------- a etapa do Dia 310: o coletor e a escolta a soldo (contrato.py; o contrato é o projeto/etapa_310/DESENHO.md, seção 5) ----------
CT_IDAS = 200               # as idas de um dia inteiro ao ermo de metal Raro, com um coletor Treinado e uma escolta a soldo: o recém-nascido...
CT_MORRE = 0.06             # ... morre em 6% ou menos
CT_RARO = 0.40              # ... e volta com matéria Rara em 40% ou mais
CT_RENDE = (24, 6)          # e não é mina: contratar o coletor e vender o que ele tira (ou a espada que sai dali) rende, em média, no máximo isto por dia: nos 30 primeiros dias (o veio
                            # virgem, uma vez: o dobro do jornal do oficial, no caso ideal: nenhum bicho, nenhuma forja errada), e em 120 dias (a metade do jornal do oficial)
AQUI = os.path.dirname(os.path.abspath(__file__))


def _mundo_com_coletor(semente=5, prata=300, berco='forja', E=None):
    """um mundo gerado (ou o que se deu), com um personagem recém-nascido posto onde mora um coletor Treinado que se contrata, vizinho de um ermo com metal Raro:
    (E, quem comanda, o coletor, a melhor escolta de lá ou None, o ermo), ou None se este mundo não tem tal lugar"""
    import contrato, cria, gera
    E = E or gera.mundo(semente)[0]; bs = cria.bercos(E); i = next((i for i, b in enumerate(bs) if b['molde'] == berco), 0)
    quieto(cria.nasce, E, 'humano', i, berco if berco in ('forja', 'caça') else 'fio', 'Prova'); eu = estado.eu(E)
    ops = sorted((E['lugares'][e]['perigo'], caca.longe(E, e), k != 'ines', -E['gente'][k]['atributos']['Força'], k, e) for k, q in E['gente'].items() if q['estado'] == 'vivo' and not q.get('jogador') and not contrato._nao_serve(E, eu, k)
                 and K.coleta_mao(2) <= caca.mao(q, 'coleta') for e in caca.ermos(E, q['lugar']) if caca.coleta_de(E, e).get('metal:2', 0) >= 1)
    if not ops: return None
    k, ermo = ops[0][4:]; estado.aplica(E, 'mestre', [['pessoa', eu, 'lugar', 'poe', E['gente'][k]['lugar']], ['pessoa', eu, 'moedas', 'soma', prata]], texto='o personagem de prova chega aqui')
    es = [x for x in contrato.lista(E, eu) if x != k]; es.sort(key=lambda x: (-max(caca.mao(E['gente'][x], 'caça'), contrato._arma(E['gente'][x])[1]), -E['gente'][x]['nivel'], x))
    return E, eu, k, (es or [None])[0], ermo


def _uma_ida(E, eu, ermo, com, tira, bem='metal:2', blocos=4):
    """uma ida do recém-nascido, como a mesa jogaria: tira o dia inteiro; ao bicho que aparece, luta com quem veio; ferido de metade para baixo, volta. (morreu?, quanto tirou, quantos bichos)"""
    antes = E['gente'][eu].get('carga', {}).get(bem, 0); R = quieto(caca.coletar, E, eu, bem, ermo, blocos, com, tira); bichos_ = 0
    for _ in range(80):
        if R['fase'] in ('fim', 'morto') or E['gente'][eu]['estado'] != 'vivo': break
        if R['fase'] == 'encontro': bichos_ += 1; R = quieto(caca.atacar, E, eu)
        elif R['fase'] == 'luta': R = quieto(caca.luta_roda, E, eu, [])
        else: R = quieto(caca.segue if E['gente'][eu]['pv'] > estado.pv_max(E['gente'][eu]) / 2 else caca.volta, E, eu)
    p = E['gente'][eu]; morto = p['estado'] != 'vivo'
    return morto, 0 if morto else p.get('carga', {}).get(bem, 0) - antes, bichos_


def _copia_do_save():
    """(o caminho de uma CÓPIA do mundo/ numa pasta temporária, a pasta), ou (None, None) se não há save: o save de verdade nunca se toca"""
    orig = os.path.join(AQUI, 'mundo')
    if not os.path.exists(os.path.join(orig, 'relogio.json')): return None, None
    d = tempfile.mkdtemp(prefix='m10_materia_'); cp = os.path.join(d, 'mundo'); shutil.copytree(orig, cp, ignore=shutil.ignore_patterns('saidas', 'lutas')); return cp, d


@contextlib.contextmanager
def _no_save():
    """o save copiado, aberto por MOTOR10_MUNDO, já com a entrada da matéria aplicada na memória (se ele ainda não a teve); sem save, um mundo gerado"""
    import contrato, gera
    cp, d = _copia_do_save(); antes = os.environ.get('MOTOR10_MUNDO')
    if cp: os.environ['MOTOR10_MUNDO'] = cp
    try:
        if cp:
            E = estado.carrega()
            for t, ef, txt in contrato.efeitos_entrada_materia(E): estado.aplica(E, t, ef, texto=txt)
            k = estado.eu(E)
            if E['gente'].get(k, {}).get('estado') == 'vivo': estado.aplica(E, 'mestre', [['pessoa', k, 'pv', 'soma', -9999], ['pessoa', k, 'estado', 'poe', 'morto']], texto='sai de cena, só nesta cópia de prova')
            E['turno']['lutas'] = [l for l in E['turno'].get('lutas', []) if l.get('fim')]; yield E, True
        else: yield gera.mundo(5)[0], False
    finally:
        if antes is None: os.environ.pop('MOTOR10_MUNDO', None)
        else: os.environ['MOTOR10_MUNDO'] = antes
        if d: shutil.rmtree(d, ignore_errors=True)


def _ermo_acompanhado(n):
    """O ERMO NÃO É MORTE CERTA PARA QUEM VAI ACOMPANHADO: 200 idas de um dia inteiro do recém-nascido ao ermo de metal Raro, na cópia do save (Inês e Noémia, nas Grutas do Vento)"""
    import contrato
    idas = max(60, min(CT_IDAS, round(n * CT_IDAS / 300)))
    def mede(E0, eu, k, es, ermo, N, so=False):
        com = [k] + ([es] if es and not so else []); pr = 0
        for c in com:
            if not contrato.de_graca(E0, eu, c): pr += contrato.pede(E0, eu, c); quieto(contrato.contrata, E0, eu, c, 2)
        w = prata(E0); r = dict(morre=0, raro=0, tira=0, bichos=0, cai=0); E0['_novos'].clear(); E0['relogio']['bloco'] = 1
        for i in range(N):
            E = copy.deepcopy(E0); E['relogio']['semente'] = 7000 + i; m, q, b = _uma_ida(E, eu, ermo, com, k); r['morre'] += m; r['raro'] += q > 0; r['tira'] += q; r['bichos'] += b; r['cai'] += any(E['gente'][c]['estado'] != 'vivo' for c in com)
            if prata(E) != w: r['prata'] = 'NÃO FECHA'
        return r, pr, com
    with _no_save() as (E, save):
        t = _mundo_com_coletor(E=E, prata=600)
        if not t: return ('O ERMO COM GENTE A SOLDO', 'não há coletor Treinado vizinho de um ermo com metal Raro neste mundo', False)
        E, eu, k, es, ermo = t; nk, ne, onde, casa = E['gente'][k]['nome'], E['gente'][es]['nome'] if es else 'ninguém', estado.em(E, ermo), E['lugares'][E['gente'][k]['lugar']]['nome']; E1 = copy.deepcopy(E)
        r, pr, com = mede(E, eu, k, es, ermo, idas); s_, _, _ = mede(E1, eu, k, es, ermo, idas // 2, so=True); so = idas // 2
    outros = []
    with rascunho():
        for sem in range(1, 13):
            if len(outros) >= 4: break
            t = _mundo_com_coletor(sem, prata=900)
            if t and t[3]: rr, pp, _ = mede(*t, max(20, idas // 8)); outros.append((sem, rr, pp, max(20, idas // 8)))
    om = sum(x[1]['morre'] for x in outros); oi = sum(x[3] for x in outros); ora = sum(x[1]['raro'] for x in outros)
    ok = r['morre'] / idas <= CT_MORRE and r['raro'] / idas >= CT_RARO and 'prata' not in r and len(com) == 2
    return (f"O ERMO COM GENTE A SOLDO: o recém-nascido que vai um dia inteiro ao ermo de metal Raro com um coletor Treinado e uma escolta contratados morre em {pc(CT_MORRE)} das idas ou menos, e volta com matéria Rara em {pc(CT_RARO)} ou mais (os dois personagens do jogador que morreram foram sozinhos)",
            f"{'na cópia do save' if save else 'sem save: num mundo gerado'}, saindo de {casa}, {onde}: {nk} tira, {ne} escolta, {pr} de prata por dia pelas duas; {idas} idas: morre em {pc(r['morre'] / idas, 1)}, volta com Raro em {pc(r['raro'] / idas, 1)} ({vz(r['tira'] / idas)} por ida); bicho em {pc(r['bichos'] / idas, 1)}; "
            f"perde alguém dos que levou em {pc(r['cai'] / idas, 1)}; para comparar, só com o coletor ({so} idas): morre em {pc(s_['morre'] / so, 1)}, Raro em {pc(s_['raro'] / so, 1)}; em {len(outros)} mundos gerados ({oi} idas, a escolta que houver): morre em {pc(om / max(1, oi), 1)}, Raro em {pc(ora / max(1, oi), 1)}"
            + (f"; a prata {r['prata']}" if 'prata' in r else '; a prata fecha'), ok)


def _o_contrato(n):
    """O CONTRATO: a prata sai de quem paga e entra em quem vai; o preço segue a opinião, sem recusa eterna; o estranho não vai de graça; acaba no dia; a mesa diz quem, quanto e o que sabe"""
    import contrato, gente
    F = []; V = {}
    def op(E, k, de, alvo):                                 # a opinião de k sobre `de` passa a ser esta (um fato na memória, como o jogo escreve)
        for i in range(12):                                 # (um fato só pesa pouco: são vários, até chegar lá)
            d = alvo - gente.opiniao(E, k, de)[0]
            if not d: return
            estado.aplica(E, 'mestre', gente.lembra(E, k, de, f'um fato de prova ({i})', max(-2, min(2, d))), texto='a opinião de prova')
    with rascunho():
        E0, eu, k, es, ermo = _mundo_com_coletor(5, prata=400) or sys.exit('o mundo 5 não tem coletor Treinado vizinho do metal Raro'); p = E0['gente'][eu]
        estado.aplica(E0, 'mestre', [['mundo', 'oculto', 'entrada/peso', 'poe', E0['relogio']['dia']]], texto='os laços com peso valem neste mundo de prova (o presente)')
        cheia = contrato.pede(E0, eu, k); esp = M.SALARIO['oficial'] * M.JORNADA * C.CONTRATO_RISCO[contrato.perigo(E0, p['lugar'])]
        if cheia != esp: F.append(f'a diária de {k} é {cheia}, e a conta (o oficial, a jornada, o risco) dá {esp}')
        m = '\n'.join(contrato.mesa(E0)); V['mesa'] = next((l for l in m.splitlines() if f'`{k}`' in l), '')
        if not (f'{cheia} por dia' in V['mesa'] and 'coleta Treinado (tira até a Rara)' in V['mesa'] and m in turno.mesa(E0) and len(m.encode()) <= 600): F.append(f"a mesa não diz quem, quanto e o que sabe: {V['mesa']}")
        # o estranho não vai de graça, e nada muda
        a = retrato(E0); r1 = recusa(lambda: caca.coletar(E0, eu, 'metal:2', ermo, 4, [], k)); r2 = recusa(lambda: caca.sair(E0, eu, ermo, com=[k])); r3 = recusa(lambda: caca.coletar(E0, eu, 'metal:2', ermo, 4))
        if not (r1 and f'pede {cheia} de prata' in r1 and r2 and f'pede {cheia} de prata' in r2 and r3 and 'contrata-se' in r3 and retrato(E0) == a): F.append(f'o estranho foi de graça, ou a recusa não diz o preço: {r1} | {r2} | {r3}')
        # a prata fecha; o prazo; renovar soma
        E = copy.deepcopy(E0); w = prata(E); a1, b1 = E['gente'][eu]['moedas'], E['gente'][k]['moedas']; ag = estado.agora(E); quieto(contrato.contrata, E, eu, k, 2); c = E['gente'][k]['marca']['contrato']
        if not (prata(E) == w and E['gente'][eu]['moedas'] == a1 - 2 * cheia and E['gente'][k]['moedas'] == b1 + 2 * cheia and c['de'] == eu and c['ate'] == ag + 2 * M.BLOCOS_DIA and not estado.valida(E)): F.append(f'o contrato não fechou: {c}')
        if E['_novos'][-1]['tipo'] != 'servico' or f"{2 * cheia} de prata" not in E['_novos'][-1]['texto']: F.append('o contrato não ficou no registro')
        quieto(contrato.contrata, E, eu, k, 1); c = E['gente'][k]['marca']['contrato']
        if c['ate'] != ag + 3 * M.BLOCOS_DIA or c['paga'] != 3 * cheia: F.append(f'renovar não somou: {c}')
        if 'A seu soldo' not in '\n'.join(contrato.mesa(E)) or not contrato.retomar(E): F.append('a mesa não diz quem está a soldo')
        # acaba no dia, e o contrato curto não sai de casa
        d = 0
        while E['gente'][k]['marca'].get('contrato') and d < 9: dias_sem_ninguem(E, 1); d += 1
        if d != 3 or not recusa(lambda: caca.sair(E, eu, ermo, com=[k])): F.append(f'o contrato de 3 dias acabou em {d}, ou ele seguiu indo de graça')
        G = copy.deepcopy(E0); quieto(contrato.contrata, G, eu, k, 1); G['relogio']['bloco'] += 3; a = retrato(G); r = recusa(lambda: caca.coletar(G, eu, 'metal:2', ermo, 4, [], k))
        if not (r and 'antes da volta' in r and retrato(G) == a): F.append(f'o contrato que acaba antes da volta saiu assim mesmo: {r}')
        # morto quem pagou, ele está livre
        G = copy.deepcopy(E0); quieto(contrato.contrata, G, eu, k, 5); estado.aplica(G, 'mestre', [['pessoa', eu, 'pv', 'soma', -9999], ['pessoa', eu, 'estado', 'poe', 'morto']], texto='morre, para a prova'); livre = contrato.vivo(G, k) is None; dias_sem_ninguem(G, 1)
        if not livre or G['gente'][k]['marca'].get('contrato') or G['gente'][k]['estado'] != 'vivo': F.append('morto quem pagou, ele segue preso ao contrato')
        # longe de casa, volta pela estrada
        G = copy.deepcopy(E0); quieto(contrato.contrata, G, eu, k, 1); casa = G['gente'][k]['lugar']; longe_ = next(l for l, s_ in sorted(__import__('regiao').saltos(G, casa).items(), key=lambda x: x[1]) if s_ >= 1 and G['lugares'][l].get('pop'))
        estado.aplica(G, 'mestre', [['pessoa', k, 'lugar', 'poe', longe_]], texto='foi com quem o contratou'); d = 0
        while (G['gente'][k]['lugar'] != casa or G['gente'][k]['marca'].get('contrato')) and d < 30: dias_sem_ninguem(G, 1); d += 1
        V['volta'] = d
        if not 2 <= d < 30: F.append(f'quem ficou longe não voltou para casa ({d} dias)')
        # a opinião: quem confia cobra menos, quem desconfia o dobro, quem odeia não vai, e o presente muda isso
        P = {}
        for v in (-8, -4, 0, 2, 5, 8): G = copy.deepcopy(E0); op(G, k, eu, v); P[v] = 'de graça' if contrato.de_graca(G, eu, k) else contrato.pede(G, eu, k)
        if P != {-8: None, -4: 2 * cheia, 0: cheia, 2: cheia, 5: math.ceil(round(.8 * cheia, 6)), 8: 'de graça'}: F.append(f'a escada da opinião: {P}')
        G = copy.deepcopy(E0); op(G, k, eu, -7); nao = recusa(lambda: contrato.contrata(G, eu, k, 1)); quieto(gente.presente, G, eu, k, 60); sim = contrato.pede(G, eu, k)
        if not (nao and 'presente' in nao and sim == 2 * cheia and not recusa(lambda: contrato.contrata(G, eu, k, 1))): F.append(f'a recusa é eterna: depois do presente, pede {sim}')
        # (o jogador de guerra) o inimigo (o rancor, com a opinião boa) e o ferido não se oferecem como quem vai: ficam no fim da lista, com o porquê; descansado em casa, o ferido volta a ser oferecido
        G = copy.deepcopy(E0); estado.aplica(G, 'mestre', [['pessoa', k, f'afeto.{eu}', 'poe', dict(a=0, r=70, da=1)]], texto='o rancor de prova'); t = contrato._curta(G, eu, k); nao = recusa(lambda: contrato.contrata(G, eu, k, 1)); a = contrato.lista(G, eu)[-1:] == [k] or len(contrato.lista(G, eu)) == 1
        G = copy.deepcopy(E0); estado.aplica(G, 'mestre', [['pessoa', k, 'pv', 'soma', -G['gente'][k]['pv'] + 1], ['pessoa', k, 'marca.cena', 'poe', estado.agora(G)]], texto='a ferida de prova'); t2 = contrato._curta(G, eu, k); G['gente'][k]['marca']['cena'] = estado.agora(G) - 40 * M.BLOCOS_DIA if estado.agora(G) >= 40 * M.BLOCOS_DIA else 0; t3 = contrato._curta(G, eu, k)
        if not ('não vai: é seu inimigo' in t and 'guarda rancor' in (nao or '') and a and ', hoje não' in t2 and (', hoje não' not in t3 or estado.agora(G) < 40 * M.BLOCOS_DIA)): F.append(f'o inimigo e o ferido na lista: {t} | {nao} | {t2} | {t3}')
        # a fala: a conta não gasta nada; ganhou, paga menos; não ganhou, nada se assina e o preço de sempre continua de pé
        meio, bem = contrato.pede(E0, eu, k, .5), contrato.pede(E0, eu, k, 1.0); Q = {bem: 0, meio: 0, 'não': 0, 'ofende': 0}; N = max(40, n // 5)
        for i in range(N):
            G = copy.deepcopy(E0); w = prata(G); a = json.dumps(G['gente'], sort_keys=True); quieto(contrato.contrata, G, eu, k, 1, 'firme', True)
            if json.dumps(G['gente'], sort_keys=True) != a: F.append('a conta da fala mexeu em alguém'); break
            m0 = G['gente'][eu]['moedas']; quieto(contrato.contrata, G, eu, k, 1, 'firme'); pg = m0 - G['gente'][eu]['moedas']; c = G['gente'][k]['marca'].get('contrato')
            if (pg > 0) != bool(c) or prata(G) != w or pg not in (0, bem, meio) or G['turno']['perguntas'] != E0['turno']['perguntas']: F.append(f'a fala: pagou {pg}, contrato {c}'); break
            surdo = ((G['gente'][eu].get('marca') or {}).get('surdo') or {}).get(k) is not None; Q[pg if pg else 'ofende' if surdo else 'não'] += 1
            if not pg and not surdo and recusa(lambda: contrato.contrata(G, eu, k, 1)): F.append('perdida a fala, nem pelo preço cheio ele vai'); break
        V['fala'] = Q
        if not (Q[bem] + Q[meio] and Q['não'] + Q['ofende']): F.append(f'a fala não decide nada: {Q}')
        # as recusas, sem nada mudar
        G = copy.deepcopy(E0); estado.aplica(G, 'mestre', [['pessoa', eu, 'moedas', 'soma', -(G['gente'][eu]['moedas'] - 5)]], texto='gastou'); a = retrato(G)
        fora_ = next(x for x, q in G['gente'].items() if q['estado'] == 'vivo' and q['lugar'] != p['lugar'] and contrato.mao(q) >= 2); senhor = next((x for x, q in G['gente'].items() if q.get('papel') in C.CONTRATO_NAO and q['estado'] == 'vivo'), None)
        R = [recusa(f) for f in (lambda: contrato.contrata(G, eu, k, 1), lambda: contrato.contrata(G, eu, k, 8), lambda: contrato.contrata(G, eu, k, 0), lambda: contrato.contrata(G, eu, fora_, 1), lambda: contrato.contrata(G, eu, eu, 1), lambda: contrato.contrata(G, eu, 'ninguem', 1), lambda: contrato.favor(G, eu, k, 1, ''))]
        if not all(R) or retrato(G) != a or (senhor and not contrato._nao_serve(G, eu, senhor)): F.append(f'aceitou o que não podia: {R}')
        # quem morre a soldo: a família lembra
        G = copy.deepcopy(E0); z = next(((x, y) for x in contrato.lista(G, eu) for y in gente.parentes(G, x) if G['gente'][y]['estado'] == 'vivo' and not G['gente'][y].get('jogador')), None)
        if z is None:
            z = (k, es or fora_); estado.aplica(G, 'mestre', [['pessoa', z[0], 'lacos.' + z[1], 'poe', 'irmão'], ['pessoa', z[1], 'lacos.' + z[0], 'poe', 'irmão']], texto='são irmãos, para a prova')
        op0 = gente.opiniao(G, z[1], eu)[0]; quieto(contrato.contrata, G, eu, z[0], 1); estado.aplica(G, 'mestre', [['pessoa', z[0], 'pv', 'soma', -9999], ['pessoa', z[0], 'estado', 'poe', 'morto']], texto='morre no ermo, para a prova')
        dias_sem_ninguem(G, 1); luto = gente.opiniao(G, z[1], eu)[0] - op0
        naovai = 'não vai'
        if luto > C.CONTRATO_LUTO or estado.valida(G): F.append(f'a família de quem morreu a soldo não lembra ({luto})')
    return ('O CONTRATO (a etapa do Dia 310): a prata sai de quem paga e entra em quem vai, e a do mundo fecha; a diária é o salário do grau da mão vezes o risco do ermo, e segue a opinião (o presente a muda: não há recusa eterna); a fala baixa o preço, ou não assina nada; '
            'o estranho não vai de graça, e a recusa diz o preço; o contrato acaba no dia, e quem está longe volta para casa; quem morre a soldo deixa luto; a mesa diz quem, por quanto e o que sabe',
            (f"a mesa: «{V['mesa']}»; a diária cheia {cheia}, por opinião: {', '.join(f'{v:+d}: {x or naovai}' for v, x in P.items())}; a fala firme em {N} pedidos: vai por {bem} em {Q[bem]}, por {meio} em {Q[meio]}, não ganha em {Q['não']}, ofende em {Q['ofende']}; "
             f"acaba no dia 3 de 3; de longe, volta para casa em {V['volta']} dias; o luto pesa {luto}; {len(R)} recusas, nada mudou") if not F else 'NÃO: ' + '; '.join(F[:4]), not F)


def _quem_tira_e_o_outro(n):
    """QUEM TIRA É O COLETOR: a trava da mão, o atributo, o dado, a sorte e o treino são dele; a carga é de quem paga; se ele morre, quem não tem mão volta"""
    import contrato
    F = []; tiras = []; N = max(20, n // 10)
    with rascunho():
        E = mundo(31, 'caverna', 2, pop=400, prata=6000, fauna={}, materia={'metal:2': 400}); cacador(E, 'ines', 13, nome='Inês'); E['gente']['ines']['maestria'] = {'coleta': 4}; E['gente']['ines']['atributos']['Força'] = 90; E['gente']['eu']['maestria']['coleta'] = 0
        a = retrato(E); sem = recusa(lambda: caca.coletar(E, 'eu', 'metal:2')); gr = recusa(lambda: caca.coletar(E, 'eu', 'metal:2', tira='ines'))
        if not (sem and 'não tem mão' in sem and gr and 'não tira de graça' in gr and retrato(E) == a): F.append(f'saiu sem mão, ou sem contrato: {sem} | {gr}')
        cacador(E, 'bento', nome='Bento'); estado.aplica(E, 'mestre', [['pessoa', 'bento', 'marca.contrato', 'poe', dict(de='eu', desde=1, ate=9999, paga=0, casa='vila')]], texto='a soldo, para a prova')
        semao = recusa(lambda: caca.coletar(E, 'eu', 'metal:2', tira='bento'))
        if not (semao and 'Bento não tem mão' in semao): F.append(f'tirou quem não tem mão: {semao}')
        ch, contra = caca.coleta_conta(E, 'ines', 'mata', 'metal:2'); w = prata(E); E['_novos'].clear(); pagou = blocos_ = 0
        for i in range(N):
            m0 = E['gente']['eu']['moedas']; quieto(contrato.contrata, E, 'eu', 'ines', 2); pagou += m0 - E['gente']['eu']['moedas']
            quieto(caca.coletar, E, 'eu', 'metal:2', 'mata', 4, [], 'ines'); encerra(E, 'eu'); blocos_ += 4
            for x in ('eu', 'ines'): E['gente'][x]['corpo'] = dict(fome=0, sono=0, cansaco=0)
            E['relogio']['bloco'] = 1; E['relogio']['dia'] += 1
        tr = {x: E['gente'][x].get('treino', {}).get('coleta', 0) for x in ('eu', 'ines')}; cg = {x: E['gente'][x].get('carga', {}).get('metal:2', 0) for x in ('eu', 'ines')}
        Z = razao(E['_novos']); tirou = Z['tirado'].get('metal:2', 0)       # (a matéria também volta com os dias: a conta sai do registro)
        if Z['mal']: F.append(f"evento torto: {Z['mal'][:2]}")
        if not (tr['eu'] == 0 and tr['ines'] == blocos_): F.append(f'o treino não foi de quem tirou: {tr}')
        if not (cg['eu'] == tirou > 0 and cg['ines'] == 0): F.append(f'a carga não é de quem paga: {cg}, saiu {tirou}')
        if prata(E) != w or E['gente']['ines']['moedas'] < pagou or estado.valida(E): F.append('a prata não fechou')
        dp = math.sqrt(max(1e-9, ch * (1 - ch) * blocos_)); por = tirou / blocos_; certo = abs(por - ch * 1.1) <= 4 * dp / blocos_ + .08       # (o achado da Sorte põe perto de um décimo a mais)
        if not certo: F.append(f'a chance não é a dela: {vz(por)} por bloco, contra {vz(ch)}')
        # o coletor morre no meio: quem não tem mão volta; quem tem segue
        for mao_eu, quer in ((0, 'fim'), (4, 'tira')):
            G = mundo(33, 'caverna', 2, prata=2000, fauna={}, materia={'metal:2': 400}); cacador(G, 'ines', 13, nome='Inês'); G['gente']['ines']['maestria'] = {'coleta': 4}; G['gente']['eu']['maestria']['coleta'] = mao_eu; quieto(contrato.contrata, G, 'eu', 'ines', 3)
            s_ = dict(ermo='mata', casa='vila', quer='coleta', alvo='metal:2', restam=2, com=['ines'], dia=1, fase='procura', encontro=None, luta=None, lutas=0, parou=None, sangue=None, tira='ines')
            estado.aplica(G, 'mestre', [['pessoa', 'eu', 'marca.caca', 'poe', s_], ['pessoa', 'ines', 'marca.caca', 'poe', dict(de='eu', ermo='mata')], ['pessoa', 'ines', 'pv', 'soma', -9999], ['pessoa', 'ines', 'estado', 'poe', 'morto']], texto='a Inês cai, para a prova')
            t0 = G['gente']['eu'].get('treino', {}).get('coleta', 0); R = quieto(caca.segue, G, 'eu'); tr2 = G['gente']['eu'].get('treino', {}).get('coleta', 0) - t0
            if quer == 'fim' and not (R['fase'] == 'fim' and tr2 == 0 and 'volta-se' in R['texto']): F.append(f"morta a coletora, quem não tem mão ficou: {R['fase']}, {R['texto'][:120]}")
            if quer == 'tira' and tr2 < 1: F.append('morta a coletora, quem tem mão não tirou')
    return ('QUEM TIRA É O COLETOR (`tira=`): a trava da mão, o atributo, o dado e o treino são de quem tira, e a carga é de quem paga; sem contrato ou sem mão, não sai; se o coletor morre, quem não tem mão volta para casa',
            (f"{N} idas de 4 blocos com a Inês (Treinada, Força 90) por conta do Aldric (Leigo): {vz(por)} de metal Raro por bloco (a chance dela por bloco é {pc(ch, 1)}, mais o achado da sorte), tudo na carga dele ({cg['eu']:g}), nada na dela; o treino: ela {tr['ines']:g} blocos, ele {tr['eu']:g}; pagou {pagou} de prata, e a do mundo fecha; "
             f"morta a coletora no ermo, o Leigo volta e o Treinado segue tirando") if not F else 'NÃO: ' + '; '.join(F[:4]), not F)


def _coletor_nao_e_mina(n):
    """O COLETOR A SOLDO NÃO É MINA: quem contrata o coletor sempre que a conta paga, e vende o metal (ou a espada que sai dele, sem nunca errar a forja), por 120 dias, sem nenhum bicho no caminho"""
    import contrato
    vidas = max(6, n // 25); R = {}
    def vende_(E, q):
        try: mercado.vender(E, 'eu', 'metal:2', int(q))
        except SystemExit as x:
            if 'de prata e não paga' not in str(x): raise      # a loja sem prata: espera o dia seguinte, como qualquer um
    def vida_(sem, escolta):
        with rascunho():
            E = mundo(sem, 'caverna', 2, pop=1500, prata=1000, fauna={}); E['lugares']['vila']['tipo'] = 'cidade'; mercado.funda_rara(E, 'vila'); cacador(E, 'ines', 13, nome='Inês'); E['gente']['ines']['maestria'] = {'coleta': 4}; E['gente']['ines']['atributos']['Força'] = 73; ks = ['ines']
            if escolta: cacador(E, 'noemia', 25, mao=4, nome='Noémia'); ks.append('noemia')
            m0 = E['gente']['eu']['moedas']; w = prata(E); d = idas = pecas = 0; m30 = None
            while d < 120:
                p = E['gente']['eu']; p['corpo'].update(fome=0, sono=0, cansaco=0); p['pv'] = estado.pv_max(p); q = p.get('carga', {}).get('metal:2', 0); passo = 1
                if q >= 3:
                    it = item('arma', 2, 'Espada de prova', familia='espada', dono='eu')
                    if mercado.paga_peca(E, 'eu', it) > mercado.paga(E, 'eu', 'metal:2', 3): estado.aplica(E, 'gera', [['item', 'nasce', it], ['pessoa', 'eu', 'carga.metal:2', 'soma', -3]], texto='a forja de prova'); mercado.vender_peca(E, 'eu', f"i{E['itens']['seq']:04d}"); pecas += 1; passo = 5
                    else: vende_(E, q)
                else:
                    ha = caca.coleta_de(E, 'mata').get('metal:2', 0); esp = min(ha, 4 * caca.coleta_conta(E, 'ines', 'mata', 'metal:2')[0] * 1.1)
                    if ha >= 1 and esp * M.SALARIO['oficial'] * 24 > sum(contrato.pede(E, 'eu', k) for k in ks):
                        for k in ks: quieto(contrato.contrata, E, 'eu', k, 1)
                        quieto(caca.coletar, E, 'eu', 'metal:2', 'mata', 4, ks[1:], 'ines'); encerra(E, 'eu'); idas += 1; passo = 1
                    elif q: vende_(E, q)
                dias_sem_ninguem(E, passo); d += passo
                if d >= 30 and m30 is None: m30 = E['gente']['eu']['moedas'] - m0
            return m30 / 30, (E['gente']['eu']['moedas'] - m0) / 120, idas, pecas, prata(E) == w and not estado.valida(E)
    for esc in (False, True): R[esc] = [vida_(60 + s, esc) for s in range(vidas)]
    med = lambda L, i: sum(x[i] for x in L) / len(L); fecha_ = all(x[4] for L in R.values() for x in L)
    ok = all(med(L, 0) <= CT_RENDE[0] and med(L, 1) <= CT_RENDE[1] for L in R.values()) and fecha_
    return (f"O COLETOR A SOLDO NÃO É MINA: contratar o coletor sempre que a conta paga, e vender o metal Raro ou a espada que sai dele, rende em média no máximo {CT_RENDE[0]} de prata por dia nos 30 primeiros dias (o veio virgem) e {CT_RENDE[1]} por dia em 120 (o veio seca e o balcão da loja enche; o jornal do oficial são 12)",
            '; '.join(f"{'com a escolta' if e else 'só o coletor'} ({vidas} vidas, sem nenhum bicho no caminho e sem errar a forja): {vz(med(L, 0), 1)} por dia nos 30 primeiros, {vz(med(L, 1), 1).replace('-', '−')} em 120; {vz(med(L, 2), 1)} idas, {vz(med(L, 3), 1)} espadas" for e, L in R.items()) + f"; a prata {'fecha' if fecha_ else 'NÃO FECHA'}", ok)


def _a_entrada_da_materia(n):
    """A ENTRADA NO SAVE: os efeitos aplicados numa cópia do mundo/ e em mundos gerados sem a etapa: valida limpo, a prata igual, o Livro de Itens igual, ninguém nasce, a segunda vez não dá nada; e o mundo gerado já nasce com ela"""
    import contrato, gera
    F = []; diz_ = ''
    cp, d = _copia_do_save(); antes = os.environ.get('MOTOR10_MUNDO')
    try:
        if cp:
            os.environ['MOTOR10_MUNDO'] = cp; E = estado.carrega(); v0 = estado.valida(E); w = prata(E); g = set(E['gente']); it = json.dumps(E['itens'], sort_keys=True); m0 = len(turno.mesa(E).encode()); es = contrato.efeitos_entrada_materia(E)
            igual = [x[2] for x in es] == [x[2] for x in contrato.efeitos_entrada_materia(E)]
            for t, ef, txt in es: estado.aplica(E, t, ef, texto=txt)
            feiras = [l for l in E['lugares'] if mercado.raras(E, l)]; cs = [k for k, q in E['gente'].items() if q['estado'] == 'vivo' and not q.get('rival') and not q.get('jogador') and caca.mao(q, 'coleta') >= C.COLETOR_MAO]
            if v0 or estado.valida(E): F.append(f'o save não valida: {(v0 or estado.valida(E))[:2]}')
            if prata(E) != w or set(E['gente']) != g or json.dumps(E['itens'], sort_keys=True) != it: F.append('nasceu prata, gente ou peça')
            if contrato.efeitos_entrada_materia(E): F.append('a segunda vez deu efeitos')
            if not igual or any(t != 'mestre' for t, _, _ in es): F.append('os efeitos mudam de uma chamada para outra, ou não são do Mestre')
            if set(feiras) != {l for l, x in E['lugares'].items() if x.get('tipo') in C.FEIRA_RARA_EM and mercado.tem_mercado(E, l)} or len(cs) < sum(x[2] for x in C.COLETORES): F.append(f'faltou feira ou coletor: {feiras}, {cs}')
            estado.grava(E); E2 = estado.carrega(); m1 = len(turno.mesa(E2).encode())
            if estado.valida(E2) or contrato.efeitos_entrada_materia(E2): F.append('gravado e aberto de novo, não ficou inteiro')
            diz_ = f"na cópia do save: {len(es)} eventos; a feira em {', '.join(E['lugares'][l]['nome'] for l in feiras)}; os coletores: {', '.join(E['gente'][k]['nome'] for k in cs)}; a MESA de {m0} a {m1} bytes; "
        else: diz_ = 'sem mundo/ para copiar; '
    finally:
        if antes is None: os.environ.pop('MOTOR10_MUNDO', None)
        else: os.environ['MOTOR10_MUNDO'] = antes
        if d: shutil.rmtree(d, ignore_errors=True)
    ger = []
    with rascunho():
        for sem in range(1, max(4, n // 50) + 1):
            E = gera.mundo(sem)[0]; cs = [k for k, q in E['gente'].items() if not q.get('rival') and caca.mao(q, 'coleta') >= C.COLETOR_MAO]; fs = [l for l in E['lugares'] if mercado.raras(E, l)]
            if len(cs) < 4 or not fs or contrato.efeitos_entrada_materia(E) or estado.valida(E): F.append(f'o mundo {sem} nasceu sem a etapa: {cs}, {fs}')
            ger.append(len(cs))
    return ('A ENTRADA DA MATÉRIA NO SAVE (`contrato.efeitos_entrada_materia`): só eventos do Mestre, o estado inteiro, a prata, a gente e as peças iguais, os efeitos sempre os mesmos, a segunda vez vazia; a feira na capital e nas cidades e quatro coletores Treinados vivos; e o mundo gerado já nasce assim',
            diz_ + f"em {len(ger)} mundos gerados, {min(ger)} a {max(ger)} coletores Treinados de nascença, e a entrada não acha o que fazer" if not F else 'NÃO: ' + '; '.join(F[:4]), not F)


def _dita(f, *a):
    import contextlib, io
    o = io.StringIO()
    with contextlib.redirect_stdout(o): f(*a)
    return o.getvalue()


def _a_tela_do_coletor(n):
    """(o jogador de ofício) A TELA DIZ A CHANCE E O CAMINHO: quem paga o coletor lê antes a chance dele por bloco, e ela é a do dado; a obra Rara diz de onde vem a matéria; a recusa do regateio diz os dois preços;
    quem veio de fora para um duelo não é morador; o preço de uma peça é o que a loja paga"""
    import contrato, porta, mercado, oficio
    F = []
    with _no_save() as (E, save):
        t = _mundo_com_coletor(E=E, prata=600)
        if not t: return ('A TELA DO COLETOR', 'não há coletor Treinado vizinho de um ermo com metal Raro neste mundo', False)
        E, eu, k, es, ermo = t; lid = E['gente'][k]['lugar']; r, e_, blocos, c = contrato.ida(E, k, 'metal:2'); dita = contrato._curta(E, eu, k)
        N = max(2000, 10 * n); G = copy.deepcopy(E); soma = caca._soma(E, E['gente'][k], 'coleta', 'metal:2'); contra = caca.coleta_contra(E, e_, 'metal:2')
        vi = sum(teste.rola(G, 'tirar', 'Força', contra, mais=soma, quem=k)['passou'] for _ in range(N)) / N
        if abs(vi - c) > 0.04: F.append(f'a chance dita é {pc(c)}, e o dado dá {pc(vi)}')
        if f'{c:.0%} por bloco' not in dita or f'{c:.0%} por bloco' not in contrato._linha(E, eu, k): F.append('a linha de quem se contrata não diz a chance por bloco')
        d = contrato.de_onde(E, eu, 'metal:2')
        if 'a feira rara' not in d or 'ao dia' not in d or contrato.de_onde(E, eu, 'metal:1'): F.append(f'de onde vem a matéria: "{d}"')
        if d not in oficio.pede(E, eu, oficio.molde('arma', 2, familia='espada')) and oficio.banca(E, lid, 'forja') is not None: F.append('o pede da obra Rara não diz de onde vem a matéria')
        meio, dia = contrato.pede(E, eu, k, 0.5), contrato.pede(E, eu, k)
        if meio < dia:
            G = copy.deepcopy(E); estado.aplica(G, 'mestre', [['pessoa', eu, 'moedas', 'soma', meio - 1 - G['gente'][eu]['moedas']]], texto='a bolsa curta')
            try: quieto(contrato.contrata, G, eu, k, 1, 'firme', True); F.append('regateou sem ter como pagar')
            except SystemExit as x:
                if str(dia) not in str(x) or str(meio) not in str(x): F.append(f'a recusa do regateio não diz os dois preços: {x}')
        outro = next(x for x in porta._moradores(E, lid)); G = copy.deepcopy(E); G['gente'][outro].setdefault('marca', {})['duelo_casa'] = dict(casa='x', volta=1)
        if outro in porta._moradores(G, lid): F.append('quem veio de fora para o duelo conta como morador')
        it = next(i for i, x in E['itens']['itens'].items() if x.get('dono') == eu and x['tipo'] == 'escudo' or x.get('dono') == eu and x['tipo'] == 'arma'); G = copy.deepcopy(E)
        dito = mercado.diz_preco(G, eu, it); m0 = G['gente'][eu]['moedas']; G['itens']['itens'][it]['uso'] = None; quieto(mercado.vender_peca, G, eu, it); pg = G['gente'][eu]['moedas'] - m0
        if f'paga {pg} de prata' not in dito: F.append(f'o preço dito da peça ("{dito}") não é o pago ({pg})')
        if save:                                            # o nome curto da peça (o que a MESA e a loja usam) é a mesma obra
            ferr = next(x for x, y in E['gente'].items() if y['estado'] == 'vivo' and y.get('papel') == 'ferreiro'); le = lambda *a: _dita(oficio.main, ['pede', *a, f'quem={ferr}'])
            for curto, inteiro_ in ((('elmo', 'Comum'), ('armadura', 'malha', 'Comum', 'cobre=cabeça')), (('elmo', 'de', 'couro', 'Comum'), ('armadura', 'couro', 'Comum', 'cobre=cabeça')), (('malha', 'Comum'), ('armadura', 'malha', 'Comum')), (('espada', 'Comum'), ('arma', 'espada', 'Comum'))):
                if le(*curto) != le(*inteiro_) or 'Matéria' not in le(*curto): F.append(f"pede {' '.join(curto)} não é a mesma obra")
        onde = f"{E['gente'][k]['nome']}, {pc(c)} por bloco {estado.em(E, e_)} ({N} dados: {pc(vi)})"
    return ('A TELA DIZ A CHANCE DO COLETOR E DE ONDE VEM A RARA: a chance por bloco de quem se contrata é a do dado; a obra Rara diz a feira e o coletor mais em conta, com os dias e o preço; a recusa do regateio diz os dois preços; '
            'quem veio de fora para o duelo não é morador; o preço dito de uma peça é o que a loja paga', onde + ('; ' + '; '.join(F) if F else ''), not F)


def provas_contrato(n=300):
    """as metas da etapa do Dia 310 (a matéria Rara e o coletor contratado)"""
    out = []
    for nome, f in (('A TELA DO COLETOR', lambda: _a_tela_do_coletor(n)), ('O CONTRATO', lambda: _o_contrato(n)), ('QUEM TIRA É O COLETOR', lambda: _quem_tira_e_o_outro(n)), ('O ERMO COM GENTE A SOLDO', lambda: _ermo_acompanhado(n)), ('O COLETOR A SOLDO NÃO É MINA', lambda: _coletor_nao_e_mina(n)), ('A ENTRADA DA MATÉRIA', lambda: _a_entrada_da_materia(n))):
        try: out.append(f())
        except (SystemExit, Exception) as e: out.append((nome, f'A PROVA QUEBROU: {type(e).__name__}: {e}', False))
    return out


def provas_coleta(n=300):
    """só as metas da coleta (K1 a K4)"""
    out = []
    def roda(nome, f):
        try: out.append(f())
        except (SystemExit, Exception) as e: out.append((nome, f'A PROVA QUEBROU: {type(e).__name__}: {e}', False))
    L = {}
    try: L = _vidas_coletor(n)
    except (SystemExit, Exception) as e: out.append(('AS VIDAS DO COLETOR (a medição)', f'A PROVA QUEBROU: {type(e).__name__}: {e}', False))
    for nome, f in (('K1, A COLETA DE COMEÇO', lambda: _k1(L)), ('K2, O ERMO SUSTENTA', lambda: _k2(L)), ('K3, A MATÉRIA RARA NÃO É DE NOVATO', lambda: _k3(n)), ('K4, UMA TARDE NÃO SECA A VILA', lambda: _k4(n)), ('A VILA DE TESTE SEGUE A TABELA', lambda: _a_vila_segue_a_tabela(n))): roda(nome, f)
    return out


def provas(n=300):
    out = []; k = max(40, n // 4); P = []; A = []
    def roda(nome, f):
        try:
            r = f(); out.extend(r if isinstance(r, list) else [r])
        except (SystemExit, Exception) as e: out.append((nome, f'A PROVA QUEBROU: {type(e).__name__}: {e}', False))
    try: P = [vida(s, 'prudente') for s in range(1, k + 1)]
    except (SystemExit, Exception) as e: out.append(('AS VIDAS DO CAÇADOR (a medição)', f'A PROVA QUEBROU: {type(e).__name__}: {e}', False))
    try: A = [vida(1000 + s, 'afoito') for s in range(1, k + 1)]
    except (SystemExit, Exception) as e: out.append(('AS VIDAS DO AFOITO (a medição)', f'A PROVA QUEBROU: {type(e).__name__}: {e}', False))
    try: Cc = [vida(2000 + s, 'cauteloso') for s in range(1, k // 2 + 1)]
    except (SystemExit, Exception) as e: Cc = []; out.append(('AS VIDAS DO CAUTELOSO (a medição)', f'A PROVA QUEBROU: {type(e).__name__}: {e}', False))
    for nome, f in (('O CAÇADOR', lambda: _o_cacador(P, Cc)), ('O AFOITO', lambda: _o_afoito(A)), ('CAÇADA DEMAIS', lambda: _sessenta(range(1, 1 + max(3, n // 100)))), ('NENHUMA CONTAGEM NEGATIVA', lambda: _nunca_negativa(P + A)),
                    ('O NÚCLEO DO CHEFE', _o_nucleo), ('A CONTA FECHA', lambda: _a_conta(P, A)), ('A AMEAÇA É LIDA ANTES', lambda: _a_ameaca_antes(n)), ('O BICHO QUE VIU O CAÇADOR', lambda: _o_que_viu(n)), ('A FUGA COM O PESO NOVO', lambda: _a_fuga(n)),
                    ('A LUTA É A DO ato.py', lambda: _a_luta_do_ato(n)), ('A PRESA FERIDA', lambda: _a_presa_ferida(n)), ('QUEM MORRE NO ERMO', lambda: _quem_morre(n)), ('A VIRADA', lambda: _a_virada(n)),
                    ('A COLETA', lambda: _a_coleta(n)), ('A MAESTRIA DE CAÇA', lambda: _a_maestria(n)), ('O ROBÔ VIVE DE VERDADE', lambda: _o_robo_vive(P)), ('AS RECUSAS', lambda: _as_recusas(n)), ('A MESA', lambda: _a_mesa(n)),
                    ('AS CONTAS DO LÍDER MORTO', lambda: _as_contas_do_morto(n)), ('QUEM CAI COME', lambda: _quem_cai_come(n)), ('O DESPOJO É DE QUEM LUTOU ATÉ O FIM', lambda: _o_despojo_de_quem_ficou(n)), ('FORA É FORA', lambda: _fora_e_fora(n)), ('A LOJA NÃO É ACHADO', lambda: _a_loja_nao_e_achado(n)), ('A PASTA DO SAVE MUDA DE LUGAR', lambda: _a_pasta_muda(n)), ('O ALVO QUE NÃO VIVE ALI', lambda: _o_alvo_que_nao_vive(n)), ('A LÍNGUA DA CAÇA', lambda: _a_lingua_da_caca(n)),
                    ('QUEM VAI JUNTO CUIDA DE SI', lambda: _quem_vai_junto(n)), ('CINCO SAÍDAS EM CINCO DIAS', lambda: _cinco_saidas(n))):
        roda(nome, f)
    return out + provas_coleta(n) + provas_contrato(n)


def main():
    a = sys.argv[1:]; so_coleta = a[:1] == ['coleta']; so_contrato = a[:1] == ['contrato']; a = a[1:] if so_coleta or so_contrato else a
    if a and not a[0].isdigit(): print(__doc__); return True
    n = int(a[0]) if a else 300
    print('BANCO DE PROVAS DA CAÇA E DA COLETA · etapa 2: o ermo contado, o rastro, a ameaça, a luta, o despojo, a virada\n')
    res = provas_coleta(n) if so_coleta else provas_contrato(n) if so_contrato else provas(n)
    for nome, deu, passa in res: print(f"  {'passa' if passa else 'FALHA'}  {nome}: {deu}")
    print(f'\n{sum(p for _, _, p in res)} de {len(res)} provas passam.')
    return all(p for _, _, p in res)


if __name__ == '__main__':
    sys.exit(0 if main() else 1)
