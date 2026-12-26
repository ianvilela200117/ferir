#!/usr/bin/env python3
"""provas_lacos_var.py — A ETAPA DA VARIEDADE, área 14, parte 2: OS LAÇOS QUE DURAM (lacos_var.py, tabelas_lacos_var.py).      (variedade)

As metas, escritas ANTES de rodar:
  L1 A FARPA: 60 de prata em presentes não furam o piso dela; o jeito certo a tira num ato só; o meio, uma vez; três erros fecham a porta; tirada, a segunda do mesmo tipo nasce com 5; até 3 por pessoa.
  L2 A LETRA ATRASADA: a letra de um pedido, respondida dias depois, não apaga farpa nem gratidão nascida no meio.
  L3 A TRAIÇÃO: os sete motivos correm do começo ao fim, com turnos de 1, 2, 3 e 4 dias; o ato só vem depois de o TEXTO de dois sinais ter saído na MESA de turnos já fechados (lê-se a MESA, não o contador), por mais coisas que
     a MESA tenha para dizer; sem o personagem por perto, nunca, e 56 dias longe fecham o relógio sem contar como feita; leva uma coisa só; a saída para o relógio; 182 dias entre duas.
  L4 A TRÉGUA: sem porta, não há; com porta, começa, corre e pergunta; quem falha mostra antes, na MESA; a chance de falhar está na tela; o fim cumpre o que a letra diz.
  L5 OS FAVORES: os dezesseis se fazem, cada um muda o mundo como diz, e pedem troco; sem amizade, com farpa ou antes do prazo, não; a dívida cobrada não pede troco. O ladino só traz o que já foi do personagem, leva o tempo das estradas,
     e quem perde desconfia; o que está no palheiro volta também quando quem guardava morre.
  L6 O AMOR, O MESTRE, O RIVAL, O IRMÃO: do pedido ao fim; A LEI DOS VINTE: ninguém com menos de 20, ou sem idade escrita, entra em amor nenhum, nem nas notícias dos casais do
     mundo (um ano sobre a cópia do save). O pedido de casamento aceito vai até o fim, com o marco e sem ele. O rival mexe no mundo: a cópia fica à venda, mais barata, e o pedido que ele leva sai da mão do personagem.
  L7 O IRMÃO NA FRENTE: 2 contra 2, até +6; preso, não entra (0); feitiço e sopro não contam; o personagem que foge deixando um caído ganha a farpa.
  L8 UM ANO SEM O JOGADOR AGIR, com três amigos em casa: 0 a 1 traição (sempre com dois sinais vistos), 4 a 8 trocos (os vazamentos por ano: A8 do provas_alma.py), até 26 pedidos na caixa, prata constante, o mundo válido.
  L9 CALA: sem o marco, nada muda e nada se diz; o erro de uso sai limpo e não muda nada.
  L11 O RESTO DA VIDA: as seis provas do amor, pela caixa, com cada letra, cumpridas e faltadas: o que o sim promete se cobra; o ciúme; a mesa posta; o que o amigo morto deixa; o herdeiro recebe farpa e gratidão; o mestre que passou; a traição do mundo.
  L12 O QUE A MESA E A TELA DIZEM: num ano com cinco farpas em cinco pessoas, nenhuma linha se repete, a de quem esperou aparece uma vez por pessoa, e a mesma farpa em várias sai numa linha só; A PEÇA QUE ERA DELE, pelas linhas que o motor
     escreve: a comprada, achada, forjada e a tomada dele, sim; a vendida, dada, entregue, guardada para outro, e a de freguês que ele ajustou, gravou ou batizou, não; a trégua e o mestre de uma mulher, no feminino; o risco com número.
  L10 O PESO: a virada custa até 0,02 s por dia; os laços pesam até 2 KB por dia nos eventos... e a linha da MESA, até 250 bytes.

Nada é gravado no save. Uso: python3 provas_lacos_var.py (até 60 s)"""
import collections, contextlib, copy, io, json, os, pickle, random, re, secrets, shutil, sys, tempfile, time

RAIZ = os.path.dirname(os.path.abspath(__file__)); sys.dont_write_bytecode = True; sys.path.insert(0, RAIZ); os.chdir(RAIZ)
_TMP = tempfile.TemporaryDirectory(prefix='provas_lacos_var_'); os.environ['MOTOR10_MUNDO'] = _TMP.name
_R = random.Random(7); secrets.randbelow = lambda n: _R.randrange(n); secrets.choice = lambda x: _R.choice(x)
import estado, gera, cria, peso, gente, caixa, mercado, luta, regiao, itens, etapa_variedade, alma, lacos_var as L, tabelas_lacos_var as V, tabelas_lacos as TL, tabelas_mundo as M, ganchos as G
from pessoas import padrao, veste

ERROS = []; T0 = time.time()
def meta(n, ok, txt): print(('ok   ' if ok else 'FALHA'), n, txt, flush=True); ERROS.append(n) if not ok else None
def q(fn, *a, **k):
    with contextlib.redirect_stdout(io.StringIO()): return fn(*a, **k)
def sai(fn, *a):
    try: fn(*a); return None
    except SystemExit as x: return str(x)
def foto(E): return json.dumps({k: v for k, v in E.items() if k[0] != '_'}, sort_keys=True, default=str)

_E = q(gera.mundo, 1)[0]; q(cria.nasce, _E, 'humano', 2, 'fio', 'Prova'); q(peso.entrada, _E); _M = copy.deepcopy(_E)
q(etapa_variedade.entra, _M, frentes=())
estado.aplica(_M, 'mestre', [['pessoa', k, 'marca.alma', 'poe', a] for k, a in alma.batiza(_M).items()], texto='(segredo do Mestre) as almas')
for t, ef, tx, l in L.efeitos_entrada(_M): estado.aplica(_M, t, ef, onde=l, texto=tx)
EU = estado.eu(_M); _BYTES = {m: pickle.dumps(x) for m, x in ((True, _M), (False, _E))}      # a cópia por pickle: cinco vezes mais rápida


def mundo(marco=True): E = pickle.loads(_BYTES[marco]); estado.da_etapa_registra(E); return E
def dia(E, n=1, tudo=True):
    for _ in range(n):
        estado.aplica(E, 'tempo', [['relogio', 6]], texto='um dia'); q(caixa.virada, E); L.virada(E)
def gente_morre(E, k): ap(E, ['pessoa', k, 'estado', 'poe', 'morto']); return ' '.join(L.morto(E, k) or [])
def turno(E):
    """fecha o turno: o seguinte abre, e a MESA dele se lê. Devolve o TEXTO que o jogador lê"""
    E['turno'] = dict(E.get('turno') or {}, n=((E.get('turno') or {}).get('n') or 0) + 1); return '\n'.join(L.mesa(E))
def gentes(E, lid=None, papel=None, menos=()): lid = lid or E['gente'][EU]['lugar']; return [k for k, p in sorted(E['gente'].items()) if isinstance(p, dict) and p.get('estado') == 'vivo' and not p.get('jogador') and p.get('lugar') == lid and p.get('papel') != 'criança' and (papel is None or p.get('papel') == papel) and k not in menos and not gente._familia(E, EU, k)]
def ap(E, *ef): estado.aplica(E, 'mestre', list(ef), texto='(segredo do Mestre) da prova')
def af(E, k, a=None, r=None):
    x, y = gente.afeto(E, k, EU); ap(E, ['pessoa', k, f'afeto.{EU}', 'soma', dict(a=(a if a is not None else x) - x, r=(r if r is not None else y) - y)])
def rico(E, n=300): l = max((k for k in E['lugares'] if (E['lugares'][k].get('estoque') or {}).get('prata', 0) > n), key=lambda k: E['lugares'][k]['estoque']['prata']); ap(E, ['estoque', l, 'prata', 'soma', -n], ['pessoa', EU, 'moedas', 'soma', n])
def farpa(E, k, qual, p=3, **m): ap(E, *L.farpa_ef(E, k, qual, p, **m))
def cmd(E, *a): return alma.comando(E, list(a))      # pela porta do alma.py, como na mesa
def certo(E, k, qual): v = L.vinc(E, k); f = L._farpa(v, qual); return {x[0]: str(i) for i, x in enumerate(L._jeitos(E, k, f), 1)}
def aberto(E, k=None, tipo=None):
    for x, r in caixa.abertos(E):
        ks = [f[4].get('k') for z in r['efeitos'].values() for f in z if isinstance(f, list) and len(f) > 4 and str(f[2]).startswith('alma/letra/')]
        if ks and (tipo is None or ks[0] == tipo): return x, r
    return None, None
def responde(E, x, letra): return q(caixa.responde, E, x, letra)


def l1():
    ok = {}; E = mundo(); rico(E); k = gentes(E)[0]; af(E, k, 30, 0); farpa(E, k, 'palavra', 4)
    for _ in range(12): ap(E, ['pessoa', EU, 'moedas', 'soma', -5], ['pessoa', k, 'moedas', 'soma', 5], ['pessoa', k, f'afeto.{EU}', 'soma', L.piso(E, k, EU, dict(a=2, r=-4))])
    ok['60 de prata não furam o piso'] = gente.afeto(E, k, EU)[1] >= 4 * V.PISO; ok['a farpa ficou'] = len(L.vinc(E, k)['farpas']) == 1
    ok['pesa no pedido'] = (V.PEDIDO_FARPA, 'há uma farpa entre vocês') in L.na_conta(E, EU, k)
    ap(E, ['pessoa', EU, 'fama', 'soma', 3]); r = cmd(E, 'repara', k, certo(E, k, 'palavra')[0]); v = L.vinc(E, k); ok['o certo tira num ato'] = not v['farpas'] and gente.afeto(E, k, EU)[1] < 4 * V.PISO and 'se foi' in r
    farpa(E, k, 'palavra', 3); ok['a segunda nasce com 5'] = L.vinc(E, k)['farpas'][0]['p'] == 5
    E = mundo(); rico(E); k = gentes(E)[1]; farpa(E, k, 'vergonha', 3); c = certo(E, k, 'vergonha'); cmd(E, 'repara', k, c[1]); ok['o meio alivia 1'] = L.vinc(E, k)['farpas'][0]['p'] == 2; ok['o meio, uma vez'] = bool(sai(cmd, E, 'repara', k, c[1]))
    cmd(E, 'repara', k, c[2]); ok['no erro se aprende'] = 'vergonha' in L.vinc(E, k)['sei']; ok['o jeito errado fecha'] = bool(sai(cmd, E, 'repara', k, c[2]))
    for _ in range(2): estado.aplica(E, 'tempo', [['relogio', 6 * V.FECHA]], texto='dias'); cmd(E, 'repara', k, c[2])
    ok['três erros fecham'] = 'trégua' in (sai(cmd, E, 'repara', k, c[0]) or '')
    E = mundo(); k = gentes(E)[2]
    for f in ('palavra', 'vergonha', 'esperou', 'mentira'): farpa(E, k, f, 3)
    ok['até 3'] = len(L.vinc(E, k)['farpas']) == V.FARPA_MAX
    E = mundo(); k = gentes(E)[0]; ap(E, ['pessoa', k, 'memoria', 'junta', dict(dia=E['relogio']['dia'], de=EU, o_que='mentiu para mim', peso=-3)]); dia(E); ok['a memória vira farpa na virada'] = [f['k'] for f in L.vinc(E, k)['farpas']] == ['mentira']
    for f, (_, _, js, *_x) in V.FARPAS.items():      # todos os doze correm: o vencimento de cada uma
        E = mundo(); k = gentes(E)[3]; farpa(E, k, f, 4); estado.aplica(E, 'tempo', [['relogio', 6 * V.FARPAS[f][4]]], texto='dias'); dia(E, 16); v = L.vinc(E, k); ok[f'{f} vence'] = any(x.get('venceu') for x in v['farpas']) or f == 'mao_armada' and not v['farpas']; ok[f'{f} válido'] = not estado.valida(E)
    meta('L1', all(ok.values()), f"a farpa: {sum(ok.values())} de {len(ok)}" + ('' if all(ok.values()) else ' FALTOU: ' + ', '.join(k for k, v in ok.items() if not v)))


def l2():
    ok = {}; E = mundo(); k = gentes(E)[0]; v = L.vinc(E, k); v['favor'] = dict(ult=1, devo='favor_simples' if 'favor_simples' in V.TROCOS else sorted(V.TROCOS)[0], quando=1); ap(E, *L._grava(E, k, v)); dia(E, 1)
    n = 0
    while not aberto(E, tipo='troco')[0] and n < 12: dia(E); n += 1
    x, r = aberto(E, tipo='troco'); ok['o troco vem'] = bool(x); farpa(E, k, 'vergonha', 3); ap(E, *L.grato_ef(E, k, 3, 'salvou-me'))
    if x: dia(E, 3); responde(E, x, 'b'); dia(E, 1)
    v = L.vinc(E, k); ok['a farpa do meio ficou'] = 'vergonha' in [f['k'] for f in v['farpas']]; ok['a gratidão do meio ficou'] = (v['grato'] or {}).get('n') == 3; ok['a negada fez a sua'] = 'palavra' in [f['k'] for f in v['farpas']]
    meta('L2', all(ok.values()), f'a letra atrasada: {ok}')


def l3():
    ok = {}; n_ = collections.Counter(); lido_ = {}
    for m in V.TRAICAO:
        E = mundo(); rico(E, 100); k = gentes(E)[0]; af(E, k, 75, 0); ap(E, ['pessoa', EU, f'lacos.{k}', 'poe', 'jurado'], ['pessoa', k, f'lacos.{EU}', 'poe', 'jurado'], ['pessoa', EU, 'fama', 'soma', 4]); estado.aplica(E, 'tempo', [['relogio', 6 * 70]], texto='dias'); p = mercado.prata_do_mundo(E)
        ok[f'{m} abre'] = L._abre_trai(E, EU, k, m) or L._abre_trai(E, EU, k, m); a = E['gente'][EU]; antes = (a.get('moedas', 0), a.get('fama') or 0, sum(1 for i in E['itens']['itens'].values() if i.get('dono') == EU)); feito = None
        passo = 1 + len(n_) % 4; ditos = {}; mesas = [turno(E)]; d0 = E['relogio']['dia']      # turnos de 1, 2, 3 e 4 dias; num deles, outras linhas dos laços disputam a MESA todo dia
        for d in range(200):
            dia(E); [ditos.setdefault(x['s']['i'], L._dita(x)) for x in L._fila(E) if (x.get('s') or {}).get('q') == 'trai']; F = E['mundo']['oculto'].get('alma/trai_feitas')
            if F: feito = F[-1]; break
            if passo > 2 and d % 2: ap(E, *L._linha(E, f'o cão da casa {d} latiu a noite inteira, e ninguém na rua soube dizer por que o cão latia tanto'))
            if (d + 1) % passo == 0: mesas.append(turno(E))
        lidos = sum(any(t in x for x in mesas) for t in ditos.values()); ok[f'{m} os sinais na MESA'] = lidos >= 2 and bool(feito) and feito['vistos'] <= lidos; lido_[m] = lidos
        a = E['gente'][EU]; dep = (a.get('moedas', 0), a.get('fama') or 0, sum(1 for i in E['itens']['itens'].values() if i.get('dono') == EU)); perdas = sum(x > y for x, y in zip(antes, dep)); n_[m] = E['relogio']['dia'] - d0
        ok[f'{m} com dois sinais'] = bool(feito) and feito['vistos'] >= V.TRAI_VISTOS; ok[f'{m} uma perda'] = perdas <= 1; ok[f'{m} prata'] = mercado.prata_do_mundo(E) == p and not estado.valida(E)
        x = None
        for d in range(90):
            estado.aplica(E, 'tempo', [['relogio', 6]], texto='um dia'); dia(E); x, r = aberto(E, tipo='depois')
            if x: break
        ok[f'{m} o depois'] = bool(x)
        if x: responde(E, x, 'abc'[len(n_) % 3]); dia(E); ok[f'{m} o fim'] = 'traiu' not in L.vinc(E, k)['x'] and not estado.valida(E)
        ok[f'{m} 182 dias'] = not L._pode_abrir(E, EU, gentes(E)[1])
    E = mundo(); k = gentes(E)[0]; estado.aplica(E, 'tempo', [['relogio', 6 * 70]], texto='dias'); L._abre_trai(E, EU, k, 'preso_na_divida') or L._abre_trai(E, EU, k, 'preso_na_divida'); o = next(l for l in regiao.povoados(E) if l != E['gente'][EU]['lugar']); ap(E, ['pessoa', k, 'lugar', 'poe', o])
    for _ in range(16): dia(E, 3); turno(E)
    ok['longe, nunca'] = not E['mundo']['oculto'].get('alma/trai_feitas') and not E['mundo']['oculto']['alma/trai']['vistos'] and not any(x.get('s') for x in L._fila(E)); F = pickle.loads(pickle.dumps(E)); estado.da_etapa_registra(F)
    for _ in range(4): dia(F, 3); turno(F)
    o_ = F['mundo']['oculto']; ok['56 dias longe fecham'] = not o_.get('alma/trai') and not o_.get('alma/trai_feitas') and L._pode_abrir(F, EU, gentes(F)[0]) and not estado.valida(F)
    ap(E, ['pessoa', k, 'lugar', 'poe', E['gente'][EU]['lugar']]); r = cmd(E, 'sonda', k, 'pergunta', 'ganhou'); ok['a sonda acha'] = V.TRAICAO['preso_na_divida'][1] in r; L.saida(E, EU, k, 'pagou a minha dívida')
    for _ in range(20): dia(E, 3); turno(E)
    ok['a saída para'] = not E['mundo']['oculto'].get('alma/trai') and not E['mundo']['oculto'].get('alma/trai_feitas')
    E = mundo(); k = gentes(E)[0]; r = cmd(E, 'sonda', k, 'pergunta', 'ganhou'); ok['o inocente se fere'] = any(m['peso'] == -1 for m in E['gente'][k]['memoria']) and 'saída' not in r
    meta('L3', all(ok.values()), f"os sete motivos: {sum(ok.values())} de {len(ok)}; dias até o ato {dict(n_)}; sinais lidos na MESA antes dele {lido_}" + ('' if all(ok.values()) else ' FALTOU: ' + ', '.join(k for k, v in ok.items() if not v)))


def l4():
    ok = {}; fins = collections.Counter(); falhou = 0
    for s in range(16):
        E = mundo(); rico(E, 40); k = gentes(E)[s % 5]; af(E, k, 0, 70)
        if s == 0: ok['sem porta não há'] = 'Não há porta' in cmd(E, 'tregua', k, 'sim')
        estado.aplica(E, 'tempo', [['relogio', 6 * (1 + s)]], texto='dias'); ap(E, *L.porta_ef(E, k, 'poupado')); t = cmd(E, 'tregua', k, 'dias=14'); ok['a chance na tela'] = ok.get('a chance na tela', True) and f'{L._falha(E, k):.0%}' in t; cmd(E, 'tregua', k, 'dias=14', 'sim'); ok['começa'] = L.vinc(E, k)['t'] == 'tregua'; f = L.vinc(E, k)['x']['falha']; x = None; gestos = set(); lido = ''
        for d in range(60):
            dia(E); gestos |= {L._dita(y) for y in L._fila(E) if (y.get('s') or {}).get('q') == 'tregua'}; lido += turno(E) if d % 3 == 2 else ''; v = L.vinc(E, k); x, r = aberto(E, tipo='tregua')
            if x or v['t'] is None: break
        if f and not x: falhou += 1; ok['quem falha mostrou antes'] = ok.get('quem falha mostrou antes', True) and any(g in lido for g in gestos); ok['a falha é inimizade'] = (E['gente'][k].get('lacos') or {}).get(EU) == 'inimigo'
        if x: l = 'abc'[s % 3] if 'abc'[s % 3] in r['opcoes'] else 'c'; responde(E, x, l); dia(E); fins[l] += 1; a, rr = gente.afeto(E, k, EU); ok[f'fim {l}'] = (rr <= V.PERDAO_R if l in 'ab' else rr < 60) and L.vinc(E, k)['t'] is None and ((E['gente'][k].get('lacos') or {}).get(EU) == 'jurado') == (l == 'b')
        ok[f'válido {s}'] = not estado.valida(E)
    meta('L4', all(ok.values()) and len(fins) >= 2 and falhou, f"a trégua: fins {dict(fins)}, falhas {falhou}" + ('' if all(ok.values()) else ' FALTOU: ' + ', '.join(k for k, v in ok.items() if not v)))


def l5():
    ok = {}; feitos = []
    for papel, fv in sorted(V.DE_PAPEL.items(), key=lambda x: (x[1], x[0])):
        if fv in feitos: continue
        E = mundo(); rico(E, 100); aqui = E['gente'][EU]['lugar']; k = gentes(E)[0]; outro = gentes(E, menos=(k,))[0]; ap(E, ['pessoa', k, 'papel', 'poe', papel]) if E['gente'][k]['papel'] != papel else None; af(E, k, 50, 0)
        minha = next((i for i, it in sorted(E['itens']['itens'].items()) if it.get('dono') == EU and it.get('tipo') in ('arma', 'armadura', 'escudo')), None)
        if fv == 'traz_de_volta':
            ap(E, *([['item', minha, 'uso', 'poe', None]] if E['itens']['itens'][minha].get('uso') else []), ['item', minha, 'dono', 'poe', outro]); m_ = E['itens']['itens'][minha]; h_ = (m_.get('feito_por'), m_.get('historia')); m_['feito_por'] = None; m_['historia'] = []
            ok['o ladino não rouba o alheio'] = 'nunca foi sua' in (sai(cmd, E, 'favor', k, f'peca={minha}') or ''); m_['feito_por'], m_['historia'] = EU, h_[1]
        if fv == 'le_a_magoa': farpa(E, outro, 'palavra', 3)
        if fv == 'sem_soldo': E['gente'][k]['maestria']['espada'] = 4
        nid = next(iter(E['mundo'].get('noticias') or {}), None)
        if fv in ('memoria_certa', 'minha_versao'):
            import noticias; ef = noticias.nova(E, aqui, f"{E['gente'][EU]['nome']} matou a sós um javali no Matagal", 1, (), False); nid = ef[1][2] if len(ef) > 1 else ef[0][2]; estado.aplica(E, 'noticia', ef, texto='da prova')
        bem = next((b for b, n in sorted(E['lugares'][aqui]['estoque'].items()) if b != 'prata' and n >= 5 and b in M.BENS), 'comida'); erm = next((x for x, l in sorted(E['lugares'].items()) if l.get('tipo') == 'ermo'), '')
        arg = {'ronda': [f'em={regiao.estradas(E, aqui)[0][0]}'], 'fundo_da_loja': [f'bem={bem}', 'n=2'], 'memoria_certa': [f'noticia={nid}'], 'minha_versao': [f'noticia={nid}', 'de=maior'], 'pergunta_no_altar': [f'a={outro}', 'foi você?'], 'trilha': [f'em={erm}'], 'olho_sem_paga': [f'peca={minha}'],
               'traz_de_volta': [f'peca={minha}'], 'sem_soldo': ['dias=2'], 'palheiro': [f'peca={minha}'], 'olho_de_rua': [f'a={outro}'], 'le_a_magoa': [f'a={outro}']}.get(fv, []); p = mercado.prata_do_mundo(E); r = None
        try: r = q(cmd, E, 'favor', k, *arg)
        except SystemExit as x: r = 'SAIU ' + str(x)
        if fv == 'olho_sem_paga' and 'não vê nada' in r: feitos.append(fv); continue      # a peça comum não tem essência: a recusa é a resposta certa (o "?" de verdade é da área 1)
        feitos.append(fv); v = L.vinc(E, k); ok[fv] = 'SAIU' not in r and bool(v['favor'].get('devo')); ok[fv] or print('   ', fv, papel, r)
        if fv == 'fundo_da_loja': ok['busca'] = 'preço do dia' in cmd(E, 'favor', k, 'busca')
        if fv == 'le_a_magoa': ok['lida'] = 'palavra' in L.vinc(E, outro)['sei']
        ok[f'{fv}: outro, só depois'] = bool(sai(cmd, E, 'favor', k, *(arg or ['x']))); dia(E, 8); estado.aplica(E, 'tempo', [['relogio', 6 * 20]], texto='dias'); dia(E, 1)
        if fv == 'traz_de_volta':
            import regiao as Rg; certo_ = E['itens']['itens'][minha]['dono'] == EU; sentiu = any('sumiu da minha casa' in m['o_que'] for m in E['gente'][outro].get('memoria') or []); ok['quem perde desconfia'] = certo_ == sentiu; ok['a chance está dita'] = '% de ser com' in r; dv = set()
            for s in range(12):      # de longe: leva o tempo das estradas; e, nas doze, há a que dá certo e a que não
                F = mundo(); F['relogio']['semente'] = s + 1; F['itens']['itens'][minha].update(feito_por=EU); F['itens']['itens'][minha].pop('uso', None); lg = max(regiao.saltos(F, aqui, so_abertas=False).items(), key=lambda t: (t[1] if F['lugares'][t[0]].get('tipo') in M.POVOADOS else 0, t[0])); x_ = gentes(F, lg[0])[0]; k_ = gentes(F)[0]; F['gente'][k_]['papel'] = 'ladino'; af(F, k_, 50, 0); ap(F, ['item', minha, 'dono', 'poe', x_]); t_ = cmd(F, 'favor', k_, f'peca={minha}'); n_ = V.TRAZ[3] + V.TRAZ_ESTRADA * lg[1]
                dia(F, n_ - 1); cedo = F['itens']['itens'][minha]['dono']; dia(F, 2); fim_ = F['itens']['itens'][minha]['dono'] == EU; dv.add(fim_); ok['a distância conta'] = ok.get('a distância conta', True) and f'{n_} dias' in t_ and cedo == x_ and lg[1] >= 1 and any('sumiu da minha casa' in m['o_que'] for m in F['gente'][x_].get('memoria') or []) is fim_ and not estado.valida(F)
            ok['ora sim, ora não'] = dv == {True, False}
            F = mundo(); F['itens']['itens'][minha].update(feito_por=EU); F['itens']['itens'][minha].pop('uso', None); a_, b_ = gentes(F)[:2]; F['gente'][a_]['papel'] = 'ladino'; af(F, a_, 50, 0); ap(F, ['item', minha, 'dono', 'poe', b_]); cmd(F, 'favor', a_, f'peca={minha}'); ap(F, ['item', minha, 'dono', 'poe', gentes(F)[2]]); dia(F, 9); ok['a que já mudou de mão, ele não acha'] = F['itens']['itens'][minha]['dono'] == gentes(F)[2] and 'voltou sem' in ' '.join(x['t'] for x in L._fila(F))
        if fv == 'palheiro':
            for perto in (True, False):      # quem guardava morre: ali, a peça volta; longe, a MESA diz onde ficou
                F = mundo(); F['itens']['itens'][minha].pop('uso', None); k_ = gentes(F)[0]; F['gente'][k_]['papel'] = papel; af(F, k_, 50, 0); cmd(F, 'favor', k_, f'peca={minha}'); guardou = F['itens']['itens'][minha]['dono'] == k_
                if not perto: ap(F, ['pessoa', EU, 'lugar', 'poe', next(l for l in regiao.povoados(F) if l != aqui)])
                diz_ = q(gente_morre, F, k_) if perto else (q(gente_morre, F, k_), turno(F))[1]; it_ = F['itens']['itens'][minha]; ok[f"morto quem guardava, {'ali' if perto else 'longe'}"] = guardou and it_['nome'] in diz_ and ((it_['dono'] == EU) if perto else (it_['dono'] != EU and F['lugares'][aqui]['nome'] in diz_)) and not estado.valida(F)
        if fv == 'palheiro': ok['voltou do palheiro'] = E['itens']['itens'][minha]['dono'] == EU
        if fv == 'carta_de_nome': ok['a carta venceu'] = not E['mundo']['oculto'].get('alma/carta')
        ok[f'{fv} válido'] = mercado.prata_do_mundo(E) == p and not estado.valida(E)
    ok['os dezesseis'] = set(feitos) == set(V.FAVORES)
    E = mundo(); k = next(x for x in gentes(E) if L._papel_favor(E, x)); ok['sem amizade'] = 'amigo' in (sai(cmd, E, 'favor', k, 'x') or ''); af(E, k, 68, 0); farpa(E, k, 'vergonha', 3); ok['com farpa'] = 'repara' in (sai(cmd, E, 'favor', k, 'x') or '')
    E = mundo(); k = gentes(E)[0]; ap(E, *([['pessoa', k, 'papel', 'poe', 'ladino']] if E['gente'][k]['papel'] != 'ladino' else []), *L.grato_ef(E, k, 3, 'salvou-me')); fv = L._papel_favor(E, k); o = gentes(E, menos=(k,))[0]
    minha = next(i for i, it in sorted(E['itens']['itens'].items()) if it.get('dono') == EU and it.get('tipo') == 'arma'); E['itens']['itens'][minha]['feito_por'] = EU; ap(E, *([['item', minha, 'uso', 'poe', None]] if E['itens']['itens'][minha].get('uso') else []), ['item', minha, 'dono', 'poe', o]); cmd(E, 'cobra', k, f'peca={minha}'); v = L.vinc(E, k); ok['cobrar zera, sem troco'] = not v['grato'] and not v['favor'].get('devo'); cmd(E, 'cobra', k, 'x'); ok['cobrar duas vezes fere'] = [f['k'] for f in L.vinc(E, k)['farpas']] == ['palavra']
    E = mundo(); k = gentes(E)[0]; ap(E, *L.grato_ef(E, k, 3, 'salvou-me')); cmd(E, 'perdoa', k); ok['perdoar'] = not L.vinc(E, k)['grato']
    for tk in V.TROCOS:
        E = mundo(); rico(E, 60); k = gentes(E)[0]; af(E, k, 50, 0); ap(E, ['pessoa', EU, 'carga.remédio', 'soma', 1], ['pessoa', EU, 'carga.metal:0', 'soma', 1]); v = L.vinc(E, k); v['favor'] = dict(ult=1, devo=tk, quando=1); ap(E, *L._grava(E, k, v)); x = None; p = mercado.prata_do_mundo(E)
        for _ in range(10):
            dia(E); x, r = aberto(E, tipo='troco')
            if x: break
        if x: responde(E, x, 'a'); dia(E, 2); estado.aplica(E, 'tempo', [['relogio', 6 * 57]], texto='dias'); dia(E, 1)
        ok[f'troco {tk}'] = bool(x) and mercado.prata_do_mundo(E) == p and not estado.valida(E) and not any(f['k'] == 'palavra' for f in L.vinc(E, k)['farpas'])
    meta('L5', all(ok.values()), f"os favores e os trocos: {sum(ok.values())} de {len(ok)}" + ('' if all(ok.values()) else ' FALTOU: ' + ', '.join(k for k, v in ok.items() if not v)))


def l6():
    ok = {}; E = mundo(); rico(E, 100); eu = E['gente'][EU]; eu['idade'] = 30; k = gentes(E)[0]; q_ = E['gente'][k]
    for a, espera in ((None, False), (19, False), (20, True)):
        q_['idade'] = a; q_['lacos'] = {}; ok[f'lei dos vinte: {a}'] = L._pode_amar(E, EU, k) is espera
    eu['idade'] = 19; ok['lei dos vinte: o personagem'] = not L._pode_amar(E, EU, k); eu['idade'] = 30; ok['CORTE_IDADE'] = TL.CORTE_IDADE == 20
    q_['idade'] = 19; af(E, k, 80, 0); dia(E, 70); ok['nem o amor mudo'] = not L.vinc(E, k)['x'].get('ama')
    n = 0
    for s in range(24):
        F = mundo(); F['relogio']['semente'] = s + 1; F['gente'][EU]['idade'] = 30; k = gentes(F)[0]; F['gente'][k].update(idade=28, lacos={}); af(F, k, 80, 0); F['relogio']['dia'] += (7 - (F['relogio']['dia'] - 1) % 7) % 7; L._amor_mudo(F, EU); n += bool(L.vinc(F, k)['x'].get('ama'))
        if L.vinc(F, k)['x'].get('ama'): U = F
    mudo = n; ok['o amor mudo, 1 em 6'] = 1 <= n <= 9; k = gentes(U)[0]; cmd(U, 'ama', k, 'sim'); ok['o sim abre a corte'] = k in U['gente'][EU]['marca']['corte'] and not estado.valida(U)
    E = mundo(); rico(E, 100); k = next(x for x in gentes(E) if L._oficio(E, x) and (E['gente'][x].get('maestria') or {}).get(L._oficio(E, x), 0) > (E['gente'][EU].get('maestria') or {}).get(L._oficio(E, x), 0)); af(E, k, 50, 0); cmd(E, 'mestre', k, 'ganhou'); ok['tem mestre'] = L.mestre_de(E) == k; ok['um por vez'] = bool(sai(cmd, E, 'mestre', gentes(E, menos=(k,))[0], 'ganhou')); of = L._oficio(E, k)
    ap(E, ['pessoa', EU, 'fama', 'soma', 6]); g = []
    for i in range(4):
        E['relogio']['dia'] += V.MESTRE_CADA; c = V.COBRANCAS[L.vinc(E, k)['x']['cob'][i]][1]; pc = next((j for j, it in sorted(E['itens']['itens'].items()) if it.get('dono') == EU), None)
        if c.get('bem'): ap(E, ['pessoa', EU, f"carga.{c['bem'][0]}", 'soma', c['bem'][1]])
        try: q(cmd, E, 'mestre', k, 'paga', 'feito', *([f'peca={pc}'] if c.get('peca') else []))
        except SystemExit as x: print('    mestre', L.vinc(E, k)['x']['cob'][i], x)
        g.append(L.vinc(E, k)['g'])
    ok['quatro degraus'] = g == [1, 2, 3, 4]; ok['a chave do ofício'] = f'caminho:{of}' in (E['gente'][EU]['marca'].get('segredos') or []); ok['mestre válido'] = not estado.valida(E)
    for letra in 'abc':      # o rival, do começo ao fim, com a mesma letra sempre
        E = mundo(); rico(E, 100); k = gentes(E)[0]; v = L.vinc(E, k); v.update(t='rival', g=0, d=1); v['x']['ato'] = -99; ap(E, *L._grava(E, k, v)); i0 = next(j for j, it in sorted(E['itens']['itens'].items()) if it.get('dono') == EU and it.get('tipo') == 'arma'); it = E['itens']['itens'][i0]; it.update(feito_por=EU); it.pop('uso', None); atos = []; fr = gentes(E, menos=(k,))[0]; lid = E['gente'][EU]['lugar']; E['lugares'][lid]['estoque']['metal:0'] = 20
        ap(E, ['pessoa', fr, 'moedas', 'soma', 30 - E['gente'][fr].get('moedas', 0)], ['pessoa', k, 'moedas', 'soma', 40], ['pessoa', EU, 'marca.missoes', 'poe', {fr: dict(tipo='fera', alvo='lobo', n=1, ate=9999, paga=25, dia=1)}]); p = mercado.prata_do_mundo(E); ped = None
        for _ in range(60):
            estado.aplica(E, 'tempo', [['relogio', 6 * 4]], texto='dias'); dia(E); x, r = aberto(E, tipo='rival')
            if not x: continue
            ato = next(f[4]['ato'] for f in r['efeitos']['a'] if str(f[2]).startswith('alma/letra')); atos.append(ato); l = letra if letra in r['opcoes'] else 'b' if 'b' in r['opcoes'] else 'c'; c = E['mundo']['oculto'].get('alma/copia')
            if ato == 'copia':
                i = E['itens']['itens'][c['item']]; bom = (i['onde'], i.get('dono'), i.get('feito_por')) == (lid, None, k) and i['nome'] in r['pede'] and mercado.preco_peca_em(E, lid, i) <= -(-0.81 * mercado.preco_peca_em(E, lid, dict(i, id='x')) // 1); responde(E, x, l); dia(E); z = E['itens']['itens'].get(c['item'])
                ok[f'a cópia à venda, {letra}'] = bom and not E['mundo']['oculto'].get('alma/copia') and ((z is None or z.get('estado') == 'sumido' or z.get('fim')) if letra == 'c' else z.get('dono') == k)
            elif ato == 'passa':
                bk = E['gente'][k]['moedas']; ok['a disputa diz a chance'] = f'{V.DISPUTA:.0%}' in r['opcoes']['b'] and E['gente'][fr]['nome'] in r['pede']; responde(E, x, l); dia(E); ficou = fr in E['gente'][EU]['marca']['missoes']; ok[f'o pedido, {letra}'] = {'a': not ficou and E['gente'][k]['moedas'] > bk, 'b': ficou or E['gente'][k]['moedas'] > bk, 'c': ficou}[letra]
            else: responde(E, x, l); dia(E)
        v = L.vinc(E, k); ok[f'rival {letra}'] = atos == list(V.ATOS)[:4] and (v['g'] == 5 or v['t'] is None or v['g'] == 4) and mercado.prata_do_mundo(E) == p and not estado.valida(E); ok[f'rival {letra}'] or print('    rival', letra, atos, v['g'], v['t'], estado.valida(E)[:2])
    E = mundo(); k = gentes(E)[0]; v = L.vinc(E, k); v.update(t='rival', g=2, d=1); v['x']['ato'] = -99; ap(E, *L._grava(E, k, v)); dia(E, 30); ok['sem pedido aberto, não há o que levar'] = not aberto(E, tipo='rival')[0]
    for marco in (True, False):      # o casamento, do pedido à festa: com a etapa e sem ela
        fez = recusou = 0
        for s in range(12):
            E = mundo(marco); rico(E, 100); E['relogio']['semente'] = s + 1; k = gentes(E)[0]; E['gente'][EU].update(idade=30, lacos={}); E['gente'][k].update(idade=28, lacos={}); af(E, k, 95, 0); ap(E, ['pessoa', EU, 'marca.corte', 'poe', {k: E['relogio']['dia']}]); p = mercado.prata_do_mundo(E); t = q(gente.pede, E, EU, k)
            if 'diz que não' in t: recusou += 1; continue
            fez += 1; n = max((x for x in E['mundo']['noticias'].values()), key=lambda x: ('se casam' in x['texto'], x['dia'])); ok[f"o casamento {'com' if marco else 'sem'} o marco"] = gente.conjuge(E, EU) == k and gente.conjuge(E, k) == EU and 'se casam' in n['texto'] and (not marco or ((n.get('f') or {}).get('quem'), (n.get('f') or {}).get('com')) == (EU, k)) and mercado.prata_do_mundo(E) == p and not estado.valida(E)
        ok[f"houve sim {'com' if marco else 'sem'} o marco"] = fez > 0
    E = mundo(); k = gentes(E)[0]; af(E, k, 90, 0); ok['irmão pede o feito'] = 'feito' in (sai(cmd, E, 'irmao', k) or ''); cmd(E, 'irmao', k, 'salvou-me no rio'); ok['irmão'] = L.irmao(E, k) and E['gente'][EU]['lacos'][k] == 'jurado' and not estado.valida(E)
    for l in 'ab':
        F = pickle.loads(pickle.dumps(E)); estado.da_etapa_registra(F); rico(F, 50); estado.aplica(F, 'tempo', [['relogio', 6 * 281]], texto='dias'); p = mercado.prata_do_mundo(F); x = None
        for _ in range(15):
            dia(F); x, r = aberto(F, tipo='irmao')
            if x: break
        if x: responde(F, x, l); dia(F)
        ok[f'o pedido do irmão {l}'] = bool(x) and L.irmao(F, k) is (l == 'a') and mercado.prata_do_mundo(F) == p and not estado.valida(F)
    E = mundo(); lados = [k for k in gentes(E)[:2]]; antes = foto(E); [E['gente'][k].update(idade=30, lacos={}) for k in lados]
    for a, b in zip(lados, lados[::-1]): ap(E, ['pessoa', a, f'lacos.{b}', 'poe', 'cônjuge'])
    for i in range(6): E['relogio']['dia'] += 1; L._casais(E, EU)
    ok['os casais do mundo'] = foto(E) != antes and not estado.valida(E)
    lei, quantas, novos = casais_do_save(); ok['a lei dos vinte nos casais do save'] = not lei and quantas > 0
    meta('L6', all(ok.values()), f"amor, mestre, rival, irmão: {sum(ok.values())} de {len(ok)} (amor mudo em {mudo} de 24; {quantas} notícias de casal em dois anos, {len(lei)} fora da lei, com {novos} casais que não podiam entrar)" + ('' if all(ok.values()) else ' FALTOU: ' + ', '.join(k for k, v in ok.items() if not v)))


def casais_do_save():
    """um ano dos casais do mundo na cópia do save (se há save), e no mundo de prova com um casal de 19: (as notícias que ferem a lei, quantas houve, os casais fora da lei que o save tem)"""
    M_ = os.path.join(RAIZ, 'mundo'); Es = []
    if os.path.exists(os.path.join(M_, 'gente.json')):
        for f in ('gente', 'itens', 'lugares', 'mundo', 'relogio', 'turno'):
            if os.path.exists(os.path.join(M_, f + '.json')): shutil.copy(os.path.join(M_, f + '.json'), _TMP.name)
        E = q(estado.carrega); q(etapa_variedade.entra, E, frentes=()) if not G.vale(E) else None; Es.append(E)
    E = mundo(); a, b, c, d = gentes(E)[:4]; [E['gente'][x].update(lacos={}, idade=i) for x, i in ((a, 19), (b, 24), (c, 30), (d, 33))]; [ap(E, ['pessoa', x, f'lacos.{y}', 'poe', 'cônjuge']) for x, y in ((a, b), (b, a), (c, d), (d, c))]; Es.append(E); mau = []; n = 0; fora = set()
    for E in Es:
        eu = estado.eu(E); id_ = lambda k: E['gente'][k].get('idade') if isinstance(E['gente'][k].get('idade'), int) else 0
        fora |= {tuple(sorted((a, b))) for a, p in E['gente'].items() if isinstance(p, dict) for b, t in (p.get('lacos') or {}).items() if t == 'cônjuge' and b in E['gente'] and (min(id_(a), id_(b)) < 20 or abs(id_(a) - id_(b)) >= 18)}
        for _ in range(364):
            E['relogio']['dia'] += 1; j = len(E.get('_novos') or []); L._casais(E, eu)
            for e in (E.get('_novos') or [])[j:]:
                ks = [k for k in e.get('quem') or [] if k in E['gente']]; n += 1; mau += [e['texto']] if min(map(id_, ks), default=0) < 20 or max(map(id_, ks)) - min(map(id_, ks)) >= 18 else []
    return mau, n, len(fora)


def _P(nm, irm=None):
    p = veste(padrao(nm, 50), arma=('espada', 2), armadura=('malha', 2), escudo=2)
    if irm: p['irmao'] = [irm]; p['da_var'] = ['irmao']
    return p


def l7(n=300):
    ok = {}; ent = 0; r = {}
    for com in (0, 1): _R.seed(11); r[com] = luta.duelos(lambda: [_P('A1', com and 'A2'), _P('A2', com and 'A1')], lambda: [_P('B1'), _P('B2')], n, var=True)[0]
    d = r[1] - r[0]
    for _ in range(40):
        S = luta.nova([_P('A1', 'A2'), _P('A2', 'A1')], [_P('B1'), _P('B2')], quieto=True, var=True)
        for f in S['L']: f['preso'] = f['lado'] == 'A'
        luta.corre(S); ent += len(S.get('alma_irmao') or [])
    ok['preso, não entra'] = ent == 0; ok['até +6 (com 3 de folga do dado)'] = d <= 9; S = luta.nova([_P('A1', 'A2'), _P('A2', 'A1')], [_P('B1')], quieto=True, var=True); a1, a2, b = S['L']; a1['x'] = a2['x'] = 0; a1['pv'] = -5
    L._nota_golpe(9, S, b, a1, dict(golpe='sopro')); ok['o sopro não conta'] = not L._entra_na_frente(S, a1, 9); L._nota_golpe(9, S, b, a1, b['arma']); v0 = a2['pv']; ok['entra'] = L._entra_na_frente(S, a1, 9) is True and a1['pv'] == 1 and a2['pv'] == v0 - 9; L._nota_golpe(9, S, b, a1, b['arma']); ok['uma vez por luta'] = not L._entra_na_frente(S, a1, 9)
    E = mundo(); k, z = gentes(E)[:2]; S = dict(L=[dict(nome='P', id=EU, lado='A', estado='fugiu'), dict(nome='K', id=k, lado='A', estado='caido'), dict(nome='Z', id=z, lado='B', estado='caido')], poupou=[(EU, 'Z')])
    for f in S['L']: ap(E, *(L._da_luta(E, S, f, f['id'], []) or [['mundo', 'oculto', 'da_prova', 'poe', 1]]))
    ok['quem fugiu largou'] = [f['k'] for f in L.vinc(E, k)['farpas']] == ['largou']; ok['o poupado abre a porta'] = 'poupado' in L.vinc(E, z)['x'].get('portas', []); ok['a farpa largada tira coragem'] = L._largado(dict(L=[dict(id=EU, lado='A'), (f := dict(deixado=EU, lado='A'))]), f, 'coragem') == V.LARGOU_MEDO
    meta('L7', all(ok.values()), f'o irmão na frente, 2 contra 2: {r[0]}% sem, {r[1]}% com ({d:+d}; {n} lutas de cada): {ok}')


def l8():
    E = mundo(); rico(E, 60); p = mercado.prata_do_mundo(E); T = [k for k in gentes(E)][:3]; tv = pior = 0; ped = collections.Counter(); vistos = set(E['mundo'].get('caixa') or {}); lin = []; k = T[0]
    ap(E, ['pessoa', EU, f'lacos.{k}', 'poe', 'jurado'], ['pessoa', k, f'lacos.{EU}', 'poe', 'jurado'])
    dia0 = E['relogio']['dia']
    for d in range(364):
        if d % 28 == 0:
            for k in T: af(E, k, max(60, gente.afeto(E, k, EU)[0])) if not L.vinc(E, k)['farpas'] and L.vinc(E, k)['t'] is None and not L.vinc(E, k)['x'].get('traiu') else None
        estado.aplica(E, 'tempo', [['relogio', 6]], texto='um dia'); q(caixa.virada, E); t = time.time(); L.virada(E); t = time.time() - t; tv += t; pior = max(pior, t)
        if d % 3 == 2: lin += [x for x in turno(E).split('\n') if x]      # turnos de 3 dias, como no save
        for x, r in (E['mundo'].get('caixa') or {}).items():
            if x not in vistos:
                vistos.add(x); ks = [f[4].get('k') for z in r['efeitos'].values() for f in z if isinstance(f, list) and len(f) > 4 and str(f[2]).startswith('alma/letra/')]; ped.update(ks[:1])
    tr = E['mundo']['oculto'].get('alma/trai_feitas') or []; ok = dict(traição=len(tr) <= 1 and all(x['vistos'] >= 2 for x in tr), trocos=4 <= ped['troco'] <= 8, pedidos=sum(ped.values()) <= 26, prata=mercado.prata_do_mundo(E) == p, válido=not estado.valida(E))
    meta('L8', all(ok.values()), f'um ano sem agir: {len(tr)} traição, pedidos {dict(ped)} (total {sum(ped.values())}), {len(lin)} linhas na mesa: {ok}')
    kb = len(json.dumps([e for e in E.get('_novos') or [] if '(segredo do Mestre)' in e.get('texto', '')], ensure_ascii=False).encode()) / 1024 / 364; maior = max((len(x.encode()) for x in lin), default=0)
    meta('L10', tv / 364 <= 0.02 and kb <= 2 and maior <= 250, f'a virada: {tv / 364:.4f} s por dia (a pior {pior:.3f}); {kb:.2f} KB de eventos por dia; a maior linha da mesa, {maior} bytes')


def l9():
    E = mundo(False); f = foto(E); k = gentes(E)[0]; L.virada(E); ok = dict(virada=foto(E) == f, mesa=L.mesa(E) == [], conta=L.na_conta(E, EU, k) == [], entre=L.entre(E, k) == [], ver=L.ver(E, k) == [], farpa=L.farpa_ef(E, k, 'palavra', 3) == [], trai=L.trai(E, EU, k) is None and foto(E) == f)
    E = mundo(); f = foto(E); k = gentes(E)[0]; ruins = 0
    for a in (['repara', k], ['repara', 'ninguem'], ['favor', k, 'x'], ['cobra', k], ['perdoa', k], ['irmao', k], ['mestre', 'ninguem'], ['tregua', k], ['sonda', k, 'voa'], ['ama', k, 'talvez'], ['ama', k, 'sim'], ['posta', 'sinal'], ['repara']): r = sai(cmd, E, *a); ruins += not r or 'Traceback' in r
    ok['uso errado sai limpo'] = not ruins and foto(E) == f; meta('L9', all(ok.values()), f'cala e recusa: {ok}')


def l11():
    ok = {}
    def casado():
        E = mundo(); rico(E, 80); c = gentes(E)[0]; ap(E, *[['pessoa', a, f'lacos.{b}', 'poe', 'cônjuge'] for a, b in ((EU, c), (c, EU))]); af(E, c, 80, 0); return E, c
    lemb = lambda E, k, t: any(t in m['o_que'] for m in E['gente'][k].get('memoria') or []); tem_f = lambda E, k, f: bool(L._farpa(L.vinc(E, k), f))
    for pr in V.PROVAS:      # cada prova, pela caixa: a letra, e o sim cumprido e faltado; o que o texto promete, o mundo cobra
        for l, faz in (('a', True), ('a', False), ('b', None)):
            E, c = casado(); aqui = E['gente'][EU]['lugar']; z, zz = gentes(E, menos=(c,))[:2]; ap(E, ['pessoa', c, f'lacos.{z}', 'poe', 'irmão'], ['pessoa', z, f'lacos.{c}', 'poe', 'irmão']); E['lugares'][aqui]['estoque']['metal:0'] = 9; farpa(E, zz, 'vergonha', 3); estado.aplica(E, 'tempo', [['relogio', 6 * 29]], texto='dias'); p = mercado.prata_do_mundo(E); nm = f"{pr} {l}{'' if faz is None else ' cumprida' if faz else ' faltada'}"
            veio = q(L._prova_pede, E, EU, c, pr); x, r = aberto(E, tipo='prova')
            if not veio or not x: ok[nm] = False; continue
            moe, met = E['gente'][EU]['moedas'], E['lugares'][aqui]['estoque']['metal:0']; responde(E, x, l); perto = lambda: E['gente'][EU]['lugar'] == E['gente'][c]['lugar']; outra = next(y for y in regiao.povoados(E) if y != aqui); bom = True
            if pr == 'a_noite':
                if faz is False: ap(E, ['pessoa', EU, 'lugar', 'poe', outra])
                dia(E, 2); cedo = lemb(E, c, 'ficou, quando eu pedi'); dia(E, 10); bom = not cedo and (lemb(E, c, 'ficou, quando eu pedi'), tem_f(E, c, 'ausente')) == (faz is True, faz is not True) and '3 dias' in r['opcoes']['a']
            if pr == 'outra_terra' and l == 'a':
                dia(E, 2)
                if faz: ap(E, ['pessoa', EU, 'lugar', 'poe', outra], ['pessoa', c, 'lugar', 'poe', outra]); dia(E, 10); cedo = lemb(E, c, 'levou-me para outra terra'); dia(E, 8)
                else: ap(E, ['pessoa', EU, 'lugar', 'poe', outra]); dia(E, 20); cedo = lemb(E, c, 'levou-me'); dia(E, 165)
                bom = not cedo and (lemb(E, c, 'levou-me para outra terra'), tem_f(E, c, 'palavra')) == (faz, not faz) and '182 dias' in r['opcoes']['a']
            if pr == 'o_que_esconde':
                pediu = E['gente'][zz]['nome'] in r['pede']; dia(E, 2)
                if faz: ap(E, *L.tira_farpa_ef(E, zz, 'vergonha')); dia(E, 2)
                elif faz is False: dia(E, 56)
                bom = pediu and (lemb(E, c, 'foi acertar-se com'), tem_f(E, c, 'palavra'), tem_f(E, c, 'mentira')) == (faz is True, faz is False, l == 'b')
            if pr == 'sangue_dela':
                z2 = r['efeitos']['a'][0][4]['quem']; w = [i for i, it in E['itens']['itens'].items() if it.get('dono') == z2 and it.get('feito_por') == EU]
                if l == 'a':
                    fez_ = bool(w) and E['gente'][EU]['moedas'] == moe - 5 and E['lugares'][aqui]['estoque']['metal:0'] == met - 3; dia(E, 1)
                    if faz is False: ap(E, *[['item', i, 'dono', 'poe', EU] for i in w])      # tomada de volta a tempo: não fere ninguém
                    dia(E, 43); feriu = any('com a arma que' in y['texto'] for y in E['mundo']['noticias'].values()); bom = fez_ and feriu is faz and all(y['pv'] > 0 for y in E['gente'].values() if isinstance(y, dict) and y.get('estado') == 'vivo' and isinstance(y.get('pv'), int)) and any(lemb(E, y, 'pôs na mão dele') for y in gentes(E)) is faz
                else: dia(E, 1); bom = not w and lemb(E, z2, 'negou-me uma peça')
            if pr in ('a_crianca', 'quem_veio_antes'): dia(E, 8); bom = bool(L.vinc(E, c)['x'].get('torta' if l == 'a' else 'mesa')) if pr == 'quem_veio_antes' else lemb(E, c, 'disse sim' if l == 'a' else 'não podíamos')
            ok[nm] = bom and not estado.valida(E) and mercado.prata_do_mundo(E) == p
    n = 0
    for s in range(4):
        E, c = casado(); E['gente'][c]['pv'] = 4; estado.aplica(E, 'tempo', [['relogio', 6 * (30 + s)]], texto='dias'); L._prova(E, EU); n += bool(aberto(E, tipo='prova')[0])
    ok['a prova chega pela caixa'] = n > 0
    for l in 'abc':
        E = mundo(); a, b = gentes(E)[:2]; h = E['relogio']['dia']; ap(E, ['pessoa', EU, 'marca.corte', 'poe', {a: h, b: h}]); L._prova(E, EU); x, r = aberto(E, tipo='ciume'); responde(E, x, l); dia(E); k = [bool(L._farpa(L.vinc(E, y), 'mentira' if l == 'c' else 'tomou')) for y in (r['de'], b if r['de'] == a else a)]; ok[f'ciúme {l}'] = k == {'a': [False, True], 'b': [True, False], 'c': [True, True]}[l] and not estado.valida(E)
    E, c = casado(); o = gentes(E, menos=(c,))[0]; farpa(E, o, 'vergonha', 3); r = cmd(E, 'posta', 'farpa', o); ok['a mesa posta'] = 'praça' in r and bool(sai(cmd, E, 'posta', 'farpa', o))
    D = collections.Counter()
    for k in gentes(mundo())[:8]:
        E = mundo(); rico(E, 40); af(E, k, 80, 0); arma = next(i for i, it in sorted(E['itens']['itens'].items()) if it.get('dono') == k) if any(it.get('dono') == k for it in E['itens']['itens'].values()) else None
        if arma: E['itens']['itens'][arma]['feito_por'] = EU
        p = mercado.prata_do_mundo(E); ap(E, ['pessoa', k, 'estado', 'poe', 'morto']); q(L.morto, E, k); d = E['gente'][k]['marca'].get('vinculo', {}).get('x', {}).get('deixou'); D[d] += 1; x = aberto(E)[0]
        if x: responde(E, x, 'a'); dia(E)
        ok[f'morto {k}'] = not estado.valida(E) and mercado.prata_do_mundo(E) == p and not L.morto(E, k)
    ok['o morto deixa'] = sum(v for k, v in D.items() if k) > 0
    E = mundo(); k, g, h = gentes(E)[:3]; farpa(E, k, 'palavra', 4); ap(E, *L.grato_ef(E, g, 3, 'salvou-me')); ap(E, *L.herda_ef(E, EU, h)); v, w = E['gente'][k]['marca']['vinculo'], E['gente'][g]['marca']['vinculo']; ok['a herança'] = v['de'] == h and v['farpas'][0]['p'] == 3 and w['grato']['n'] == 3 and gente.afeto(E, k, h)[1] >= 3 * V.PISO and not estado.valida(E)
    for l in 'ab':
        E = mundo(); k = gentes(E)[0]; v = L.vinc(E, k); v.update(t='mestre', g=1); v['x'].update(cob=list(V.COBRANCAS)[:4], sobe=1, of='forja'); ap(E, *L._grava(E, k, v)); ap(E, ['pessoa', EU, 'fama', 'soma', 4]); L.l_passou(E, k, l, {}); ok[f'passou {l}'] = bool(L._farpa(L.vinc(E, k), 'tomou')) is (l == 'b') and not estado.valida(E); L.l_lugar(E, k, l, {}); ok[f'lugar {l}'] = not estado.valida(E)
    E = mundo(); p = mercado.prata_do_mundo(E); lid = E['gente'][EU]['lugar']; a, c = gentes(E)[:2]; ap(E, ['mundo', 'oculto', 'alma/trai_mundo', 'poe', dict(quem=a, contra=c, lid=lid, m=sorted(V.MUNDO_TRAI)[0], passo=0, prox=1, d=1)]); n0 = len(E['mundo'].get('noticias') or {})
    for _ in range(4): L._mundo_trai(E, EU); estado.aplica(E, 'tempo', [['relogio', 6 * 22]], texto='dias')
    ok['a traição do mundo'] = E['gente'][c]['lacos'].get(a) == 'inimigo' and len(E['mundo']['noticias']) - n0 >= 3 and mercado.prata_do_mundo(E) == p and not estado.valida(E)
    meta('L11', all(ok.values()), f"o resto da vida: {sum(ok.values())} de {len(ok)}; o morto deixou {dict(D)}" + ('' if all(ok.values()) else ' FALTOU: ' + ', '.join(k for k, v in ok.items() if not v)))


def l12():
    ok = {}; E = mundo(); T = gentes(E)[:5]; qs = ('esperou', 'esperou', 'esperou', 'palavra', 'palavra'); lin = []; ns = [E['gente'][k]['nome'] for k in T]
    for k, f in zip(T, qs): farpa(E, k, f)
    for d in range(364):
        estado.aplica(E, 'tempo', [['relogio', 6]], texto='um dia'); q(L._farpas_andam, E, EU); lin += [y['t'] for y in L._fila(E) if y['t'] not in lin or y['d'] == E['relogio']['dia']]; ap(E, ['mundo', 'oculto', 'alma/fila', 'poe', []])
    vezes = collections.Counter(lin); esp = [x for x in lin if any(m.replace('{n}', '').strip() in x for m in V.FARPAS['esperou'][5])]
    ok['nenhuma se repete'] = len(lin) >= 6 and max(vezes.values()) == 1; ok['quem esperou, uma vez'] = all(sum(n in x for x in esp) == 1 for n in ns[:3]); ok['numa linha só'] = any(all(n in x for n in ns[:3]) for x in esp)
    ok['três jeitos e um para várias'] = all(len(set(r[5])) == 4 and all('{n}' in x for x in r[5][:-1]) and '{n}' not in r[5][-1] for r in V.FARPAS.values())
    n = E['gente'][EU]['nome']; o = E['gente'][T[0]]['nome']; foi = lambda *h, **k: L._foi_dele(E, EU, dict(k, historia=[f'Dia 9: {x}' for x in h]))
    sim = [[f'{n} comprou de {o} em Vila'], [f'{n} achou esta peça num baú'], [f'forjada na capital, para {o}', f'{n} recolheu do corpo de {o}, em Vila'], [f'{n} comprou de {o}', f'{o} a ganhou de {n} num duelo'], [f'{n} comprou de {o}', f'tomada de {n} na guerra, por {o}'], [f'de {o} para {n}'], [f'{o} deu a {n} em Vila'], [f'dada a {n}'], [f'{n} vendeu à loja de Vila', f'{n} comprou em Vila'], [f'{n} comprou em Vila', f'{n} gravou a runa nela', f'{n} ajustou para {n}'], [f'{n} comprou em Vila', f'de {n} para {o}: roubada na estrada'], [f'de {n} para {o}: tomou à força'], [f'de {n} para {o}: os salteadores levaram'], [f'de {n} para {o}: perdeu na aposta'], [f'de {n} para {o}: levada do acampamento'], [f'{n} comprou em Vila', f'de {n} para {o}: a peça foi furtada']]
    nao = [[f'{n} ajustou para {o}'], [f'{n} gravou a runa de ofício nela em Vila'], [f'{n} lhe deu o nome de Geada'], [f'{n} deu à peça o efeito de corte'], [f'{n} recolheu do corpo de {o}, em Vila (era de {o}; {n} guarda para a família ({o}))'], [f'{n} comprou em Vila', f'{n} vendeu à loja de Vila'], [f'{n} achou esta peça', f'{n} deu a {o} em Vila'], [f'{n} achou esta peça', f'{n} a deu a {o}, em paga'], [f'{n} comprou em Vila', f'de {n} para {o}'], [f'{n} comprou em Vila', f'arrematada por {o} em Vila, por 30 de prata'], [f'forjada para {o}'], [f'{n} forjou para {o}, a pedido de {o}'], [f'{n} forjou em Vila; prometida a {o}, e dada'], [f'{n} comprou em Vila', f'de {n} para {o}: em paga'], [f'{n} comprou em Vila', f'{n} deu a {o}'], [f'{n} comprou em Vila', f'{n} vendeu a {o}, que mede o mesmo caminho, por 30 de prata'], [f'{n} comprou em Vila', f'de {n} para {o}: devolveu a peça roubada'], [f'{n} comprou em Vila', f'de {n} para {o}: em troca da espada roubada'], [f'{n} comprou em Vila', f'de {n} para {o}: devolveu a peça que foi tomada dele']]
    ok['era dele'] = [h for h in sim if not foi(*h)] == []; ok['não era, ou ele a largou'] = [h for h in nao if foi(*h)] == []; ok['a que forjou e lhe tiraram'] = foi(f'{n} forjou em Vila', feito_por=EU) and not foi(f'{n} forjou em Vila', f'{n} entregou a encomenda em Vila: um elmo', feito_por=EU) and not foi(f'{n} forjou em Vila', f'{n} vendeu à loja de Vila', feito_por=EU)
    i = next(j for j, it in sorted(E['itens']['itens'].items()) if it.get('dono') == EU and it.get('tipo') == 'arma'); I = lambda F: F['itens']['itens'][i]; largou = lambda F: I(F)['dono'] == T[0] and not L._foi_dele(F, EU, I(F))
    F = mundo(); I(F).update(feito_por=EU, uso=None); ok['a que é dele'] = L._foi_dele(F, EU, I(F)); farpa(F, T[0], 'outro_lado'); cmd(F, 'repara', T[0], certo(F, T[0], 'outro_lado')[1], f'peca={i}'); ok['a que deu numa farpa'] = largou(F)
    F = mundo(); I(F).update(feito_por=EU, uso=None); ap(F, ['item', i, 'dono', 'poe', T[0]]); antes = largou(F); ap(F, ['pessoa', EU, 'marca.u_medida', 'poe', dict(F={T[0]: {'arma': 1}})]); ok['a que vendeu na medida'] = not antes and largou(F)
    F = mundo(); I(F).update(feito_por=EU, uso=None); v = L.vinc(F, T[0]); v.update(t='rival', g=0, d=1); v['x']['ato'] = -99; ap(F, *L._grava(F, T[0], v)); dia(F, 30); x, _ = aberto(F, tipo='rival'); x and responde(F, x, 'a'); ok['a que vendeu ao rival'] = largou(F)
    ele = lambda t: [x for x in re.findall(r"\b(?:[Ee]le|[Dd]ele|poupá-lo)\b", t or '')]; ms = [k for k in gentes(E) if gente._dela(E['gente'][k])]; tx = []
    for s, k in enumerate(ms[:6]):
        F = mundo(); F['relogio']['semente'] = s; af(F, k, 0, 70); tx.append(q(cmd, F, 'tregua', k)); ap(F, *L.porta_ef(F, k, 'poupado')); tx += [q(cmd, F, 'tregua', k, 'dias=14'), q(cmd, F, 'tregua', k, 'dias=14', 'sim')]
        F = mundo(); of = 'forja'; ap(F, ['pessoa', k, 'papel', 'poe', 'ferreiro']); F['gente'][k].setdefault('maestria', {})[of] = 6; af(F, k, 50, 0); tx += [q(cmd, F, 'mestre', k), q(cmd, F, 'mestre', k, 'ganhou')]
        for g in range(4): v = L.vinc(F, k); v['g'] = g; ap(F, *L._grava(F, k, v)); tx += [q(cmd, F, 'mestre', k), q(cmd, F, 'mestre')]
    ok['de mulher, ela'] = len(ms) >= 2 and not [t for t in tx if ele(t)] and any('Ela anda com você' in t or 'ela não anda' in t for t in tx) and any('Ela cobra' in t for t in tx)
    ok['o risco com número'] = '1 em 10' in V.FAVORES['palheiro'][2] and V.PALHEIRO[1] == 10 and 'metade' in V.FAVORES['pergunta_no_altar'][0]
    meta('L12', all(ok.values()), f'{len(lin)} linhas de farpa num ano, a mais repetida {max(vezes.values())} vez; ' + (f'{len(ok)} de {len(ok)}' if all(ok.values()) else f"FALTOU: {[k for k, v in ok.items() if not v]} {[t for t in tx if ele(t)][:3]} {[h for h in sim if not foi(*h)]} {[h for h in nao if foi(*h)]} {lin}"))


if __name__ == '__main__':
    so = sys.argv[1:]
    for n, f in (('L1', l1), ('L2', l2), ('L3', l3), ('L4', l4), ('L5', l5), ('L6', l6), ('L7', l7), ('L8', l8), ('L9', l9), ('L11', l11), ('L12', l12)):
        if not so or n in so: t = time.time(); f(); print(f'      ({time.time() - t:.1f} s)', flush=True)
    print(f'\n{"TUDO CERTO" if not ERROS else "FALHOU: " + ", ".join(ERROS)} ({time.time() - T0:.0f} s, {time.process_time():.0f} de processador)'); sys.exit(1 if ERROS else 0)
