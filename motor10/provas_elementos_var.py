#!/usr/bin/env python3
"""provas_elementos_var.py: A ETAPA DA VARIEDADE, ÁREA 7, parte 2: A PROVA DO CORTE, DOS FEITIÇOS NOVOS, DO RESTO, DAS OBRAS CONTRA MAGIA E DO SEGUNDO USO (elementos_var.py; o desenho 07_magia.md, 17).      (variedade)
A conta, o chão, o céu, os lugares, a porta e a entrada têm a prova deles: provas_elementos.py.

As metas, escritas ANTES de rodar:
  EV1 A IGUALDADE: sem S['var'] a luta sai igual, dado por dado, com o módulo ou sem ele.
  EV2 CADA FEITIÇO faz o que diz, cobra o defeito que diz, e a resposta escrita o anula de verdade.
  EV3 O CORTE: a chance da tela é a do dado; mão 4 contra mão 4, grau 1 de 70 a 81% e grau 3 (feitiço de grau 3 de verdade) de 44 a 58%; mago contra mago até 5 pontos (as mesmas 400 lutas com e sem o corte; a folga declarada é duas vezes o erro medido, e ela mesma até 6);
      dois que curam, um de olho no outro toda rodada: corta-se em 30% das lutas ou mais, e nenhuma alonga mais de 2 rodadas. O prego cego, até 5 pontos (folga até 8: são metade das lutas).
  EV4 A FORÇA, em três mãos (quem não tem ordem; a ordem escrita na boa hora; quem lança tudo o que a tela oferece): até +20 pontos em TODA cena, dentro de dois erros, com 400 lutas onde houver suspeita. As cenas são a em que cada um dos 22 brilha, as segundas dos fortes e todas as da GRADE
      (provas_elementos_grade.py). Aqui, num relance: todos saem na cena deles, e nenhuma suspeita passa. No `fundo`: a grade inteira, as cenas deles nas três mãos, e os fortes com 450 lutas em cada cena, três dados, a média até +20 SEM folga e não abaixo de zero mais do que o erro.
  EV5 A LUTA INTEIRA: 400 lutas sorteadas, com os novos na mão dos dois lados: nenhuma exceção, tudo em JSON, o que se grava até 1 KB, a conta do elemento entre 0,5 e 1,5 vez (medida no próprio ponto, a cada feitiço que fere), nenhuma tela torta.
  EV6 AS TRAVAS: não se salta por casa fechada; a volta para casa não apaga peça; a parede abre em 28 dias; o carrapicho leva a lugar que existe; o que ninguém ouviu não tem nome na tela.
  EV7 O MUNDO: 364 dias: poucas pessoas cheias por vez, poucas nódoas, transborda pouco, nenhuma prata nasce, o save não incha, a virada até 8 ms.
  EV8 COMO O JOGADOR, NA LUTA: 32 lutas; tudo o que a tela oferece é aceito (o MOTIVO da voz, trocado por um dos seis), já na parada de abertura, com gravação a cada ordem e depois da luta (é esse mundo que se confere), e todo feitiço que a abertura mostra é dado ao menos uma vez.
  EV9 COMO O JOGADOR, NO MUNDO: 120 comandos de verdade, gravando e com o relógio andando além do prazo mais longo: nenhuma exceção, estado válido, a prata do mundo a mesma no mesmo dia, nada caro (peça, ferida, vida) sem que um comando antes avise, metade ou mais passa (dois terços saem com o mundo arrumado para eles), em 12 coisas diferentes ou mais; antes do sorteio, cada um dos 20 tipos ao menos uma vez.
  EV10 O PREGO QUE ESTALA: todo feitiço de grau 4 e 5 sai pela metade, também o que se canaliza, e a marca some; a ferrugem, pelas seis categorias.
  EV11 A MESA: a palavra que volta tem teto, o escudo largado volta à mão, a ordem que segue se digita de novo, a página alheia tem "?", a palavra solta devolve uma ação por turno, o porteiro se cala, a obra interrompida diz por quê, a palavra que ninguém do lado de cá conhece não tem nome até sair, o que já se fez não se oferece de novo, a ordem de baixo assume quando o alvo cai antes da vez, e a linha avisa quando o momento é ruim.
  EV12 OS NOMES: nenhum módulo da área chama nome que não existe.
  EV15 A PERDA FORA DA LUTA: toda conta que cai na virada (as seis famílias acima da conta, o sal preto, os pregos, o que vence) é dita na tela de antes, com o que se perde e como evitar, e contada, item a item, no comando em que cai,
      que para ali; e o resto ao lado da ordem é o que o lance deixa, com qualquer mão, no osso e na nódoa. A trovoada na pior cena dela, com 3000 lutas de `oferta`: até +20, sem folga (medida à parte; está em 07_grade_SO_O_MESTRE.txt).
Uso: python3 provas_elementos_var.py [ev1 .. ev15]     sem nada: tudo (até 60 s de conta)
     python3 provas_elementos_var.py fundo [partes=N]     a força a fundo: os fortes, as cenas deles e a grade inteira (mais de uma hora de conta: em segundo plano; a saída da grade fica em projeto/etapa_variedade/regras/07_grade_SO_O_MESTRE.txt)
     python3 provas_elementos_var.py mede [escrita | oferta] [N [DADO]] [NOME...]     a força inteira, com N lutas por lado (padrão 400, dado 11)"""
import contextlib, copy, hashlib, io, json, os, random, re, shutil, sys, tempfile, time, traceback, pickle

RAIZ = os.path.dirname(os.path.abspath(__file__)); sys.dont_write_bytecode = True; sys.path.insert(0, RAIZ); os.chdir(RAIZ)
_TMP = tempfile.TemporaryDirectory(prefix='provas_elementos_var_'); os.environ['MOTOR10_MUNDO'] = _TMP.name
import secrets
_R = random.Random(770); secrets.randbelow = lambda n: _R.randrange(n); secrets.choice = lambda s: s[_R.randrange(len(s))]
json.dump = lambda o, f, **k: f.write(json.dumps(o, **{**k, 'indent': None}))      # só a pressa: o mesmo save, sem o recuo das linhas (o recuo é metade da conta desta prova)

import ganchos as G, luta as L, magia as MG, bichos, tabelas as T
from pessoas import padrao, veste
from provas import mago, arqueira, _g
G.carrega(); G.registra_banco()
import elementos as X, elementos_var as Z, tabelas_elementos_var as V, estados_var as EV
import provas_elementos_grade as GR
N = V.NOVOS_EL; RES = {}; C2 = 2


def diz(nome, ok, mais=''): RES[nome] = bool(ok); print(('ok     ' if ok else 'FALHA  ') + nome + (f'   {mais}' if mais != '' else ''), flush=True)
def q(fn, *a, **k):
    with contextlib.redirect_stdout(io.StringIO()): return fn(*a, **k)
def saiu(fn, *a, **k):
    try: q(fn, *a, **k); return ''
    except SystemExit as e: return str(e.code)


# ---------- a gente ----------
def m(n, sabe, trad='arcano', mao=8, **k): return dict(mago(n, 50, C2, m=mao, trad=trad, sabe=tuple(sabe)), **k)
def g(n, fam='espada', c=C2): return _g(n, None, 50, c, c, familia=fam)
def pl(n, c=C2): return veste(padrao(n, 50), arma=('martelo', c), armadura=('placa', c), escudo=c if T.FAMILIAS['martelo']['maos'] == 1 else None)
def couro(n, c=C2): return veste(padrao(n, 50), arma=('espada', c), armadura=('couro', c), escudo=c)
def sombrio(n, k): return veste(padrao(n, 50, molde='guerreiro', maestria={'espada': 6, 'pacto': 6}, feiticos=['mau-olhado', *k], tradicao='pacto'), arma=('espada', C2), armadura=('malha', C2), escudo=C2)
def cm(n): return veste(padrao(n, 50), arma=('machado', C2), armadura=('couro', C2))
_so = lambda x: sombrio(x, ('sombra-a-sombra',)); _mg = lambda x: m(x, ('seta', 'escudo'), linha='trás'); _ar = lambda x: arqueira(x, 50, C2); _ver = lambda k: m('Ana', ('espinho', 'raízes') + k, 'verde', linha='trás'); _pac = lambda k: m('Ana', ('mau-olhado', 'sangria') + k, 'pacto', linha='trás')
_fogo = ('seta', 'lança-de-fogo', 'escudo'); _foge = ('seta', 'passo-curto', 'lança-de-fogo')
CENAS = {   # a cena em que cada um brilha: (o lado dele, com ou sem o feitiço · o outro lado · como começa)
 'chama-mão': (lambda k: [m('Ana', ('seta', 'escudo') + k), g('Bia')], lambda: [g('Cai'), g('Dom')], dict(inicio='colado')),      # Bia começa sem a arma na mão (PREPARA)
 'mão-de-chumbo': (lambda k: [m('Ana', ('seta', 'escudo') + k), g('Bia', 'martelo')], lambda: [g('Cai'), g('Dom')], {}),
 'contra-palavra': (lambda k: [m('Ana', ('seta', 'escudo') + k)], lambda: [m('Dom', ('seta', 'prender', 'escudo', 'lança-de-fogo', 'bola-de-fogo'))], {}),
 'rédea-do-vento': (lambda k: [m('Ana', ('seta', 'escudo') + k), g('Bia')], lambda: [_ar('Eva'), _ar('Iva')], dict(inicio='longe')),
 'hora-emprestada': (lambda k: [m('Ana', ('seta', 'escudo') + k), g('Bia')], lambda: [g('Cai'), g('Dom')], {}),
 'dobra': (lambda k: [m('Ana', ('seta', 'escudo') + k, linha='trás'), g('Bia'), g('Bel')], lambda: [g('Cai'), _ar('Eva'), m('Dom', _fogo, linha='trás')], dict(inicio='longe')),
 'trovoada': (lambda k: [_mg('Ana') if not k else m('Ana', ('seta', 'escudo') + k, linha='trás'), _ar('Bia')], lambda: [pl('Cai'), pl('Dom')], dict(inicio='longe')),      # os de ferro ainda a caminho, debaixo das flechas
 'hora-surda': (lambda k: [m('Ana', ('seta',) + k), g('Bia'), g('Bel')], lambda: [m('Eva', _fogo), m('Dom', _fogo), m('Edu', ('cura', 'juízo'), 'fé')], {}),      # o bando de ferro contra o bando de Mana (o desenho)
 'risco-de-sal': (lambda k: [m('Ana', ('cura', 'guarda') + k, 'fé', carga={'sal': 3}, linha='trás'), g('Bia'), g('Bel')], lambda: [bichos.bicho('múmia', nome='Mu'), bichos.bicho('múmia', nome='Mi')], {}),
 'sino-de-guerra': (lambda k: [m('Ana', ('cura', 'juízo') + k, 'fé'), cm('Bia'), cm('Bel')], lambda: [pl('Cai'), pl('Dom')], {}),
 'enquanto-eu-rezar': (lambda k: [m('Ana', ('cura',) + k, 'fé', linha='trás'), g('Bia'), g('Bel')], lambda: [g('Cai'), g('Caio'), g('Dom')], {}),
 'enxurrada': (lambda k: [m('Ana', ('espinho', 'raízes') + k, 'verde'), g('Bia')], lambda: [g('Cai'), g('Dom')], {}),
 'carrapicho': (lambda k: [_ver(k), g('Bia'), g('Bel')], lambda: [m('Dom', _foge), m('Edu', _foge)], {}),      # quem salta para fugir
 'raiz-mestra': (lambda k: [_ver(k), _mg('Ava'), g('Bia'), g('Bel')], lambda: [_so('Dom'), _so('Edu'), _so('Eva')], dict(tempo=['escuro'], inicio='longe')),      # quem salta para cima
 'parede-de-terra': (lambda k: [_ver(k), g('Bia'), g('Bel')], lambda: [_ar('Eva'), _ar('Iva'), _ar('Ova')], dict(inicio='longe')),
 'sopro-do-cogumelo': (lambda k: [m('Ana', ('espinho', 'casca') + k, 'verde', linha='trás'), _mg('Ava'), _mg('Iva')], lambda: [_mg('Dom'), _mg('Edu'), _mg('Eva')], dict(inicio='longe')),
 'ferrugem': (lambda k: [_ver(k), couro('Bia'), couro('Bel')], lambda: [pl('Cai'), pl('Dom'), pl('Edu')], {}),
 'aposta': (lambda k: [_pac(k), _g('Bia', None, 75, 3, 3, 3)], lambda: [g('Cai'), g('Dom'), g('Edu'), g('Eva')], {}),      # quem acerta quase sempre, contra muitos
 'sombra-a-sombra': (lambda k: [sombrio('Ana', k), g('Bia')], lambda: [m('Dom', ('seta', 'bola-de-fogo', 'escudo')), g('Cai')], dict(tempo=['escuro'], inicio='longe')),
 'ferida-trocada': (lambda k: [_pac(k), g('Bia')], lambda: [g('Cai'), g('Dom')], {}),      # Bia começa com uma ferida grave, e Cai com um arranhão (PREPARA)
 'prato-alheio': (lambda k: [_pac(k), g('Bia'), g('Bel')], lambda: [g('Cai'), g('Caio'), m('Edu', ('cura',), 'fé', linha='trás'), m('Edo', ('cura',), 'fé', linha='trás')], {}),
 'voz-de-dentro': (lambda k: [m('Ana', ('mau-olhado', 'sangria') + k, 'pacto'), g('Bia')], lambda: [g('Cai'), g('Dom')], {}),
}
def _fere(S): b, c = nm(S, 'Bia', 'Cai'); b['feridas'].append(['braços', True]); L._filete(S, b, max(2, b['pvmax'] // 25), 9, 'corte', soma=False); L._filete(S, c, 1, 4, 'corte', soma=False)
PREPARA = {'chama-mão': lambda S: nm(S, 'Bia')[0].update(sem_arma=True), 'ferida-trocada': _fere, 'voz-de-dentro': lambda S: [x.update(el_lido=True) for x in S['L']]}      # a voz: quem a lança já olhou os rostos
_nv = lambda n, sabe, nv, c, **k: dict(mago(n, nv, c, m=8, sabe=tuple(sabe)), **k); _pesado = lambda n, nv, c: veste(padrao(n, nv), arma=('martelo', c), armadura=('placa', c))      # malho de duas mãos e placa, sem outra arma
def _um_so(nv, c): return lambda k: [_nv('Ana', ('seta', 'escudo') + k, nv, c), veste(padrao('Bia', nv), arma=('espada', c), armadura=('couro', c), escudo=c)], lambda: [_pesado('Cai', nv + 5, c + 1)], dict(inicio='longe')      # de longe: já em cima, quem não tem ordem não a lança, e a força não se media
def _duelo(nv, c): return lambda k: [_nv('Ana', ('seta', 'escudo') + k, nv, c)], lambda: [_pesado('Cai', nv, c)], dict(inicio='longe')
SEGUNDAS = {   # a segunda cena dos fortes: a que eles fariam render mais do que a deles (a força se mede nas duas)
 'trovoada/com um de espada, e não de arco': (lambda k: [m('Ana', ('seta', 'escudo') + k), couro('Bia')], lambda: [pl('Cai'), pl('Dom')], dict(inicio='longe')),
 'trovoada/os dois de placa já perto': (lambda k: [m('Ana', ('seta', 'escudo') + k), couro('Bia')], lambda: [pl('Cai'), pl('Dom')], {}),
 'trovoada/dois de placa, uma categoria acima, nível 20': (lambda k: [_nv('Ana', ('seta', 'escudo') + k, 20, 2, linha='trás'), veste(padrao('Bia', 20), arma=('espada', 2), armadura=('couro', 2), escudo=2)], lambda: [_pesado('Cai', 20, 3), _pesado('Dom', 20, 3)], dict(inicio='longe')),
 'trovoada/um só de placa, uma categoria acima, nível 50': _um_so(50, 2), 'trovoada/o mesmo, nível 20': _um_so(20, 2), 'trovoada/o mesmo, nível 13': _um_so(13, 1),
 'trovoada/duelo limpo contra a placa, nível 50': _duelo(50, 2), 'trovoada/duelo limpo, nível 20': _duelo(20, 2), 'trovoada/duelo limpo, nível 13': _duelo(13, 1),
 'sombra-a-sombra/começa perto': (CENAS['sombra-a-sombra'][0], CENAS['sombra-a-sombra'][1], dict(tempo=['escuro'], inicio='perto')),
 'sombra-a-sombra/dois saem da sombra': (lambda k: [sombrio('Ana', k), sombrio('Ava', k)], CENAS['sombra-a-sombra'][1], dict(tempo=['escuro'], inicio='perto')),
 'enquanto-eu-rezar/dois de placa na frente': (lambda k: [m('Ana', ('cura',) + k, 'fé', linha='trás'), pl('Bia'), pl('Bel')], CENAS['enquanto-eu-rezar'][1], {}),
 'hora-surda/três magos de fogo': (CENAS['hora-surda'][0], lambda: [m('Eva', _fogo), m('Dom', _fogo), m('Iva', _fogo)], {}),
 'ferrugem/dois de machado e couro': (lambda k: [_ver(k), cm('Bia'), cm('Bel')], CENAS['ferrugem'][1], {}),
 'voz-de-dentro/um de placa entre eles': (CENAS['voz-de-dentro'][0], lambda: [pl('Cai'), g('Dom')], {}),
 'hora-emprestada/o amigo de malho': (lambda k: [m('Ana', ('seta', 'escudo') + k), g('Bia', 'martelo')], CENAS['hora-emprestada'][1], {}),
}
PERIGOSOS = ('hora-emprestada', 'enquanto-eu-rezar', 'voz-de-dentro', 'hora-surda')


def _cena(k):
    a, b, o = CENAS.get(k) or SEGUNDAS[k]; f = k.partition('/')[0]; return k, (lambda com: a((f,) if com else ())), b, o
def uma(k, com, s, mao='robo'):
    """uma luta da cena de k, com o dado s: (o ponto de A, k saiu?). As três mãos são as da grade (provas_elementos_grade.joga): quem não tem ordem, a ordem escrita, e quem lança tudo o que a tela oferece"""
    _, a, b, o = _cena(k); f = k.partition('/')[0]; return GR.joga(a, b, o, f, com, s, mao, PREPARA.get(f))
def forca(k, n, s=11, mao='robo'):
    """(% sem ele, % com ele, % das lutas em que saiu, o erro da diferença): as mesmas lutas, dado por dado, até ele sair"""
    r = [(uma(k, False, s * 100000 + i)[0], *uma(k, True, s * 100000 + i, mao)) for i in range(n)]; d = [100 * (y - x) for x, y, _ in r]; mu = sum(d) / n
    return 100 * sum(x[0] for x in r) / n, 100 * sum(x[1] for x in r) / n, 100 * sum(x[2] for x in r) / n, (sum((x - mu) ** 2 for x in d) / n / n) ** .5


def mede(n=400, quais=(), mao='robo', s=11):
    ok = True
    for k in quais or CENAS:
        a, b, u, e = forca(k, n, s, mao); bom = u > 0 and -e <= b - a <= 20 + 2 * e; ok &= bom; print(f"{'ok' if bom else 'FORA':5}{k:20} sem {a:4.0f}%  com {b:4.0f}%  {b - a:+5.1f} (erro {e:.1f})  usado em {u:.0f}% das lutas   {mao}", flush=True)
    return ok


# ---------- a cena na mão ----------
def cena(a, b, sem=3, inicio='colado', **o):
    L.semente(sem); S = L.nova(a, b, quieto=False, var=True, inicio=inicio, **o); S['r'] = 1; S['comecou'] = True; G.avisa('luta.abre', S); G.avisa('luta.rodada', S); return S
def nm(S, *n): return [L.por_nome(S, x) for x in n]
def ha(S, t): return any(t in x for x in S['log'])
def solta(S, quem, k, alvo=None, casa=None, campo=None):
    """o feitiço sai com a mão certa (o dado de quem lança é o maior): o que se prova é o depois"""
    f = L.por_nome(S, quem); f['mana'] = f['mana_max'] = 99; j = MG.jogada; MG.jogada = lambda *a, **q: dict(j(*a, **q), total=999, crit=False, falha=False)
    try: return Z.solta(S, f, k, alvo, casa, campo, c=MG.conj(S, f, k, None)[1])
    finally: MG.jogada = j
def volta(S, n=1):
    for _ in range(n): G.avisa('luta.fecha_rodada', S); S['r'] += 1; G.avisa('luta.rodada', S)


def _voz(nov, B, m_=None, tot=None):
    S = cena([nov('pacto', 'voz-de-dentro')], B); a, c = nm(S, 'Ana', 'Cai'); certo = Z.motivo(c); mot = next(x for x in V.MOTIVO if x != certo) if m_ else certo
    if tot is None: solta(S, 'Ana', 'voz-de-dentro', 'Cai', campo=[mot]); return S, a, c
    j = MG.jogada; MG.jogada = lambda *x, **q_: dict(j(*x, **q_), total=tot, crit=False, falha=False)
    try: Z.solta(S, a, 'voz-de-dentro', 'Cai', None, [mot], c=C2)
    finally: MG.jogada = j
    return S, a, c


# ---------- EV1 ----------
def ev1():
    ok = True; n = 0; novos = [k for k in N if 'L' in N[k]['onde']]
    par = [(lambda k: [m('Ana', ('seta', 'escudo', 'bola-de-fogo') + k)], lambda: [m('Dom', ('seta', 'lança-de-fogo')), g('Cai')]), (lambda k: [m('Ana', ('cura', 'guarda') + k, 'fé'), g('Bia')], lambda: [bichos.bicho('ogro'), pl('Cai')])]
    for a, b in par:
        for s in range(12):
            r = []
            for k in ((), tuple(novos)):      # sem S['var'] o feitiço novo na ficha não rola um dado nem escreve uma linha
                L.semente(s); S = L.nova(a(k), b(), inicio='perto'); L.corre(S); r.append(json.dumps([S['log'], S['fim'], [(f['nome'], f['pv'], f.get('mana')) for f in S['L']]], ensure_ascii=False)); ok &= not any(c.startswith('el_') for f in S['L'] for c in f) and 'el' not in S
            ok &= r[0] == r[1]; n += 1
    diz('EV1 sem a marca da etapa, a luta é a mesma, dado por dado', ok, f'{n} lutas')


# ---------- EV2 ----------
def ev2():
    d = []; T_ = lambda nome, ok, mais='': d.append((nome, bool(ok), mais)); nov = lambda t, *k, **o: m('Ana', k, t, controla=True, **o)
    S = cena([nov('arcano', 'chama-mão'), g('Bia')], [g('Cai')]); a, b, c = nm(S, 'Ana', 'Bia', 'Cai'); b['sem_arma'] = True; solta(S, 'Ana', 'chama-mão', 'Bia'); T_('chama-mão: a arma volta à mão do amigo', not b['sem_arma'])
    S = cena([nov('arcano', 'mão-de-chumbo'), g('Bia')], [g('Cai')]); a, b, c = nm(S, 'Ana', 'Bia', 'Cai'); solta(S, 'Ana', 'mão-de-chumbo', 'Bia'); p1 = G.soma('luta.pilha', S, b, c, b['arma']); EV.tira(S, b, 'pesado'); b.pop('el_chumbo', None); p0 = G.soma('luta.pilha', S, b, c, b['arma'])
    T_('mão de chumbo: o amigo pesado bate mais, e solto volta ao que era', .3 <= p1 - p0 <= .5, (p1, p0))
    S = cena([nov('arcano', 'contra-palavra', 'escudo'), g('Bia')], [m('Dom', ('bola-de-fogo',))], inicio='perto'); a, b, e = nm(S, 'Ana', 'Bia', 'Dom'); a['mana'] = 99; b['est'] = {'escudo': [6, 9]}; a['est'] = {'escudo': [6, 9]}; a['el_dei'] = ['escudo']; solta(S, 'Ana', 'contra-palavra', 'Dom')
    T_('contra-palavra: espera, e o que ela pôs nos outros cai', a.get('el_olha', [0, 0, 0])[2] == 'tudo' and 'escudo' not in b['est'] and 'escudo' in a['est'])
    S = cena([nov('arcano', 'rédea-do-vento')], [arqueira('Eva', 50, C2)], inicio='longe'); e, = nm(S, 'Eva'); w = e['arma']; al = w['alcance']; ac = G.soma('luta.fixo', S, e, 'acerto', w, None); solta(S, 'Ana', 'rédea-do-vento'); d_ = G.soma('luta.fixo', S, e, 'acerto', w, None) - ac; al2 = w['alcance']; volta(S, N['rédea-do-vento']['dur'] + 1)
    S2 = cena([nov('arcano', 'rédea-do-vento')], [g('Cai')], inicio='longe'); c, = nm(S2, 'Cai'); solta(S2, 'Ana', 'rédea-do-vento'); p_ = [L._passo(S2, c)]; S2['anda'] = 'Cai'; L._pisou(S2, c, c['x'] + 1); S2.pop('anda'); p_.append(L._passo(S2, c)); c['turnos_n'] += 1; p_.append(L._passo(S2, c)); T_('rédea do vento: só o primeiro passo de cada turno perde 1 casa', p_ == [T.PASSO - 1, T.PASSO, T.PASSO - 1], p_)
    T_('rédea do vento: o tiro contra ele perde acerto e alcance, e volta', d_ == V.VENTO['tiro'] and al2 == al - 2 and w['alcance'] == al, (d_, al, al2))
    S = cena([nov('arcano', 'hora-emprestada'), g('Bia')], [g('Cai')]); b, c = nm(S, 'Bia', 'Cai'); solta(S, 'Ana', 'hora-emprestada', 'Bia'); deve = b.get('el_deve'); G.avisa('luta.turno', S, b); T_('hora emprestada: age agora, e o turno dela não vem', deve and any('se cobra agora' in x for x in S['log']) and any('Bia golpeia' in x for x in S['log'])); T_('hora emprestada: nunca em si, e uma vez por pessoa', Z.atoa(S, nm(S, 'Ana')[0], 'hora-emprestada', nm(S, 'Ana')[0]) and Z.atoa(S, nm(S, 'Ana')[0], 'hora-emprestada', b))
    S = cena([nov('arcano', 'dobra'), g('Bia')], [g('Cai')], inicio='longe'); solta(S, 'Ana', 'dobra', campo=[1, 7]); T_('dobra: duas casas são a mesma, e a dobra se desfaz', S['el'].get('dobra')); volta(S, 5); T_('dobra: tem prazo', not S.get('el', {}).get('dobra'))
    S = cena([nov('arcano', 'trovoada'), couro('Bia')], [pl('Cai')]); c, = nm(S, 'Cai'); pv = c['pv']; solta(S, 'Ana', 'trovoada'); volta(S); T_('trovoada: o raio acha quem tem mais ferro', c['pv'] < pv)
    S = cena([nov('arcano', 'trovoada'), pl('Bia')], [couro('Cai')]); b, = nm(S, 'Bia'); pv = b['pv']; solta(S, 'Ana', 'trovoada'); volta(S); T_('trovoada: o amigo de ferro é o alvo', b['pv'] < pv); S['el']['finco'] = [99, 'Bia']; pv = b['pv']; S['el']['trov'][1] = 9; volta(S); T_('trovoada: a arma fincada leva o raio', b['pv'] == pv)
    S = cena([nov('arcano', 'hora-surda')], [m('Dom', ('seta', 'escudo'))]); e, = nm(S, 'Dom'); e['est'] = {'escudo': [6, 9]}; solta(S, 'Ana', 'hora-surda'); T_('hora surda: o feitiço em curso dorme, dos dois lados não se lança, e depois acorda', not e['est'] and Z.surdo(S, e['x'], True) and Z.surdo(S, nm(S, 'Ana')[0]['x'], True)); volta(S, N['hora-surda']['dur']); T_('hora surda: quem a calou perde o turno que vem', nm(S, 'Ana')[0].get('var_deve') == T.ACOES); T_('hora surda: passa', 'escudo' in e['est'] and not Z.surdo(S, e['x'], True))
    S = cena([nov('fé', 'risco-de-sal')], [bichos.bicho('esqueleto', nome='Osso')], inicio='perto'); o, a = nm(S, 'Osso', 'Ana'); solta(S, 'Ana', 'risco-de-sal', casa=o['x'] - 1); o['pvmax'] = o['pv'] = pv = 900; o['x'] -= 1; r = L._pisou(S, o, o['x'] + 1, 'Osso'); T_('risco de sal: o morto que cruza paga, e o passo acaba ali', r and o['pv'] < pv and L._livre(S, o, o['x'], True), (r, pv, o['pv']))
    pv = a['pv']; a['x'] = o['x'] - 1; o['x'] += 1; a['x'] += 1; T_('risco de sal: o vivo passa sem pagar', not L._pisou(S, a, a['x'] - 1, 'Ana') and a['pv'] == pv); o['turnos_n'] = o.get('turnos_n', 0) + 1; pv = o['pv']; L.golpe(S, o, a, L.arma_de(S, o)); p1 = o['pv']; L.golpe(S, o, a, L.arma_de(S, o)); T_('risco de sal: quem bate em cima dele paga também, uma vez por turno', p1 < pv and o['pv'] == p1, (pv, p1, o['pv']))
    solta(S, 'Ana', 'risco-de-sal', casa=o['x'] + 1); T_('risco de sal: um só por vez', Z._riscos(S) == [o['x'] + 1] and bool(Z.atoa(S, a, 'risco-de-sal', None, None, o['x'] + 1)), (Z._riscos(S), o['x'], a['estado'], o['estado'], S['log'][-3:]))
    S = cena([nov('fé', 'sino-de-guerra'), pl('Bia')], [pl('Cai'), couro('Dom')]); b, c, o = nm(S, 'Bia', 'Cai', 'Dom'); o['escudo'] = None; solta(S, 'Ana', 'sino-de-guerra'); T_('sino de guerra: a placa trinca dos dois lados; o couro não sente', b.get('el_sino') and c.get('el_sino') and not o.get('el_sino'))
    S = cena([nov('fé', 'enquanto-eu-rezar'), g('Bia')], [g('Cai')]); a, b = nm(S, 'Ana', 'Bia'); solta(S, 'Ana', 'enquanto-eu-rezar'); b['pv'] = 0; pv = a['pv']; L._cai(S, b, 50); T_('enquanto eu rezar: não cai, e quem reza paga', b['estado'] == 'pe' and a['pv'] < pv, b['pv']); Z._acaba_reza(S, a, 'a prova'); b['pv'] = 0; L._cai(S, b, 50); T_('enquanto eu rezar: levantado, a gente cai', b['estado'] != 'pe')
    S = cena([nov('fé', 'volta-para-casa'), g('Bia')], [g('Cai')]); b, = nm(S, 'Bia'); b['estado'] = 'caido'; solta(S, 'Ana', 'volta-para-casa'); T_('volta para casa: leva até o caído, e a luta acaba como fuga', all(x['estado'] == 'fugiu' for x in nm(S, 'Ana', 'Bia')) and S['fim'] == 'B')
    S = cena([nov('verde', 'enxurrada')], [g('Cai')], inicio='perto'); c, = nm(S, 'Cai'); x = c['x']; c['filetes'].append([5, 3, 'fogo']); solta(S, 'Ana', 'enxurrada', 'Cai')
    T_('enxurrada: molha, apaga e empurra', EV.esta(S, c, 'encharcado') and not any(z[2] == 'fogo' for z in c['filetes']) and c['x'] > x, (x, c['x']))
    S = cena([nov('verde', 'carrapicho'), g('Bia')], [g('Cai')], inicio='perto'); c, = nm(S, 'Cai'); solta(S, 'Ana', 'carrapicho', 'Cai')
    T_('carrapicho: ancora de verdade, e quem o arranca paga e se solta', EV.esta(S, c, 'ancorado') and c['rx']['ancorado'][1] == 'Ana' and EV.pode_saltar(S, c)); pv = c['pv']; G.algum('luta.acao', S, c, (Z.ACAO, 'carr', None)); T_('carrapicho: arrancado', c['pv'] < pv and not EV.esta(S, c, 'ancorado') and not c.get('el_carr'))
    S = cena([nov('verde', 'raiz-mestra')], [g('Cai')]); solta(S, 'Ana', 'raiz-mestra', casa=0); nm(S, 'Ana')[0]['rx_leva'] = ['tocha']; T_('raiz-mestra: prende as casas, e o fogo a solta', Z.VERBOS['raiz'][1](S, nm(S, 'Ana')[0]) == '' and (G.algum('luta.acao', S, nm(S, 'Ana')[0], (Z.ACAO, 'raiz', None)) or 1) and not S['el'].get('raiz'))
    S = cena([nov('verde', 'parede-de-terra')], [g('Cai')], inicio='longe'); solta(S, 'Ana', 'parede-de-terra', casa=2); n = S['el']['parede'][0][1]; [Z._bate_parede(S, 2, 1) for _ in range(n)]; T_('parede de terra: aguenta seis golpes, e vem abaixo', n == 6 and not S['el'].get('parede'))
    S = cena([nov('verde', 'sopro-do-cogumelo')], [g('Cai'), g('Dom')], inicio='perto'); c, o = nm(S, 'Cai', 'Dom'); o['el_pano'] = True; o['x'] = c['x']; solta(S, 'Ana', 'sopro-do-cogumelo', casa=c['x']); [G.avisa('luta.turno', S, x) for x in (c, o)]; T_('sopro do cogumelo: a primeira dose envenena; o pano na cara a segura', c.get('el_dose') == 1 and c['veneno'] and not o.get('el_dose')); G.avisa('luta.turno', S, c); T_('sopro do cogumelo: a segunda pesa nas pernas', EV.esta(S, c, 'lento'))
    S = cena([nov('verde', 'ferrugem'), pl('Bia')], [pl('Cai')]); b, c = nm(S, 'Bia', 'Cai'); d0 = G.passa('luta.dano', 100, S, c, b, c['arma']); solta(S, 'Ana', 'ferrugem', 'Cai'); T_('ferrugem: apodrece o ferro dos dois lados', c.get('el_ferr') and b.get('el_ferr') and 'el_ferr' in json.dumps(S))
    S = cena([nov('pacto', 'aposta'), g('Bia')], [g('Cai')]); b, c = nm(S, 'Bia', 'Cai'); T_('aposta: em amigo e em inimigo; a segunda paga metade', solta(S, 'Ana', 'aposta', 'Bia') is None and b['el_aposta'][0] == .5 and solta(S, 'Ana', 'aposta', 'Cai') is None and c['el_aposta'][0] == .25)
    S = cena([sombrio('Ana', ('sombra-a-sombra',))], [g('Cai')], inicio='longe', tempo=['escuro']); a, c = nm(S, 'Ana', 'Cai'); a['x'] = c['x'] - 6; solta(S, 'Ana', 'sombra-a-sombra', 'Cai'); T_('de sombra a sombra: sai às costas', a['x'] > c['x'] and L.dist(a, c) == 1); S = cena([sombrio('Ana', ('sombra-a-sombra',))], [g('Cai')], inicio='longe'); T_('de sombra a sombra: com luz não há caminho', Z.atoa(S, nm(S, 'Ana')[0], 'sombra-a-sombra', nm(S, 'Cai')[0]))
    S = cena([nov('pacto', 'ferida-trocada'), g('Bia')], [g('Cai')]); b, c = nm(S, 'Bia', 'Cai'); b['feridas'].append(['braços', True]); b['filetes'].append([9, 3, 'corte']); c['filetes'].append([2, 1, 'corte']); solta(S, 'Ana', 'ferida-trocada', 'Bia', campo=['Cai'])
    T_('ferida trocada: a grave muda de corpo, e o PV não', c['feridas'][-1:] == [['braços', True]] and not b['feridas'][b['feridas_antes']:] and c['filetes'][0][0] == 9)
    S = cena([nov('pacto', 'prato-alheio')], [g('Cai'), m('Edu', ('cura',), 'fé')]); a, c = nm(S, 'Ana', 'Cai'); a['pv'] = c['pv'] = 40; solta(S, 'Ana', 'prato-alheio'); v = G.passa('luta.cura', 20, S, c, nm(S, 'Edu')[0], 'magia', 'cura'); T_('prato alheio: a cura do outro vem para ela', a['pv'] > 40 and not v, (a['pv'], v)); c['carga'] = {'veneno:1': 1}; T_('prato alheio: beber veneno a envenena', Z.VERBOS['veneno'][1](S, c) == '' and (G.algum('luta.acao', S, c, (Z.ACAO, 'veneno', None)) or 1) and a['veneno'])
    voz = lambda B, m_=None, tot=None, **o: _voz(nov, B, m_, tot, **o); S, a, c = voz([g('Cai'), g('Dom')]); T_('voz de dentro: com o motivo certo, muda de lado', c['lado'] == 'A'); T_('voz de dentro: uma vez por luta', 'uma vez por luta' in Z.atoa(S, a, 'voz-de-dentro', nm(S, 'Dom')[0], [Z.motivo(nm(S, 'Dom')[0])]) and Z.em_quem(S, a, 'voz-de-dentro', None) is None); volta(S); era = c['lado']; c['turnos_n'] += 1; volta(S); T_('voz de dentro: luta um turno dele deste lado, acorda no fim da rodada, e volta', era == 'A' and c['lado'] == 'B')
    S, a, c = voz([g('Cai'), g('Dom')], tot=-99); T_('voz de dentro: há Firmeza contra ela, e quem resiste segue como estava', c['lado'] == 'B' and c['atordoado'] < 9 and ha(S, 'não cede'))
    for q, B in (('de nível acima', [dict(g('Cai'), nivel=51), g('Dom')]), ('de categoria acima', [g('Cai', c=C2 + 1), g('Dom')]), ('sozinho', [g('Cai')]), ('líder', [dict(g('Cai'), lider=True), g('Dom')])): S, a, c = voz(B); T_('voz de dentro: quem é ' + q + ' só hesita um turno', c['lado'] == 'B' and c['atordoado'] >= 9, S['log'][-2:])
    S = cena([dict(g('Cai'), controla=True), g('Dom')], [nov('pacto', 'voz-de-dentro')]); a, c = nm(S, 'Ana', 'Cai'); a['controla'] = False; solta(S, 'Ana', 'voz-de-dentro', 'Cai', campo=[Z.motivo(c)]); T_('voz de dentro: na boca do outro lado vale o mesmo', c['lado'] == 'B' and c['atordoado'] == 0 and Z.atoa(S, a, 'voz-de-dentro') != '', (c['lado'], c['atordoado']))
    S, a, c = voz([g('Cai'), g('Dom')], m_='errado'); T_('voz de dentro: errada, volta em quem falou', c['lado'] == 'B' and EV.esta(S, a, 'confuso')); S['el'].pop('voz'); c['el_imune'] = True; solta(S, 'Ana', 'voz-de-dentro', 'Cai', campo=[Z.motivo(c)]); T_('voz de dentro: quem já disse o motivo ao líder não ouve nada', c['lado'] == 'B')
    # o que repetido passava do teto vale uma vez: a rédea e a hora surda, por luta; o arrasto e as costas, por pessoa
    S = cena([nov('arcano', 'rédea-do-vento', 'hora-surda')], [m('Dom', ('seta',)), g('Cai')], inicio='longe'); a, = nm(S, 'Ana')
    for k, t_ in (('rédea-do-vento', 'uma vez por luta de cada lado'), ('hora-surda', 'uma vez por luta')): solta(S, 'Ana', k); volta(S, 6); T_(f'{k}: a segunda se recusa, e a mesa não a oferece', t_ in Z.atoa(S, a, k) and Z.em_quem(S, a, k, None) is None, Z.atoa(S, a, k))
    S = cena([nov('verde', 'enxurrada')], [g('Cai')], inicio='perto'); c, = nm(S, 'Cai'); solta(S, 'Ana', 'enxurrada', 'Cai'); x = c['x']; pv = c['pv']; volta(S, 4); solta(S, 'Ana', 'enxurrada', 'Cai'); T_('enxurrada: a segunda só molha', c['x'] == x and c['pv'] == pv and EV.esta(S, c, 'encharcado'), (x, c['x'], pv, c['pv']))
    S = cena([sombrio('Ana', ('sombra-a-sombra',))], [g('Cai')], inicio='longe', tempo=['escuro']); a, c = nm(S, 'Ana', 'Cai'); u = []
    for _ in (0, 1): a['x'] = c['x'] - 6; a['el_costas'] = None; solta(S, 'Ana', 'sombra-a-sombra', 'Cai'); u.append((a['x'] > c['x'], bool(a['el_costas'])))
    T_('de sombra a sombra: na segunda vez ele já espera, e apara o golpe inteiro', u == [(True, True), (True, False)] and Z.em_quem(S, a, 'sombra-a-sombra', None) is None, u)
    # o que o vento leva é o mesmo, com um arco ou com cinco; e o amigo pesado bate sem pagar, abre a guarda uma vez em cada um, e paga no fim
    v = []
    for n_ in (1, 3):
        S = cena([nov('arcano', 'rédea-do-vento')], [arqueira(x, 50, C2) for x in ('Eva', 'Iva', 'Ova')[:n_]], inicio='longe'); solta(S, 'Ana', 'rédea-do-vento'); es = [x for x in S['L'] if x['lado'] == 'B']; t_ = []
        for i in range(9): e = es[i % n_]; t_.append(bool(Z._contra_vento(S, e, e['arma']))); Z._atirou(S, e, e['arma'])
        v.append((t_, sum('corrigem a mira' in x for x in S['log'])))
    T_('rédea do vento: leva os primeiros tiros, seja de quem for, e depois os arcos corrigem a mira', v[0] == v[1] == ([True] * V.VENTO['tiros'] + [False] * (9 - V.VENTO['tiros']), 1), v)
    S = cena([nov('arcano', 'rédea-do-vento')], [arqueira('Eva', 50, C2)], inicio='longe'); solta(S, 'Ana', 'rédea-do-vento'); a, e = nm(S, 'Ana', 'Eva'); [L.golpe(S, e, a, e['arma']) for _ in (0, 1)]; T_('rédea do vento: o tiro de verdade entra na conta, e o do outro lado não', S['el']['redea'][2] == 2 and not Z._contra_vento(S, a, dict(e['arma'])), S['el']['redea'])
    S = cena([nov('arcano', 'mão-de-chumbo'), g('Bia')], [g('Cai')]); b, c = nm(S, 'Bia', 'Cai'); solta(S, 'Ana', 'mão-de-chumbo', 'Bia'); f0 = b['fol']; [Z.G.avisa('luta.golpeou', S, b, c, b['arma'], 1, None) for _ in range(3)]; ab = [x for x in S['log'] if 'abre a guarda' in x]; f1 = b['fol']; volta(S, 4); T_('mão de chumbo: o golpe do amigo não custa mais fôlego, abre a guarda uma vez em cada um, e o peso cobra ao largar', f1 == f0 and len(ab) == 1 and c['aberto'] >= 2 and b['fol'] == f0 - V.CHUMBO_COBRA and 'el_chumbo' not in b, (f0, f1, b['fol'], len(ab)))
    S = cena([nov('arcano', 'mão-de-chumbo'), g('Bia')], [g('Cai')]); b, c = nm(S, 'Bia', 'Cai'); solta(S, 'Ana', 'mão-de-chumbo', 'Bia'); EV.tira(S, b, 'pesado'); T_('mão de chumbo: o que solta o peso leva o golpe junto', not Z._de_chumbo(S, b) and not G.soma('luta.pilha', S, b, c, b['arma']))
    # a trovoada na chuva: o molhado não a multiplica
    v = []
    for t_ in ([], ['chuva']):
        for B in ([pl('Cai')], [pl('Cai'), pl('Dom'), pl('Edu')]): S = cena([nov('arcano', 'trovoada')], B, inicio='longe', tempo=t_); [x.update(x=8, pv=900, pvmax=900) for x in S['L'] if x['lado'] == 'B']; solta(S, 'Ana', 'trovoada'); L.semente(9); [Z._raio(S, S['el']['trov']) for _ in range(3)]; v.append(sum(900 - x['pv'] for x in S['L'] if x['lado'] == 'B'))
    T_('trovoada: no seco ou na chuva, com um corpo de ferro ou três, o dano ao todo é o mesmo', max(v) <= 1.35 * min(v) and v[0] > 0, v)
    # o companheiro virado derruba, e não mata: com o ferro e com o feitiço
    v = []
    for i in range(60):
        S = cena([dict(g('Bia'), controla=True), dict(m('Ana', ('seta',)), controla=True)], [m('Dom', ('voz-de-dentro',), 'pacto'), g('Cai')], sem=i); b, a, = nm(S, 'Bia', 'Ana'); solta(S, 'Dom', 'voz-de-dentro', 'Bia', campo=[Z.motivo(b)]); virou = b['lado'] == 'B'; a['pv'] = 1 + i % 5
        if i % 3: L.golpe(S, b, a, L.arma_de(S, b))
        else: MG.fere(S, b, a, 90, False, 'seta', C2)
        v.append((virou, a['estado'], a['morte'][0]))
    T_('voz de dentro: o companheiro virado derruba, e nunca mata: quem cai fica firme', all(x[0] for x in v) and not any(x[1] == 'morto' for x in v) and sum(x[1] == 'caido' for x in v) >= 30 and all(x[2] == 3 for x in v if x[1] == 'caido'), __import__('collections').Counter(v))
    ruim = [x for x in d if not x[1]]; diz(f'EV2 {len(d)} provas, uma a uma: cada feitiço faz, cobra e se responde', not ruim, ruim or '')


# ---------- EV10: o prego que estala (grau 4 e 5 saem pela metade) e a ferrugem das quatro categorias ----------
def lanca_com(k, prego, quem, outros, alvo='Cai', trad='arcano', campo=None, sem=7, perde=False, antes=None, **o):
    """k lançado por inteiro (a boca, o que se canaliza, a saída), com o outro lado de prego na mão ou não, com os mesmos dados. (a luta, o PV que ele devolveu ou tirou de cada um)"""
    S = cena([m('Ana', (k,), trad, mao=10, controla=True), *quem], outros, inicio='perto', **o); a, c = nm(S, 'Ana', 'Cai'); antes and antes(S)
    pv = {x['nome']: x['pv'] for x in S['L']}; j = MG.jogada; MG.jogada = lambda *a_, **q_: dict(j(*a_, **q_), total=999, crit=False, falha=False)
    def vez():
        a.update(mana=99, mana_max=99, x=nm(S, 'Cai')[0]['x'] - 4, g5_n=0); L.semente(sem); MG.lanca(S, a, k, alvo, campo=campo)
        while a.get('canaliza') and not S['fim']: MG.comeco(S, a)
    try:
        if prego: c.update(el_pregos=['i1'], el_olha=['Ana', 99, 'prego', c['pv']])
        if perde: a.update(mana=99, mana_max=99, x=c['x'] - 4); MG.lanca(S, a, k, alvo); MG.perde(S, a, 'a prova')
        vez()
    finally: MG.jogada = j
    return S, {x['nome']: pv.get(x['nome'], 0) - x['pv'] for x in S['L']}
def ev10():
    import estado
    ruim = []; pares = {}; par = lambda k, *a, **o: [lanca_com(k, p, *a, **o) for p in (False, True)]; nov = lambda S: S.get('el') or {}; mu = lambda n: dict(pl(n), pvmax=9000, pv=9000)
    def gordo(S): [x.update(pvmax=9000, pv=9000) for x in S['L'] if x['nome'] != 'Ana']
    for k, t in (('queda-de-estrela', 'arcano'), ('chuva-de-brasa', 'arcano'), ('fome-da-cova', 'pacto'), ('dívida-passada', 'pacto')):
        (S0, d0), (S1, d1) = par(k, [], [g('Cai')], trad=t, antes=gordo); pares[k] = (d0['Cai'], d1['Cai']); ruim += [(k, 'dano', d0['Cai'], d1['Cai'])] if not (d0['Cai'] > 20 and abs(d1['Cai'] - d0['Cai'] / 2) <= 1) else []; ruim += [(k, 'a marca ficou')] if 'meio' in nov(S1) else []
        S2, d2 = lanca_com(k, True, [], [g('Cai')], trad=t, antes=gordo); c = nm(S2, 'Cai')[0]; pv = c['pv']; j = MG.jogada; MG.jogada = lambda *a_, **q_: dict(j(*a_, **q_), total=999, crit=False, falha=False); a = nm(S2, 'Ana')[0]; a.update(mana=99, g5_n=0, estado='pe', divida=0); L.semente(7); MG.lanca(S2, a, k, 'Cai')
        while a.get('canaliza'): MG.comeco(S2, a)
        MG.jogada = j; ruim += [(k, 'o segundo devia sair inteiro', pv - c['pv'], d0['Cai'])] if abs(pv - c['pv'] - d0['Cai']) > .02 * d0['Cai'] + 1 else []
    S, d = lanca_com('queda-de-estrela', True, [], [g('Cai')], antes=gordo, perde=True); ruim += [('o prego do feitiço que se perdeu não estraga o seguinte', d['Cai'], pares['queda-de-estrela'][0])] if abs(d['Cai'] - pares['queda-de-estrela'][0]) > 1 else []
    feridos = lambda S: nm(S, 'Ana')[0].update(pv=5); (S0, d0), (S1, d1) = par('fome-da-cova', [], [g('Cai')], trad='pacto', antes=lambda S: (gordo(S), feridos(S))); r0, r1 = -d0['Ana'], -d1['Ana']; ruim += [('fome-da-cova', 'o que rouba', r0, r1)] if not (r0 > 5 and abs(r1 - r0 / 2) <= 1.5) else []
    par2 = lambda k, le, *a, **o: tuple(le(S) for S, _ in par(k, *a, **o)); caido = lambda S: nm(S, 'Bia')[0].update(estado='caido', pv=0)
    vale = {'círculo-santo': (par2('círculo-santo', lambda S: nm(S, 'Ana')[0]['est']['guardado'], [], [g('Cai')], trad='fé', alvo=None), lambda a, b: a == 7 and b == 3),
            'chamado-de-volta': (par2('chamado-de-volta', lambda S: nm(S, 'Bia')[0]['pv'] / nm(S, 'Bia')[0]['pvmax'], [g('Bia')], [g('Cai')], trad='fé', alvo=None, antes=caido), lambda a, b: a == 1 and .48 <= b <= .5),
            'hora-parada': (par2('hora-parada', lambda S: (sum(bool(x.get('perde_turno')) for x in S['L']), nm(S, 'Ana')[0].get('_hora_extra')), [], [g('Cai'), g('Dom'), g('Edu'), g('Eva')]), lambda a, b: a == (4, 1) and b == (2, 0)),
            'ermo-em-armas': (par2('ermo-em-armas', lambda S: len(S.get('chamados') or ()), [], [g('Cai')], trad='verde', alvo=None, ermo=['lobo', 'javali']), lambda a, b: a == 3 and b == 1),
            'velho-do-ermo': (par2('velho-do-ermo', lambda S: S['L'][-1]['pv'] / S['L'][-1]['pvmax'], [], [g('Cai')], trad='verde', alvo=None, ermo=['lobo', 'javali']), lambda a, b: a == 1 and .48 <= b <= .5),
            'trovoada': (par2('trovoada', lambda S: S['el']['trov'][1] - S['r'] + 1, [], [pl('Cai')], alvo=None), lambda a, b: a == 3 and b == 1), 'hora-surda': (par2('hora-surda', lambda S: S['el']['surda'][-1][2] - S['r'] + 1, [], [m('Cai', ('seta',))], alvo=None), lambda a, b: a == 2 and b == 1),
            'enquanto-eu-rezar': (par2('enquanto-eu-rezar', lambda S: [[nm(S, 'Bia')[0].update(pv=0, estado='pe', x=nm(S, 'Ana')[0]['x']), L._cai(S, nm(S, 'Bia')[0], 9), nm(S, 'Bia')[0]['estado'] == 'pe'][2] for _ in range(2)], [g('Bia')], [g('Cai')], trad='fé', alvo=None), lambda a, b: a == [True, True] and b == [True, False]),
            'volta-para-casa': (par2('volta-para-casa', lambda S: sum(x['estado'] == 'fugiu' for x in S['L']), [g('Bia'), g('Bel'), g('Bol')], [g('Cai')], trad='fé', alvo=None), lambda a, b: a == 4 and b == 2),
            'ferrugem': (par2('ferrugem', lambda S: (nm(S, 'Cai')[0]['el_ferr'], round(G.passa('luta.protecao', 100, S, nm(S, 'Ana')[0], nm(S, 'Cai')[0], nm(S, 'Ana')[0]['arma'], None)), round(G.passa('luta.dano', 100, S, nm(S, 'Cai')[0], nm(S, 'Ana')[0], nm(S, 'Cai')[0]['arma']))), [], [pl('Cai')], trad='verde'), lambda a, b: a == (1, 67, 75) and b == (.5, 83, 88)),
            'voz-de-dentro': (tuple(nm(S, 'Cai')[0]['lado'] + str(nm(S, 'Cai')[0]['atordoado'] >= 9) for p in (False, True) for S, _ in [lanca_com('voz-de-dentro', p, [], [g('Cai'), g('Dom')], trad='pacto', campo=[Z.motivo(dict(nome='Cai'))])]), lambda a, b: a == 'AFalse' and b == 'BTrue')}
    ruim += [(k, *ab) for k, (ab, ok) in vale.items() if not ok(*ab)]; todos = {k for k in T.FEITICOS if T.FEITICOS[k]['grau'] >= 4 and not T.FEITICOS[k].get('base') and MG.TM.FEITICOS.get(k, {}).get('tipo') != 'rito' and (k not in N or 'L' in N[k]['onde'])}; ruim += [('sem prova', sorted(todos - set(pares) - set(vale)))] if todos - set(pares) - set(vale) else []
    diz(f'EV10 o prego que estala: os {len(pares) + len(vale)} feitiços de grau 4 e 5 saem pela metade, também o que se canaliza, e a marca some', not ruim, ruim[:4] or pares)
    # a ferrugem depois da luta: a comum e a incomum perdem metade; a rara e as de cima, um quarto (metade disso, se o prego estalou)
    E, pid = mundo(); p = E['gente'][pid]; out = []
    for t in (1, .5):
        for cat in range(6):
            i = next(k for k, x in E['itens']['itens'].items() if x.get('dono') == pid and x.get('dur')); E['itens']['itens'][i].update(cat=cat, dur=[40, 40], material='placa'); S = dict(L=[], itens={'z': dict(id=i)}, el={}, var=True); f = dict(nome=p['nome'], estado='pe', el_ferr=t, partes={}, arma=dict(item='z'), controla=True, lado='A'); S['L'] = [f]
            out.append((t, cat, -sum(e[4] for e in Z._volta(E, S, f, pid, []) if e[:4] == ['item', i, 'dur', 'soma'])))
    diz('EV10 a ferrugem tira metade da durabilidade da peça comum e da incomum, e um quarto da rara para cima', out == [(1, c, 20 if c < 2 else 10) for c in range(6)] + [(.5, c, 10 if c < 2 else 5) for c in range(6)], out)


# ---------- EV11: o que a mesa diz é o que o jogo faz ----------
def ev11():
    import ato, estado
    d = []; T_ = lambda nome, ok, mais='': d.append((nome, bool(ok), mais)); nov = lambda t, *k, **o: m('Ana', k, t, controla=True, **o); G_ = lambda S, f, v: G.algum('luta.acao', S, f, (Z.ACAO, v, None))
    # a palavra que volta tem teto, e em chefe vale metade
    S = cena([nov('arcano', 'contra-palavra')], [m('Dom', ('seta',))]); a, b = nm(S, 'Ana', 'Dom'); t = []; ch = L._chefe
    for k, chefe in (('seta', 0), ('bola-de-fogo', 0), ('raio', 0), ('trovoada', 0), ('trovoada', 1)):
        L._chefe = lambda f: bool(chefe)
        try: b['pv'] = b['pvmax']; Z._volta_na_boca(S, a, b, k); t.append(round((b['pvmax'] - b['pv']) / b['pvmax'], 2))
        finally: L._chefe = ch
    T_('a palavra cortada volta: 15% por grau, nunca mais de 30%, e metade em chefe', all(y - .015 <= x <= y for x, y in zip(t, (.15, .3, .3, .3, .15))), t)
    S = cena([nov('arcano', 'contra-palavra')], [g('Cai'), m('Dom', ('seta',))]); a, c, e = nm(S, 'Ana', 'Cai', 'Dom'); T_('contra-palavra em quem não tem magia: à toa, e com o nome dele', 'Cai' in Z.atoa(S, a, 'contra-palavra', c) and not Z.atoa(S, a, 'contra-palavra', e), Z.atoa(S, a, 'contra-palavra', c))
    # largar o escudo na trovoada: o metal desce, e ele volta à mão
    esc = lambda n: veste(padrao(n, 50), arma=('espada', C2), armadura=('placa', C2), escudo=C2); S = cena([dict(esc('Bia'), controla=True)], [nov('arcano', 'trovoada'), g('Dom')]); b, = nm(S, 'Bia'); T_('largar escudo: só aparece com a trovoada', Z.VERBOS['escudo'][1](S, b) != '')
    solta(S, 'Ana', 'trovoada'); m0 = Z.metal(S, b); era = b['escudo']; r = L.ordem(S, 'Bia: largar escudo'); G_(S, b, 'escudo'); m1 = Z.metal(S, b); T_('largar escudo: a ordem é aceita, e há um metal a menos', not isinstance(r, str) or not r.startswith('assim'), r); T_('largar escudo: o metal desce', m1 == m0 - 1 and b['escudo'] is None, (m0, m1)); volta(S, 4); T_('largar escudo: a trovoada acaba, e ele volta à mão', b['escudo'] == era)
    S = cena([dict(esc('Bia'), controla=True)], [nov('arcano', 'trovoada'), g('Dom')]); b, = nm(S, 'Bia'); solta(S, 'Ana', 'trovoada'); G_(S, b, 'escudo'); G.algum('luta.acaba', S); T_('largar escudo: a luta que fecha o devolve', b['escudo'] is not None)
    # a ordem que "segue" se escreve como o jogo a aceita
    S = cena([nov('pacto', 'aposta', 'ferida-trocada', 'voz-de-dentro'), g('Bia')], [g('Cai'), g('Dom')]); a, b, c = nm(S, 'Ana', 'Bia', 'Cai'); a['mana'] = a['mana_max'] = 99; b['filetes'].append([9, 3, 'corte', False]); c['filetes'].append([2, 3, 'corte', False]); ruim = []
    for o in ('lancar aposta em Cai erra', 'lancar aposta em Bia acerta', 'lancar ferida-trocada em Bia com Cai', *(f'lancar voz-de-dentro em Cai dizendo {x}' for x in V.MOTIVO)):
        for o_ in (o, o + ' sempre'):
            saiu(L.ordem, S, 'Ana: ' + o_); x = copy.deepcopy(S['ordens'].get('Ana')); w = L._escrita(x) if x else ''; S['ordens'].pop('Ana', None); r = saiu(L.ordem, S, 'Ana: ' + w); y = S['ordens'].pop('Ana', None); ruim += [(o_, w, r[:80])] if not x or not y or (x.get('ac'), x.get('campo'), x.get('alvo')) != (y.get('ac'), y.get('campo'), y.get('alvo')) else []
    S = cena([nov('arcano', 'dobra'), g('Bia')], [g('Cai')], inicio='longe'); saiu(L.ordem, S, 'Ana: lancar dobra casa 2 casa 7'); x = S['ordens'].pop('Ana', None); w = L._escrita(x) if x else ''; saiu(L.ordem, S, 'Ana: ' + w); ruim += [('dobra', w)] if not x or (S['ordens'].get('Ana') or {}).get('campo') != x['campo'] else []
    T_('a ordem que segue, digitada de novo, é a mesma ordem', not ruim, ruim[:3])
    # a palavra no meio do golpe: a ação volta, uma vez por turno, e quem está colado não apanha por ela
    S = cena([nov('verde', 'carrapicho')], [g('Cai')]); a, = nm(S, 'Ana'); S['fila'] = ['Ana', 'Cai']; saiu(L.ordem, S, 'Ana: lancar carrapicho em Cai'); L.passo(S); n = sum(x.startswith('  Ana golpeia') for x in S['log']); T_('a palavra no meio do golpe devolve a ação, sem golpe livre', ha(S, 'arrapicho') and not ha(S, 'golpe livre') and n >= 2 and not a.get('_uni_mais'), (n, S['log'][-6:]))
    f = dict(a, el_palavra=None, turnos_n=5, _uni_mais=0); [Z._lancou(S, f, k, None) for k in V.SOLTAS]; T_('e só a primeira do turno', f['_uni_mais'] == 1, f['_uni_mais'])
    # quem sabe luz a acende depois que alguém sai da sombra; quem salta da sombra fica visto
    S = cena([_so('Ana')], [m('Dom', ('seta', 'luz')), g('Cai')], inicio='longe', tempo=['escuro']); a, e = nm(S, 'Ana', 'Dom'); e.update(_restam=2, mana=20); q0 = Z._rob_luz(S, e, [a]); a['el_viu'] = ['sombra-a-sombra']; q1 = Z._rob_luz(S, e, [a]); T_('luz: só depois de ver alguém sair da sombra', q0 is None and q1 and q1[1] == 'luz', (q0, q1))
    a['x'] = e['x'] - 6; solta(S, 'Ana', 'sombra-a-sombra', 'Dom'); T_('quem sai da sombra foi visto saltar', a.get('el_saltou') is True)
    # a página do feitiço que se viu em outra mão
    k = 'fei-trovoada'; p0, p1, p2 = Z.pagina(k, False), Z.pagina(k, True), Z.pagina(k, False, True); T_('a página do feitiço alheio: o nome e o efeito; o defeito e a resposta em ?, até responder certo ou aprender', p0.count(': ?.') == 2 and p2.count(': ?.') == 1 and ': ?.' not in p1 and N['trovoada']['nome'] in p0 and V.PAGINA, p0[:80])
    E, pid = mundo(2); p = rico(E, pid); p['feiticos'] = ['seta']; poe(E, *Z._abre_pagina(E, pid, k)); t = lambda: E['gente'][pid]['marca']['caderno']['comb/' + k]['t'].count(': ?.'); a0 = t(); ef = Z._abre_pagina(E, pid, k, True); ef and poe(E, *ef); a1 = t(); E['gente'][pid]['feiticos'].append('trovoada'); ef = Z._abre_pagina(E, pid, k); ef and poe(E, *ef); T_('e ela se completa no caderno', (a0, a1, t()) == (2, 1, 0), (a0, a1, t()))
    # o porteiro não tem nome na mesa de quem não o achou; a obra que não se fez diz por quê
    P0 = X._porteiro; t0 = X._porta_ver(E, pid); lid = E['gente'][pid]['lugar']
    try: X._porteiro = lambda E: dict(lid=lid); t1 = X._porta_ver(E, pid)
    finally: X._porteiro = P0
    T_('sem porteiro achado, a mesa da porta não fala dele', X._porteiro(E) is None and 'porteiro' not in t0.lower() and 'porteiro' in t1.lower(), t0[-120:])
    for _ in range(4): poe(E, ['item', 'nasce', Z.peca('estaca', pid)])
    i = f"i{E['itens']['seq']:04d}"; r0 = ato.passa
    poe(E, ['item', 'nasce', Z.peca('vaso-de-resto', pid)]); iv = f"i{E['itens']['seq']:04d}"; poe(E, Z._poe_pc(E, iv, resto={'fogo': 1}), ['pessoa', pid, 'marca.resto', 'poe', {'gelo': 1}]); r1 = Z.comando(E, pid, ['resto', 'ferro'], {'com': iv}); a1 = iv in E['itens']['itens'] and Z.resto(E['gente'][pid]) == {'gelo': 1}; r2 = Z.comando(E, pid, ['resto', 'ferro', 'vai'], {'com': iv})
    T_('o vaso que vai rachar pergunta antes, e só o `vai` o perde', r1.startswith('PERGUNTA') and a1 and 'racha' in r2 and iv not in E['itens']['itens'] and not torto(E), (r1, r2))
    try: ato.passa = lambda *a_, **k_: (0, 'a noite caiu'); r = saiu(Z.comando, E, pid, ['peca', i, 'crava'], {})
    finally: ato.passa = r0
    T_('a obra interrompida diz que nada se fez, e nada muda', r.startswith('Nada feito: a noite caiu') and not Z._pc(E, i).get('posta') and not torto(E), r[:80])
    # a Mana escrita no quadro denuncia o feitiço de quem não tem foco na mão: a contra-palavra e a espreita já valem na abertura; quem não tem Mana não
    luta_ = lambda n: dict(veste(padrao(n, 50, feiticos=['seta', 'cura'], tradicao='arcano', maestria={'espada': 4, 'arcano': 6}), arma=('espada', C2))); S = cena([nov('arcano', 'contra-palavra', 'seta')], [g('Cai'), luta_('Dom')], inicio='perto'); a, c, e = nm(S, 'Ana', 'Cai', 'Dom'); ops = [o['ordem'] for o in Z._opcoes(S, a)]
    T_('quem tem Mana à vista, sem foco: contra-palavra aceita, e a espreita na tela; no de ferro, não', e['mana_max'] and not e.get('foco') and not Z.atoa(S, a, 'contra-palavra', e) and 'espreitar Dom e depois lancar seta sempre' in ops and not any('Cai' in x for x in ops) and Z.atoa(S, a, 'contra-palavra', c), ops)
    # a palavra solta não perde o turno: a linha da mesa traz a cauda, a ordem de duas partes vale, e a de antes volta
    S = cena([nov('arcano', 'hora-emprestada', 'seta', linha='trás'), g('Bia')], [g('Cai')], inicio='perto'); a, = nm(S, 'Ana'); S['ordens'].pop('Ana', None); ca = Z.cauda(S, a, 'hora-emprestada'); L.ordem(S, 'Ana: lancar hora-emprestada em Bia' + ca); S['ordens']['Ana']['antes'] and (o := S['ordens']['Ana'])
    T_('a palavra solta sem ordem embaixo: a mesa escreve ` e depois lancar seta sempre`, e a luta o guarda', ca == ' e depois lancar seta sempre' and o['feitico'] == 'hora-emprestada' and o['antes']['feitico'] == 'seta' and o['antes']['sempre'], (ca, o)); T_('com ordem que fica, a linha não leva cauda', Z.cauda(S, a, 'hora-emprestada') == '')
    b_ = dict(nm(S, 'Bia')[0], el_hora=S['r']); T_('a hora emprestada dobra o golpe corpo a corpo, e não a flecha', Z._pilha(S, b_, None, dict(distancia=None)) == V.HORA and Z._pilha(S, b_, None, dict(distancia=8)) == 0)
    a['mana'] = 30; S['fila'] = ['Ana']; nm(S, 'Bia')[0]['x'] = nm(S, 'Cai')[0]['x'] - 1; L.passo(S); T_('e o turno se usa inteiro: a palavra e as setas', (S.get('conta') or {}).get('hora-emprestada_lances') == 1 and (S.get('conta') or {}).get('seta_lances', 0) >= 1, S.get('conta'))
    S2 = cena([nov('arcano', 'seta')], [g('Cai')], inicio='perto'); T_('uma linha com duas ordens, a que não existe se recusa', isinstance(saiu(L.ordem, S2, 'Ana: lancar seta em Cai e depois voar'), str))
    # o raio repetido, e quem não larga o malho por medo dele
    S = cena([nov('arcano', 'trovoada'), couro('Bia')], [_pesado('Cai', 50, C2)], inicio='longe'); c, = nm(S, 'Cai'); solta(S, 'Ana', 'trovoada'); T_('sem outra arma, quem não tem ordem não finca o malho por um raio', Z._resposta(S, c, [], S['el']) is None); c['pv'] = int(c['pvmax'] * .1); T_('à beira da morte, finca', (Z._resposta(S, c, [], S['el']) or [0, 0])[1] == 'fincar'); c['pv'] = c['pvmax']
    v = []; md_ = MG._dano; MG._dano = lambda S_, f_, e_, dado, *a_, **k_: 40 if dado != V.TROVOADA['depois'] else 10
    try:
        for quem in ('Cai', 'Cai', 'Bia'):
            if quem == 'Bia': c['partes'] = {}; c['sem_arma'] = True      # Cai largou o ferro: o raio procura outro corpo, e nem por isso volta a ser o grande
            e_, = nm(S, quem); p0 = e_['pv']; e_['atordoado'] = 0; Z._raio(S, S['el']['trov']); v.append((p0 - e_['pv'], e_['atordoado']))
    finally: MG._dano = md_
    T_('o segundo raio e o terceiro, no mesmo corpo ou em outro: o dado menor, e não tiram ação', v[0][1] == 1 and v[1][1] == v[2][1] == 0 and v[0][0] > 3 * v[1][0] > 0 and v[2][0] > 0 and v[0][0] > 3 * v[2][0], v)
    v = []
    for B in ([pl('Cai')], [pl('Cai'), pl('Dom'), pl('Edu')]): S = cena([nov('arcano', 'trovoada')], B, inicio='longe'); [x.update(x=8) for x in S['L'] if x['lado'] == 'B']; solta(S, 'Ana', 'trovoada'); Z._raio(S, S['el']['trov']); v.append(sum(x['pv'] < x['pvmax'] for x in S['L']))
    T_('o raio da trovoada cai em um só, e não salta de placa em placa: um de ferro ou três, o dano é um', v == [1, 1], v)
    # a sombra custa caro, e a raiz pega quem já está nela
    S = cena([sombrio('Ana', ('sombra-a-sombra',))], [m('Dom', ('seta',)), g('Cai')], inicio='longe', tempo=['escuro']); a, e, c = nm(S, 'Ana', 'Dom', 'Cai'); a['x'], e['x'], c['x'] = 0, 4, 4; solta(S, 'Ana', 'sombra-a-sombra', 'Dom'); T_('quem sai da sombra sai aberto, e o que está ao pé do alvo o golpeia', a['aberto'] >= S['r'] and ha(S, 'viu a sombra abrir'), S['log'][-3:])
    S = cena([nov('verde', 'raiz-mestra')], [g('Cai')], inicio='longe'); c, = nm(S, 'Cai'); solta(S, 'Ana', 'raiz-mestra', casa=c['x']); T_('a raiz prende o inimigo que já pisa ali', L._nao_anda(S, c))
    import tabelas_leitura as TLE; tl = {k: getattr(TLE, k) for k in ('TURNOS', 'ENSAIOS', 'PISO', 'PISO_PENEIRA', 'PENEIRA')}; [setattr(TLE, k, 6 if k == 'TURNOS' else 1) for k in tl]      # a leitura da tela ensaia a luta: daqui em diante só se quer a tela
    # o que serve, mas agora custa mais do que rende, sai com o aviso na linha; na boa hora, sem ele
    for k, t_, ruim_, boa in (('ferrugem', 'verde', [pl('Cai')], [pl('Cai'), pl('Dom'), pl('Edu')]), ('parede-de-terra', 'verde', [g('Cai')], [arqueira('Cai', 50, C2), arqueira('Dom', 50, C2)]), ('dobra', 'arcano', [g('Cai')], [g('Cai'), arqueira('Dom', 50, C2)]), ('sino-de-guerra', 'fé', [pl('Cai')], [pl('Cai'), pl('Dom')]), ('aposta', 'pacto', [g('Cai')], [_g('Cai', None, 50, 0, 0)]), ('enquanto-eu-rezar', 'fé', [g('Cai')], [g('Cai')]),
                              ('hora-surda', 'arcano', [m('Dom', ('seta',))], [m(x, ('seta', 'escudo')) for x in ('Dom', 'Eva', 'Edu')]), ('rédea-do-vento', 'arcano', [g('Cai')], [arqueira('Cai', 50, C2), arqueira('Dom', 50, C2)]), ('mão-de-chumbo', 'arcano', [g('Cai')], [g('Cai')]), ('sopro-do-cogumelo', 'verde', [g('Cai'), g('Dom')], [g('Cai'), g('Dom')]), ('carrapicho', 'verde', [arqueira('Cai', 50, C2)], [_g('Cai', None, 50, 0, 0)])):
        u = []
        for B, ini_ in ((ruim_, 'colado' if k == 'sino-de-guerra' else 'perto'), (boa, {'ferrugem': 'perto', 'enquanto-eu-rezar': 'perto', 'sino-de-guerra': 'colado', 'aposta': 'colado', 'mão-de-chumbo': 'colado'}.get(k, 'longe'))): S = cena([m('Ana', (k,), t_, controla=True, linha='trás'), arqueira('Bia', 50, C2) if B is boa and k == 'sopro-do-cogumelo' else _pesado('Bia', 50, C2) if B is boa and k == 'mão-de-chumbo' else arqueira('Bia', 50, C2) if k == 'mão-de-chumbo' else couro('Bia')], B, inicio=ini_); B is boa and k == 'enquanto-eu-rezar' and nm(S, 'Bia')[0].update(pv=30); [x.update(x=nm(S, 'Ana')[0]['x'] + 5) for x in S['L'] if x['lado'] == 'B' and B is boa and k in ('sopro-do-cogumelo', 'carrapicho')]; [x.update(el_saltou=True) for x in S['L'] if x['lado'] == 'B' and B is boa and k == 'carrapicho']; u.append(next((x for x in L.situacao(S).split('\n') if f'lancar {k}' in x), ''))
        T_(f'{k}: a linha avisa quando o momento é ruim', 'agora não paga: ' + V.RESSALVA[k] in u[0] and u[1] and 'não paga' not in u[1], u)
    # a palavra que ninguém do lado de cá sabe não tem nome em linha nenhuma, até sair
    for k, t_, alvo in (('voz-de-dentro', 'pacto', 'Ana'), ('enquanto-eu-rezar', 'fé', None), ('volta-para-casa', 'fé', None)):
        for sabe in (False, True):
            S = cena([m('Ana', ('seta', 'escudo', *((k,) if sabe else ())), controla=True), g('Bia')], [m('Dom', (k, 'mau-olhado' if t_ == 'pacto' else 'cura'), t_), g('Cai')], inicio='longe'); a, e = nm(S, 'Ana', 'Dom'); e['mana'] = 99; nome_ = MG.nome(k); ja = []
            e['x'] = a['x'] + 3 if alvo else e['x']; MG.lanca(S, e, k, alvo, None, campo=['fome']); ja += S['log'] + S['paradas'] + [MG.linha(S, e), q(L.situacao, S) if L.situacao(S) is None else L.situacao(S)] + [str(o) for o in Z._opcoes(S, a)]; tem = any(nome_ in str(x) or k in str(x) for x in ja if not str(x).startswith("{'k': 'el_voz'")); em = sum('uma palavra que você não conhece' in str(x) for x in ja)
            T_(f'{k}, com {"quem a saiba" if sabe else "ninguém que a saiba"} do lado de cá', tem == sabe and (em >= 4) == (not sabe), (tem, em, [x for x in ja if nome_ in str(x)][:2]))
            if not sabe:
                n0 = len(S['log']); S2 = copy.deepcopy(S); MG.perde(S2, nm(S2, 'Dom')[0], 'o golpe'); MG.comeco(S, e); T_(f'{k}: a palavra perdida segue sem nome, e a que saiu passa a tê-lo', 'uma palavra que você não conhece' in S2['log'][-1] and 'solta uma palavra que você não conhece' in S['log'][n0] and Z._fala_luta(S, k) and Z.na_boca(S, e, k) is None, (S2['log'][-1], S['log'][n0:n0 + 2]))
    # a palavra que não achou ninguém, ou não fez nada, sai sem nome e deixa a página fechada
    for k, t_, alvo, fim_ in (('voz-de-dentro', 'pacto', 'Ana', 'mas não há em quem'), ('enquanto-eu-rezar', 'fé', None, 'e nada acontece')):
        S = cena([nov('arcano', 'seta')], [m('Dom', (k, 'cura'), t_)], inicio='longe'); e, = nm(S, 'Dom'); e['mana'] = 99; e['x'] = 20; n0 = len(S['log']); Z.solta(S, e, k, alvo, None, ['fome'] if alvo else None); x = ' '.join(S['log'][n0:]); T_(f'{k}: sem efeito, sai sem nome', 'uma palavra que você não conhece' in x and fim_ in x and MG.nome(k) not in x and k not in x and 'rezar' not in x and not Z._fala_luta(S, k), x)
    # a voz: já na parada de abertura o rosto se lê, e a chance se vê
    L.semente(3); S = L.nova([nov('pacto', 'voz-de-dentro', 'mau-olhado')], [g('Cai'), g('Dom')], quieto=False, var=True, inicio='perto'); a, c = nm(S, 'Ana', 'Cai'); a['percep_b'] = 99; S['el'].pop('leu', None) if S.get('el') else None; Z._le_rostos(S); x = Z.ressalva(S, a, 'voz-de-dentro'); T_('voz de dentro: antes da primeira rodada, o rosto dele na linha e a chance na tela', c.get('el_sin') and V.MOTIVO[Z.motivo(c)][1] in Z._linha(S, c) and re.search(r'\d+% de Cai ceder', x) and 'às cegas' not in x, (x, Z._linha(S, c)))
    # o que já se fez não se oferece de novo
    S = cena([nov('verde', 'ferrugem', 'espinho')], [pl('Cai'), pl('Dom')]); a, c = nm(S, 'Ana', 'Cai'); era = Z.em_quem(S, a, 'ferrugem', None); solta(S, 'Ana', 'ferrugem', 'Cai'); T_('com tudo já podre, a mesa não oferece a ferrugem de novo, e a ordem diz por quê', era and Z.em_quem(S, a, 'ferrugem', None) is None and 'já apodrec' in Z.atoa(S, a, 'ferrugem', c) and Z._r_ferrugem(S, a, [c]) is None, Z.atoa(S, a, 'ferrugem', c))
    S = cena([nov('fé', 'sino-de-guerra', 'cura')], [pl('Cai')]); a, = nm(S, 'Ana'); era = Z.em_quem(S, a, 'sino-de-guerra', None); solta(S, 'Ana', 'sino-de-guerra'); T_('nem o sino, enquanto tudo ali está trincado', era and Z.em_quem(S, a, 'sino-de-guerra', None) is None)
    S = cena([nov('arcano', 'hora-surda', 'dobra', 'contra-palavra')], [g('Cai'), m('Dom', ('seta',))], inicio='longe'); a, e = nm(S, 'Ana', 'Dom'); T_('a hora surda se oferece contra quem mostra Mana', Z.em_quem(S, a, 'hora-surda', None)); solta(S, 'Ana', 'contra-palavra', 'Dom'); T_('nem a contra-palavra, com ela já na língua', Z.em_quem(S, a, 'contra-palavra', None) is None); solta(S, 'Ana', 'dobra', campo=[2, 8]); T_('nem a dobra, com uma já aberta', Z.em_quem(S, a, 'dobra', None) is None and 'a mesma' in Z.atoa(S, a, 'dobra', None, [8, 2])); e['estado'] = 'morto'; T_('nem a hora surda, sem magia nenhuma à vista', Z.em_quem(S, a, 'hora-surda', None) is None)
    # o alvo que caiu antes da vez: a ordem de baixo assume no mesmo turno
    for o_ in ('lancar prender em Cai', 'lancar carrapicho em Cai', 'espreitar Cai', 'prego em Cai'):
        S = cena([m('Ana', ('seta', 'prender', 'carrapicho'), controla=True, linha='trás')], [m('Cai', ('seta',)), g('Dom')], inicio='longe'); a, c, e = nm(S, 'Ana', 'Cai', 'Dom'); a['x'], c['x'], e['x'] = 0, 5, 6; a['mana'] = 30; a['el_pregos'] = ['i1']; L.leva(S, [f'Ana: {o_} e depois lancar seta sempre']); c.update(estado='morto', pv=0); S['fila'] = ['Ana']; L.passo(S)
        T_(f'`{o_}`, e ele caiu antes: no mesmo turno saem as setas de baixo, e ninguém anda para cima do inimigo', a['x'] == 0 and (S.get('conta') or {}).get('seta_lances', 0) == 2, (a['x'], S.get('conta'), S['log'][-3:]))
    # o que gasta uma ação só leva a cauda, na linha da mesa, e a ordem se aceita como está escrita
    S = cena([nov('arcano', 'seta', 'escudo', linha='trás'), dict(g('Bia'), controla=True, feiticos=['seta', 'escudo'], tradicao='arcano', maestria={'espada': 6, 'arcano': 4}), m('Eli', ('cura', 'guarda'), 'fé', controla=True)], [m('Dom', ('seta', 'bola-de-fogo'))], inicio='perto'); xs = nm(S, 'Ana', 'Bia', 'Eli'); xs[0]['el_pregos'] = ['i1']; caudas = {}
    for f in xs:
        f['mana'] = 20; S['ordens'].pop(f['nome'], None); caudas[f['nome']] = [o['ordem'] for o in Z._opcoes(S, f) if o['k'] in ('el_olha', 'el_prego') and o['ordem']]; [L.leva(S, [f"{f['nome']}: {o}"]) or S['ordens'].pop(f['nome'], None) for o in caudas[f['nome']]]
    T_('a espreita e o prego de quem não tem ordem que fique trazem a cauda: o mago lança, o do ferro ataca, quem só cura segura', len(caudas['Ana']) == 2 and all(x.endswith(' e depois lancar seta sempre') for x in caudas['Ana']) and caudas['Bia'] and all(x.endswith(' e depois atacar') for x in caudas['Bia']) and caudas['Eli'] and all(x.endswith(' e depois segurar') for x in caudas['Eli']), caudas)
    [setattr(TLE, k, v_) for k, v_ in tl.items()]
    ruim = [x for x in d if not x[1]]; diz(f'EV11 {len(d)} provas do que a mesa diz e do que o jogo faz', not ruim, ruim or '')


# ---------- EV12 ----------
def ev12():
    """nenhum módulo da área chama nome que não existe"""
    import builtins, dis, importlib, types
    def nomes(c): return {i.argval for i in dis.get_instructions(c) if i.opname in ('LOAD_GLOBAL', 'LOAD_NAME')}.union(*(nomes(x) for x in c.co_consts if isinstance(x, types.CodeType)))
    ruim = []
    for n in ('elementos', 'elementos_var', 'tabelas_elementos', 'tabelas_elementos_var', 'provas_elementos_grade'):
        M_ = importlib.import_module(n); falta = nomes(compile(open(M_.__file__).read().split("\nif __name__ == '__main__':\n")[0], n, 'exec')) - set(vars(M_)) - set(dir(builtins)); sobra = nomes(compile('x_nao_existe', n, 'exec')) - set(vars(M_)); ruim += [(n, falta)] if falta or not sobra else []
        for f_ in [x for x in vars(M_).values() if isinstance(x, types.FunctionType) and x.__module__ == n]:      # e o que se pede a outro módulo do jogo, na mesma linha do pedido
            for mod, nm_ in re.findall(r"__import__\('(\w+)'\)\.(\w+)", __import__('inspect').getsource(f_)): hasattr(importlib.import_module(mod), nm_) or ruim.append((n, f_.__name__, mod, nm_))
    diz('EV12 nenhum módulo da área chama nome que não existe', not ruim, ruim or '')


# ---------- EV3 ----------
def roda(a, b, n, liga, s=11, forca_=False, **o):
    """n lutas, cada uma com o seu dado; só os lados em `liga` cortam. Com `forca_`, quem está em `liga` gasta a última ação de cada turno a espreitar o outro que cura. ([pontos de A], rodadas, % das lutas em que se cortou, cortes tentados, dos cortes os que deram)"""
    r0 = Z._rob_corte; v = []; rs = lu = c = d = 0
    def olha(S, f, ini):
        x = next((x for x in ini if x.get('feiticos') and Z._ve(S, f, x) and L.dist(f, x) <= V.CORTE['casas']), None); return (Z.ACAO, 'olha', x['nome']) if x and f.get('_restam', 0) <= 1 and not Z._olhando(S, f) else None
    Z._rob_corte = lambda S, f, ini: (olha if forca_ else r0)(S, f, ini) if f['lado'] in liga else None
    try:
        for i in range(n):
            L.semente(s * 100000 + i); S = L.nova(a(), b(), quieto=True, var=True, inicio='perto', **o); L.corre(S); v.append(1 if S['fim'] == 'A' else 0 if S['fim'] == 'B' else .5); rs += S['r']; k = S.get('conta') or {}; lu += k.get('el_cortes', 0) > 0; c += k.get('el_cortes', 0); d += k.get('el_cortou', 0)
    finally: Z._rob_corte = r0
    return v, rs / n, 100 * lu / n, c, d / c if c else 0
def dif(v0, v1):
    """(a diferença em pontos, a folga: duas vezes o erro dela) entre as mesmas lutas de dois jeitos"""
    d = [100 * (y - x) for x, y in zip(v0, v1)]; mu = sum(d) / len(d); return mu, 2 * (sum((x - mu) ** 2 for x in d)) ** .5 / len(d)
def ev3(n=400, folga=1):
    S = cena([m('Ana', ('bola-de-fogo',))], [m('Dom', ('bola-de-fogo', 'cura'))], inicio='perto'); a, b = nm(S, 'Ana', 'Dom'); ch = Z.chance_corte(S, a, b, 'bola-de-fogo'); L.semente(5); r = 0
    for _ in range(600): a['mana'] = 99; b['el_tent'] = 0; r += Z._corta(S, a, b, 'bola-de-fogo')
    diz('EV3 a chance que a tela diz é a do dado', abs(r / 600 - ch) < .06, (round(ch, 2), round(r / 600, 2)))
    ks = ('seta', 'raio', 'trovoada'); S4 = cena([m('Ana', ks, mao=4)], [m('Dom', ks, mao=4)], inicio='perto'); a4, b4 = nm(S4, 'Ana', 'Dom'); g1, g3, g4 = (Z.chance_corte(S4, a4, b4, k) for k in ks)
    diz('EV3 mão 4 contra mão 4, sabendo o feitiço: grau 1 de 70 a 81%, grau 3 de 44 a 58%, grau 4 abaixo disso', [T.FEITICOS[k]['grau'] for k in ks] == [1, 3, 4] and .7 <= g1 <= .81 and .44 <= g3 <= .58 and .35 <= g4 < g3, (round(g1, 3), round(g3, 3), round(g4, 3)))
    b['el_tent'] = 0; diz('EV3 tentar de novo é mais difícil; sem conhecer a palavra não se corta', (setattr if 0 else b.__setitem__)('el_tent', 1) or Z.chance_corte(S, a, b, 'bola-de-fogo') < ch and Z.conta_corte(S, a, b, 'cura') is None)
    s = ('seta', 'escudo', 'lança-de-fogo', 'bola-de-fogo'); A, B = lambda: [m('Ana', s, mao=6)], lambda: [m('Dom', s, mao=6)]; v0, r0, _, _, _ = roda(A, B, n, ''); v1, r1, u1, c1, d1 = roda(A, B, n, 'A'); mu, e = dif(v0, v1)
    diz(f"EV3 mago contra mago: o corte vale até 5 pontos ({'e a folga medida, que vai até 6; sem folga, no `fundo`' if folga else 'sem folga'}), sem alongar", abs(mu) <= 5 + folga * e and e <= 6 and abs(r1 - r0) <= 2 and u1 >= 5 and c1 >= 20, dict(pontos=round(mu, 1), folga=round(e, 1), lutas=n, tentou=round(u1), cortes=c1, certo=round(d1, 2)))
    c = ('cura', 'juízo'); cl = lambda x: m(x, c, 'fé', mao=6, linha='trás'); A, B = lambda: [cl('Ana'), g('Bia')], lambda: [cl('Edu'), g('Cai')]; q_ = n // 4; v0, r0, _, _, _ = roda(A, B, q_, ''); v1, r1, u1, c1, d1 = roda(A, B, q_, 'AB', forca_=True)
    diz('EV3 dois que curam, um de olho no outro toda rodada: corta-se em 3 de cada 10 lutas ou mais, e nenhuma alonga mais de 2 rodadas', r1 - r0 <= 2 and u1 >= 30 and c1 >= q_ // 3, dict(sem=round(r0, 1), com=round(r1, 1), lutas=q_, cortou=round(u1), cortes=c1, certo=round(d1, 2)))
    pr = []
    for k in (0, 1):
        v = []
        for i in range(n // 2):
            L.semente(1300000 + i); S = L.nova([g('Ana')], [m('Dom', s, mao=6)], quieto=True, var=True, inicio='perto'); k and S['L'][0].update(el_pregos=['i1']); L.corre(S); v.append(1 if S['fim'] == 'A' else 0 if S['fim'] == 'B' else .5)
        pr.append(v)
    mu, e = dif(*pr); diz(f"EV3 o prego cego na mão de quem não tem magia: até 5 pontos ({'e a folga medida, até 8; sem folga, no `fundo`' if folga else 'sem folga'})", abs(mu) <= 5 + folga * e and e <= 8, (round(mu, 1), round(e, 1)))


# ---------- EV4 ----------
FORTES = (*PERIGOSOS, 'trovoada', 'ferrugem', 'sombra-a-sombra', 'parede-de-terra', *SEGUNDAS)      # os que já passaram do teto, ou chegaram perto dele
def fortes(n=150, dados=(11, 23, 5), folga=0):
    """cada forte, nas cenas dele, com `dados` dados e n lutas em cada um: a média até +20 (mais `folga` erros), e não abaixo de zero mais do que o erro. [o que passou da conta]"""
    ruim = []
    for k in FORTES:
        r = [forca(k, n, s) for s in dados]; mu = sum(b - a for a, b, _, _ in r) / len(r); e = (sum(x[3] ** 2 for x in r)) ** .5 / len(r); usado = sum(x[2] for x in r) / len(r); bom = mu <= 20 + folga * e and mu >= -e * max(1, folga) and (usado > 0 or '/' in k);      # na segunda cena ele pode calar, e é o que se quer quando não paga
        ruim += [] if bom else [(k, round(mu, 1), round(e, 1), round(usado))]
        MEDIU[k] = round(mu, 1); n >= 100 and print(f"{'ok' if bom else 'FORA':5}{k:60} {mu:+5.1f} (erro {e:.1f})  {[round(b - a, 1) for a, b, _, _ in r]}  usado em {usado:.0f}%", flush=True)
    return ruim
MEDIU = {}
GUARDA = os.path.join(RAIZ, 'projeto', 'etapa_variedade', 'regras', '07_grade_SO_O_MESTRE.txt')      # a saída da grade inteira, guardada
def _propria(x): k, mao, fu = x; f = k.partition('/')[0]; return GR.funil(_cena(k), f, (mao,), PREPARA.get(f), funil=fu, s=41)
def proprias(fu, maos=GR.MAOS, partes=1, diz_=print):
    """a cena em que cada um brilha, e as segundas, nas três mãos, pelo mesmo funil da grade"""
    tr = [(k, m_, fu) for k in (*CENAS, *SEGUNDAS) for m_ in maos]; tudo = []
    if partes > 1:
        import multiprocessing as mp
        with mp.get_context('fork').Pool(partes) as p: [GR._anota(r, tudo, diz_) for r in p.imap_unordered(_propria, tr)]
    else: [GR._anota(_propria(x), tudo, diz_) for x in tr]
    return tudo


def fundo(n=150, partes=1):
    """a força sem folga, e a grade inteira (mais de uma hora de conta: em segundo plano, com partes=N, e sempre que um número destes mudar). A saída da grade fica em GUARDA"""
    r = fortes(n); diz(f'FUNDO os fortes nas {len(FORTES)} cenas, {3 * n} lutas em cada uma, três dados: a média até +20, sem folga, e nenhum abaixo de zero mais do que o erro', not r, r)
    with open(GUARDA + '.novo', 'w') as fo:
        def d_(*a, **k): print(*a, **k); print(*a, **{**k, 'file': fo})
        d_('SÓ O MESTRE. A grade inteira da força dos feitiços novos (escrita por `provas_elementos_var.py fundo`). Só as linhas que chegaram a 400 lutas; no fim, o resumo de tudo.\n\nAS CENAS DELES'); own = proprias(((100, 10), (400, None)), partes=partes, diz_=d_); d_('\nA GRADE'); tudo = GR.grade(partes=partes, diz=d_, diario=GUARDA + '.diario'); d_('\nO RESUMO DA GRADE'); GR.resumo(tudo, d_); d_('\nO RESUMO DAS CENAS DELES'); GR.resumo(own, d_)
        ruim = [x for x in own + tudo if x[7]]; d_(f'\n{len(own + tudo)} medidas, {sum(x[6] for x in own + tudo)} lutas, {len(ruim)} acima do teto')
    os.replace(GUARDA + '.novo', GUARDA); os.remove(GUARDA + '.diario'); diz(f'FUNDO a grade inteira e as cenas deles, nas três mãos: até +20 em toda cena, dentro de dois erros, com 400 lutas onde houve suspeita', not ruim, ruim)
    ev3(16 * n, 0)      # o corte e o prego cego, com seis vezes mais lutas e sem folga
    ev14(tudo=True, dado=1); ev15(tudo=True); ev8(64, 5); ev9(260, 7)      # e os comandos de verdade, o dobro e com outro dado


CURTA = ((5, 26), (30, 28), (90, 26), (200, None))      # o funil da prova comum: só o que sobe muito vai adiante, e só 200 lutas condenam
def ev4():
    """a força, num relance: as cenas deles nas três mãos, e um punhado de células da grade para cada feitiço, as mais altas e as mais baixas que a grade inteira achou"""
    ruim = []; own = []; tudo = []; nada = lambda *a, **k: None
    for k in CENAS:
        r = GR.funil(_cena(k), k, GR.MAOS, PREPARA.get(k), funil=CURTA, s=41); own += r; u = {x[2]: x[5] for x in r}
        ruim += [(k, u)] if not any(u.values()) or not u['oferta'] else []
    diz(f'EV4 os {len(CENAS)} da luta saem na cena deles: na mão de quem não tem ordem, por ordem escrita ou por quem lança o que a tela oferece', not ruim and set(CENAS) == set(Z.ROB) - {'volta-para-casa'}, ruim[:4])
    for ks in ([k for k in GR.QUEM if k not in GR.MARCOS], *([k] for k in GR.QUEM if k in GR.MARCOS)):      # os que só têm a célula de sempre vão juntos: os da mesma tradição dividem as lutas sem o feitiço
        nomes = {c[0]: i for i, c in enumerate(GR.cenas(ks[0]))}; tudo += GR.grade(ks, fu=CURTA, espelho=False, celas=[nomes[x] for x in GR.MARCOS.get(ks[0], GR.MARCOS['*'])], diz=nada)
    r = [x for x in own + tudo if x[7]]; diz(f'EV4 o teto de +20 nas três mãos, num relance: as cenas deles e {len(tudo)} medidas da grade (200 lutas em cada suspeita; a grade inteira é o `fundo`)', not r, r or dict(lutas=sum(x[6] for x in own + tudo), foram_ao_fundo=sum(x[6] >= 200 for x in own + tudo)))


# ---------- EV5 ----------
def alguem(r, n):
    t = r.choice(('arcano', 'fé', 'verde', 'pacto')); x = r.random(); base = dict(arcano=('seta', 'escudo', 'lança-de-fogo', 'bola-de-fogo'), fé=('cura', 'juízo', 'guarda'), verde=('espinho', 'raízes'), pacto=('mau-olhado', 'sangria'))[t]
    if x < .62: ks = [k for k in N if N[k]['trad'] == t and 'L' in N[k]['onde']]; return m(n, r.sample(base, 2) + r.sample(ks, min(4, len(ks))), t, linha=r.choice(('frente', 'trás')))
    if x < .7: return sombrio(n, ('sombra-a-sombra', 'aposta'))
    return arqueira(n, 50, C2) if x < .78 else pl(n) if x < .86 else bichos.bicho(r.choice(('esqueleto', 'lobo', 'ogro', 'grifo', 'espectro')), nome=n) if x < .95 else g(n)
def ev5(n=240):
    ruim = []; usa = {}; el = 0; fora = []; vi = [0, 0]; c0 = X._conta; reg = G._REG['luta.feitico']; i0 = next(i for i, x in enumerate(reg) if x[1] is c0)
    def conta(dano, S, a, e, k, el_):      # dentro do ponto, no lugar da conta do elemento: o que ela recebe, sem o que a combinação e a fera já puseram, e o que devolve
        A, B = S.get('_cx') or (1, 1); r = c0(dano, S, a, e, k, el_); vi[0] += 1
        if dano > 0 and B > 0 and r > 0: q = r / dano * A * B; vi[1] += abs(q - 1) > .01; fora.extend([(k, round(q, 2))] if not .5 - 1e-6 <= q <= 1.5 + 1e-6 else [])
        return r
    reg[i0] = (*reg[i0][:1], conta, *reg[i0][2:])
    for s in range(n):
        r = random.Random(s); A = [alguem(r, x) for x in ('Ana', 'Bia', 'Bel')[:r.randint(1, 3)]]; B = [alguem(r, x) for x in ('Cai', 'Dom', 'Edu')[:r.randint(1, 3)]]
        try:
            S = L.nova(A, B, quieto=False, var=True, inicio=r.choice(('colado', 'perto', 'longe')), tempo=r.choice(([], ['escuro'], ['chuva'], ['escuro', 'chuva'])), lugar=r.choice(({}, {'largura': 1}, {'cobertura': 'B'}))); L.semente(s); L.corre(S); json.loads(json.dumps(S))
        except (Exception, SystemExit): ruim.append((s, traceback.format_exc()[-300:])); continue
        ruim += [(s, x[:120]) for x in S['log'] if "{'" in x or 'None' in x or "['" in x][:1]; el = max(el, len(json.dumps(S.get('el') or {})))
        for k in S.get('conta') or {}:
            if k.endswith('_lances') and k[:-7] in N: usa[k[:-7]] = usa.get(k[:-7], 0) + 1
    reg[i0] = (*reg[i0][:1], c0, *reg[i0][2:])
    diz(f'EV5 {n} lutas sorteadas: nenhuma exceção, tudo em JSON, nenhuma tela torta', not ruim, ruim[:2] or ''); diz('EV5 o que se grava vai até 1 KB', el <= 1024, el); diz('EV5 a conta do elemento, medida em cada feitiço que fere, fica entre 0,5 e 1,5 vez', not fora and vi[0] > 200 and vi[1] > 20, fora[:3] or dict(feriram=vi[0], a_conta_mexeu=vi[1])); diz(f'EV5 quem não tem ordem usa os novos (18 ou mais em {n} lutas; a chama-mão só serve a quem perdeu a arma, e a hora-surda, a quem está cercado de Mana)', len(usa) >= 18, dict(quantos=len(usa), nunca=[k for k in N if 'L' in N[k]['onde'] and k not in usa]))


# ---------- o mundo de prova ----------
_E0 = {}
def mundo(s=2, entra=True, cria_=True):
    import estado, gera, cria, peso, etapa_variedade as ET
    if (s, cria_) not in _E0:
        E = q(gera.mundo, s)[0]
        if cria_: q(cria.nasce, E, 'humano', 2, 'fio', 'Prova'); q(peso.entrada, E)
        _E0[s, cria_] = E
    E = pickle.loads(pickle.dumps(_E0[s, cria_]))
    if entra: q(ET.entra, E, frentes=('elementos',))
    estado.da_etapa_registra(E); return E, estado.eu(E)
def poe(E, *ef): import estado; q(estado.aplica, E, 'mestre', list(ef), 'a prova')
def rico(E, pid, trad='arcano', mao=8):
    import estado
    p = E['gente'][pid]; p.update(moedas=5000, nivel=max(p['nivel'], 50), tradicao=trad); p['pv'] = estado.pv_max(p); p.setdefault('maestria', {}).update({'forja': 4, **{t: mao for t in ('arcano', 'fé', 'verde', 'pacto')}}); p['voto'] = dict(qual='socorro', santuario='ribeira_partida' if 'ribeira_partida' in E['lugares'] else p['lugar'], dia=1); p['laco'] = dict(ermo=next(k for k, l in E['lugares'].items() if l.get('tipo') == 'ermo'), dia=1)
    p['feiticos'] = [k for k in N if N[k]['trad'] == trad] + ['seta', 'escudo', 'lança-de-fogo', 'remendar', 'achar']; p['mana'] = estado.mana_max(p); return p
def torto(E): import estado; return q(estado.valida, E)
TORTA = re.compile(r"\bNone\b|\{'|\['")


# ---------- EV6 ----------
def saiu(fn, *a, **k):
    """o que fn diz, devolvido, impresso ou na recusa"""
    b = io.StringIO()
    try:
        with contextlib.redirect_stdout(b): x = fn(*a, **k)
    except SystemExit as e: x = str(e.code)
    return b.getvalue() + (x if isinstance(x, str) else '\n'.join(map(str, x)) if isinstance(x, (list, tuple)) else '')
def ficha_forja(E, pid):
    import oficio
    p = E['gente'][pid]; lid = next(k for k, l in E['lugares'].items() if oficio.banca(E, k, 'forja') is not None and l.get('tipo') != 'sala' and sum(x.get('lugar') == k and x['estado'] == 'vivo' for x in E['gente'].values()) >= 7); p['lugar'] = lid
def ev6():
    import estado, magia_mundo, regiao
    E, pid = mundo(); p = rico(E, pid, 'verde'); lid = p['lugar']; viz = regiao.estradas(E, lid)[0][1]
    t = q(magia_mundo.lancar, E, pid, 'parede-de-terra', viz); e = [k for k in E['lugares'] if (E['lugares'][k].get('fechada') or {}).get('por') == 'a parede de terra']; dias = 0
    while e and E['lugares'][e[0]].get('fechada') and dias < 60: E['relogio']['dia'] += 1; q(X.virada, E); dias += 1
    diz('EV6 a parede de terra fecha a estrada, e ela abre sozinha em 28 dias', len(e) == 1 and 27 <= dias <= 29, (t[:60], dias))
    p['mana'] = estado.mana_max(p); g_ = next(k for k, x in E['gente'].items() if x.get('lugar') == lid and k != pid and x['estado'] == 'vivo'); gr = None
    for _ in range(12):
        if gr is None: p = E['gente'][pid]; p['mana'] = estado.mana_max(p); q(magia_mundo.lancar, E, pid, 'carrapicho', g_); gr = Z._oc(E).get('elementos/grudado')
    diz('EV6 o carrapicho leva a um lugar que existe', gr and gr['lugar'] in E['lugares'] and 'puxa' in Z.comando(E, pid, ['rastro'], {}))
    # bater o resto dos outros
    p = E['gente'][pid]; q(ficha_forja, E, pid); ganho = 0; q_ = [k for k, x in E['gente'].items() if x.get('lugar') == p['lugar'] and x['estado'] == 'vivo' and k != pid]; bate = 0
    for k in q_[:6]:
        E['gente'][k]['moedas'] = 300; poe(E, ['pessoa', k, 'marca.resto', 'poe', {'fogo': 3}]); p = E['gente'][pid]; p['pv'] = estado.pv_max(p); p['corpo'].update({z: 0 for z, v in p['corpo'].items() if isinstance(v, (int, float))}); tot = sum(x.get('moedas', 0) for x in E['gente'].values()); m0 = p['moedas']; saiu(Z.comando, E, pid, ['bate', k, 'vai'], {}); ganho += E['gente'][pid]['moedas'] - m0; bate += not Z.resto(E['gente'][k]); d = sum(x.get('moedas', 0) for x in E['gente'].values()) - tot; ganho += 999 * (d > 0)
    diz('EV6 bater o resto dos outros paga até 24 de prata em 28 dias, da bolsa deles', bate >= 3 and 0 < ganho <= 24, (bate, ganho))
    # a casa com as quatro estacas
    for _ in range(4): poe(E, ['item', 'nasce', Z.peca('estaca', pid)])
    i = f"i{E['itens']['seq']:04d}"; r3 = saiu(Z.comando, E, pid, ['peca', 'i9999', 'crava'], {}); p = E['gente'][pid]; p['lugar'] = lid; p['corpo'].update({k: 0 for k, v in p['corpo'].items() if isinstance(v, (int, float))}); q(Z.comando, E, pid, ['peca', i, 'crava'], {}); f1 = X.fechado(E, lid); q(Z.comando, E, pid, ['peca', i, 'arranca'], {}); f2 = X.fechado(E, lid)
    diz('EV6 as quatro estacas fecham a casa; arrancada uma, ela abre', f1 and not f2 and r3, (f1, f2))
    # a volta para casa
    n = len(E['itens']['itens']); S = L.nova([dict(m('Prova', ('volta-para-casa',), 'fé'), id=pid, jogador=True)], [g('Cai')], var=True); solta(S, 'Prova', 'volta-para-casa'); ef = G.junta('luta.volta', E, S, S['L'][0], pid, []); ef and poe(E, *ef); diz('EV6 a volta para casa não apaga peça nenhuma', len(E['itens']['itens']) == n and not torto(E), torto(E)[:2] or '')
    # o que ninguém ouviu não tem nome
    E, pid = mundo(3); nomes = [MG.nome(k) for k in N]; ps = [k for k in N if any(k in (x.get('feiticos') or ()) for x in E['gente'].values())]; vistos = [X.mesa(E), X.voce(E), X.retomar(E), Z.mesa(E), Z.voce(E), Z.retomar(E), Z.ver(E, pid), Z.comando(E, pid, ['resto'], {}), saiu(Z.comando, E, pid, ['outro', 'remendar', 'x'], {}), saiu(Z.comando, E, pid, ['rastro'], {})]
    toa = [n for n, k in zip(nomes, N) for t in vistos if n.lower() in (t if isinstance(t, str) else '\n'.join(t or [])).lower() and k not in E['gente'][pid].get('feiticos', ())]
    lista = [saiu(magia_mundo.lancar, E, pid, 'xis', None), T.quis_dizer('dobrra'), T.quis_dizer('trovoadaa'), T.os_que_ha()]; toa += [n for n, k in zip(nomes, N) for t in lista if n.lower() in t.lower() or k in t]
    q_p = E['gente'][pid]; q_p['feiticos'] = ['seta', 'luz']; q_p['tradicao'] = 'arcano'; v_ = os.environ.get('MOTOR10_MUNDO')
    with tempfile.TemporaryDirectory(prefix='ev_') as d:
        os.environ['MOTOR10_MUNDO'] = d; q(estado.grava, E)
        toa += [(k, c[0]) for k in N if Z.calado(E, pid, k) for c in (['lancar', k], ['estudar', k], ['lancar', k, 'conta']) if 'feitiço desconhecido' not in saiu(magia_mundo.main, list(c))]
        os.environ.pop('MOTOR10_MUNDO') if v_ is None else os.environ.__setitem__('MOTOR10_MUNDO', v_)
    toa += [k for k in N if 'feitiço desconhecido' not in saiu(L.ordem, cena([m('Ana', ('seta',), controla=True)], [g('Cai')]), f'Ana: lancar {k}')]
    diz('EV6 o que ninguém contou não tem nome em tela, recusa nem lista', not toa, toa[:3] or '')


# ---------- EV7 ----------
def ev7(dias=364, seeds=(2, 5)):
    res = []
    for s in seeds:
        E, pid = mundo(s); hoje = E['relogio']['dia']; p0 = sum(x.get('moedas', 0) for x in E['gente'].values()); t = []; cheios = []; nod = []; passou = []; ult = None; bytes0 = len(json.dumps(Z._oc(E), ensure_ascii=False)) + len(json.dumps([x.get('marca') for x in E['gente'].values()], ensure_ascii=False)); ruim = []; ganho = {}
        for d in range(dias):
            antes = {k: x.get('moedas', 0) for k, x in E['gente'].items()}; E['relogio']['dia'] += 1; c = time.process_time(); q(Z.virada, E); t.append(time.process_time() - c)
            dif = {k: x.get('moedas', 0) - antes.get(k, 0) for k, x in E['gente'].items()}; sum(dif.values()) > 0 and ruim.append(('prata nasceu', d, sum(dif.values())))
            for k, v in dif.items(): v > 0 and ganho.setdefault(k, []).append((d, v))
            cheios.append(sum(bool(Z.cheio(x)) for x in E['gente'].values() if x['estado'] == 'vivo')); nod.append(sum(len(Z.nodoas(E, k)) for k in E['lugares'])); z = Z._oc(E).get('elementos/passou')
            if z != ult: passou.append(d); ult = z
        so = len(json.dumps(Z._oc(E), ensure_ascii=False)) + len(json.dumps([x.get('marca') for x in E['gente'].values()], ensure_ascii=False)) - bytes0; pico = max([sum(v for d2, v in g if d <= d2 < d + 28) for g in ganho.values() for d, _ in g] or [0])
        res.append(dict(cheios=max(cheios), nodoas=max(nod), passou=passou, ganho=pico, ms=round(1000 * sum(t) / len(t), 2), pior=round(1000 * max(t), 1), cresceu=so, valida=torto(E)[:2], ruim=ruim[:2]))
    diz('EV7 um ano em dois mundos: de 0 a 3 cheios e de 0 a 3 nódoas de cada vez, quem passa da conta no máximo um por estação', all(r['cheios'] <= 3 and r['nodoas'] <= 3 and all(b - a >= 91 for a, b in zip(r['passou'], r['passou'][1:])) for r in res), res)
    diz('EV7 no mundo sozinho nenhuma prata nasce, e o save é válido', all( not r['ruim'] and not r['valida'] for r in res)); diz('EV7 a virada custa até 8 ms e o save cresce até 1 KB por semana', all(r['ms'] <= 8 and r['cresceu'] <= 1024 * dias / 7 for r in res))


# ---------- EV8 e EV9: o jogador ----------
def pasta():
    import estado, tabelas_leitura as TLE
    TLE.TURNOS = 6; TLE.ENSAIOS = TLE.PISO = TLE.PISO_PENEIRA = TLE.PENEIRA = 1      # a leitura da tela ensaia a luta: aqui só se quer a tela
    return tempfile.TemporaryDirectory(prefix='ev_', dir=os.environ.get('TMPDIR') or None)
@contextlib.contextmanager
def leve(sim=True):
    """a virada sem o que é caro e não é desta área (batizar os que a alma ainda não leu; encher o quadro de serviços de cada povoado, com as lutas de medida). A prova deles é a deles; no `fundo`, tudo ligado"""
    import alma, porta; a, b = alma.batiza, porta.garante
    try:
        if sim: alma.batiza = lambda *a, **k: {}; porta.garante = lambda *a, **k: []
        yield
    finally: alma.batiza, porta.garante = a, b
MOTIVOS = tuple(V.MOTIVO)
def ev8(n=24, s=3):
    import estado, ato
    r = random.Random(s); ruim = []; dadas = fim = 0; abertas = set(); DADAS.clear(); velho = os.environ.get('MOTOR10_MUNDO')
    with pasta() as d0:
        try:
            for i in range(n):
                L.semente(8000 + 100 * s + i)      # (o dado não herda o da prova que rodou antes)
                t = ('arcano', 'fé', 'verde', 'pacto')[i % 4]; d = f'{d0}/{i}'      # um mundo por tradição, e cada luta numa cópia limpa dele
                if i < 4: os.makedirs(f'{d0}/{t}'); os.environ['MOTOR10_MUNDO'] = f'{d0}/{t}'; E, pid = mundo(2); rico(E, pid, t); q(estado.grava, E)
                shutil.copytree(f'{d0}/{t}', d); os.environ['MOTOR10_MUNDO'] = d; E = estado.carrega()
                json.dump(dict(A=[dict(id=pid), dict(nome='Bia', nivel=50, veste=dict(arma=['espada', 'Raro']))], B=[dict(nome='Cai', nivel=50, veste=dict(arma=['machado', 'Raro'])), dict(nome='Dom', nivel=50, veste=dict(arma=['espada', 'Raro']))]), open(d + '/c.json', 'w'))
                tela = q(ato.luta_nova, E, d + '/c.json', d + '/l.json')
                for v in range(3):
                    if TORTA.search(tela): ruim.append((i, v, 'tela', TORTA.search(tela).group(0)))
                    os_ = [x.replace('MOTIVO', r.choice(MOTIVOS)) for x in dict.fromkeys(re.findall(r'`([^`]+)`', tela[max(0, tela.find('ORDENS DE AGORA')):]))]; os_ = [x for x in os_ if not re.search(r'ORDEM|\.py|[A-Z]{3}', x) and (' e depois ' in x or 'sempre' not in x)]; meus = [x for x in os_ if x.split()[0] in ('lancar', 'espreitar', 'cortar') and (x.split()[0] != 'lancar' or x.split()[1] in N)]; v == 0 and abertas.update(x.split()[1] for x in meus if x.startswith('lancar'))
                    if v == 0 and t == 'pacto' and ', '.join(V.MOTIVO) not in tela: ruim.append((i, 'os seis motivos não estão na tela'))
                    S = json.load(open(d + '/l.json'))
                    if S.get('fim') or not os_ or not any(x['nome'] == 'Prova' and x['estado'] == 'pe' for x in S['L']): break
                    qt = lambda x: DADAS[x.split()[0 if x.split()[0] != 'lancar' else 1]]; o = r.choice([x for x in meus if not qt(x)] or sorted(meus, key=qt)[:2] or os_); DADAS[o.split()[0 if o.split()[0] != 'lancar' else 1]] += 1      # primeiro o que menos saiu
                    try: tela = q(ato.luta_roda, E, d + '/l.json', [f'Prova: {o}']); dadas += 1
                    except SystemExit as e: ruim.append((i, v, o, str(e)[:160])); break
                fim += bool(json.load(open(d + '/l.json')).get('fim')); q(estado.grava, E)      # o que a luta pôs no mundo se grava, e é esse mundo que se confere
                if i % 4 == 3 or i < 4: E = estado.carrega(); (t_ := torto(E)) and ruim.append((i, 'valida', t_[:1]))
        except (Exception, SystemExit): ruim.append(traceback.format_exc()[-500:])
        finally: os.environ.pop('MOTOR10_MUNDO') if velho is None else os.environ.__setitem__('MOTOR10_MUNDO', velho)
    falta = [k for k in N if 'L' in N[k]['onde'] and k not in ('sombra-a-sombra',) and not DADAS[k] and k in abertas]; diz(f'EV8 {n} lutas do jogador, {dadas} ordens tiradas da tela: todas aceitas, todo feitiço da tela é dado uma vez, e o que ele sabe já está na parada de abertura', not ruim and len(abertas) >= 16 and dadas >= n and not falta and fim >= n // 4, ruim[:2] or falta or dict(abertura=len(abertas), acabadas=fim, dadas={k: v for k, v in DADAS.items() if k in N or k in ('cortar', 'espreitar')}))
DADAS = __import__('collections').Counter(); JEITO = []; REC = []; FEZ = __import__('collections').Counter(); QUAL = ['']; SAIU = set()      # o tipo de comando arrumado da vez, e os que já passaram · as recusas do ev9, para quem as quiser ler, e o que ele fez de verdade
def _jeito(E, pid, r):
    """o mundo arrumado para um comando que serve: o que o jogador teria juntado antes de o digitar. (o comando)"""
    import estado, regiao
    p = E['gente'][pid]; gente = lambda l: any(x.get('lugar') == l and x['estado'] == 'vivo' and k != pid for k, x in E['gente'].items())
    (p.get('marca') or {}).pop('caca', None)      # voltou da saída
    if not gente(p['lugar']) or not regiao.estradas(E, p['lugar']): p['lugar'] = r.choice([l for l in sorted(E['lugares']) if E['lugares'][l].get('tipo') != 'sala' and gente(l) and regiao.estradas(E, l)])      # no ermo não há a quem lançar: o arranjo o leva de volta a gente
    aqui = p['lugar']; its = {k: x for k, x in E['itens']['itens'].items() if x.get('dono') == pid}; ob = lambda t: next((k for k, x in its.items() if x.get('el') == t), 'x'); g_ = r.choice([k for k, x in sorted(E['gente'].items()) if x.get('lugar') == aqui and x['estado'] == 'vivo' and k != pid and (x.get('idade') or 30) >= 14] or ['ninguem'])
    peca = next((k for k, x in its.items() if x.get('tipo') == 'arma'), 'x'); es_ = regiao.estradas(E, aqui) if aqui in E['lugares'] else []; muro = [o for e, o in es_ if (E['lugares'][e].get('fechada') or {}).get('por') == 'a parede de terra']; viz = next((o for e, o in es_ if not E['lugares'][e].get('fechada')), aqui); es = r.choice(list(Z.TS.OPOSTA)); cheio = lambda q: poe(E, ['pessoa', q, 'marca.resto', 'poe', {es: r.randint(1, 3)}])
    ks = ('resto', 'ferro', 'sal', 'limpa', 'moeda', 'eu', 'outro', 'obra', 'crava', 'gemea', 'parede', 'cava', 'raiz', 'carrapicho', 'rastro', 'remenda', 'visto', 'troca', 'acha', 'caminho'); JEITO.extend([] if JEITO else r.sample(ks, len(ks))); k = JEITO.pop()      # todos, um de cada vez, em ordem de sorte
    falta = [x for x in ks if x not in SAIU]
    if falta and k in SAIU: k = falta[r.randrange(len(falta))]      # o que ainda não passou vem antes do que já passou
    if k == 'cava' and not muro: k = 'parede'
    if k == 'rastro' and not (Z._oc(E).get('elementos/grudado') or {}).get('de'): k = 'carrapicho'
    if k == 'ferro' and Z._pc(E, ob('vaso-de-resto')).get('r') if ob('vaso-de-resto') != 'x' else False: k = 'vaso'
    QUAL[0] = k
    if k == 'troca' and g_ != 'ninguem': [poe(E, ['ferida', x, 'abre', 'pernas', False]) for x in (pid, g_) if not E['gente'][x].get('feridas')]
    if k == 'caminho':      # uma saída a um ermo com mata, ao entardecer, sem machado na mão
        de, v = r.choice([(l, w) for l in sorted(E['lugares']) if E['lugares'][l].get('tipo') == 'ermo' and E['lugares'][l].get('habitat') in V.MATA and (w := Z._viz2(E, l)) and any(gente(x) for x in E['lugares'][l].get('vizinhos') or [])] or [(None, ['x'])]); viz = r.choice(v)
        if de:
            p['lugar'] = next(x for x in E['lugares'][de]['vizinhos'] if gente(x)); E['relogio']['bloco'] = __import__('tabelas_mundo').BLOCOS.index('entardecer'); [E['lugares'][o].update(coleta=dict(E['lugares'][o].get('coleta_teto') or {})) for o in (de, viz)]
            poe(E, ['pessoa', pid, 'marca.caca', 'poe', dict(ermo=de, casa=p['lugar'], quer='coleta', alvo=min(E['lugares'][de].get('coleta_teto') or ['madeira:0']), restam=2, com=[], dia=E['relogio']['dia'], desde=estado.agora(E), fase='procura', encontro=None, luta=None, lutas=0, parou=None, sangue=None)])
            [x.update(dono=None) for x in E['itens']['itens'].values() if x.get('dono') == pid and x.get('familia') == 'machado']
    if k in ('resto', 'ferro', 'moeda', 'eu'): cheio(pid)
    if k in ('limpa', 'outro') and g_ != 'ninguem': cheio(g_)
    if k in ('limpa', 'moeda', 'outro', 'carrapicho') and g_ != 'ninguem': poe(E, ['pessoa', g_, 'memoria', 'junta', dict(dia=E['relogio']['dia'], de=pid, o_que='foi socorrido', peso=5)])
    if k == 'sal': poe(E, ['pessoa', pid, 'carga.sal preto', 'soma', 2])
    if k == 'remenda' and peca != 'x': it = its[peca]; it.update(cat=0); it.get('dur') and it.update(dur=[1, it['dur'][1]])
    return dict(resto=['resto'], ferro=['resto', 'ferro', 'com=' + ob('vaso-de-resto')], sal=['resto', 'enterra'], limpa=['lancar', 'mão-limpa', 'alvo=' + g_], moeda=['lancar', 'moeda-quente', 'alvo=' + g_], eu=['bate', 'eu', 'vai'], outro=['bate', g_, 'vai'], obra=['peca', r.choice([x for x in its if its[x].get('el')] or ['x'])], crava=['peca', ob('estaca'), r.choice(('crava', 'arranca'))], gemea=['peca', ob('soleira-gêmea'), r.choice(('crava', 'arranca'))], parede=['lancar', 'parede-de-terra', 'alvo=' + viz],
        cava=['resto', 'cava', (muro or [viz])[0]], raiz=['lancar', 'raiz-mestra'], carrapicho=['lancar', 'carrapicho', 'alvo=' + g_], rastro=['rastro'], remenda=['lancar', 'remendar', 'alvo=' + peca], vaso=['bate', 'vaso', 'vai'], visto=[], troca=['lancar', 'ferida-trocada', 'alvo=' + g_], acha=['lancar', 'achar'], caminho=['lancar', 'caminho-de-raiz', 'alvo=' + viz])[k]
def ev9(n=48, s=4):
    import estado, magia_mundo
    prata = lambda E: sum(x.get('moedas', 0) for x in E['gente'].values()); r = random.Random(s); ruim = []; passou = pedidos = deu = 0; [x.clear() for x in (JEITO, REC, FEZ, SAIU)]; velho = os.environ.get('MOTOR10_MUNDO')
    with pasta() as d, leve(n <= 48):
        os.environ['MOTOR10_MUNDO'] = d
        try:
            E, pid = mundo(2); p = rico(E, pid); p['feiticos'] = list(N) + ['seta', 'remendar', 'achar', 'luz', 'lança-de-fogo']; p['mana'] = estado.mana_max(p); [poe(E, ['item', 'nasce', Z.peca(k, pid)]) for k in V.FORJA_EL for _ in range(4 if k == 'estaca' else 2)]; q(estado.grava, E); ES = list(Z.TS.OPOSTA)
            for i in range(n):
                E = estado.carrega(); p = E['gente'][pid]; aqui = p['lugar']; g_ = r.choice([k for k, x in E['gente'].items() if x.get('lugar') == aqui and x['estado'] == 'vivo' and k != pid] or ['ninguem']); its = [k for k, x in E['itens']['itens'].items() if x.get('dono') == pid] or ['x']; viz = r.choice(E['lugares'][aqui].get('vizinhos') or [aqui]); it = r.choice(its)
                if (jeito := i < 40 or r.random() < .65):      # antes do sorteio, cada tipo de comando ao menos uma vez
                    c = _jeito(E, pid, r); q(estado.grava, E); pedidos += 1
                elif r.random() < .55: c = r.choice([['resto'], ['resto', 'corpo'], ['resto', 'chao'], ['resto', 'ferro'], ['resto', 'enterra'], ['resto', 'cava'], ['resto', 'xis'], ['bate', 'eu'], ['bate', 'eu', 'vai'], ['bate', g_, 'vai'], ['bate', 'vaso', 'vai'], ['rastro'], ['peca', it], ['peca', it, 'crava'], ['peca', it, 'arranca'], ['peca', it, 'prende'], ['peca', it, 'guarda'], ['peca', it, 'enterra']])
                else: c = ['lancar', r.choice(list(N) + ['remendar', 'achar'] * 4)] + r.choice([[], ['outro'], ['conta'], ['alvo=' + g_], ['alvo=' + it], ['alvo=' + viz], ['alvo=' + g_, 'outro']])
                b = io.StringIO(); t = ''; E = estado.carrega(); a0 = (E['relogio']['dia'], prata(E), {k for k, x in E['itens']['itens'].items() if x.get('dono') == pid}, len(E['gente'][pid]['feridas']))
                try:
                    with contextlib.redirect_stdout(b): (magia_mundo if c[:1] == ['lancar'] else X).main(list(c))
                    t = b.getvalue(); passou += 1; deu += jeito; jeito and SAIU.add(QUAL[0]); FEZ[' '.join(c[:1 if c[:1] != ['lancar'] else 2]) or 'voce'] += 1
                except SystemExit as e: t = b.getvalue() + str(e.code); REC.append(('* ' if jeito else '') + ' '.join(c[:2]) + ': ' + t)
                except Exception: ruim.append((c, traceback.format_exc()[-400:]))
                if TORTA.search(t): ruim.append((c, t[:160]))
                E = estado.carrega(); p1 = E['gente'][pid]
                if E['relogio']['dia'] == a0[0] and prata(E) != a0[1]: ruim.append((c, 'a prata do mundo mudou', prata(E) - a0[1]))
                if a0[2] - set(E['itens']['itens']) or len(p1['feridas']) > a0[3] or p1['estado'] != 'vivo': ruim.append((c, 'custou caro, e nenhum comando antes avisou', t[-160:]))
                if i % 4 == 3:
                    p = E['gente'][pid]; p.update(pv=estado.pv_max(p), mana=estado.mana_max(p), moedas=max(500, p['moedas']), estado='vivo'); p['corpo'].update({k: 0 for k, v in p['corpo'].items() if isinstance(v, (int, float)) and not isinstance(v, bool)}); poe(E, ['pessoa', pid, 'marca.resto', 'poe', {r.choice(ES): r.randint(1, 7)}]); r.random() < .3 and p.update(lugar=r.choice([k for k in E['lugares'] if E['lugares'][k].get('tipo') != 'sala'])); [poe(E, ['pessoa', pid, 'carga.' + k, 'soma', 2]) for k in ('sal', 'pano', 'carvão', 'tocha')]
                    for _ in range(r.choice((1, 3, 8, 30))): E['relogio']['dia'] += 1; q(X.virada, E)
                    v = torto(E) if i % 8 == 7 or i >= n - 4 else None; v and ruim.append(('valida', c, v[:1])); any(TORTA.search('\n'.join(q(fn, E) or [])) for fn in (X.mesa, X.voce, X.retomar, X.so_mestre)) and ruim.append(('mesa', c)); q(estado.grava, E)
        except (Exception, SystemExit): ruim.append(traceback.format_exc()[-600:])
        finally: os.environ.pop('MOTOR10_MUNDO') if velho is None else os.environ.__setitem__('MOTOR10_MUNDO', velho)
    diz(f'EV9 {n} comandos de verdade com gravação e relógio ({passou} passaram, o resto se recusou limpo)', not ruim and passou >= n // 2 and len(FEZ) >= 12 and len(SAIU) >= 18, ruim[:2] or dict(tipos=len(SAIU), com_o_mundo_arrumado=f'{deu} de {pedidos}', coisas=dict(FEZ)))


# ---------- EV13 ----------
def ev13():
    """as lições das outras áreas, em matriz: cada comando do mundo x onde está quem o dá e quem o recebe; e nada sai da bolsa sem ter sido dito antes"""
    import estado, gente, magia_mundo, teste
    E0, pid = mundo(2); rico(E0, pid); q(ficha_forja, E0, pid); p = E0['gente'][pid]; lid = p['lugar']; p['feiticos'] = [k for k in N] + ['remendar', 'achar']; p['carga'] = {'sal': 9, 'sal preto': 2, 'metal:0': 9, 'lenha': 9, 'tocha': 9}
    estr = [(e, o) for e, o in Z._estr(E0, lid)]; viz = estr[0][1]; ermo = next(k for k in sorted(E0['lugares']) if E0['lugares'][k].get('tipo') == 'ermo' and lid in (E0['lugares'][k].get('vizinhos') or ()))
    g_ = next(k for k, x in sorted(E0['gente'].items()) if x.get('lugar') == lid and k != pid and x['estado'] == 'vivo' and (x.get('idade') or 30) > 20); longe = next(k for k, x in sorted(E0['gente'].items()) if x.get('lugar') not in (lid, None) and x['estado'] == 'vivo')
    for k in ('vaso-de-resto', *['estaca'] * 4, 'soleira-gêmea', 'soleira-gêmea'): poe(E0, ['item', 'nasce', Z.peca(k, pid)])
    I = {k: [i for i, x in sorted(E0['itens']['itens'].items()) if x.get('el') == k and x.get('dono') == pid] for k in V.FORJA_EL}; vaso, est, sol = I['vaso-de-resto'][0], I['estaca'], I['soleira-gêmea']
    for k in (pid, g_, longe): poe(E0, ['pessoa', k, 'marca.resto', 'poe', {'fogo': 2}]); E0['gente'][k]['moedas'] = 300
    q(estado.aplica, E0, 'mestre', gente.lembra(E0, g_, pid, 'gosta dele', 30), texto='a prova')
    poe(E0, Z._poe_pc(E0, vaso, resto={'fogo': 2}), Z._poe(f'elementos/{lid}', dict(fam={'brasa': [E0['relogio']['dia']] * 3}))); C_ = Z.comando
    CM = {'resto ferro': ['resto', 'ferro'], 'resto enterra': ['resto', 'enterra'], 'cava': ['resto', 'cava', viz], 'bate eu': ['bate', 'eu', 'vai'], 'bate outro': ['bate', '@', 'vai'], 'bate vaso': ['bate', 'vaso', 'vai'], 'bate sal': ['bate', 'sal', 'vai'], 'fecha': ['fecha', 'vai'], 'rastro': ['rastro'], 'estaca': ['peca', est[0], 'crava'], 'soleira': ['peca', sol[0], 'crava'], 'passa': ['peca', sol[0], 'passa']}
    LN = {f: (f, None if f in ('raiz-mestra',) else viz if f == 'parede-de-terra' else '@') for f in ('mão-limpa', 'moeda-quente', 'raiz-mestra', 'parede-de-terra', 'carrapicho', 'ferida-trocada')}
    CASA = {'cava', 'bate eu', 'bate outro', 'bate vaso', 'bate sal', 'fecha', 'estaca', 'soleira', 'passa', 'raiz-mestra', 'parede-de-terra'}; ALVO = {'bate outro', 'mão-limpa', 'moeda-quente', 'carrapicho', 'ferida-trocada'}
    def sit(E, w):
        m = E['gente'][pid]['marca']; a = g_
        if w == 'ermo': m['caca'] = dict(ermo=ermo, casa=lid, com=[], quer='caça', fase='anda')
        if w == 'viagem': m['viagem'] = dict(estrada=estr[0][0], sai=lid, para=viz, feitos=0, longe=1, com=[], fase='anda')
        if w == 'preso': m['cativo'] = dict(onde=viz)
        if w == 'o outro longe': a = longe
        if w == 'o outro morto': E['gente'][g_]['estado'] = 'morto'
        if w == 'morto': E['gente'][pid]['estado'] = 'morto'
        if w == 'em luta': a = g_
        return a
    P0 = pickle.dumps(E0); ruim = []; feitos = {}; luta0 = estado.luta_aberta
    for w in ('casa', 'ermo', 'viagem', 'preso', 'em luta', 'o outro longe', 'o outro morto', 'morto'):
        for c in (*CM, *LN):
            E = pickle.loads(P0); a = sit(E, w); E['gente'][pid]['mana'] = 99; estado.luta_aberta = (lambda E_: 'uma luta') if w == 'em luta' else luta0; x0 = copy.deepcopy(E['gente'][pid]); i0 = set(E['itens']['itens'])
            if c in LN and c == 'ferida-trocada': E['gente'][pid]['feridas'] = [dict(parte='braços', grave=False, dia=0)] if not E['gente'][pid]['feridas'] else E['gente'][pid]['feridas']; E['gente'][a]['feridas'] = [dict(parte='pernas', grave=False, dia=0)]
            try: t = q(C_, E, pid, [a if z == '@' else z for z in CM[c]], {}) if c in CM else q(magia_mundo.lancar, E, pid, LN[c][0], a if LN[c][1] == '@' else LN[c][1]); ok = True
            except SystemExit as e: t = str(e.code); ok = False
            except Exception: ruim.append((w, c, traceback.format_exc()[-300:])); continue
            finally: estado.luta_aberta = luta0
            if TORTA.search(str(t)) or 'NOME' in str(t): ruim.append((w, c, 'tela torta', str(t)[:120]))
            deve = w == 'casa' or w in ('o outro longe', 'o outro morto') and c not in ALVO or w == 'ermo' and c in ('resto ferro', 'resto enterra', 'rastro')
            if ok and (w in ('morto', 'em luta', 'preso') and c not in ('rastro',) and c not in LN and c not in ('resto ferro', 'resto enterra') or w in ('morto', 'em luta') or w in ('ermo', 'viagem', 'preso') and c in CASA or w in ('o outro longe', 'o outro morto') and c in ALVO): ruim.append((w, c, 'passou, e não devia', str(t)[:120]))
            if w == 'casa': feitos[c] = ok or str(t)
            if ok and w == 'casa':
                y = E['gente'][pid]; some = [b for b in x0['carga'] if (y['carga'].get(b) or 0) < x0['carga'][b]] + ['prata'] * (y['moedas'] < x0['moedas']) + [E0['itens']['itens'][i]['nome'] for i in i0 - set(E['itens']['itens'])]
                E = pickle.loads(P0)
                try: dito = q(C_, E, pid, [a if z == '@' else z for z in CM[c] if z != 'vai'], {}) if c in CM and 'vai' in CM[c] else q(magia_mundo.lancar, E, pid, LN[c][0], a if LN[c][1] == '@' else LN[c][1], op=dict(conta=True)) if c in LN else ' '.join(CM[c]) + ' sal preto'
                except SystemExit as e: dito = str(e.code)
                ruim += [(c, 'gastou sem dizer antes', b, dito[:160]) for b in some if b.partition(':')[0].split()[0] not in dito]
                if c in CM and 'vai' in CM[c] and json.dumps(E['gente'], sort_keys=True, default=str) != json.dumps(E0['gente'], sort_keys=True, default=str): ruim.append((c, 'sem o `vai`, já mexeu'))
    nada = {c: t[:90] for c, t in feitos.items() if t is not True and c not in ('cava', 'rastro', 'passa')}      # estes três pedem outra coisa antes: a parede, o carrapicho e a irmã posta
    diz(f'EV13 {len(CM) + len(LN)} comandos x 8 situações: quem está longe, preso, em luta ou morto é recusado, e nada se gasta sem ter sido dito', not ruim and not nada, ruim[:4] or nada)
    # a chance dita é a do dado
    E = pickle.loads(P0); p = E['gente'][pid]; p['atributos']['Vontade'] = 55; p['corpo'].update({k: 7 for k in p['corpo'] if k == 'cansaco'} or {}); p['cansaco'] = 7; m_ = Z._forja(E, pid)[0]; contra = V.RESTO['bate_base'] + 4; ch = Z._ch_bate(E, p, m_, contra); n = 1500; r = sum(teste.rola(E, 'x', 'Vontade', contra, mais=2 * m_, quem=pid)['passou'] for _ in range(n)) / n
    diz('EV13 a chance que a bigorna diz é a do dado, com o corpo cansado e o meio dado', abs(ch - r) < .045, (round(ch, 3), round(r, 3)))
    # sem beco: quem deu a moeda, e o outro morreu; a estaca que mudou de mão; quem as cravou morreu
    E = pickle.loads(P0); poe(E, ['pessoa', pid, 'marca.el_quente', 'poe', dict(para=g_, dia=E['relogio']['dia'])]); E['gente'][g_]['estado'] = 'morto'; E['relogio']['dia'] += 1; q(X.virada, E); a1 = not Z._m(E['gente'][pid]).get('el_quente'); a = []
    for como in ('fica', 'some', 'muda de mão', 'o dono morre'):
        E = pickle.loads(P0); q(C_, E, pid, ['peca', est[0], 'crava'], {}); f0 = X.fechado(E, lid)
        if como == 'some': poe(E, ['item', est[1], 'some'])
        if como == 'muda de mão': poe(E, ['item', est[1], 'dono', 'poe', g_])
        if como == 'o dono morre': E['gente'][pid]['estado'] = 'morto'
        for _ in range(2): E['relogio']['dia'] += 1; q(X.virada, E)
        a.append((como, f0, X.fechado(E, lid)))
    diz('EV13 nada fica preso para sempre: a moeda de quem morreu, as estacas que perdem uma ou perdem quem as cravou', a1 and [bool(x[2]) for x in a] == [True, False, False, False] and all(x[1] for x in a), (a1, a))
    # o alcance: num mundo que acaba de entrar, cada um dos novos está com alguém vivo ou num papel que se acha
    E, _ = mundo(2); L_ = Z._oc(E).get('elementos/livro') or {}; vivos = {f for x in E['gente'].values() if x['estado'] == 'vivo' and not x.get('jogador') for f in x.get('feiticos') or ()}; chao = {(X.TL.PUXA.get(e) or {}).get('ensina') for x in E['lugares'] for e in X._natural(E, x)}; falta = [k for k in N if k not in vivos and k not in L_ and k not in chao]; papel = []; eu = estado.eu(E)
    for k, x in sorted(L_.items()):
        E = mundo(2)[0]; l = E['lugares'][x]; E['gente'][eu]['lugar'] = l.get('masmorra') or x; q(Z._papeis, E); papel += [] if any(k in (y.get('feiticos') or ()) and y.get('onde') == x for y in E['itens']['itens'].values()) else [(k, x)]
    diz(f'EV13 num mundo novo, os {len(N)} feitiços têm caminho: com gente viva, no chão que os ensina, ou num papel que nasce quando se chega perto', not falta and not papel, (falta, papel))


# ---------- EV14: A PERDA, pela porta de verdade ----------
CENA14 = {'risco-de-sal': dict(B=['esqueleto', 'esqueleto']), 'sombra-a-sombra': dict(tempo=['escuro'])}
def _arruma14(S, k):
    """o que a luta já teria feito antes de o feitiço servir"""
    a, c = nm(S, 'Prova', 'Cai')
    if k == 'chama-mão': a['sem_arma'] = True
    if k == 'ferida-trocada': [x['feridas'].append(['braços', False]) for x in (a, c)]; c['x'] = a['x'] + 2
    if k in ('sino-de-guerra', 'ferrugem', 'enxurrada', 'voz-de-dentro', 'prato-alheio'): c['x'] = a['x'] + 2
    if k == 'hora-emprestada': b = next(x for x in S['L'] if x['lado'] == 'A' and x is not a); c['x'] = b['x'] + 1
    if k == 'volta-para-casa': a['gastou'] = {'metal:1': 1}      # já gastou 1 na luta: a pergunta diz o que resta
    if k == 'ferrugem': next(x for x in S['L'] if x['lado'] == 'A' and x is not a)['x'] = c['x'] + 1
def _bens14(E, ids):
    """tudo o que uma luta pode tirar de quem é dos seus: {(quem, o quê): quanto há}"""
    out = {}
    for q in ids:
        p = E['gente'][q]; m = p.get('marca') or {}; out.update({(q, 'carga', b): n for b, n in (p.get('carga') or {}).items() if n > 0}); out.update({(q, 'peça', i): x['dur'][0] for i, x in E['itens']['itens'].items() if x.get('dono') == q and x.get('dur')})
        out.update({(q, 'prata', ''): p['moedas'], (q, 'resto', ''): -sum(Z.resto(p).values()), (q, 'dívida', ''): -(p.get('divida') or 0), (q, 'fome', ''): -p['corpo'].get('fome', 0), (q, 'cansaço', ''): -p['corpo'].get('cansaco', p['corpo'].get('cansaço', 0))})
    return out
def ev14(so=(), tudo=False, dado=0):
    """cada feitiço novo, do APRENDEU à última tela: a página se abre na hora; o que ele tira dos seus está escrito ao lado da ordem ANTES, e contado DEPOIS, lido na tela do jogador, e não na tabela"""
    import ato, estado, caderno, magia_mundo, itens, tabelas_leitura as TLE
    velho = os.environ.get('MOTOR10_MUNDO'); ruim = []; TL0 = {k: getattr(TLE, k) for k in ('TURNOS', 'ENSAIOS', 'PISO', 'PISO_PENEIRA', 'PENEIRA')}; mediu = {}; vozes = []; pedem = 0
    diz_ = {'carga': 'carga', 'peça': 'durabilidade', 'resto': 'resto', 'dívida': 'dívida', 'fome': 'fome', 'cansaço': 'cansaço', 'prata': 'prata'}
    try:
        with pasta() as d0:
            for t in ('arcano', 'fé', 'verde', 'pacto'):
                d = f'{d0}/{t}'; os.makedirs(d); os.environ['MOTOR10_MUNDO'] = d; E, pid = mundo(2); p = rico(E, pid, t); lid = p['lugar']; g_, b_ = [k for k, x in sorted(E['gente'].items()) if x.get('lugar') == lid and k != pid and x['estado'] == 'vivo' and (x.get('idade') or 30) > 20][:2]; ks = [k for k in N if N[k]['trad'] == t and (not so or k in so)]
                # 1. aprende pelo comando, a última hora do estudo, com quem o sabe
                p.update(feiticos=['seta'] if t == 'arcano' else []); E['gente'][g_].update(feiticos=list(ks), tradicao=t, grau_oficio='mestre'); E['gente'][g_].setdefault('marca', {})['jornada'] = 0; [poe(E, ['pessoa', g_, 'memoria', 'junta', dict(dia=E['relogio']['dia'], de=pid, o_que=f'me salvou {i}', peso=5)]) for i in range(6)]; E['gente'][g_].setdefault('afeto', {})[pid] = dict(a=60, r=0); p.setdefault('marca', {})['estudo'] = {k: 999 for k in ks}
                E['relogio']['bloco'] = 1; q(estado.grava, E)
                for k in ks:
                    x = saiu(magia_mundo.main, ['estudar', k, 'com=' + g_]); E = estado.carrega(); pg = Z.pagina('fei-' + k); lv = caderno.ver(E, pid)
                    if 'APRENDEU' not in x or pg not in x or pg not in lv or f"{N[k]['mana']} de Mana" not in pg: ruim.append((k, 'aprendeu, e a página não veio', x[-200:]))
                    if N[k]['grau'] >= 3 and Z.pagina('resto') not in lv: ruim.append((k, 'o resto não se explicou'))
                    if 'F' in N[k]['onde'] and k not in Z.ROLA_CENA:
                        y = saiu(magia_mundo.main, ['lancar', k, 'conta']); (all(z in y for z in (['6 de prata'] if k == 'raiz-mestra' and Z._dono_piso(E, pid, lid) else ['resto'] if N[k]['grau'] >= 3 or k == 'moeda-quente' and 0 else ['custa também']))) or ruim.append((k, 'o `conta` cala a perda', y))
                # 2. a luta: a tela de antes, a ordem dela, a tela do fim
                E = estado.carrega(); p = E['gente'][pid]; p['mana'] = estado.mana_max(p); p['carga'] = {'sal': 6, 'comida': 9, 'metal:1': 4}; E['gente'][b_]['carga'] = {'lenha': 3}; E['relogio']['bloco'] = 2
                for q_ in (pid, b_):
                    for i, x in list(E['itens']['itens'].items()): x.get('dono') == q_ and x.get('uso') and poe(E, ['item', i, 'uso', 'poe', None])
                    for tipo, kw, uso in (('arma', dict(familia='espada'), 'arma'), ('armadura', dict(material='malha', cobre=['tronco', 'braços']), 'veste')):
                        poe(E, ['item', 'nasce', itens.item(tipo, 1, 'peça de prova', dono=q_, **kw)]); i = f"i{E['itens']['seq']:04d}"; poe(E, ['item', i, 'uso', 'poe', uso])
                q(estado.grava, E)
                for k in [*([''] if tudo or t == 'arcano' else []), *[k for k in ks if 'L' in N[k]['onde'] and (tudo or k in {*V.PERDE, 'trovoada', 'ferida-trocada', 'voz-de-dentro'} - ({'contra-palavra', 'hora-emprestada', 'enquanto-eu-rezar', 'ferida-trocada'} if not tudo else set()))]]:
                    d1 = f'{d}_{k or "nada"}'; shutil.copytree(d, d1); os.environ['MOTOR10_MUNDO'] = d1; E = estado.carrega(); C = CENA14.get(k, {}); fe = k == 'voz-de-dentro'; L.semente(1400 + dado)
                    [setattr(TLE, z, v if fe else 6 if z == 'TURNOS' else 1) for z, v in TL0.items()]      # nela, a leitura nos números de verdade: a linha é a que o jogador vê
                    json.dump(dict(A=[dict(id=pid), dict(id=b_)], tempo=C.get('tempo', []), inicio='perto', luz=not C.get('tempo'), B=[dict(bicho=x, nome=n_) for n_, x in zip(('Cai', 'Dom'), C['B'])] if C.get('B') else [dict(nome='Cai', nivel=10, veste=dict(arma=['machado', 'Comum'], armadura=['placa', 'Comum'])), dict(nome='Dom', nivel=10, feiticos=['seta', 'cura'], tradicao='fé', maestria={'fé': 1}, veste=dict(foco=['cajado', 'Comum']))]), open(d1 + '/c.json', 'w'))
                    a0 = _bens14(E, (pid, b_)); tela = q(ato.luta_nova, E, d1 + '/c.json', d1 + '/l.json'); telas = [tela]; S = json.load(open(d1 + '/l.json')); dito = ''; [z.update(pvmax=z['pvmax'] * 20, pv=z['pv'] * 20) for z in S['L']]; q(L.salva, S, d1 + '/l.json')      # os seus aguentam até o fim
                    if k:
                        [setattr(TLE, z, 6 if z == 'TURNOS' else 1) for z in TL0]; _arruma14(S, k); S['log'] = []; telas.append(L.situacao(S)); q(L.salva, S, d1 + '/l.json'); m_ = [z for z in re.findall(r'`(lancar ' + re.escape(k) + r'[^`]*)`([^`]*)', telas[-1])]
                        if not m_: ruim.append((k, 'não está na tela da cena dele')); continue
                        o, dito = m_[0]; f, = nm(S, 'Prova')
                        if k in V.PERGUNTA:      # sem o `vai`, a luta diz e pergunta; nada muda
                            b0 = open(d1 + '/l.json').read(); y = saiu(ato.luta_roda, E, d1 + '/l.json', [f"Prova: {o.replace(' vai', '')} e depois segurar"]); pedem += o.endswith(' vai') and 'pergunta' in y and f'`Prova: {o} e depois segurar`' in y and ('6 de sal' in y and '3 de metal' in y and 'lenha' in y if k == 'volta-para-casa' else 'peça de prova' in y) and b0 == open(d1 + '/l.json').read() or ruim.append((k, 'não perguntou', y)) or 0
                        if k == 'voz-de-dentro': vozes += [z for t_ in telas for z in t_.split('\n') if 'lancar voz' in z]; o = o.replace('MOTIVO', Z.motivo(nm(S, 'Cai')[0]))
                    else: o = 'atacar'
                    ordem = f'Prova: {o}'
                    for i in range(25):
                        try: x = q(ato.luta_roda, E, d1 + '/l.json', [ordem] if ordem else [])
                        except SystemExit as e: ruim.append((k, o, str(e))); break
                        if 'FIM: ' in x: break
                        k == 'voz-de-dentro' and len(vozes) < 4 and vozes.extend(z for z in x.split('\n') if 'lancar voz' in z)
                        S = json.load(open(d1 + '/l.json')); [setattr(TLE, z, 6 if z == 'TURNOS' else 1) for z in TL0]
                        if k and i < 5 and not (S.get('conta') or {}).get(k + '_lances') and S['ordens'].get('Prova', {}).get('acao') in ('lancar', 'var'): ordem = ''; continue      # a luta parou antes da vez dele: a ordem espera
                        for z in S['L']: z['pv'] = max(z['pv'], z['pvmax'] // 2) if z['lado'] == 'A' and z['estado'] == 'pe' else min(z['pv'], 1) if z['estado'] == 'pe' and not z.get('canaliza') else z['pv']      # a luta acaba logo, e com os seus de pé
                        q(L.salva, S, d1 + '/l.json'); ordem = 'Prova: atacar'
                    a1 = _bens14(E, (pid, b_)); torto(E) and ruim.append((k, 'valida', torto(E)[:1])); perdeu = {z: n_ - a1.get(z, 0) for z, n_ in a0.items() if a1.get(z, 0) < n_}
                    if not k: base = perdeu; continue
                    for z, n_ in perdeu.items():
                        if z[0] == b_ and z[1] == 'cansaço' and n_ <= 5 or n_ - base.get(z, 0) <= ({'peça': 7, 'cansaço': 1, 'fome': 1}.get(z[1], 0)): continue      # o que qualquer luta gasta
                        w = z[2] if z[1] == 'carga' and k == 'risco-de-sal' else diz_[z[1]]; mediu.setdefault(k, set()).add(w); fim = x[x.find('A LUTA VOLTOU'):]; depois = Z._S().nome_bem(z[2]) if z[1] == 'carga' else 'ferrugem comeu' if z[1] == 'peça' else diz_[z[1]]
                        w in dito or ruim.append((k, 'não disse antes', z, n_, dito[:200])); depois in fim or ruim.append((k, 'não contou depois', z, n_, fim[-300:]))
        # 3. por outro caminho: o efeito nu, e a virada; e quem já sabia, na entrada
        os.environ.pop('MOTOR10_MUNDO') if velho is None else os.environ.__setitem__('MOTOR10_MUNDO', velho); E, pid = mundo(2); rico(E, pid, 'fé')['feiticos'] = []; poe(E, ['pessoa', pid, 'feitico', 'aprende', 'volta-para-casa']); E['relogio']['dia'] += 1; q(X.virada, E); v1 = caderno.sabe(E['gente'][pid], 'comb/fei-volta-para-casa') and any('caderno' in z for z in Z.mesa(E))
        E, pid = mundo(2, entra=False); E['gente'][pid]['feiticos'] = ['chuva-de-brasa']; import etapa_variedade as ET; q(ET.entra, E, frentes=('elementos', 'elementos_var')); E['relogio']['dia'] += 1; q(X.virada, E); v2 = caderno.sabe(E['gente'][pid], 'comb/resto')
    except (Exception, SystemExit): ruim.append(traceback.format_exc()[-900:]); v1 = v2 = None
    finally: [setattr(TLE, k, v) for k, v in TL0.items()]; os.environ.pop('MOTOR10_MUNDO', None) if velho is None else os.environ.__setitem__('MOTOR10_MUNDO', velho)
    os.environ.get('EV14_TUDO') and print('\n'.join(map(str, ruim)))
    diz(f'EV14 {len(N)} feitiços aprendidos pelo comando, e {"todos os" if tudo else "os que mais tiram, dos"} da luta lançados pela tela: a página se abre no APRENDEU, e toda perda dos seus foi dita ao lado da ordem e contada no fim', not ruim and (so or {'volta-para-casa', 'ferrugem', 'risco-de-sal', 'prato-alheio', 'trovoada', 'voz-de-dentro'} <= set(mediu)), ruim[:4] or {k: sorted(v) for k, v in mediu.items()})
    if not so:
        diz('EV14 a volta para casa e a ferrugem perguntam antes, com o nome do que se perde, e nada muda', pedem == 2, pedem); diz('EV14 quem aprende por outro caminho tem a página na virada, e quem já sabia magia forte, na primeira depois da entrada', v1 and v2, (v1, v2))
        diz('EV14 a linha da voz, com a leitura de verdade, traz sempre os seis motivos e a chance', len(vozes) >= 2 and all(', '.join(V.MOTIVO) in z and re.search(r'\d+% de Cai ceder', z) for z in vozes), vozes[:3])


# ---------- EV15: A PERDA FORA DA LUTA ----------
DE_FAM = {'céu': 'raio', 'fundo': 'terra', 'brasa': 'fogo', 'brejo': 'veneno', 'véu': 'sombra', 'fado': 'gelo'}
def _tem15(E, eu):
    """tudo o que uma noite pode tirar de quem joga ou mudar à volta dele"""
    p = E['gente'][eu]; return dict(carga={b: n for b, n in (p.get('carga') or {}).items() if n}, lugar=p['lugar'], pv=p['pv'], cansaco=p['corpo'].get('cansaco', 0), fome=p['corpo'].get('fome', 0), paginas={k for k, x in (Z._m(p).get('caderno') or {}).items() if x}, fechadas={k for k, l in E['lugares'].items() if l.get('fechada')}, itens={k for k, x in E['itens']['itens'].items() if x.get('dono') == eu}, prata=p['moedas'], resto=sum(Z.resto(p).values()), temporal=Z._oc(E).get('elementos/temporal'))
def ev15(tudo=False):
    with leve(not tudo): _ev15(tudo)
def _ev15(tudo):
    """toda conta que cobra depois (a virada da noite, a espera, o sono, a viagem, o prazo que vence): a tela de antes diz o que se perde e como evitar; o comando em que cai conta, item a item, e para; e nada mais se perde calado"""
    import ato, estado, caderno, viagem, regiao
    E0, pid = mundo(2); p = rico(E0, pid, 'arcano', 4); p['carga'] = {'comida': 9, 'metal:1': 12, 'sal': 3}; p['pv'] = estado.pv_max(p); p['marca'].pop('caderno', None); E0['relogio']['bloco'] = 5; poe(E0, *caderno.aprende(E0, pid, 'comb/corte', 'uma página antiga'), *caderno.aprende(E0, pid, 'mat/chumbo-manso', 'a que a vila lhe ensinaria nesta mesma noite: seria ela a mais nova, e a conta não se veria'), *caderno.aprende(E0, pid, 'comb/resto', Z.pagina('resto'))); poe(E0, *Z.abre_as_que_sabe(E0, pid))
    lid = p['lugar']; ruim = []; feitos = []; anda = {}; via, viz = regiao.estradas(E0, lid)[0]; ermo = next(k for k in sorted(E0['lugares']) if E0['lugares'][k].get('tipo') == 'ermo' and lid in (E0['lugares'][k].get('vizinhos') or ())); amigo = next(k for k, x in sorted(E0['gente'].items()) if x.get('lugar') == lid and k != pid and x['estado'] == 'vivo' and pid in (x.get('lacos') or {})); P0 = pickle.dumps(E0)
    modos = {'espera': lambda E: ato.esperar(E, pid, 3), 'dorme': lambda E: ato.dormir(E, pid, 3, chao=True), 'trabalha': lambda E: ato.trabalhar(E, pid, 2), 'viaja': lambda E: viagem.ir(E, pid, viz)}
    def noite(E, modo='espera'):
        t = saiu(modos[modo], E); d = '\n'.join(__import__('catalogo').disse(E)); torto(E) and ruim.append((modo, 'valida', torto(E)[:1])); return t + '\n' + d
    # 1. as seis famílias, por onde o tempo passa
    for f, e in DE_FAM.items():
        for modo in modos if tudo or f == 'véu' else ('espera',):
            E = pickle.loads(P0); poe(E, ['pessoa', pid, 'marca.resto', 'poe', {e: 6}]); a = _tem15(E, pid); antes = '\n'.join(Z.voce(E)); r = '\n'.join(Z.retomar(E)); t = noite(E, modo); b = _tem15(E, pid); feitos.append((f, modo)); fim = t[t.find('À meia-noite'):]
            if 'PASSOU DA CONTA' not in antes or 'À meia-noite, dormindo ou não' not in antes or 'Antes disso, tira-se' not in antes or 'À meia-noite' not in r: ruim.append((f, modo, 'a tela de antes', antes[:200]))
            if t.count('À meia-noite') != 1 or modo != 'viaja' and 'PAROU: a meia-noite cobrou' not in t: ruim.append((f, modo, 'o ato não disse, ou não parou', t[-300:]))
            if b['resto']: ruim.append((f, modo, 'o resto ficou'))
            muda = [k for k in a if a[k] != b[k]]
            quer = {'véu': 'carga', 'fundo': 'fechadas', 'brejo': 'cansaco', 'brasa': 'pv', 'fado': 'paginas', 'céu': 'temporal'}[f] if (f, modo) != ('fundo', 'viaja') else 'cansaco'; quer in muda or ruim.append((f, modo, 'nada aconteceu', muda))
            if f == 'véu': [x in antes and x in fim or ruim.append((f, modo, 'calou', x)) for x in ('9 de comida', '12 de metal', '3 de sal')]; modo == 'viaja' or E['lugares'][b['lugar']]['nome'] in fim or ruim.append((f, modo, 'não disse aonde foi'))
            elif a['carga'] != b['carga']: ruim.append((f, modo, 'levou carga'))
            if f == 'brasa': (f"você, −{max(0, int(estado.pv_max(E['gente'][pid]) * .1))} de PV" in fim and '10% do PV' in antes) or ruim.append((f, modo, fim))
            if f == 'brejo': ('cansaço +3' in antes and 'cansaço +3' in fim) or ruim.append((f, modo, fim))
            if f == 'fundo' and modo == 'viaja': ('cansaço +3' in antes and 'cansaço +3' in fim) or ruim.append((f, modo, fim))
            elif f == 'fundo': (x := E['lugares'][next(iter(b['fechadas'] - a['fechadas']), via)]['nome']) in antes and x in fim or ruim.append((f, modo, fim))
            if f == 'fado': (len(a['paginas'] - b['paginas']) == 1 and 'página' in antes and 'página' in fim) or ruim.append((f, modo, a['paginas'] - b['paginas'], fim))
            any('meia-noite' in x for x in Z.mesa(E)) or ruim.append((f, modo, 'a mesa cala'))
    # 2. onde o véu não leva ninguém: na saída, preso; a carga se perde do mesmo jeito, e a tela o diz
    for w in ('saída', 'preso'):
        E = pickle.loads(P0); poe(E, ['pessoa', pid, 'marca.resto', 'poe', {'sombra': 6}]); E['gente'][pid]['marca'].update({'caca': dict(ermo=ermo, casa=lid, com=[], quer='caça', fase='anda')} if w == 'saída' else {'cativo': dict(onde=viz)}); antes = '\n'.join(Z.voce(E)); q(ato.passa, E, pid, 1, 'esperar'); d = '\n'.join(__import__('catalogo').disse(E)); p = E['gente'][pid]
        ('no mesmo lugar' in antes and '9 de comida' in antes and '9 de comida' in d and 'mesmo lugar' in d and not p['carga'] and p['lugar'] == lid) or ruim.append(('véu', w, antes[:300], d))
    # 3. o que não é do corpo dele: o de quem anda com ele, os que vencem, os que vazam
    ana = lambda E: E['gente'][pid]
    def _quente(E): poe(E, ['pessoa', pid, 'marca.el_quente', 'poe', dict(para=amigo, dia=E['relogio']['dia'])], ['pessoa', amigo, 'marca.resto', 'poe', {'fogo': 1}])
    def _peca(E, k, n=1): ids = []; [(poe(E, ['item', 'nasce', Z.peca(k, pid)]), ids.append(f"i{E['itens']['seq']:04d}")) for _ in range(n)]; return ids
    def _cheios(E): [poe(E, Z._poe_pc(E, i, cheio='fogo')) for i in _peca(E, 'prego-cego', 2)]
    def _estacas(E): ids = _peca(E, 'estaca', 4); poe(E, *[Z._poe_pc(E, i, posta=lid, de=pid) for i in ids], Z._poe(f'elementos/estaca/{lid}', dict(de=pid, ids=ids))); poe(E, ['item', ids[0], 'dono', 'poe', amigo])
    def _soleira(E): i, = _peca(E, 'soleira-gêmea'); poe(E, Z._poe_pc(E, i, posta=lid, de=pid)); poe(E, ['item', i, 'dono', 'poe', amigo])
    def _remendo(E): i = next(k for k, x in sorted(E['itens']['itens'].items()) if x.get('dono') == pid and x.get('dur')); poe(E, Z._poe(f'elementos/remendo/{i}', E['relogio']['dia']))
    hj = E0['relogio']['dia']; casos = {  # o que se arruma, o que a tela de antes diz (ou None: já se disse no comando que o fez), o que o comando da virada diz
        'o sal preto': (lambda E: poe(E, ['pessoa', pid, 'carga.sal preto', 'soma', 2], ['pessoa', pid, 'marca.el_preto', 'poe', dict(d=hj - 6, r={'fogo': 2})]), f'até o fim do Dia {hj}', 'voltaram 2 de resto'), 'os pregos': (_cheios, 'vazam 1 de resto por dia', 'mais 1 de resto'),
        'a brasa cheia': (lambda E: poe(E, ['pessoa', pid, 'marca.resto', 'poe', {'fogo': 4}]), 'come por dois', 'fome +1'), 'o brejo cheio': (lambda E: poe(E, ['pessoa', pid, 'marca.resto', 'poe', {'veneno': 4}]), 'estraga, 1 por dia', '1 de comida'),
        'o companheiro': (lambda E: poe(E, ['pessoa', amigo, 'marca.resto', 'poe', {'fogo': 30}], ['pessoa', amigo, 'casa', 'poe', ana(E).get('casa')]) if ana(E).get('casa') != E['gente'][amigo].get('casa') else poe(E, ['pessoa', amigo, 'marca.resto', 'poe', {'fogo': 30}]), E0['gente'][amigo]['nome'] + ' carrega 30', 'À meia-noite, o que ' + E0['gente'][amigo]['nome']),
        'a moeda quente': (_quente, None, 'descobriu'), 'a peça remendada': (_remendo, None, 'se desfez à meia-noite'), 'a raiz': (lambda E: poe(E, Z._poe(f'elementos/raiz/{lid}', dict(ate=hj, de=pid))), None, 'secou'), 'o carrapicho': (lambda E: poe(E, Z._poe('elementos/grudado', dict(quem='Fulano', id=None, lugar=lid, ate=hj, de=pid))), None, 'o rastro acabou'),
        'as estacas': (_estacas, None, 'caíram'), 'a soleira': (_soleira, None, 'soltou-se'), 'a parede': (lambda E: poe(E, ['lugar', via, 'fechada', 'poe', dict(por='a parede de terra', dia=hj)], Z._poe(f'elementos/muro/{via}', hj + 1)), None, 'abriu de novo'), 'o forro': (lambda E: poe(E, ['pessoa', pid, 'marca.el_forro', 'poe', hj]), None, 'forro')}
    so_ = ('os pregos', 'a brasa cheia', 'o companheiro'); levas = [[k] for k in casos] if tudo else [[k for k in casos if k not in (*so_, 'o brejo cheio')], *([k] for k in so_)]      # as que não se atrapalham vencem na mesma noite (o brejo cheio: o passo 4)
    for leva in levas:
        E = pickle.loads(P0); [casos[k][0](E) for k in leva]; antes = '\n'.join(Z.voce(E)); sf = estado.sorte_fixa
        if 'a moeda quente' in leva: estado.sorte_fixa = lambda E_, k: type('R', (), dict(random=lambda s: 0.0))() if 'quente' in k else sf(E_, k)
        try: t = noite(E); t2 = noite(E) if tudo or len(leva) > 1 else ''
        finally: estado.sorte_fixa = sf
        for nome in leva: _, dito, cai = casos[nome]; feitos.append(nome); (dito is None or dito in antes) and cai in t and not TORTA.search(antes + t) and (cai not in t2 or nome in (*so_[:2], 'o brejo cheio')) or ruim.append((nome, antes[:300], t[-600:], t2[-200:]))
    # 4. vários dias num comando só: uma linha, com a soma
    E = pickle.loads(P0); poe(E, ['pessoa', pid, 'marca.resto', 'poe', {'veneno': 4}]); q(ato.passa, E, pid, 18, 'esperar', para=False); d = '\n'.join(__import__('catalogo').disse(E)); '3 de comida' in d and d.count('Estragou') == 1 or ruim.append(('vários dias', d))
    # 5. o comando que não tem última linha conta-a ao sair, se gravou; e cala, se nada se gravou
    E = pickle.loads(P0); E['_novos'] = []; E['_disse'] = ['perdeu-se']; guarda = Z._FIM[:]; Z._FIM[:] = [E]; x1 = saiu(Z._ao_sair); E['_disse'] = ['perdeu-se']; E['_novos'] = [1]; x2 = saiu(Z._ao_sair); Z._FIM[:] = []; 'perdeu-se' in x1 and not x2 or ruim.append(('ao sair', x1, x2))
    diz(f'EV15 {len(feitos)} contas que caem fora da luta (as seis famílias por esperar, dormir, trabalhar e viajar; o sal, os pregos, a moeda, o remendo, o que vence): ditas antes, e contadas no comando em que caem', not ruim, ruim[:3])
    # 6. o número da tela é o do lance: mão menor, osso, nódoa, o que já havia
    ruim = []; n_ = 0
    for mao in (2, 4, 6, 8):
        for osso in (False, True):
            for nod in (False, True):
                for ja in ({}, {'fogo': 4}, {'passagem': 5}, {'espinho': 3}) if tudo or mao in (2, 8) else ({}, {'passagem': 5}):
                    S = cena([m('Ana', ('dobra',), mao=mao, id='x')], [g('Cai')], inicio='longe'); a, = nm(S, 'Ana'); a['el_corpo'] = [dict(ja), V.RESTO['corpo'] + mao // 2, ['véu'] if nod else []]; f_ = MG.falta_mao(a, 'dobra') > 0; t = Z._resto_diz(S, a, 'passagem', Z._resto_de(S, a, 'dobra', True if osso else None)); S['_lanca'] = dict(fonte=None, forcado=f_ or osso); Z._lancou(S, a, 'dobra', None); r = dict(S['el']['resto']['Ana']); r['passagem'] += nod
                    d, come = Z._junta(ja, r); tem = sum(d.values()); cb = a['el_corpo'][1]; n_ += 1; (int(t.split()[0]) == r['passagem'] and ('passa da conta' in t) == (tem > cb) and ('se come' in t) == bool(come) and (tem <= cb or f'({tem}, e aguenta {cb})' in t)) or ruim.append((mao, osso, nod, ja, t, r))
    E = pickle.loads(P0); poe(E, ['pessoa', pid, 'marca.resto', 'poe', {'sombra': 4}]); t = Z.custa_fora(E, pid, 'caminho-de-raiz'); 'passa da conta' in t and 'a carga toda' in t or ruim.append(('fora', t))
    diz(f'EV15 o resto que a tela diz ao lado da ordem é o que o lance deixa, em {n_} casos (mão 2 a 8, no osso, na nódoa, com o corpo cheio ou o contrário)', not ruim, ruim[:3])
    # 7. a dívida, em todo feitiço de pacto, novo ou velho
    import tabelas_magia_mundo as W
    ks = [k for k in T.FEITICOS if T.FEITICOS[k].get('de') == 'pacto' and T.FEITICOS[k]['grau'] in W.DIVIDA_GRAU]; b = dict(tradicao='pacto'); diz(f'EV15 os {len(ks)} feitiços de pacto que somam dívida a dizem, e quem não é do pacto não a paga', len(ks) > 8 and all(Z._divida_de(b, k) == W.DIVIDA_GRAU[T.FEITICOS[k]['grau']] and not Z._divida_de({}, k) for k in ks), ks[:3])


if __name__ == '__main__':
    import gc, importlib.util as iu; gc.collect(); gc.freeze(); gc.set_threshold(200000, 20, 100)      # a prova cria muito e guarda pouco: varrer menos vezes
    for x in ('tabelas_materiais', 'materiais_defeito'): iu.find_spec(x) or sys.modules.setdefault(x, None)      # as que outra área ainda vai trazer: procura-se no disco uma vez, e não a cada luta
    a = sys.argv[1:]; t0 = time.time(); c0 = time.process_time(); pt = next((int(x[7:]) for x in a if x.startswith('partes=')), 1); a = [x for x in a if not x.startswith('partes=')]
    if a[:1] == ['fundo']: fundo(partes=pt); sys.exit(0 if all(RES.values()) else 1)
    if a[:1] == ['mede']: mao = next((x for x in a if x in GR.MAOS), 'robo'); a = [x for x in a[1:] if x not in GR.MAOS]; n = int(a.pop(0)) if a and a[0].isdigit() else 400; s_ = int(a.pop(0)) if a and a[0].isdigit() else 11; sys.exit(0 if mede(n, a, mao, s_) else 1)
    import elementos_var as EV_; diz('EV16 o sinal do resto se diz a quem o carrega', EV_._em_voce('esquecem de pôr o prato dele') == 'Esquecem de pôr o seu prato')      # (variedade)
    for f in [globals()[x] for x in a if x.startswith('ev')] or (ev1, ev12, ev2, ev10, ev11, ev3, ev4, ev5, ev6, ev7, ev8, ev9, ev13, ev14, ev15): f()
    print(f'{sum(RES.values())} de {len(RES)} · {time.process_time() - c0:.0f} s de conta, {time.time() - t0:.0f} no relógio'); sys.exit(0 if all(RES.values()) else 1)
