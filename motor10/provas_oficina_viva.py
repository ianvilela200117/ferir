#!/usr/bin/env python3
"""provas_oficina_viva.py — A ETAPA DA VARIEDADE, área 16, parte 1: A CASA DO FERRO (oficina_viva.py, tabelas_oficina_viva.py).      (variedade)

As metas, escritas ANTES de rodar:
  C1 NEUTRO: com o marco e sem `oficina_x`, a conta e as chances da obra, a paga da semana, a perda no atraso e a linha da MESA são iguais às do mundo sem o marco.
  C2 O RITMO: com a fila comum ocupada a porta não abre e nada se grava além da espera; duas portas nunca no mesmo intervalo de 7 dias; nunca com 5 na caixa.
  C3 A PORTA SE RESOLVE UMA VEZ: por comando, pela caixa e pelo prazo; cada visita e cada letra; a prata do mundo igual e o save válido depois de cada uma.
  C4 A PAGA: nos 5 níveis, com 0 a 7 bocas: o que a tela diz é o que sai; no atraso, desce um degrau (a tela diz o quê), e no nível 1 vale a regra de hoje. A queda avisa uma vez.
  C5 OS 12 CANTOS: cada lado se constrói, cobra o que diz, cala e se conserta; nenhum está sem o lugar onde age.
  C6 A OBRA: a área soma no máximo +5 (categoria 3 para cima) e +7 (abaixo); a chance da tela é a do dado.
  C7 O BALCÃO: um ano de uma peça por semana (3 sementes, três preços; com `longa`, 20): a renda entre 1,1 e 1,4 vez a de vender tudo à loja; nunca mais de uma venda por semana.
  C8 A VISITA: em 200 meses, a taxa fica a até 3 pontos do `olho`.
  C9 UM ANO (4 sementes; com `longa`, 8; com a fila ligada e dois pedintes de mentira): portas, visitas, o dia de cada passo da entrada; nunca duas portas em 7 dias.
  C10 O PESO: MESA da área até 240 bytes; a virada até 0,03 s por dia; até 1 KB de evento por dia.
  C12 OS CONSERTOS: cada um com a sua medida.
  C13 AS PARTES DE UMA VENDA: caixeiro, oficial, dono da casa e casa de fora ao mesmo tempo: a soma fecha, ninguém paga para vender, a tela diz cada parte.
  C11 A VARREDURA: 230 comandos sorteados pela porta do jogo (com `longa`, 600, com o mundo inteiro virando), sozinho, com a casa cheia e com a casa perdida, 400 dias ou mais: nenhuma exceção,
      nenhum campo recusado, save válido, prata igual, nada caro sem aviso num comando anterior, todo verbo escrito na tela existe; e a VIGIA (a casa inteira conferida) depois de cada comando e de cada passo do relógio.
      As portas únicas da casa, a obra guardada e a varredura longa da vigia estão em provas_casa_portas.py; as letras das portas, em provas_casa_letras.py.
  C14 A ARCA: o canto, os tetos, o lugar, a casa perdida, a herança.  C15 AS PARTES no fiado, nos fundos e na loja da vila; a brasa e o freguês no mesmo dia.  C16 AS VISITAS não se repetem.
  C17 O FIM DO TRABALHO COMPRIDO: PRONTO ou PAROU, nunca os dois; a casa ou a matéria perdida no meio; quem está à porta. (A casa que desce um nível no meio de `sobe`, `canto` e `filial`, com a obra parada, e por `casa desce`: a P3 de provas_casa_portas.py.)

Nada é gravado no save. Uso: python3 provas_oficina_viva.py [C1 ...] [-v] [longa]
"""
import collections, contextlib, copy, io, json, os, pickle, random, re, secrets, sys, tempfile, time, traceback

RAIZ = os.path.dirname(os.path.abspath(__file__)); sys.dont_write_bytecode = True; sys.path.insert(0, RAIZ); os.chdir(RAIZ)
_TMP = tempfile.TemporaryDirectory(prefix='provas_oficina_viva_'); os.environ['MOTOR10_MUNDO'] = _TMP.name
_R = random.Random(16); secrets.randbelow = lambda n: _R.randrange(n); secrets.choice = lambda x: _R.choice(x)
import ato, estado, gera, cria, peso, caixa, mercado, oficio, itens, fila, ganchos as G, etapa_variedade, sombra, teste
import oficina_propria, nome_lamina, marca_viva, oficina_viva as O, tabelas_oficina_viva as T, tabelas_palavras

ERROS = []; T0 = time.process_time()
def meta(n, ok, txt):
    print(('ok   ' if ok else 'FALHA'), n, txt, flush=True)
    if not ok: ERROS.append(n)
def q(fn, *a, **k):
    with contextlib.redirect_stdout(io.StringIO()): return fn(*a, **k)

FRENTES = ('reinos', 'terras', 'alma', 'tramas', 'oficina_viva')
_E = q(gera.mundo, 1)[0]; q(cria.nasce, _E, 'humano', 2, 'fio', 'Prova'); q(peso.entrada, _E)
_M = copy.deepcopy(_E); q(etapa_variedade.entra, _M, frentes=FRENTES)
_M['_novos'] = []; _E['_novos'] = []; EU = estado.eu(_M)
_BYTES = {True: pickle.dumps(_M), False: pickle.dumps(_E)}
import gc; gc.collect(); gc.freeze(); gc.set_threshold(200_000, 20, 20)


def mundo(marco=True):
    E = pickle.loads(_BYTES[marco]); estado.da_etapa_registra(E); G.carrega(); return E
def ap(E, *ef): q(lambda: estado.aplica(E, 'mestre', list(ef), texto='(segredo do Mestre) da prova'))      # calado: outra área pode dizer uma notícia dela quando o relógio anda
def lid(E): return E['gente'][EU]['lugar']
def carrega_(E, n=60): ap(E, *[['pessoa', EU, 'carga.' + b, 'soma', n] for b in ('metal:0', 'metal:1', 'metal:2', 'madeira:0', 'madeira:1', 'madeira:2', 'couro:0', 'carvão', 'comida')])
def rico(E, k, n):
    """a prata vem dos lugares (a do mundo não muda)"""
    falta = n
    for l, v in E['lugares'].items():
        tem = (v.get('estoque') or {}).get('prata', 0); x = min(tem, falta)
        if x > 0: ap(E, ['estoque', l, 'prata', 'soma', -x], ['pessoa', k, 'moedas', 'soma', x]); falta -= x
        if not falta: return
def casa(E, n=1, cantos=(), bocas=0, bolsa=600):
    """o personagem com oficina própria de nível n, com os cantos pedidos e `bocas` de gente"""
    rico(E, EU, bolsa)
    x = O._novo_ox(); x['nivel'] = n
    for lado in cantos: x['canto'][T.LADO_DE[lado]] = lado
    ap(E, ['pessoa', EU, 'marca.oficina_propria', 'poe', lid(E)], ['pessoa', EU, 'marca.oficina_paga', 'poe', E['relogio']['dia'] + 7], ['pessoa', EU, 'marca.oficina_x', 'poe', x])
    postos = ['fogueiro', 'oficial', 'caixeiro', 'vigia', 'mao_velha', 'aprendiz', 'oficial']
    for k, po in zip(O._adultos(E, lid(E), 9)[:bocas], postos): senta(E, k, po)
    return O.ox(E, EU)
def senta(E, *pares):
    """põe gente na casa pela porta de entrada do jogo: senta(E, quem, posto, quem, posto...)"""
    for k, po in zip(pares[::2], pares[1::2]): ef = O.entra_ef(E, k, po); assert ef, (k, po, O._cabe_mais_um(E, EU, po)); ap(E, *ef)
def dia(E, n=1):
    """o relógio anda um dia pelo gravador e chama a virada DE VERDADE dos três módulos que esta parte toca, na ordem do jogo. O mundo inteiro custa meio segundo de processador por dia:
    por isso só vira inteiro onde a prova o mede (a queda da C4, e a C11), sempre por `dia_todo`"""
    for _ in range(n):
        ap(E, ['relogio', 6]); of = ato._oficina_de(E)
        for m_ in (caixa, oficina_propria, O):
            q(m_.virada, E)
            if m_ is oficina_propria and of and ato._oficina_de(E) != of: G.avisa('queda.oficina', E, *of, 'calote')
def dia_todo(E, n=1):
    """n dias do jogo inteiro: ato.passa, com o corpo (come e dorme), o relógio e o mundo todo virando"""
    for _ in range(n):
        d0 = E['relogio']['dia']; folga(E)
        if E['gente'][EU]['estado'] != 'vivo': return
        if E['relogio']['dia'] == d0: q(ato.passa, E, EU, 6 - E['relogio']['bloco'], 'descansar', para=False)
def folga(E):
    """o descanso de verdade: come da carga e dorme até o corpo aguentar outra vez (o relógio e o mundo andam junto)"""
    for _ in range(8):
        c = E['gente'][EU]['corpo']
        if E['gente'][EU]['estado'] != 'vivo': return
        if c['fome'] and (E['gente'][EU].get('carga') or {}).get('comida', 0) < 1: ap(E, ['pessoa', EU, 'carga.comida', 'soma', 6])
        if c['fome']: q(ato.comer, E, EU, da_carga=True)
        if c['sono'] <= 1 and c['cansaco'] <= 1: return
        try: q(ato.dormir, E, EU, 3)
        except SystemExit: q(ato.dormir, E, EU, 3, chao=True)      # sem prata para a cama, dorme-se no chão, como o jogo manda
_BP = []
def mundo_p():
    """o mesmo mundo uns dias depois, vivido de verdade: alguém já lhe bateu à porta. (Achar quem bate custa ao mundo dois segundos de processador, uma vez; assim paga-se uma vez só, e não em cada mundo novo)"""
    if not _BP:
        import batida; E = mundo()
        for _ in range(8):
            dia_todo(E)
            if batida._L(E, EU): break
        E['_novos'] = []; _BP.append(pickle.dumps(E))
    E = pickle.loads(_BP[0]); estado.da_etapa_registra(E); return E
def segue(E, txt, vezes=20):
    """repete o comando (o `sim` só na primeira) até a obra acabar, com o corpo comum, descansando entre um e outro: (a última tela, as vezes)"""
    ok, t = com(E, txt); n = 1
    while ok and ('PAROU' in t or 'está guardado' in t) and n < vezes: folga(E); n += 1; ok, t = com(E, re.sub(r' sim$', '', txt))
    return t, n
def com(E, txt):
    """um comando pelo caminho do jogador: (saiu_bem, texto). Exceção que não é recusa sobe"""
    try: return True, q(O.comando, E, txt.split())
    except SystemExit as x: return False, str(x)
class Vigia:
    """A VIGIA DA CASA. Fica por cima do gravador e confere a casa inteira depois de cada comando e de cada virada (`ve(E, tela)`), por conta própria: não pergunta às portas do módulo se está certo.
    quem não é da casa não cobra, não gasta, não faz peça e não abre balcão; quem está fora não trabalha nem recebe; obra paga só some com frase que diz o que se perdeu, e os blocos não voltam atrás;
    nenhuma prata, matéria ou peça troca de mão, numa resposta, numa entrega ou num encontro marcado, entre quem não está junto;
    a VIRADA (o dia, a semana, o prazo) não toca na carga dele com ele fora de casa, e a peça que a casa fez então fica nela;
    PRONTO só se ficou pronto; canto, sócio, aprendiz e arca batem em todo registro; a prata e o metal que saíram dele têm linha na tela"""
    AREA = ('oficina_viva.py', 'legado.py', 'marca_viva.py')

    VIRADA = {'virada', 'dia', 'semana', 'mes', 'ano', '_dia_casa', '_semana_casa', '_mes_casa', '_requisicao_semana'}; ELE_FAZ = {'comando', 'c_responde'}
    def __init__(s): s.longe = 0; s.nasceu = set(); s.real = estado.aplica; s.ruins = []; s.n = 0; s.foi = {}; s.atos = []; s.obras = {}; s.meio = {}; s.pub = {}
    def novo(s): s.nasceu = set(); s.foi, s.atos, s.obras, s.meio, s.pub = {}, [], {}, {}, {}      # outro mundo
    def __enter__(s): estado.aplica = s._grava; return s
    def __exit__(s, *a): estado.aplica = s.real
    @staticmethod
    def presente(E, k): p = E['gente'].get(k) or {}; return p.get('estado') == 'vivo' and p.get('lugar') == O._m(E, EU).get('oficina_propria') and not estado.fora(E, k)
    def em_casa(s, E): return s.presente(E, EU) and not isinstance(O._m(E, EU).get('detido'), dict)      # nem na estrada, nem preso, nem na cela
    @staticmethod
    def registros(E):
        """{quem: [onde está escrito]}, lido do save"""
        m = O._m(E, EU); R = collections.defaultdict(list)
        for k, po in ((m.get('oficina_x') or {}).get('gente') or {}).items(): R[k].append(po)
        for a in (m.get('escola') or {}).get('L') or []: R[a['pid']].append('aprendiz')
        return R

    def _grava(s, E, tipo, ef=(), **k):
        """cada evento da área, antes de gravar: quem ele paga, faz trabalhar ou põe a bater"""
        f = sys._getframe(1); quem = []
        while f and len(quem) < 14:
            a = os.path.basename(f.f_code.co_filename)
            if a not in s.AREA and quem: break
            if a in s.AREA: quem.append(f.f_code.co_name)
            f = f.f_back
        if quem and E.get('relogio'):
            R = s.registros(E); [s.foi.setdefault(x, E['relogio']['dia']) for x in R]; ef = list(ef or ())
            trab = [x[1] for x in ef if x[0] == 'pessoa' and x[1] != EU and (x[2] == 'treino.forja' and 'semana' in quem or x[2] == 'moedas' and x[4] > 0 and x[1] in s.foi and ('paga_semana' in quem or R.get(x[1]) == ['caixeiro'] and any('vend' in y for y in quem)))]
            trab += [x[2]['feito_por'] for x in ef if x[:2] == ['item', 'nasce'] and x[2].get('feito_por') in s.foi and x[2].get('dono') == EU]      # a falsa do imitador que já foi da casa é negócio dele
            for x in trab:
                if not s.presente(E, x): s.ruins.append((E['relogio']['dia'], f'{x} trabalha ou recebe fora da casa', quem[:4], str(k.get('texto'))[:90]))
                elif x not in R and 'c_solta' not in quem: s.ruins.append((E['relogio']['dia'], f'{x} já não é da casa e trabalha ou recebe', quem[:4], str(k.get('texto'))[:90]))
            sai = collections.Counter()
            for x in ef:
                if x[0] == 'pessoa' and x[1] == EU and (x[2] == 'moedas' or x[2].startswith('carga.metal:')): sai[x[2]] += x[4]
            s.atos += [(quem[0], c, -n) for c, n in sai.items() if n < 0]
            p = E['gente'].get(EU) or {}; longe = not s.em_casa(E)
            if longe and p.get('estado') == 'vivo' and s.VIRADA & set(quem) and not s.ELE_FAZ & set(quem):
                for x in ef:
                    if x[0] == 'pessoa' and x[1] == EU and x[2].startswith('carga'): s.ruins.append((E['relogio']['dia'], 'a virada mexe na carga dele, longe', quem[:4], x[2:], str(k.get('texto'))[:90]))
                    if x[:2] == ['item', 'nasce'] and x[2].get('dono') == EU: s.longe += 1
                antes_ = {i for i, y in E['itens']['itens'].items() if y.get('dono') == EU} if any(x[:2] == ['item', 'nasce'] for x in ef) else None
            else: antes_ = None
        else: antes_ = None
        x = s.real(E, tipo, ef, **k)
        if antes_ is not None: s.nasceu |= {i for i, y in E['itens']['itens'].items() if y.get('dono') == EU} - antes_
        if set(quem) & {'resolve', '_vens', 'c_entrega', 'c_refaz', 'c_cuida', 'c_responde'} and E.get('relogio'): s._juntos(E, list(ef or ()), quem, k.get('texto'))
        return x

    def _juntos(s, E, ef, quem, texto):
        """QUEM TROCA ESTÁ JUNTO: a prata, a matéria ou a peça que muda de mão numa resposta, numa entrega ou num encontro marcado pede os dois no mesmo lugar, livres; e do que é dele nada sai com ele longe.
        (O ladrão não: a peça que volta vem pelo rastro ou pela guarda.)"""
        if any(f[:2] == ['item', 'nasce'] for f in ef) and 'c_responde' not in quem and '_vens' not in quem or '_abre_visita' in quem: return
        dele = {f[2] for f in ef if f[0] == 'pessoa' and f[1] == EU and (f[2] == 'moedas' or f[2].startswith('carga.')) and f[3] == 'soma' and f[4]} | {f[1] for f in ef if f[0] == 'item' and len(f) == 5 and f[2:4] == ['dono', 'poe'] and f[4] == EU}
        outros = {f[1] for f in ef if f[0] == 'pessoa' and f[1] != EU and (f[2] == 'moedas' or f[2].startswith('carga.')) and f[3] == 'soma' and f[4]} | {f[4] for f in ef if f[0] == 'item' and len(f) == 5 and f[2:4] == ['dono', 'poe'] and f[4] not in (None, EU)}
        if not dele: return
        p = E['gente'][EU]
        if O._fora(E, EU): s.ruins.append((E['relogio']['dia'], 'troca com ele na estrada, preso ou fora', quem[:4], sorted(dele), str(texto)[:90]))
        for k in outros:
            if E['gente'][k]['estado'] == 'vivo' and (O._fora(E, k) or E['gente'][k]['lugar'] != p['lugar']): s.ruins.append((E['relogio']['dia'], f'troca com {k}, que não está ali', quem[:4], sorted(dele), str(texto)[:90]))

    def ve(s, E, tela=''):
        """depois do comando ou do dia: `tela` é o que ele leu"""
        s.n += 1; r = lambda *a: s.ruins.append((E['relogio']['dia'],) + a); m = O._m(E, EU); x = m.get('oficina_x') or {}; lid_ = m.get('oficina_propria'); R = s.registros(E); notas = [str(y) for y in E['turno'].get('notas') or []]; lido = ' '.join([str(tela)] + notas); vivo = lambda k: (E['gente'].get(k) or {}).get('estado') == 'vivo'
        if E['gente'][EU]['estado'] != 'vivo': return
        for i in s.nasceu:      # nasceu na casa com ele longe: está na casa, ou ele já voltou a ela
            if (E['itens']['itens'].get(i) or {}).get('dono') == EU and not s.em_casa(E) and i not in (x.get('parede') or {}): r('a peça que a casa fez está na mão dele, longe', i)
        s.nasceu = set()
        for k, L in R.items():
            if len(L) > 1: r(k, 'em dois registros', L)
            if not lid_: r(k, 'é da casa que não existe')
            if not vivo(k): r(k, 'morreu e segue na casa')
        if any(po == 'aprendiz' for po in (x.get('gente') or {}).values()): r('aprendiz escrito no posto')
        for c in ('desde', 'deve'):
            if (extra := set(x.get(c) or {}) - set(R)): r(c, 'de quem não é da casa', extra)
        N = T.NIVEL.get(x.get('nivel') or 1); cantos = set((x.get('canto') or {}).values())
        if len(x.get('canto') or {}) > N['cantos'] or len(R) > N['bocas'] or [L[0] for L in R.values()].count('aprendiz') > T.VAGAS_APRENDIZ[x.get('nivel') or 1]: r('a casa tem mais do que o nível aguenta', x.get('nivel'), x.get('canto'), dict(R))
        for c in ('calado', 'consertando'):
            if (extra := set(x.get(c) or {}) - cantos): r(c, 'de canto que não há', extra)
        for lado, cs in (('balcao', ('parede', 'fregues')), ('bigorna_carro', ('armada',)), ('sino', ('sino',)), ('quarto_trancado', ('pergunta',)), ('brasa_velha', ('fria',))):
            for c in cs:
                if x.get(c) and lado not in cantos: r(c, 'sem o canto', lado)
        if x.get('pergunta') and x['pergunta'][1] not in R: r('pergunta de quem saiu', x['pergunta'])
        for c, k in (('vendida', x.get('vendida')), ('filial', (x.get('filial') or {}).get('pid'))):
            if k and not vivo(k): r(c, 'com um morto', k)
        # o balcão só atende com ele, o caixeiro ou o aprendiz da balança
        if lid_ and x and O.balcao_aberto(E, EU) and not (E['gente'][EU]['lugar'] == lid_ and not estado.fora(E, EU)) and not any(s.presente(E, k) and (L == ['caixeiro'] or L == ['aprendiz'] and any(a['pid'] == k and 'balança' in (a.get('licoes') or []) for a in m['escola']['L'])) for k, L in R.items()): r('balcão aberto sem ninguém')
        # a obra paga
        p_ = (m.get('oficina_x_perdida') or {}).get('x') or {}; agora = {}
        for onde, L in (('aberta', [x.get('obra')]), ('guardada', x.get('guardadas') or []), ('perdida', [p_.get('obra')] + (p_.get('guardadas') or []))):
            for o in L:
                if o:
                    ch = O._obra_chave(o)
                    if ch in agora: r('a mesma obra duas vezes', ch)
                    agora[ch] = o['feitos']
                    if onde == 'aberta' and x.get('nivel', 1) < o['nivel']: r('obra aberta que o nível não aguenta', ch)
        for ch, n in s.obras.items():
            if ch not in agora:
                pronta = ch[0] == 'nivel' and x.get('nivel', 0) >= ch[1] or ch[0] == 'canto' and ch[1] in cantos or ch[0] == 'filial' and bool(x.get('filial')) or 'ficou de pé' in lido
                if not pronta and not re.search(r'perdem-se|perderam-se', lido): r('obra paga sumiu sem frase', ch, lido[-200:])
            elif agora[ch] < n: r('blocos voltaram atrás', ch, n, agora[ch])
        s.obras = agora
        if (t := re.search(r'PRONTO\. A casa é agora .*?\(nível (\d)\)', str(tela))) and int(t[1]) != x.get('nivel'): r('PRONTO e o nível é outro', tela)
        if (t := re.search(r'PRONTO\. (.+) est[áã]o? de pé', str(tela))) and not any(O._nome_lado(l).lower() == t[1].lower() for l in cantos) and not x.get('filial'): r('PRONTO e o canto não está', tela)
        # o trabalho a meio com cada aprendiz (as lições, a peça de quem morreu), a obra pública e a escola: só some acabado, ou com frase; quem saiu leva-o consigo, e quem volta o traz
        esc = m.get('escola') or {}; meio = {}
        for a in esc.get('L') or []:
            for c, n in [*(a.get('meia') or {}).items(), *([('obra', a['obra'])] if a.get('obra') is not None else [])]: meio[(a['pid'], c)] = n
        guarda = {(f['pid'], c): n for f in esc.get('fora') or [] for c, n in [*(f.get('meia') or {}).items(), *([('obra', f['obra'])] if f.get('obra') is not None else [])]}
        for (k, c), n in s.meio.items():
            if (k, c) in meio: r('blocos com o aprendiz voltaram atrás', k, c) if meio[(k, c)] < n else None; continue
            a = next((a for a in [*(esc.get('L') or []), *(esc.get('fora') or [])] if a['pid'] == k), {})
            if c in (a.get('licoes') or []) or c == 'obra' and a.get('fica'): continue
            if not re.search(rf"Com {re.escape(E['gente'][k]['nome'])} (ficou por acabar|perdem-se)", lido): r('trabalho com o aprendiz sumiu sem frase', k, c, lido[-200:])
            if vivo(k) and guarda.get((k, c), -1) < n: r('quem saiu não levou o que estava a meio', k, c)
        s.meio = meio; pub = {}
        if m.get('obra_publica'): pub['obra pública'] = m['obra_publica']['feitos']
        if esc.get('obra'): pub['escola'] = esc['obra']['feitos']
        for c, n in s.pub.items():
            if c not in pub and not re.search(r'está de pé|A ESCOLA ABRE|perdem-se', lido): r(c, 'sumiu sem frase')
            elif pub.get(c, n) < n: r(c, 'os blocos voltaram atrás')
        s.pub = pub
        # a arca: nenhuma peça ao mesmo tempo nela e na mão de alguém
        for k, g in E['gente'].items():
            a = (g.get('marca') or {}).get('arca')
            for i in (a.get('pecas') or []) if isinstance(a, dict) else []:
                if (E['itens']['itens'].get(i) or {}).get('dono') == EU: r('peça na arca e na mão', i)
        # quem saiu por uns dias tem a volta marcada
        for k in s.foi:
            y = O._m(E, k).get('some')
            if vivo(k) and isinstance(y, dict) and y.get('casa') and not E['relogio']['dia'] <= y.get('volta', 0) <= E['relogio']['dia'] + 57: r(k, 'está fora e não tem volta')
        # o que saiu dele tem linha
        for fn, c, n in s.atos:
            if not re.search(rf'(?<!\d){int(n)}(?!\d)', lido) and not (n == 1 and re.search(r'\bum\b|\buma\b|\bo metal\b', lido)): r('saiu sem linha', fn, c, n, lido[-240:])
        s.atos = []


def poe_peca(E, cat=0, tipo='arma', fam='espada', de=None, **mais):
    it = itens.item(tipo, cat, familia=fam, feito_por=de or EU) if tipo == 'arma' else itens.item(tipo, cat, feito_por=de or EU)
    it.update(mais, dono=EU); antes = set(E['itens']['itens']); ap(E, ['item', 'nasce', it]); return (set(E['itens']['itens']) - antes).pop()
def lugar_(E, k): return E['gente'][k]['lugar']
def prata(E): import reinos; return round(reinos.prata_total(E), 6)      # a gente, os lugares, as arcas e os quatro cofres dos reinos


# ---------------------------------------------------------------------------------------------------------------------
def C1():
    ok = []
    A, B = mundo(False), mundo(True)
    for E in (A, B):
        rico(E, EU, 100); ap(E, ['pessoa', EU, 'marca.oficina_propria', 'poe', lid(E)], ['pessoa', EU, 'marca.oficina_paga', 'poe', E['relogio']['dia'] + 7], ['pessoa', EU, 'maestria.forja', 'poe', 4])
    for cat in (0, 2, 4):
        a, b = oficio.valor(A, EU, cat), oficio.valor(B, EU, cat)
        ok.append(a['soma'] == b['soma'] and a['chances'] == b['chances'])
    def linha(E): return (E['gente'][EU]['moedas'], (E['gente'][EU].get('marca') or {}).get('oficina_paga'), (E['gente'][EU].get('marca') or {}).get('oficina_propria'), oficina_propria.mesa(E))
    for d in range(30):
        for E in (A, B): ap(E, ['relogio', 6]); q(oficina_propria.virada, E)
        ok.append(linha(A) == linha(B))
    for E in (A, B): ap(E, ['pessoa', EU, 'moedas', 'soma', -E['gente'][EU]['moedas']])
    for d in range(40):
        for E in (A, B): ap(E, ['relogio', 6]); q(oficina_propria.virada, E)
        ok.append(linha(A) == linha(B))
    ok.append(linha(B)[2] is None)
    # o mundo sem o marco da etapa, inteiro: o feito com uma obra dele não grava chave da marca nem do legado, e escreve os mesmos eventos de antes
    A = mundo(False); g = next(k for k in sorted(A['gente']) if A['gente'][k].get('papel') == 'guarda' and A['gente'][k]['estado'] == 'vivo'); l = A['gente'][g]['lugar']
    for i, it in A['itens']['itens'].items():
        if it.get('dono') == g and it.get('uso') == 'arma': ap(A, ['item', i, 'uso', 'poe', None])
    i = poe_peca(A, 1); ap(A, ['item', i, 'dono', 'poe', g], ['item', i, 'uso', 'poe', 'arma'], ['mundo', 'oculto', nome_lamina.MARCO, 'poe', 1]); B = pickle.loads(pickle.dumps(A)); estado.da_etapa_registra(B); real = (marca_viva.fato_ef, marca_viva.dizer_ef)
    q(nome_lamina.feito, A, [g], 'caca', l, 'matou um lobo')
    marca_viva.fato_ef = marca_viva.dizer_ef = lambda *a, **k: []      # o módulo de antes: sem a área
    try: q(nome_lamina.feito, B, [g], 'caca', l, 'matou um lobo')
    finally: marca_viva.fato_ef, marca_viva.dizer_ef = real
    limpa = lambda E: pickle.dumps(json.loads(json.dumps({k: v for k, v in E.items() if not k.startswith('_')}, default=str, sort_keys=True)))
    novas = [k for k in A['mundo']['oculto'] if k.startswith(('peca/', 'oficina/', 'falsa/'))]; n_feitos = len(((A['mundo']['oculto'].get('lamina') or {}).get(i) or {}).get('feitos') or [])
    ok += [not novas, n_feitos == 1, limpa(A) == limpa(B), [(e['tipo'], e.get('efeitos')) for e in A['_novos']] == [(e['tipo'], e.get('efeitos')) for e in B['_novos']]]
    meta('C1', all(ok), f'neutro sem oficina_x: {sum(ok)} de {len(ok)} comparações iguais (obra em 3 categorias, 70 dias de paga, perda no atraso; sem o marco, o feito com obra dele deixa o save e os eventos como eram)')


def C2():
    E = mundo(); casa(E, 2); ap(E, ['relogio', 6])
    d = E['relogio']['dia']
    for _ in range(3): ap(E, ['relogio', 24])
    q_ = fila.marca_ef(E, 'tramas', 'x'); estado.aplica(E, 'variedade', q_, texto='(segredo do Mestre) da prova') if q_ else None
    agenda = [x for x in E['mundo']['oculto']['oficina/ritmo']['agenda']]
    n0 = len(caixa.abertos(E))
    r = O.abre(E, 'fugido', 'visita', lid(E), 'uma coisa', 5, {'a': 'x', 'c': 'y'}, 'c', {}, passo='volta_boa') if O.passo_pronto(E, 'volta_boa') else 'antes'
    for _ in range(12): ap(E, ['relogio', 24])
    estado.aplica(E, 'variedade', fila.marca_ef(E, 'tramas', 'x'), texto='(segredo do Mestre) da prova')
    fechada = O.abre(E, 'fugido', 'visita', lid(E), 'uma coisa', 5, {'a': 'x', 'c': 'y'}, 'c', {}, passo='volta_boa') is None and len(caixa.abertos(E)) == n0
    for _ in range(9): ap(E, ['relogio', 24])
    abre_ = O.abre(E, 'fugido', 'visita', lid(E), 'uma coisa', 5, {'a': 'x', 'c': 'y'}, 'c', {}, passo='volta_boa')
    cheia = not O.porta_livre(E)
    for i in range(6): caixa.nova(E, lid(E), f'outra coisa {i}', E['relogio']['dia'] + 60, {'a': 'x', 'b': 'y'}, {'a': [], 'b': []}, 'a')
    for _ in range(8): ap(E, ['relogio', 24])
    meta('C2', fechada and bool(abre_) and cheia and not O.porta_livre(E), f'fila ocupada segura a porta: {fechada}; com a vez, abre: {bool(abre_)}; 7 dias entre portas: {cheia}; caixa cheia segura: {not O.porta_livre(E)}')


def C3():
    res = collections.Counter(); ruins = []
    base = mundo(); casa(base, 4, ('balcao', 'mastim', 'brasa_velha'), bolsa=900); carrega_(base)
    ap(base, ['pessoa', EU, 'marca.caderno', 'poe', {'liga/x': {'t': 'uma liga', 'd': 1}}])
    k0 = next(k for k in O._adultos(base, lid(base), 9) if not O._serve_posto(base, k, 'aprendiz', EU)); senta(base, k0, 'aprendiz')
    for i in range(3): iid = poe_peca(base, 1)
    y = O.ox(base, EU); y['parede'][iid] = ['justo', 1]; y['vendas'] = [[1, 100]]; ap(base, ['pessoa', EU, 'marca.oficina_x', 'poe', y])
    B = pickle.dumps(base); sem = []
    ladrao = O._adultos(base, lid(base), 9)
    for k in T.VISITAS:
        for letra in ('a', 'b', 'c', None):
            E = pickle.loads(B)
            d = O._visita_pede(E, EU, k)
            if d is None:      # o que o mundo pequeno não dá, monta-se à mão
                q_, o_ = ladrao[1], ladrao[2]
                d = dict(ladrao=dict(quem=q_, iid=iid, salto=False), selo=dict(quem=q_, outro=o_, taxa=5), recruta=dict(quem=q_, rapaz=k0), curioso=dict(quem=q_, preco=30), fugido=dict(quem=q_),
                         comprador=dict(quem=q_, total=900), fumaca=dict(quem=q_))[k]
                if k == 'comprador': rico(E, q_, 320)
                if k not in sem: sem.append(k)
            elif k in ('comprador', 'curioso'): rico(E, d['quem'], 320)
            if k == 'ladrao': x_ = O.ox(E, EU); x_['canto'] = {}; ap(E, ['pessoa', EU, 'marca.oficina_x', 'poe', x_])
            p0 = prata(E)
            try:
                xid = None; tent = 0
                while not xid and tent < 8:
                    xid = q(O._abre_visita, E, dict(k=k, dados=d)); tent += 1
                    if xid == 'barrado': xid = None
                if not xid or xid == 'barrado': ruins.append(f'{k}: não abriu'); continue
                if letra: ok, t = com(E, f'responde {xid} {letra}')
                else: dia(E, 7); ok, t = True, ''
                if not ok: res['recusa'] += 1; assert 'não cabe' in t, t
                else:
                    res['feito'] += 1; assert E['mundo']['caixa'][xid]['fim'] is not None
                    ok2, t2 = com(E, f'responde {xid} {letra or "c"}'); assert not ok2, 'resolveu duas vezes'
                    assert not (E['mundo']['oculto'].get('oficina/visita') or {}).get('aberta') or (E['mundo']['oculto']['oficina/visita']['aberta'] or {}).get('xid') != xid
                assert abs(prata(E) - p0) < 1e-6, f'prata {prata(E) - p0}'
                v = estado.valida(E); assert not v, v[:2]
                dia(E, 60); assert abs(prata(E) - p0) < 1e-6, f'prata depois {prata(E) - p0}'
            except Exception as e: ruins.append(f'{k}/{letra}: {type(e).__name__} {e}')
    meta('C3', not ruins and not O.FALHAS, f'7 visitas x (a, b, c, prazo): {res["feito"]} resolvidas uma vez, {res["recusa"]} recusadas com o porquê; montadas à mão: {sem or "nenhuma"}' + (f'; RUINS: {ruins[:4]} {O.FALHAS[:2]}' if ruins or O.FALHAS else ''))


def C4():
    ok = []; txt = []
    for n in range(1, 6):
        E = mundo(); casa(E, n, bocas=T.NIVEL[n]['bocas'], bolsa=900); c = O.custo_semana(E, EU); b0, p0 = E['gente'][EU]['moedas'], prata(E)
        for _ in range(8): ap(E, ['relogio', 6])
        pago_proprio = sum(v for k, v in c['paga'].items() if k == EU); q(oficina_propria.virada, E)
        saiu = b0 - E['gente'][EU]['moedas']
        ok.append(saiu == c['total'] and abs(prata(E) - p0) < 1e-6 and not estado.valida(E)); txt.append(f'{n}:{saiu}')
    # o atraso
    E = mundo(); casa(E, 3, ('mastim', 'brasa_velha', 'balcao'), bocas=3, bolsa=0); ap(E, ['pessoa', EU, 'moedas', 'soma', -E['gente'][EU]['moedas']])
    niveis = []; notas = []; telas = []
    for d in range(90):
        dia(E)
        n = O.nivel(E, EU) if (E['gente'][EU]['marca'] or {}).get('oficina_propria') else 0
        if not niveis or niveis[-1] != n: niveis.append(n)
        if n:      # toda tela diz a paga pelo mesmo dia: a que falhou, com a mesma frase da mesa, e nunca "a próxima" num dia que já passou
            t = com(E, 'casa')[1]; at = O.atraso_diz(E, EU); px = [int(y) for y in re.findall(r'próxima no Dia (\d+)', t)]; telas += [(E['relogio']['dia'], t[:300])] if any(y < E['relogio']['dia'] for y in px) or at and (at not in t or at not in str(oficina_propria.mesa(E))) or not at and 'ATRASADA' in t else []
    falhou = [t for t in E['turno'].get('notas', []) if 'não deu a paga' in t]; ok.append(not telas and len(falhou) == 1 and 'desce para o nível 2 no Dia' in falhou[0]); ok.append(not [t for t in E['turno'].get('notas', []) if re.search(r'\b(a a|o o|A a) ', t)])
    notas = [t for t in E['turno'].get('notas', []) if 'atrasou' in t and 'desce' in t]
    ok.append(niveis == [3, 2, 1, 0]); ok.append(len(notas) == 2 and all('saiu' in t or 'foi embora' in t for t in notas))
    ok.append(isinstance(E['gente'][EU]['marca'].get('oficina_x_perdida'), dict))
    ok.append(not estado.valida(E))
    # a queda se conta uma vez: a multa é uma só, pela porta do jogo, também com outra queda grave por perto
    import quedas
    for graves in ([1], [1, 2]):
        E = mundo_p(); ap(E, ['pessoa', EU, 'marca.oficina_propria', 'poe', lid(E)], ['pessoa', EU, 'marca.oficina_paga', 'poe', E['relogio']['dia'] - 24], ['pessoa', EU, 'moedas', 'soma', -E['gente'][EU]['moedas']]); real = quedas.graves; quedas.graves = lambda *a, g=graves: g
        avisos = []; av = G.avisa; G.avisa = lambda n_, *a, **k: (avisos.append(n_), av(n_, *a, **k))[1]
        try: dia_todo(E, 7)      # o mundo inteiro, pela porta do jogo: a queda chega nesta semana
        finally: quedas.graves = real; G.avisa = av
        nos_ = [n_ for n_ in (E['gente'][EU]['marca'].get('nos') or {}).values() if n_.get('tipo') == 'multa']
        ok.append(avisos.count('queda.oficina') == 1 and len(nos_) <= 1 and all(n_['valor'] == 60 for n_ in nos_) and not E['gente'][EU]['marca'].get('oficina_propria') and not estado.valida(E)); quedas_ = f'{avisos.count("queda.oficina")} aviso, multas {[n_["valor"] for n_ in nos_]}'
    # a casa só
    E = mundo(); casa(E, 3, ('mastim', 'brasa_velha'), bocas=3, bolsa=0); ap(E, ['pessoa', EU, 'moedas', 'soma', 14 - E['gente'][EU]['moedas']])
    for _ in range(8): dia(E)
    ok.append(E['gente'][EU]['moedas'] == 0 and 'mastim' in O.ox(E, EU)['calado'] and O.nivel(E, EU) == 3 and len(O.ox(E, EU)['gente']) == 3)
    meta('C4', all(ok), f'paga por nível {" ".join(txt)} igual à da tela; atraso {niveis}; {len(notas)} quedas ditas; a queda: {quedas_}; bolsa só para a casa: cantos calam e a gente espera: {ok[-1]} ({sum(ok)}/{len(ok)})')


def C5():
    ok = {}; vezes = {}
    for lado, canto in T.LADO_DE.items():
        E = mundo_p(); folga(E); casa(E, 4, bolsa=900); carrega_(E)
        nome, pr, blocos, bens, faz, cobra, cala = T.CANTO[canto][lado]; S = pickle.dumps(E)
        b0 = E['gente'][EU]['moedas']; m0 = dict(E['gente'][EU]['carga']); c0 = O.custo_semana(E, EU)['total']; p0 = prata(E)
        s_ = (E['gente'][EU]['moedas'], estado.agora(E)); bem, t = com(E, f'casa canto {lado}'); so_diz = bem and 'sim' in t and str(blocos) in t and s_ == (E['gente'][EU]['moedas'], estado.agora(E)) and not (O.ox(E, EU) or {}).get('obra')
        t, vezes[lado] = segue(E, f'casa canto {lado} sim'); tem = O.tem_lado(E, lado) and so_diz
        pago = all(m0.get(b, 0) - E['gente'][EU]['carga'].get(b, 0) == n for b, n in bens.items() if b not in ('comida', 'carvão'))
        v1 = not estado.valida(E) and abs(prata(E) - p0) < 1e-6      # e o conserto, de corpo descansado, na mesma casa com o canto calado
        E = pickle.loads(S); estado.da_etapa_registra(E); x = O.ox(E, EU); x['canto'][canto] = lado; x['calado'][lado] = True; ap(E, ['pessoa', EU, 'marca.oficina_x', 'poe', x]); p0 = prata(E)
        calou = not O.tem_lado(E, lado); segue(E, f'casa conserta {lado}')
        ok[lado] = tem and v1 and pago and calou and O.tem_lado(E, lado) and T.ONDE_AGE.get(lado) and not estado.valida(E) and abs(prata(E) - p0) < 1e-6
    meta('C5', all(ok.values()) and not O.FALHAS, f'{sum(map(bool, ok.values()))} de 12 lados: diz o preço e espera o sim, constrói (com o corpo comum, em 1 a {max(vezes.values())} vezes), cobra, cala, conserta' + ('' if all(ok.values()) else ' FALTOU ' + ', '.join(k for k, v in ok.items() if not v)))


def C6():
    ok = []; L = []
    for n in (2, 5):
        for cantos in (('brasa_velha', 'pedra_viva'), ('brasa_velha',), ('bigorna_carro',)):
            for cat in range(5):
                E = mundo(); casa(E, n, cantos); ap(E, ['lugar', lid(E), 'oficina', 'poe', 0])
                if 'bigorna_carro' in cantos: x = O.ox(E, EU); x['armada'] = lid(E); ap(E, ['pessoa', EU, 'marca.oficina_x', 'poe', x])
                A = copy.deepcopy(E); A['gente'][EU]['marca'].pop('oficina_x'); a = oficio.valor(A, EU, cat); b = oficio.valor(E, EU, cat)
                d = b['soma'] - a['soma']; teto = 5 if cat >= 3 else 7; L.append(d)
                ch = oficio.dist_valor(b['soma'], b['teto'], -1)
                ok.append(d <= teto and (b.get('soma_ate') is not None or ch == b['chances']))
    meta('C6', all(ok), f'{sum(ok)} de {len(ok)} contas dentro do teto, com a chance da tela igual à do dado; a casa soma de {min(L)} a {max(L)}')


def vale_na_loja(E, iid):
    """o que a loja da vila dá pela peça (a mesma conta nos dois lados)"""
    return mercado.paga_peca(E, EU, E['itens']['itens'][iid])


def C7():
    E = mundo(); pv = [(vale_na_loja(E, poe_peca(E, c)), int(mercado.valor(itens.item('arma', c, familia='espada')))) for c in (0, 1, 2)]
    razao = {}; vmax = 0; tot_v = collections.Counter()
    for modo in T.LOJA:
        loja = balc = 0
        for s in range(20 if 'longa' in sys.argv else 3):
            E = mundo(); casa(E, 3, ('balcao',), bolsa=200); r = random.Random(100 + s); vendas = 0
            for sem in range(52):
                ap(E, ['relogio', 42])
                cat = r.choices((0, 1, 2), (70, 25, 5))[0]; iid = poe_peca(E, cat)
                loja += vale_na_loja(E, iid)
                x = O.ox(E, EU); x['fregues'] = None
                while len(x['parede']) >= O._vagas_parede(E, EU):       # o encalhe mais velho vai à loja
                    velho = next(iter(x['parede'])); x['parede'].pop(velho); balc += vale_na_loja(E, velho); ap(E, ['item', velho, 'dono', 'poe', None], ['item', velho, 'onde', 'poe', lid(E)])
                x['parede'][iid] = [modo, E['relogio']['dia']]; ap(E, ['pessoa', EU, 'marca.oficina_x', 'poe', x])
                q(O._loja_semana, E, EU)
                f = O.ox(E, EU).get('fregues')
                n0 = len(O.ox(E, EU)['vendas'])
                if f: com(E, 'casa vende sim')
                y = O.ox(E, EU)
                if len(y['vendas']) > n0 or (f is None and y['vendas'] and y['vendas'][-1][0] == E['relogio']['dia']): balc += y['vendas'][-1][1]; vendas += 1
            for velho, v_ in O.ox(E, EU)['parede'].items(): balc += vale_na_loja(E, velho)
            vmax = max(vmax, vendas); tot_v[modo] += vendas
        razao[modo] = round(balc / max(1, loja), 2)
    meta('C7', all(1.1 <= v <= 1.4 for v in razao.values()) and vmax <= 52 and not O.FALHAS, f'balcão / loja em um ano ({20 if "longa" in sys.argv else 3} sementes, uma peça por semana): {razao}; no máximo {vmax} vendas em 52 semanas; vendas somadas {dict(tot_v)}; a loja paga Comum/Incomum/Rara {pv}')


def C8():
    ok = []
    for n in (1, 3, 5):
        E = mundo(); casa(E, n); r = 0; ch = O.chance_visita(E, EU)
        for m in range(200):
            ap(E, ['relogio', 168])
            r += estado.sorte(E, 'oficina|mes').random() * 100 < ch
        ok.append((ch, r / 2))
    meta('C8', all(abs(a - b) <= 6 for a, b in ok) and sum(abs(a - b) <= 3 for a, b in ok) >= 2, f'olho x medido (200 meses): {ok}')


def C9(sementes=None, dias=364):
    sementes = sementes or (8 if 'longa' in sys.argv else 4)
    tot = collections.Counter(); passos = collections.defaultdict(list); juntas = 0; t_dia = []; bytes_ = []; mesa_max = 0; ex = []
    for s in range(sementes):
        E = mundo_p(); casa(E, 3, ('balcao', 'mastim'), bocas=1, bolsa=1500); carrega_(E); r = random.Random(900 + s); d0 = E['relogio']['dia']; portas = []; visto = set()
        for i in range(3): poe_peca(E, 1)
        fregueses = O._adultos(E, lid(E), 9)[1:]      # oito obras vendidas, assinadas, na mão de gente da vila (o caso do ritmo do desenho)
        for i in range(8):
            v_ = itens.item('arma', i % 2, familia='espada', feito_por=EU) if i % 3 else itens.item('escudo', i % 2, feito_por=EU)
            v_['dono'] = fregueses[i % len(fregueses)]; v_['sinete'] = EU; ap(E, ['item', 'nasce', v_])
        for d in range(dias):
            t = time.process_time()
            try: dia(E)
            except Exception: ex.append(traceback.format_exc()); break
            t_dia.append(time.process_time() - t)
            for a in ('tramas', 'alma'):
                if r.random() < .08:
                    ef = fila.marca_ef(E, a, 'k') if fila.vez(E, a) else fila.espera_ef(E, a)
                    if ef: estado.aplica(E, 'variedade', ef, texto='(segredo do Mestre) da prova')
            oc_ = E['mundo']['oculto']
            for a, c_ in (('volta', 'aberta'), ('dilema', 'aberto'), ('visita', 'aberta')):
                x = (oc_.get('oficina/' + a) or {}).get(c_)
                if x and x['xid'] not in visto and not x.get('reaberta'):      # a mesma porta que volta depois de perguntar não é outra
                    visto.add(x['xid']); tot['passa' if x['k'] == 'passa' else a] += 1; portas.append(E['relogio']['dia'])
                    cx = E['mundo']['caixa'][x['xid']]
                    if r.random() < .7: com(E, f"responde {x['xid']} {r.choice(list(cx['opcoes']))}")
            if d % 7 == 0: E['mundo'].setdefault('caixa', {})
            mesa_max = max(mesa_max, len('\n'.join(O.mesa(E)).encode()))
            for n, k in (oc_.get('oficina/ritmo') or {}).get('agenda') or []: pass
            for k in (oc_.get('oficina/ritmo') or {}).get('ja') or []:
                if (s, k) not in visto: visto.add((s, k)); passos[k].append(E['relogio']['dia'] - d0)
        juntas += sum(b - a < 7 for a, b in zip(portas, portas[1:]))
        v = estado.valida(E)
        if v: ex.append(str(v[:3]))
    med = {k: round(v / sementes, 1) for k, v in tot.items()}
    if ex: print(ex[0][-900:])
    meta('C9', not ex and not juntas and not O.FALHAS and 5 <= med.get('volta', 0) <= 12 and 2 <= med.get('dilema', 0) <= 9, f'por ano ({sementes} sementes, {dias} dias): {med}; duas portas em 7 dias: {juntas}; passos da entrada (dia médio/sementes): ' +
         ', '.join(f'{k} {round(sum(v) / len(v))}/{len(v)}' for k, v in sorted(passos.items())) + f'; {O.FALHAS[:2]}')
    meta('C10', mesa_max <= T.MESA_BYTES and sum(t_dia) / max(1, len(t_dia)) <= .08, f'MESA até {mesa_max} bytes; um dia inteiro (caixa, paga e oficina) {1000 * sum(t_dia) / max(1, len(t_dia)):.1f} ms')


def C11(n=None):
    with Vigia() as vg: _c11(vg, n)
def _c11(vg, n):
    longa = 'longa' in sys.argv; n = n or (600 if longa else 230)
    cont = collections.Counter(); feitos = collections.Counter(); ex = []; telas = []; dias_ = 0; todo = 0; caros = 0
    r = random.Random(77)
    # quem joga: sozinho e sem preparo (nível 1, bolsa curta, casa vazia); a casa cheia (nível 5, gente em cada posto, cantos, matéria); e quem perdeu a casa e anda pelos lugares
    for caso, parte in (('sozinho', .3), ('acompanhado', .45), ('sem casa', .25)):
        E = mundo_p()
        if caso == 'sozinho': casa(E, 1, bolsa=150); ap(E, ['pessoa', EU, 'carga.metal:0', 'soma', 8], ['pessoa', EU, 'carga.madeira:0', 'soma', 8])
        elif caso == 'acompanhado':
            casa(E, 4, ('balcao', 'arca_funda', 'mesa_comprida', 'brasa_velha'), bocas=4, bolsa=2500); carrega_(E, 200); ap(E, ['pessoa', EU, 'maestria.forja', 'poe', 4], ['pessoa', EU, 'fama', 'soma', 8])
        else: casa(E, 3, ('balcao', 'arca_funda'), bolsa=400); carrega_(E, 20); com(E, 'casa conta guarda 90'); ap(E, ['pessoa', EU, 'marca.oficina_propria', 'poe', None]); G.avisa('queda.oficina', E, EU, lid(E), 'calote')
        if caso == 'acompanhado':          # dois aprendizes, chamados pelos comandos do jogo
            for k_ in [k for k, p_ in sorted(E['gente'].items()) if p_.get('lugar') == lid(E) and k != EU and p_['estado'] == 'vivo' and not O._serve_posto(E, k, 'aprendiz', EU)][:4]: com(E, f'casa posto {k_} aprendiz'); com(E, f'casa posto {k_} aprendiz sim'); folga(E)
        aqui = O._adultos(E, lid(E), 0); lugares = [l for l, v in E['lugares'].items() if v.get('pop')]; d0 = E['relogio']['dia']
        for i in range(6): poe_peca(E, r.randrange(3))
        ap(E, ['pessoa', EU, 'carga.ferro-do-brejo:1', 'soma', 4])
        for i in range(2 if caso == 'sozinho' else 5):
            j = poe_peca(E, i % 2, fam='espada'); ap(E, ['item', j, 'dono', 'poe', aqui[i % len(aqui)]]); marca_viva._ap(E, marca_viva.fato_ef(E, j, ('salvou', 'quebrada')[i % 2], lid(E), aqui[i % len(aqui)]), 'da prova')
        vg.novo(); vg.ve(E)
        def peca(): L = [i for i, it in E['itens']['itens'].items() if it.get('dono') == EU]; return r.choice(L) if L else 'i9999'
        def quem():
            L = list(O.da_casa(E, EU)) if r.random() < .4 else [k for k in aqui if E['gente'][k]['estado'] == 'vivo']
            return r.choice(L or aqui)
        def falta_lado(): x = O.ox(E, EU) or {}; o = x.get('obra') or {}; c_ = x.get('canto') or {}; L = [l for l in T.LADO_DE if not c_.get(T.LADO_DE[l])]; L = L if L and r.random() < .8 else [l for l in T.LADO_DE if c_.get(T.LADO_DE[l]) != l]; return o.get('lado') or r.choice(L or list(T.LADO_DE))
        def calado(): return r.choice(sorted((O.ox(E, EU) or {}).get('calado') or {}) or list(T.LADO_DE))
        def parede(): return r.choice(sorted((O.ox(E, EU) or {}).get('parede') or {}) or [peca()])
        def aprendiz(): return r.choice([a_['pid'] for a_ in legado_.em_casa(E)] or [quem()])
        def lic(): k = aprendiz(); return f'casa licao {k} {r.choice([y for y in legado_.T.LICOES if y not in (legado_.linha(E, k) or {}).get("licoes", [])] or ["fogo"])}'
        def arca_(): L = (O._m(E, EU).get('arca') or {}).get('pecas'); return r.choice(L) if L else peca()
        import legado as legado_
        sim = lambda: ' sim' if r.random() < .6 else ''
        gera_ = [lambda: 'ver', lambda: 'casa ver', lambda: 'marca', lambda: 'casa sobe' + sim(), lambda: 'casa sobe' + sim(), lambda: 'casa desce' + sim() if r.random() < .08 else 'casa sobe 3' + sim(), lambda: f'casa canto {falta_lado()}' + sim(), lambda: f'casa canto {falta_lado()}' + sim(), lambda: f'casa conserta {calado()}',
                 lambda: f'casa posto {quem()} {r.choice(list(T.POSTO))}', lambda: f'casa posto {quem()} {r.choice(list(T.POSTO))} sim', lambda: f'casa solta {quem()}', lambda: f'casa vende {peca()} {r.choice(list(T.LOJA))}', lambda: f'casa vende {peca()} {r.choice(list(T.LOJA))}',
                 lambda: f'casa vende {peca()} justo fiado={quem()}', lambda: f'casa vende {r.choice(["sim", "nao"])}', lambda: f'casa tira {parede()}', lambda: f'casa fundos {peca()}' + sim(), lambda: f'casa guarda {peca()}', lambda: 'casa guarda metal:0=2',
                 lambda: f'casa retira {arca_()}', lambda: 'casa retira metal:0=1', lambda: f'casa {r.choice(["guarda", "retira"])} {r.choice(["ferro-do-brejo:1", estado.nome_bem("ferro-do-brejo:1")])}=1', lambda: (lambda y: f'casa guarda {y} {y}')(peca()), lambda: f'casa publica preco {r.choice([z for L_ in legado_.T.RESPOSTAS_VENTO.values() for z in L_])}', lambda: 'casa arma', lambda: 'casa mesa', lambda: 'casa mostra', lambda: 'casa acode', lambda: 'casa larga' + sim() if r.random() < .2 else 'casa ver',
                 lic, lic, lambda: f'casa licao {aprendiz()} obra', lambda: f'casa porta {aprendiz()} {r.choice(lugares)}' + sim(), lambda: 'casa escola', lambda: f'casa escola funda {quem()} {r.choice(["paga", "precisa"])} tudo {r.choice(["nada", "casa"])}' + sim(),
                 lambda: 'casa publica', lambda: f'casa publica {r.choice(list(legado_.T.PUBLICA))}' + sim(), lambda: 'casa publica preco', lambda: f'casa cuida {peca()}', lambda: 'casa cuida fogo', lambda: 'casa escreve', lambda: f'casa conta {quem()}', lambda: f'casa conta {r.choice(["guarda", "tira"])} {r.randrange(1, 40)}',
                 lambda: f'casa testa {r.choice(["oficina", "livro", "martelo"])} {quem()}', lambda: f'sinal {peca()} {r.choice(["poe", "tira", "costura", "muda"])}' + sim(), lambda: f'olha {peca()}', lambda: 'imitador', lambda: f'refaz {(marca_viva.partidas(E) or [[peca()]])[0][0]}' + sim(),
                 lambda: f'entrega {peca()} como={r.choice(["certa", "recusa"])}', lambda: 'confessa', lambda: f'casa filial {r.choice(lugares)} {quem()}' + sim(), lambda: 'casa nada', lambda: f'casa canto {falta_lado()} 2']
        def cabe():
            """o que a tela lhe mostra que dá para fazer agora: metade dos comandos sai daqui"""
            x = O.ox(E, EU) or {}; L = []; meus = [i for i, it in E['itens']['itens'].items() if it.get('dono') == EU and not it.get('uso')]; A = O._m(E, EU).get('arca') or {}; pc = r.choice(meus) if meus else None; o_ = x.get('obra') or {}; perto = [k for k in O._adultos(E, lid(E), 0)]
            if pc: L += [f'sinal {pc} poe', f'olha {pc}', f'casa cuida {pc}']
            if pc and O.tem_lado(E, 'arca_funda'): L += [f'casa guarda {pc}', 'casa guarda metal:0=2', 'casa conta guarda 15']
            if (v_ := legado_.vento_de(E, lid(E))) and v_['k'] in legado_.T.RESPOSTAS_VENTO and not v_.get('resp'): L += ['casa publica preco'] + [f'casa publica preco {z}' for z in legado_.T.RESPOSTAS_VENTO[v_['k']]]
            if A.get('pecas'): L.append(f"casa retira {r.choice(A['pecas'])}")
            if A.get('prata'): L += ['casa conta tira 5'] + ([f'casa conta {r.choice(perto)}'] if perto else [])
            if A.get('bens'): L.append('casa retira metal:0=1')
            if x.get('parede'): L.append(f'casa tira {parede()}')
            if (ab_ := marca_viva._aberto(E)):      # a encomenda aceita: as peças que ela pede (feitas para ela, se não há) e as palavras da tela
                q_ = marca_viva.T.DILEMAS[ab_['k']]; ids_ = []
                if not q_.get('custo'):
                    serve = [i for i in meus if E['itens']['itens'][i]['tipo'] in q_['peca'][0] and E['itens']['itens'][i]['cat'] >= q_['peca'][1] and (not q_.get('familia') or E['itens']['itens'][i].get('familia') == q_['familia'])]
                    while len(serve) < marca_viva._quantas(ab_): serve.append(poe_peca(E, q_['peca'][1], q_['peca'][0][0], q_.get('familia') or 'espada'))
                    ids_ = serve[:marca_viva._quantas(ab_)]
                L += ['entrega ' + ' '.join(ids_ + ['como=' + r.choice(list(marca_viva._bigorna(ab_)))]) + z for z in ('', '', ' assim', ' assim')] * 2
            if pc and O.tem_lado(E, 'balcao'): L += [f'casa vende {pc} {r.choice(list(T.LOJA))}'] + ([f'casa vende {pc} justo fiado={r.choice(perto)}'] if perto else [])
            if pc and O.tem_lado(E, 'porta_fundos'): L += [f'casa fundos {pc}', f'casa fundos {pc} sim']
            if x.get('fregues'): L.append('casa vende ' + r.choice(('sim', 'nao')))
            for lado_, cmd_ in (('mesa_comprida', 'casa mesa'), ('bigorna_carro', 'casa arma')):
                if O.tem_lado(E, lado_): L.append(cmd_)
            if x.get('sino'): L.append('casa acode')
            if x.get('pergunta'): L.append('casa mostra')
            if o_: L += [{'canto': f"casa canto {o_.get('lado')}", 'conserta': f"casa conserta {o_.get('lado')}", 'nivel': 'casa sobe', 'filial': f"casa filial {o_.get('lid')} {o_.get('pid')}"}.get(o_.get('k'), 'casa ver')] * 2
            elif x.get('calado'): L.append(f'casa conserta {calado()}')
            if O.da_casa(E, EU): L.append(f"casa solta {r.choice(sorted(O.da_casa(E, EU)))}")
            for k in perto[:12]:
                for po in T.POSTO:
                    if x and k not in O.da_casa(E, EU) and not O._serve_posto(E, k, po, EU): L += [f'casa posto {k} {po}'] if ' '.join(['casa posto', k, po]) not in telas_c else [f'casa posto {k} {po} sim']; break
            if legado_.em_casa(E): L += [lic(), lic()]
            if marca_viva.partidas(E): L += [f'refaz {marca_viva.partidas(E)[0][0]}', f'refaz {marca_viva.partidas(E)[0][0]} sim']
            return r.choice(L) if L else 'casa ver'
        telas_c = set()
        def encomenda():
            """a encomenda aceita: entrega-se do jeito que ela pede, com o que ele tem"""
            reg = marca_viva._aberto(E)
            if not reg: return None
            q_ = marca_viva.T.DILEMAS[reg['k']]; w = r.choice(list(q_['bigorna']) + ['recusa']); return 'entrega ' + (' '.join([peca() for _ in range(marca_viva._precisa(reg['k'], reg['letra']))]) + ' ' if q_.get('peca') else '') + f'como={w}' + (' assim' if r.random() < .5 else '')
        peso = [[0, 0] for _ in gera_]
        for i in range(int(n * parte)):
            if E['gente'][EU]['estado'] != 'vivo': break
            abertas = [a for a in O._abertas(E) if E['mundo']['caixa'].get(a['xid'], {}).get('fim') is None and not a.get('letra')]
            if abertas and r.random() < .5: a = r.choice(abertas); txt = f"responde {a['xid']} {r.choice(list(E['mundo']['caixa'][a['xid']]['opcoes']))}"
            elif r.random() < .55: txt = cabe(); j_ = None
            else:                                  # o que já se fez neste caso sai mais do que o que só se recusou; nada deixa de sair
                j_ = r.choices(range(len(gera_)), [max(.1, (1 + b_) / (1 + b_ + m_)) for b_, m_ in peso])[0]; txt = (encomenda() if r.random() < .3 else None) or gera_[j_]()
            j_ = None if abertas and txt.startswith('responde') else j_; telas_c.add(txt); semana_ = O.custo_semana(E, EU)['total'] if O._lid(E, EU) else 0; antes = prata(E); bolsa_ = E['gente'][EU]['moedas']; rel_ = estado.agora(E); obra_ = any((O.ox(E, EU) or {}).get(k_) for k_ in ('obra',)) or bool(O._m(E, EU).get('obra_publica')) or bool((O._m(E, EU).get('escola') or {}).get('obra'))
            try:
                ok, t = com(E, txt); cont['feito' if ok else 'recusa'] += 1; telas.append(t or ''); vg.ve(E, t); ex += [f'vigia: {y} depois de {txt}' for y in vg.ruins]; vg.ruins = []
                if j_ is not None: peso[j_][0 if ok else 1] += 1
                if ok: feitos[' '.join(txt.split()[:2]) if txt.startswith('casa') else txt.split()[0]] += 1
                if abs(prata(E) - antes) > 1e-6: ex.append(f'prata {prata(E) - antes} em {txt}')
                # nada caro sem aviso num comando anterior: sem `sim`, sem porta aberta e sem obra começada, um comando não leva mais de 20 de prata nem mais de 6 blocos
                # (a paga da semana, que a tela diz sempre, cai no dia dela, também se o dia vira durante um comando)
                caro = bolsa_ - E['gente'][EU]['moedas'] > 20 + (semana_ if rel_ // 6 != estado.agora(E) // 6 else 0) or estado.agora(E) - rel_ > 6; caros += caro
                if txt.startswith('casa conta guarda ') and bolsa_ - E['gente'][EU]['moedas'] == int(txt.split()[-1]) and estado.agora(E) - rel_ <= 6: caro = False      # guardar na arca não é custo: a prata continua dele, na quantia que ele mesmo disse
                if caro and not txt.endswith('sim') and not txt.startswith(('responde', 'entrega')) and not obra_: ex.append(f'caro sem aviso: {txt} levou {bolsa_ - E["gente"][EU]["moedas"]} de prata e {estado.agora(E) - rel_} blocos')
            except Exception: ex.append(txt + '\n' + traceback.format_exc()[-700:])
            if E['gente'][EU]['estado'] == 'vivo' and max(E['gente'][EU]['corpo'][c_] for c_ in ('cansaco', 'sono')) >= 5 and (longa or r.random() < .5): folga(E)
            if r.random() < .5:
                antes = prata(E)
                try: k_ = r.choice((1, 1, 1, 3, 7, 14)); (dia_todo if longa and k_ < 14 else dia)(E, k_)
                except (Exception, SystemExit): ex.append('dia\n' + traceback.format_exc()[-900:]); break
                vg.ve(E); ex += [f'vigia: {y} depois do dia' for y in vg.ruins]; vg.ruins = []
                if abs(prata(E) - antes) > 1e-6: ex.append(f'prata {prata(E) - antes} em dias ({E["relogio"]["dia"]})')
            if i % 6 == 5:                       # grava e reabre, como entre dois comandos do jogo
                try: q(estado.grava, E); E = estado.carrega(); estado.da_etapa_registra(E); G.carrega(); cont['gravações'] += 1
                except (Exception, SystemExit) as e: ex.append(f'gravar/abrir depois de {txt}: {e}'); break
            if i % 12 == 6 and not legado_.vento_de(E, lid(E)): d_ = E['relogio']['dia']; ap(E, ['mundo', 'oculto', 'oficina/vento', 'poe', {**legado_._ventos(E), lid(E): dict(k=r.choice(['requisicao', 'fome_de_ferro']), dia=d_, ate=d_ + 28, o=None)}])      # a guerra ao lado: o senhor manda buscar, ou falta ferro
            for p_ in ((q_.get('marca') or {}).get('arca') or {} for q_ in E['gente'].values()):      # a peça na arca não está em mão nenhuma
                if any((E['itens']['itens'].get(k) or {}).get('dono') == EU for k in p_.get('pecas') or []): ex.append(f'peça na arca e na mão depois de {txt}')
            if i % 60 == 59:
                v = estado.valida(E)
                if v: ex.append('valida ' + str(v[:3]))
                if caso == 'acompanhado': carrega_(E, 30)
            if caso == 'acompanhado' and i % 15 == 14 and E['gente'][EU]['moedas'] < 1500: rico(E, EU, 1500)      # o que ele ganha batendo ferro entre um comando e outro
            if caso == 'sem casa' and i == int(n * parte * .6): folga(E); casa(E, 4, ('porta_fundos', 'bigorna_carro', 'sino', 'fole_burro'), bolsa=900); carrega_(E, 60)      # e ergue outra
            elif caso == 'sem casa' and i % 12 == 11: ap(E, ['pessoa', EU, 'lugar', 'poe', r.choice(lugares)]); aqui = O._adultos(E, lid(E), 1) or aqui; [q(O._chega, E, EU)]
        dia(E, 400 if longa else 190)      # além do maior prazo que a área grava (182 dias: a casa que volta, a mesma volta)
        v = estado.valida(E)
        if v: ex.append('valida ' + str(v[:3]))
        telas += [str(x) for x in E['turno'].get('notas', [])] + [com(E, 'ver')[1]] + O.mesa(E) + O.voce(E); dias_ += E['relogio']['dia'] - d0
    tudo = '\n'.join(telas)
    verbos = set(re.findall(r'`(?:oficina_viva\.py )?casa ([a-z_]+)', tudo)); ruins = [v_ for v_ in verbos if v_ not in O._CASA_C and v_ not in O._DO_LEGADO and v_ not in ('vende', 'guarda', 'retira', 'ver')]
    for v_ in set(re.findall(r'`oficina_viva\.py ([a-z_]+)', tudo)):
        if v_ not in ('ver', 'casa', 'responde') + O._DA_MARCA: ruins.append(v_)
    interno = sorted({x[0] for x in re.findall(r'(\b(?:[Aa] a|[Oo] o|[Dd]a da|[Dd]o do|[Nn]a na|[Nn]o no|[Dd]e de|estrada a estrada)\b.{0,20})(x?)', tudo)}) + sorted(set(re.findall(r'\{[a-z_]+\}|oficina/[a-z_]+|marca\.[a-z_]+|oficina_x|\bNone\b', tudo)))
    if ex: print('\n'.join(ex[:6]))
    if '-v' in sys.argv: print('     ', dict(feitos))
    meta('C11', not ex and not ruins and not interno and not O.FALHAS and dias_ >= 400 and cont['feito'] >= n * .35 and len(feitos) >= 20,
         f'sozinho, acompanhado e sem casa: {cont["feito"]} comandos feitos ({len(feitos)} tipos; {caros} caros, todos avisados antes) e {cont["recusa"]} recusados em {dias_} dias, {cont["gravações"]} gravações; exceções/erros {len(ex)}; verbos que não existem {ruins}; nomes internos na tela {interno}; {O.FALHAS[:2]}')


def C13():
    """as partes de uma venda, na ordem em que saem: caixeiro (ou quem toca a casa de fora), quem bateu, o dono da casa; o resto é do personagem. A tela diz cada uma, a soma fecha, e a prata do mundo é a mesma"""
    ruins = []; n = 0; telas = []
    for cx in (0, 1):
        for of in (0, 1):
            for dono in (0, 1):
                for fora in (0, 1):
                    for preco in (3, 7, 120):
                        E = mundo(); casa(E, 4, ('balcao',), bolsa=100); g = O._adultos(E, lid(E), 9)[:5]; rico(E, g[4], 300); x = O.ox(E, EU); fl = next(l for l, v in E['lugares'].items() if v.get('pop') and l != lid(E))
                        senta(E, *((g[0], 'caixeiro') if cx else ()), *((g[1], 'oficial') if of else ())); x = O.ox(E, EU); x['vendida'] = g[2] if dono else None; x['filial'] = dict(lid=fl, pid=g[3]) if fora else None
                        i = poe_peca(E, 1, de=g[1] if of else EU); x['parede'] = {i: ['justo', 1] + ([g[1]] if of else [])}; ap(E, ['pessoa', EU, 'marca.oficina_x', 'poe', x])
                        antes = {k: E['gente'][k]['moedas'] for k in [EU] + g}; p0 = prata(E); onde = fl if fora else lid(E); n += 1
                        L, sobra = O.partes_da_venda(E, EU, x, preco, onde, g[1] if of else None); t = str(q(O._vende, E, i, g[4], preco, onde, feitor=g[1] if of else None)); dif = {k: E['gente'][k]['moedas'] - v for k, v in antes.items()}
                        quer = collections.Counter({EU: sobra})      # quem compra pode, com a peça na mão, cumprir um desejo que também custa: dele só se cobra que pagou o preço
                        for k, v, _ in L: quer[k] += v
                        if any(dif[k] != quer[k] for k in dif if k != g[4]) or dif[g[4]] > -preco or sobra < 0 or sum(v for _, v, _ in L) + sobra != preco or abs(prata(E) - p0) > 1e-6 or not all(f"{v} para {E['gente'][k]['nome']}" in t for k, v, _ in L if v) or estado.valida(E): ruins.append((cx, of, dono, fora, preco, dif, L, sobra, t[:120]))
                        if preco == 120: telas.append(sobra)
    # o oficial recebe a metade também quando o freguês espera e o personagem cala; e o freguês que desiste, diz-se
    for tem in (1, 0):
        E = mundo(); casa(E, 3, ('balcao',), bolsa=100); g = O._adultos(E, lid(E), 9)[:2]; rico(E, g[1], 300 if tem else 0); senta(E, g[0], 'oficial'); x = O.ox(E, EU); i = poe_peca(E, 1, de=g[0]); x['parede'] = {i: ['justo', 1, g[0]]}
        x['fregues'] = [i, g[1], 100 if tem else 9999, E['relogio']['dia'] - 7]; ap(E, ['pessoa', EU, 'marca.oficina_x', 'poe', x]); a, b = E['gente'][EU]['moedas'], E['gente'][g[0]]['moedas']; t = ' '.join(q(O._dia_casa, E, EU) or [])
        if not ((E['gente'][EU]['moedas'] - a, E['gente'][g[0]]['moedas'] - b) == ((50, 50) if tem else (0, 0)) and (f"50 para {E['gente'][g[0]]['nome']}" in t if tem else 'cansou de esperar' in t)): ruins.append(('calado', tem, t, E['gente'][EU]['moedas'] - a))
    meta('C13', not ruins, f'{n} vendas (caixeiro, oficial, dono e casa de fora, juntos e separados; 3, 7 e 120 de prata): {len(ruins)} erradas {ruins[:2]}; de 120, com todos, ficam {min(telas)} para o personagem')


def C12():
    """os consertos, cada um com a sua medida: parte do fiado, casa vendida, fundos, peça mansa, chance do balcão, fama dita, paga dos dilemas, sinal novo, requisição, sino e mastim"""
    import essencias, legado as L, marca_viva as X, tabelas_marca_viva as TM
    falhas = []
    def v(n, ok, txt=''):
        if not ok: falhas.append(f'{n}: {txt}')
    # fiado sem prata: diz-se quem, quanto falta, e não toda semana
    E = mundo(); casa(E, 3, ('balcao',)); q_ = O._adultos(E, lid(E), 9)[0]; ap(E, ['pessoa', q_, 'moedas', 'soma', -E['gente'][q_]['moedas']], ['estoque', lid(E), 'prata', 'soma', E['gente'][q_]['moedas']])
    i = poe_peca(E, 1); ap(E, ['item', i, 'dono', 'poe', q_]); x = O.ox(E, EU); x['fiado'] = {q_: [i, 40, 60]}; ap(E, ['pessoa', EU, 'marca.oficina_x', 'poe', x])
    avisos = []
    for _ in range(8): E['turno']['notas'] = []; o = O._fiado_semana(E, EU); avisos += [t for t in (o if isinstance(o, list) else []) + E['turno']['notas'] if 'fiado' in str(t)]
    v('fiado', len(avisos) == 2 and 'ainda deve 40' in str(avisos[0]), str(avisos)[:200])
    # casa vendida: quem comprou paga a semana, não se sobe nem troca canto, prata igual, semana sem paga não é dita
    E = mundo(); casa(E, 2, bolsa=300); q_ = O._adultos(E, lid(E), 9)[0]; rico(E, q_, 500); x = O.ox(E, EU); x['vendida'] = q_; ap(E, ['pessoa', EU, 'marca.oficina_x', 'poe', x])
    c = O.custo_semana(E, EU); p0 = prata(E); m0 = E['gente'][q_]['moedas']; eu0 = E['gente'][EU]['moedas']
    E['turno']['notas'] = []; ap(E, ['relogio', 42]); q(oficina_propria.virada, E)
    notas = ' '.join(E['turno']['notas'])
    v('vendida', c['casa'] == 0 and E['gente'][q_]['moedas'] == m0 - O.semana(E, EU) and E['gente'][EU]['moedas'] == eu0 and prata(E) == p0 and ' 0 de prata' not in notas and not estado.valida(E), f"{c['casa']} {m0 - E['gente'][q_]['moedas']} {notas[:120]}")
    ok1, t1 = com(E, 'casa sobe'); ok2, t2 = com(E, 'casa canto balcao'); v('vendida/obra', not ok1 and not ok2 and 'a casa é de' in t1 and 'a casa é de' in t2, f'{t1[:60]} | {t2[:60]}')
    # porta dos fundos: preço e risco antes, venda só com o sim
    E = mundo(); casa(E, 3, ('porta_fundos',)); i = poe_peca(E, 1); e0 = E['gente'][EU]['moedas']
    ok1, t1 = com(E, f'casa fundos {i}'); meio = E['itens']['itens'][i]['dono']
    if ok1:
        ok2, t2 = com(E, f'casa fundos {i} sim'); d_ = E['gente'][EU]['moedas'] - e0
        v('fundos', meio == EU and '%' in t1 and ok2 and f'{d_} de prata' in t1, f'{t1[:100]} | {t2[:60]}')
    else: v('fundos', estado.estacao(E) == 'inverno', t1)
    # quem compra pelos fundos vem de perto: com a prata só na bolsa de quem mora longe, hoje não há quem pague
    import regiao
    E = mundo(); casa(E, 3, ('porta_fundos',)); i = poe_peca(E, 1); sal = regiao.saltos(E, lid(E)); perto = [k for k, p_ in E['gente'].items() if p_['estado'] == 'vivo' and k != EU and p_['moedas'] and sal.get(p_['lugar'], 99) <= T.FUNDOS['longe']]; longe = [k for k, p_ in E['gente'].items() if p_['estado'] == 'vivo' and k != EU and p_.get('papel') and sal.get(p_['lugar'], 99) > T.FUNDOS['longe']]
    ap(E, *[f_ for k in perto for f_ in (['pessoa', k, 'moedas', 'soma', -E['gente'][k]['moedas']], ['estoque', lid(E), 'prata', 'soma', E['gente'][k]['moedas']])]); rico(E, longe[0], 500); ok1, t1 = com(E, f'casa fundos {i}'); v('fundos: de longe não se vende', not ok1 and 'não há quem pague' in t1, t1[:120])
    k = next(k for k in perto if E['gente'][k].get('papel') and not O._crianca(E['gente'][k])); rico(E, k, 300); ok1, t1 = com(E, f'casa fundos {i}'); v('fundos: de perto, sim', ok1 and E['gente'][k]['nome'] in t1, t1[:120])
    # o oficial: o metal do mês e a peça perdida se dizem antes de o chamar, com o número que o mês cobra
    E = mundo(); casa(E, 3, ('brasa_velha',)); k = O._adultos(E, lid(E), 0)[0]; ap(E, ['pessoa', k, 'maestria.forja', 'poe', 4]); ok1, t1 = com(E, f'casa posto {k} oficial'); custos = [str(-int(-2 * mercado.preco(E, lid(E), f'metal:{c_}') // 1)) for c_ in (0, 1)]
    v('oficial: custo dito', ok1 and '2 de metal por mês da sua bolsa' in t1 and ' ou '.join(custos) in t1 and 'pode se perder' in t1 and '{metal}' not in t1, t1[-260:])
    # as frases da casa de nível 5 e o artigo dobrado
    v('nível 5: a matéria com nome, Épica ou melhor', 'uma matéria com nome, Épica ou melhor' in O.diz_nivel(E, 5, lid(E)) and 'pedra com nome' not in O.diz_nivel(E, 5, lid(E)), O.diz_nivel(E, 5, lid(E)))
    # peça mansa: aceita e recusa pela essência da matéria
    import tabelas_materiais as TMAT
    for ess, quer in (('vida', True), ('fogo', False)):
        mat = next((k for k, y in sorted(TMAT.MATERIAL.items()) if y['essencia'] == ess and y['base'] == 'metal' and y['cat'] <= 3), None) or next(k for k, y in sorted(TMAT.MATERIAL.items()) if y['essencia'] == ess)
        E = mundo(); casa(E, 2); ap(E, ['pessoa', EU, 'marca.caderno', 'poe', {'obra/nao_mata': 1}]); i = poe_peca(E, 2, materia_de=mat)
        try: q(X.c_sinal, E, [i, 'mansa']); deu = True
        except SystemExit: deu = False
        v('mansa/' + ess, ess in [y[0] for y in essencias.da_peca(E['itens']['itens'][i])] and deu == quer and bool(X._peca(E, i, 'nao_mata')) == quer, f'{mat} deu={deu}')
    # a chance do balcão é a dita, com 1, 2 e 4 peças na parede
    taxas = {}
    for n in (1, 2, 4):
        E = mundo(); casa(E, 3, ('balcao',), bolsa=200)
        for q2 in O._adultos(E, lid(E), 0)[:6]: rico(E, q2, 300)
        x = O.ox(E, EU); ids = [poe_peca(E, 0) for _ in range(n)]; x['parede'] = {i: ['justo', E['relogio']['dia']] for i in ids}; ap(E, ['pessoa', EU, 'marca.oficina_x', 'poe', x])
        sai = 0; N = 300
        for k in range(N):
            y = O.ox(E, EU); y['fregues'] = None; ap(E, ['relogio', 42], ['pessoa', EU, 'marca.oficina_x', 'poe', y])
            q(O._loja_semana, E, EU); sai += bool(O.ox(E, EU).get('fregues'))
        dito = O._chance_loja(E, EU, 'justo', lid(E)); taxas[n] = (round(sai / N, 2), round(dito, 2)); v(f'loja/{n}', O.ox(E, EU)['parede'] and abs(sai / N - dito) <= .09, str(taxas[n]))
    # a fama dita é a que entra na ficha
    E = mundo()
    for n in (2, -3):
        for tinha in (0, 5):
            ap(E, ['pessoa', EU, 'fama', 'soma', tinha - (E['gente'][EU].get('fama') or 0)]); r_ = X._R(E, dict(quem=O._adultos(E, lid(E), 0)[0])); r_.fama(n)
            d_ = sum(f[4] for f in r_.ef if f[2] == 'fama'); v('fama', r_.L == ([f'Fama {d_:+}.'] if r_.ef else []), f'{n}/{tinha}: {r_.L} {d_}')
    # a paga dos dilemas: nunca acima da tabela, nunca de esmola, e a média contra o valor da peça
    E = mundo()
    for p in O._adultos(E, lid(E), 9): rico(E, p, 150)
    razoes = []
    for k, d_ in TM.DILEMAS.items():
        if not d_['x']: continue
        valor = X._valor_de(E, d_)
        for p in X._pede_quem(E, k) or []:
            p = p if isinstance(p, str) else p[0]; paga = X._paga(E, k, p)
            razoes.append(paga / (d_['x'] * valor))
    v('paga', razoes and max(razoes) <= 1.05 and min(razoes) >= TM.NUM['paga_min'] - .01, f'{len(razoes)} {razoes and (min(razoes), max(razoes))}')
    media = round(sum(razoes) / max(1, len(razoes)), 2)
    # sinal novo: as praças calam; herdado: a punção fica
    for qual in ('nova', 'herda'):
        E = mundo(); casa(E, 1); m_ = O._adultos(E, lid(E), 0)[0]; ap(E, ['mundo', 'oculto', 'oficina/herda', 'poe', dict(de=m_, para=EU)], ['mundo', 'oculto', f'oficina/praca/{lid(E)}', 'poe', dict(diz={'aguenta': 3}, ouvida=None)])
        q(X.c_sinal, E, [qual]); diz = (E['mundo']['oculto'].get(f'oficina/praca/{lid(E)}') or {}).get('diz')
        v('sinal/' + qual, bool(diz) == (qual == 'herda') and bool(E['mundo']['oculto'].get('oficina/puncao')) == (qual == 'herda'), f'{diz}')
    # o senhor manda buscar metal: acontece, e calar entrega no fim da semana
    E = mundo(); casa(E, 1); carrega_(E, 30); d_ = E['relogio']['dia']; ap(E, ['mundo', 'oculto', 'oficina/vento', 'poe', {lid(E): dict(k='requisicao', dia=d_ - 7, ate=d_ + 20, o=None)}])
    t0 = sum(q_ for k, q_ in E['gente'][EU]['carga'].items() if k.startswith('metal')); E['turno']['notas'] = []; L._requisicao_semana(E, EU)
    t1 = sum(q_ for k, q_ in E['gente'][EU]['carga'].items() if k.startswith('metal')); v('requisição', t1 == t0 - max(1, t0 // 10) and any('não esperou' in n_ for n_ in E['turno']['notas']) and not estado.valida(E), f'{t0}->{t1} {E["turno"]["notas"]}')
    tipos = set()
    if True:
        for s_ in range(12):
            E = mundo(); casa(E, 1); E['mundo'].setdefault('frentes', {})['da_prova'] = dict(molde='guerra', onde=lid(E), passo=2, fim=None); assert L._guerra_perto(E, lid(E)); ap(E, ['mundo', 'oculto', 'oficina/desde', 'poe', 1], ['relogio', 6 * (61 + s_)]); tipos |= {x_['k'] for f_ in L._ventos_nascem(E) if f_[:3] == ['mundo', 'oculto', 'oficina/vento'] for x_ in f_[4].values()}
    v('requisição/nasce', 'requisicao' in tipos and 'fome_de_ferro' in tipos, str(tipos))
    # o sino traz a rua; o mastim dá o nome
    E = mundo(); casa(E, 3, ('mastim',)); a_, b_ = O._adultos(E, lid(E), 0)[:2]
    t_s = O._barrou_diz(E, EU, 'o sino', a_); v('sino/mastim', 'sino' in t_s and O._nome(E, b_) in t_s and O._marcado(E, EU, {}) and not O._marcado(E, EU, dict(salto=True)), t_s)
    meta('C12', not falhas and not O.FALHAS, f'fiado, casa vendida, fundos, mansa, balcão (medida/dita {taxas}), fama, paga dos dilemas (média {media} da tabela em {len(razoes)} casos), sinal, requisição, sino e mastim: {len(falhas)} falhas {falhas}')


def C14():
    """A ARCA: pede o canto, respeita o teto, fica no lugar em que foi enterrada (com a casa perdida ou em outro povoado), e passa inteira a quem sabia dela"""
    import quedas; ruins = []
    def v(n, ok, *txt): ruins.append((n, *txt)) if not ok else None
    E = mundo(); casa(E, 3, (), bolsa=800); carrega_(E, 60); i = [poe_peca(E, 0) for _ in range(8)]; p0 = prata(E)
    for t_ in ('casa conta guarda 10', f'casa guarda {i[0]}', 'casa guarda metal:0=2'): ok, t = com(E, t_); v('sem o canto', not ok and 'não tem arca' in t and not O._m(E, EU).get('arca'), t_, t)
    E = mundo(); casa(E, 3, ('arca_funda',), bolsa=800); carrega_(E, 60); i = [poe_peca(E, 0) for _ in range(8)]; p0 = prata(E); aqui = lid(E)
    ok, t = com(E, f"casa conta guarda {T.ARCA['prata'] + 1}"); v('teto de prata, de uma vez', not ok and O._arca(E, EU)['prata'] == 0, t)
    ok, t = com(E, f"casa conta guarda {T.ARCA['prata'] - 10}"); ok2, t2 = com(E, 'casa conta guarda 11'); ok3, t3 = com(E, 'casa conta guarda 10'); v('teto de prata, aos poucos', ok and not ok2 and ok3 and O._arca(E, EU)['prata'] == T.ARCA['prata'] and prata(E) == p0, t, t2, t3)
    ok, t = com(E, f"casa guarda metal:0={T.ARCA['bens']}"); ok2, t2 = com(E, 'casa guarda metal:1=1'); v('teto de matéria', ok and not ok2, t, t2)
    for k in range(T.ARCA['pecas']): com(E, f'casa guarda {i[k]}')
    ok, t = com(E, f'casa guarda {i[7]}'); v('teto de peças', not ok and len(O._arca(E, EU)['pecas']) == T.ARCA['pecas'], t)
    v('o ladrão não a acha', not {it_['id'] for it_ in O._na_guarda(E, EU)} & set(O._arca(E, EU)['pecas']))
    # o canto calado: não se põe, mas tira-se
    S = pickle.dumps(E)
    x = O.ox(E, EU); x['calado']['arca_funda'] = True; ap(E, ['pessoa', EU, 'marca.oficina_x', 'poe', x]); ok, t = com(E, 'casa retira metal:0=5'); v('canto calado: tira-se', ok, t); ok, t = com(E, 'casa guarda metal:0=1'); v('canto calado: não se põe', not ok, t)
    # a casa se perde: a arca fica, diz-se onde, tira-se ali cavando 1 bloco, e de outro lugar não
    E = pickle.loads(S); estado.da_etapa_registra(E); E['turno']['notas'] = []; ap(E, ['pessoa', EU, 'marca.oficina_propria', 'poe', None]); G.avisa('queda.oficina', E, EU, aqui, 'calote')
    v('a queda diz onde está', any('Arca, enterrada' in str(n_) and estado.em(E, aqui) in str(n_) for n_ in E['turno']['notas']) and not O.ox(E, EU), E['turno']['notas'])
    fora = next(l for l, v_ in sorted(E['lugares'].items()) if v_.get('pop') and l != aqui); ap(E, ['pessoa', EU, 'lugar', 'poe', fora]); m0 = E['gente'][EU]['moedas']; ok, t = com(E, 'casa conta tira 50'); v('de longe não se tira', not ok and E['gente'][EU]['moedas'] == m0 and estado.em(E, aqui) in t, t)
    # casa nova em outro povoado: a arca cheia não anda junto
    casa(E, 3, ('arca_funda',), bolsa=50); ok, t = com(E, 'casa conta guarda 5'); v('a cheia não muda de lugar', not ok and O._arca(E, EU)['lid'] == aqui, t)
    ap(E, ['pessoa', EU, 'lugar', 'poe', aqui]); b0 = estado.agora(E); m0 = E['gente'][EU]['moedas']; ok, t = com(E, f"casa conta tira {T.ARCA['prata']}"); v('cava-se onde era a casa', ok and E['gente'][EU]['moedas'] == m0 + T.ARCA['prata'] and estado.agora(E) == b0 + 1 and prata(E) == p0, t, estado.agora(E) - b0)
    folga(E); com(E, 'casa retira metal:0=' + str(O._arca(E, EU)['bens'].get('metal:0', 0))); [(folga(E), com(E, f'casa retira {k}')) for k in list(O._arca(E, EU)['pecas'])]; v('esvazia-se', not O._arca_cheia(O._arca(E, EU)), O._arca(E, EU))
    ap(E, ['pessoa', EU, 'lugar', 'poe', fora]); ok, t = com(E, 'casa conta guarda 5'); v('vazia, abre-se outra na casa nova', ok and O._arca(E, EU)['lid'] == fora and O._arca(E, EU)['sabem'] == [], t)
    # a herança: quem sabia recebe tudo o que há nela, no lugar dela; quem não sabia, nada; a prata do mundo é a mesma
    for sabe in (True, False):
        E = pickle.loads(S); estado.da_etapa_registra(E); h = O._adultos(E, aqui, 0)[0]; ap(E, ['pessoa', EU, 'herdeiro', 'poe', h])
        if sabe: ok, t = com(E, f'casa conta {h}'); v('conta', ok, t)
        A = O._arca(E, EU); import legado; ap(E, ['pessoa', EU, 'estado', 'poe', 'morto']); legado.morreu(E, EU); q(cria.herda, E); B = O._m(E, h).get('arca') or {}
        v('herança', (B.get('prata') == A['prata'] and sorted(B.get('pecas') or []) == sorted(A['pecas']) and B.get('bens') == A['bens'] and B.get('lid') == aqui and all(O._enterrada(E, k) for k in A['pecas'])) if sabe else not O._arca_cheia(B), sabe, B)
        if sabe:      # a peça só vem à mão de quem herdou quando a tira da terra
            ap(E, ['pessoa', h, 'lugar', 'poe', aqui]) if lugar_(E, h) != aqui else None; ok, t = com(E, 'casa retira ' + ' '.join(A['pecas'])); v('quem herdou desenterra', ok and all(E['itens']['itens'][k].get('dono') == h for k in A['pecas']), t)
        v('herança: prata', prata(E) == p0 and not estado.valida(E), prata(E) - p0, estado.valida(E)[:2])
    # a peça enterrada não se vende, não se dá, não se veste, não se mostra e não leva gesto, nem dali nem de outra cidade; e volta à mão inteira quando se tira
    E = mundo(); casa(E, 3, ('arca_funda', 'porta_fundos'), bolsa=800); carrega_(E, 60); a_, b_, c_ = [poe_peca(E, 1) for _ in range(3)]; viz = O._adultos(E, aqui, 0)[0]; ok, t = com(E, f'casa guarda {a_} {b_}'); v('guarda duas', ok and O._arca(E, EU)['pecas'] == [a_, b_], t)
    for onde_ in (aqui, fora):
        ap(E, ['pessoa', EU, 'lugar', 'poe', onde_]) if lugar_(E, EU) != onde_ else None; q_ = next((k for k in O._adultos(E, onde_, 0) if k != EU), viz); G0 = {k: dict(E['itens']['itens'][k]) for k in (a_, b_)}
        for n_, f_ in (('casa vende', lambda: com(E, f'casa vende {a_} justo')), ('loja', lambda: mercado.vender_peca(E, EU, a_)), ('fundos', lambda: com(E, f'casa fundos {a_} sim')), ('dar', lambda: q(nome_lamina.da, E, EU, q_, a_)), ('vestir', lambda: q(ato.vestir, E, EU, a_)),
                       ('parede', lambda: com(E, f'casa pendura {a_}')), ('sinal', lambda: com(E, f'sinal {a_} tira')), ('guardar de novo', lambda: com(E, f'casa guarda {a_}')), ('consertar', lambda: q(oficio.consertar, E, EU, a_))):
            try: r_ = f_(); foi = r_[0] if isinstance(r_, tuple) else True
            except SystemExit: foi = False
            v(f'enterrada: {n_}', not foi and {k: dict(E['itens']['itens'][k]) for k in (a_, b_)} == G0 and O._arca(E, EU)['pecas'] == [a_, b_], onde_)
    ap(E, ['pessoa', EU, 'lugar', 'poe', aqui]); v('a tela mostra o código', a_ in com(E, 'casa')[1] + O.arca_tem(E, O._arca(E, EU)))
    # a peça que saiu da terra por outro caminho já não é da arca: não se puxa de volta, não se herda, e sai da lista sem que se toque nela
    ap(E, ['item', a_, 'dono', 'poe', viz]); ok, t = com(E, f'casa retira {a_}'); v('a que já é de outro', not ok and E['itens']['itens'][a_]['dono'] == viz and a_ not in O._arca(E, EU)['pecas'], t)
    ok, t = com(E, f'casa guarda {c_} {c_}'); v('a mesma peça duas vezes', ok and O._arca(E, EU)['pecas'].count(c_) == 1, t); ok, t = com(E, 'casa guarda metal:0=1 metal:0=1'); v('o mesmo bem duas vezes', not ok, t)
    ok, t = com(E, f'casa retira {c_} {c_}'); v('tira uma vez', ok and E['itens']['itens'][c_]['dono'] == EU and c_ not in O._arca(E, EU)['pecas'], t)
    com(E, f'casa conta {viz}'); outro_ = next(k for k in O._adultos(E, aqui, 1) if k not in (EU, viz)); ap(E, ['pessoa', EU, 'herdeiro', 'poe', viz], ['item', a_, 'dono', 'poe', outro_], ['pessoa', EU, 'estado', 'poe', 'morto']); import legado; legado.morreu(E, EU); q(cria.herda, E); v('a já dada não se herda', E['itens']['itens'][a_]['dono'] == outro_ and (O._m(E, viz).get('arca') or {}).get('pecas') == [b_], O._m(E, viz).get('arca'))
    # matéria com nome: pela chave e pelo nome que a tela mostra, ida e volta
    for bem in ('ferro-do-brejo:1', 'fio-de-trovão:3'):
        for dito in (bem, estado.nome_bem(bem), estado.nome_bem(bem).partition(' (')[0]):
            E = mundo(); casa(E, 3, ('arca_funda',), bolsa=50); ap(E, ['pessoa', EU, f'carga.{bem}', 'soma', 3]); ok, t = com(E, f'casa guarda {dito}=2'); v('guarda matéria com nome', ok and O._arca(E, EU)['bens'] == {bem: 2} and E['gente'][EU]['carga'].get(bem) == 1, dito, t)
            ok, t = com(E, f'casa retira {dito}=2'); v('retira matéria com nome', ok and not O._arca(E, EU)['bens'] and E['gente'][EU]['carga'].get(bem) == 3 and not estado.valida(E), dito, t)
    meta('C14', not ruins and not O.FALHAS, f'a arca: canto, três tetos, canto calado, casa perdida, casa nova, peça enterrada fora de toda mão, a de outro intocada, matéria com nome, herança de quem sabe e de quem não sabe: erradas {ruins[:3]} {O.FALHAS[:1]}')


def C15():
    """quem tem parte recebe em TODA porta: balcão (C13), fiado (de cada parcela), fundos e a loja da vila; a tela diz antes, a soma fecha"""
    ruins = []; n = 0
    def monta(of, dono, cx=0, porta='balcao'):
        E = mundo(); casa(E, 4, (porta,), bolsa=100); g = O._adultos(E, lid(E), 9)[:5]; rico(E, g[4], 500); senta(E, *((g[1], 'oficial') if of else ()), *((g[0], 'caixeiro') if cx else ())); x = O.ox(E, EU); x['vendida'] = g[2] if dono else None
        i = poe_peca(E, 1, de=g[1] if of else EU); ap(E, ['pessoa', EU, 'marca.oficina_x', 'poe', x], ['pessoa', g[4], 'lugar', 'poe', lid(E)]); return E, g, i, x
    for of, dono, cx in ((1, 0, 0), (0, 1, 0), (1, 1, 0), (1, 1, 1), (0, 0, 0)):
        # fiado: doze semanas, e cada um tem ao fim a parte que teria no balcão
        E, g, i, x = monta(of, dono, cx); p0 = prata(E); ok, t = com(E, f'casa vende {i} justo fiado={g[4]}'); r_ = (O.ox(E, EU).get('fiado') or {}).get(g[4]); n += 1
        if not ok or not r_ or (r_[3] == g[1]) != bool(of): ruins.append(('fiado', of, dono, t, r_)); continue
        preco = r_[2]; quer = {q_: v_ for q_, v_, _ in O.partes_da_venda(E, EU, O.ox(E, EU), preco, lid(E), g[1] if of else None)[0]}; antes = {k: E['gente'][k]['moedas'] for k in [EU] + g}; notas = []
        if any(f"{v_} para {O._nome(E, q_)}" not in t for q_, v_ in quer.items()): ruins.append(('fiado: a tela', of, dono, t))
        for _ in range(T.FIADO_PARTES + 2): notas += q(O._fiado_semana, E, EU)
        dif = {k: E['gente'][k]['moedas'] - v_ for k, v_ in antes.items()}; esp = {k: 0 for k in antes}; esp.update(quer); esp[EU] = preco - sum(quer.values()); esp[g[4]] = -preco
        if dif != esp or (O.ox(E, EU).get('fiado')) or prata(E) != p0: ruins.append(('fiado', of, dono, cx, dif, esp))
        # fundos: diz antes, e paga
        E, g, i, x = monta(of, dono, cx, 'porta_fundos'); p0 = prata(E); antes = {k: E['gente'][k]['moedas'] for k in [EU] + g[:3]}; n += 1
        if estado.estacao(E) != 'inverno':
            ok, t = com(E, f'casa fundos {i}'); preco = int(re.search(r'dá (\d+) de prata', t)[1]) if ok else 0; quer = {q_: v_ for q_, v_, _ in O.partes_da_venda(E, EU, O.ox(E, EU), preco, lid(E), g[1] if of else None, fundos=True)[0]}
            if not ok or any(f"{v_} para {O._nome(E, q_)}" not in t for q_, v_ in quer.items()): ruins.append(('fundos: antes', t))
            ok2, t2 = com(E, f'casa fundos {i} sim'); dif = {k: E['gente'][k]['moedas'] - v_ for k, v_ in antes.items()}
            if not ok2 or any(dif[k] < quer.get(k, 0) or k not in quer and dif[k] > 0 for k in g[:3]) or dif[EU] != preco - sum(quer.values()) or prata(E) != p0 or g[0] in quer: ruins.append(('fundos', of, dono, dif, quer, t2))
        else: ruins.append(('fundos', 'a prova caiu no inverno'))
        # a loja da vila: a metade de quem a bateu, do que a loja pagou
        E, g, i, x = monta(of, dono, cx); p0 = prata(E); antes = {k: E['gente'][k]['moedas'] for k in [EU] + g[:3]}; n += 1; L = next(l for l in sorted(E['lugares']) if mercado.tem_mercado(E, l)); ap(E, ['pessoa', EU, 'lugar', 'poe', L]) if lid(E) != L else None
        try: t = str(q(mercado.vender_peca, E, EU, i))
        except SystemExit as e_: ruins.append(('loja', str(e_))); continue
        dif = {k: E['gente'][k]['moedas'] - v_ for k, v_ in antes.items()}; tot = dif[EU] + dif[g[1]]
        if tot <= 0 or dif[g[1]] != (tot // 2 if of else 0) or of and f"{tot // 2} para {O._nome(E, g[1])}" not in t + ' '.join(map(str, E['turno'].get('notas', []))) or prata(E) != p0: ruins.append(('loja', of, dif, t[:160]))
    # a brasa que esfria e o freguês que espera, no mesmo dia: a brasa apaga e a venda se faz, uma coisa não desfaz a outra
    E = mundo(); casa(E, 3, ('balcao', 'brasa_velha'), bolsa=100); g = O._adultos(E, lid(E), 9)[:2]; rico(E, g[1], 300); i = poe_peca(E, 1); x = O.ox(E, EU); x['parede'] = {i: ['justo', 1]}; x['fria'] = 1; x['fregues'] = [i, g[1], 80, E['relogio']['dia'] - 7]; casa_ = lid(E)
    longe = next(l for l, v_ in sorted(E['lugares'].items()) if v_.get('pop') and l != casa_); ap(E, ['pessoa', EU, 'marca.oficina_x', 'poe', x], ['pessoa', EU, 'lugar', 'poe', longe]); m0 = E['gente'][EU]['moedas']; t = ' '.join(q(O._dia_casa, E, EU) or []); y = O.ox(E, EU)
    if not (y['calado'].get('brasa_velha') and i not in y['parede'] and y['vendas'] and E['itens']['itens'][i]['dono'] == g[1] and E['gente'][EU]['moedas'] == m0 + 80 and 'apagou' in t and 'vendeu' in t): ruins.append(('brasa e freguês', y, t))
    # pedir alguém para a casa sem ter visto a chance: a recusa ensina o comando que a mostra, sem o `sim`
    E = mundo(); casa(E, 3, bolsa=200); k = next(k for k in O._adultos(E, lid(E), 0) if not O._serve_posto(E, k, 'vigia', EU)) if any(not O._serve_posto(E, k, 'vigia', EU) for k in O._adultos(E, lid(E), 0)) else None; posto = 'vigia'
    if not k: posto = 'fogueiro'; k = next(k for k in O._adultos(E, lid(E), 0) if not O._serve_posto(E, k, posto, EU))
    ok, t = com(E, f'casa posto {k} {posto} sim'); m_ = f'casa posto {k} {posto}'
    if m_ not in t or m_ + ' sim' in t: ruins.append(('posto sim', ok, t))
    ok, t = com(E, m_); ok2, t2 = com(E, m_ + ' sim')
    if not ok or not ok2 or '%' not in t: ruins.append(('posto', t, t2))
    meta('C15', not ruins and not O.FALHAS, f'{n} vendas (fiado de 12 semanas, fundos, loja da vila; oficial, dono e caixeiro, juntos e separados), a brasa com o freguês, o `sim` sem a chance: erradas {ruins[:2]} {O.FALHAS[:1]}')


def C16():
    """a mesma pessoa não vem duas vezes com a mesma coisa: seis anos de visitas, com a memória do que já houve muito além do que `fim` guarda"""
    E = mundo(); casa(E, 4, ('balcao', 'brasa_velha'), bolsa=900); [rico(E, k, 60) for k in O._adultos(E, lid(E), 9)[:6]]; ap(E, ['pessoa', EU, 'marca.caderno', 'poe', {f'liga/{k}': {'t': f'a liga {k}', 'd': 1} for k in 'abc'}]); [poe_peca(E, k % 3) for k in range(5)]
    ap(E, ['mundo', 'oculto', 'oficina/ritmo', 'poe', dict(E['mundo']['oculto'].get('oficina/ritmo') or {}, agenda=[])]); vistas = []; r = random.Random(5)
    for m in range(80):
        ap(E, ['relogio', 6 * 28]); k = r.choice(list(T.VISITAS)); d = O._visita_pede(E, EU, k)
        if not d: continue
        xid = q(O._abre_visita, E, dict(k=k, dados=d))
        if xid and xid != 'barrado':
            vistas.append((k, d['quem'], d.get('iid') or d.get('rapaz') or d.get('alvo') or '')); com(E, f'responde {xid} c')
    rep = [k for k, n in collections.Counter(vistas).items() if n > 1]
    meta('C16', not rep and len(vistas) > 20 and len(vistas) > T.FIM_MAX and not O.FALHAS and not estado.valida(E), f'{len(vistas)} visitas em 6 anos, {len({v[0] for v in vistas})} tipos; repetidas {rep[:3]} {O.FALHAS[:1]}')


ROUBA = []
@G.em('bloco.passou', ordem=99)
def _rouba(E, *a, **k):
    if ROUBA and E['gente'][EU]['carga'].get(ROUBA[0], 0): ap(E, ['pessoa', EU, 'carga.' + ROUBA[0], 'soma', -E['gente'][EU]['carga'][ROUBA[0]]])      # alguém levou a matéria no meio do trabalho


def C17():
    """o fim de um trabalho comprido: fechou, é PRONTO e não PAROU; a casa perdida na noite do meio, e a matéria que sumiu no meio, dizem-se em português; e a tela da casa diz quem está à porta e o que pede"""
    ruins = []; avisou = 0; E = mundo_p(); casa(E, 4, bolsa=900); carrega_(E); folga(E); ap(E, *[['pessoa', EU, c_, 'soma', -v_] for c_, v_ in E['gente'][EU]['corpo'].items() if c_ in ('sono', 'cansaco') and v_]) if E['gente'][EU]['corpo']['sono'] or E['gente'][EU]['corpo']['cansaco'] else None; SB = pickle.dumps(E)
    for bloco in range(6):
        for can in (2, 3, 4):
            E = pickle.loads(SB); estado.da_etapa_registra(E); ap(E, ['relogio', bloco - E['relogio']['bloco']]) if bloco > E['relogio']['bloco'] else None; ap(E, ['pessoa', EU, 'cansaco', 'soma', can])
            ok_, t = com(E, 'casa canto mesa_comprida sim'); fechou = O.tem_lado(E, 'mesa_comprida'); avisou += 'O corpo avisa' in t and fechou
            if not ok_ or ('PRONTO' in t) != fechou or ('PAROU' in t) == fechou: ruins.append((bloco, can, t[-160:]))
    # a casa que se perde na noite do meio da obra (28 dias sem pagar, e sem prata)
    for cmd in ('casa canto mesa_comprida sim', 'casa conserta brasa_velha'):
        E = mundo_p(); casa(E, 1, ('brasa_velha',) if 'conserta' in cmd else (), bolsa=900); carrega_(E); x = O.ox(E, EU); x['calado'].update({k: True for k in x['canto'].values()}); d_ = E['relogio']['dia']; ap(E, ['pessoa', EU, 'marca.oficina_x', 'poe', x], ['relogio', 4 - E['relogio']['bloco']] if E['relogio']['bloco'] < 4 else ['pessoa', EU, 'marca.oficina_x', 'poe', x])
        n_ = T.CANTO[T.LADO_DE['mesa_comprida']]['mesa_comprida'][1]; m_ = E['gente'][EU]['moedas'] - (n_ if 'canto' in cmd else 0); ap(E, ['pessoa', EU, 'moedas', 'soma', -m_], ['estoque', lid(E), 'prata', 'soma', m_], ['pessoa', EU, 'marca.oficina_paga', 'poe', d_ + 1 - 28]); p0 = prata(E)
        ok_, t = com(E, cmd)
        if not ok_ or O._lid(E, EU) or 'já não é sua' not in t or 'PRONTO' in t or 'volta a valer' in t or prata(E) != p0 or estado.valida(E): ruins.append((cmd, 'casa perdida', O._lid(E, EU), t[-200:]))
    # a matéria do conserto que sumiu antes do último bloco: os blocos ficam, e com a matéria o mesmo comando acaba num bloco
    E = mundo_p(); folga(E); casa(E, 4, ('brasa_velha',)); carrega_(E); x = O.ox(E, EU); x['calado']['brasa_velha'] = True; ap(E, ['pessoa', EU, 'marca.oficina_x', 'poe', x]); ROUBA.append('carvão'); ok_, t = com(E, 'casa conserta brasa_velha'); ROUBA.clear()
    if not ok_ or 'faltam na carga' not in t or 'PAROU' not in t or O.tem_lado(E, 'brasa_velha'): ruins.append(('matéria', t))
    carrega_(E); folga(E); t0 = estado.agora(E); ok_, t = com(E, 'casa conserta brasa_velha')
    if not ok_ or 'volta a valer' not in t or estado.agora(E) - t0 != 1 or not O.tem_lado(E, 'brasa_velha') or estado.valida(E): ruins.append(('matéria, o fim', t))
    # quem está à porta, e o que pede, antes das letras
    E = mundo_p(); casa(E, 4); k = O._adultos(E, lid(E), 9)[0]; rico(E, k, 200); ap(E, ['mundo', 'oculto', 'oficina/ritmo', 'poe', {}]); xid = q(marca_viva.abre_porta, E, dict(area='dilema', k='ferros', dados=dict(de=k), passo='dilema')); cx = E['mundo']['caixa'][xid]; nota = ' '.join(O.retomar(E) or [])
    for onde_, t in (('ver', com(E, 'ver')[1]), ('retomar', nota)):
        if f"{E['gente'][k]['nome']}, {cx['pede']}" not in t: ruins.append((onde_, t[-250:]))
    meta('C17', not ruins and avisou and not O.FALHAS, f'18 obras de 3 blocos em toda hora e com cansaço 2, 3 e 4 ({avisou} fecharam com o corpo a avisar), casa perdida no meio, matéria sumida no meio, e a porta dita com quem e o quê: erradas {ruins[:3]} {O.FALHAS[:1]}')


if __name__ == '__main__':
    quais = [a for a in sys.argv[1:] if a.startswith('C')] or ['C1', 'C2', 'C3', 'C4', 'C5', 'C6', 'C7', 'C8', 'C9', 'C11', 'C12', 'C13', 'C14', 'C15', 'C16', 'C17']
    for k in quais:
        t = time.process_time(); O.FALHAS.clear()
        try: globals()[k]()
        except (Exception, SystemExit): meta(k, False, traceback.format_exc()[-1800:])
        if '-v' in sys.argv: print(f'     ({time.process_time() - t:.1f} s)')
    print(f'{len(ERROS)} falha(s); {time.process_time() - T0:.0f} s' + (f': {ERROS}' if ERROS else ''))
    sys.exit(1 if ERROS else 0)
