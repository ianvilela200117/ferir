#!/usr/bin/env python3
"""luta.py — MOTOR 10: A LUTA. Grupo contra grupo, numa linha de casas (1 casa ≈ 3 m), turno a turno.

O que entra na conta (as regras estão no REGRAS.md; os números, no tabelas.py):
  1 distância e alcance · 2 o lugar (estreito, alto, cobertura, sem saída) · 3 o tempo (escuro, chuva, lama, neblina, vento, calor, água)
  4 fôlego · 5 golpe contra armadura · 6 parte do corpo e ferida · 7 durabilidade · 8 moral · 9 grupo contra grupo
  10 A LUTA PARA E PERGUNTA: quando algo muda, o turno acaba e o script devolve o quadro; a ordem do jogador volta por `ordem`.
     O que a luta diz de GENTE não depende de gênero (a luta não sabe o gênero de ninguém): CAIU, MORREU, FRAQUEJA, "levou uma ferida". Do bicho, a espécie diz o gênero.
  11 OS BICHOS (bichos.py; os números, no tabelas_bichos.py): o corpo é a arma e a armadura, com categoria, e não é peça (não quebra);
     o tamanho mexe no PV, no alcance, no cerco, no corredor e na Defesa; os traços (lista fechada); a moral do bicho (foge ferido, não se rende).
  12 A MAGIA (magia.py; os números, no tabelas_magia.py; capítulo 11): lançar (a Conjuração contra a Defesa, a área ou a Firmeza; a Mana que volta 1 por turno;
     o feitiço longo e a concentração; o retrochoque; lançar no osso), os estados com prazo, o calejo, o campo, a cura, beber na luta, a peça encantada,
     os nove traços novos e as fases do chefe. Só numa luta em que alguém traz magia: a luta sem magia é a de sempre, dado por dado.
  13 A ETAPA 4b (o contrato: projeto/ETAPA_4B.md, seção 9): os traços do povo (vê no escuro: no golpe o escuro tira a metade, no tiro pesa inteiro; resiste a veneno: o veneno pela metade; a coragem
     do povo no teste de coragem), o GOLPE PELAS COSTAS de quem tem a manha de Treinado, e a fase "foge" do chefe que voa (magia.fase). Só para quem tem o traço, a manha
     ou a fase: a luta de quem não tem é a de sempre, dado por dado.
  14 A PARTE 2, FASE 1b (o contrato: projeto/etapa_efeitos/DESENHO.md, seções 3 e 4; o capítulo 28; os números, no tabelas_efeitos.py): os efeitos de item (os 21 de
     número, cujo valor sai da categoria que a peça rende, e os 26 de regra), pela PILHA (o dano é uma conta só, no fim, com o teto de 7 vezes o golpe de hoje, os dados
     no máximo 4 vezes, os fixos até +8, a couraça em curva até 75%), a CARGA (uma barra por família: cabeça, pernas, mana; a cabeça firme; o calejo; ninguém perde mais
     de 1 turno em 3), os FILETES de sangue e de fogo (até 3; a ordem `atar`), o exposto e o amolecido, o Imortal (um salvamento por dia) e A ESCADA DO MEDO (o acuado;
     as fontes novas testam juntas). A escada é a única mudança que toca toda luta de gente; fora ela, a luta sem efeito novo é a de antes, dado por dado (a meta B0).
  15 A PARTE 2, FASE 2 (DESENHO 6; o capítulo 29; habilidade.py): AS HABILIDADES na luta, só numa luta em que alguém traz habilidade (S['hab']): a ordem `fazer`, a Roda do
     Malho (as batidas, o fecho, o abrir, as figuras), a Sanha, os Trunfos (a ordem com condição), as declaradas (o Tranco dentro da regra de 1 turno em 3, o Corte Fundo, a
     Rasteira), as reações (a Riposta, o Manter à Distância, a Vigília), o Brado, o Rito de Veia, a Guarda de Bigorna (a postura `bigorna`) e as outras. A luta sem habilidade
     é a de sempre, dado por dado.
  16 A PARTE 2, FASE 3 (DESENHO 7; o capítulo 31; os números no tabelas_dons.py; dons.py): OS DONS na luta, só em quem os tem (F['dons']): o PESO DA MÃO (cada técnica de dano que
     acerta põe 1 peso, até 3; +20% em todo golpe por peso, no grupo DOM da pilha; o turno sem técnica de dano tira um, o turno sem golpe tira todos), o PÉ QUE CRESCE (as casas a mais no recuo, só no turno sem golpe;
     o golpe livre contra ele), os outros dons raros (o Couro de Bigorna, o Osso Duro, o Peito de Carvalho, o Sono de Lebre, o Olho de Gato, o Fôlego de Mula, o Sangue Quente, a Voz de
     Comando), os dons de feito (a Mão que Fez, o que o Ferro Não Matou, a Voz que Dobra, as Mãos que Puxam, o Punho de Malho, o Lambido do Fogo, o que Voltou do Fundo), AS JURAS (a Mão
     Certa, o Corpo de Pedra, a Última Guarda: a ordem que quebraria a jura PARA e pergunta, nunca é recusada) e os vícios de luta. E, em toda luta, `feriram` (quem tirou PV deste
     lutador na luta inteira: a experiência do inimigo vencido). Quem não tem dom luta a luta de sempre, dado por dado.

Uso em código:
  S = nova(lado_a, lado_b, inicio='perto', lugar={...}, tempo=[...])     (listas de pessoas do pessoas.py; o lado A é o do jogador)
  corre(S, interativo=True)      roda até uma PARADA ou o fim · ordem(S, 'Nome: atacar Alvo agressiva')
  resultado(S)                   quem venceu, mortos, caídos, presos, feridas, peças quebradas
Uso de linha de comando (a luta de verdade: dado de verdade, o estado guardado num arquivo entre uma ordem e outra):
  python3 luta.py nova CENARIO.json lutas/NOME.json                       monta a luta e mostra o quadro
  python3 luta.py roda lutas/NOME.json ["Nome: ordem"] ["grupo: ordem"]   roda até a próxima PARADA (ou o fim) com as ordens dadas
       ordem: atacar [alvo] · segurar · avancar · recuar · folego · guardar NOME · atar [ALIADO] · animar, e no fim a postura (firme, agressiva, defensiva)
              · render (a conferência do Dia 59: rende-se já, antes de qualquer um agir, e sai da luta vivo, prisioneiro do outro lado: o resto é do Mestre; ninguém se rende a um bicho;
                quem jurou o Corpo de Pedra para e pergunta: `Nome: render quebra`)
              · lancar FEITICO [cheio] [em ALVO | casa N] [sempre] [osso] · beber POCAO [em ALIADO] · usar [PECA] [em ALVO | casa N]   (a magia: só quem o jogador comanda recebe; `cheio`: o turno todo e mais Mana)
              · fazer HABILIDADE [em ALVO] [opções] [sempre] [postura] · trunfo=USO [se CONDIÇÃO, senão USO] · sem riposta · a postura bigorna   (as habilidades: habilidade.py)
              (a ordem `folego` acaba quando o fôlego enche: daí a pessoa segura, e a luta para e pergunta)
              (a ordem `recuar` é a retirada: a pessoa anda para trás enquanto houver inimigo de pé a menos de 8 casas; a 8 casas de todos, no fim da rodada, sai da luta.
               SEM INIMIGO DE PÉ NÃO HÁ RETIRADA: a luta acabou, e quem recuava ficou com o campo como os outros)
       ordem do grupo: atacar · segurar · recuar
  python3 luta.py demo           uma luta de exemplo num corredor, com as paradas
"""
import json, math, random, re, secrets, sys
if __name__ == '__main__': sys.modules.setdefault('luta', sys.modules[__name__])       # rodando como comando: o magia.py fala com ESTE módulo (e não com uma segunda cópia dele)
import tabelas as T
import tabelas_bichos as TB
import tabelas_magia as TM
import tabelas_povos as TP
import tabelas_efeitos as TE
import magia
import habilidade
import tabelas_dons as TD
import tabelas_pecas as TPC
import classe
import arvore
import ganchos as G      # (variedade)
import unica_luta                          # (a etapa 310, a parte 10) as habilidades únicas na luta
unica_luta.L = sys.modules[__name__]       # a luta se liga às únicas ao carregar (e não na primeira porta chamada): a luta retomada por outro processo, no meio da rodada, entra por qualquer uma
from pessoas import ficha, maior
def TC_VOTO(v):
    import tabelas_classes as TC
    return TC.VOTOS[v]['nome']

ESCADA = True               # A ESCADA DO MEDO (DESENHO 3.6; a única mudança da fase 1b que toca toda luta de gente): o abalado que falha por menos de 5 fica ACUADO.
                            # Só o banco a desliga (a meta B0: com ela desligada, a luta sem nada novo é a de antes, dado por dado)


def _duelo(): import duelo; return duelo      # (a equipe, duelo) O DUELO A PRIMEIRO SANGUE: só a luta marcada (S['duelo']) passa por ele; as outras, dado por dado, são as de sempre


class Dados:
    def __init__(s, semente=None): s.r = random.Random(semente) if semente is not None else None
    def d(s, n): return s.r.randint(1, n) if s.r else secrets.randbelow(n) + 1
D = Dados()


def semente(n):
    """só para o simulador: dados que se repetem"""
    global D
    D = Dados(n)


def d20x():
    t = [D.d(20)]
    while t[-1] == 20: t.append(D.d(20))
    return t


def d4s(n): return sum(D.d(T.DADO_ATR) for _ in range(int(n or 0))) if T.D4_NA_LUTA else 0        # (o peso) +1d4 a cada 10 acima de 40


def d4_de(f, atr): return d4s(T.dados_atr((f.get('atributos') or {}).get(atr, 50)))


def jogada(bonus, faixa=(20, T.CRIT_OUTRO)):
    """o dado do golpe: 2d20 que explodem. O CRÍTICO (fase 1b) é uma FAIXA: a face alta e o mínimo do outro dado (o de antes: 20/11; o critico_19, 19/11; o Crítico, pela categoria)"""
    a, b = d20x(), d20x(); n = (a[0], b[0])
    return dict(total=sum(a) + sum(b) + bonus, falha=n == (1, 1), crit=(max(n) >= faixa[0] and min(n) >= faixa[1]))


def chance(falta):
    """a chance de 2d20 dar pelo menos `falta` (sem contar o 20 que explode; o crítico acerta sempre)"""
    n = math.ceil(falta)
    if n <= 2: return 1.0
    return max(0.05, sum(min(s - 1, 41 - s) for s in range(n, 41)) / 400)


def rola(dado, vezes=1):
    n, f = map(int, dado.split('d'))
    return sum(D.d(f) for _ in range(n * vezes))


# ---------- montar a luta ----------
SINONIMOS = {'colada': 'colado', 'água pela cintura': 'água', 'agua': 'água', 'tras': 'trás'}


def _confere(lado_a, lado_b, inicio, lugar, tempo, surpresa):
    """o cenário é conferido ANTES de qualquer dado: erro de digitação não derruba a luta no meio"""
    E = []
    if not (inicio in T.INICIO or (isinstance(inicio, int) and inicio >= 1)): E.append(f'início desconhecido: "{inicio}" (use: {", ".join(T.INICIO)}, ou um número de casas)')
    for t in tempo:
        if t not in T.TEMPO: E.append(f'tempo desconhecido: "{t}" (use: {", ".join(T.TEMPO)})')
    for k, v in lugar.items():
        if k not in ('largura', 'alto', 'cobertura', 'sem_saida'): E.append(f'chave de lugar desconhecida: "{k}" (use: largura, alto, cobertura, sem_saida)')
        elif k == 'largura' and not (v is None or (isinstance(v, int) and v >= 1)): E.append('a largura é um número de 1 para cima')
        elif k != 'largura' and v not in (None, 'A', 'B'): E.append(f'"{k}" diz de que lado: "A" ou "B" (veio "{v}")')
    if surpresa not in (None, 'A', 'B'): E.append(f'a surpresa diz o lado surpreendido: "A" ou "B" (veio "{surpresa}")')
    if not lado_a or not lado_b: E.append('cada lado precisa de pelo menos uma pessoa')
    nomes = [p['nome'] for p in lado_a + lado_b]
    if any(n.lower() == 'grupo' or ':' in n for n in nomes): E.append('ninguém pode se chamar "grupo" nem ter dois-pontos no nome (a ordem usa os dois)')
    for n in sorted(set(x for x in nomes if nomes.count(x) > 1)): E.append(f'nome repetido: "{n}" (cada um na luta tem um nome só dele)')
    for lado in (lado_a, lado_b):
        for p in lado:
            if p.get('linha') not in (None, 'frente', 'trás'): E.append(f'{p["nome"]}: a linha é "frente" ou "trás" (veio "{p.get("linha")}")')
            if p.get('moral') not in (None, 'testa', 'firme'): E.append(f'{p["nome"]}: a moral é "testa" ou "firme" (veio "{p.get("moral")}")')
            if p.get('papel') not in (None, 'frente', 'guarda'): E.append(f'{p["nome"]}: o papel é "frente" ou "guarda" (veio "{p.get("papel")}")')
            if p.get('guarda') and p['guarda'] not in [q['nome'] for q in lado if q is not p]: E.append(f'{p["nome"]} guarda "{p["guarda"]}", que não está do mesmo lado')
            for k in p.get('feiticos') or []:
                if k not in T.FEITICOS: E.append(f'{p["nome"]}: feitiço desconhecido: "{k}" (os que há: {", ".join(T.FEITICOS)})')
    if E: sys.exit('O cenário tem problema. Nenhum dado foi rolado.\n  - ' + '\n  - '.join(E))


def nova(lado_a, lado_b, inicio='perto', lugar=None, tempo=None, surpresa=None, quieto=False, ermo=None, var=False):      # (variedade)
    inicio = SINONIMOS.get(inicio, inicio); tempo = [SINONIMOS.get(t, t) for t in (tempo or [])]; lugar = dict(lugar or {})
    for p in lado_a + lado_b:
        if p.get('linha') in SINONIMOS: p['linha'] = SINONIMOS[p['linha']]
    _confere(lado_a, lado_b, inicio, lugar, tempo, surpresa)
    S = dict(r=0, L=[], itens={}, lugar=lugar, tempo=tempo, log=[], paradas=['a luta vai começar'], fim=None, ordens={}, surpresa=surpresa, quieto=quieto,
             fila=[], comecou=False, usadas=[], sem_dano=0, sem_parada=0, dano_r=0, houve_parada=False, fechada=0, avisos=[])
    if var: S['var'] = True; G.registra_banco()      # (variedade) só esta luta fala com o quadro dos ganchos; sem isto, a chave nem existe
    sep = T.INICIO[inicio] if isinstance(inicio, str) else inicio
    for lado, gente, x0, tras in (('A', lado_a, 0, -1), ('B', lado_b, sep, 1)):
        larg = lugar.get('largura') or 99; cheio = {}
        for p in sorted(gente, key=lambda p: p.get('linha') == 'trás'):
            f = ficha(p); f['lado'] = lado; oc = f.get('ocupa', 1)       # o que cada um toma do corredor: gente 1; o bicho, pelo tamanho
            x = x0 + (tras if p.get('linha') == 'trás' else 0)
            while cheio.get(x, 0) and cheio[x] + oc > larg: x += tras
            cheio[x] = cheio.get(x, 0) + oc
            f.update(x=x, estado='pe', feridas=[], sangra=None, atordoado=0, chao=False, preso=False, abalado=False, reac=f['reacoes'], postura='firme',
                     usou=[], testou=[], morte=[0, 0], agressor=None, recarga=0, sem_arma=False, resguardo=False, fugiu=False, golpeado=[], ini=0, pv_visto=f['pv'],
                     veneno=None, agarrado=None, encurralado=False, golpes=0, andou_t=0, feriu_t=[], sopro_r=0)
            f.setdefault('moral', 'testa'); f.setdefault('papel', 'guarda' if f.get('guarda') else 'frente'); _campos_1b(f)
            f['feridas'] = f.pop('feridas0'); f['feridas_antes'] = len(f['feridas'])
            for parte, grave in f['feridas']:               # a ferida que a pessoa já traz entra na luta com ela
                if parte == 'tronco': f['fol'] = max(0, f['fol'] - T.FERIDAS['tronco'][1 if grave else 0])
                if parte == 'pernas' and grave: f['preso'] = True
            for w in [f['arma'], f['arma2'], f['punho']] + f.get('armas_corpo', []) + [f.get('sopro')]:
                if w: w['item'] = _guarda_item(S, w['item'])
            for pc in f['partes'].values(): pc['item'] = _guarda_item(S, pc['item'])
            for src in f['fontes']: src['item'] = _guarda_item(S, src['item'])
            if f['escudo']: f['escudo']['item'] = _guarda_item(S, f['escudo']['item'])
            _guarda_magia(S, f)
            if f.get('vidros'): f['vidros'] = [x if isinstance(x, str) else _guarda_item(S, x) for x in f['vidros']]      # (fase 5a) as peças de vidro que ele veste
            if f['fol_rodada'] + f['arma']['folego'] > f['folmax']: S['avisos'].append(f"{f['nome']} veste mais peso do que o fôlego aguenta: vai lutar sem fôlego")
            if f.get('controla'):                           # (o jogador de guerra) a alabarda quebrava no fim do duelo sem ninguém ter dito que ela estava no fim
                pcs = {w['item']: S['itens'][w['item']] for w in [f['arma'], f['arma2'], f['escudo']] + list(f['partes'].values()) if w and w.get('item') in S['itens']}
                S['avisos'] += [f"{it['nome']} está por pouco ({it['dur'][0]} de {it['dur'][1]}): toda luta tira 1, e no zero a peça quebra" for it in pcs.values() if it.get('nome') != 'as mãos' and 0 < it['dur'][0] <= T.POR_POUCO < it['dur'][1]]
            if f['nuas'] and f['partes']: S['avisos'].append(f"{f['nome']} está sem proteção em: {', '.join(f['nuas'])}")
            if oc > larg: S['avisos'].append(f"{f['nome']} é maior que o corredor: luta sem espaço")
            S['L'].append(f)
    if ermo: S['ermo'] = list(ermo)                         # as espécies do ermo onde se luta (o feitiço "chamar" só vale nele)
    if habilidade.tem_hab(S):                               # (fase 2) A LUTA DE HABILIDADE: alguém traz habilidade (a luta sem habilidade é a de sempre, dado por dado)
        S['hab'] = True
        for f in S['L']: habilidade.prepara(S, f)
    _marca_1b(S)
    if any(f.get('coruja') for f in S['L']): S['coruja'] = True      # (a parte 10) há flecha que não canta: a luta ouve quem fez barulho
    if any(f.get('unicas') for f in S['L']): S['unicas'] = True; [unica_luta.prepara(S, f) for f in S['L'] if f.get('unicas')]      # (a etapa 310, a parte 10) A LUTA DAS ÚNICAS: alguém tem classe com única que se usa na luta; sem isso, a luta de sempre, dado por dado
    if any(f.get('lenda') or f.get('sede_arma') for f in S['L']): S['lenda'] = True       # (fase 5a) A LUTA DAS PEÇAS DO MUNDO: alguém traz poder de lenda (ou a Sede); sem isso, a luta de sempre, dado por dado
    if any(magia.tem_magia(f) for f in S['L']):             # A LUTA DE MAGIA: alguém traz feitiço, foco, amuleto, encanto, poção, traço novo ou fases
        S['magia'] = True
        for f in S['L']: magia.prepara(S, f)
    return S


def _guarda_magia(S, f):
    """o foco, o amuleto e as peças encantadas entram no S['itens'], como as outras peças: o desgaste deles volta ao estado"""
    if f.get('foco'): f['foco'] = _guarda_item(S, f['foco'])
    if f.get('amuleto'): f['amuleto'] = _guarda_item(S, f['amuleto'])
    for e in f.get('encantos') or []: e['item'] = _guarda_item(S, e['item'])


def _entra(S, f, lado, x):
    """alguém entra na luta já começada (o bicho chamado, o morto erguido): a ficha pronta, com o que cada lutador tem no começo"""
    f['lado'] = lado
    f.update(x=x, estado='pe', sangra=None, atordoado=0, chao=False, preso=False, abalado=False, reac=f['reacoes'], postura='firme', usou=[], testou=[], morte=[0, 0],
             agressor=None, recarga=0, sem_arma=False, resguardo=False, fugiu=False, golpeado=[], ini=0, pv_visto=f['pv'], veneno=None, agarrado=None, encurralado=False,
             golpes=0, andou_t=0, feriu_t=[], sopro_r=0)
    f.setdefault('moral', 'testa'); f.setdefault('papel', 'frente'); _campos_1b(f)
    if 'feridas0' in f: f['feridas'] = f.pop('feridas0')
    f.setdefault('feridas', []); f['feridas_antes'] = len(f['feridas'])
    for w in [f['arma'], f['arma2'], f['punho']] + f.get('armas_corpo', []) + [f.get('sopro')]:
        if w and not isinstance(w['item'], str): w['item'] = _guarda_item(S, w['item'])
    for pc in f['partes'].values():
        if not isinstance(pc['item'], str): pc['item'] = _guarda_item(S, pc['item'])
    for src in f['fontes']:
        if not isinstance(src['item'], str): src['item'] = _guarda_item(S, src['item'])
    if f['escudo'] and not isinstance(f['escudo']['item'], str): f['escudo']['item'] = _guarda_item(S, f['escudo']['item'])
    if not isinstance(f.get('foco') or '', str) or not isinstance(f.get('amuleto') or '', str) or any(not isinstance(e['item'], str) for e in f.get('encantos') or []): _guarda_magia(S, f)
    if f.get('vidros'): f['vidros'] = [x if isinstance(x, str) else _guarda_item(S, x) for x in f['vidros']]
    S['L'].append(f)
    if S.get('magia'): magia.prepara(S, f)
    if S.get('hab') or f.get('hab'):
        if not S.get('hab'):
            S['hab'] = True
            for o in S['L']: habilidade.prepara(S, o)
        else: habilidade.prepara(S, f)
    _marca_1b(S)
    if f.get('unicas'): S['unicas'] = True; unica_luta.prepara(S, f)
    if f.get('lenda') or f.get('sede_arma'): S['lenda'] = True
    if S.get('var'): _rea('entrou', S, f)      # (variedade) quem chega no meio também traz o efeito novo
    return f


def _campos_1b(f):
    """(a parte 2, fase 1b; DESENHO 9.4) os campos de luta da base nova, em todo lutador, zerados: a barra de carga por família e os calejos (o de arma e o que o feitiço de
    controle dá na resistência), a cabeça firme, o turno perdido pela carga e os últimos turnos (ninguém perde mais de 1 em cada 3), os filetes de sangue dos efeitos, o exposto,
    o amolecido e o aberto (a rodada em que vencem: nascem vencidos, −1, para o quadro da rodada 0 não mostrar ninguém exposto), o acuado e o susto, as fontes novas de medo da
    rodada, os usos dos efeitos, a desforra, e o que volta ao estado"""
    f.update(barra={k: 0 for k in TE.FAMILIAS}, calejo_f={k: 0 for k in TE.CALEJOS}, calejo_m={k: 0 for k in TE.FAMILIAS}, firme_cabeca=0, perde_turno=False, perdidos=[],
             filetes=[], exposto=-1, amolecido=-1, aberto=-1, prazo_r={}, acuado=False, susto_r=0, medo_fontes={}, fx_usos={}, desforra={}, turnos_n=0, efeitos_gastos=[], guardia_r=[0, 0])


def _marca_1b(S):
    """a luta em que alguém traz CARGA DE CABEÇA (o Aturdir; na fase 2, o Tranco e o fecho tranco): só nela a ferida grave na cabeça conta como turno perdido e dá a cabeça
    firme (3.5). A luta sem nada novo segue a de antes, dado por dado."""
    S['carga_cabeca'] = any(w and (w.get('efeitos') or {}).get('aturdir') for f in S['L'] for w in [f.get('arma'), f.get('arma2')] + list(f.get('armas_corpo') or [])) or bool(S.get('hab') and habilidade.traz_cabeca(S))


def _guarda_item(S, it):
    for k, v in S['itens'].items():
        if v is it: return k
    k = f"p{len(S['itens']) + 1}"; S['itens'][k] = it
    return k


# ---------- olhar o campo ----------
def diz(S, txt):
    if not S['quieto']: S['log'].append(TB.contrai(txt))
def _n(x): return f'{x:g}'.replace('.', ',').replace('-', '−')                 # 23,5 · −2,5
def _oa(f): return 'A' if f.get('bicho') and (TB.ESPECIES.get(f['bicho']) or f.get('fera_nova') or {}).get('artigo') == 'a' else 'O'       # ENCURRALADA: o gênero do BICHO, que a espécie diz. De gente a luta não sabe o gênero: as frases de gente não dependem dele  (variedade)
def _acoes(n): return f"{n} {'ação' if n == 1 else 'ações'}"
def _parte(e, parte): return TB.PARTES_BICHO.get(parte, parte) if e.get('bicho') else parte                       # bicho não tem braços
SUSTOS = dict(lider_caiu='o líder caiu', metade_caiu='metade dos seus caiu', golpe_terrivel='o golpe terrível', ferido_grave='por um fio', ferido='a ferida', pavor='o pavor', medo='o medo',
              medo_peca='o medo das peças')
def _a_quem(L): return 'um bicho' if all(o.get('bicho') and not tem(o, 'sem vida') for o in L) else 'quem não tem vida' if all(tem(o, 'sem vida') for o in L) else 'um bicho nem a quem não tem vida'
def de_pe(S, lado=None): return [f for f in S['L'] if f['estado'] == 'pe' and (lado is None or f['lado'] == lado)]
def _dons(f): return f.get('dons') or {}                     # (fase 3) os dons do lutador (F['dons'], do pessoas.ficha via dons.ficha)
def _raro(f): return _dons(f).get('raro')
def _jura(f): return None if f.get('jura_quebrou') else _dons(f).get('jura')
def _fdom(f, k): return k in (_dons(f).get('feitos') or ())
def _vicio(f, k): return k in (_dons(f).get('vicios') or ())
def _fol_visto(f):
    """(a conferência do Dia 59) o fôlego como vai à mesa (agora, máximo): o Fôlego de Mula escondido que ainda não decidiu fica fora (os +2), como a Mana do dom escondido (mana_vista)"""
    m = TD.FOLEGO_MULA if _raro(f) == 'folego_mula' and not _dons(f).get('visto') and not f.get('raro_fez') else 0
    return max(f['fol'] - m, 0), f['folmax'] - m
def _caido_meu(S, f): return any(o is not f and o['lado'] == f['lado'] and o['estado'] == 'caido' for o in S['L'])      # há um caído vivo do lado dele (a Última Guarda)
def _feriu(a, e):
    """(fase 3) FERIRAM: quem tirou PV deste lutador na luta inteira (o golpeado de hoje zera a cada rodada e não serve): a experiência do inimigo vencido"""
    fr = e.setdefault('feriram', [])
    if a['nome'] not in fr: fr.append(a['nome'])
    e['levou'] = e.get('levou', 0) + 1
def outro(lado): return 'B' if lado == 'A' else 'A'
def inimigos(S, f): return [o for o in de_pe(S, outro(f['lado'])) if not o.get('uni_some')]      # (a etapa 310, a parte 10) quem Já Estava Atrás: na primeira rodada, ninguém o acha
def dist(a, b): return abs(a['x'] - b['x'])
def frente(f): return 1 if f['lado'] == 'A' else -1
def entre(S, a, b): return any(min(a['x'], b['x']) < o['x'] < max(a['x'], b['x']) for o in de_pe(S) if o is not a and o is not b)
def lider(S, lado): return next((f for f in S['L'] if f['lado'] == lado and f.get('lider')), None)
def por_nome(S, nome): return next((f for f in S['L'] if f['nome'] == nome), None)
def inteiro(S, chave): return S['itens'][chave]['dur'][0] > 0
def tem(f, traco): return traco in f.get('tracos', ())          # o traço de bicho (lista fechada do tabelas_bichos)
def sem_prisao(L): return bool(L) and all(o.get('bicho') or tem(o, 'sem vida') for o in L)      # (a equipe, sombra) ninguém se rende a um bicho (3.14), nem ao morto que anda: render-se ao esqueleto era sair da cripta de graça, a qualquer hora


def _agarrado(S, f):
    """quem agarra este lutador agora (ou None). O bicho que cai, foge ou se afasta solta: só se agarra quem está colado."""
    if not f.get('agarrado'): return None
    g = por_nome(S, f['agarrado'])
    if g and g['estado'] == 'pe' and dist(g, f) <= 1: return g
    f['agarrado'] = None
    return None


def _armas(): import armas_var; return armas_var      # (variedade) as armas (só se chama com S['var'])
def _rea(nome, S, *a): import reacoes; return getattr(reacoes, nome)(S, *a)      # (variedade) o que a área dos efeitos responde (só se chama com S['var'])
def _nao_anda(S, f): return bool(f['preso'] or S.get('var') and _rea('nao_anda', S, f) or S.get('unicas') and unica_luta.preso(S, f) or _agarrado(S, f) or ((S.get('magia') or S.get('artes')) and (f.get('est') or {}).get('preso')) or (S.get('artes') and f.get('plantado') == f['turnos_n']))      # a perna presa, o bicho que agarra, o feitiço que prende; (a etapa 310) o Tiro Firme, que gasta o movimento
def _no_ar(S, f): return tem(f, 'voa') and not f['chao'] and not f['preso'] and not S['lugar'].get('largura') and not _agarrado(S, f)
def _derruba(S, a, e): return e['estado'] == 'pe' and not (S.get('var') and _rea('firme', S, e)) and not efeito(S, e, 'firme') and not (S.get('unicas') and unica_luta.fixa(S, e)) and e.get('ocupa', 1) <= a.get('ocupa', 1) and not (S.get('magia') and tem(e, 'imaterial')) and not (S.get('hab') and habilidade.firme(S, e))      # ninguém derruba quem é maior que ele (nem o imaterial)


def _apertado(S, f):
    """o bicho maior que o corredor luta apertado"""
    larg = S['lugar'].get('largura')
    return TB.APERTADO * math.ceil(f['ocupa'] - larg) if larg and f.get('ocupa', 1) > larg else 0


def arma_de(S, f):
    """a arma em uso agora: a principal; a segunda (ou as mãos) se a principal caiu, ou se é de tiro e há inimigo colado"""
    if f.get('bicho'): return f['armas_corpo'][f['golpes'] % len(f['armas_corpo'])]      # o bicho alterna as armas do corpo, golpe a golpe
    w = f['arma']
    if f['sem_arma'] or (w['distancia'] and not _atira_colado(S, f, w) and any(dist(f, e) <= 1 for e in inimigos(S, f))): return f['arma2'] or f['punho']      # (variedade) _atira_colado
    return w


def _atira_colado(S, f, w): return bool(S.get('var') and w.get('atira_colado') and not f['recarga'])      # (variedade) w['atira_colado'] (a besta de quem tem o jeito): carregada, fica na mão e atira em quem está colado


def guarda_de(S, f):
    """(o bônus, a peça) do que apara os golpes agora: o escudo (arma de uma mão, escudo inteiro) ou a própria arma, o que for melhor"""
    w = arma_de(S, f); esc = f['escudo'] if not (S.get('unicas') and unica_luta.sem_escudo(S, f)) else None      # (a parte 10) o escudo que a única arrancou do braço
    r = (esc['bonus'], esc) if esc and w['maos'] == 1 and inteiro(S, esc['item']) and esc['bonus'] >= w['aparo'] else (w['aparo'], w)      # (variedade)
    return _armas().guarda(S, f, *r) if S.get('var') else r      # (variedade)


def defesa_de(S, f): return f['def_fixa'] + da_mao(S, f, 'defesa') + guarda_de(S, f)[0]


def da_mao(S, f, qual):
    """OS GANHOS DA MÃO SEGUEM A ARMA: o que os nós de arma da árvore dão com a arma que está na mão agora, menos o que davam com a do começo (que já está na ficha). Zero para quem não trocou
    de arma, não a perdeu nem saca a segunda de perto, e para quem não tem nó de arma"""
    v = f.get('da_mao')
    if not v: return 0
    i = arvore.DA_MAO.index(qual); return (arma_de(S, f).get('da_mao') or (0,) * len(v))[i] - v[i]


def segue_mao(S, f):
    """o fôlego máximo dos nós de arma segue a arma da mão (no começo do turno dele, e na hora em que troca de arma): o que sai leva o fôlego que passa do máximo; o que volta não enche"""
    if not f.get('da_mao'): return
    i = arvore.DA_MAO.index('folego'); q = f['da_mao'][i] + da_mao(S, f, 'folego')
    if q != f['da_mao_fol']: f['folmax'] += q - f['da_mao_fol']; f['da_mao_fol'] = q; f['fol'] = min(f['fol'], f['folmax'])


def _vale(S, f, src):
    """a fonte vale agora? A peça inteira; e o escudo só com a arma de uma mão em uso (como a Guarda e o aparo de hoje: com a arma de duas mãos, o escudo vestido não guarda)"""
    return inteiro(S, src['item']) and not (src.get('escudo') and arma_de(S, f)['maos'] != 1) and not (S.get('unicas') and unica_luta.dorme(S, f))      # (a parte 10) a peça que a única calou


def efeito(S, f, chave):
    """o efeito de armadura, escudo, amuleto ou foco que está valendo agora (a peça desfeita não tem efeito; o escudo, só com a arma de uma mão; o mesmo efeito de duas fontes
    vale o maior: P5)"""
    return maior([src for src in f['fontes'] if _vale(S, f, src)], chave)


def _fonte(S, f, chave):
    """a fonte inteira de onde vem o efeito (para gastar o uso dele), ou None"""
    vs = [src for src in f['fontes'] if chave in src['efeitos'] and _vale(S, f, src)]
    return max(vs, key=lambda s_: TE.ordem_valor(chave, s_['efeitos'][chave])) if vs else None


def _fixo(S, f, qual, w=None, alvo=None, livre=''):
    """P3: o NÚMERO FIXO novo (acerto, Defesa, coragem, resistência à carga), somado de tudo o que é novo, com o teto (+8; a resistência, +16). O de hoje (a mão, o corpo, o
    líder, a matilha, o benzido) fica fora da conta."""
    if qual == 'acerto':
        ef = (w or {}).get('efeitos') or {}; v = ef.get('certeira') or 0
        if ef.get('desforra') and alvo is not None and f['desforra'].get(alvo['nome']): v += TE.DESFORRA
        if S.get('hab'): v += habilidade.acerto_mais(S, f)                 # (fase 2) as batidas, a Sanha, a Teima, a Mira Firme, o Manter à Distância
        if _furia(f, w): v += f['furia_p'][0]                                 # (os povos, Dia 310) a fúria do meio-orc
        if (w or {}).get('un') or f.get('coruja'): import unica_oficio; v += unica_oficio.golpe_acerto(f, w, alvo)      # (a parte 10) o dente na liga, a flecha de coruja
        if f.get('dons'): v += _dons_acerto(S, f, w, livre)                # (fase 3) o Sangue Quente, a Mão que Fez, a Última Guarda, o cabo comprido
        if f.get('classe'): v += classe.luta_acerto(S, f, w, alvo)           # (fase 4) a passiva e a própria da classe (o Primeiro Talho, a Mão Dupla)
        if S.get('unicas'): v += unica_luta.fixo(S, f, qual, w, alvo, livre)      # (a parte 10) as únicas: as dele, e o que elas puseram nele
        if S.get('var'): v += G.soma('luta.fixo', S, f, qual, w, alvo)      # (variedade)
        return min(TE.FIXO_TETO, v)
    if qual == 'defesa':
        es = f.get('escudo'); v = 0
        if es and inteiro(S, es['item']) and arma_de(S, f)['maos'] == 1: v = next((src['efeitos'].get('guarda') or 0 for src in f['fontes'] if src['item'] == es['item']), 0)
        if S.get('hab'): v += habilidade.defesa_mais(S, f)                 # (fase 2) a Guarda de Bigorna
        if f.get('classe'): v += classe.luta_defesa(S, f, w, alvo)         # (fase 4) o Corpo na Frente, a Chama de Voto, o Formar; (a parte 10) o Passo Medido, contra quem veio colar
        if S.get('unicas'): v += unica_luta.fixo(S, f, qual, w, alvo, livre)
        if S.get('var'): v += G.soma('luta.fixo', S, f, qual, w, alvo)      # (variedade)
        return min(TE.FIXO_TETO, v)
    if qual == 'coragem':
        rb = efeito(S, f, 'robusta'); vz = _voz(S, f)
        return min(TE.FIXO_TETO, (efeito(S, f, 'coragem') or 0) + (rb[0] // 2 if rb else 0) + f.get('coragem_escudo', 0) + ((f.get('titulo') or {}).get('coragem') or 0) + (habilidade.coragem(S, f) if S.get('hab') else 0)
                   + (TD.PEITO if _raro(f) == 'peito_carvalho' else 0) + (TD.VOZ['coragem'] if vz else 0) + (classe.luta_coragem(S, f) if f.get('classe') else 0) + (unica_luta.fixo(S, f, qual) if S.get('unicas') else 0)      # (variedade)
                   + (G.soma('luta.fixo', S, f, qual, w, alvo) if S.get('var') else 0))      # (variedade)      # (fase 4) o Pendão, a Firmeza do Mestre      # (fase 3) o Peito de Carvalho; a Voz de Comando de um aliado a 3 casas
    if qual == 'resistencia':
        rb = efeito(S, f, 'robusta'); return min(TE.RESIST_TETO, (rb[0] if rb else 0) + (classe.luta_resist(S, f, w) if f.get('classe') else 0) + (unica_luta.fixo(S, f, qual, w) if S.get('unicas') else 0)      # (variedade)
                                                     + (G.soma('luta.fixo', S, f, qual, w, alvo) if S.get('var') else 0))      # (variedade)      # (w: a família da carga)
    return 0


def _furia(f, w):
    """(os povos, Dia 310) a FÚRIA do meio-orc (povos.ficha: furia_p = [o acerto, a fração do dano, abaixo de que fração do PV]) vale neste golpe? Ferido, ele acerta e bate mais, de
    perto (a raiva é do braço: no tiro, não)"""
    fp = f.get('furia_p'); return bool(fp) and f['pv'] < f['pvmax'] * fp[2] and not (w or {}).get('distancia')


def _dons_acerto(S, f, w, livre=''):
    """(fase 3) o acerto dos dons, das juras e dos vícios neste golpe (entra no teto de +8 dos fixos novos: P3)"""
    v = 0
    if _raro(f) == 'sangue_quente' and f['pv'] < f['pvmax'] * 0.5 and not f.get('sq_apagou'): v += TD.SANGUE_QUENTE
    if _fdom(f, 'mao_que_fez') and (w or {}).get('propria'): v += TD.MAO_QUE_FEZ
    if _jura(f) == 'ultima_guarda' and _caido_meu(S, f): v += TD.JURAS['ultima_guarda']['acerto']
    if livre == 'o alcance bate primeiro' and _vicio(f, 'cabo_comprido'): v += TD.CABO_COMPRIDO
    return v


def _voz(S, f):
    """(fase 3) a VOZ DE COMANDO de um aliado a 3 casas (não a de si mesmo): o aliado que a tem, ou None"""
    return next((o for o in de_pe(S, f['lado']) if o is not f and _raro(o) == 'voz_comando' and dist(o, f) <= TD.VOZ['casas']), None)


def tipo_alvo(f):
    """o tipo do alvo para a Caçadora: o dragão, o morto (quem não tem vida), o povo (goblin, orc...), o bicho ou a gente"""
    b = f.get('bicho')
    if b and (b == 'dragão' or str(b).startswith(('dragão-', 'verme-do-'))): return 'dragão'      # o dragão da tabela dos bichos e os dos dragões (tabelas_dragoes: dragão-da-serra-..., verme-do-brejo-...)
    if 'sem vida' in (f.get('tracos') or ()): return 'morto'
    if f.get('povo'): return 'povo'
    return 'bicho' if b else 'gente'


def _vaga(S, f, e, w):
    """o CERCO: em campo aberto só tantos batem corpo a corpo no mesmo alvo na mesma rodada (em volta do bicho, pelo tamanho dele)"""
    if S['lugar'].get('largura'): return True
    longe = w['haste'] and dist(f, e) == 2
    if any(n == f['nome'] for n, _ in e['golpeado']): return True
    perto, haste = e.get('cerco') or (T.CERCO, T.CERCO_HASTE)
    return sum(1 for _, l in e['golpeado'] if l == longe) < (haste if longe else perto)


def alvos(S, f, w, cerco=True):
    """[(inimigo, penalidade)] que esta arma alcança agora"""
    out = []
    for e in inimigos(S, f):
        dd = dist(f, e)
        if w['distancia']:
            if dd < 2 and not _atira_colado(S, f, w) or dd > w['alcance']: continue      # (variedade) _atira_colado
            if any(dd > T.TEMPO[k]['sem_tiro_longe'] for k in S['tempo'] if 'sem_tiro_longe' in T.TEMPO[k]) and not (S.get('ceu') and dd <= __import__('ceu').casas(S)): continue      # (a equipe, céu) a neblina do céu deixa ver mais longe do que a do feitiço
        else:
            if dd > max(1, w['alcance']): continue
        if S.get('unicas') and unica_luta.nao_bate(S, f, e): continue      # (a parte 10) a única o proíbe de golpear este
        if not w['distancia']:
            if cerco and not _vaga(S, f, e, w): continue
        pen = T.ENTRE if entre(S, f, e) and S['lugar'].get('alto') != f['lado'] else 0
        if w['haste'] and dd <= 1: pen += T.HASTE_COLADO
        out.append((e, pen))
    return out


# ---------- o golpe ----------
def golpe(S, a, e, w, livre='', extra=None):
    """o golpe (ou o tiro) de a em e com a arma w. (Fase 1b) O golpe EXTRA (o segundo golpe, a ceifadora, a varredura, a tempestade; e o golpe livre de hoje) não puxa
    outro golpe extra e põe metade da carga (P8); extra='meio' tira metade do dano (a varredura). O golpe de verdade, que acertou, puxa os extras da arma."""
    if S.get('ramo_ha') and a.get('ramo') and not __import__('ramos_presa').golpeia(S, a): return None      # (variedade) a Flecha Só: um golpe por rodada, venha de onde vier
    if S.get('ramo_ha') and __import__('ramos').duelo_barra(S, a, e): return None      # (variedade) o desafio da Praça: ninguém de fora bate, nem em reação
    if not livre and not extra: a['golpeou_t'] = True        # (fase 3) golpeou neste turno (o Peso não apaga; o pé não vale)
    fora = S.pop('gv', None) if S.get('var') else None      # (variedade) S['gv'], o golpe aberto (do dado ao fim dele): o golpe dentro de outro tem o seu, e devolve o de fora
    r = _golpe(S, a, e, w, livre, extra)
    if r and not livre and not extra and a['estado'] == 'pe' and not S['fim']:
        _extras(S, a, w, r)
        if S.get('hab'): habilidade.extras(S, a, w, r)      # (fase 2) a Varrida
        if S.get('lenda') and _ld(a, 'sete'): _sete(S, a, w, r)       # (fase 5a) os sete de uma vez
    if S.get('var'):                                        # (variedade) o golpe fecha: volta o de fora, ou nenhum
        S.pop('gv', None)      # (variedade)
        if fora is not None: S['gv'] = fora      # (variedade)
    return r


def _medo_acerto(f): return TE.ACUADO if f.get('acuado') else T.ABALADO if f['abalado'] else 0      # a escada do medo no acerto: o abalado −2, o acuado −4 (não somam)


def _luz(S, f, w):
    """o dono tem uma peça com Luz (a arma na mão, ou uma fonte inteira)? O escuro não pesa no golpe dele (no tiro, metade)"""
    return bool((w.get('efeitos') or {}).get('luz') or efeito(S, f, 'luz'))


def _guardia(S, g):
    """a Guardiã: guardar um aliado colado não gasta a reação, uma vez por rodada (o escudo inteiro)"""
    gr = g.get('guardia_r') or [0, 0]
    if not isinstance(gr, list): gr = [gr, 1]
    return bool(efeito(S, g, 'guardia')) and (gr[0] != S['r'] or gr[1] < TE.GUARDIA_RODADA)


def faixa_critico(w):
    """P6: a faixa do crítico desta arma, a melhor entre as fontes (a de antes 20/11; o critico_19, 19/11; o Crítico, pela categoria; o Golpe do Fim, 17/11), nunca melhor que 17/7"""
    ef = w.get('efeitos') or {}; fx = [(20, T.CRIT_OUTRO)]
    if ef.get('critico_19'): fx.append(TE.LEGADO['critico_19']['critico'])
    if ef.get('critico'): fx.append(tuple(ef['critico']))
    if ef.get('golpe_do_fim'): fx.append(TE.GOLPE_DO_FIM['critico'])
    return fx[0] if len(fx) == 1 else TE.melhor_critico(*fx)


def _pilha(S, a, e, w, extra):
    """P1: a conta da pilha no fim: (1 + PEÇAS) × (1 + TÉCNICA) × (1 + DOM) × ESTADOS × (1 − COURAÇA). Na fase 1b, PEÇAS (o Gume e a Caçadora contra o tipo dela, até +100%),
    os ESTADOS (o alvo exposto ×1,5; quem bate amolecido ×0,75) e a COURAÇA do alvo (em curva, até 75%); a TÉCNICA e o DOM chegam nas fases 2 e 3. A varredura: metade."""
    ef = w.get('efeitos') or {}; pc = ef.get('gume') or 0; cz = ef.get('cacadora')
    if cz and cz[1] == tipo_alvo(e): pc += cz[0]
    if w.get('banho'): import bancada; pc += bancada.oleo_pecas(e, w)      # (a bancada inteira) o óleo de fera
    if a.get('titulo'): import nome_lamina; pc += nome_lamina.dano(a, e)      # (a equipe, nome) o título Mata-X: o dano a mais contra o que X é
    if w.get('un'): import unica_oficio; pc += unica_oficio.golpe_pecas(e, w)      # (a parte 10) o fio assentado, o óleo do altar
    if ef.get('sede') and a.get('sede_acesa'): pc += TPC.SEDE['dano']                       # (fase 5a) a Sede acesa: +50% no grupo PEÇAS
    if S.get('var'): pc += G.soma('luta.pilha', S, a, e, w)      # (variedade)
    m = 1 + min(TE.PILHA['pecas'], pc)
    if a.get('_arte') and a['_arte']['dano'] < 1: m *= a['_arte']['dano']      # (a etapa 310) a Arte que bate mais leve que o golpe (a que abre distância, a que pega todos)
    if S.get('hab') or a.get('classe') or S.get('unicas'):                     # (fase 2) o grupo TÉCNICA: as batidas, a Sanha, o Golpe de Voto (até +40%); (fase 4) e o dano fixo da classe
        m *= 1 + min(TE.PILHA['tecnica'], (habilidade.tecnica(S, a, e, w) if S.get('hab') else 0) + (classe.luta_dano(S, a, e, w) if a.get('classe') else 0) + (unica_luta.tecnica(S, a, e, w) if S.get('unicas') else 0))
    if _furia(a, w): m *= 1 + a['furia_p'][1]                  # (os povos, Dia 310) a fúria do meio-orc: um grupo dela, fora das vagas e dos outros
    if a.get('peso'): m *= 1 + min(TE.PILHA['dom'], TD.PESO['por'] * a['peso'])           # (fase 3) o grupo DOM: o PESO DA MÃO, +20% em todo golpe por peso (até +60%)
    if e['exposto'] >= S['r']: m *= TE.EXPOSTO
    if a['amolecido'] >= S['r']: m *= TE.AMOLECIDO
    cou = efeito(S, e, 'couraca')
    if cou: m *= 1 - TE.curva(cou)
    if extra == 'meio': m *= 0.5
    return m


def _golpe(S, a, e, w, livre='', extra=None):
    rei_df = 0
    if S.get('lenda') and not w.get('area'):                                                    # (fase 5a) ninguém passa: o golpe em quem o dono guarda vai nele (e ele o espera: +Defesa)
        e0 = e; e = _ninguem_passa(S, e); xr = TPC.LENDAS['lenda_rei']
        rei_df = xr['defesa'] if e is not e0 or (xr['muro'] and _ld(e, 'rei') and any(o is not e and dist(o, e) <= xr['casas'] for o in de_pe(S, e['lado']))) else 0      # (o muro: o dono que guarda alguém apara todo golpe)
    g = None if w.get('area') else next((x for x in de_pe(S, e['lado']) if x.get('guarda') == e['nome'] and x is not e and dist(x, e) <= 1 and not (S.get('ramo_ha') and __import__('ramos').duelo_barra(S, a, x)) and (x['reac'] > 0 or _guardia(S, x) or x.get('classe') and classe.guarda_livre(S, x))), None)
    if g:
        if _guardia(S, g):
            gr = g.get('guardia_r') if isinstance(g.get('guardia_r'), list) else [0, 0]
            g['guardia_r'] = [S['r'], (gr[1] + 1) if gr[0] == S['r'] else 1]; diz(S, f"  {g['nome']} se põe na frente de {e['nome']} (a Guardiã: sem gastar a reação)")
        elif g.get('classe') and classe.guarda_livre(S, g): g['guardia_r'] = [S['r'], 1]; diz(S, f"  {g['nome']} se põe na frente de {e['nome']} (o Corpo na Frente: sem gastar a reação)")      # (a parte 10) a passiva do Anteparo
        else: g['reac'] -= 1; diz(S, f"  {g['nome']} se põe na frente de {e['nome']}")
        e = g
    ux = unica_luta.vai_golpear(S, a, e, w, livre) if S.get('unicas') else None      # (a parte 10) 'primeiro_golpe' e 'inimigo_golpeia': o que as únicas dizem antes do dado
    if ux and ux.get('nega'): return None
    if ux and ux.get('alvo'): e = ux['alvo']
    tiro = w['distancia']; pa, pd = T.POSTURAS.get(a['postura']) or T.POSTURAS['firme'], T.POSTURAS.get(e['postura']) or T.POSTURAS['firme']      # (a postura nova `bigorna` vale pela habilidade)
    hb = S.get('hab')
    if a.get('classe') or a.get('conta_golpes'): a['classe_golpes'] = a.get('classe_golpes', 0) + 1      # (fase 4) os golpes dados (o Primeiro Talho; a Bigorna-Viva)
    if hb: habilidade.golpe_antes(S, a, e, w, livre, extra)             # (fase 2) a Roda, o fecho, a declarada, a Riposta, o Manter à Distância: o que a habilidade põe antes do dado
    if not tiro and not livre and not any(n == a['nome'] for n, _ in e['golpeado']): e['golpeado'].append([a['nome'], bool(w['haste'] and dist(a, e) == 2)])
    bon = w['acerto'] + pa[0] - (T.SEM_FOLEGO if a['fol'] <= 0 else 0) + _medo_acerto(a)
    bon += sum(T.FERIDAS['braços'][1 if gr else 0] for p, gr in a['feridas'] if p == 'braços')
    bon += sum(T.TEMPO[k].get('tiro' if tiro else 'acerto', 0) for k in S['tempo'])
    if 'escuro' in S['tempo'] and S.get('lenda') and _ld(a, 'noite'): bon -= T.TEMPO['escuro']['tiro' if tiro else 'acerto']      # (fase 5a) a noite que não acaba: o escuro não pesa no dono
    elif 'escuro' in S['tempo'] and _luz(S, a, w): bon -= T.TEMPO['escuro']['tiro' if tiro else 'acerto'] * TE.LUZ[1 if tiro else 0]     # (fase 1b) a Luz: tira do golpe do dono a parte do escuro dela (TE.LUZ)
    elif 'escuro' in S['tempo'] and tem(a, 'vê no escuro'): bon -= T.TEMPO['escuro']['tiro' if tiro else 'acerto'] * (1 - (TP.ESCURO_TIRO if tiro else TP.ESCURO))      # quem vê no escuro (o povo, etapa 4b): no golpe o escuro tira só a metade; no tiro, inteiro (ESCURO_TIRO)
    elif 'escuro' in S['tempo'] and (_raro(a) == 'olho_gato' or (_fdom(a, 'voltou_fundo') and S.get('masmorra'))):      # (fase 3) o OLHO DE GATO (como quem vê no escuro) e o que VOLTOU DO FUNDO
        pen = T.TEMPO['escuro']['tiro' if tiro else 'acerto']                                                # (o conserto: quem tem os dois fica com o maior, não com o primeiro)
        og = pen * (1 - (TP.ESCURO_TIRO if tiro else TP.ESCURO)) if _raro(a) == 'olho_gato' else 0
        vf = pen * (0.5 if tiro else 1.0) if (_fdom(a, 'voltou_fundo') and S.get('masmorra')) else 0
        bon -= min(og, vf)
        if og < vf: a['_og'] = vf - og                       # o que só o Olho de Gato tirou (o que decide e o mostra)
    if S.get('lenda') and S['r'] <= TPC.LENDAS['lenda_aurora']['rodadas'] and any(_ld(o, 'aurora') for o in de_pe(S, outro(a['lado']))): bon -= TPC.LENDAS['lenda_aurora']['ofusca']      # (fase 5a) a primeira luz nos olhos de quem enfrenta o dono
    if 'escuro' in S['tempo'] and S.get('lenda') and not _ld(a, 'noite') and any(_ld(o, 'noite') for o in de_pe(S, outro(a['lado']))):
        bon += T.TEMPO['escuro']['tiro' if tiro else 'acerto'] * (TPC.LENDAS['lenda_noite']['vezes'] - 1)      # (fase 5a) e pesa dobrado nos inimigos do dono
    if S['lugar'].get('alto') == a['lado']: bon += T.ALTO['tiro' if tiro else 'acerto']
    limpo = tiro and bool(a.get('presa')) and bool(a.get('classe')) and __import__('classe').sem_cobertura(a, e)      # (a parte 10) a Presa Jurada na Plena
    if tiro and S['lugar'].get('cobertura') == e['lado'] and not limpo: bon += T.COBERTURA
    if entre(S, a, e) and S['lugar'].get('alto') != a['lado'] and not w.get('area') and not limpo: bon += T.ENTRE
    if w['haste'] and dist(a, e) <= 1: bon += T.HASTE_COLADO
    if tiro and a['fugiu']: bon += T.TIRO_FUGINDO
    esp = _golpe_especial(S, a, w, livre, e); mb, md = _dos_bichos(S, a, e, w, esp); bon += mb      # o bote e a investida; o que os traços e o tamanho mexem
    bon += _fixo(S, a, 'acerto', w, e, livre)                                                        # (fase 1b) a Certeira e a Desforra (P3: até +8); (fase 3) os dons
    if a.get('classe') or a.get('conta_golpes'): a['classe_bateu'] = True      # (a parte 10) o primeiro golpe da luta já foi: o Primeiro Talho é só nele, e quem golpeou não é a Bigorna-Viva
    if ux: bon += ux.get('acerto', 0)
    if a.get('furia_p') and not a.get('furia_dita') and _furia(a, w): a['furia_dita'] = True; diz(S, f"    a FÚRIA de {a['nome']}: ferido abaixo da metade, acerta e bate mais")      # (os povos) diz uma vez
    if (a.get('dons') or e.get('dons')) and not w.get('area'): bon += _dons_golpe(S, a, e, w, livre, tiro)       # (fase 3) o pé (o golpe livre do recuo), o vento, o calor do Olho de Gato
    if hb: bon += habilidade.acerto_pena(S, a)                                                       # (fase 2) o acerto a menos: a declarada, a Riposta, a bigorna
    df = md + (e['def_fixa'] + da_mao(S, e, 'defesa') if w.get('area') else defesa_de(S, e)) + pd[1] - (T.SEM_FOLEGO if e['fol'] <= 0 else 0) + (T.CHAO if e['chao'] else 0) + (T.PRESO if e['preso'] else 0) + (T.RESGUARDO if e['resguardo'] else 0)
    if not w.get('area'): df += _fixo(S, e, 'defesa', w, a)                                           # (fase 1b) a Guarda do escudo (P3: até +8)
    if e.get('licao'): df += __import__('desafeto').guarda(S, e, w)                                   # (a equipe, duelo) o inimigo que volta sabe se guardar da arma que o feriu
    pn = TE.ABERTO if e['aberto'] >= S['r'] else 0                                                   # (fase 1b) o aberto do atordoado (as penas novas de Defesa no alvo: vale a pior)
    if hb: pn = min(pn, habilidade.abrir(S, a, e)); df += habilidade.defesa_pena(S, a, e)           # (fase 2) o ABRIR da Roda (não soma com o aberto); o preço da Sanha
    df += pn + rei_df + (ux.get('defesa', 0) if ux else 0)
    df += sum(T.TEMPO[k].get('defesa', 0) for k in S['tempo'])
    df -= T.FLANCO * min(T.FLANCO_MAX, sum(1 for n, _ in e['golpeado'] if n != a['nome']))       # cercado: cada um que já bateu nele abre a guarda para o próximo
    if S.get('magia'): mb, md = magia.no_golpe(S, a, e, w); bon += mb; df += md                 # a bênção, o escudo, o mau-olhado, a fúria, o escuro de quem é noturno...
    tr = e['partes'].get('tronco'); perf = (w.get('efeitos') or {}).get('perfura')                # mirar a fresta: só contra armadura melhor que a arma, e só quando compensa
    # (fase 1b) a escolha de mirar é a de hoje, com ou sem a Perfura: a Perfura só muda a proteção (com a mira, vale o maior; nunca abaixo de um terço), e assim nunca piora o golpe.
    # Com a escolha refeita pela Perfura (mirar renderia menos), o robô de hoje, que pesa a mira sem contar o crítico, deixava de mirar no nível 150 e a Perfura Comum TIRAVA 15 pontos
    ganho = T.MIRA_PROT; fr0 = habilidade.fresta(S, a, w) if hb else None; fr = unica_luta.fresta(S, a, w, fr0) if a.get('unicas') else fr0; ma = fr or T.MIRA_ACERTO      # (fase 2) a Mira Firme do Perito: a fresta pede −5 no tiro
    mira = bool(tr and inteiro(S, tr['item']) and tr['cat'] > w['cat'] and not tem(e, 'couraça') and not w.get('area') and chance(df - bon - ma) * ganho > chance(df - bon))
    if mira:
        bon += ma
        if fr0: habilidade.mirou(a)
    if w['item'] not in S['usadas']: S['usadas'].append(w['item'])
    for pc in list(e['partes'].values()) + ([e['escudo']] if e['escudo'] else []):
        if pc['item'] not in S['usadas']: S['usadas'].append(pc['item'])
    bon += d4s(w['d4']) if 'd4' in w else d4_de(a, 'Força')        # (o peso) os d4 do atributo da arma (a arma do corpo e o sopro: a Força)
    j = _jogada_certa(bon) if (_jura(a) == 'mao_certa' or (a.get('est') or {}).get('cego')) and not w.get('area') else jogada(bon, faixa_critico(w) if not ux else unica_luta.critico(S, a, e, faixa_critico(w)))      # (fase 3) a Jura da Mão Certa: o dado nunca explode nem dá crítico
    if tiro and a.get('coruja') and not w.get('area'): import unica_oficio; unica_oficio.tirou(S, a, e, w)      # (a parte 10) a flecha de coruja voou
    elif S.get('coruja'): S['ouviu'] = True                 # ... e o golpe que se ouve: o alarme da masmorra
    cab = f"  {a['nome']} {'sopra em' if w.get('area') else 'atira em' if tiro else 'golpeia'} {e['nome']}" + (f' ({livre})' if livre and not w.get('area') else '') + (f" ({esp['nome']})" if esp else '') + (' mirando a fresta' if mira else '') + (' (no ar)' if not tiro and w['alcance'] < 2 and _no_ar(S, e) else '')
    if hb and (a.get('_hg') or {}).get('decl'): cab += f" ({habilidade.nome(a['_hg']['decl'])})"      # (a equipe, acertos) a técnica declarada que errava gastava o uso sem o registro dizer que o golpe era ela
    if a.get('bicho') and not w.get('area'): a['golpes'] += 1; a['andou_t'] = 0
    if S.get('unicas'): j = unica_luta.dado(S, a, e, w, j, df, bon)      # (a parte 10) a única que rola o dado de novo
    if S.get('var'):                                        # (variedade) o golpe aberto, e o dado que um módulo muda (no luta.dado, S['gv'] já diz livre e extra)
        gv = S['gv'] = dict(quem=a['nome'], crit=bool(j['crit']), falha=bool(j['falha']), livre=livre, extra=extra, aparado=False, falta=0, prot=None)      # (variedade)
        j = G.passa('luta.dado', j, S, a, e, w, df, bon); gv.update(crit=bool(j['crit']), falha=bool(j['falha']))      # (variedade)
    if j['falha']:
        diz(S, f"{cab}: dois 1, erra feio"); _gasta(S, a, w, 1)
        if S.get('var'): gv['falta'] = max(0, df - j['total'])      # (variedade)
        if S.get('lenda') and _ld(e, 'mare') and TPC.LENDAS['lenda_mare']['no_erro']: _volta_mare(S, a, e, w, livre)      # (fase 5a) a volta da maré: quem tenta e erra também leva
        if S.get('lenda') and TPC.LENDAS['lenda_lobo']['erro_zera']: a.pop('lobo_c', None)
        if hb: habilidade.errou(S, a, e, w, j, df)
        if S.get('unicas'): unica_luta.errou(S, a, e, w, j, df, livre)
        if S.get('var'): G.avisa('luta.errou', S, a, e, w)      # (variedade)
        return None
    ponta = ''
    if j['total'] < df and not j['crit']:
        if _jura(a) == 'mao_certa' and not w.get('area') and df - j['total'] <= TD.JURAS['mao_certa']['janela']: ponta = ' (a Mão Certa: errava por pouco, e acerta)'      # (fase 3) a Jura da Mão Certa: o que erra por 1 a 5 acerta
        elif (w.get('efeitos') or {}).get('ponta_certa') and 'ponta_certa' not in a['usou'] and df - j['total'] <= TE.PONTA_CERTA:     # (fase 1b) a Ponta Certa: uma vez por luta, o golpe que errou por 5 ou menos acerta
            a['usou'].append('ponta_certa'); ponta = ' (a Ponta Certa: errava por pouco, e acerta)'
        else:
            gb, gp = guarda_de(S, e)
            if S.get('var'): gb = _armas().gb(S, e, gb)      # (variedade)
            aparado = not tiro and gb > 0 and df - j['total'] <= gb
            if S.get('var'): gv.update(aparado=aparado, falta=df - j['total'])      # (variedade)
            if S.get('lenda') and TPC.LENDAS['lenda_lobo']['erro_zera']: a.pop('lobo_c', None)
            diz(S, f"{cab}: {_n(j['total'])} contra {_n(df)}, {'aparado' if aparado else 'erra'}")
            if aparado and _aparadora(S, e, gp) and not (TE.APARADORA_RODADA == 'rodada' and e.get('aparou_r') == S['r']) and not (TE.APARADORA_RODADA == 'luta' and e.get('aparou_r')):
                a['fol'] -= 1; e['aparou_r'] = S['r']; diz(S, f"    a Aparadora de {e['nome']}: {a['nome']} perde 1 de fôlego")
            if aparado and gp['cat'] != w['cat']:                # dois aços se encontram: o pior gasta
                if gp['cat'] > w['cat']: _gasta(S, a, w, 1)
                elif gp is e['escudo']: _gasta_armadura(S, e, gp['nome'], gp['item'], 1)
                else: _gasta(S, e, gp, 1)
            if hb: habilidade.errou(S, a, e, w, j, df)                    # (fase 2) a batida que errou; a RIPOSTA de quem apara
            if S.get('lenda') and _ld(e, 'mare') and TPC.LENDAS['lenda_mare']['no_erro']: _volta_mare(S, a, e, w, livre)
            if S.get('unicas'): unica_luta.errou(S, a, e, w, j, df, livre)      # (a parte 10) 'errei' e 'erraram_em_mim'
            if S.get('var'): G.avisa('luta.errou', S, a, e, w)      # (variedade)
            return None
    if a.get('dons') and not ponta: _raro_decidiu(S, a, j, df)                          # (fase 3) o dom raro escondido que fez o golpe passar (o Sangue Quente, o Olho de Gato)
    if w.get('dom') and not j['crit'] and j['total'] - w['dom'] < df and not ponta:       # O DOM (etapa da magia): este golpe só passou por causa dele (não rola nada a mais: a luta de quem não tem dom é a de sempre)
        if a.get('controla') and not a.get('dom_fez'): diz(S, f"    ({a['nome']} acerta por pouco: sem o dom, errava)")
        a['dom_fez'] = True                                 # a luta que volta ao estado faz disto a marca.dom_visto
    parte = T.ONDE[D.d(10)]; pc = e['partes'].get(parte); vestida = bool(pc and inteiro(S, pc['item']))
    if S.get('var') and gv.get('parte'): parte = gv['parte']; pc = e['partes'].get(parte); vestida = bool(pc and inteiro(S, pc['item']))      # (variedade) o golpe que escolhe onde bate
    if a.get('_arte'): parte = habilidade.novas.onde(a, parte)      # (a equipe, novas) a técnica que diz onde bate (na perna, no elmo): a ferida é a de lá (a peça que protege segue a do dado)
    if S.get('var') and e.get('vs_manga') == 'oferecida' and a.get('bicho') and not w.get('area'): parte = 'braços'; pc = e['partes'].get(parte); vestida = bool(pc and inteiro(S, pc['item']))      # (variedade) a Manga de Morder: o bote vai ao braço que se ofereceu
    prot = pc['rd'] * (1 if w.get('area') else T.MATRIZ[w['golpe']][pc['material']]) / (2 if j['crit'] and not tem(e, 'couraça') else 1) if vestida else T.NU
    if vestida and _raro(e) == 'couro_bigorna': prot *= TD.COURO                                # (fase 3) o COURO DE BIGORNA: a armadura protege um décimo a mais
    prot_novo = prot
    if hb:                                                  # (fase 2) o GOLPE DE QUEBRA: o mesmo efeito da Perfura (vale o maior: P5); custa 1 de fôlego no golpe em que vale
        qb = habilidade.quebra(S, a, w, pc, vestida)
        if qb: perf = min(perf, qb) if perf else qb; a['fol'] -= 1
    if mira and vestida and pc['cat'] > w['cat']: prot /= T.MIRA_PROT
    if perf and vestida and pc['cat'] > w['cat']: prot_novo = prot_novo * max(TE.PERFURA_PISO, min(1 / T.MIRA_PROT if mira else 1.0, perf))      # (fase 1b) a Perfura: vale o maior com a mira, nunca abaixo de um terço
    else: prot_novo = prot
    if S.get('lenda') and _ld(a, 'lobo') and not w.get('area'):                                   # (fase 5a) a lâmina que lembra: do 3º golpe seguido no mesmo alvo, a armadura não conta
        c_ = a.get('lobo_c') or [None, 0]; n_ = c_[1] + 1 if c_[0] == e['nome'] else 1; a['lobo_c'] = [e['nome'], n_]
        if n_ >= TPC.LENDAS['lenda_lobo']['n'] and vestida: prot = prot_novo = T.NU; _conta(S, 'lenda_lobo')
    if S.get('unicas'): prot_novo = unica_luta.protecao(S, a, e, w, prot_novo, pc, vestida)      # (a parte 10) a armadura que a única racha ou acha
    if S.get('var'): gv['prot'] = prot_novo; prot_novo = G.passa('luta.protecao', prot_novo, S, a, e, w, pc if vestida else None)      # (variedade)
    # OS DADOS (P2): o maior entre o crítico (2), o golpe especial de hoje e o Golpe do Fim (4), nunca mais de 4; a regra de hoje, com os mesmos dados, é a medida do teto
    vh = max(2 if j['crit'] else 1, esp['dados'] if esp else 1); vh = max(vh, unica_luta.dados(a)) if ux else vh; vz = vh      # (a parte 10) o golpe pelas costas
    if j['crit'] and (w.get('efeitos') or {}).get('golpe_do_fim'): vz = min(max(vz, TE.GOLPE_DO_FIM['dados']), max(TE.DADOS_MAX, vh))
    if hb: vz = max(vz, min(max(TE.DADOS_MAX, vh), habilidade.dados_vezes(S, a, a.get('_hg'))))      # (fase 2) o FECHO FUNDO: o maior com o crítico e o Golpe do Fim, nunca mais de 4
    nd, fd = map(int, w['dado'].split('d')); rolos = [D.d(fd) for _ in range(nd * vz)]
    soma_x = (habilidade.dado_extra(S, a, e, w, j, a['_hg']) if hb else 0) + (unica_luta.soma(a, e) if ux else 0)     # (fase 2) O DADO SOMADO (o trunfo no dano, o Rito de Veia): uma vez, sem dobrar no crítico
    hoje = int(sum(rolos[:nd * vh]) * T.K_DANO * w['mult'] / prot * w['fmult'])
    mult = _pilha(S, a, e, w, extra) * (1 - TPC.LENDAS['lenda_rei']['corte'] if rei_df else 1); teto_txt = ''      # (fase 5a) ninguém passa: o dono apara o golpe desviado
    if mult != 1 or vz != vh or prot_novo != prot or soma_x:          # (fase 1b) A PILHA, para baixo uma vez; e O TETO DA PILHA: nunca mais que 7 vezes o golpe de hoje, com os mesmos dados
        dano = int((sum(rolos) + soma_x) * T.K_DANO * w['mult'] / prot_novo * w['fmult'] * mult); bruto = dano
        if dano > TE.TETO_PILHA * hoje: dano = TE.TETO_PILHA * hoje; teto_txt = ' (o teto da pilha segura o golpe)'
    else: dano = bruto = hoje
    if S.get('mede') is not None: S['mede'].append(dict(novo=bruto, final=dano, hoje=hoje, vezes=vz, crit=j['crit'], faixa=faixa_critico(w), couraca=TE.curva(efeito(S, e, 'couraca') or 0), mult=mult))
    if S.get('magia') and (e.get('tracos') or (e.get('est') or {}).get('casca') or (a.get('est') or {}).get('acesa')): dano = magia.dano_aco(S, a, e, w, dano)              # o osso (corte e ponta pela metade) e o imaterial (a arma comum, uma categoria abaixo)
    if e.get('dons'):
        if w.get('golpe') == 'sopro' and _fdom(e, 'lambido_fogo') and str(a.get('bicho') or '').startswith('dragão'): dano = int(dano * TD.LAMBIDO)          # (fase 3) o LAMBIDO DO FOGO: o FOGO tira dele um terço a menos (o conserto: o sopro do dragão; o bafo do verme e da serpe, não)
        if _raro(e) == 'couro_bigorna' and vestida and 0 < dano < e['pvmax'] * T.FERIDA <= dano * TD.COURO: e['raro_fez'] = True      # o golpe que, sem o couro, abria ferida
    if w.get('golpe') == 'sopro' and e.get('males') and str(a.get('bicho') or '').startswith('dragão'): import unica_oficio; dano = unica_oficio.morde(e, 'fogo', dano)      # (a bancada inteira) a pele de cinza segura o sopro do dragão
    if S.get('unicas'): dano = unica_luta.dano(S, a, e, w, dano, j, hoje)      # (a parte 10) o que a única tira do golpe levado
    if S.get('da_gente'): import unica_gente; dano = unica_gente.golpe(S, a, e, w, dano)      # (a parte 10) o que se levou pronto à luta: o giz de pedra
    if S.get('var'): dano = max(0, int(G.passa('luta.dano', dano, S, a, e, w)))      # (variedade)
    # o aço gasta o aço
    if dano == 0: _gasta(S, a, w, 1)
    if vestida and (w['cat'] > pc['cat'] or j['crit']): _gasta_armadura(S, e, pc['nome'], pc['item'], 2 if w['cat'] >= pc['cat'] + 2 else 1)
    esc = e['escudo']
    if j['crit'] and esc and inteiro(S, esc['item']) and arma_de(S, e)['maos'] == 1: _gasta_armadura(S, e, esc['nome'], esc['item'], 1)
    pv0 = e['pv']; e['pv'] -= dano; e['agressor'] = a['nome']; exp = e['exposto'] >= S['r']
    if dano > 0: _feriu(a, e)                                                                    # (fase 3) feriram
    if dano > 0 and S.get('mundo'): __import__('desafeto').tirou(S, a, e, dano, w)               # (a equipe, duelo) a conta do que tirou PV de quem (o medo e a lição de quem escapa)
    diz(S, f"{cab}: {_n(j['total'])} contra {_n(df)}{ponta}{', CRÍTICO' + (' (a couraça não abre)' if tem(e, 'couraça') else '') if j['crit'] else ''}, {_parte(e, parte)}: {dano} ({max(e['pv'], 0)}/{e['pvmax']})" + (' · ' + ((S.get('gv') or {}).get('seco') or 'o aço não passa') if dano == 0 else '') + (' · exposto' if exp and dano else '') + teto_txt)
    q = _devolve(S, a, e, w, dano, pv0) if not tiro and not w.get('area') and a['estado'] == 'pe' else 0      # (fase 1b) o Devolve: o % do dano levado (decisão 2), só em quem golpeia de perto
    if q > 0:
        a['pv'] -= q; diz(S, f"    a armadura de {e['nome']} devolve {q} em {a['nome']} ({max(a['pv'], 0)}/{a['pvmax']})"); S['dano_r'] += q / a['pvmax']; _feriu(e, a)
        if a['pv'] <= 0: _cai(S, a, 0)
    if S.get('magia') and tem(e, 'ardente'): magia.fogo_de_volta(S, a, e, w)                     # quem golpeia de perto o corpo que arde leva o fogo de volta
    if dano <= 0:
        if hb: habilidade.acertou(S, a, e, w, j, 0, pv0, pc, vestida, extra or livre)
        if S.get('unicas'): unica_luta.acertou(S, a, e, w, j, 0, parte, livre)
        if S.get('var'): G.avisa('luta.golpeou', S, a, e, w, 0, parte)      # (variedade)
        return dict(e=e, acertou=True, dano=0, caiu=False)
    S['dano_r'] += dano / e['pvmax']
    if e.get('funda') is None or e['funda'] < w['cat']: e['funda'] = w['cat']                   # A FERIDA FUNDA: a maior categoria que tirou PV desde o PV cheio (a cura segue a lei ao contrário)
    terrivel = dano >= e['pvmax'] * T.FERIDA_GRAVE; abertas = len(e['feridas'])
    if any(((x or {}).get('efeitos') or {}).get('desforra') for x in (e.get('arma'), e.get('arma2'))): e['desforra'][a['nome']] = e['turnos_n'] + 1     # (fase 1b) a Desforra de quem foi ferido
    if e['pv'] <= 0: _cai(S, e, dano, manso=bool((w.get('efeitos') or {}).get('fio_manso')) and pv0 < e['pvmax'] * TE.FIO_MANSO or bool(ux) and unica_luta.manso(a) or bool(S.get('var')) and (_manso(S, e, w) or _armas().manso(S, e, w)))      # (variedade) _manso, armas: a peça que não mata
    elif dano >= e['pvmax'] * T.FERIDA or (j['crit'] and dano >= e['pvmax'] * T.FERIDA_MIN): _ferida(S, e, parte, terrivel, w, dano)
    _depois_1b(S, a, e, w, dano, pv0, pc, vestida, extra or livre)
    if w.get('un'): import unica_oficio; unica_oficio.golpe_feriu(S, a, e, w, dano, len(e['feridas']) > abertas)
    if S.get('lenda') and a.get('lenda'): _lenda_feriu(S, a, e, w, dano, pc, vestida, extra or livre)      # (fase 5a) o frio que prende, o fogo que pula, o silêncio
    if hb: habilidade.acertou(S, a, e, w, j, dano, pv0, pc, vestida, extra or livre)      # (fase 2) a batida e o fecho, o abrir, a Sanha, o trunfo de efeito, a declarada
    if hb and habilidade.tecnica_dano(a): _peso_mao(S, a)                                  # (fase 3) a técnica de dano que acertou: o PESO DA MÃO (e a conta do dom desperto)
    if w['efeitos'].get('derruba') and 'derruba' not in a['usou'] and _derruba(S, a, e):
        a['usou'].append('derruba'); e['chao'] = True; e['calejo_f']['pernas'] += 1; diz(S, f"    {e['nome']} vai ao chão")      # (fase 1b) o derruba de hoje entra no calejo de pernas
    if a.get('bicho') or e.get('bicho'): _depois_do_golpe(S, a, e, w, dano, esp, len(e['feridas']) > abertas)
    if terrivel:
        for o in de_pe(S, e['lado']):
            if o is not e and dist(o, e) <= 2: _moral(S, o, 'golpe_terrivel')
    if e['estado'] == 'pe' and e['pv'] < e['pvmax'] * 0.25: _moral(S, e, 'ferido_grave')
    if S.get('magia'): magia.feriu(S, a, e, w, dano, len(e['feridas']) > abertas)                # a dose da lâmina, o dreno, a maldição, a concentração de quem canaliza, a fase do chefe
    if S.get('lenda') and _ld(e, 'mare'): _volta_mare(S, a, e, w, livre)                          # (fase 5a) a volta da maré
    if S.get('unicas'): unica_luta.acertou(S, a, e, w, j, dano, parte, livre)      # (a parte 10) 'acertei' e 'levei_golpe'
    if S.get('da_gente'): unica_gente.feriu(S, a, e, w, dano)      # (a parte 10) o giz de brasa, a faixa, quem dormia
    if S.get('var'): G.avisa('luta.golpeou', S, a, e, w, dano, parte)      # (variedade)
    return dict(e=e, acertou=True, dano=dano, caiu=e['estado'] in ('caido', 'morto'))


def _jogada_certa(bonus):
    """(fase 3) o dado de quem tem a JURA DA MÃO CERTA: 2d20 que nunca explodem nem dão crítico (dois 1 seguem errando feio)"""
    a, b = D.d(20), D.d(20)
    return dict(total=a + b + bonus, falha=(a, b) == (1, 1), crit=False)


def _dons_golpe(S, a, e, w, livre, tiro):
    """(fase 3) o que os dons mexem no acerto deste golpe fora do teto dos fixos: o PÉ QUE CRESCE (o golpe livre do recuo contra ele, −4 do 3º degrau; vale o maior com o Pé de Lebre:
    P5), o fardo do Olho de Gato (no calor, −1 no tiro), o olho que mede o vento (a chuva e o vento tiram 1 a menos no tiro)"""
    v = 0
    if livre == 'no recuo' and _raro(e) == 'pe_ligeiro':
        lv = TD.pe_degrau(_dons(e).get('raro_n', 0))[2]
        hl = habilidade.n(e, 'pe_lebre', 'livre') if S.get('hab') and (e.get('hab') or {}).get('pe_lebre', -1) >= 0 else 0      # o Pé de Lebre já entrou (o golpe_antes da habilidade)
        if lv < hl: v += lv - hl
        if lv: e['raro_fez'] = True
    if tiro and _raro(a) == 'olho_gato' and 'calor' in S['tempo']: v -= 1
    if tiro and _vicio(a, 'olho_vento'): v += sum(1 for k in S['tempo'] if k in ('chuva', 'vento') and T.TEMPO[k].get('tiro', 0) < 0)
    return v


def _raro_decidiu(S, a, j, df):
    """(fase 3) o golpe que só passou pelo dom raro escondido (o Sangue Quente, o Olho de Gato): ele se mostra (a luta que volta ao estado o marca)"""
    if j['crit'] or j['total'] < df: return
    k = _raro(a)
    if k == 'sangue_quente' and a['pv'] < a['pvmax'] * 0.5 and not a.get('sq_apagou') and j['total'] - TD.SANGUE_QUENTE < df: a['raro_fez'] = True
    if k == 'olho_gato' and a.get('_og') and j['total'] - a['_og'] < df: a['raro_fez'] = True
    a.pop('_og', None)


def _peso_mao(S, a):
    """(fase 3) a técnica de dano acertou e feriu: O PESO DA MÃO põe 1 peso (até 3; o primeiro o mostra); quem não tem dom raro soma na conta do Peso desperto"""
    a['tecnicas'] = a.get('tecnicas', 0) + 1
    if _raro(a) == 'peso_mao': a['peso_t'] = a['turnos_n']           # (o conserto da fase 3) o turno em que a técnica acertou: o peso não cai no fim dele
    if _raro(a) == 'peso_mao' and a.get('peso', 0) < TD.PESO['max']:
        a['peso'] = a.get('peso', 0) + 1; a['raro_fez'] = True; _conta(S, 'peso')
        diz(S, f"    a mão de {a['nome']} pesa: {a['peso']} (+{round(100 * TD.PESO['por'] * a['peso'])}% em todo golpe)")


def _devolve(S, a, e, w, dano, pv0):
    """(fase 1b) O DEVOLVE: parte do DANO LEVADO volta em quem golpeia de perto. O dano levado é o que o alvo perdeu de PV: o golpe que passa do PV que ele tinha não leva mais que
    isso (como a Vampira, que cura do que tirou). Sem esse teto, o golpe enorme na cabeça sem elmo (o ×27 da regra de ouro) voltava inteiro em quem bateu e o derrubava: a
    armadura de baixo com Devolve desfazia o item que decide (o banco, B3: a arma duas acima vencia 78%, e a meta é 85%; com o teto, 99%)."""
    src = _fonte(S, e, 'devolve')
    return int(min(dano, max(pv0, 0)) * src['efeitos']['devolve']) if src else 0


def _aparadora(S, e, gp):
    """a peça que aparou (o escudo ou a arma de e) tem a Aparadora? Quem teve o golpe aparado perde 1 de fôlego"""
    if gp is e.get('escudo'): return bool(next((src['efeitos'].get('aparadora') for src in e['fontes'] if src['item'] == gp['item']), False))
    return bool((gp.get('efeitos') or {}).get('aparadora'))


def _depois_1b(S, a, e, w, dano, pv0, pc, vestida, extra):
    """(fase 1b) o golpe tirou PV: a Vampira cura quem bate (no teto da cura do dia); a Sangria e a Brasa abrem filetes; o Aturdir e o Atar enchem a barra da família; o Expõe,
    a Escancara e o Amolece põem o estado; o Medo da peça conta como fonte de medo da rodada (testa no fim dela, junto das outras). Nada disto rola dado."""
    ef = w.get('efeitos') or {}
    if w.get('banho'): import bancada; bancada.oleo_feriu(S, a, e, w, dano)      # (a bancada inteira) o óleo na arma
    if not ef: return
    vp = ef.get('vampira')
    if vp and a['estado'] == 'pe' and a['pv'] < a['pvmax']:
        teto = max(0, int(a['pvmax'] * T.CURA_TETO) - a.get('curado', 0)); g = min(a['pvmax'] - a['pv'], teto, int(min(dano, max(pv0, 0)) * vp)); g = _cura(S, a, g, a, 'peça', 'vampira', teto)      # (variedade)
        if g > 0: a['pv'] += g; a['curado'] = a.get('curado', 0) + g; S['dano_r'] -= g / a['pvmax']; diz(S, f"    a Vampira de {a['nome']} bebe do golpe (+{g}: {a['pv']}/{a['pvmax']})"); _conta(S, 'vampira', g)
    if e['estado'] != 'pe': return
    sg = ef.get('sangria')
    if sg and sg != 'ferida' and not tem(e, 'sem vida'): _filete(S, e, max(1, int(dano * sg[0])), sg[1], f"sangria:{a['nome']}", soma=sg[2], sem_atar=sg[3])
    if ef.get('brasa'): _filete(S, e, max(1, int(dano * TE.BRASA[0] * (TD.LAMBIDO if _fdom(e, 'lambido_fogo') else 1))), TE.BRASA[1] - (unica_luta.menos_mal(S, e) if e.get('unicas') else 0), 'fogo', soma=True)
    if ef.get('aturdir'): _carga(S, e, w, 'cabeca', ef['aturdir'], pc, vestida, extra)
    if ef.get('atar') and S.get('magia') and (e.get('mana_max') or 0) > 0: _carga(S, e, w, 'mana', TE.ATAR_CARGA, pc, vestida, extra)      # (o Atar só ata quem tem Mana a atar)
    if e['estado'] != 'pe': return
    if ef.get('escancara'): _prazo(S, e, 'exposto', TE.ESCANCARA_RODADAS)
    elif ef.get('expoe'): _prazo(S, e, 'exposto', TE.EXPOE_RODADAS)
    elif a.get('classe') and classe.luta_expoe(S, a): _prazo(S, e, 'exposto', TE.EXPOE_RODADAS); diz(S, f"    o golpe de rito de {a['nome']} deixa {e['nome']} exposto (2 de Mana)")
    if ef.get('amolece'): _prazo(S, e, 'amolecido', TE.AMOLECE_RODADAS)
    if ef.get('medo'): e['medo_fontes'][f"medo:{a['nome']}"] = max(e['medo_fontes'].get(f"medo:{a['nome']}", 0), ef['medo'])


def _conta(S, k, v=1): c = S.setdefault('conta', {}); c[k] = c.get(k, 0) + v           # os contadores que o banco lê (S['conta'], como na magia)


def _prazo(S, e, campo, dur):
    """P9: o estado tem potência fixa e prazo que soma, até 3 rodadas (contando a de agora); o campo guarda a rodada em que ele vence. APLICAR DE NOVO é de novo numa rodada
    nova: o segundo golpe que fere na mesma rodada não soma mais prazo (o mesmo estado, no mesmo alvo, soma uma vez por rodada). Somando a cada golpe, quem bate 3 ou 4 vezes
    por turno deixava o alvo exposto o tempo todo: o Expõe (normal: até 10) dava +12,0; somando uma vez por rodada, +7,6, o medido do contrato (+7,1; a Escancara, +17,2)"""
    r = S['r']; pr = e.setdefault('prazo_r', {})
    if pr.get(campo) == r: return
    if campo == 'exposto' and e.get('classe') and classe.aguenta(S, e, 'exposto', 'exposto'): pr[campo] = r; return
    pr[campo] = r; x = e[campo]; e[campo] = min(r + TE.PRAZO_MAX - 1, (x if x >= r else r - 1) + dur)
    _conta(S, campo)


def _filete(S, e, q, rodadas, fonte, soma=True, sem_atar=False):
    """um FILETE de sangue (ou de fogo): cada fonte é um filete, com o seu tanto por rodada e o seu prazo; até 3 contando o da ferida (o quarto toma o lugar do mais fraco).
    A Sangria da Incomum e da Rara não soma: o filete dela se renova (o maior tanto e o maior prazo); da Épica para cima, e o fogo, somam."""
    if _jura(e) == 'corpo_pedra' or rodadas <= 0: return      # (fase 3) a Jura do Corpo de Pedra: não sangra
    if e.get('classe') and classe.aguenta(S, e, 'fogo' if fonte == 'fogo' else 'sangue', 'o fogo' if fonte == 'fogo' else 'o sangrar'): return
    if fonte == 'fogo' and e.get('males'): import unica_oficio; q = unica_oficio.morde(e, 'fogo', q)      # (a parte 10) o couro que aprendeu o fogo
    if not soma:
        velho = next((x for x in e['filetes'] if x[2] == fonte), None)
        if velho: velho[0] = max(velho[0], q); velho[1] = max(velho[1], rodadas); return
    e['filetes'].append([q, rodadas, fonte, bool(sem_atar)])
    while len(e['filetes']) > 1 and len(e['filetes']) + (1 if e['sangra'] else 0) > TE.FILETES_MAX:
        e['filetes'].remove(min(e['filetes'][:-1], key=lambda x: (x[0], x[1])))
    _conta(S, 'filetes')


def _chefe(f):
    """chefe e bicho grande começam com +4 na resistência à carga (3.4; 3.5, freio 4): o bicho chefe da tabela, o grande e o enorme, o chefe com fases; e, entre a gente, o CHEFE
    é o de moral firme (3.6: "contra moral firme (o chefe)") ou o das fases. O líder de um bando não é chefe por ser líder. (O +4 de saída vale só na resistência à carga, e não
    como calejo na Firmeza: o chefe com +4 na Firmeza contra o prender e o nó mudaria a luta de magia de hoje, que a fase 1b não toca: 3.7.7.)"""
    if f.get('bicho'):
        esp = TB.ESPECIES.get(f['bicho']) or {}
        return bool(esp.get('chefe')) or f.get('tamanho') in ('grande', 'enorme') or bool(f.get('fases'))
    return f.get('moral') == 'firme' or bool(f.get('fases'))


def resistencia(S, e, fam):
    """3.4: RESISTÊNCIA = 6 + bônus de Vigor ÷ 2 + 4 por calejo da família (o de arma e o que o feitiço de controle deu) + 4 no chefe e no bicho grande + a Robusta (até +16);
    (fase 3) o pé plantado (o vício do peso): +2 contra ir ao chão, na resistência de pernas"""
    pp = TD.PE_PLANTADO if fam == 'pernas' and _vicio(e, 'pe_plantado') else 0
    return TE.resistencia((e.get('atributos') or {}).get('Vigor', 50), e['calejo_f'][fam] + e['calejo_m'][fam], _chefe(e), min(TE.RESIST_TETO, _fixo(S, e, 'resistencia', fam) + pp))


def _pode_perder(f):
    """ninguém perde mais de 1 turno em cada 3 seguidos (3.5, freio 5): nem um perdido nos dois últimos turnos, nem um já para perder"""
    return not f['perde_turno'] and not any(f['perdidos'][-(TE.JANELA_TURNOS - 1):])


def _carga(S, e, w, fam, q, pc, vestida, extra):
    """3.4: o golpe que tira PV soma a carga do efeito na barra da família, no alvo (contra armadura de categoria maior que a arma, pela metade; na parte nua, em dobro; o golpe
    extra, metade, no mínimo 1). A barra cheia (a resistência): o estado pega, a barra zera, e o alvo ganha um calejo daquela família. Na cabeça firme não soma carga de cabeça."""
    if e['estado'] != 'pe' or not q: return
    mc = S.get('mede_carga') if fam == 'cabeca' else None
    if mc is not None: mc.setdefault(e['nome'], [[0, 0]])[-1][0] += 1      # (o banco, EF6) os golpes que tiram PV até cada atordoar: todos...
    if fam == 'cabeca' and (e['firme_cabeca'] > 0 or e['perde_turno']): return
    if vestida and pc['cat'] > w['cat']: q //= 2
    elif not vestida: q *= 2
    if extra: q = max(1, q // 2)
    if q <= 0: return
    if mc is not None: mc[e['nome']][-1][1] += 1                          # ... e só os que enchem a barra (os da cabeça firme não enchem: o calejo sozinho)
    res = resistencia(S, e, fam); antes = e['barra'][fam]
    if fam == 'cabeca' and not _pode_perder(e):           # ninguém perde mais de 1 turno em cada 3: o estado não pega agora; a barra fica cheia (sem calejo: ele vem quando o estado pega)
        e['barra'][fam] = min(antes + q, res)
        if e['barra'][fam] >= res > antes: diz(S, f"    a carga de cabeça de {e['nome']} está cheia, mas ninguém perde mais de 1 turno em cada 3: atordoa no próximo golpe que puder")
        return
    e['barra'][fam] = antes + q
    if e['barra'][fam] < res: return
    e['barra'][fam] = 0; e['calejo_f'][fam] += 1; _conta(S, 'carga_' + fam)
    if e.get('unicas') and unica_luta.carga(S, e, fam): return      # (a parte 10) a Vigília de Brasa, a Firmeza do Mestre
    if fam == 'cabeca':
        e['perde_turno'] = True; e['aberto'] = S['r'] + 1; _conta(S, 'atordoa')
        if mc is not None: mc[e['nome']].append([0, 0])
        diz(S, f"    {e['nome']} fica ATORDOADO: perde o próximo turno e fica aberto (−4 na Defesa) até o fim da rodada seguinte")
        _para(S, e, f"{e['nome']} ficou atordoado (perde o próximo turno)", so_controlado=True)
    elif fam == 'pernas':                                   # (fase 2) a carga de pernas cheia (a Rasteira, o trunfo de rasteira): ao chão
        if not e['chao'] and not efeito(S, e, 'firme') and not (S.get('unicas') and unica_luta.fixa(S, e)) and not (S.get('hab') and habilidade.firme(S, e)) and not (S.get('magia') and tem(e, 'imaterial')):
            e['chao'] = True; diz(S, f"    {e['nome']} vai ao chão (a carga de pernas)"); _para(S, e, f"{e['nome']} foi ao chão", so_controlado=True)
    elif fam == 'mana':
        st = e.setdefault('est', {}); st['no'] = max(st.get('no') or 0, TE.ATADO_TURNOS)
        diz(S, f"    {e['nome']} fica ATADO: a Mana não volta e cada feitiço custa 1 a mais, por {TE.ATADO_TURNOS} turnos")


def _extras(S, a, w, r):
    """(fase 1b) os golpes EXTRAS que o golpe que acertou puxa (P8: nenhum puxa outro, e põem metade da carga): o SEGUNDO GOLPE (vezes por luta, no mesmo alvo), a VARREDURA
    (um outro inimigo colado, metade do dano) ou a TEMPESTADE (o dano inteiro), e a CEIFADORA (quem derrubou golpeia outro que alcança). De graça: sem ação nem fôlego."""
    ef = w.get('efeitos') or {}; e = r['e']
    if not ef: return
    sg = ef.get('segundo_golpe')
    if sg and a['fx_usos'].get('segundo_golpe', 0) < sg and e['estado'] == 'pe' and a['estado'] == 'pe' and not S['fim'] and dist(a, e) <= max(1, w['alcance']):
        a['fx_usos']['segundo_golpe'] = a['fx_usos'].get('segundo_golpe', 0) + 1; _conta(S, 'segundo_golpe')
        golpe(S, a, e, w, livre='o segundo golpe', extra=True)
    vt = 'tempestade' if ef.get('tempestade') else 'varredura' if ef.get('varredura') else None
    if vt and not w['distancia'] and a['estado'] == 'pe' and not S['fim']:
        outros = [o for o in inimigos(S, a) if o is not e and dist(a, o) <= 1]
        if outros:
            o = min(outros, key=lambda x: (x['pv'] / x['pvmax'], x['nome'])); _conta(S, vt)
            golpe(S, a, o, w, livre='a tempestade' if vt == 'tempestade' else 'a varredura', extra=True if vt == 'tempestade' else 'meio')
    if ef.get('ceifadora') and r['caiu'] and a['estado'] == 'pe' and not S['fim']:
        al = [x[0] for x in alvos(S, a, w, cerco=False)]
        if al:
            o = min(al, key=lambda x: (x['pv'] / x['pvmax'], x['nome'])); _conta(S, 'ceifadora')
            golpe(S, a, o, w, livre='a ceifadora', extra=True)


def _golpe_especial(S, a, w, livre, e=None):
    """o BOTE (o primeiro golpe do bicho na luta) e a INVESTIDA (o golpe depois de correr): acertam mais, rolam os dados mais vezes e derrubam.
    E O GOLPE PELAS COSTAS (etapa 4b, E1 a): quem tem a manha de Treinado ou mais, na primeira rodada, contra o lado surpreendido, dá o primeiro golpe de corpo a corpo
    com mais acerto e os dados rolados mais vezes (tabelas.COSTAS). Não derruba. (O conserto da fase 3: contra quem tem o SONO DE LEBRE, nunca surpreendido, não há golpe pelas costas.)"""
    if not a.get('bicho') and (a.get('manha') or 0) >= T.COSTAS['desde'] and not w['distancia'] and not livre and 'costas' not in a['usou'] and S['r'] == 1 and S.get('surpresa') and S['surpresa'] != a['lado']:
        if e is not None and _raro(e) == 'sono_lebre': e['raro_fez'] = True; return None      # o Sono de Lebre decidiu: não foi pego pelas costas
        a['usou'].append('costas'); return dict(nome='pelas costas', acerto=T.COSTAS['acerto'], dados=T.COSTAS['dados'])
    if not a.get('bicho') or w['distancia'] or livre: return None
    if tem(a, 'bote') and 'bote' not in a['usou']:
        a['usou'].append('bote'); return dict(nome='bote', acerto=TB.BOTE['acerto'], dados=TB.BOTE['dados'])
    if tem(a, 'investida') and a['andou_t'] >= TB.INVESTIDA['casas']: return dict(nome='investida', acerto=TB.INVESTIDA['acerto'], dados=TB.INVESTIDA['dados'])
    return None


def _dos_bichos(S, a, e, w, esp):
    """o que os traços, o tamanho e a moral dos bichos mexem neste golpe: (no acerto de quem bate, na Defesa de quem apanha). Entre gente, (0, 0)."""
    bon = esp['acerto'] if esp else 0; df = 0
    if a.get('veneno'): bon += TB.VENENO['acerto']
    if _agarrado(S, a): bon += TB.AGARRADO['acerto']
    if _agarrado(S, e): df += TB.AGARRADO['defesa']
    if S['lugar'].get('largura'): bon += _apertado(S, a); df += _apertado(S, e)
    if a.get('encurralado'): bon += TB.ENCURRALADO
    if not w['distancia'] and w['alcance'] < 2 and _no_ar(S, e): bon += TB.VOA
    return bon, df


def _depois_do_golpe(S, a, e, w, dano, esp, abriu):
    """o golpe feriu, e um dos dois é bicho: o bote, a investida e a matilha derrubam, o veneno entra, o que agarra segura, e o bicho ferido testa a coragem"""
    if esp and esp['nome'] == 'pelas costas': esp = None             # o golpe pelas costas (etapa 4b) não derruba
    if not e['chao'] and _derruba(S, a, e) and (esp or (tem(a, 'matilha') and w.get('corpo') and sum(1 for n, _ in e['golpeado'] if n != a['nome'] and tem(por_nome(S, n), 'matilha')) >= TB.MATILHA)):
        e['chao'] = True; diz(S, f"    {e['nome']} vai ao chão" + ('' if esp else ' (a matilha derruba)'))
        if esp and esp['nome'] == 'bote' and _raro(e) == 'sono_lebre': e['raro_fez'] = True                  # (o conserto da fase 3) o Sono de Lebre: o bote não o pega de surpresa
        elif esp and esp['nome'] == 'bote': e['atordoado'] = max(e['atordoado'], TB.BOTE['atordoa'])           # pego de surpresa
    if w.get('corpo') and not w.get('area') and e['estado'] == 'pe':
        if tem(a, 'veneno') and not (S.get('magia') and tem(e, 'sem vida')) and _jura(e) != 'corpo_pedra' and not (e.get('classe') and classe.aguenta(S, e, 'veneno', 'o veneno')):      # (fase 3) a Jura do Corpo de Pedra: não se envenena
            q = max(1, int(dano * TB.VENENO['fracao'] * TP.VENENO)) if tem(e, 'resiste a veneno') else max(1, int(dano * TB.VENENO['fracao'])); q = __import__('unica_oficio').morde(e, 'veneno', q) if e.get('males') else q; ant = e['veneno'] or [0, 0]      # quem resiste a veneno (o povo): a metade
            e['veneno'] = [max(q, ant[0]), max(1, TB.VENENO['rodadas'] - (unica_luta.menos_mal(S, e) if e.get('unicas') else 0))]; diz(S, f"    o veneno entra em {e['nome']} ({e['veneno'][0]} por rodada)")
            if S.get('magia'): e['veneno_cat'] = max(e.get('veneno_cat', 0), w['cat'])        # a categoria do veneno (o antídoto tira até a dele)
        if tem(a, 'agarra') and a['estado'] == 'pe' and dist(a, e) <= 1 and e.get('ocupa', 1) <= a['ocupa'] and not any(o is not e and o['estado'] == 'pe' and _agarrado(S, o) is a for o in S['L']) \
                and not (S.get('magia') and tem(e, 'imaterial')) and not (S.get('var') and G.algum('luta.agarra', S, a, e)):      # (variedade)
            if e.get('agarrado') != a['nome']:
                e['agarrado'] = a['nome']; diz(S, f"    {a['nome']} AGARRA {e['nome']}"); _para(S, e, f"{a['nome']} agarrou {e['nome']}", so_controlado=True)
            if e['nome'] not in a['feriu_t']: a['feriu_t'].append(e['nome'])
    if abriu and e.get('bicho') and e['estado'] == 'pe': _moral(S, e, 'ferido')


def _gasta(S, a, w, n):
    it = S['itens'][w['item']]
    if w['efeitos'].get('nao_quebra') or it['dur'][0] <= 0: return
    if (w.get('un') or {}).get('fria'): n -= 1               # (a parte 10) a Forja Fria, na Plena: o aço dela não perde o fio num golpe só
    it['dur'][0] = max(0, it['dur'][0] - n)
    if it['dur'][0] == 0:
        diz(S, f"    ✖ {w['nome']} de {a['nome']} QUEBRA"); _para(S, a, f"{w['nome']} de {a['nome']} quebrou")
        w.update(acerto=w['acerto'] - T.BON[w['cat']] + T.QUEBRADA, mult=T.MULT[0] * (T.DUAS_MAOS if w['maos'] == 2 and not w['distancia'] else 1), cat=0, efeitos={}, aparo=0, nome=w['nome'] + ' (quebrou)')


def _gasta_armadura(S, e, nome, chave, n):
    it = S['itens'][chave]
    if it['dur'][0] <= 0 or any(src['item'] == chave and src['efeitos'].get('nao_quebra') for src in e['fontes']): return
    it['dur'][0] = max(0, it['dur'][0] - n)
    if it['dur'][0] == 0:
        diz(S, f"    ✖ {nome} de {e['nome']} se desfaz"); _para(S, e, f"{nome} de {e['nome']} quebrou")
        if e.get('robusta_fol'):                             # (fase 1b) a Robusta que se desfaz leva o fôlego máximo a mais que dava (fica o da outra fonte, se houver)
            rb = efeito(S, e, 'robusta'); novo = rb[1] if rb else 0
            if novo < e['robusta_fol']: e['folmax'] -= e['robusta_fol'] - novo; e['robusta_fol'] = novo; e['fol'] = min(e['fol'], e['folmax'])


def _ferida(S, e, parte, grave, w, dano):
    if grave and e.get('unicas') and unica_luta.grave(S, e, parte): grave = False      # (a parte 10) a Pele de Brasa, o Bolso Falso: a grave que vira leve
    if grave and e.get('dons'): grave = _grave_leve(S, e)                                       # (fase 3) o Osso Duro, o sinal das feridas: a grave que vira leve
    if grave and e.get('classe'): grave = classe.grave_leve(S, e)                               # (fase 4) a Pele de Brasa
    pedra = _jura(e) == 'corpo_pedra'                                                           # (fase 3) a Jura do Corpo de Pedra: não sangra; a perna não o derruba; o tronco não tira fôlego
    sangria5 = bool(w['efeitos'].get('sangra')) or w['efeitos'].get('sangria') == 'ferida'      # o `sangra` de antes, e a Sangria Comum (fase 1b): a ferida sangra 5 rodadas
    if e.get('unicas') and not grave and unica_luta.fecha(S, e, parte): return
    if e.get('unicas'): unica_luta.ferida(S, e, parte)
    e['feridas'].append([parte, grave]); g = 1 if grave else 0; txt = f"    FERIDA{' GRAVE' if grave else ''} em {e['nome']}, {_parte(e, parte)}: "; sangra = grave or sangria5 or bool(w.get('queima'))
    if parte == 'cabeça':
        perde = T.FERIDAS['cabeça'][g]
        if grave and S.get('carga_cabeca'):                 # (fase 1b) numa luta com carga de cabeça, a grave conta como turno perdido (dá a cabeça firme); na cabeça firme, tira só 1 ação, como a leve
            if e['firme_cabeca'] > 0 or not _pode_perder(e): perde = T.FERIDAS['cabeça'][0]
            else: e['turno_cabeca'] = True
        if S.get('hab') and not grave and habilidade.sanha_cabeca(e): perde = 0; txt += 'a Sanha segura a cabeça (não atordoa)'
        e['atordoado'] = max(e['atordoado'], perde)
        if perde: txt += f"a cabeça roda (perde {_acoes(e['atordoado'])})"
    elif parte == 'braços':
        txt += f"{T.FERIDAS['braços'][g]:+d} no acerto".replace('-', '−')
        if grave and not e['sem_arma'] and not e.get('bicho'): e['sem_arma'] = True; txt += ' e larga a arma'
    elif parte == 'tronco':
        if pedra: sangra = True; txt += 'o Corpo de Pedra segura o fôlego'
        else: e['fol'] = max(0, e['fol'] - T.FERIDAS['tronco'][g]); sangra = True; txt += 'perde o fôlego'
    else:
        firme = bool(efeito(S, e, 'firme')) or bool(S.get('magia') and tem(e, 'imaterial')) or bool(S.get('hab') and habilidade.firme(S, e)) or bool(S.get('unicas') and unica_luta.fixa(S, e)) or pedra      # (o imaterial não tem pernas que cedam; a bigorna do Adepto; o Corpo de Pedra)
        if not firme: e['chao'] = True
        e['preso'] = e['preso'] or grave                    # a perna presa: a pessoa ainda se levanta, mas não sai mais do lugar
        txt += ('a perna cede, mas a peça firme segura de pé' if firme else 'vai ao chão') + ('; com a perna presa, não sai mais do lugar (levantar-se, pode)' if grave else '')
    if sangra and S.get('magia') and tem(e, 'sem vida'): sangra = False; txt += ' (não sangra: não tem vida)'
    if sangra and pedra and not w.get('queima'): sangra = False; txt += ' (não sangra: o Corpo de Pedra)'
    if sangra and e.get('classe') and classe.aguenta(S, e, 'fogo' if w.get('queima') else 'sangue', 'o fogo' if w.get('queima') else 'o sangrar'): sangra = False
    if sangra:
        n = T.SANGRA_RODADAS[1 if grave or sangria5 or w.get('queima') else 0]; q = max(1, int(dano * T.SANGRA)); ant = e['sangra'] or [0, 0]
        if w.get('queima') and w.get('corpo') and e.get('males'): import unica_oficio; q = unica_oficio.morde(e, 'fogo', q)      # (a bancada inteira) a ferida que o corpo ardente abre queima menos (a do feitiço de fogo já veio menor)
        ag = por_nome(S, e.get('agressor') or '')
        if ag is not None and _vicio(ag, 'corte_limpo') and not w.get('queima'): n += 1      # (fase 3) o corte limpo (o vício do fio): a ferida que ele abre sangra 1 rodada a mais
        e['sangra'] = [max(q, ant[0]), max(n, ant[1])]; txt += f' · {"queima" if w.get("queima") else "sangra"} {e["sangra"][0]} por {e["sangra"][1]} rodadas'
        while len(e['filetes']) + 1 > TE.FILETES_MAX: e['filetes'].remove(min(e['filetes'], key=lambda x: (x[0], x[1])))      # (fase 1b) até 3 filetes, contando o da ferida: o quarto toma o lugar do mais fraco
        if w.get('queima'): e['queimando'] = True              # (o fim da rodada diz "queima", não "sangra")
    diz(S, txt); _para(S, e, f"{e['nome']} levou uma ferida ({_parte(e, parte)}{', grave' if grave else ''})", so_controlado=True)


def _grave_leve(S, e):
    """(fase 3) a ferida grave que vira leve: o OSSO DURO (a primeira de cada dia) e o sinal O COURO MAIS CORTADO (a primeira de cada luta). Devolve se ela segue grave"""
    if _raro(e) == 'osso_duro' and not e.get('osso_usou') and not _dons(e).get('osso_dia'):
        e['osso_usou'] = True; e['raro_fez'] = True; diz(S, f"    o osso de {e['nome']} aguenta: a ferida grave vira leve (o Osso Duro, uma por dia)"); return False
    if _dons(e).get('sinal') == 'feridas' and not e.get('sinal_usou'):
        e['sinal_usou'] = True; diz(S, f"    {e['nome']} já viu ferida pior: a grave vira leve (o Couro Mais Cortado, uma por luta)"); return False
    return True


def _salva(S, e):
    """(fase 1b) O IMORTAL: uma vez por dia, o dono fica com 1 PV em vez de cair (e não morre do golpe). O salvamento de 1 PV é um só por dia, venha de onde vier (P5): a ficha
    já o tira quando foi gasto hoje (estado.lutador: salvo_dia), e o uso gasto volta ao estado num evento (ato.luta_fecha: ['item', id, 'efeito', 'gasta', 'imortal'])."""
    if e['estado'] != 'pe' or e['fx_usos'].get('imortal'): return False
    src = _fonte(S, e, 'imortal')
    if not src: return _ferro(S, e)
    e['fx_usos']['imortal'] = 1; e['pv'] = 1; it = S['itens'][src['item']]; _conta(S, 'imortal')
    if it.get('id'): e['efeitos_gastos'].append([it['id'], 'imortal'])
    diz(S, f"    ✦ {e['nome']} não cai: o Imortal de {it['nome']} o segura de pé, com 1 PV (uma vez por dia)")
    _para(S, e, f"o Imortal segurou {e['nome']} de pé (1 PV; uma vez por dia)")
    return True


def _ferro(S, e):
    """(fase 3) O QUE O FERRO NÃO MATOU (o dom de feito): o golpe que o derrubaria o deixa com 1 PV, uma vez por dia (o salvamento de 1 PV é um só, venha de onde vier: P5)"""
    if not _fdom(e, 'ferro_nao_matou') or e.get('ferro_usou') or _dons(e).get('salvo_dia'): return False
    e['ferro_usou'] = 1; e['fx_usos']['imortal'] = 1; e['pv'] = 1; _conta(S, 'ferro_nao_matou')
    diz(S, f"    ✦ {e['nome']} não cai: o ferro não o matou (1 PV; uma vez por dia)"); _para(S, e, f"o ferro não matou {e['nome']} (1 PV; uma vez por dia)")
    return True


def _cura(S, e, g, de, tipo, k=None, teto=None):      # (variedade)
    """(variedade) O PONTO luta.cura, num lugar só: `g` é o PV que ia entrar em e, já dentro dos tetos (o PV máximo, e o do dia onde ele conta: `teto`); devolve o que entra. O que um módulo põe a mais não passa deles.
    `de`: quem cura (o próprio, quando é a peça ou o corpo dele; None na seiva, que não guarda quem a deu). tipo: 'magia' (k: o feitiço), 'poção' ('cura'), 'peça' ('vampira', 'regenera'), 'corpo' ('regenera',
    'dreno'), 'mão' (a técnica: 'estanca', 'sopro_volta'), 'única' (k: a chave dela, ou None)"""
    if g <= 0 or not S.get('var'): return g      # (variedade)
    n = max(0, int(G.passa('luta.cura', g, S, e, de, tipo, k)))      # (variedade)
    return n if n <= g else max(g, min(n, e['pvmax'] - max(0, e['pv']), e['pvmax'] if teto is None else teto))      # (variedade)


def _manso(S, e, w):      # (variedade)
    """(variedade) a peça que não mata (oficina_viva.manso, quando o módulo existir): o golpe que mataria deixa caído e vivo"""
    G.carrega(); m = sys.modules.get('oficina_viva'); return bool(m and hasattr(m, 'manso') and m.manso(S, e, w))      # (variedade)


def _cai(S, e, dano, manso=False):
    if S.get('duelo') and _duelo().cai(S, e): return G.avisa('luta.caiu', S, e) if S.get('var') else None      # (variedade)          # (a equipe, duelo) num duelo ninguém morre: quem cai fica caído, firme, e o duelo acaba
    if S.get('lenda') and _ld(e, 'juramento') and _voto(S, e): return      # (fase 5a) o voto que segura (não gasta o salvamento do dia)
    if S.get('unicas') and unica_luta.vai_cair(S, e, dano): return      # (a parte 10) 'eu_cai': a única que o segura
    if S.get('var') and G.algum('luta.cai', S, e, dano): e['pv'] = max(1, e['pv']); return      # (variedade)
    if _salva(S, e): return
    if e.get('vidros'): _parte_vidro(S, e)                    # (fase 5a) A PEÇA DE VIDRO: o dono caiu, a peça se parte
    desfaz = bool(S.get('magia') and tem(e, 'sem vida'))     # quem não tem vida não fica caído: a zero de PV se desfaz
    macico = (dano > e['pvmax'] * 0.5 and not manso) or desfaz          # (fase 1b) o Fio Manso: o golpe que mataria quem já estava abaixo de 1/4 do PV o deixa caído, vivo
    if macico and not desfaz and S.get('var') and _rea('vive', S, e): macico = False      # (variedade) o que não deixa ninguém morrer do golpe
    if not desfaz and S.get('var') and __import__('elementos_var').nao_mata(S, e): macico = False; e['morte'][0] = 3      # (variedade) o companheiro virado derruba, e não mata
    if macico and not desfaz and S.get('var') and S.get('ramo_manso') == e['nome']: macico = False; e['morte'][0] = 3      # (variedade) o golpe de quem é de Todo Leito derruba, e não mata
    e['estado'] = 'morto' if macico else 'caido'; e['pv'] = min(e['pv'], 0)
    if manso and not macico: e['morte'][0] = 3; diz(S, f"    o Fio Manso deixa {e['nome']} caído e vivo (para fazer preso)")
    if S.get('magia') and e.get('canaliza'): magia.perde(S, e, 'sem teste')      # quem cai perde o feitiço que canalizava
    diz(S, f"    ☠ {e['nome']} SE DESFAZ" if desfaz else f"    ☠ {e['nome']} MORRE" if macico else f"    ▼ {e['nome']} CAI")
    _para(S, e, f"{e['nome']} {'morreu' if macico else 'caiu'}" + (magia.cura_ao_alcance(S, e) if S.get('magia') and not macico else ''))
    if S.get('hab'): habilidade.caiu(S, e)                    # (fase 2) a Vigília de um aliado; a marca da queda (o Sopro de Volta)
    if S.get('var'): G.avisa('luta.caiu', S, e)      # (variedade)
    if S.get('unicas') and unica_luta.caiu(S, e): return      # (a parte 10) 'aliado_caiu' e 'derrubei': a única de um dos seus o levantou na hora
    aliados = de_pe(S, e['lado'])
    if e.get('lider'):
        for o in aliados: _moral(S, o, 'lider_caiu')
    if len(aliados) * 2 <= len([f for f in S['L'] if f['lado'] == e['lado']]):
        for o in aliados: _moral(S, o, 'metade_caiu')
    _fim(S)


def _moral(S, f, motivo, cd=None, cd_pavor=None):
    """o teste de coragem (3.14), com A ESCADA DO MEDO (fase 1b, DESENHO 3.6): firme, ABALADO (−2 no acerto), ACUADO (−4; não avança), QUEBRA (foge ou se rende). O firme que
    falha por menos de 10 fica abalado (por 10 ou mais, quebra); o abalado que falha por menos de 5 fica acuado (por 5 ou mais, quebra); o acuado que falha quebra. Quem o jogador
    comanda para no abalado; o bicho foge, como hoje. `cd`: a FONTE NOVA de medo (o Medo e o Temível das peças), que testa uma vez por rodada, junta, com o calejo de ânimo."""
    if S.get('var') and _armas().av_calado(S, motivo): return      # (variedade) a queda que não se ouve
    nova = cd is not None
    if f['moral'] == 'firme' or f['estado'] != 'pe': return
    if not nova and ((motivo in f['testou'] and motivo not in ('golpe_terrivel', 'medo')) or f.get('moral_r') == [S['r'], motivo]): return
    if not inimigos(S, f): return                           # sem inimigo de pé não há de quem fugir nem a quem se render: quem ficou com o campo não testa a coragem
    bicho = f.get('bicho') and not f.get('controla')
    if bicho and f['chao'] and not f['preso'] and S['lugar'].get('sem_saida') != f['lado']: return       # o bicho no chão não tem como correr agora: o susto fica para quando ele se levantar
    if nova and (tem(f, 'sem vida') or (f.get('controla') and f['abalado'])): return                     # o sem vida não sente medo; quem o jogador comanda, já abalado, não testa mais as fontes novas
    if _jura(f) == 'ultima_guarda' and _caido_meu(S, f): return                                          # (fase 3) a Jura da Última Guarda: com um caído do seu lado, não testa a coragem
    if not nova: f['testou'].append(motivo); f['moral_r'] = [S['r'], motivo]
    f['susto_r'] = S['r']
    meus, deles = len(de_pe(S, f['lado'])), len(de_pe(S, outro(f['lado'])))
    ld = lider(S, f['lado']); bon = f['vontade_b'] + f.get('coragem', 0) + da_mao(S, f, 'coragem') + (T.MORAL_LIDER if ld and ld['estado'] == 'pe' and ld is not f else 0)
    if S.get('magia') and (f.get('est') or {}).get('benzido'): bon += TM.ESTADOS['benzido']['coragem']          # o benzido tem coragem a mais
    if tem(f, 'matilha') and any(o is not f and tem(o, 'matilha') for o in de_pe(S, f['lado'])): bon += TB.MATILHA_CORAGEM       # a matilha dá coragem
    bon += T.MORAL_MAIS if meus > deles else T.MORAL_MENOS if deles >= 2 * meus else 0
    bon += _fixo(S, f, 'coragem')                            # (fase 1b) a Coragem do amuleto, metade da Robusta e o Escudo que Conta (P3: até +8)
    if nova: bon += TE.CALEJO_ANIMO * f['calejo_f']['animo']                                           # o calejo de ânimo: +4 por degrau que uma fonte nova já fez pegar
    if _raro(f) == 'pe_ligeiro': bon += TD.PE_CORAGEM                                                  # (fase 3) o fardo do pé: −2 na coragem
    t = (D.d(20) + D.d(20) if _jura(f) == 'mao_certa' else sum(d20x()) + sum(d20x())) + bon + d4_de(f, 'Vontade'); que = SUSTOS.get(motivo, motivo.replace('_', ' '))      # (o conserto da fase 3) a Jura da Mão Certa: o dado dele nunca explode, nem no da coragem
    if not nova: cd = T.MORAL[motivo] if motivo in T.MORAL else (cd_pavor or TB.PAVOR) if motivo == 'pavor' else TM.MEDO if motivo == 'medo' else TB.MORAL[motivo]
    if nova: _conta(S, 'medo_testes')
    if t >= cd:
        if _raro(f) == 'peito_carvalho' and t - TD.PEITO < cd: f['raro_fez'] = True                 # (fase 3) o teste que só passou pelo Peito de Carvalho
        vz = _voz(S, f) if f.get('dons') is not None or any(_raro(o) == 'voz_comando' for o in S['L']) else None
        if vz is not None and t - TD.VOZ['coragem'] < cd: vz['raro_fez'] = True                    # ... ou pela Voz de Comando de um aliado
        return
    if S.get('unicas') and unica_luta.fraquejou(S, f, motivo, t, cd): return      # (a parte 10) 'falhou_a_coragem', dele ou de um dos seus
    if nova: _conta(S, 'medo_falhas')
    if bicho:       # o BICHO não fica abalado nem se rende: foge. Encurralado (sem saída, ou sem pernas para correr), luta até o fim
        if S['lugar'].get('sem_saida') == f['lado'] or f['preso'] or S.get('var') and _rea('esta', S, f, 'preso') or ((S.get('magia') or S.get('artes')) and (f.get('est') or {}).get('preso')):
            if not f.get('encurralado'): f['encurralado'] = True; diz(S, f"    {f['nome']} está ENCURRALAD{_oa(f)}: não tem {'para onde' if not f['preso'] else 'pernas para'} fugir ({que}: {t} contra {cd})")
            return
        f['estado'] = 'fugiu'; diz(S, f"    {f['nome']} FOGE ({que}: {t} contra {cd})"); _para(S, f, f"{f['nome']} fugiu")
        if S.get('unicas'): unica_luta.recua(S, f, 'foge')      # (a parte 10) 'inimigo_recua'
        if not _no_ar(S, f): _golpe_livre(S, f, 'pelas costas')      # quem voa sai por cima
        if _nao_saiu(S, f): return
        if f.get('lider'):
            for o in de_pe(S, f['lado']): _moral(S, o, 'lider_caiu')
        _fim(S); return
    if f.get('controla'):       # quem o jogador comanda não foge nem se rende pelo dado: fica abalado, e a escolha é do jogador
        if nova and not f['abalado']: f['calejo_f']['animo'] += 1
        so_bichos = sem_prisao(inimigos(S, f))      # (o conserto F) a parada não oferece a ordem que a luta recusa: ninguém se rende a um bicho (3.14)
        f['abalado'] = True; diz(S, f"    {f['nome']} FRAQUEJA ({que}: {t} contra {cd})")
        _para(S, f, f"{f['nome']} fraquejou ({que}): " + (f"seguir lutando assim ou recuar é escolha sua (ninguém se rende a {_a_quem(inimigos(S, f))})" if so_bichos else f"seguir lutando assim, recuar ou render-se (`{f['nome']}: render`) é escolha sua")); return
    if t > cd - T.MORAL_QUEBRA and not f['abalado']:
        if nova: f['calejo_f']['animo'] += 1
        f['abalado'] = True; diz(S, f"    {f['nome']} FRAQUEJA ({que}: {t} contra {cd})"); return
    if ESCADA and f['abalado'] and not f.get('acuado') and t > cd - TE.QUEBRA_ABALADO:          # (fase 1b) A ESCADA: o abalado que falha por pouco fica ACUADO (não avança; −4 no acerto)
        if nova: f['calejo_f']['animo'] += 1
        f['acuado'] = True; _conta(S, 'acuado'); diz(S, f"    {f['nome']} fica ACUADO ({que}: {t} contra {cd}): não avança contra quem o assusta"); return
    if _jura(f) == 'corpo_pedra' or (_jura(f) == 'ultima_guarda' and _caido_meu(S, f)):     # (fase 3) quem jurou não foge nem se rende pelo dado: o robô guarda a jura (fica acuado)
        f['abalado'] = True; f['acuado'] = True; diz(S, f"    {f['nome']} não arreda: a jura o segura ({que}: {t} contra {cd})"); return
    if S.get('unicas') and not f.get('acuado') and unica_luta.nao_foge(S, f): f['abalado'] = True; f['acuado'] = True; diz(S, f"    {f['nome']} não arreda do pano: fica ACUADO ({que}: {t} contra {cd})"); return      # (a parte 10) o Pendão
    if S.get('duelo') and _duelo().desiste(S, f, f"{que}: {t} contra {cd}"): return      # (a equipe, duelo) quem quebra num duelo baixa a arma: não corre nem leva golpe pelas costas
    rende = f['pv'] < f['pvmax'] * 0.25 or S['lugar'].get('sem_saida') == f['lado']
    if rende and _raro(f) == 'peito_carvalho' and S['lugar'].get('sem_saida') != f['lado']: rende = False       # (fase 3) o fardo do Peito de Carvalho: quebra fugindo, não se rendendo
    if rende and sem_prisao(inimigos(S, f)):       # ninguém se rende a um bicho: foge, se tem por onde
        if S['lugar'].get('sem_saida') == f['lado']:
            f['abalado'] = True; diz(S, f"    {f['nome']} não tem a quem se render nem por onde fugir ({que}: {t} contra {cd})"); return
        rende = False
    if S.get('var'):                                        # (variedade) o jeito de quebrar que um módulo diz: 'rende' (nunca a um bicho), 'foge' (só se há por onde), 'fica' (acuado, na luta)
        n_ = len(S['log']); jt = G.primeiro('luta.quebra', S, f, rende)      # (variedade)
        if jt == 'fica':                                    # (variedade) a frase é a do módulo, se ele a disse
            f['abalado'] = True; f['acuado'] = True      # (variedade)
            if len(S['log']) == n_: diz(S, f"    {f['nome']} não larga a luta: fica ACUADO ({que}: {t} contra {cd})")      # (variedade)
            return      # (variedade)
        if jt == 'rende' and not sem_prisao(inimigos(S, f)): rende = True      # (variedade)
        elif jt == 'foge' and S['lugar'].get('sem_saida') != f['lado']: rende = False      # (variedade)
    f['estado'] = 'rendido' if rende else 'fugiu'
    diz(S, f"    {f['nome']} {'SE RENDE' if rende else 'FOGE'} ({que}: {t} contra {cd})")
    _para(S, f, f"{f['nome']} {'se rendeu' if rende else 'fugiu'}")
    if not rende and S.get('unicas'): unica_luta.recua(S, f, 'foge')
    if not rende: _golpe_livre(S, f, 'pelas costas')
    if not rende and _nao_saiu(S, f): return
    if f.get('lider'):
        for o in de_pe(S, f['lado']): _moral(S, o, 'lider_caiu')
    _fim(S)


def _rende(S, f, como='a ordem'):      # (variedade) o porquê: a ordem, ou a voz que voltou
    """(a conferência do Dia 59) A ORDEM DE RENDER-SE (`Nome: render`), de quem o jogador comanda: o molde do render pelo dado (_moral): rendido (prisioneiro, com nome: sai da
    luta vivo, nas mãos do outro lado; o que fazem com ele é do Mestre), a parada, o líder que se rende abala os seus, e o fim. Com o "quebro" da Jura do Corpo de Pedra
    (`Nome: render quebra`), a jura quebra aqui, quando ele se rende"""
    if f.get('jura_pende'):
        f['jura_quebrou'] = f.pop('jura_pende'); diz(S, f"  {f['nome']} se rende: quebra {TD.JURAS[_dons(f).get('jura')]['nome'] if _dons(f).get('jura') in TD.JURAS else 'a jura'}")
    f['estado'] = 'rendido'; diz(S, f"  {f['nome']} SE RENDE ({como})")
    _para(S, f, f"{f['nome']} se rendeu")
    if f.get('lider'):
        for o in de_pe(S, f['lado']): _moral(S, o, 'lider_caiu')
    _fim(S)


def _rendem(S):
    """(a conferência do Dia 59) a ordem de render-se vale JÁ: quando a luta volta a andar, antes de qualquer um agir (como o render pelo dado, que não espera a vez).
    Devolve True se alguém se rendeu: a luta PARA ali (3.16), antes do próximo da fila (o conserto F: antes, só parava se a luta acabasse nela, e o próximo agia antes da parada);
    se a luta acabou nela, fecha a rodada, como a morte que acaba a luta no meio dela"""
    rendeu = False
    for c in S['L']:
        if c.get('controla') and c['estado'] == 'pe' and not S['fim'] and (S['ordens'].get(c['nome']) or {}).get('acao') == 'render':
            if S.get('var') and G.primeiro('luta.quebra', S, c, True) == 'fica': continue      # (variedade) quem não tem como se render agora (o sem voz abre as mãos): a ordem espera, e vale quando puder
            _rende(S, c); rendeu = True
    if rendeu and S['fim']: S['fila'] = []; _fecha_rodada(S)
    return rendeu


def _nao_saiu(S, f):
    """quem fugia e levou, de costas, o golpe que o pôs no chão (ou lhe prendeu a perna) NÃO SAIU: segue na luta, onde caiu. Devolve True se foi assim."""
    if f['estado'] != 'fugiu' or not (f['chao'] or f['preso']): return False
    f['estado'] = 'pe'; txt = f"{f['nome']} fugiu"
    if txt in S['paradas']: S['paradas'].remove(txt)
    if f['preso'] and f.get('bicho') and not f.get('controla'): f['encurralado'] = True
    diz(S, f"    {f['nome']} NÃO SAI: o golpe {'prendeu-lhe a perna' if f['preso'] else 'pôs no chão quem fugia'}" + (f" (ENCURRALAD{_oa(f)}: luta até o fim)" if f.get('encurralado') else ''))
    return True


def _golpe_livre(S, f, porque, quem=None, vinha_de=None):
    """UM golpe livre em f, de um inimigo com reação e arma de corpo a corpo que o alcance (o de arma mais longa primeiro).
    quem: só estes podem dar · vinha_de: só de quem tem arma mais longa que a de f, e só se f acabou de ENTRAR no alcance dele"""
    meu = arma_de(S, f)['alcance']
    for e in sorted(quem if quem is not None else inimigos(S, f), key=lambda e: -arma_de(S, e)['alcance']):
        w = arma_de(S, e); alc = max(1, w['alcance'])
        if e['estado'] != 'pe' or e['reac'] <= 0 or w['distancia'] or dist(e, f) > alc or (e.get('est') or {}).get('cego'): continue      # (a bancada inteira) quem está cego não dá golpe livre
        if S.get('ramo_ha') and __import__('ramos').duelo_barra(S, e, f): continue      # (variedade) o desafio da Praça: a reação de quem está de fora não se gasta
        if vinha_de is not None and (w['alcance'] <= meu or abs(vinha_de - e['x']) <= alc): continue
        e['reac'] -= 1; return e, golpe(S, e, f, w, livre=porque)
    return None


def _para(S, f, txt, so_controlado=False):
    """uma PARADA: o que faz a luta parar e perguntar. Vale o que toca o lado do jogador (A), o líder do outro, e toda rendição."""
    if so_controlado and not f.get('controla'): return
    if f['lado'] == 'A' or f.get('lider') or 'rendeu' in txt:
        txt = TB.contrai(txt)
        if txt not in S['paradas']: S['paradas'].append(txt)
        S['houve_parada'] = True


# ---------- o turno de cada um ----------
def _passo(S, f=None):
    if f is not None and _no_ar(S, f): return T.PASSO          # quem voa não pisa na lama nem na água
    s = (f or {}).get('est') or {}
    p = min([T.PASSO] + [T.TEMPO[k]['passo'] for k in S['tempo'] if 'passo' in T.TEMPO[k]] + ([1] if s.get('lento') or s.get('untado') or f is not None and S.get('var') and _rea('anda_curto', S, f) else []))      # (a segunda leva) o breu e o gelo nas pernas      # (variedade)
    return int(G.passa('luta.passo', p, S, f)) if S.get('var') and f is not None else p      # (variedade)


def _ordem_de(S, a):
    """a ordem que vale para este lutador agora (a dele, se o jogador o comanda; a do grupo, se é do lado A e não guarda ninguém)"""
    if a.get('controla'): return (S['ordens'].get(a['nome']) or {}).get('acao')
    g = S['ordens'].get('grupo') if a['lado'] == 'A' and a['papel'] != 'guarda' else None
    return None if g == 'recuar' and (a.get('dons') or a.get('classe')) and _nao_recua(S, a) else g      # (fase 3) o robô que jurou não recuar guarda a jura


def _fica(S, a):
    """este aliado não vai para a frente: num corredor, quem vem atrás pode trocar de lugar com ele"""
    if a['chao'] or _nao_anda(S, a) or a['fol'] <= 0 or arma_de(S, a)['distancia']: return True
    o = _ordem_de(S, a)
    if o in ('recuar', 'folego'): return True
    if alvos(S, a, arma_de(S, a), cerco=False): return False
    g = por_nome(S, a.get('guarda') or '')
    return o == 'segurar' or bool(g and g['estado'] == 'pe' and dist(a, g) <= 1)


def _pisou(S, f, de, anda=None):      # (variedade)
    """(variedade) f entrou na casa em que está, vindo de `de` (andou, foi empurrado, saltou): True se algo ali o para. `anda`: o nome de quem anda por si neste passo (o próprio, ou o amigo que o leva junto);
    '' = levado pelos outros; None = o que S['anda'] já diz (posto no _turno enquanto dura o andar). O módulo lê S['anda']"""
    if not (S.get('var') and f['x'] != de and f['estado'] == 'pe'): return False      # (variedade)
    era = S.get('anda'); S['anda'] = era if anda is None else anda; r = G.algum('luta.pisou', S, f, de)      # (variedade)
    S['anda'] = era      # (variedade)
    if era is None: S.pop('anda')      # (variedade)
    return bool(r)      # (variedade)


def _livre(S, f, nx, avanca):
    """dá para entrar na casa nx? 'sim' · 'troca' (corredor cheio: troca de lugar com um aliado) · 'contorna' (campo aberto:
    passa pela casa do inimigo que os outros seguram) · '' (não dá)"""
    if S.get('masmorra') and __import__('leitura').porta(f, nx): return ''      # (a equipe, leitura) o morto que guarda uma sala não larga a porta
    if S.get('var') and G.algum('luta.barra', S, f, nx): return ''      # (variedade)
    larg = S['lugar'].get('largura'); la = [e for e in inimigos(S, f) if e['x'] == nx]
    if la:
        if larg or not avanca: return ''
        if _no_ar(S, f): return 'contorna'                      # quem voa passa por cima da linha
        colados = [a for a in de_pe(S, f['lado']) if a is not f and any(dist(a, e) <= 1 for e in la)]
        return 'contorna' if len(colados) >= T.SEGURA * (len(la) if not S.get('unicas') else sum(unica_luta.homens(S, e) for e in la)) else ''      # (a parte 10) a Linha no Chão vale por mais de um
    if larg:
        meus = [a for a in de_pe(S, f['lado']) if a['x'] == nx and a is not f]      # a casa está cheia? (cada um toma o seu tanto; o bicho grande demais cabe sozinho, apertado)
        if meus and sum(a.get('ocupa', 1) for a in meus) + f.get('ocupa', 1) > larg: return 'troca' if any(_troca(S, f, a, avanca) for a in meus) else ''
    return 'sim'


def _troca(S, f, a, avanca):      # (a equipe, sombra) na boca da escada, quem segura toma o lugar de quem recua; em toda outra luta, a regra de baixo
    return bool(S.get('boca') and not avanca and __import__('sombra').toma_o_lugar(S, f, a)) or _troca_sempre(S, f, a, avanca)


def _troca_sempre(S, f, a, avanca):
    """f pode trocar de lugar com o aliado a? (a não vai para onde f vai, os dois tomam o mesmo tanto do corredor, e ninguém tira do lugar quem o bicho agarrou)"""
    return _fica(S, a) == avanca and a.get('ocupa', 1) == f.get('ocupa', 1) and not _agarrado(S, a) and not ((S.get('magia') or S.get('artes')) and (a.get('est') or {}).get('preso'))      # (o preso do feitiço não troca de lugar)


def _rumo(S, f, w, alvo=None):
    """para que lado da linha andar (+1 ou −1) para chegar em quem a arma não alcança; 0 se não há para onde ir"""
    perto = [x[0] for x in alvos(S, f, w, cerco=False)]
    cand = [alvo] if alvo else [e for e in inimigos(S, f) if not any(e is p for p in perto)]
    cand = [e for e in cand if e['x'] != f['x']]
    if not cand: return 0
    e = min(cand, key=lambda e: dist(f, e))
    return 1 if e['x'] > f['x'] else -1


def _anda(S, f, dx, recuo=False, ate=None):
    """anda até PASSO casas para o lado dx da linha. Devolve as casas andadas.
    Quem se afasta de um inimigo colado leva o golpe livre dele (no avanço, só de quem não está seguro por dois dos seus)."""
    avanca = not recuo; passo = _passo(S, f)
    if avanca and dx == frente(f) and S['lugar'].get('alto') == outro(f['lado']) and not _no_ar(S, f): passo = 1       # subindo
    if recuo and S.get('hab') and passo >= T.PASSO: passo = max(passo, habilidade.recuo(S, f))          # (fase 2) o PÉ DE LEBRE: mais casas no recuo
    if recuo and _raro(f) == 'pe_ligeiro' and passo >= T.PASSO and not f.get('golpeou_t'):         # (fase 3) o PÉ QUE CRESCE: as casas a mais, só no turno sem golpe (vale o maior com o Pé de Lebre)
        passo = max(passo, T.PASSO + TD.pe_degrau(_dons(f).get('raro_n', 0))[0]); f['raro_fez'] = True; f['pe_agiu'] = True
    if S.get('unicas'): passo = unica_luta.passo(S, f, passo, recuo)      # (a parte 10)
    if not _livre(S, f, f['x'] + dx, avanca): return 0
    if recuo and S.get('unicas') and unica_luta.recua(S, f, 'recuo'): return 0      # (a parte 10) 'inimigo_recua'
    colados = [e for e in inimigos(S, f) if dist(f, e) <= 1 and abs(e['x'] - (f['x'] + dx)) > dist(f, e)]
    if avanca: colados = [e for e in colados if len([a for a in de_pe(S, f['lado']) if a is not f and dist(a, e) <= 1]) < T.SEGURA]
    if S.get('unicas') and unica_luta.sai_livre(S, f): colados = []      # (a parte 10) a Corça sai sem dar as costas
    if S.get('var') and _rea('sai_livre', S, f): colados = []      # (variedade)
    if colados and not _no_ar(S, f):                            # quem voa sai por cima: não dá as costas a ninguém
        if recuo: f['fugiu'] = True
        _golpe_livre(S, f, 'no recuo' if recuo else 'pelo flanco', quem=colados)
    andou = 0; veio = None      # (variedade)
    for _ in range(passo):
        if veio is not None:                                # (variedade) a casa em que ele acabou de entrar (a que as pontas negaram não conta: ele voltou)
            x_, veio = veio, None      # (variedade)
            if _pisou(S, f, x_): break      # (variedade)
        if f['estado'] != 'pe' or f['chao'] or _nao_anda(S, f): break      # o golpe que o pegou no caminho o parou
        nx = f['x'] + dx; como = _livre(S, f, nx, avanca)
        if not como: break
        al = alvos(S, f, arma_de(S, f))
        if avanca and como == 'sim' and (any(x[0] is ate for x in al) if ate else al): break    # já alcança: para aqui
        if como == 'troca':
            o = next(a for a in de_pe(S, f['lado']) if a['x'] == nx and a is not f and _troca(S, f, a, avanca))
            o['x'] = f['x']; diz(S, f"  {f['nome']} troca de lugar com {o['nome']}")
        elif como == 'contorna': diz(S, f"  {f['nome']} contorna a linha")
        de = f['x']; f['x'] = nx; andou += 1
        if S.get('var'): veio = de; como == 'troca' and _pisou(S, o, nx, o['nome'])      # (variedade)
        if not avanca and S.get('unicas') and unica_luta.pisou(S, f, de): break
        if avanca and S.get('unicas'):                         # (a parte 10) 'inimigo_chega' (e a rodada em que ele veio colar: o Passo Medido)
            if any(abs(e['x'] - nx) <= 1 < abs(e['x'] - de) for e in inimigos(S, f)): f['chegou_r'] = S['r']
            if unica_luta.chega(S, f, de) or f['estado'] != 'pe': break
        if avanca:
            pt, fora = habilidade.na_ponta(S, f, de) if S.get('artes') else ([], False)      # (a etapa 310) a Guarda de Ponta e o Muro de Pontas: quem entra no alcance leva, sem a reação
            if fora: f['x'] = de; andou -= 1; diz(S, f"    as pontas seguram {f['nome']} do lado de fora"); break
            if f['estado'] != 'pe': break
            if S.get('unicas') and unica_luta.sai_livre(S, f): continue
            gl = _golpe_livre(S, f, 'o alcance bate primeiro', quem=[e for e in inimigos(S, f) if e not in pt] if pt else None, vinha_de=de)
            if gl and S.get('hab') and f['estado'] == 'pe' and habilidade.segura(S, gl[0], gl[1]):      # (fase 2) o MANTER À DISTÂNCIA do Perito: ferido, não entra
                f['x'] = de; andou -= 1; diz(S, f"    {gl[0]['nome']} mantém {f['nome']} à distância"); break
        if como != 'sim': break
    if veio is not None: _pisou(S, f, veio)      # (variedade)
    return andou


def _viva(S, f):
    """a ordem que vale nesta ação para quem o jogador comanda: a do `fazer ... sempre` que não age agora (a mira já feita, o ferro sem sangue a estancar) cede à de antes (fase 2)"""
    o = _sob_unica(S['ordens'].get(f['nome']) or {})
    return (o.get('antes') or {}) if o.get('acao') in ('fazer', 'unica') else o


def _acabou(S, f, o):
    """(a equipe, acertos) a ordem `o` acabou: sai da fila de onde estiver, e a que ainda espera em cima dela (a técnica fora do alcance, a única) fica. (A de baixo, acabada, levava a de cima, calada)"""
    cima = None; x = S['ordens'].get(f['nome'])
    while isinstance(x, dict) and x is not o: cima, x = x, x.get('antes')
    if not isinstance(x, dict): return
    if cima: cima['antes'] = o.get('antes')
    elif o.get('antes'): S['ordens'][f['nome']] = o['antes']
    else: S['ordens'].pop(f['nome'], None)


def _sob_unica(o):
    """(a equipe, acertos) a única que espera pode ter o remate esperando debaixo dela: para ver a ordem que vale enquanto isso, passa pelas duas"""
    while o.get('acao') == 'unica' and (o.get('antes') or {}).get('acao') == 'unica': o = o['antes']
    return o


def _decide(S, f, pagou):
    """o que este lutador faz com a ação: ('golpe', alvo) · ('anda', lado, recuo?, até quem) · ('folego',) · ('levanta',) · ('pega',) · ('recarrega',) · ('espera',) · ('sopro',)"""
    if f.get('controla') and S.get('magia') and f['nome'] not in S['ordens']: magia.sem_ordem(S, f)      # (a equipe, MAGIA) o mago sem ordem não anda sozinho para o inimigo
    w = arma_de(S, f); o = S['ordens'].get(f['nome']) or {}
    if not f.get('controla'): o = dict(acao=_ordem_de(S, f)) if _ordem_de(S, f) else {}
    acao = o.get('acao', 'atacar'); f['postura'] = o.get('postura', f['postura'] if f.get('controla') else 'firme')
    if f.get('unicas'):                                     # (a parte 10) a única: a ordem `fazer PALAVRA` do jogador, a escolha dos outros
        r = unica_luta.decide(S, f, o, pagou)
        if r: return r
        while f.get('controla') and o.get('acao') == 'unica' and (S['ordens'].get(f['nome']) or {}).get('acao') == 'unica' and S['ordens'][f['nome']] is not o:      # (a equipe, acertos) a que não gasta ação saiu e debaixo dela espera o remate: ele sai já, e não na ação seguinte
            o = S['ordens'][f['nome']]; r = unica_luta.decide(S, f, o, pagou)
            if r: return r
        if f.get('controla') and o.get('acao') == 'unica':      # a que não gasta ação já saiu: vale a ordem que ficou no lugar dela (a Arte também: com o _viva, ele batia antes dela); a que ainda espera cede à de antes
            o = _sob_unica(S['ordens'].get(f['nome']) or {}); o = (o.get('antes') or {}) if o.get('acao') == 'unica' else o; acao = o.get('acao', 'atacar')
    if acao == 'render' and S.get('var') and f.get('controla'): return ('espera',)      # (variedade) a ordem de render-se que ainda não pôde valer: ninguém luta enquanto se entrega
    if S.get('var') and not f.get('controla') and not o:    # (variedade) quem não tem ordem: o que a cena, a índole ou a peça o levam a fazer
        r = G.primeiro('luta.decide', S, f, pagou)      # (variedade)
        if r: return r      # (variedade)
    if S.get('hab'):                                        # (fase 2) a postura nova (a bigorna); a ação de habilidade (o Brado, o Rito, a Mira, o Ferro, o Sopro, a atadura que cura)
        habilidade.postura(S, f, o)
        r = habilidade.decide(S, f, o, pagou)
        if r: return r
        if f.get('controla'): o = _viva(S, f); acao = o.get('acao', 'atacar')
    if S.get('magia') and not (S.get('lenda') and _calado(S, f)) and not (S.get('unicas') and unica_luta.calado(S, f)):      # A MAGIA: a ordem de lançar, beber ou usar (de quem o jogador comanda) e a regra curta dos outros (magia.escolhe); (fase 5a) o calado não lança
        r = magia.decide(S, f, o, pagou)
        if r: return r
        if f.get('controla'): o = _viva(S, f); acao = o.get('acao', 'atacar')
    custo = w['folego'] + (0 if pagou else _peso(S, f))
    if acao == 'folego' and f['fol'] >= f['folmax']:        # A ORDEM DE TOMAR FÔLEGO ACABA QUANDO O FÔLEGO ENCHE: daí em diante segura (bate em quem chega), e a luta para e pergunta
        acao = 'segurar'; (o if f.get('controla') else S['ordens'].get(f['nome']) or {}).update(acao='segurar')      # (a equipe, acertos) é a ordem de fôlego que vira `segurar`, e não a técnica que espera em cima dela (ela sumia, calada)
        _para(S, f, f"{f['nome']} recuperou o fôlego ({'/'.join(map(str, _fol_visto(f)))}): a ordem de tomar fôlego acabou, e agora segura até nova ordem", so_controlado=True)      # (a conferência do Dia 59) sem o dom escondido
    if acao == 'var' and f.get('controla'):                 # (variedade) a ordem que um módulo pôs (luta.ordem): sai uma vez, vira a ação `ac` (luta.acao a faz), e volta a de antes
        if f.get('_a_mais'): return ('espera',)      # (variedade)
        _acabou(S, f, o); return _decide(S, f, pagou) if __import__('elementos_var').caducou(S, f, o['ac']) else tuple(o['ac'])      # (variedade)
    if acao in ('atar', 'animar', 'sede') and f.get('controla'):     # (fase 1b) as ordens de uma vez: atar [ALIADO] e animar (o Escudo que Conta); (fase 5a) e a Sede; depois, volta a ordem de antes
        if f.get('_a_mais'): return ('espera',)             # (a equipe, acertos) a ação a mais do esforço só golpeia: a ordem espera o turno que vem (saía da fila sem se fazer, calada)
        _acabou(S, f, o); q = por_nome(S, o['alvo']) if acao == 'atar' and o.get('alvo') not in (None, f['nome']) else f
        if not q or q is not f and (dist(f, q) > 1 or q['estado'] != 'pe' and q not in (habilidade.caidos_ataveis(S, f) if S.get('hab') else ())):      # (a equipe, acertos) quem ele ia atar mudou de lugar ou caiu: ele se atava no lugar, sem a mesa dizer
            m = f"{o['alvo']} " + ('já não está ao lado dele' if q and dist(f, q) > 1 else 'já não está de pé'); diz(S, f"  {f['nome']} não ata {o['alvo']}: {m} (a ação não se gastou)"); _para(S, f, f"a atadura de {f['nome']} não pôde: {m}", so_controlado=True); return _decide(S, f, pagou)
        return ('atar', o.get('alvo')) if acao == 'atar' else ('animar',) if acao == 'animar' else ('sede',)
    if S.get('lenda') and not f.get('controla') and f.get('sede_arma') and not f.get('sede_acesa') and (w.get('efeitos') or {}).get('sede') and f['pv'] < f['pvmax'] * TPC.SEDE['acorda_pv']:
        return ('sede',)                                    # (fase 5a) quem o jogador não comanda acorda a Sede quando o PV cai abaixo da metade
    if S.get('unicas') and unica_luta.sem_folego(S, f) and (acao == 'folego' or f['fol'] < min(custo, f['folmax'])): return ('levanta',) if f['chao'] else ('espera',)      # (a parte 10) o fumo, a pele: o fôlego não entra
    if acao == 'folego' or f['fol'] < min(custo, f['folmax']) and not (S.get('var') and _armas().teima(S, f)): return ('folego',)      # (variedade) a maça que bate cansada
    if f['chao']: return ('levanta',)
    colado = any(dist(f, e) <= 1 for e in inimigos(S, f))
    if not f.get('controla') and f['filetes'] and not colado and _ataveis_rodada(f) >= f['pvmax'] * TE.ATAR_SOZINHO: return ('atar', None)      # (fase 1b) quem o jogador não comanda ata a si (só o que se ata conta)
    if not f.get('controla') and efeito(S, f, 'escudo_que_conta') and 'escudo_que_conta' not in f['usou'] and any(dist(f, o) <= TE.ESCUDO_CONTA['casas'] and (o['abalado'] or o.get('acuado')) for o in de_pe(S, f['lado'])):
        return ('animar',)
    if f.get('dons'):                                       # (fase 3) as ações dos dons de feito (a ordem de quem o jogador comanda, ou a regra curta do robô)
        r = _decide_dons(S, f, o, acao, colado)
        if r: return r
    if f['sem_arma'] and S.get('var') and (r := _armas().busca(S, f)): return r      # (variedade) a arma que está longe da mão
    if f['sem_arma'] and (not colado or f.get('uni_larga')) and not f.get('uni_fincada', -1) >= f['turnos_n'] and not f.get('atv_fora'): f.pop('uni_larga', None); return ('pega',)      # (variedade) atv_fora: a arma está num corpo, ou longe da mão, e não ao pé dele # (a parte 10) a arma que a única derrubou está ao pé: apanha-se mesmo colado, e custa a ação
    preso = _nao_anda(S, f)                                     # a perna que não anda mais, ou o bicho que o agarra
    tras = -frente(f); pode_recuar = not preso and bool(_livre(S, f, f['x'] + tras, False))
    if acao == 'recuar':                                    # A RETIRADA: quem recua ANDA PARA TRÁS enquanto houver inimigo de pé a menos de RETIRADA casas (a 8 de todos, no fim da rodada, saiu da luta)
        rt = habilidade.retirada(S, f) if S.get('hab') else T.RETIRADA
        if min([dist(f, e) for e in inimigos(S, f)] or [rt]) < rt and pode_recuar: return ('anda', tras, True, None)
        acao = 'atacar' if colado else 'segurar'            # longe o bastante, segura; encurralado, luta
    if w['distancia'] and f['recarga'] > 0: return ('recarrega',)
    if not f.get('controla') and f['arma']['distancia'] and not f['sem_arma'] and colado and pode_recuar and not f['fugiu'] and not _nao_recua(S, f): return ('anda', tras, True, None)   # o atirador se afasta de quem colou (fase 3: menos quem jurou não recuar)
    al = alvos(S, f, w); face = G.primeiro('luta.encara', S, f) if S.get('var') else None; nome = face or o.get('alvo') or (None if f.get('controla') or acao == 'segurar' else f.get('cacado')); pref = next((x for x in inimigos(S, f) if x['nome'] == nome), None) if nome else None
    if nome and not pref:
        if f.get('controla'): _para(S, f, f"o alvo de {f['nome']} ({nome}) não está mais de pé")
        o['alvo'] = None
    if f.get('bicho') and not pref: pref = next((x[0] for x in al if _agarrado(S, x[0]) is f), None)      # o bicho não larga quem agarrou
    if f.get('sopro') and f['sopro_r'] <= 0 and f['fol'] >= f['sopro']['folego']:              # o SOPRO: quando pega dois ou mais, ou quando não alcança ninguém de outro jeito
        n = len(_no_sopro(S, f))
        if n >= 2 or (n == 1 and not al): return ('sopro',)
    if pref and not any(x[0] is pref for x in al) and not preso and not f.get('acuado'):      # o alvo da ordem está fora de alcance: vai até ele (o acuado não avança)
        dx = _rumo(S, f, w, pref)
        if dx and _livre(S, f, f['x'] + dx, True): return ('anda', dx, False, pref)
    if face and pref and al and not any(x[0] is pref for x in al): return ('espera',)      # (variedade) quem encara um só espera por ele, e não bate no vizinho
    if al:
        e = next((x for x in al if x[0] is pref), None)
        if not e:
            limpos = [x for x in al if x[1] == 0] or al
            vz = next((x for x in limpos if _raro(x[0]) == 'voz_comando'), None) if not f.get('controla') else None      # (fase 3) o fardo da Voz de Comando: quem pode escolher alvo escolhe ele primeiro
            if vz is None and not f.get('controla') and any(x[0].get('titulo') for x in limpos): import nome_lamina; vz = next((x for x in limpos if nome_lamina.contra(x[0], f)), None)      # (a equipe, nome) o preço da Mata-X: a espécie dela o procura primeiro
            if S.get('var') and vz is None and not f.get('controla'): vz = G.primeiro('luta.alvo', S, f, limpos)      # (variedade)
            ag = next((x for x in limpos if x[0]['nome'] == f['agressor']), None)
            e = vz if vz else ag if ag and D.d(10) <= 6 else min(limpos, key=lambda x: x[0]['pv'] / x[0]['pvmax'])
        return ('golpe', e[0])
    gd = next((x for x in de_pe(S, f['lado']) if x['nome'] == f.get('guarda')), None)
    if gd:
        if dist(f, gd) <= 1: return ('espera',)
        s = 1 if gd['x'] > f['x'] else -1
        if not preso and _livre(S, f, f['x'] + s, True): return ('anda', s, False, None)     # sem caminho até o guardado, luta como soldado
    if preso: return ('espera',)
    if acao == 'segurar':
        apanha = any(arma_de(S, e)['distancia'] or dist(e, f) <= max(1, arma_de(S, e)['alcance']) for e in inimigos(S, f))
        if not apanha: return ('espera',)
        if S.get('boca') and f['lado'] == 'A' and not f.get('controla'): return __import__('sombra').apanha_na_boca(S, f)      # (a equipe, sombra) quem segura a boca da escada fica até a ordem; a luta para e diz
        if f.get('controla'):
            _para(S, f, f"{f['nome']} está ao alcance deles e não alcança ninguém: segurar assim é só apanhar"); return ('espera',)
    if f.get('acuado'): return ('espera',)                  # (fase 1b) o ACUADO não avança contra quem o assustou: só segura, guarda, toma fôlego ou recua
    dx = _rumo(S, f, w)
    return ('anda', dx, False, None) if dx else ('espera',)


def _nao_recua(S, f):
    """(fase 3) o robô guarda a jura: o Corpo de Pedra nunca recua; a Última Guarda, enquanto houver um caído vivo do seu lado; o Sangue Quente do NPC abaixo de um quarto não recua"""
    j = None if f.get('jura_pende') else _jura(f)            # (o conserto da fase 3) o "quebro" do grupo: quem jurou recua (e a jura quebra no recuo)
    return j == 'corpo_pedra' or (j == 'ultima_guarda' and _caido_meu(S, f)) or (_raro(f) == 'sangue_quente' and not f.get('controla') and f['pv'] < f['pvmax'] * 0.25) \
        or (bool(f.get('classe')) and (not f.get('controla') or f.get('voto_fica')) and classe.nao_recua(S, f))      # (fase 4) o voto de não recuar


def _decide_dons(S, f, o, acao, colado):
    """(fase 3) a VOZ QUE DOBRA (1 ação: todo inimigo a 3 casas testa a coragem contra 24; 1 por luta, 2 por dia) e as MÃOS QUE PUXAM (1 ação: quem caiu colado fica estável e para de
    sangrar; 1 por dia): a ordem de quem o jogador comanda (`dobrar`, `puxar ALIADO`), ou a regra curta do robô (a Voz no começo, com dois inimigos a 3 casas, ou todos os que há; as
    Mãos no caído colado que rola a morte)"""
    d = _dons(f); fs = d.get('feitos') or ()
    if 'voz_dobra' in fs and 'voz_dobra' not in f['usou'] and (d.get('voz_dia') or 0) + int(f.get('voz_usos') or 0) < TD.FEITOS['voz_dobra']['usos'][2]:
        perto = [e for e in inimigos(S, f) if dist(f, e) <= TD.FEITOS['voz_dobra']['casas'] and e.get('moral') != 'firme']
        if (acao == 'dobrar' if f.get('controla') else len(perto) >= min(2, len(inimigos(S, f)))) and perto: return ('dobrar',)
    if 'maos_puxam' in fs and (d.get('maos_dia') or 0) + int(f.get('maos_usos') or 0) < TD.FEITOS['maos_puxam']['usos'][1]:
        cs = [x for x in S['L'] if x['lado'] == f['lado'] and x['estado'] == 'caido' and dist(f, x) <= 1 and max(x['morte']) < 3]
        alvo = (o.get('alvo') if acao == 'puxar' else None) if f.get('controla') else (cs[0]['nome'] if cs else None)
        if alvo and any(x['nome'] == alvo for x in cs): return ('puxar', alvo)
    if f.get('controla') and acao in ('dobrar', 'puxar'):
        _acabou(S, f, o)
        _para(S, f, f"a ordem de {f['nome']} ({acao}) não pôde: " + ('a Voz que Dobra já saiu (1 por luta, 2 por dia) ou não há inimigo a 3 casas' if acao == 'dobrar' else 'não há caído colado que role a morte, ou as Mãos já puxaram hoje'))
    return None


def _dobra(S, f):
    """(fase 3) a VOZ QUE DOBRA: todo inimigo a 3 casas testa a coragem contra 24 (uma fonte nova de medo: testa no fim da rodada, junto das outras)"""
    f['usou'].append('voz_dobra'); f['voz_usos'] = int(f.get('voz_usos') or 0) + 1; cd = TD.FEITOS['voz_dobra']['cd']; _conta(S, 'voz_dobra')
    for e in inimigos(S, f):
        if dist(f, e) <= TD.FEITOS['voz_dobra']['casas']: e['medo_fontes'][f"voz:{f['nome']}"] = max(e['medo_fontes'].get(f"voz:{f['nome']}", 0), cd)
    diz(S, f"  {f['nome']} solta a Voz que Dobra: quem está a {TD.FEITOS['voz_dobra']['casas']} casas testa a coragem contra {cd}")
    if f.get('controla'): _acabou(S, f, next((x for x in _fila(S, f) if x.get('acao') == 'dobrar'), None))


def _puxa(S, f, nome):
    """(fase 3) AS MÃOS QUE PUXAM: quem caiu colado fica estável (não rola mais a morte) e para de sangrar"""
    o = por_nome(S, nome)
    if not o or o['estado'] != 'caido' or dist(f, o) > 1: diz(S, f"  {f['nome']} estende as mãos, mas não alcança ninguém caído"); return
    o['morte'] = [3, o['morte'][1]]; o['sangra'] = None; o['filetes'] = []; f['maos_usos'] = int(f.get('maos_usos') or 0) + 1; f['firmou'] = f.get('firmou', 0) + 1; _conta(S, 'maos_puxam')
    diz(S, f"  {f['nome']} puxa {o['nome']} de volta (as Mãos que Puxam): fica estável e para de sangrar")
    if f.get('controla'): _acabou(S, f, next((x for x in _fila(S, f) if x.get('acao') == 'puxar'), None))


def _peso(S, f):
    """o fôlego que a armadura cobra numa rodada em que a pessoa se mexe (o couro do bicho é o corpo dele: não pesa nem esquenta)"""
    return f['fol_rodada'] + sum(T.TEMPO[k].get('folego', 0) for k in S['tempo']) + (sum(T.TEMPO[k].get('folego_armadura', 0) for k in S['tempo']) if not f.get('bicho') and any(p['material'] != 'couro' for p in f['partes'].values()) else 0)


def _no_sopro(S, f):
    """os inimigos de pé que o sopro deste bicho pega agora"""
    alc = min([f['sopro']['alcance']] + [T.TEMPO[k]['sem_tiro_longe'] for k in S['tempo'] if 'sem_tiro_longe' in T.TEMPO[k]])       # o tempo vale como num tiro
    if S.get('ceu'): alc = max(alc, min(f['sopro']['alcance'], __import__('ceu').casas(S)))      # (a equipe, céu) o mesmo, na neblina do céu
    return [e for e in inimigos(S, f) if dist(f, e) <= alc]


def _turno_do_bicho(S, f, fim=False):
    """o que só o bicho faz no começo e no fim do turno dele: a carne que fecha, o sopro que volta, a presa que ele solta"""
    if fim:
        for v in S['L']:
            if v.get('agarrado') == f['nome'] and v['nome'] not in f['feriu_t']: v['agarrado'] = None; diz(S, f"  {f['nome']} solta {v['nome']}")
        return
    f['feriu_t'] = []
    if f['sopro_r'] > 0: f['sopro_r'] -= 1
    if tem(f, 'regenera') and f['pv'] < f['pvmax']:
        g = min(f['pvmax'] - f['pv'], max(1, int(f['pvmax'] * TB.REGENERA))); g = _cura(S, f, g, f, 'corpo', 'regenera'); f['pv'] += g; S['dano_r'] -= g / f['pvmax']      # (variedade)
        if g: diz(S, f"  {f['nome']} regenera (+{g}: {f['pv']}/{f['pvmax']})")      # (variedade) _cura


def _diz_passo(S, txt, i0):
    """a linha do passo entra no registro ANTES do golpe que o alcance deu no caminho (o passo veio primeiro, e foi ao entrar no alcance que ele apanhou):
    assim ninguém aparece avançando depois de cair ou de morrer. Só a ordem das linhas muda; nenhum dado é rolado aqui."""
    if S['quieto']: return
    pos = next((i for i in range(i0, len(S['log'])) if '(o alcance bate primeiro)' in S['log'][i]), len(S['log']))
    S['log'].insert(pos, TB.contrai(txt))


def _turno(S, f):
    f['resguardo'] = False; f['reac'] = f['reacoes']; f['fugiu'] = False; f['turnos_n'] += 1; f['golpeou_t'] = False; segue_mao(S, f)
    deve = f.pop('var_deve', 0) if S.get('var') else 0      # (variedade) as ações que o ato de um módulo, num turno passado, deixou por pagar: não é atordoamento (nada que leia f['atordoado'] o vê)
    mg = S.get('magia'); sv = bool(mg and tem(f, 'sem vida'))
    if sv: f['fol'] = f['folmax']                           # quem não tem vida não cansa
    zerado = f['fol'] <= 0                                     # começou o turno sem fôlego: uma ação só
    f['fol'] = min(f['folmax'], f['fol'] + 1 + (T.POSTURAS.get(f['postura']) or T.POSTURAS['firme'])[2])
    custos = [1] if zerado else [1] * T.ACOES + ([] if sv else list(f['esforcos']))      # (nem faz a ação a mais)
    if zerado and S.get('var') and _armas().teima(S, f): custos = [1] * T.ACOES      # (variedade) a maça que teima não perde a ação
    base = T.ACOES; da_unica = 0
    if S['r'] == 1 and not zerado and _arrancada(S, f): custos = [1] + custos; base += 1; diz(S, f"  {f['nome']} sai na arrancada (uma ação a mais)")      # (fase 1b) a Arrancada
    elif not zerado and S.get('lenda') and _ld(f, 'aurora') and S['r'] <= TPC.LENDAS['lenda_aurora']['rodadas']: custos = [1] + custos; base += 1; diz(S, f"  {f['nome']} anda na primeira luz (uma ação a mais)")      # (fase 5a) a primeira luz
    hm = f.pop('_hora_mais', 0) if mg else 0
    if hm and not zerado: custos = [1] * hm + custos; base += hm      # (fase 5b) o turno a mais da Hora Parada, com as ações a mais dela
    if f.get('bicho'): _turno_do_bicho(S, f)
    if mg: magia.comeco(S, f)                                  # a Mana volta, o campo se paga, o feitiço longo sai (ou se perde)
    if S.get('hab'): habilidade.comeco(S, f)                   # (fase 2) a Sanha soma, o Rito conta, a declarada fica pronta, o robô acende e declara
    if S.get('unicas'):                                       # (a parte 10) o que as únicas puseram nele vence, cobra ou prende; as ações a mais (e a menos) que elas dão
        vivo = f['estado'] == 'pe'; q = unica_luta.comeco(S, f)
        if vivo and f['estado'] != 'pe': _fim(S); return      # (o preço dela o derrubou)
        if q > 0 and not zerado: custos = [1] * q + custos; base += q; da_unica += q
        elif q < 0: custos = custos[-q:]
    if S.get('var') and f['estado'] == 'pe':                # (variedade)
        G.avisa('luta.turno', S, f)      # (variedade)
        if f['estado'] != 'pe': _fim(S); return      # (variedade)
    perdeu = False
    if S.get('da_gente') and __import__('unica_gente').dorme(S, f): f['perde_turno'] = True      # (a parte 10) o pano na cara: dorme até a pancada
    if f['perde_turno']:                                       # (fase 1b) ATORDOADO PELA CARGA: perde o turno inteiro; daí, a cabeça firme até o fim do segundo turno em que volta a agir
        f['perde_turno'] = False; f['atordoado'] = 0; custos = []; perdeu = True; f['firme_cabeca'] = TE.FIRME_TURNOS; f.pop('turno_cabeca', None)
        diz(S, f"  {f['nome']} está atordoado: perde o turno"); _conta(S, 'turnos_perdidos')
    elif f['atordoado']:
        perde = min(len(custos), f['atordoado']); custos = custos[perde:]; f['atordoado'] = 0; diz(S, f"  {f['nome']} ainda sente o golpe: perde {_acoes(perde)}")
        if f.pop('turno_cabeca', False): perdeu = True; f['firme_cabeca'] = TE.FIRME_TURNOS; _conta(S, 'turnos_perdidos')      # a grave na cabeça, numa luta com carga de cabeça
    if deve and custos:                                      # (variedade) a dívida do ato de módulo sai das ações que sobraram (o turno perdido inteiro a paga); o que não coube espera o turno que vem
        q = min(len(custos), deve); custos = custos[q:]; diz(S, f"  {f['nome']} ainda acaba o que começou: perde {_acoes(q)}")      # (variedade)
        if deve > q: f['var_deve'] = deve - q      # (variedade)
    pagou = False; feitas = 0; resta = len(custos); pula = 0
    for i_, mult in enumerate(custos):
        if f['estado'] != 'pe' or S['fim']: break
        if S.get('duelo') and S['duelo']['fase'] == 'pergunta': break      # (a equipe, duelo) a pergunta corta o turno no meio
        if pula: pula -= 1; resta -= 1; continue             # (a etapa 310) a ação que a Arte de turno inteiro já gastou (a ação a mais do esforço fica)
        if S.get('artes'): f['_ra'] = max(0, min(base - feitas, resta))
        if S.get('unicas'): f['_uni_ra'] = max(0, min(base - feitas, resta))      # (a parte 10) as ações que restam: a única de turno inteiro espera o turno que a cabe
        resta -= 1
        if mg: f['_restam'] = max(0, base - feitas) if hm else max(0, T.ACOES + da_unica - feitas)      # (a equipe, leitura) a ação que a única dá também lança: a Hora Emprestada é de quem lança, e a dela se perdia
        if f.get('controla'): f['_a_mais'] = feitas >= base      # (a equipe, acertos) esta é a ação a mais: a atadura, o Brado, a Mira que caem nela esperam
        ac = _decide(S, f, pagou); w = arma_de(S, f)
        if f.get('_uni_mais'): q = f.pop('_uni_mais'); custos[i_ + 1:i_ + 1] = [1] * q; base += q; resta += q; da_unica += q      # (a parte 10) a ação a mais que a única deu agora mesmo
        if feitas >= base:                                     # a ação A MAIS (o esforço): só para golpear, e guardando um terço do fôlego (a postura agressiva gasta tudo)
            if ac[0] != 'golpe' or f['postura'] == 'defensiva': break
            if f['fol'] - w['folego'] * mult < (0 if f['postura'] == 'agressiva' else f['folmax'] // 3): break
        if ac[0] == 'golpe' and S.get('ramo_ha') and f.get('ramo') and __import__('ramos_presa').parado(S, f): ac = ('espera',)      # (variedade) a Flecha Só já bateu (ou olha): o resto do turno é guarda
        if S.get('var') and (q := G.primeiro('luta.recusa', S, f, ac)): diz(S, f"  {q}"); _para(S, f, q, so_controlado=True); ac = ('espera',)      # (variedade) o que o caminho dele não faz
        if S.get('hab'): habilidade.acao(S, f, ac)            # (fase 2) a outra ação zera a Roda; o fôlego e o recuo apagam a Sanha (só a ação que acontece: a decidida e largada no freio acima não mexe)
        if _raro(f) == 'sangue_quente' and not f.get('sq_apagou') and f['pv'] < f['pvmax'] * 0.25 and ((ac[0] == 'anda' and ac[2]) or ac[0] == 'espera' and f.get('guarda')):      # (fase 3) o fardo do Sangue Quente
            f['sq_apagou'] = True; f['sq_cansa'] = 1; diz(S, f"  o sangue de {f['nome']} esfria: recuar ou guardar abaixo de um quarto do PV apaga o Sangue Quente (e cansa)")
        feitas += 1
        if ac[0] in ('golpe', 'anda', 'sopro', 'lanca', 'atira', 'hab', 'unica') and not pagou: pagou = True; f['fol'] -= _peso(S, f)      # a armadura cobra o fôlego dela também na rodada em que se lança
        if ac[0] == 'folego':
            g = rola(T.TOMA_FOLEGO[0]) + T.TOMA_FOLEGO[1]; tinha = max(f['fol'], 0); f['fol'] = min(f['folmax'], tinha + g); f['resguardo'] = True
            fv, fm = _fol_visto(f); fv0 = max(tinha - (f['folmax'] - fm), 0)      # (a conferência do Dia 59) a mesa conta o fôlego sem o dom escondido
            diz(S, f"  {f['nome']} toma fôlego (+{fv - fv0}: {fv}/{fm})" if f['fol'] > tinha else f"  {f['nome']} se resguarda (o fôlego já está cheio: {fv}/{fm})")
        elif ac[0] == 'levanta': f['chao'] = False; diz(S, f"  {f['nome']} se levanta" + (' (com a perna presa: não sai do lugar)' if f['preso'] else ''))
        elif ac[0] == 'pega': f['sem_arma'] = False; diz(S, f"  {f['nome']} apanha a arma"); unica_luta.arrancou(S, f) if f.get('uni_fincada') else None
        elif ac[0] == 'recarrega': f['recarga'] -= 1
        elif ac[0] == 'espera': f['resguardo'] = True; break
        elif ac[0] == 'anda':
            if ac[2] and f.get('jura_pende'):                # (o conserto da fase 3) o recuo do "quebro" acontece: agora a jura quebra
                f['jura_quebrou'] = f.pop('jura_pende'); diz(S, f"  {f['nome']} recua: quebra {TD.JURAS[_dons(f).get('jura')]['nome'] if _dons(f).get('jura') in TD.JURAS else 'a jura'}")
            i0 = len(S['log']); S.update(anda=f['nome']) if S.get('var') else None; k = _anda(S, f, ac[1], recuo=ac[2], ate=ac[3]); S.pop('anda', None)      # (variedade) S['anda']: quem está andando por si (luta.pisou o lê)
            if not k: f['resguardo'] = True; break
            f['fol'] -= mult; _diz_passo(S, f"  {f['nome']} {'recua' if ac[2] else 'avança'} ({k} casa{'s' if k > 1 else ''})", i0)
            if f.get('bicho') and not ac[2]: f['andou_t'] += k               # a investida conta as casas corridas desde o último golpe
        elif ac[0] == 'golpe':
            golpe(S, f, ac[1], w); f['fol'] -= w['folego'] * mult; f['recarga'] = w['recarga'] if w['distancia'] else 0
            if f['recarga'] and f.get('unicas'): f['recarga'] = unica_luta.recarga(S, f, w)      # (a parte 10) a Recarga de Muralha
        elif ac[0] == 'sopro':
            f['soprou'] = True                              # (a equipe, leitura) o sopro que já se viu entra na conta de quem lê a luta
            ws = f['sopro']; f['fol'] -= ws['folego'] * mult; f['sopro_r'] = TB.SOPRO['recarga']; diz(S, f"  {f['nome']} SOPRA")
            for e in _no_sopro(S, f):
                if f['estado'] == 'pe' and e['estado'] == 'pe': golpe(S, f, e, ws, livre='o sopro')
        elif ac[0] in ('lanca', 'bebe', 'atira'):                        # A MAGIA: lançar (1 ação, 2, ou começar o longo), soltar o encanto, beber
            feitas += magia.acoes(ac) - 1
            if not (ac[0] == 'lanca' and S.get('unicas') and unica_luta.vai_lancar(S, f, ac)): magia.faz(S, f, ac)      # (a parte 10) 'inimigo_lanca': a única que cala
            if f.get('canaliza'): _fim(S); break               # quem começou a canalizar não faz mais nada neste turno
        elif ac[0] == 'unica': pula = unica_luta.faz(S, f, ac); feitas += pula      # (a parte 10) a única: as ações a mais que ela gasta
        elif ac[0] == 'atar': _ata(S, f, ac[1])                 # (fase 1b) atar: corta o filete mais forte (em si ou num aliado colado)
        elif ac[0] == 'animar': _anima(S, f)                   # (fase 1b) o Escudo que Conta
        elif ac[0] == 'sede': _sede(S, f)                       # (fase 5a) a Sede acorda
        elif ac[0] == 'hab' and ac[1] in habilidade.H.ARTES: pula = habilidade.arte_acoes_a_mais(S, f, ac); feitas += pula; habilidade.faz(S, f, ac)      # (a etapa 310) as Artes
        elif ac[0] == 'hab': habilidade.faz(S, f, ac)          # (fase 2) o Brado, o Rito de Veia, a Mira Firme, o Ferro em Brasa, o Sopro de Volta
        elif ac[0] == 'dobrar': _dobra(S, f)                    # (fase 3) a Voz que Dobra
        elif ac[0] == 'puxar': _puxa(S, f, ac[1])               # (fase 3) as Mãos que Puxam
        elif S.get('var') and G.algum('luta.acao', S, f, ac):      # (variedade) a ação de um módulo; a que custa mais de uma põe f['var_mais'] = as outras: o que não cabe neste turno se paga no que vem (a ação a mais do esforço fica)
            q = f.pop('var_mais', 0); pula = max(0, min(q, resta, base - feitas)); feitas += pula      # (variedade)
            if q > pula: f['var_deve'] = f.get('var_deve', 0) + q - pula      # (variedade)
        if f.get('_uni_mais'): q = f.pop('_uni_mais'); custos[i_ + 1:i_ + 1] = [1] * q; base += q; resta += q; da_unica += q
        if S.get('var') and f.pop('_livre', None): custos[i_ + 1:i_ + 1] = [1]; base += 1; resta += 1      # (variedade) mexer na coisa do cenário não custa o golpe
        _fim(S)
        if ac[0] == 'hab' and (f.get('ponta') or {}).get('k') == ac[1]: break      # (a etapa 310) a Guarda e o Muro de Pontas levam o resto do turno (nem a ação a mais do esforço)
    if f.get('peso') and not f['golpeou_t'] and f['estado'] == 'pe':      # (fase 3) o Peso da Mão: um turno inteiro sem golpear tira todos
        f['peso'] = 0; diz(S, f"  a mão de {f['nome']} esfria: o turno sem golpe tira o Peso")
    elif f.get('peso') and f['estado'] == 'pe' and f.get('peso_t') != f['turnos_n'] and TD.PESO.get('decai'):      # (o conserto da fase 3) golpeou sem acertar técnica de dano: cai um peso
        f['peso'] = max(0, f['peso'] - TD.PESO['decai']); diz(S, f"  a mão de {f['nome']} esfria um pouco: o turno sem técnica de dano tira um peso ({f['peso']})")
    if f.get('dons') and _raro(f) == 'folego_mula' and 0 < f['fol'] <= TD.FOLEGO_MULA: f['raro_fez'] = True      # (fase 3) o Fôlego de Mula decidiu: sem ele, estaria sem fôlego
    if f['perdidos'] is not None:                             # (fase 1b) os últimos turnos (ninguém perde mais de 1 em cada 3) e a cabeça firme, que conta os turnos em que ele age
        f['perdidos'] = (f['perdidos'] + [perdeu])[-(TE.JANELA_TURNOS - 1):]
        if S.get('mede_turnos') is not None: S['mede_turnos'].setdefault(f['nome'], []).append(perdeu)
        if not perdeu and f['firme_cabeca'] > 0: f['firme_cabeca'] -= 1
        if f['desforra']: f['desforra'] = {k: v for k, v in f['desforra'].items() if v > f['turnos_n']}
    if mg: magia.fim_turno(S, f)
    elif S.get('artes'): habilidade.novas.fim_turno(S, f)      # (a equipe, novas) preso pelo Agarrão numa luta sem magia: ele se solta no fim do turno dele
    if f.get('bicho'): _turno_do_bicho(S, f, fim=True)
    if f['fol'] > 0: f['avisou_fol'] = False
    elif f['estado'] == 'pe' and f.get('controla') and not f.get('avisou_fol'): f['avisou_fol'] = True; _para(S, f, f"{f['nome']} está sem fôlego")
    hx = f.pop('_hora_extra', None) if mg else None
    if hx is not None and f['estado'] == 'pe' and not S['fim']:      # (fase 5b) A HORA PARADA: quem a lançou age de novo, um turno inteiro (e `hx` ações a mais nele), logo depois deste
        diz(S, f"  (a hora parada: {f['nome']} age de novo)"); f['_hora_mais'] = hx; _turno(S, f)


def _arrancada(S, f):
    """a Arrancada (na arma em uso ou numa fonte inteira): uma ação a mais na primeira rodada"""
    return bool((arma_de(S, f).get('efeitos') or {}).get('arrancada') or efeito(S, f, 'arrancada'))


def _filetes_rodada(f): return sum(x[0] for x in f['filetes']) + (f['sangra'][0] if f['sangra'] else 0)
def _ataveis_rodada(f):
    """o sangue por rodada que atar pode cortar: a ferida e os filetes que se atam (os da Sangria Lendária para cima não se atam). Contando os que não se atam, quem o jogador não
    comanda escolhia atar sem ter o que atar, ação após ação, e ficava parado enquanto o filete durasse"""
    return sum(x[0] for x in f['filetes'] if not x[3]) + (f['sangra'][0] if f['sangra'] else 0)


def _ata(S, f, nome):
    """ATAR (3.3; a ordem `atar [ALIADO]`): 1 ação, em si ou num aliado colado: corta o filete mais forte (o da ferida, ou um dos efeitos; o da Sangria Lendária não se ata)"""
    if S.get('hab') and habilidade.tem(f, 'estanca'): habilidade.ata(S, f, nome); return      # (fase 2) a MÃO QUE ESTANCA: corta mais filetes e cura (do Mestre, firma o caído colado)
    o = por_nome(S, nome) if nome else f
    if not o or o['estado'] != 'pe' or o['lado'] != f['lado'] or dist(f, o) > 1: o = f
    cands = [('ferida', f_) for f_ in ([o['sangra']] if o['sangra'] else [])] + [('efeito', x) for x in o['filetes'] if not x[3]]
    if not cands: diz(S, f"  {f['nome']} {'se ata' if o is f else 'ata ' + o['nome']}, mas não há filete que se ate"); return
    qual, x = max(cands, key=lambda c: c[1][0]); _conta(S, 'atar')
    if qual == 'ferida': o['sangra'] = None; o.pop('queimando', None)
    else: o['filetes'].remove(x)
    if _vicio(f, 'atadura_firme'):                          # (fase 3) a atadura firme (o vício da cura): corta 1 filete a mais
        mais = [('ferida', o['sangra'])] if o['sangra'] else [] ; mais += [('efeito', y) for y in o['filetes'] if not y[3]]
        if mais:
            q2, y2 = max(mais, key=lambda c: c[1][0])
            if q2 == 'ferida': o['sangra'] = None; o.pop('queimando', None)
            else: o['filetes'].remove(y2)
    diz(S, f"  {f['nome']} {'se ata' if o is f else 'ata ' + o['nome']}: corta o filete de {x[0]} por rodada" + (f" ({_filetes_rodada(o)} ainda por rodada)" if _filetes_rodada(o) else ''))


def _anima(S, f):
    """o ESCUDO QUE CONTA (1 ação, uma vez por luta; a ordem `animar`): os aliados a 2 casas descem um degrau do medo e ganham +2 na coragem até o fim da luta"""
    if not efeito(S, f, 'escudo_que_conta') or 'escudo_que_conta' in f['usou']: diz(S, f"  {f['nome']} ergue o escudo, mas ele já contou nesta luta"); return
    f['usou'].append('escudo_que_conta'); toca = []
    for o in de_pe(S, f['lado']):
        if dist(f, o) > TE.ESCUDO_CONTA['casas']: continue
        o['coragem_escudo'] = TE.ESCUDO_CONTA['coragem']
        if o.get('acuado'): o['acuado'] = False; toca.append(f"{o['nome']} sai do acuado")
        elif o['abalado']: o['abalado'] = False; toca.append(f"{o['nome']} se firma")
    _conta(S, 'escudo_que_conta')
    diz(S, f"  {f['nome']} ergue o escudo que conta: +{TE.ESCUDO_CONTA['coragem']} na coragem dos seus a {TE.ESCUDO_CONTA['casas']} casas" + (f" ({'; '.join(toca)})" if toca else ''))



# ---------- (a parte 2, fase 5a) AS PEÇAS DO MUNDO: os poderes de lenda, a Sede, o vidro (só na luta em que alguém os traz: S['lenda']) ----------
def _ld(f, tema): return f.get('lenda') == 'lenda_' + tema


def _sede(S, f):
    """A SEDE (4.6; a ordem `sede`, 1 ação, uma vez por luta): +50% de dano até o fim da luta (PEÇAS); a luta que volta ao estado anda um passo da maldição dela"""
    if not f.get('sede_arma') or f.get('sede_acesa'): diz(S, f"  {f['nome']} chama a Sede, mas ela já acordou nesta luta"); return
    f['sede_acesa'] = S['r']; _conta(S, 'sede')
    diz(S, f"  ✦ a Sede acorda na mão de {f['nome']}: +{round(100 * TPC.SEDE['dano'])}% de dano até o fim da luta")


def _parte_vidro(S, e):
    """A PEÇA DE VIDRO (4.6): o dono caiu: cada peça de vidro que ele veste se parte (durabilidade 0), e o efeito de vidro some (ato.luta_fecha o tira da peça)"""
    for k in e.get('vidros') or []:
        it = S['itens'].get(k)
        if not it or k in (e.get('vidros_partidos') or []): continue
        it['dur'][0] = 0; e.setdefault('vidros_partidos', []).append(k); _conta(S, 'vidro_partiu')
        diz(S, f"    ✧ {it['nome']} se parte como vidro: o efeito dela some")


def _voto(S, e):
    """O VOTO QUE SEGURA (a lenda do Juramento): uma vez por luta, o golpe de quem o dono jurou que o derrubaria o deixa com uma fração do PV (tabelas_pecas: 75%; não gasta o salvamento do dia)"""
    x = TPC.LENDAS['lenda_juramento']
    if e['estado'] != 'pe' or e['fx_usos'].get('lenda_juramento', 0) >= x['usos']: return False
    a = por_nome(S, e.get('agressor') or '')
    if not a or not ((a.get('id') and a['id'] in (e.get('jurados') or ())) or a['nome'] in (e.get('jurados') or ())): return False
    e['fx_usos']['lenda_juramento'] = e['fx_usos'].get('lenda_juramento', 0) + 1; e['pv'] = max(1, int(e['pvmax'] * x['fracao'])); _conta(S, 'lenda_juramento')
    diz(S, f"    ✦ {e['nome']} não cai diante de {a['nome']}: o voto o segura ({e['pv']}/{e['pvmax']})")
    return True


def _ninguem_passa(S, e):
    """NINGUÉM PASSA (a lenda do Rei Velho): o golpe em quem o dono guarda, colado a ele, vai no dono, sem gastar a reação"""
    todos = TPC.LENDAS['lenda_rei']['todos']                 # (todos: o dono guarda cada aliado colado a ele, não só o que ele guarda pela ordem)
    g = next((x for x in de_pe(S, e['lado']) if x is not e and (todos or x.get('guarda') == e['nome']) and _ld(x, 'rei') and dist(x, e) <= TPC.LENDAS['lenda_rei']['casas']), None)
    if not g: return e
    diz(S, f"  {g['nome']} se põe na frente de {e['nome']} (ninguém passa)"); _conta(S, 'lenda_rei')
    return g


def _lenda_feriu(S, a, e, w, dano, pc, vestida, extra):
    """o golpe do dono do poder tirou PV: o frio que prende (exposto e preso), o fogo que pula (a Brasa e o pulo), o silêncio (ata e cala)"""
    if e['estado'] != 'pe': return
    if _ld(a, 'inverno'):
        _prazo(S, e, 'exposto', TPC.LENDAS['lenda_inverno']['rodadas'])
        if not e['preso']: e['preso'] = True; e['preso_lenda'] = True; diz(S, f"    o frio prende {e['nome']}")
    elif _ld(a, 'cinzas') and not tem(e, 'imaterial'):
        q = max(1, int(dano * TPC.LENDAS['lenda_cinzas']['fracao']))
        _filete(S, e, q, TE.BRASA[1], 'fogo', soma=True)
        pulo = [o for o in inimigos(S, a) if o is not e and dist(o, e) <= 1]
        for o in pulo: _filete(S, o, q, TE.BRASA[1], 'fogo', soma=True)
        if pulo: diz(S, f"    o fogo pula de {e['nome']} para {', '.join(o['nome'] for o in pulo)}"); _conta(S, 'lenda_cinzas', len(pulo))
    elif _ld(a, 'silencio'):
        if S.get('magia') and (e.get('mana_max') or 0) > 0 and not (w.get('efeitos') or {}).get('atar'): _carga(S, e, w, 'mana', TE.ATAR_CARGA, pc, vestida, extra)
        e['calado'] = S['r'] + TPC.LENDAS['lenda_silencio']['rodadas'] - 1; e['calado_no'] = True
        if S.get('magia') and TPC.LENDAS['lenda_silencio']['desfaz'] and e.get('feiticos'):        # o silêncio desfaz a voz: o escudo de feitiço do ferido cai, o que ele canalizava se perde,
            st = e.get('est') or {}; sa = a.get('est') or {}                                        # e o dono se solta do que o prendia ou cegava por feitiço
            if st.pop('guardado', None): diz(S, f"    o silêncio desfaz o escudo de {e['nome']}")
            if e.get('canaliza'): magia.perde(S, e, 'sem teste')
            for k in ('preso', 'cego'):
                if sa.pop(k, None): diz(S, f"    o silêncio solta {a['nome']} ({k})")


def _calado(S, f):
    """o calado (a lenda do Silêncio) não lança: até o fim da rodada seguinte ao golpe, e enquanto o nó o ata"""
    if f.get('calado', -1) >= S['r'] or bool(f.get('calado_no') and (f.get('est') or {}).get('no')): return True
    c = TPC.LENDAS['lenda_silencio']['colado']                # e o silêncio em volta do dono: colado a ele, ninguém lança
    return bool(c) and any(_ld(o, 'silencio') and dist(o, f) <= c for o in de_pe(S, outro(f['lado'])))


def _volta_mare(S, a, e, w, livre):
    """A VOLTA DA MARÉ: uma vez por rodada, o dono ferido de perto dá um golpe de graça em quem o feriu"""
    mr = e.get('mare_r') or [0, 0]
    if livre == 'a volta da maré' or w['distancia'] or w.get('area') or e['estado'] != 'pe' or a['estado'] != 'pe' or S['fim'] or (mr[0] == S['r'] and mr[1] >= TPC.LENDAS['lenda_mare']['vezes']): return
    we = arma_de(S, e)
    if we['distancia'] or dist(a, e) > max(1, we['alcance']): return
    e['mare_r'] = [S['r'], (mr[1] + 1) if mr[0] == S['r'] else 1]; _conta(S, 'lenda_mare')
    golpe(S, e, a, we, livre='a volta da maré')


def _sete(S, a, w, r):
    """OS SETE DE UMA VEZ: tantas vezes por luta, o golpe que acerta pega também cada outro inimigo colado, com o dano inteiro"""
    if w['distancia'] or a['estado'] != 'pe' or S['fim'] or a['fx_usos'].get('lenda_sete', 0) >= TPC.LENDAS['lenda_sete']['usos']: return
    outros = [o for o in inimigos(S, a) if o is not r['e'] and dist(a, o) <= 1]
    if not outros: return
    a['fx_usos']['lenda_sete'] = a['fx_usos'].get('lenda_sete', 0) + 1; _conta(S, 'lenda_sete')
    for o in outros:
        if o['estado'] == 'pe' and a['estado'] == 'pe' and not S['fim']: golpe(S, a, o, w, livre='os sete', extra=True)


def _lendas_rodada(S):
    """o começo da rodada: a primeira luz tira os aliados do dono (a 2 casas) do abalado e do acuado; o frio que prende solta quem já não está exposto"""
    for d in de_pe(S):
        if _ld(d, 'aurora'):
            for o in de_pe(S, d['lado']):
                if dist(d, o) <= TPC.LENDAS['lenda_aurora']['casas'] and (o['abalado'] or o.get('acuado')): o['abalado'] = False; o['acuado'] = False
    if TPC.LENDAS['lenda_cinzas']['contagio']:                 # o fogo que pula: o fogo de quem tem a lenda pula, no começo da rodada, de cada queimado aos colados dele que não queimam
        for d in [x for x in de_pe(S) if _ld(x, 'cinzas')]:
            queimam = [o for o in inimigos(S, d) if any(x[2] == 'fogo' for x in o['filetes'])]
            for o in queimam:
                fx_ = max((x for x in o['filetes'] if x[2] == 'fogo'), key=lambda x: x[0])
                for v in [v for v in inimigos(S, d) if v is not o and dist(v, o) <= 1 and not any(x[2] == 'fogo' for x in v['filetes'])]:
                    _filete(S, v, fx_[0], TE.BRASA[1], 'fogo', soma=True); _conta(S, 'lenda_cinzas')
    for f in S['L']:
        if f.get('preso_lenda') and f['exposto'] < S['r']:
            f.pop('preso_lenda')
            if not any(p == 'pernas' and g for p, g in f['feridas']): f['preso'] = False


def _fim(S):
    if S['fim']: return
    if S.get('duelo') and _duelo().fim(S): return             # (a equipe, duelo) o fim é o da regra: a metade do PV, a queda, a arma baixada
    a, b = de_pe(S, 'A'), de_pe(S, 'B')
    if not a and not b: S['fim'] = 'ninguém'
    elif not a: S['fim'] = 'B'
    elif not b: S['fim'] = 'A'
    if S['fim'] and S.get('unicas'): unica_luta.fim_luta(S)      # (a parte 10) o que ficou por conta se paga


def _abre_rodada(S):
    S['r'] += 1; S['dano_r'] = 0; S['houve_parada'] = False; diz(S, f"— RODADA {S['r']} —")
    if S['r'] == 1:                                         # o que APAVORA: quem começa a luta contra ele testa a coragem
        for lado in 'AB':
            ap = [b for b in de_pe(S, lado) if tem(b, 'apavora')]
            if ap:
                cd = max(b.get('pavor') or TB.PAVOR for b in ap)       # o pavor do dragão jovem é mais alto que o dos outros (tabelas_dragoes.PAVOR)
                for o in de_pe(S, outro(lado)): _moral(S, o, 'pavor', cd_pavor=cd)
        for d in de_pe(S):                                  # (fase 1b) o TEMÍVEL: quem começa a luta contra o dono testa a coragem (uma fonte nova de medo: testa no fim da rodada, junto das outras)
            tv = efeito(S, d, 'temivel')
            if not tv and d.get('classe'): tv = d['classe'].get('temivel')      # (fase 4) o Nome Temido da Lâmina-Mor
            if tv:
                for o in inimigos(S, d): o['medo_fontes'][f"temivel:{d['nome']}"] = tv
    if S.get('unicas'): unica_luta.rodada(S)                  # (a parte 10) 'luta_comeca' e 'rodada_vira'
    if S.get('lenda'): _lendas_rodada(S)                     # (fase 5a) a primeira luz firma os seus; o frio que prende solta quem não está mais exposto
    if S.get('var'): G.avisa('luta.abre', S) if S['r'] == 1 else None; G.avisa('luta.rodada', S)      # (variedade)
    vivos = de_pe(S)
    for f in S['L']: f['golpeado'] = []
    for f in vivos: f['ini'] = sum(d20x()) + sum(d20x()) + d4_de(f, 'Percepção') + f['percep_b'] + f['agil_b'] + f['ini_mod'] + da_mao(S, f, 'ini') + (TB.BOTE['ini'] if S['r'] == 1 and tem(f, 'bote') else 0)
    S['fila'] = [f['nome'] for f in sorted(vivos, key=lambda f: -f['ini'])]


def _fecha_rodada(S):
    if S['fechada'] == S['r']: return
    S['fechada'] = S['r']
    if S.get('unicas'): unica_luta.fim_rodada(S)
    for f in S['L']:                                        # o sangue e a vida por um fio
        if f['estado'] == 'pe' and f['sangra']:
            q = f['sangra'][0]; f['pv'] -= q; f['sangra'][1] -= 1; S['dano_r'] += q / f['pvmax']
            if f.get('funda') is None: f['funda'] = 0           # o sangue conta como ferida Comum
            if f['sangra'][1] <= 0: f['sangra'] = None
            qu = 'queima' if f.get('queimando') else 'sangra'
            if not f['sangra']: f.pop('queimando', None)
            diz(S, f"  {f['nome']} {qu} {q} ({max(f['pv'], 0)}/{f['pvmax']})")       # o que o sangue tira fica escrito: a conta dos golpes fecha com o quadro
            if f['pv'] <= 0 and not _salva(S, f): diz(S, f"  {f['nome']} {qu} até cair"); _cai(S, f, 0)
        elif f['estado'] == 'caido' and max(f['morte']) < 3:
            ok = D.d(20) + (unica_luta.vida(S, f) if S.get('unicas') else 0) + habilidade.teima(f) >= T.MORTE_CD; f['morte'][0 if ok else 1] += 1
            if f['morte'][1] >= 3: f['estado'] = 'morto'; diz(S, f"  ☠ {f['nome']} morre no chão"); _para(S, f, f"{f['nome']} morreu no chão"); G.avisa('luta.caiu', S, f) if S.get('var') else None      # (variedade)
    for f in S['L']:                                        # (fase 1b) OS FILETES dos efeitos (a Sangria, a Brasa): cada um tira o seu tanto por rodada, pelo seu prazo; a água apaga o fogo
        if f['estado'] != 'pe' or not f['filetes']: continue
        if ('água' in S['tempo'] or any(v.get('poe') == 'chuva' for v in (S.get('campo') or {}).values())) and any(x[2] == 'fogo' for x in f['filetes']): f['filetes'] = [x for x in f['filetes'] if x[2] != 'fogo']; diz(S, f"  a água apaga o fogo em {f['nome']}")
        if not f['filetes']: continue
        q = sum(x[0] for x in f['filetes']); fogo = all(x[2] == 'fogo' for x in f['filetes'])
        for x in f['filetes']: x[1] -= 1
        f['filetes'] = [x for x in f['filetes'] if x[1] > 0]; f['pv'] -= q; S['dano_r'] += q / f['pvmax']
        if f.get('funda') is None: f['funda'] = 0
        diz(S, f"  {f['nome']} {'queima' if fogo else 'sangra'} {q} pelos filetes ({max(f['pv'], 0)}/{f['pvmax']})"); _conta(S, 'filetes_pv', q)
        if f['pv'] <= 0 and not _salva(S, f): diz(S, f"  {f['nome']} {'queima' if fogo else 'sangra'} até cair"); _cai(S, f, 0)
    for f in S['L']:                                        # o veneno
        if f['estado'] == 'pe' and f.get('veneno'):
            q = f['veneno'][0]; f['pv'] -= q; f['veneno'][1] -= 1; S['dano_r'] += q / f['pvmax']
            if f.get('funda') is None: f['funda'] = 0           # o veneno também
            if f['veneno'][1] <= 0: f['veneno'] = None
            diz(S, f"  {f['nome']} perde {q} para o veneno ({max(f['pv'], 0)}/{f['pvmax']})")      # como o sangue: o que o veneno tira fica escrito
            if f['pv'] <= 0 and not _salva(S, f): diz(S, f"  {f['nome']} cai pelo veneno"); _cai(S, f, 0)
    for f in de_pe(S):                                      # (fase 1b) a REGENERA: do PV máximo por rodada, no teto da cura do dia
        rg = efeito(S, f, 'regenera')
        if rg and f['pv'] < f['pvmax']:
            teto = max(0, int(f['pvmax'] * T.CURA_TETO) - f.get('curado', 0)); g = min(f['pvmax'] - f['pv'], teto, max(1, int(f['pvmax'] * rg))); g = _cura(S, f, g, f, 'peça', 'regenera', teto)      # (variedade)
            if g > 0: f['pv'] += g; f['curado'] = f.get('curado', 0) + g; S['dano_r'] -= g / f['pvmax']; diz(S, f"  {f['nome']} se refaz (a Regenera: +{g}: {f['pv']}/{f['pvmax']})"); _conta(S, 'regenera', g)
    if S.get('magia'): magia.fecha_rodada(S)                # a seiva, os prazos que contam em rodadas, o campo de quem caiu, a fase do chefe
    if S.get('hab'): habilidade.fecha_rodada(S)              # (fase 2) a Sanha sem sangue perde metade; a pilha da Mão que Estanca quebra
    if S.get('ceu'): __import__('ceu').fecha_rodada(S)       # (a equipe, céu) o freio: a neblina abre, o chão pisado vira lama
    if S.get('var'): G.avisa('luta.fecha_rodada', S)      # (variedade)
    for f in S['L']:                                        # (fase 1b) AS FONTES NOVAS DE MEDO testam juntas: um teste por alvo por rodada, contra a maior CD, +1 por fonte a mais (até +2)
        fs = f['medo_fontes']
        if not fs: continue
        f['medo_fontes'] = {}
        if f['estado'] != 'pe': continue
        cds = sorted(fs.values(), reverse=True); _moral(S, f, 'medo_peca', cd=cds[0] + min(TE.MEDO_MAIS_MAX, TE.MEDO_MAIS * (len(cds) - 1)))
    for f in de_pe(S):                                      # (fase 1b) o acuado desce a abalado depois de 2 rodadas sem susto novo
        if f.get('acuado') and S['r'] - f['susto_r'] >= TE.ACUADO_DESCE: f['acuado'] = False; diz(S, f"  {f['nome']} se recompõe um pouco: de acuado a abalado")
    for f in de_pe(S):                                      # a retirada: quem recua e ficou longe de todo inimigo de pé saiu da luta
        ini = inimigos(S, f)                                # SEM INIMIGO DE PÉ NÃO HÁ RETIRADA: a luta acabou, e quem recuava ficou com o campo como os outros
        if _ordem_de(S, f) == 'recuar' and ini and not S['fim'] and all(dist(f, e) >= (habilidade.retirada(S, f) if S.get('hab') else T.RETIRADA) for e in ini):
            if f.get('jura_pende'): f['jura_quebrou'] = f.pop('jura_pende')      # (o conserto da fase 3) saiu da luta recuando: o "quebro" aconteceu
            f['estado'] = 'saiu'; diz(S, f"  {f['nome']} SAI DA LUTA"); _para(S, f, f"{f['nome']} saiu da luta")
    _fim(S)
    if S.get('masmorra') and not S['fim'] and __import__('sombra').volta_para_dentro(S): S['fim'] = 'impasse'; diz(S, '  Os mortos param na porta, não alcançam mais ninguém, e voltam para a sala: a luta acaba aqui.')      # (a equipe, sombra) quem atira de fora não os tem de alvo parado
    S['sem_dano'] = 0 if S['dano_r'] >= T.IMPASSE_MIN else S['sem_dano'] + 1
    if S['sem_dano'] >= T.IMPASSE and not S['fim']:
        S['fim'] = 'impasse'; diz(S, f"  IMPASSE: {T.IMPASSE} rodadas em que ninguém feriu ninguém de verdade. Os dois lados se separam.")
    S['sem_parada'] = 0 if S['houve_parada'] else S['sem_parada'] + 1
    if S['sem_parada'] >= 3 and not S['fim']: S['paradas'].append('três rodadas sem novidade'); S['sem_parada'] = 0


def passo(S):
    """o turno de UM lutador (abre a rodada se for o caso, e a fecha depois do último)"""
    if _rendem(S): return                                   # (a conferência do Dia 59) a ordem de render-se, antes de qualquer um agir
    if S.get('duelo') and _duelo().responde(S): return        # (a equipe, duelo) parado à espera do `parar` ou do `seguir`: ninguém age antes da resposta
    if not S['fila']: _abre_rodada(S)
    if (S.get('foge') or S.get('foge_deve')) and __import__('leitura').foge(S): return      # (a equipe, leitura) a ordem `fugir` vale já, antes de qualquer um agir
    f = por_nome(S, S['fila'].pop(0))
    if S['r'] == 1 and S['surpresa'] == f['lado'] and _raro(f) == 'sono_lebre' and f['estado'] == 'pe' and not f.get('sono_viu'):      # (fase 3) o SONO DE LEBRE: nunca é surpreendido
        f['sono_viu'] = True; f['raro_fez'] = True; diz(S, f"  {f['nome']} não foi pego dormindo (o Sono de Lebre): age na primeira rodada")
    if f['estado'] == 'pe' and not S['fim'] and not (S['r'] == 1 and S['surpresa'] == f['lado'] and not f.get('sono_viu')):
        _turno(S, f)
        for c in S['L']:                                    # quem o jogador comanda passou de metade ou de um quarto do PV?
            if c.get('controla') and c['estado'] == 'pe':
                for lim in (0.5, 0.25):
                    if c['pv_visto'] >= c['pvmax'] * lim > c['pv']: _para(S, c, f"{c['nome']} está abaixo de {int(lim * 100)}% do PV")
                if S.get('duelo'): _duelo().a_meio(S, c)    # (a equipe, leitura) o duelo acaba na metade do PV: sem isto, quem o jogava mandava uma vez só
                c['pv_visto'] = c['pv']
    __import__('leitura').abriu(S)                          # (a equipe, leitura) A ABERTA: um deles foi ao chão, ficou tonto, preso ou sem fôlego perto dos seus (não rola nem escreve: só para)
    if not S['fila'] or S['fim']: S['fila'] = []; _fecha_rodada(S); S.get('var') and __import__('leitura').fechou(S)      # (variedade) fechou


def rodada(S):
    """uma rodada inteira, sem parar (o simulador e as provas usam)"""
    passo(S)
    while S['fila']: passo(S)


def _fecha_luta(S):
    """o fim: quem caiu do lado que ficou com o campo é estancado pelos seus; os outros rolam até o fim"""
    if S.get('luta_fechada'): return
    S['luta_fechada'] = True
    if S.get('var'): _rea('fim', S)      # (variedade) devolve o que o estado guardou, desfaz o que não sai da luta
    if S.get('magia'): magia.fecha_luta(S)
    costura = {pc['item'] for f in S['L'] if _vicio(f, 'costura_dupla') for pc in f['partes'].values() if pc.get('material') == 'couro'}     # (fase 3) a costura dupla: o couro que ele veste não gasta na luta
    for k in S['usadas']:                                   # o uso: toda peça que entrou na luta perde 1 (menos a que não quebra e a que já quebrou)
        it = S['itens'][k]
        if k in costura: continue
        if it['dur'][0] > 0 and not any(x.get('chave') == 'nao_quebra' for x in it.get('efeitos', [])): it['dur'][0] -= 1
    for f in S['L']:
        if f['estado'] == 'pe' and f.get('veneno'):         # o veneno que sobra corre depois da luta: deixa por um fio, mas sozinho não mata
            q = min(f['pv'] - 1, f['veneno'][0] * f['veneno'][1]); f['veneno'] = None
            if q > 0: f['pv'] -= q; diz(S, f"  {f['nome']} ainda perde {q} para o veneno depois da luta ({f['pv']}/{f['pvmax']})")
        if f['estado'] != 'caido': continue
        if f['lado'] == S['fim']: f['estavel'] = True; continue
        while max(f['morte']) < 3: f['morte'][0 if D.d(20) + habilidade.teima(f) >= T.MORTE_CD else 1] += 1      # (a equipe, catálogo) a Teima do caído
        if f['morte'][1] >= 3: f['estado'] = 'morto'; diz(S, f"  ☠ {f['nome']} não resiste aos ferimentos"); G.avisa('luta.caiu', S, f) if S.get('var') else None      # (variedade)
        else: f['estavel'] = True


def corre(S, interativo=False, maximo=T.MAX_RODADAS):
    """roda até acabar. Com interativo, devolve 'parada' antes da 1ª rodada e sempre que houver o que perguntar; a ordem volta por ordem()."""
    if interativo and not S['comecou']: S['comecou'] = True; return 'parada'
    S['comecou'] = True; S['paradas'] = []; volta = S.pop('vs_fim', None) if S.get('var') else None      # (variedade)
    if volta: S['fim'] = volta                              # (variedade) o luta.acaba já parou uma vez: agora fecha
    while not S['fim']:
        if not S['fila'] and S['r'] >= maximo: break
        passo(S)
        if interativo and S['paradas'] and not S['fim']: return 'parada'
    if not S['fim']: S['fim'] = 'empate'
    if S.get('var') and interativo and not volta and G.algum('luta.acaba', S): S['vs_fim'] = S['fim']; S['fim'] = None; return 'parada'      # (variedade) a última pergunta, antes de a luta fechar
    _fecha_luta(S)
    return 'fim'


def resultado(S):
    q = lambda est: [f['nome'] for f in S['L'] if f['estado'] == est]
    return dict(vencedor=S['fim'], rodadas=S['r'], mortos=q('morto'), caidos=q('caido'), fugiram=q('fugiu'), sairam=q('saiu'), presos=q('rendido'),
                feridas={f['nome']: f['feridas'][f.get('feridas_antes', 0):] for f in S['L'] if f['feridas'][f.get('feridas_antes', 0):]},      # só as feridas abertas NESTA luta (a que a pessoa já trazia não é notícia do fim)
                quebradas=[it.get('nome', k) for k, it in S['itens'].items() if it['dur'][0] <= 0 and it.get('nome') != 'as mãos'])


def resultado_diz(S):
    """o fim da luta numa linha, para a mesa (o resultado() é o mesmo, em registro, para os scripts)"""
    if S.get('duelo') and (d_ := _duelo().resultado(S)): return d_      # (a equipe, duelo) quem venceu, e por quê
    R = resultado(S); quem = dict(A='a casa fica com o campo', B='o outro lado fica com o campo', impasse='impasse: os dois lados se separam', empate='empate: ninguém fica com o campo').get(R['vencedor'], str(R['vencedor']))
    L = [f"{quem}, em {R['rodadas']} rodada{'s' if R['rodadas'] != 1 else ''}"]
    for k, nome in (('mortos', 'morreram'), ('caidos', 'caíram'), ('fugiram', 'fugiram'), ('sairam', 'saíram da luta'), ('presos', 'renderam-se')):
        if R[k]: L.append(f"{nome}: {', '.join(R[k])}")
    if R['feridas']: L.append('feridas: ' + '; '.join(f"{n} ({('; ' if any(g for _, g in fs) else ' e ').join(_parte(por_nome(S, n) or {}, p) + (', grave' if g else '') + (f', {k} vezes' if k > 1 else '') for (p, g), k in {tuple(x): fs.count(x) for x in fs}.items())})" for n, fs in R['feridas'].items()))
    if R['quebradas']: L.append('peças quebradas: ' + ', '.join(R['quebradas']))
    return ' · '.join(L)


def linha_1b(S, f):
    """(fase 1b) o que a base nova põe na linha do lutador no quadro: o acuado, a barra de carga de cada família (a mesa vê a do inimigo: "carga de cabeça 6/10"), o atordoado,
    a cabeça firme, o aberto, os filetes, o exposto, o amolecido e o Imortal já gasto. Quem não tem nada disso, nada (a linha de hoje sai igual)."""
    L_ = []
    if f.get('acuado'): L_.append('ACUADO (não avança)')
    for k in TE.FAMILIAS:
        if f['barra'][k]: L_.append(f"carga de {TE.FAMILIA_DIZ[k]} {f['barra'][k]}/{resistencia(S, f, k):g}".replace('.', ','))
    if f['perde_turno']: L_.append('ATORDOADO: perde o próximo turno')
    if S.get('var') and f.get('var_deve'): L_.append(f"acaba o que começou: no próximo turno perde {_acoes(f['var_deve'])}")      # (variedade)
    if f['firme_cabeca'] > 0 and S.get('carga_cabeca'): L_.append(f"cabeça firme ({f['firme_cabeca']} turno{'s' if f['firme_cabeca'] > 1 else ''})")
    if f['aberto'] >= S['r']: L_.append('aberto (−4 na Defesa)')
    if f['filetes']: L_.append(f"filetes ({len(f['filetes'])}: {sum(x[0] for x in f['filetes'])} por rodada)")
    if f['exposto'] >= S['r']: L_.append('exposto (+50% no dano que leva)')
    if f['amolecido'] >= S['r']: L_.append('amolecido (−25% no dano que faz)')
    if f['fx_usos'].get('imortal'): L_.append('o Imortal já segurou hoje')
    if S.get('var'): L_ += G.junta('luta.linha', S, f)      # (variedade)
    return ''.join(' · ' + x for x in L_)


def situacao(S):
    """o quadro que o jogador vê quando a luta para"""
    lado = dict(A='a casa', B='o outro lado'); lg = S['lugar'] or {}
    lugar = [x for x in ([f"corredor de {lg['largura']}" if lg.get('largura') else ''] + [f"{lado.get(lg[k], lg[k])} {txt}" for k, txt in (('alto', 'no alto'), ('cobertura', 'com cobertura'), ('sem_saida', 'sem saída')) if lg.get(k)]) if x]
    lugar += [f'{k}: {v}' for k, v in lg.items() if k not in ('largura', 'alto', 'cobertura', 'sem_saida')]
    if S.get('var'): lugar += G.junta('luta.lugar', S)      # (variedade)
    L = [f"RODADA {S['r']} · " + ' · '.join(S['tempo'] or ['tempo limpo']) + (f" · lugar: {', '.join(lugar)}" if lugar else '')]
    if S.get('duelo'): L.append(_duelo().quadro(S))            # (a equipe, duelo) o que acaba este duelo, ou a pergunta que o parou
    if S.get('desafeto') and (not S.get('var') or S['desafeto'].get('diz') or S['desafeto'].get('medo')): L.append(__import__('desafeto').quadro(S))      # (a equipe, duelo) quem voltou para cobrar
    for lado, nome in (('A', 'A CASA'), ('B', 'O OUTRO LADO')):
        L.append(nome + ':')
        for f in S['L']:
            if f['lado'] != lado: continue
            oa = _oa(f); est = dict(pe='no chão' if f['chao'] else 'de pé', caido='CAIU', morto='MORREU', fugiu='fugiu', rendido='rendeu-se', saiu='saiu')[f['estado']]
            fer = ', '.join(_parte(f, p) + (' (grave)' if g else '') for p, g in f['feridas']); fv, fm = _fol_visto(f)      # (a conferência do Dia 59) o fôlego sem o dom escondido
            L.append(f"  {f['nome']:<22} {est:<8} PV {max(f['pv'], 0):>4}/{f['pvmax']:<4} fôlego {fv:>2}/{fm:<2} casa {f['x']:>3}"
                     + (f" · feridas: {fer}" if fer else '') + (f" · sangrando ({f['sangra'][0]} por rodada)" if f['sangra'] and f['estado'] == 'pe' else '')
                     + (' · fraquejou' if f['abalado'] else '') + (' · no chão' if f['chao'] and f['estado'] != 'pe' else '') + (' · sem a arma' if f['sem_arma'] else '') + (' · perna presa: não sai do lugar' if f['preso'] and f['estado'] == 'pe' else '')
                     + (f" · com veneno ({f['veneno'][0]} por rodada)" if f.get('veneno') and f['estado'] == 'pe' else '') + (f" · {f['agarrado']} não solta" if f['estado'] == 'pe' and _agarrado(S, f) else '')
                     + (f" · bicho {f['tamanho']}" + (', no ar' if f['estado'] == 'pe' and _no_ar(S, f) else '') + (', encurralad' + oa.lower() if f.get('encurralado') else '') if f.get('bicho') else '')
                     + (linha_1b(S, f) if f['estado'] == 'pe' else '') + TB.contrai((magia.linha(S, f) if S.get('magia') else '') + (habilidade.linha(S, f) if S.get('hab') else '')) + (unica_luta.linha(S, f) if S.get('unicas') else ''))
    if S.get('magia') and magia.campo(S): L.append(magia.campo(S))
    if S['r'] == 0 and S['avisos']: L.append('AVISOS: ' + ' · '.join(__import__('leitura').avisos(S)))      # (a equipe, leitura) os do mesmo lado com a mesma falta, numa frase só
    if S['paradas']: L.append('PAROU PORQUE: ' + ' · '.join(__import__('leitura').paradas_diz(S)))      # (variedade) sem repetir
    if S.get('boca'): L += __import__('sombra').diz_boca(S)      # (a equipe, sombra) quem segura a boca da escada, e as palavras que soltam
    if any(f.get('controla') and f['lado'] == 'A' and f['estado'] == 'pe' for f in S['L']) and not S.get('fim'):      # (a etapa 310, a parte 7) AS ORDENS DE AGORA de quem o jogador comanda (nada rola)
        import leitura; L += leitura.linhas(S, L)           # (a equipe, leitura) o que eles vão fazer, as ordens com a conta, no tamanho do celular (a tabela inteira de cada coisa segue no agora.linhas)
    return '\n'.join(L)


# ---------- o simulador (o banco de provas usa) ----------
def duelos(faz_a, faz_b, n=1000, **kw):
    """n lutas entre os lados que faz_a() e faz_b() montam. Devolve (% de vitória de A, mediana de rodadas)."""
    va = 0; rs = []
    for _ in range(n):
        S = nova(faz_a(), faz_b(), quieto=True, **kw); corre(S)
        va += 1 if S['fim'] == 'A' else 0 if S['fim'] == 'B' else 0.5; rs.append(S['r'])
    rs.sort()
    return round(100 * va / n), rs[len(rs) // 2]


# ---------- a luta de verdade: o cenário, o arquivo da luta e as ordens ----------
def cenario(arq):
    """monta a luta de um arquivo de cenário: {"inicio","lugar","tempo","surpresa","A":[pessoa...],"B":[pessoa...]}
    pessoa = {"nome","nivel", "molde"?, "maestria"?, "atributos"?, "controla"?, "lider"?, "guarda"?, "moral"?, "linha"?, "feiticos"?, "tradicao"?, "tracos"?, "fases"?, "carga"?,
              "veste": {"arma", "arma2", "armadura", "elmo", "escudo", "pecas": [...], "foco", "amuleto"}}
    bicho  = {"bicho": "lobo", "nome"?: "lobo 1", "lider"?, "linha"?}     (a espécie inteira sai do tabelas_bichos.py; ou a pessoa que o bichos.bicho devolve)
    cada peça é o id de um item do Livro de Itens, ou o atalho ["espada","Raro"] (armadura: ["malha","Raro"] veste corpo e elmo; escudo: "Raro")."""
    from pessoas import padrao, veste
    from itens import carrega, cat_i
    C = json.load(open(arq, encoding='utf-8')); B = carrega()['itens']
    def peca(x, tipo):
        if x is None or x is False: return x
        if isinstance(x, str) and x in B: return B[x]
        if isinstance(x, str) and tipo != 'escudo': sys.exit(f'não há o item "{x}" no Livro de Itens (itens.py ver)')
        return cat_i(x) if tipo == 'escudo' else (x[0], cat_i(x[1]))
    def pessoa(d):
        d = dict(d)
        if isinstance(d.get('bicho'), str):
            import bichos
            esp = d.pop('bicho'); d.pop('nivel', None); return bichos.bicho(esp, **d)
        v = d.pop('veste', {})
        ruins = [k for k in v if k not in ('arma', 'arma2', 'armadura', 'elmo', 'escudo', 'pecas', 'foco', 'amuleto')]
        if ruins: sys.exit(f'{d.get("nome")}: não sei vestir "{ruins[0]}" (use: arma, arma2, armadura, elmo, escudo, pecas, foco, amuleto)')
        p = padrao(d.pop('nome'), d.pop('nivel'), molde=d.pop('molde', 'guerreiro'), maestria=d.pop('maestria', None), atributos=d.pop('atributos', None), **d)
        return veste(p, arma=peca(v.get('arma'), 'arma'), arma2=peca(v.get('arma2'), 'arma'), armadura=peca(v.get('armadura'), 'armadura'), elmo=peca(v.get('elmo'), 'armadura'),
                     escudo=peca(v.get('escudo'), 'escudo'), pecas=[peca(x, 'armadura') for x in v.get('pecas', [])],
                     foco=peca(v.get('foco'), 'foco'), amuleto=peca(v.get('amuleto'), 'escudo'))      # o foco: ["cajado", "Raro"] ou o id; o amuleto: "Raro" ou o id
    return nova([pessoa(x) for x in C['A']], [pessoa(x) for x in C['B']], inicio=C.get('inicio', 'perto'), lugar=C.get('lugar'), tempo=C.get('tempo'), surpresa=C.get('surpresa'), var=bool(C.get('var')))      # (variedade)


def salva(S, arq):
    """guarda a luta no arquivo e devolve ao Livro de Itens a durabilidade gasta até aqui"""
    json.dump(S, open(arq, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    if S.get('mundo'): return                               # luta do mundo: a durabilidade volta por evento, no ato.py (o gravador é um só)
    from itens import carrega, grava
    B = carrega(); mudou = False
    for it in S['itens'].values():
        if it.get('id') in B['itens'] and B['itens'][it['id']]['dur'] != it['dur']: B['itens'][it['id']]['dur'] = it['dur']; mudou = True
    if mudou: grava(B)


def _ordem_nova(S, f, o):
    """guarda a ordem de golpe (ou a de lançar) de quem o jogador comanda. A ÚNICA que ele mandou e ainda não saiu não some mais calada debaixo dela (`Pim: fazer casaco` e depois `Pim: atacar Fulano`
    perdia o casaco; na ordem inversa, não): ou a única FICA na frente e a ordem nova é a que vale depois dela (unica_luta.fica: as duas escritas juntas, em qualquer ordem; e a que não gasta ação), ou
    a ordem nova toma o lugar e o registro diz que a única ficou sem efeito. A ordem de magia de uma vez só (beber, lançar um) segue como era: feita, volta à de antes, que é a única"""
    p = S['ordens'].get(f['nome'])
    if isinstance(p, dict) and p.get('acao') == 'unica' and f.get('unicas'):
        meu = o.get('antes') is p                           # (a ordem de magia guardou a única como a ordem "de antes" dela)
        if unica_luta.fica(S, f, p):
            r = p.get('antes') if (p.get('antes') or {}).get('acao') == 'unica' else None      # (a equipe, acertos) o remate que espera debaixo dela: a ordem nova entra debaixo dos dois (ela o tirava da fila, calada)
            if r and not unica_luta.fica(S, f, r): p['antes'] = r.get('antes'); unica_luta.larga(S, f, r, 'a ordem nova tomou o lugar dele'); r = None
            if meu: a = (r or p).get('antes'); o['antes'] = a.get('antes') if a and a.get('acao') in ('lancar', 'beber', 'usar', 'atirar') else a
            if o.get('postura') and not p.get('postura'): p['postura'] = o['postura']
            (r or p)['antes'] = o; return
        if not meu or o.get('sempre'):
            unica_luta.larga(S, f, p, 'a ordem nova tomou o lugar dela (ela gasta a ação, ou ainda tinha de chegar ao alvo; para as duas, escreva-as juntas)'); o.update(antes=p.get('antes')) if meu else None
    S['ordens'][f['nome']] = o


# (a equipe, acertos) O NOME COMO SE FALA: `atacar no goblin-1`, `lancar seta na raposa`, `fazer tranco numa corça`, `guardar o Rui`: tudo volta ao nome que a luta guarda, antes de a ordem ser lida.
_LIGAS = {'em': 'em', 'no': 'em', 'na': 'em', 'nos': 'em', 'nas': 'em', 'num': 'em', 'numa': 'em', 'ao': 'em', 'aos': 'em', 'de': 'de', 'do': 'de', 'da': 'de', 'dos': 'de', 'das': 'de'}
_ARTIGOS = ('o', 'a', 'os', 'as', 'um', 'uma')
_DIRETAS = ('atacar', 'guardar', 'atar', 'puxar')            # as ordens que levam o nome logo depois, sem o `em`
_FECHOS = tuple(T.POSTURAS) + ('bigorna', 'sempre', 'osso', 'neblina', 'lama', 'dominio', 'quebra', 'fica')      # as palavras que podem vir depois do nome


def _raso(nome):
    """o nome como quem escreve depressa: sem acento, sem hífen, sem vírgula e sem o artigo da frente"""
    w = magia._sem_acento(nome).replace('-', ' ').replace(',', ' ').split(); return ' '.join(w[1:] if len(w) > 1 and w[0] in _ARTIGOS else w)


def _quem_e(gente, txt):
    """quem, desta gente, tem este nome: o nome certo; senão, o nome raso; senão, um pedaço dele (`goblin`, com um goblin só de pé). None: ninguém, ou mais de um"""
    x = next((x for x in gente if x['nome'].lower() == txt.strip().lower()), None); q = _raso(txt)
    if x or not q: return x
    L = [x for x in gente if _raso(x['nome']) == q] or [x for x in gente if x['estado'] == 'pe' and any(c.isalpha() for c in q) and set(q.split()) <= set(_raso(x['nome']).split())]
    return L[0] if len(L) == 1 else None


def _solta_artigo(S, txt, f=None):
    """a ordem com os nomes que a luta guarda. O bicho sozinho se chama "o javali", e a mesa contrai o que mostra (`lancar seta no javali sempre`); quem escreve de cabeça escreve `no goblin-1`, `na Ana Rosa`,
    `numa corça`, `em mim`, `na casa 3`, `na defensiva`: aqui tudo volta ao que as ordens leem (`em NOME`, ou só o NOME em `atacar`, `guardar`, `atar` e `puxar`). A que já estava certa sai igual"""
    pal = [w.rstrip(',') for w in txt.split() if w.strip(',')]      # (`atacar goblin 1, firme`)
    if len(pal) > 1 and pal[0].lower() in _ARTIGOS: del pal[0]      # `o corte fundo no javali`
    if not pal: return txt
    pal[-1] = pal[-1].rstrip('.;!') or pal[-1]; pal = [w.lower() if w.lower() in _FECHOS else w for w in pal]; v = magia._sem_acento(pal[0]); out = [v]; i = 1; ja = False; direta = v in _DIRETAS
    if v in ('fazer', 'lancar', 'beber', 'usar', 'atirar') and len(pal) > 2 and pal[1].lower() in _ARTIGOS: del pal[1]      # `lançar a seta no goblin`, `fazer um tranco no guarda`, `beber uma cura`
    if v == 'lancar':                                        # o feitiço com o nome em pedaços (`lancar cura em roda`, `lancar lança de fogo em Rui`): o nome inteiro antes do alvo
        for k in range(len(pal), 2, -1):
            q = next((x for x in T.FEITICOS if magia._sem_acento(x) == magia._sem_acento('-'.join(pal[1:k]))), None)
            if q: out.append(q); i = k; break
        else:                                                # (a conferência) `lancar nó casa 5`, `lancar no em Rui`: o feitiço de nome igual à palavra que liga (o nó era lido como "no")
            if pal[1:2] and pal[1].lower() == 'nó' or len(pal) > 2 and _LIGAS.get(magia._sem_acento(pal[1])) and pal[1].lower() == 'no' and _LIGAS.get(magia._sem_acento(pal[2])) == 'em': out.append('nó'); i = 2
    arte = [' ' + _raso(h['nome']) + ' ' for h in habilidade.H.HABILIDADES.values()] if v == 'fazer' else []; da_arte = lambda a, b: any(f" {_raso(' '.join(pal[a:b]))} " in x for x in arte)      # (`fazer giro do malho`, com alguém de nome Malho na luta)
    if arte:                                                 # (a junção) o nome INTEIRO de uma técnica vem antes do alvo (`fazer corte no pé em Rui`, a trança batizada): o `no` de dentro do nome não é o `no goblin`
        k = next((k for k in range(len(pal), 2, -1) if any(x.strip() == _raso(' '.join(pal[1:k])) for x in arte)), 0)
        if k: out += pal[1:k]; i = k
    aqui = [y for y in S['L'] if y['estado'] != 'morto'] or S['L']; unica = f is not None and len(pal) > 1 and unica_luta._da_palavra(f, pal[1])      # (`fazer pele lobo` diante de um lobo: a palavra é da técnica)
    # (a junção) logo depois de `fazer` e de `lancar` vem o nome da técnica ou do feitiço, com artigo ou sem: `fazer a guarda fechada` diante de um guarda não é a pessoa
    while i < len(pal):
        w = magia._sem_acento(pal[i]); lig = _LIGAS.get(w); lig = None if lig == 'de' and v != 'fazer' else lig; j = i + (lig is not None); prox = magia._sem_acento(pal[j]) if j < len(pal) else ''; x = None
        if prox in _FECHOS and j == len(pal) - 1: out.append(pal[j]); break                       # `firme`, `na defensiva`
        if (lig == 'em' or w in _ARTIGOS) and (pal[j if lig else i + 1:] or [''])[0].lower() == 'casa': i += 1; continue      # `na casa 3`, `até a casa 3`
        if lig == 'em' and prox in ('si', 'mim') and f is not None:                                # em si, em mim
            out += [] if direta else ['em', 'si'] if v == 'fazer' else ['em', f['nome']]; i = j + 1; i += i < len(pal) and pal[i].lower() in ('mesmo', 'mesma'); continue
        solto = lig is not None or w in _ARTIGOS and not (i == 1 and v in ('fazer', 'lancar')) or direta and i == 1 or ja and out[-1] == 'e' or v == 'fazer' and i > 1 and not unica and habilidade.H.chave(' '.join(pal[1:i])) and not da_arte(1, i + 1)
        if not solto and v not in ('fazer', 'lancar') and (k := next((k for k in range(len(pal), i + 1, -1) if any(y['nome'].lower() == ' '.join(pal[i:k]).lower() for y in aqui)), None)): out += pal[i:k]; i = k; ja = True; continue      # (variedade) `coro Rui o Coxo`: o nome certo, sem o `em`, passa inteiro
        for k, todo in [(k, t) for t in (True, False) for k in range(len(pal), j, -1)] if solto else ():      # (variedade) o nome inteiro, do mais comprido para o mais curto, antes do pedaço de nome (`em guarda da ponte e Rui`, com um "guarda da ponte e do rio" na luta)
            x = _quem_e(aqui, ' '.join(pal[j:k]))
            if x and (_raso(x['nome']) != _raso(' '.join(pal[j:k])) if todo else all(y.lower() in _ARTIGOS or y.lower() == 'e' for y in pal[j:k])): x = None      # (variedade) e o artigo sozinho não é pedaço do nome de ninguém (`soltar o chão`, com o Rui o Coxo na luta)
            if x and lig == 'de' and da_arte(i - 1, k): x = None
            if x: break
        if x is None and lig == 'em' and w != 'em' and prox and (direta and i == 1 or v == 'lancar' and i > 1 or v == 'fazer' and i > 1 and not unica and habilidade.H.chave(' '.join(pal[1:i]))): out += [] if direta else ['em']; i += 1; continue      # `lancar seta no goblin` com dois goblins: a recusa é "em quem?", e não "feitiço desconhecido"
        if x is not None and lig is None and x['nome'].lower() == ' '.join(pal[j:k]).lower(): out += pal[j:k]; i = k; ja = True; continue      # (variedade) o nome certo passa inteiro (de "Rui o Coxo", o "o Coxo" era lido outra vez como outro nome)
        if x is None: out.append(pal[i]); i += 1; continue
        out += [x['nome']] if direta or ja and out[-1] == 'e' or magia._sem_acento(out[-1]) == 'ate' else [lig or 'em', x['nome']]; ja = True; i = k
    return ' '.join(out)


def ordem(S, txt):
    """'Nome: atacar [alvo] [postura]' · ação: atacar, segurar, avancar, recuar, folego, guardar NOME · lancar FEITICO [cheio] [em ALVO | casa N] [sempre] [osso] [preco=nucleo|anos|mana, no grau 5]
    · beber POCAO [em ALIADO] · usar [PECA] [em ALVO | casa N] · render (a conferência do Dia 59: rende-se já, antes de qualquer um agir; a um bicho, não) · 'grupo: atacar|segurar|recuar'
    (fase 3: 'grupo: recuar quebra|fica', quando um aliado jurou não recuar).
    Só o lado A recebe ordem. Nome que não existe é recusado, com a lista de quem está de pé."""
    if S.get('var') and len(_partes(txt)) > 1: era = S['log']; leva(S, [txt]); S['log'] = era + S['log']; return      # (variedade) `lancar aposta em Bia acerta e depois atacar`: duas ordens numa linha
    quem, dois, resto = txt.partition(':'); quem = quem.strip(); resto = _solta_artigo(S, resto, _quem_e(de_pe(S, 'A'), quem)); pal = resto.split()
    if not pal: sys.exit(f'ordem vazia: "{txt}"' + ('' if dois else ' (a ordem é `NOME: O QUE FAZ`)'))
    if quem.lower() == 'grupo':
        if not (len(pal) == 1 and pal[0] in ('atacar', 'segurar', 'recuar') or pal in (['recuar', 'quebra'], ['recuar', 'fica'])):
            sys.exit(f'a ordem do grupo é uma palavra só: atacar, segurar ou recuar (veio "{resto.strip()}")')
        juras = [x for x in de_pe(S, 'A') if not x.get('controla') and x['papel'] != 'guarda' and _jura_que_quebra(S, x, 'recuar')] if pal[0] == 'recuar' else []
        if juras and len(pal) == 1:                         # (o conserto da fase 3, DESENHO 9.5) a ordem do grupo que quebraria a jura de um aliado: a luta PARA e pergunta, nunca recusa calada
            quem_j = ', '.join(f"{x['nome']} ({TD.JURAS[_jura_que_quebra(S, x, 'recuar')]['nome']})" for x in juras)
            sys.exit(f"recuar quebra a jura de {quem_j}. A luta para e pergunta: (a) quebro: `grupo: recuar quebra` (todos recuam; a jura quebra quando recuarem, e quem viu lembra) · "
                     f"(b) fica: `grupo: recuar fica` (os outros recuam; quem jurou guarda a jura e fica). Nada rolou.")
        votos = [x for x in de_pe(S, 'A') if x.get('classe') and classe.voto_quebra(S, x, 'recuar')] if pal[0] == 'recuar' else []
        if votos and len(pal) == 1:                         # (fase 4) a ordem do grupo que quebraria o voto: para e pergunta, como na jura
            sys.exit(f"recuar quebra {', '.join(TC_VOTO(x['classe']['voto']) + ' de ' + x['nome'] for x in votos)}. A luta para e pergunta: (a) quebro: `grupo: recuar quebra` (a classe apaga) · "
                     f"(b) fica: `grupo: recuar fica` (quem tem o voto fica). Nada rolou.")
        for x in votos:
            if pal[-1] == 'quebra': x['voto_quebrou'] = 'recuar'
            else: x['voto_fica'] = True
        for x in juras: x['jura_pende'] = 'recuar'           # "quebro": a jura quebra quando o recuo acontecer (não na ordem)
        if pal[0] != 'recuar' or pal[-1] == 'fica':
            for x in de_pe(S, 'A'):
                if not x.get('controla'): x.pop('jura_pende', None)
        S['ordens']['grupo'] = pal[0]; return
    acha = lambda nome, gente: _quem_e(gente, nome)
    meus, deles = de_pe(S, 'A'), de_pe(S, 'B')
    f = acha(quem, meus)
    if not f: sys.exit(f'não há "{quem}" de pé do seu lado. De pé: {", ".join(x["nome"] for x in meus)}')
    habilidade.novas.comanda(S, f)                          # (a equipe, novas) a primeira ordem a quem ele ainda não comandava: os gestos da arma entram
    if S.get('duelo') and _duelo().ordem(S, f, pal): return   # (a equipe, duelo) `parar` e `seguir`: a resposta a quem não segura a mão
    if f.get('unicas') and pal[0] != 'fazer':                # (a parte 10) `sem PALAVRA`, `com PALAVRA`, `deixa ir`: a única que dispara sozinha se cala, ou volta
        resto = unica_luta.desarma(S, f, resto); pal = resto.split()
        if not pal: return
    palavras = pal[0] == 'fazer' or bool(re.search(r'\btrunfo\s*=', resto)) or bool(re.search(r'\b(sem|com) (riposta|voto)\b', resto)) or pal[-1] == 'bigorna'
    sanha = S.get('hab') and f.get('hab') and (f.get('acesa') == 'sanha' or f.get('sanha_arma'))
    if pal[0] == 'fazer' and f.get('unicas') and not habilidade.novas.inteiro(S, f, resto) and unica_luta.ordem(S, f, resto.strip()): return      # (a equipe, novas: o nome inteiro da técnica é dela) (a parte 10) `fazer PALAVRA`: a única da classe dele vem antes das habilidades
    if palavras or (sanha and (pal[0] in ('recuar', 'guardar', 'lancar') or pal[-1] in ('defensiva', 'bigorna'))):      # (fase 2) as palavras das habilidades (e a ordem que apaga a Sanha, ou que ela recusa)
        if not S.get('hab') or not f.get('hab'): sys.exit(f'{f["nome"]} não tem habilidade de luta')
        f['controla'] = True; f['acuado'] = False; resto2 = habilidade.ordem(S, f, resto.strip())      # (a etapa 310) a ordem da habilidade e da Arte também tira do acuado, como as outras
        if resto2 is None: return
        pal = resto2.split()
        if not pal: return
    if pal[-1] == 'sempre' and pal[0] in ('atacar', 'segurar', 'avancar', 'recuar', 'guardar', 'folego'): pal = pal[:-1]      # (a equipe, a estrada) a tela ensina o `sempre` para a Arte; `atacar lobo 2 sempre` era recusado, e atacar já segue até a ordem nova
    quebra = pal[-1] == 'quebra' and len(pal) > 1          # (fase 3) "Nome: recuar quebra": a ordem confirmada que quebra a jura
    if quebra: pal = pal[:-1]
    post = pal.pop() if pal[-1] in T.POSTURAS or (pal[-1] == 'bigorna' and S.get('hab') and habilidade.tem(f, 'bigorna')) else None
    if not pal: pal = ['atacar']
    acao = pal[0]; resto = ' '.join(pal[1:]) or None
    if acao == 'fugir':      # (variedade) em bloco: a recusa passa pelo módulo
        import leitura      # (a equipe, leitura) FUGIR DE VERDADE: `fugir`, `fugir largando a carga`, `fugir largando a arma`      # (variedade)
        try: return leitura.ordem_fugir(S, f, resto, quebra)      # (variedade)
        except SystemExit as x:      # (variedade)
            if resto and leitura.larga_o_que(resto) == 0: return _nega(S, f, pal, post, quebra, x.code)      # (variedade) `fugir pela janela`; a pergunta da jura e a do voto não passam por aqui
            raise      # (variedade)
    if acao == 'render' and (resto or sem_prisao(deles)):      # (a conferência do Dia 59) a ordem de render-se: ninguém se rende a um bicho (3.14)
        return _nega(S, f, pal, post, quebra, f'"render" não leva nome (veio "{resto}")' if resto else f"ninguém se rende a {_a_quem(deles)} (3.14): {f['nome']} foge (`{f['nome']}: recuar`) ou luta")      # (variedade)
    if acao not in _ACOES and _do_modulo(S, f, pal, post, quebra): return      # (variedade) o verbo que não é do motor: o módulo fala antes de a palavra ser lida como nome de técnica
    if _sem_fazer(S, f, pal): return ordem(S, f"{f['nome']}: fazer {resto2_txt(pal, post)}{' quebra' if quebra else ''}")      # (a equipe, acertos)
    k = _jura_que_quebra(S, f, acao)
    if k and not quebra:                                    # (fase 3, DESENHO 7.8) A JURA: a ordem que a quebraria não é recusada: a luta PARA e pergunta
        sys.exit(f"{acao} quebra {TD.JURAS[k]['nome']} de {f['nome']} ({TD.JURAS[k]['preco']}). A luta para e pergunta: (a) quebro: `{f['nome']}: {resto2_txt(pal, post)} quebra` "
                 f"(o ganho acaba, quem viu lembra −2, e a jura não se faz de novo) · (b) fico: dê outra ordem (`{f['nome']}: atacar`). Nada rolou.")
    vq = classe.voto_quebra(S, f, acao) if f.get('classe') else None
    if vq and not quebra:                                   # (fase 4, DESENHO 8.4) O VOTO: a ordem que o quebraria não é recusada: a luta PARA e pergunta, como na jura
        sys.exit(f"{acao} quebra {TC_VOTO(vq)} de {f['nome']} (a classe apaga na hora: as assinaturas dormem, a passiva some; a penitência, 28 dias). A luta para e pergunta: "
                 f"(a) quebro: `{f['nome']}: {resto2_txt(pal, post)} quebra` · (b) fico: dê outra ordem (`{f['nome']}: atacar`). Nada rolou.")
    if vq and quebra: f['voto_quebrou'] = acao; f['controla'] = True
    f.pop('jura_pende', None)                               # (o conserto da fase 3) a ordem nova desfaz o "quebro" que ainda não aconteceu
    if k and quebra: f['jura_pende'] = acao; f['controla'] = True      # a jura QUEBRA QUANDO O RECUO ACONTECE (luta._anda), não na ordem: trocada a ordem antes, ou acabada a luta, ela fica
    if acao == 'render':                                     # (a conferência do Dia 59) A ORDEM DE RENDER-SE: vale já, quando a luta volta a andar (luta._rendem); a jura do Corpo de Pedra quebra aí (render quebra)
        f['controla'] = True; f['acuado'] = False; S['ordens'][f['nome']] = dict(acao='render')
        if S.get('var') and (q := _rea('ao_render', S, f)): diz(S, f'  {q}')      # (variedade) o sem voz: a ordem diz o que vai acontecer
        return      # (variedade)
    if acao in ('dobrar', 'puxar'):                          # (fase 3) a Voz que Dobra e as Mãos que Puxam
        fs = _dons(f).get('feitos') or ()
        if acao == 'dobrar' and 'voz_dobra' not in fs: return _nega(S, f, pal, post, quebra, f"{f['nome']} não tem a Voz que Dobra")      # (variedade)
        if acao == 'puxar' and 'maos_puxam' not in fs: return _nega(S, f, pal, post, quebra, f"{f['nome']} não tem as Mãos que Puxam")      # (variedade)
        alvo = None
        if acao == 'puxar':
            cs = [x for x in S['L'] if x['lado'] == f['lado'] and x['estado'] == 'caido' and dist(f, x) <= 1]
            g = acha(resto or '', cs)
            if not g: return _nega(S, f, pal, post, quebra, f"puxar quem? O caído colado do seu lado: {', '.join(x['nome'] for x in cs) or 'nenhum'}")      # (variedade)
            alvo = g['nome']
        antes = S['ordens'].get(f['nome']); antes = antes.get('antes') if antes and antes.get('acao') in ('atar', 'animar', 'dobrar', 'puxar') else antes
        f['controla'] = True; f['acuado'] = False; S['ordens'][f['nome']] = dict(acao=acao, alvo=alvo, antes=antes, **({'postura': post} if post else {})); return
    if acao in ('lancar', 'beber', 'usar', 'atirar'):       # A MAGIA: a ordem é conferida inteira aqui (o feitiço que a pessoa sabe, o alvo, a poção que leva, o encanto carregado)
        if not S.get('magia'): return _nega(S, f, pal, post, quebra, f'{f["nome"]} não tem magia nesta luta: nem feitiço, nem poção, nem encanto')      # (variedade)
        try: o = magia.ordem(S, f, acao, pal[1:])      # (variedade)
        except SystemExit as x: return _nega(S, f, pal, post, quebra, x.code)      # (variedade) a flecha de nome, o gole, a peça que só o módulo sabe usar
        o.update({'postura': post} if post else {})      # (variedade)
        f['controla'] = True; f['acuado'] = False; _ordem_nova(S, f, o); return
    if acao == 'sede':                                       # (fase 5a) a Sede: 1 ação, uma vez por luta (+50% de dano até o fim; a maldição anda um passo)
        if not f.get('sede_arma') or f.get('sede_acesa'): sys.exit(f'{f["nome"]} não tem a Sede por acordar (a arma com ela na mão, uma vez por luta)')
        if resto: return _nega(S, f, pal, post, quebra, '"sede" não leva nome')      # (variedade)
        antes = S['ordens'].get(f['nome']); antes = antes.get('antes') if antes and antes.get('acao') in ('atar', 'animar', 'sede') else antes
        f['controla'] = True; f['acuado'] = False; S['ordens'][f['nome']] = dict(acao='sede', antes=antes, **({'postura': post} if post else {})); return
    if acao in ('atar', 'animar'):                           # (fase 1b) atar [ALIADO]: corta o filete mais forte, em si ou num aliado colado · animar: o Escudo que Conta
        if acao == 'animar' and (not efeito(S, f, 'escudo_que_conta') or 'escudo_que_conta' in f['usou']): return _nega(S, f, pal, post, quebra, f'{f["nome"]} não tem o Escudo que Conta pronto (o escudo com ele, inteiro, uma vez por luta)')      # (variedade)
        alvo = None
        if acao == 'atar' and resto:
            caidos = habilidade.caidos_ataveis(S, f) if S.get('hab') and f.get('hab') else []      # (fase 2) a Mão que Estanca do Mestre: o caído colado (firmar; no Grão-Mestre, levantar)
            g = acha(resto, meus) or acha(resto, caidos)
            if not g or dist(f, g) > 1: return _nega(S, f, pal, post, quebra, f'atar quem? Em si, ou num aliado colado: {", ".join(x["nome"] for x in meus + caidos if dist(f, x) <= 1)}')      # (variedade)
            alvo = g['nome']
        elif acao == 'animar' and resto: return _nega(S, f, pal, post, quebra, '"animar" não leva nome (o escudo conta para os seus a 2 casas)')      # (variedade)
        antes = S['ordens'].get(f['nome']); antes = antes.get('antes') if antes and antes.get('acao') in ('atar', 'animar') else antes
        f['controla'] = True; f['acuado'] = False; S['ordens'][f['nome']] = dict(acao=acao, alvo=alvo, antes=antes, **({'postura': post} if post else {})); return
    if acao not in ('atacar', 'segurar', 'avancar', 'recuar', 'folego', 'guardar'): sys.exit(f'ação desconhecida: "{acao}" (use: atacar, segurar, avancar, recuar, folego, guardar, atar, animar, fazer TÉCNICA, lancar, beber, usar, atirar, render, fugir; com os dons de feito: dobrar, puxar ALIADO; com a Sede: sede' + ('; contra a fera: quebrar ALVO com MEIO, bater chão, velar luz' if S.get('var') else '') + f'{_rea("ordens_da_etapa", S, f, resto2_txt(pal, post)) if S.get("var") else ""}{_armas().ordens_da_etapa(S, f) if S.get("var") else ""})')      # (variedade)
    alvo = None
    if acao == 'guardar':
        g = acha(resto or '', [x for x in meus if x is not f])
        if not g: return _nega(S, f, pal, post, quebra, 'guardar quem? ' + (f'Do seu lado, de pé: {", ".join(x["nome"] for x in meus if x is not f)}' if len(meus) > 1 else 'Do seu lado não há mais ninguém de pé'))      # (variedade)
        f['guarda'] = g['nome']
    elif resto:
        if acao != 'atacar': return _nega(S, f, pal, post, quebra, f'"{acao}" não leva nome (veio "{resto}")')      # (variedade) `segurar a ponte`, `recuar para a porta`
        e = acha(resto, deles)
        if not e: return _nega(S, f, pal, post, quebra, f'não há "{resto}" de pé do outro lado. De pé: {", ".join(x["nome"] for x in deles)}')      # (variedade) `atacar a corda`
        alvo = e['nome']
    if acao in ('atacar', 'avancar'): f['guarda'] = None
    f['controla'] = True; f['acuado'] = False                 # (fase 1b) quem o jogador passa a comandar para no abalado (a escada: o acuado é de quem ele não comanda)
    _ordem_nova(S, f, dict(acao='atacar' if acao in ('avancar', 'guardar') else acao, alvo=alvo, **({'postura': post} if post else {})))


def _do_modulo(S, f, pal, post, quebra=False):      # (variedade)
    """(variedade) a ordem que só um módulo da etapa conhece (o ponto luta.ordem): True se algum a tomou. A que gasta a ação ele põe em S['ordens'][nome] = dict(acao='var', ac=[a tupla do luta.acao],
    diz=como se escreve). O módulo que não a conhece devolve None, e a palavra segue o caminho do motor"""
    if not S.get('var') or not G.ha('luta.ordem'): return False      # (variedade)
    era = S['ordens'].get(f['nome']); r = G.primeiro('luta.ordem', S, f, resto2_txt(pal, post) + (' quebra' if quebra else ''))      # (variedade)
    if r is None: return False      # (variedade)
    nova_ = S['ordens'].get(f['nome']); f['controla'] = True; f['acuado'] = False; f.pop('jura_pende', None)      # (variedade)
    if isinstance(nova_, dict) and nova_ is not era and 'antes' not in nova_: nova_['antes'] = era.get('antes') if era and era.get('acao') == 'var' else era      # (variedade)
    if r: diz(S, f'  {r}')      # (variedade)
    return True      # (variedade)


def _nega(S, f, pal, post, quebra, porque):      # (variedade)
    """(variedade) o motor recusaria a palavra, que é dele (`atirar`, `beber`, `usar`, `atar`...): antes de recusar, um módulo pode tomá-la (`atirar flecha de prata em NOME`)"""
    if not _do_modulo(S, f, pal, post, quebra): sys.exit(porque)      # (variedade)


UMA_VEZ = ('fazer', 'atar', 'animar', 'sede', 'dobrar', 'puxar', 'lancar', 'beber', 'usar', 'atirar', 'var')      # as ordens que saem uma vez e devolvem a de antes (com `sempre`, ficam); a única tem a conta dela (unica_luta.fica)      # (variedade)


def de_uma_vez(o):
    """esta ordem sai uma vez e devolve a de antes? (a única também: o `sempre` dela não é da ordem, é da repetição)"""
    return isinstance(o, dict) and (o.get('acao') == 'unica' or o.get('acao') in UMA_VEZ and not o.get('sempre'))


def _fila(S, f):
    """a ordem de agora de f e as que esperam debaixo dela (o `antes` de cada uma), de cima para baixo"""
    o = S['ordens'].get(f['nome']); out = []
    while isinstance(o, dict): out.append(o); o = o.get('antes')
    return out


def _escrita(o):
    """a ordem como se escreve (para o registro dizer qual foi)"""
    if o['acao'] == 'var' or o.get('diz'): return o.get('diz') or str(o['ac'][0])      # (variedade) a ordem com cauda dela (a aposta, a dobra, a troca, a voz) guarda como se escreveu
    a = o['acao']; que = habilidade.H.HABILIDADES[o['hab']]['ordem'] if a == 'fazer' else magia.nome_c(o['feitico'], o.get('cheio')) if a == 'lancar' else str(o.get('bem') or '').partition(':')[0] if a in ('beber', 'atirar') else ''
    return ' '.join(x for x in (a, que, TB.contrai(f"em {o['alvo']}") if o.get('alvo') and a not in ('puxar', 'atacar', 'atar') else o.get('alvo') or '', f"casa {o['casa']}" if o.get('casa') is not None else '', 'sempre' if o.get('sempre') else '') if x)


def _sem_alvo(S, f, x):
    """(jogador de magia) o feitiço ou a Arte que seguia (`sempre`) num inimigo que já não está de pé: essa ordem acabou, e não volta debaixo da ordem nova"""
    e = por_nome(S, x['alvo']) if x.get('acao') in ('lancar', 'fazer') and x.get('alvo') else None
    return bool(e and e['lado'] != f['lado'] and e['estado'] != 'pe')


LINHA = []      # (variedade)
def _partes(txt):      # (variedade)
    """(variedade) `Nome: ORDEM e depois ORDEM`: as ordens da linha, uma a uma, cada uma com o nome de quem a faz"""
    quem, dois, resto = txt.partition(':'); xs = [x.strip() for x in resto.split(' e depois ')]      # (variedade)
    return [f'{quem}: {x}' for x in xs] if dois and len(xs) > 1 else [txt]      # (variedade)


def leva(S, txts):
    """AS ORDENS DE UM COMANDO (`luta roda LUTA "Nome: x" "Nome: y"`; o ato.luta_roda e o `luta.py roda` entram por aqui): valem todas, em qualquer ordem de escrita. A fila de cada um fica assim:
    a única que não gasta ação · as de uma vez (a Arte, a atadura, o feitiço, a poção) · a que fica. A de uma vez, acabada, volta à que fica, o `lancar ... sempre` também. Sem isto, `beber cura` e,
    depois, `atacar Rui` perdia a cura, calada (ao contrário, não); o mago que seguia de seta lançava o escudo e ia bater de cajado; e a Arte escrita antes da seta com `sempre` esperava a Mana acabar.
    Das que ficam vale uma, a última escrita. A de uma vez que vinha de OUTRA parada e ainda não tinha saído cede à ordem nova. O que cede, o registro diz: ele começa limpo aqui, ANTES das ordens
    (limpo depois delas, o que elas escreviam nele, a que ficou sem efeito, nunca chegava à mesa)"""
    S['log'] = []; escritas = []; guardas = []; decls = []; esta = lambda o, xs: any(o is x for x in xs); nua = lambda o: {k: v for k, v in o.items() if k not in ('antes', 'postura')}
    if S.get('var'): LINHA[:] = txts; txts = [y for t in txts for y in _partes(t)]      # (variedade) as linhas como se escreveram: a luta que para e pergunta devolve a inteira
    for t in txts:
        f = _quem_e(de_pe(S, 'A'), t.partition(':')[0]); era = _fila(S, f) if f else []; decl = f and f.get('decl')
        ordem(S, t)
        if not f: continue
        nm = f['nome']; ficou = _fila(S, f); nova = [o for o in ficou if not esta(o, era)]
        trocou = decl and f.get('decl') and f['decl'] is not decl and f['decl']['k'] != decl['k'] and not decl.get('sempre')
        if trocou: diz(S, f"  {nm}: {habilidade.nome(decl['k'])} ficou sem efeito: é uma técnica declarada de cada vez, e vale a última")
        if not nova or nova[0].get('acao') == 'render': continue
        o = nova[0]; pal = t.partition(':')[2].split(); guardas += [(o, ' '.join(pal))] if pal[0] == 'guardar' else []      # (`guardar Ana` se guarda como um `atacar` sem alvo: o registro diz a que ele escreveu)
        dita = _solta_artigo(S, t.partition(':')[2], f).split()      # (a equipe, acertos)
        if (dita[0] == 'fazer' or _sem_fazer(S, f, dita)) and o.get('acao') == 'atacar': decls.append(o)
        disse = lambda x: next((y for z, y in guardas if z is x), None); junto = lambda x: esta(x, escritas); livre = lambda x: x.get('acao') == 'unica' and not x.get('remate') and not (unica_luta.unica.luta_n(f, x['unica']).get('acao') or 0)
        fica = [x for x in ficou if not de_uma_vez(x)]; ficava = [x for x in era if not de_uma_vez(x) and not _sem_alvo(S, f, x)]      # (o que vem na `nova` debaixo da ordem escrita é o `atacar` que leva a Arte até o alvo dito)
        vez = [x for x in era if de_uma_vez(x) and x.get('acao') != 'unica' and not esta(x, ficou)] + [x for x in ficou if de_uma_vez(x)]      # (o aviso da única que cedeu é o unica_luta.larga, que já saiu)
        if de_uma_vez(o) and ficava and not esta(ficava[0], fica) and (not fica or ficava[0].get('acao') != 'atacar'): fica = ficava
        cede = [x for x in vez if x is not o and x.get('acao') != 'unica' and not junto(x) and not livre(o) and not (de_uma_vez(o) and esta(x, ficou))]
        for x in cede:
            if nua(x) != nua(o): diz(S, f"  {nm}: a ordem `{_escrita(x)}` não tinha saído ainda e ficou sem efeito: a ordem nova tomou o lugar dela")
        for x in ficava:
            if not junto(x) or esta(x, fica) or not fica: continue
            if x.get('postura'): fica[0].setdefault('postura', x['postura'])      # (a postura dita no mesmo comando vale com a técnica escrita depois: `atacar Rui bigorna` e `fazer corte em Rui`)
            if x['acao'] == fica[0]['acao'] == 'atacar' and disse(x) == disse(fica[0]) and not (x.get('alvo') and fica[0].get('alvo')): fica[0]['alvo'] = fica[0].get('alvo') or x.get('alvo'); continue      # (`fazer tranco em Rui` e `atacar`, sem dizer quem: é o mesmo golpe, em Rui)
            if esta(x, decls) and f.get('decl'):              # (a equipe, acertos) a técnica declarada não se perde com o golpe dela: espera o próximo
                if trocou and esta(fica[0], decls): continue      # (já disse que a de antes ficou sem efeito)
                de, a_ = habilidade.nome(f['decl']['k']), f" em {f['decl']['alvo']}" if f['decl'].get('alvo') else ''
                diz(S, f"  {nm}: {de} é uma de cada vez, e vale a última dita{',' if a_ else ''}{a_}" if esta(fica[0], decls) else f"  {nm}: {de} fica para o próximo golpe{a_}: agora vale `{disse(fica[0]) or _escrita(fica[0])}`, a última escrita"); continue
            if disse(x) != disse(fica[0]) or not any(nua(x) == nua(y) for y in fica): diz(S, f"  {nm}: a ordem `{disse(x) or _escrita(x)}` ficou sem efeito: das ordens que ficam vale uma, a última escrita")
        vez = [x for x in vez if not esta(x, cede)]; frente = [x for x in vez if livre(x) and unica_luta.fica(S, f, x)]; fila = frente + [x for x in vez if not esta(x, frente)] + fica
        S['ordens'][nm] = fila[0]; escritas.append(o)
        for x, y in zip(fila, fila[1:] + [None]):
            if y is not None or x.get('antes'): x['antes'] = y


def _jura_que_quebra(S, f, acao):
    """(fase 3) a jura deste lutador que a ordem quebraria (o Corpo de Pedra: recuar; a Última Guarda: recuar com um caído vivo do seu lado), ou None"""
    k = _jura(f)
    if not k or acao not in TD.JURAS[k]['quebra']: return None
    if k == 'ultima_guarda' and not _caido_meu(S, f): return None
    return k


def resto2_txt(pal, post): return ' '.join(pal + ([post] if post else []))


_ACOES = ('atacar', 'segurar', 'avancar', 'recuar', 'folego', 'guardar', 'atar', 'animar', 'lancar', 'beber', 'usar', 'atirar', 'render', 'dobrar', 'puxar', 'sede', 'fugir')


def _sem_fazer(S, f, pal):
    """(a equipe, acertos) a técnica dita sem o `fazer` (`corte no javali`, `virote na raposa`, `casaco`): as primeiras palavras são da única dele, do nome de uma técnica dele, ou de uma só das
    Artes dele. (Antes: ação desconhecida)"""
    if pal[0] in _ACOES: return False
    if f.get('unicas') and (pal[0] == 'remate' or unica_luta._da_palavra(f, pal[0])): return True
    if not S.get('hab') or not f.get('hab'): return False
    nomes = [magia._sem_acento(habilidade.nome(k)).split()[1:] for k in habilidade.artes_de(f)]
    return any(habilidade.H.chave(' '.join(pal[:n])) in f['hab'] or sum(all(magia._sem_acento(x) in w for x in pal[:n]) for w in nomes) == 1 for n in range(1, len(pal) + 1))


def _demo():
    from pessoas import padrao, veste
    from itens import item
    semente(7)
    rei = veste(padrao('o ferreiro', 40, controla=True, linha='trás'), arma=('lança', 3), armadura=('couro', 2))
    a = [veste(padrao('Moreth', 120, moral='firme', lider=True), arma=item('arma', 4, 'a Maça do Rio', familia='maça', efeitos=[dict(chave='derruba')]), armadura=('malha', 4), escudo=3),
         veste(padrao('Gonde', 32, guarda='o ferreiro', moral='firme'), arma=('espada', 2), armadura=('malha', 2), escudo=2), rei]
    b = [veste(padrao('Nutoccone', 90, lider=True), arma=('espada', 3), armadura=('malha', 2), escudo=2)] + \
        [veste(padrao(f'herdeiro {i}', 30 + 5 * i), arma=('lança' if i % 2 else 'machado', 1), armadura=('couro', 1)) for i in range(1, 7)]
    S = nova(a, b, inicio='perto', lugar=dict(largura=2, sem_saida='B'), tempo=['escuro'])
    ordem(S, 'o ferreiro: segurar defensiva')
    while corre(S, interativo=True) == 'parada':
        print('\n'.join(S['log'])); S['log'] = []; print(); print(situacao(S)); print()
        if any('abaixo de 50%' in p for p in S['paradas']): ordem(S, 'o ferreiro: recuar defensiva'); print('>>> ordem: o ferreiro recua\n')
    print('\n'.join(S['log'])); print(); print(situacao(S)); print(); print('FIM:', resultado_diz(S))


if __name__ == '__main__':
    import signal; hasattr(signal, 'SIGPIPE') and signal.signal(signal.SIGPIPE, signal.SIG_DFL)      # a saída cortada (`| head`) acaba o comando calada, sem erro de programa: tudo já foi gravado antes de falar
    a = sys.argv[1:]
    if a[:1] == ['demo']: _demo()
    elif a[:1] == ['nova'] and len(a) >= 3:
        try: S = cenario(a[1])
        except OSError: sys.exit(f'não há o cenário "{a[1]}"')
        except (ValueError, KeyError, TypeError) as x: sys.exit(f'o cenário "{a[1]}" não se lê ({type(x).__name__}: {x}). Veja o exemplo: dados/cenario_exemplo.json')
        S['comecou'] = True; salva(S, a[2]); print(situacao(S))
        print(f'\nA luta está em {a[2]}. As ordens: python3 luta.py roda {a[2]} "Nome: atacar Alvo agressiva" "grupo: segurar"')
    elif a[:1] == ['roda'] and len(a) >= 2:
        try: S = json.load(open(a[1], encoding='utf-8'))
        except (OSError, ValueError): sys.exit(f'não há a luta "{a[1]}" (ou o arquivo não se lê). Uma luta nova: python3 luta.py nova CENARIO.json {a[1]}')
        if S['fim']: sys.exit('esta luta já acabou.')
        if S.get('var'): G.registra_banco()      # (variedade)
        leva(S, a[2:]); fim = corre(S, interativo=True)
        salva(S, a[1])                                      # grava ANTES de falar: a saída cortada não perde o que o dado rolou
        print('\n'.join(S['log'])); print(); print(situacao(S))
        if fim == 'fim': print(); print('FIM:', resultado_diz(S))
    elif a[:1] in (['nova'], ['roda']): sys.exit('diga os arquivos: `python3 luta.py nova CENARIO.json LUTA.json` · `python3 luta.py roda LUTA.json "Nome: atacar"`')
    else: print(__doc__)
