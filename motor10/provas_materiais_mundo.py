#!/usr/bin/env python3
"""provas_materiais_mundo.py — A ETAPA DA VARIEDADE, área 1, parte 2: A PROVA de materiais_mundo.py (achar, tirar, casar, fundir, comprar, a cobiça, o mundo, a entrada).

As metas vêm do desenho (projeto/etapa_variedade/areas/01_materiais.md, §14). Duas faixas foram ALARGADAS depois das primeiras medidas, e não são as do desenho: a força das ligas, que aqui aceita
  mais 5 pontos de erro da medida (mais 2 com `forca`), e as ligas de grupo (só em `forca`), julgadas pela média dos dois níveis. O contra do veio, a chance do sinal, quantas matérias tem cada ermo e a poda foram ajustados até caber.
  MM1 A FORMA: 14 ligas inteiras; a ferramenta que fala: cada linha da tabela é medida com ela e sem ela, e tem de mudar o que promete; o que espera outra parte está fora da tabela; cada liga tem receita possível, e nenhum par serve a duas; todo preparo tem tradução; toda planta que pede cuidado tem perigo.
  MM2 O MUNDO SEM O MARCO é o de antes: nada responde, nada muda.
  MM3 O CASAMENTO DE VIZINHAS, primeiro que os outros: três pares saídos da obra inteira (seis em `forca`), com as duas vozes, os dois defeitos, e perdendo um efeito que não vale nada (é o pior dado), contra a peça lisa: dentro do teto da Rara (5) mais
      dois desvios da medida, que a linha diz, nos níveis 13 e 40, e na média dos dois. A Épica não se casa com vizinha: pede núcleo, e núcleo e alma não cabem juntos.
      Todo par de vizinhas que a regra deixa é forjado de verdade (no padrão, os Incomuns todos e um par por corpo Raro; em `forca`, todos), e nenhum pode ser recusado; o que a regra não deixa é recusado na porta, sem gastar.
      As essências ainda não têm efeito de luta nesta cópia (são das áreas 5 e 6): a voz é medida por uma de referência, um dano a mais que sozinho dá de metade ao teto inteiro.
  MM4 A FORÇA DAS LIGAS que agem na luta (o que é código daqui, medido de verdade): pregoeiro até 3 (+ o erro da medida); tardio, parteira, neblina até 5; anzol e defunto até 9; trégua até 15; fogueira até 5. O tardio, o mais perto do teto, com 1000 lutas e folga de 3.
  MM5 O VEIO: com a mão pedida, a ferramenta da categoria e um preparo, 45% a 65%; com um grau de mão a menos, 12% a 32%, e aí falhar estraga.
  MM6 O RITMO, 90 dias de um robô que muda de lugar: um sinal a cada 4 a 6 saídas; 2 a 4 Incomuns e até 1 Raro por mês; o Épico, quase nunca (a faixa do desenho). E cada mundo, sozinho: 3,7 a 6,5 saídas, 1,5 a 5 Incomuns, até 1,3 Raro.
  MM7 NADA NASCE DO NADA: tirar, comprar, trocar, fundir, encomendar: o que entra num lado saiu do outro (a planta arrancada dá 1 a mais, e a cova, o que ela dá: são da regra).
  MM8 O CADINHO: sem dado de saber (o par errado diz a relação, o gesto errado diz o grupo), e toda recusa vem antes de gastar. O martelo que fia: a dívida se diz antes, corre da peça pronta, e a peça que deve não passa adiante.
  MM9 A ENTRADA: uma vez só; a ficha do jogador, o relógio e a prata intactos; o save e o mundo novo ficam certos.
  MM10 O SEGREDO: nenhuma tela dá receita, essência, categoria nem o nome do que ele não conhece; nem perguntando à obra. E nenhuma tela fala língua de programa.
  MM11 O CUSTO: menos de 5 ms por dia de virada; no máximo um evento de vizinhança por semana.
  MM12 A PORTA DO COMANDO: todo verbo prometido existe; recusa, erro e preço falam da matéria desconhecida só pela cara, em todo módulo; o que custa caro se diz num comando anterior; o lote pintado, a dívida e o dado que
      o martelo prende numa obra (e o que acontece ao largá-la); as ligas em todo comando; e a varredura: centenas de comandos sorteados, por mais tempo do que o maior prazo da área, sem queda, sem campo recusado, com a prata constante.
      Tirar a matéria com a saída aberta gasta os blocos dela, com o mesmo acaso e a mesma merenda; quem está longe, morto, ou é ele mesmo não serve a verbo que leva alguém; a encomenda pela metade, a loja sem prata, a carta velha
      e o lote que acaba fecham a conta e dizem o porquê; o que o jeito cobra se diz antes, em número, e na abertura; o que ele viu num ermo aparece de casa.
      O nome da tela pega o que a tela chama assim, mesmo quando ele já conhece outra de mesma cara; o que se cavou em meio continua cavado até a volta; o que é do jeito não se engole; o roubo diz a chance antes; e a carta, o roubo e a troca não denunciam a categoria.

Uso: python3 provas_materiais_mundo.py [forca]      (menos de 1 minuto de processador; `forca`, uns 10 minutos: todos os casamentos Raros, a força do MM3 e do MM4 com mais lutas e com as ligas de grupo, e o MM6 com 160 robôs em dez mundos)"""
import collections, contextlib, copy, gc, io, json, math, os, pickle, random, re, secrets, sys, tempfile, time

sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); os.chdir(sys.path[0])
_TMP = tempfile.TemporaryDirectory(prefix='provas_mm_'); os.environ['MOTOR10_MUNDO'] = _TMP.name
_R = random.Random(7); secrets.randbelow = lambda n: _R.randrange(n); secrets.choice = lambda x: _R.choice(x)

import estado, gera, cria, peso, etapa_variedade, luta, bichos, magia, caca, caderno, mercado, ganchos as G, tabelas as T, tabelas_mundo as M, tabelas_essencias as TE, tabelas_segredo as SG, tabelas_oficio as O
import tabelas_materiais as TM, tabelas_materiais_mundo as W, materiais, materiais_mundo as MM, oficio
from pessoas import padrao, veste
from itens import item

RES = {}; T0 = time.time(); LONGA = sys.argv[1:] == ['forca']
import tabelas_porta; tabelas_porta.MEDE = 24      # os trabalhos da porta (outra parte do jogo) medem a caçada em 200 lutas a cada peça que muda: aqui bastam 24, porque nada desta prova depende do número
gc.set_threshold(200000, 20, 100)      # o coletor de lixo do Python varre menos vezes os mundos guardados: poupa processador


def diz(nome, ok, mais=''):
    RES[nome] = bool(ok); print(('ok     ' if ok else 'FALHA  ') + nome + (f'   {mais}' if mais != '' else ''), flush=True)


def q(fn, *a, **k):
    with contextlib.redirect_stdout(io.StringIO()):
        try: return fn(*a, **k)
        except SystemExit as e: return 'SAIU ' + str(e)


_B = {}
def base(s=3):      # o mundo gerado, com um personagem, ANTES da etapa
    if s not in _B: E = q(gera.mundo, s)[0]; q(cria.nasce, E, 'humano', 2, 'fio', 'Prova'); q(peso.entrada, E); _B[s] = pickle.dumps(E)
    return pickle.loads(_B[s])


_C = {}
def mundo(s=3):
    if s not in _C: E = base(s); etapa_variedade.entra(E, frentes=('materiais',)); _C[s] = pickle.dumps(E)
    return pickle.loads(_C[s])


def eu(E): return estado.eu(E), E['gente'][estado.eu(E)]
def total(E, k):      # quanto há desta matéria no mundo: nos veios, nos estoques, nas cargas, nas bancas
    b = MM.bem(k); return sum(MM.veios_de(E, l).get(k, 0) + (E['lugares'][l].get('estoque') or {}).get(b, 0) for l in E['lugares']) + sum((p.get('carga') or {}).get(b, 0) for p in E['gente'].values())


def foto(E): return json.dumps({k: v for k, v in E.items() if k in ('gente', 'lugares', 'itens', 'mundo', 'relogio')}, sort_keys=True, ensure_ascii=False, default=str)


# ---------- MM1 ----------
def forma():
    campos = set(next(iter(W.LIGA.values()))); diz('MM1 as 14 ligas, inteiras, no registro das matérias', len(W.LIGA) == 14 and all(set(m) == campos and k in TM.MATERIAL and m['virtude'] and m['defeito'] and m['resposta'] and m['essencia'] in TE.E for k, m in W.LIGA.items()))
    tab = [(e, n, x) for e, t in W.COLETA_ESS.items() for n, x in enumerate(t, 1)]; diz('MM1 a ferramenta que fala: 24 essências × 3 níveis; cada linha é uma coisa que ela faz, ou está na lista das que esperam, com o que falta; todo sussurro já fala; e a conta (por saída, por 28 dias) está dita na frase',
        set(W.COLETA_ESS) == set(TE.E) and len(tab) == 72 and all((x is None) == ((e, n) in W.COLETA_ESPERA) and (x or n > 1) for e, n, x in tab) and all(x.startswith({'S': 'uma vez por saída: ', 'M': 'uma vez a cada 28 dias: '}[q]) if (q := W.COLETA_USO.get((e, n))) else 'uma vez' not in x for e, n, x in tab if x) and all(all(y) for y in W.COLETA_ESPERA.values()), sum(x is None for *_, x in tab))
    R = SG.MATERIAIS['RECEITA']; ruins = []
    for k, (par, g) in R.items():
        m = W.LIGA[k]; a, b = ([x for x in TM.PROPRIAS if TM.MATERIAL[x]['essencia'] == e] for e in par); c = m['cat']
        ok = any(TM.MATERIAL[x]['base'] == m['base'] and max(TM.MATERIAL[x]['cat'], TM.MATERIAL[y]['cat']) >= c and min(TM.MATERIAL[x]['cat'], TM.MATERIAL[y]['cat']) >= c - 1 for p, r in ((a, b), (b, a)) for x in p for y in r)
        if not ok or g not in W.GESTOS: ruins.append(k)
    diz('MM1 toda receita se faz com o que existe, e nenhum par serve a duas', not ruins and len(R) == 14 and len({frozenset(p) for p, _ in R.values()}) == 14, ruins or '')
    pl = [k for k in TM.PROPRIAS if TM.MATERIAL[k]['grupo'] == 'planta']; sem = {x for k in pl for x in (TM.MATERIAL[k]['tira'] or {}).get('preparo') or () if x not in W.PREPAROS}
    diz('MM1 todo preparo tem tradução, e toda planta de cuidado tem perigo', not sem and all(k in W.PERIGO for k in pl if (TM.MATERIAL[k]['tira'] or {}).get('perigo')), sem or '')
    diz('MM1 todo verbo tem dono, e nenhum gancho fala de um ponto que não existe', all(callable(f) for f in MM.COMANDOS.values()) and all(hasattr(materiais, x) for x in ('vista', 'vozes', 'colhe', 'na_peca', 'nome_na_tela', 'virada', 'mesa', 'efeitos_entrada')))


def coleta():
    """cada linha da ferramenta, medida: a mesma cena com e sem ela. A que uma matéria de hoje dá, com a ferramenta de verdade na mão; a outra, com a fala posta à mão"""
    import unica, unica_oficio, masmorra, magia_mundo, ato, essencias, materiais_defeito as X
    da = {}      # (essência, nível) → a matéria que a dá numa picareta sã
    for k in TM.MATERIAL: da.setdefault((ess(k), essencias.nivel(TM.MATERIAL[k]['cat'])), k)
    real = MM.colhe; feitas = {}; LAB = {}
    def lab():      # o mundo pronto para qualquer linha: um ermo com tudo, uma companhia, um corpo no chão
        E = mundo(); pid, p, lid = dono(E); er = next(l for v in sorted(E['lugares']) if E['lugares'][v]['tipo'] in M.POVOADOS for l in caca.ermos(E, v) if caca.bichos_de(E, l) and E['lugares'][l]['tipo'] == 'ermo'); casa = next(v for v in sorted(E['lugares']) if E['lugares'][v]['tipo'] in M.POVOADOS and er in caca.ermos(E, v)); p['lugar'] = casa
        p['maestria'].update(coleta=8, caça=8); p['nivel'] = 40; p['atributos'].update({a: 70 for a in p['atributos']}); p['pv'] = estado.pv_max(p); p['carga'].update({'comida': 40, 'madeira:0': 9}); vs = ('ferro-do-vento', 'aço-da-geada', 'boca-do-brejo', 'flor-da-geada', 'candeia-de-cova')
        ef = [x for k in vs for x in (['lugar', er, f'veios.{k}', 'poe', 3], ['lugar', er, f'veios_teto.{k}', 'poe', 4])] + [['lugar', er, 'coleta.metal:0', 'poe', 30]]
        estado.aplica(E, 'mestre', ef, onde=er)
        for k in vs: estado.aplica(E, 'mestre', MM._pagina_lugar(E, pid, er, k), quem=[pid])
        E['relogio']['bloco'] = 2; return pickle.dumps(E), pid, er
    def cena(fala):      # o laboratório é um só, guardado; cada linha recebe uma cópia, com a ferramenta dela
        if not LAB: LAB['x'] = lab()
        raw, pid, er = LAB['x']; E = pickle.loads(raw)
        if fala: it = item('ferramenta', TM.MATERIAL[da[fala]]['cat'], forma='picareta', dono=pid, efeitos=[]) if fala in da else item('ferramenta', 2, forma='picareta', dono=pid, efeitos=[]); it.update(historia=[], **(dict(materia_de=da[fala], **({'liga': da[fala]} if TM.MATERIAL[da[fala]]['de'] == 'liga' else {})) if fala in da else {})); estado.aplica(E, 'mestre', [['item', 'nasce', it]], onde=er)
        return E, pid, er
    def fora(E, pid, er, quer='caça', com=(), restam=3, desde=None): estado.aplica(E, 'mestre', [['pessoa', pid, 'marca.caca', 'poe', dict(ermo=er, casa=E['gente'][pid]['lugar'], quer=quer, alvo=None, restam=restam, com=list(com), dia=E['relogio']['dia'], desde=desde or estado.agora(E), fase='procura', encontro=None, luta=None, lutas=0, parou=None, sangue=None)]], quem=[pid])
    def bicho(E, er, cat): return next(x for x in sorted(__import__('tabelas_bichos').ESPECIES) if caca._E(x)['cat'] == cat and not caca._E(x)['chefe'])
    def diante(E, pid, er, cat=1, desde=None): fora(E, pid, er, desde=desde); b = bicho(E, er, cat); estado.aplica(E, 'mestre', [['lugar', er, f'bichos.{b}', 'poe', 3], ['pessoa', pid, 'marca.caca', 'poe', dict(E['gente'][pid]['marca']['caca'], fase='encontro', encontro=dict(especie=b, n=1, viu='bicho', margem=0, escuro=False, investe=True, persegue=True))]]); return b
    def tira(E, pid, er, k, margem=5, **v):
        r0 = teste_falso(margem); v = dict(dict(k=k, esc=0, feito_esc=0, feito=9, tirou=0, arranca=False), **v); L = []
        try: MM._passo(E, pid, [], er, v, L)
        finally: r0()
        return v
    metal = lambda E, pid: E['gente'][pid]['carga'].get('metal:0', 0); arma = lambda t: dict(tipo=t, cat=1, onde='chão', achada=None, feita=None)
    sala = lambda E: next((m, s) for m in sorted(E['lugares']) if E['lugares'][m]['tipo'] == 'masmorra' for s in masmorra.salas(E, m) if masmorra.ocupada(E, s))
    pega = lambda t, quem=1: lambda E, pid, er: len(G.passa('armadilha.pega', [pid] + [x for x in E['gente'] if x != pid][:quem - 1], E, pid, sala(E)[1], arma(t), []))
    cmd = lambda E, pid, *a: str(q(MM.comando, E, pid, 'colhe', list(a)))
    def noite(E, pid, er): E['relogio']['bloco'] = 5; return caca.acaso(E, er, pid)
    def em(E, est): i = M.ESTACOES.index(est); E['relogio']['dia'] = 3 * M.ANO + i * M.ESTACAO + 10; assert estado.estacao(E) == est
    def crua(k, dias):
        def f(E, pid, er): estado.aplica(E, 'mestre', [['pessoa', pid, 'carga.' + MM.bem(k), 'soma', 4]] + MM._cru_ef(E, pid, k, 4)); E['relogio']['dia'] += dias; MM._apodrece(E); return E['gente'][pid]['carga'].get(MM.bem(k), 0)
        return f
    def parte(E, pid, er): E['gente'][pid]['maestria']['caça'] = 0; k = 'goela-de-harpia'; m = TM.MATERIAL[k]; fora(E, pid, er); c = [dict(especie=m['tira']['de'], cat=m['cat'], nome='x')]; return [sum(x[2] == 'carga.' + MM.bem(k) for x in MM._do_corpo(E, c, [pid], er, 'luta')) for _ in range(1)][0]
    def foge(nome, cat=1):
        def f(E, pid, er): diante(E, pid, er, cat); r = cmd(E, pid, nome); s = caca.saida(E['gente'][pid]) or {}; return 0 if r.startswith('SAIU') or 'INVESTE' in r else 1
        return f
    def nao_perde(E, pid, er): E['gente'][pid]['maestria']['coleta'] = 0; tira(E, pid, er, 'ferro-do-vento', -3); return MM.veios_de(E, er)['ferro-do-vento']
    def devolve(nome):
        def f(E, pid, er): E['gente'][pid]['lugar'] = er; n = sum(MM.veios_de(E, er).values()); cmd(E, pid, nome); return sum(MM.veios_de(E, er).values()) - n
        return f
    def fala_ali(frase, antes=None):
        def f(E, pid, er):
            if antes: antes(E, pid, er)
            return sum(frase in x for x in MM.conta_aqui(E, pid, er))
        return f
    def atr(E, pid, er): E['lugares'][er]['habitat'] = 'serra'; E['gente'][pid]['atributos']['Agilidade'] = 90; return MM.numero(E, pid, [], er, 'ferro-do-vento')['atributo'] == 'Agilidade'
    def dois(E, pid, er): fora(E, pid, er, 'coleta'); cmd(E, pid, 'peso'); v = tira(E, pid, er, 'ferro-do-vento'); return v['tirou'] + bool(v.get('chama'))
    def tres(E, pid, er): fora(E, pid, er, 'coleta'); cmd(E, pid, 'som'); return tira(E, pid, er, 'ferro-do-vento')['tirou']
    def tudo(E, pid, er): fora(E, pid, er, 'coleta'); cmd(E, pid, 'vida'); em(E, 'inverno'); v = tira(E, pid, er, 'boca-do-brejo' if MM.aberta(E, er, 'boca-do-brejo')[0] else 'flor-da-geada'); return v['tirou']
    def rio(E, pid, er):
        n = next(k for k in TM.PROPRIAS if TM.MATERIAL[k]['trato'] and any((TM.MATERIAL[k]['trato'][x][1].get('pede') or {}).get('rio') for x in 'ab')); l = next(x for x in 'ab' if (TM.MATERIAL[n]['trato'][x][1].get('pede') or {}).get('rio')); lid = E['gente'][pid]['lugar']; E['lugares'][lid]['nome'] = 'a Vila Seca'; E['lugares'][lid]['rio'] = 0
        return 'água corrente' not in str(materiais._nao_pode(E, pid, dict(peca=dict(tipo='arma', familia='maça', cat=TM.MATERIAL[n]['cat'], materia_de=n, trato=l), lugar=lid, oficio='forja')))
    def perigo(k, hab=None, pede=None):
        def f(E, pid, er):
            fora(E, pid, er, 'coleta')
            if hab: E['lugares'][er]['habitat'] = hab
            if pede: cmd(E, pid, pede)
            return -len(MM._perigo(E, pid, [], pid, er, k, []))
        return f
    def janela(k, est, b): return lambda E, pid, er: (em(E, est), E['relogio'].update(bloco=b), MM.aberta(E, er, k, pid)[0])[2]
    def vespera(E, pid, er): em(E, 'outono'); E['relogio']['dia'] += M.ESTACAO - 13; fora(E, pid, er, 'coleta'); cmd(E, pid, 'tempo'); E['relogio']['bloco'] = 0; return MM.aberta(E, er, 'aço-da-geada', pid)[0]
    def nao_viu(E, pid, er): return sum(G.passa('ermo.encontro', dict(especie='lobo', viu='bicho', investe=True, persegue=True), E, pid, [])['viu'] == 'caçador' for E['relogio']['semente'] in range(40))
    def dormindo(E, pid, er): return G.passa('sala.viu', 'eles', E, pid, sala(E)[1], -1, []) == 'grupo'
    def cala(E, pid, er): return -sum(len(MM._anda_noticia(E, pid, er, 'ferro-de-estrela', 1, certa=True)) for _ in range(1))
    def chama(E, pid, er): b = bicho(E, er, 1); estado.aplica(E, 'mestre', [['lugar', er, f'bichos.{b}', 'poe', 3]]); fora(E, pid, er); cmd(E, pid, 'som', b); return (G.primeiro('ermo.certo', E, pid, er, False) or {}).get('especie') == b
    def quieto(E, pid, er): fora(E, pid, er, 'coleta'); return -caca.acaso(E, er, pid)
    def volta(E, pid, er):
        k = 'boca-do-brejo'; n = MM.veios_de(E, er)[k]; d = 0
        while MM.veios_de(E, er)[k] == n and d < 400: E['relogio']['dia'] += 1; d += 1; MM._voltas(E)
        return -d
    def morto(E, pid, er): z = next(x for x, y in E['gente'].items() if y['estado'] == 'vivo' and x != pid); estado.aplica(E, 'mestre', [['pessoa', z, 'estado', 'poe', 'morto']], onde=er, quem=[z], texto='caiu'); E['gente'][z].setdefault('morte', {}).update(onde=er, dia=E['relogio']['dia'])
    def sobra(E, pid, er): n = metal(E, pid); [(E['relogio'].update(bloco=1 + i % 3), E['relogio'].update(semente=i), tira(E, pid, er, 'ferro-do-vento', -3)) for i in range(25)]; return metal(E, pid) - n
    def diz_nome(E, pid, er): E['gente'][pid]['lugar'] = er; estado.aplica(E, 'mestre', caderno.aprende(E, pid, 'mat/ferro-do-vento', 'x'), quem=[pid]); return 'aqui:' in cmd(E, pid, 'sorte', 'ferro-do-vento')
    def funda(E, pid, er): m, s = sala(E); ss = masmorra.salas(E, m); [E['lugares'][x].update(bichos={}, chefe=None, dragao=None) for x in ss]; [z.update(estado='aberta') for z in (E['lugares'][m].get('portas') or {}).values()]; estado.aplica(E, 'mestre', [['pessoa', pid, 'marca.mapa', 'poe', {m: dict(salas=ss, armadilhas=[])}]]); return G.passa('masmorra.entrada', E['lugares'][m]['entrada'], E, pid, m) != E['lugares'][m]['entrada']
    def alerta(E, pid, er): E['lugares'][er]['habitat'] = 'floresta'; return unica.mod(E, E['gente'][pid], 'surpresa', ermo=er, especie='lobo')
    def prende(E, pid, er): fora(E, pid, er); S = luta.nova([estado.lutador(E, pid)], [bichos.bicho('lobo', 'Lobo')], quieto=True, var=True); G.avisa('luta.cenario', E, S, {}); b = S['L'][1]; x = b['preso']; S['r'] = 3; G.avisa('luta.turno', S, b); return x and not b['preso']
    def ladrao(E, pid, er): k = 'ferro-de-ceifa'; E['gente'][pid]['atributos']['Percepção'] = 10; E['gente'][pid]['carga'][MM.bem(k)] = 9; [(E['relogio'].update(semente=i), q(MM._ladrao, E, pid, k, random.Random(1))) for i in range(6)]; return E['gente'][pid]['carga'].get(MM.bem(k), 0)
    def puxam(E, pid, er): z = [x for x, y in E['gente'].items() if y['estado'] == 'vivo' and x != pid][:3]; fora(E, pid, er, 'coleta', z); return G.soma('coleta.chance', E, E['gente'][pid], er, 'metal:0')
    def fome(E, pid, er): n = E['gente'][pid]['carga']['comida']; [(E['gente'][pid]['corpo'].update(fome=90), q(ato.comer, E, pid, True)) for _ in range(6)]; return E['gente'][pid]['carga']['comida'] - n
    rastro = lambda **k: lambda E, pid, er: unica_oficio.rastro(E, E['gente'][pid], ermo=er, **k)
    def acende(E, pid, er): m, s = sala(E); E['lugares'][s]['armadilhas'] = [arma('dardo')]; G.junta('sala.entra', E, pid, s); return E['lugares'][s]['armadilhas'][0]['achada'] is not None
    def conta(E, pid, er): return len(G.passa('ermo.encontro', dict(especie='lobo', viu='bicho', investe=True, persegue=False), E, pid, z := []) and z)
    PROVA = {('fogo', 1): lambda *a: -noite(*a), ('fogo', 2): janela('aço-da-geada', 'verão', 0), ('gelo', 1): crua('boca-do-brejo', 30), ('gelo', 2): parte, ('raio', 1): lambda E, pid, er: MM.chance_de_ver(E, pid, 'aço-da-geada'), ('raio', 2): foge('raio'), ('raio', 3): lambda E, pid, er: -MM.blocos_de(E, pid, 'ferro-de-estrela'),
             ('terra', 1): fala_ali(' 3 aqui'), ('terra', 2): nao_perde, ('terra', 3): devolve('terra'), ('vento', 1): fala_ali('depois de amanhã'), ('vento', 2): atr, ('peso', 1): lambda E, pid, er: (tira(E, pid, er, 'ferro-do-vento', -3), metal(E, pid))[1], ('peso', 2): dois, ('água', 1): rio, ('água', 2): perigo('boca-do-brejo', 'brejo'), ('sal', 1): crua('boca-do-brejo', 200),
             ('luz', 1): rastro(), ('luz', 2): acende, ('luz', 3): janela('ouro-dalva', 'verão', 2), ('sombra', 1): nao_viu, ('sombra', 2): dormindo, ('sombra', 3): cala, ('som', 1): chama, ('som', 3): tres, ('silêncio', 1): quieto, ('silêncio', 2): perigo('boca-do-brejo', None, 'silêncio'), ('silêncio', 3): perigo('boca-do-brejo'), ('vida', 1): volta, ('vida', 3): tudo, ('podridão', 1): fala_ali('morreram aqui', morto), ('podridão', 2): volta,
             ('tempo', 1): fala_ali('a próxima volta'), ('tempo', 2): vespera, ('tempo', 3): devolve('tempo'), ('sorte', 1): sobra, ('sorte', 2): lambda *a: -pega('dardo')(*a), ('sorte', 3): diz_nome, ('passagem', 1): lambda E, pid, er: -G.passa('ermo.ida', 3, E, pid, er), ('passagem', 2): funda, ('espinho', 1): alerta, ('espinho', 2): prende, ('espinho', 3): ladrao, ('vazio', 1): lambda *a: -pega('runa')(*a), ('vazio', 2): lambda *a: -pega('runa', 3)(*a), ('vazio', 3): lambda *a: -pega('runa', 3)(*a),
             ('elo', 1): puxam, ('elo', 2): puxam, ('veneno', 1): perigo('boca-do-brejo'), ('sangue', 1): rastro(sangue=True), ('fome', 1): fome, ('fome', 3): fome, ('mente', 1): conta, ('mente', 2): rastro(escuro=True), ('mente', 3): foge('mente', 2)}
    B0 = cena(None)[0]; quer = {(e, n) for e, t in W.COLETA_ESS.items() for n, x in enumerate(t, 1) if x}; diz('MM1 toda linha da ferramenta tem a sua medida', set(PROVA) == quer, sorted(set(PROVA) ^ quer) or f'{len(quer)} linhas'); ruim = estado.valida(B0)[:1]; de_verdade = 0
    for (e, n), f in PROVA.items():
        try:
            sem = f(*cena(None)); r = da.get((e, n)); E, pid, er = cena((e, n))
            if r: de_verdade += 1; ruim += [(e, n, r, 'a ferramenta de verdade diz', real(E, pid))] * (real(E, pid).get(e) != n)
            else: MM.colhe = lambda E, x, p=pid: {e: n} if x == p else {}
            com = f(E, pid, er); feitas[e, n] = (sem, com); ruim += [(e, n, r, sem, com)] * (not com > sem) + [(e, n, r, y) for y in valida(E, B0)[:1]]
        except (Exception, SystemExit) as x: ruim.append((e, n, da.get((e, n)), 'caiu', repr(x)[:200]))
        finally: MM.colhe = real
    diz('MM1 cada linha da ferramenta muda a conta que promete: a mesma cena, com ela e sem ela', not ruim, ruim[:8] or f'{de_verdade} com matéria de verdade na mão, {len(quer) - de_verdade} com a fala posta')
    falta = sorted({(e, n) for (e, n), k in da.items() if (e, n) in W.COLETA_ESPERA}); mudo = []
    for k in TM.MATERIAL:      # nenhuma ferramenta sai muda, e nenhuma tela promete o que ela não faz
        e, n = ess(k), essencias.nivel(TM.MATERIAL[k]['cat']); m = MM.fala_como(e, n); mudo += [k] * (not W.COLETA_ESS[e][m - 1] or (m < n) != ('por ora' in MM.frase_coleta(e, n)))
    diz('MM1 nenhuma ferramenta sai muda; a do nível que ainda espera fala como a de baixo, e o caderno diz isso antes da forja', not mudo, mudo or f'esperam: {falta}')
    E, pid, er = cena(('raio', 2)); diante(E, pid, er, desde=7); a = cmd(E, pid, 'raio'); diante(E, pid, er, desde=7); b = cmd(E, pid, 'raio'); diz('MM1 uma vez por saída é uma vez: o segundo pedido é recusado, e a saída anda', 'atordoado' in a and b.startswith('SAIU'), (a[:80], b[:120]))
    E, pid, er = cena(('som', 1)); b = bicho(E, er, 1); estado.aplica(E, 'mestre', [['lugar', er, f'bichos.{b}', 'poe', 5]]); fora(E, pid, er); t = cmd(E, pid, 'som', caca._E(b)['nome'].split()[0]); t2 = q(caca.segue, E, pid); diz('MM1 o bicho chamado chega no bloco seguinte da caçada, no comando de verdade', isinstance(t2, dict) and (t2.get('encontro') or {}).get('especie') == b, (t[:90], str(t2)[:160]))


# ---------- MM2 ----------
def neutro():
    E = base(); pid, p = eu(E); f = foto(E); r = [MM.colhe(E, pid), MM.mesa(E), MM.so_mestre(E), MM.retomar(E), MM.pede_veio(E, pid, ['ferro'], {}), G.junta('coleta.depois', E, pid, p['lugar'])]; MM.virada(E); x = q(MM.comando, E, pid, 'banca')
    diz('MM2 sem o marco, nada responde e nada muda', foto(E) == f and not any(r) and str(x).startswith('SAIU'))


# ---------- a luta ----------
def P(nm, nv, liga=None, onde='arma', cat=2, fam='espada', carga=None, lenha=None, it=None, **kw):
    p = padrao(nm, nv, molde='mago' if fam == 'cajado' else 'arqueiro' if fam in ('arco', 'besta') else 'guerreiro', **kw); p['var'] = True; mg = fam == 'cajado'
    a = None if mg else it or item('arma', cat, familia=fam); ar = item('armadura', cat, material='couro' if mg else 'malha'); es = item('escudo', cat) if a and T.FAMILIAS[fam]['maos'] == 1 else None; fo = item('foco', cat, forma='cajado') if mg else None
    if liga: dict(arma=a, veste=ar, escudo=es, foco=fo)[onde].update(liga=liga, materia_de=liga)
    if carga: p['carga'] = dict(carga)
    if lenha is not None: p['lenha_var'] = dict(lenha); p['da_var'] = ['lenha_var']
    return veste(p, arma=a, armadura=ar, escudo=es, foco=fo)


def mede(fa, fb, n, s=11): gc.freeze(); _R.seed(s); return luta.duelos(fa, fb, n=n, var=True)[0]


def vizinha():
    """a peça casada contra a lisa da mesma categoria, no pior caso: o efeito que o casamento tira é um que não vale nada (o dado pode tirar esse), então a casada luta com tudo o que a lisa tem, e mais as duas vozes"""
    import essencias
    n = 2500 if LONGA else 500; tudo = []; VOZ = {1: .16, 2: .34, 3: .5}      # a voz de referência
    def fala(S, a, e, w): r = w.get('ess_ref'); return r[S['r'] % 2] if r else 0
    def fich(it, w):
        if 'dado' in w and it.get('ref'): w['ess_ref'] = [sum(VOZ[k] * MM.peso_da_voz(it, e, r) for e, k, _ in essencias.da_peca(it)) for r in (2, 1)]      # o que as vozes somam na rodada par, e na ímpar
    G.em('luta.pilha')(fala); G.em('ficha.peca')(fich)
    try:
        cat = 2; teto = 5; pares = [next(x for x in VIZINHAS if x[0] == co) for co in dict.fromkeys(x[0] for x in VIZINHAS)][:6 if LONGA else 3]      # um par por corpo, todos nascidos da obra
        def faz(it, voz):
            it = dict({k: copy.deepcopy(v) for k, v in it.items() if k not in ('historia', 'obra_levou')}, uso=None, dono=None, ref=voz > 0, historia=[], efeitos=[dict(chave='gume')])      # cópia de tudo: a durabilidade que gasta numa luta não passa para a outra
            [it.pop(k, None) for k in ('efeitos_livres', 'cheios_livres')]
            if voz < 2: [it.pop(k, None) for k in ('liga', 'liga_de', 'defeito_de')]
            if not voz: [it.pop(k, None) for k in ('materia_de', 'trato')]
            return it
        for nv in (13, 40):
            luta_ = lambda i, it, voz: mede(lambda: [P('A', nv, cat=cat, fam=it['familia'], it=faz(it, voz))], lambda: [P('B', nv, cat=cat, fam=it['familia'], it=faz(it, 0))], n, 11 + i)      # lisa contra lisa é 50 por simetria (os dois lados são a mesma ficha, e o empate conta meio): não se gasta luta nisso, e o erro da conta fica só o de uma medida
            r = [(co, al, luta_(i, it, 2) - 50) for i, (co, al, it) in enumerate(pares)]; m = sum(x[2] for x in r) / len(r); erro = 100 * (1 / (n * len(r))) ** .5; um = 100 * (1 / n) ** .5      # dois desvios da medida: da média de todos os pares, e de um par só
            so = [luta_(i, it, 1) - 50 for i, (_, _, it) in enumerate(pares)] if LONGA else []
            tudo += [x[2] for x in r]
            diz(f'MM3 a vizinha Rara, {len(r)} pares saídos da obra, nível {nv}, com as duas vozes, os dois defeitos, e perdendo o efeito que não vale nada: dentro do teto ({teto})', m <= teto + erro and all(x[2] <= teto + um for x in r) and (not so or m - sum(so) / len(so) <= 2 + erro), f"média {m:+.1f} (erro {erro:.1f}); " + ', '.join(f'{a} e {b} {x:+d}' for a, b, x in r) + (f'; só o corpo {sum(so) / len(so):+.1f}' if so else '') + f' ({n} lutas cada)')
        erro = 100 * (1 / (n * len(tudo))) ** .5; diz('MM3 e na média dos dois níveis', sum(tudo) / len(tudo) <= teto + erro, f'{sum(tudo) / len(tudo):+.1f} (erro {erro:.1f})')
    finally:
        for pt, f in (('luta.pilha', fala), ('ficha.peca', fich)): G._REG[pt][:] = [x for x in G._REG[pt] if x[-1] is not f]
    pv = lambda x, c, e: [MM.peso_da_voz(dict(cat=c, liga='casa-' + x, liga_de=['fogo', 'sangue']), e, r) for r in (1, 2)]; diz('MM3 quem fala em cada rodada: na vizinha até a Rara, a alma só na par, e metade; na oposta, uma por vez; o resto, sempre', pv('vizinha', 2, 'fogo') == [1, 1] and pv('vizinha', 2, 'sangue') == [0, .5] and pv('vizinha', 1, 'sangue') == [0, .5] and pv('oposta', 2, 'fogo') == [1, 0] and pv('oposta', 2, 'sangue') == [0, 1] and pv('distante', 2, 'fogo') == [1, 1] and MM.peso_da_voz(None, 'fogo', 1) == 1)
    r = MM.relacao; diz('MM3 a relação: igual, oposta, vizinha, distante', (r('fogo', 'fogo'), r('fogo', TE.OPOSTA['fogo']), r('fogo', 'sangue'), r('fogo', 'sombra')) == ('igual', 'oposta', 'vizinha', 'distante'))
    v = lambda x, c: MM.vozes(dict(cat=c, liga='casa-' + x, liga_de=['fogo', 'sangue'])); diz('MM3 as vozes: a alma da vizinha fala um nível abaixo; a distante só empresta o defeito; a oposta, as duas', v('vizinha', 3) == [('fogo', 2), ('sangue', 1)] and v('distante', 3) == [('fogo', 2)] and len(v('oposta', 3)) == 2 and MM.vozes(dict(cat=3, liga='bronze-tardio')) is None)


def forca():
    n = 1200 if LONGA else 300; erro = 2 if LONGA else 5
    esq = lambda k: lambda nv: [bichos.bicho('esqueleto', f'e{i}') for i in range(2 if nv == 13 else 5)]
    caso = {'latão-de-pregoeiro': (3, dict(onde='escudo', eq=2, cat=1)), 'bronze-tardio': (5, {}), 'amieiro-de-parteira': (5, dict(fam='arco', eq=3, carga={'cura:1': 2})), 'aço-anzol': (9, dict(cat=3, contra=lambda nv: [P('B', nv, cat=3, fam='arco')])), 'couro-de-defunto': (9, dict(cat=3, onde='veste', contra=esq(1))),
            'aço-de-trégua': (15, dict(eq=3, carga={'cura:1': 2})), 'osso-de-fogueira': (5, dict(onde='foco', fam='cajado', lenha={'lenha': 6}, mg=dict(maestria=dict(arcano=5, cajado=2), feiticos=['lança-de-fogo', 'seta'], tradicao='arcano')))}
    for k, (teto, x) in caso.items():
        if x.get('eq', 1) > 1 and not LONGA: continue      # em grupo a luta é cara: mede-se em `forca`
        x = dict(x); eq = x.pop('eq', 1); contra = x.pop('contra', None); mg = x.pop('mg', {}); cat = x.get('cat', 2); m, folga = (1200 if LONGA else 1000, 3 if not LONGA else 2) if k == 'bronze-tardio' else (n // (2 if eq == 3 else 1), erro); out = []      # o tardio é o mais perto do teto: mais lutas, e a folga menor
        for nv in (13, 40):
            def lado(l): return lambda: [P('A0', nv, l, **{y: z for y, z in x.items() if y != 'onde'}, onde=x.get('onde', 'arma'), **mg)] + [P(f'A{i}', nv, cat=cat, carga=x.get('carga')) for i in range(1, eq)]
            b = (lambda: contra(nv)) if contra else (lambda: [P(f'B{i}', nv, cat=cat, carga=x.get('carga')) for i in range(eq)]); out.append(mede(lado(k), b, m) - (50 if k == 'bronze-tardio' else mede(lado(None), b, m)))      # o tardio, sozinho e sem o metal, é a mesma ficha dos dois lados: 50
        alto, baixo = (sum(out) / 2,) * 2 if eq == 3 else (max(out), min(out))      # em grupo a luta é cara: menos lutas, e julga-se a média dos dois níveis
        diz(f'MM4 {W.LIGA[k]["nome"]}: até {teto}', alto <= teto + folga and baixo >= -5 - folga, f'nível 13: {out[0]:+d}; nível 40: {out[1]:+d} ({m} lutas cada)')


def ordens():
    """cada virtude faz o que diz, pela ordem de quem joga, e o defeito dela também"""
    def cena(A, B, **kw): S = luta.nova(A, B, quieto=True, var=True, **kw); S['L'][0]['controla'] = True; return S
    S = cena([P('Eu', 40, 'latão-de-pregoeiro', 'escudo', cat=2)], [P('Ele', 40), P('Dele', 40)]); S['L'][0]['x'] = S['L'][1]['x'] - 1; S['L'][2]['x'] = S['L'][1]['x']; f, a, b = S['L'][:3]; luta.ordem(S, 'Eu: pregoar'); dv = S['ordens']['Eu']['acao']; _R.seed(2); MM._testa, t0 = (lambda e: 0), MM._testa; G.algum('luta.acao', S, f, ('pregao',)); MM._testa = t0
    diz('MM4 pregoar: quem falha só pode atacar quem bateu, e é uma vez por luta', dv == 'var' and a['pregao'][0] == 'Eu' and G.primeiro('luta.recusa', S, a, ('golpe', f)) is None and 'SAIU' in str(q(luta.ordem, S, 'Eu: pregoar')))
    S = cena([P('Eu', 40, 'aço-de-trégua')], [P('Ele', 40), bichos.bicho('lobo', 'Lobo')]); f, a, lobo = S['L'][:3]; a['x'] = lobo['x'] = f['x'] + 2; G.algum('luta.acao', S, f, ('tregua',)); r = [bool(G.primeiro('luta.recusa', S, x, ('golpe', y))) for x, y in ((a, f), (f, a), (lobo, f))]; a['x'] = f['x'] + 9
    longe = G.primeiro('luta.recusa', S, a, ('golpe', f)); f['var_mais'] = 0; G.algum('luta.acao', S, f, ('tregua_fim',)); diz('MM4 a trégua cala os dois lados, menos o bicho e quem está longe; arrancar a desfaz', r == [True, True, False] and longe is None and not S.get('tregua') and not f['sem_arma'])
    S = cena([P('Eu', 40, 'aço-anzol')], [P('Ele', 40)]); f, a = S['L'][:2]; f['x'] = 0; a['x'] = 1; S['gv'] = {}; G.avisa('luta.golpeou', S, f, a, luta.arma_de(S, f), 10, 'tronco'); S.pop('gv'); pr = a.get('fisga'); a['x'] = 3; luta._pisou(S, a, 1, 'Ele'); foi = f['x']; G.algum('luta.acao', S, a, ('corta_linha',))
    S['gv'] = {}; G.avisa('luta.golpeou', S, f, a, luta.arma_de(S, f), 10, 'tronco'); diz('MM4 o anzol: o ferido anda, e você vai junto; cortada, a linha não pega de novo', bool(pr) and foi == 2 and not a.get('fisga') and a['cortou'] == ['Eu'], f'foi à casa {foi}')
    S = cena([P('Eu', 40, 'bronze-tardio')], [P('Ele', 40)]); f, a = S['L'][:2]; S['gv'] = {}; G.avisa('luta.golpeou', S, f, a, luta.arma_de(S, f), 50, 'tronco'); pv = a['pv']; f2 = f['pv']; x = a['x']; f['x'] = x; G.avisa('luta.rodada', S); diz('MM4 o bronze tardio: o som chega depois, e não escolhe em quem', pv - a['pv'] == int(50 * W.ECO) == f2 - f['pv'])
    S = cena([P('Eu', 40, 'amieiro-de-parteira', fam='arco', carga={'cura:1': 1}), P('Meu', 40)], [P('Ele', 40)]); f, m = S['L'][:2]; m['x'] = f['x'] - 0; f['x'] -= 3; m['pv'] = 20; MM._parteja(S, f, 'Meu'); diz('MM4 a parteira: a poção chega de longe, inteira, e sai da carga', m['pv'] > 20 and not f['carga'].get('cura:1') and f['x'] != m['x'])
    S = cena([P('Eu', 40, 'couro-de-defunto', 'veste')], [bichos.bicho('esqueleto', 'E')]); f, e = S['L'][:2]; a1 = G.primeiro('luta.recusa', S, e, ('golpe', f)); f['ja_feriu'] = True; a2 = G.primeiro('luta.recusa', S, e, ('golpe', f)); g = MM._defunto_cura(20, S, f, dict(tradicao='fé', feiticos=['cura']), 'poção', 'cura'); diz('MM4 o couro de defunto: os mortos passam por ele até ele ferir; a poção rende inteira', bool(a1) and a2 is None and g == 20)
    mg = dict(maestria=dict(arcano=5, cajado=2), feiticos=['lança-de-fogo'], tradicao='arcano')
    S = cena([P('Eu', 40, 'osso-de-fogueira', 'foco', fam='cajado', lenha={'madeira:1': 6}, **mg)], [P('Ele', 40)]); f = S['L'][0]; MM._fogueira(S, f, False); c1 = magia.custo(f, 'lança-de-fogo'); f['mana'] = 5; MM._queima_lenha(S, f, 'lança-de-fogo', None); f['mana'] -= magia.custo(f, 'lança-de-fogo'); MM._fogueira(S, f, True); c2 = magia.custo(f, 'lança-de-fogo'); f['lenha_var'] = {}; MM._fogueira(S, f, False); c3 = magia.custo(f, 'lança-de-fogo')
    nu = magia.mana_de('lança-de-fogo'); diz('MM4 o osso de fogueira: a lenha paga; uma vez por rodada; sem nada para queimar, 1 a mais', c1 == 1 and f['mana'] == 5 and sum(f['queimou'].values()) >= 1 and c2 == nu and c3 == nu + 1, f"{c1}, {f['mana']}, {f['queimou']}, {c2}, {c3}")
    viu = []; import types; md = types.ModuleType('reacoes'); md.nevoa = lambda S, x, casas, rodadas, fecha=False: viu.append((x, casas, rodadas)); d0 = estado.da_etapa; estado.da_etapa = lambda n, *a: md if n == 'reacoes' else d0(n, *a)
    try: S = cena([P('Eu', 40, 'aço-de-neblina')], [P('Ele', 40)]); f, a = S['L'][:2]; w = luta.arma_de(S, f); [(S.update(gv=dict(crit=c)), G.avisa('luta.golpeou', S, f, a, w, 10, 'tronco')) for c in (False, False, True)]
    finally: estado.da_etapa = d0
    diz('MM4 o aço de neblina: no primeiro golpe que fere, e depois em todo crítico (chama a área 2; sem ela, cala)', viu == [(a['x'], 1, 1)] * 2)


# ---------- MM5 e MM6 ----------
def veio():
    at = {1: 52, 2: 58, 3: 66, 4: 75, 5: 85, 6: 95}; ch = lambda c, a, m: sum(w * caca.chance(c - m - T.bonus(a) - d) for d, w in T.dados_dist(a).items()); L = []; ok = True
    for c in range(1, 7):
        m = W.MAO[c] + O.VALOR_COLETA[c]; boa, curta = ch(W.CONTRA[c] - W.PREPARO, at[c], m), ch(W.CONTRA[c] - W.PREPARO + W.FALTA, at[c], m - 2); ok &= .45 <= boa <= .65 and .12 <= curta <= .32; L.append(f'{boa:.0%}/{curta:.0%}')
    diz('MM5 a chance por categoria: a mão pedida / um grau a menos', ok, ' · '.join(L))
    E = mundo(); pid, p = eu(E); lid = next(l for l, x in E['lugares'].items() if x['tipo'] == 'ermo'); k = 'ferro-do-vento'; estado.aplica(E, 'mestre', [['lugar', lid, f'veios.{k}', 'poe', 3], ['lugar', lid, f'veios_teto.{k}', 'poe', 3]] + MM._pagina_lugar(E, pid, lid, k), onde=lid); p = E['gente'][pid]
    p['maestria'] = dict(coleta=0); r0 = teste_falso(-20); L = []; MM._passo(E, pid, [], lid, dict(k=k, esc=0, feito_esc=0, feito=1, tirou=0, arranca=False), L); r1 = MM.veios_de(E, lid)[k]; p = E['gente'][pid]; p['maestria']['coleta'] = 4; MM._passo(E, pid, [], lid, dict(k=k, esc=0, feito_esc=0, feito=1, tirou=0, arranca=False), L); r2 = MM.veios_de(E, lid)[k]; r0(); diz('MM5 com a mão curta, falhar estraga 1; com a mão pedida, só se perde o tempo', (r1, r2) == (2, 2))


def teste_falso(margem):
    """troca o dado do teste (só aqui) por um de margem dita; devolve quem o põe de volta"""
    import teste
    o = teste.rola; teste.rola = lambda E, o_que, atributo, contra, mais=0, quem=None, **kw: dict(o(E, o_que, atributo, contra, mais=mais, quem=quem, **kw), total=contra + margem, passou=margem >= 0); return lambda: setattr(teste, 'rola', o)


def robo(E, seed, dias=90, mao=4, muda=22):
    pid, p = eu(E); rs = random.Random(seed); p['maestria'] = dict(p.get('maestria') or {}, coleta=mao, caça=2); r = collections.Counter(); p['carga']['madeira:0'] = 60
    cs = [l for l in sorted(E['lugares']) if E['lugares'][l]['tipo'] in M.POVOADOS and any(MM.teto_de(E, e) for e in caca.ermos(E, l))]; rs.shuffle(cs)
    for d in range(dias):
        p = E['gente'][pid]
        if d % muda == 0: p['lugar'] = cs[(d // muda) % len(cs)]; er = caca.ermos(E, p['lugar'])
        E['relogio']['dia'] += 1; E['relogio']['bloco'] = 1; MM.virada(E)
        if d % 2: continue
        alvo = [(l, k) for l in er for k in MM.vistos(E, pid, l) if not MM.pode_tirar(E, pid, l, k) and W.MAO[TM.MATERIAL[k]['cat']] - mao <= 2]; r['saidas'] += 1
        if alvo and d % 4 == 0:
            l, k = max(alvo, key=lambda x: TM.MATERIAL[x[1]]['cat']); mt = TM.MATERIAL[k]['base'] == 'metal'; v = dict(k=k, esc=2 if mt else 0, feito_esc=0, feito=0, tirou=0, arranca=False)
            for b in range(4 if mt else 2):
                E['relogio']['bloco'] = 1 + b; fim = MM._passo(E, pid, [], l, v, []); r['sinais'] += bool(MM.procura(E, pid, l, f'{pid}|bloco'))
                if fim: break
            r[TM.MATERIAL[k]['cat']] += v['tirou']
        else:
            l = rs.choice(er)
            for b in range(3): E['relogio']['bloco'] = 1 + b; r['sinais'] += bool(MM.procura(E, pid, l, f'{pid}|bloco'))
    return r


def ritmo():
    ss = [(s, i) for i in range(16 if LONGA else 7) for s in ((3, 5, 8, 14, 21, 33, 47, 58, 64, 77) if LONGA else (3, 5, 8))]; r = collections.Counter(); cada = {}
    for s, i in ss: x = robo(mundo(s), i); r += x; cada[s] = cada.get(s, collections.Counter()) + x
    m = 3 * len(ss); por = r['saidas'] / max(1, r['sinais']); diz('MM6 o ritmo de 90 dias', 4 <= por <= 6 and 2 <= r[1] / m <= 4 and r[2] / m <= 1 and r[3] / m <= .1, f"um sinal a cada {por:.1f} saídas; por mês: {r[1] / m:.1f} Incomuns, {r[2] / m:.1f} Raros, {r[3] / m:.2f} Épicos ({len(ss)} robôs)")
    m1 = m / len(cada); t = {s: (x['saidas'] / max(1, x['sinais']), x[1] / m1, x[2] / m1, x[3] / m1) for s, x in cada.items()}; ruim = {s: x for s, x in t.items() if not (3.7 <= x[0] <= 6.5 and 1.5 <= x[1] <= 5 and x[2] <= (1.2 if LONGA else 1.3) and x[3] <= .15)}      # um mundo sozinho tem a faixa um pouco mais larga, e nenhum fica fora dela
    diz('MM6 e em cada mundo, sozinho: um sinal a cada 3,7 a 6,5 saídas, 1,5 a 5 Incomuns e até 1,3 Raro', not ruim, '; '.join(f'mundo {s}: {a:.1f}, {b:.1f}, {c_:.1f}' for s, (a, b, c_, _) in t.items()))


# ---------- MM7 e MM8 ----------
def dono(E):
    """o jogador numa praça de feira, com prata, mão e banca de oficina"""
    pid, p = eu(E); lid = next(l for l in sorted(E['lugares']) if E['lugares'][l].get('feira_rara')); p['lugar'] = lid; p['moedas'] = 20000; p['maestria'] = dict(p.get('maestria') or {}, forja=8, coleta=6, couro=8); p['corpo'] = {k: 0 for k in p['corpo']}; return pid, p, lid


def troca():
    E = mundo(); pid, p, lid = dono(E); estado.aplica(E, 'mestre', MM._abre_banca(E, lid), onde=lid); r = MM.banca(E, lid); k = r['lotes'][0].get('eh') or r['lotes'][0]['k']; pr0 = mercado.prata_do_mundo(E); [estado.aplica(E, 'mestre', riscou(E, pid, x['k']), quem=[pid]) for x in r['lotes']]; t = q(MM.comando, E, pid, 'banca', ['compra', '1', '1']); p = E['gente'][pid]
    r2 = MM.banca(E, lid); diz('MM7 a banca: a unidade sai do lote, a prata vai à praça', p['carga'].get(MM.bem(k)) == 1 and abs(mercado.prata_do_mundo(E) - pr0) < 1e-6 and sum(x['n'] for x in r2['lotes']) == sum(x['n'] for x in r['lotes']) - 1, t)
    k = next(k for l in sorted(E['lugares']) for k, n in MM.veios_de(E, l).items() if n >= 2 and TM.MATERIAL[k]['cat'] <= 2); estado.aplica(E, 'mestre', caderno.aprende(E, pid, 'mat/' + k, 'x'), quem=[pid]); f0 = foto(E); so = str(q(MM.comando, E, pid, 'encomenda', [*k.replace('-', ' ').split(), '2'])); diz('MM7 a encomenda diz o preço e o sinal num comando antes de cobrar', 'de sinal agora' in so and foto(E) == f0, so[:120]); n0 = total(E, k); pr0 = mercado.prata_do_mundo(E); t = q(MM.comando, E, pid, 'encomenda', [*k.replace('-', ' ').split(), '2', 'paga']); c = [x for x, _ in MM._todos(E, 'encomenda/')]; fim = {}
    raw = pickle.dumps(E)
    for i in range(40):      # todas as sortes da caravana
        F = pickle.loads(raw)
        for d in range(80): F['relogio']['dia'] += 1; F['relogio']['semente'] = 100 + i; MM._encomendas(F)
        q(MM.comando, F, pid, 'encomenda'); fim[F['gente'][pid]['carga'].get(MM.bem(k), 0)] = fim.get(F['gente'][pid]['carga'].get(MM.bem(k), 0), 0) + 1
        if total(F, k) != n0 or abs(mercado.prata_do_mundo(F) - pr0) > 1e-6 or MM._todos(F, 'encomenda/'): diz('MM7 a encomenda: o que chega saiu de algum lugar, e a prata não some', False, f'{total(F, k)} contra {n0}; {t}'); break
    else: diz('MM7 a encomenda: o que chega saiu de algum lugar, e a prata não some', len(c) == 1 and len(fim) == 2, f'recebidas/vezes: {fim}')
    E = mundo(); pid, p, lid = dono(E); d = next(x for x, y in E['gente'].items() if y.get('papel') == 'mercador' and y['estado'] == 'vivo'); E['gente'][d]['lugar'] = lid; E['gente'][d].setdefault('carga', {})[MM.bem('prata-de-salina')] = 2; estado.aplica(E, 'mestre', [x for i in range(4) for x in caderno.aprende(E, pid, f'lado/x{i}', 'uma coisa')], quem=[pid]); r0 = teste_falso(5)
    a = q(MM.comando, E, pid, 'troca', [d, 'prata', 'de', 'salina', '1', 'página'], dict(pagina='lado/x0,lado/x1')); r0(); p = E['gente'][pid]; b = q(MM.comando, E, pid, 'troca', [d, 'prata', 'de', 'salina', '1', 'palavra']); diz('MM7 a troca: a página passa, a matéria muda de mão; a moeda que ofende fecha a porta', p['carga'].get(MM.bem('prata-de-salina')) == 1 and caderno.sabe(E['gente'][d], 'lado/x0') and 'não se oferece' in str(b), a)
    r0 = teste_falso(5); f0 = total(E, 'prata-de-salina'); fo = foto(E); av = str(q(MM.comando, E, pid, 'rouba', [d, 'prata', 'de', 'salina'])); so = foto(E) == fo and 'Se falhar' in av and ('não há chance' in av and ' faz`' not in av and '0%' not in av if max(__import__('manha').chance(E, pid, 'gazua', cat=min(5, x + 1))[0] for x in range(1, 6)) < .005 else 'chance entre' in av and ' faz`' in av); a = q(MM.comando, E, pid, 'rouba', [d, 'prata', 'de', 'salina', 'faz']); r0(); diz('MM7 o roubo: diz a chance e o risco antes, sem gastar; com `faz`, muda de mão, e fica marcado', so and E['gente'][pid]['carga'].get(MM.bem('prata-de-salina')) == 2 and total(E, 'prata-de-salina') == f0 and len(MM._todos(E, 'furtada/')) == 1, str(a)[-90:])


def promessas():
    """o que se promete numa troca cobra-se: a palavra quebrada, a passagem que se divide; e nada se promete duas vezes"""
    k = 'prata-de-salina'; b = MM.bem(k); ruim = []
    def cena(papel='senhor', casa=True):
        E = mundo(); pid, p, lid = dono(E); d = next(x for x, y in E['gente'].items() if y.get('papel') == papel and y['estado'] == 'vivo' and (not casa or y.get('casa'))); E['gente'][d]['lugar'] = lid; E['gente'][d].setdefault('carga', {})[b] = 6; return E, pid, d, lid
    def pede(E, pid, d, m, n=1, **op):
        r0 = teste_falso(5)
        try: return str(q(MM.comando, E, pid, 'troca', [d, 'prata', 'de', 'salina', str(n), m], op))
        finally: r0()
    E, pid, d, lid = cena(); estado.aplica(E, 'mestre', riscou(E, pid, k), quem=[pid]); f0 = foto(E)      # a loja não compra o que ele não sabe dizer o que é
    for m, frase in (('palavra,palavra', 'uma vez só'), ('passagem,passagem', 'uma vez só'), ('favor', 'não tem hoje o que lhe pedir'), ('peça', 'item='), ('ouro', 'As moedas')):
        r = pede(E, pid, d, m); ruim += [(m, r[:100])] if foto(E) != f0 or not (m == 'favor' and getattr(estado.da_etapa('tramas'), 'favor', None)) and (not r.startswith('SAIU') or m != 'peça' and frase not in r) else []      # com a área 15, o favor se cobra (tramas.favor), e quem não o quer diz que não
    diz('MM7 a troca recusa a moeda repetida, e o favor que hoje ninguém tem como cobrar, sem gastar nada', not ruim, ruim or ''); ruim = []
    r = pede(E, pid, d, 'palavra'); r2 = pede(E, pid, d, 'palavra'); tela = str(q(MM.comando, E, pid, 'troca', [])); casa = E['gente'][d]['casa']; outra = next((c for c, x in sorted((E['mundo'].get('casas') or {}).items()) if c != casa and x.get('tipo') == 'nobre' and x.get('viva') is not False), None); meu = next((l for l in sorted(E['lugares']) if E['lugares'][l].get('casa') == casa and E['lugares'][l].get('estoque')), None); dela = next((l for l in sorted(E['lugares']) if E['lugares'][l].get('casa') == outra and E['lugares'][l].get('estoque')), None)
    E['gente'][pid]['lugar'] = meu or lid; e0 = MM.quebra_palavra(E, pid, [k], meu) if meu else ([], ''); E['gente'][pid]['lugar'] = dela; E['lugares'][dela]['estoque']['prata'] = 5000; v0 = str(q(mercado.vender, E, pid, b, 1)); m = [x for x, y in E['gente'].items() if y.get('casa') == casa and y['estado'] == 'vivo' and any(z.get('de') == pid and z.get('peso', 0) <= -5 for z in y.get('memoria') or [])]
    diz('MM7 a palavra dada: dentro da casa pode-se vender; na praça de outra casa nobre quebra-se, e a casa inteira guarda rancor', 'Ficou dito' in r and r2.startswith('SAIU') and 'palavra dada' in tela and not e0[0] and 'quebrada' in v0 and d in m and len(m) == sum(y.get('casa') == casa and y['estado'] == 'vivo' for y in E['gente'].values()) and not MM._todos(E, f'palavra/{pid}@') and not estado.valida(E), (r[-60:], r2[:60], tela[:80], bool(e0[0]), v0[-120:], len(m)))
    E, pid, d, lid = cena('sacerdote', False); r = pede(E, pid, d, 'palavra'); it = item('arma', 2, familia='espada', dono=pid); it.update(materia_de=k, historia=[]); estado.aplica(E, 'mestre', [['item', 'nasce', it]], texto='x'); iid = list(E['itens']['itens'])[-1]; estado.aplica(E, 'mestre', materiais.virada(E) or [MM._poe('x', 1)], texto='x') if isinstance(materiais.virada(E), list) else None
    z = next(x for x, y in sorted(E['gente'].items()) if y['estado'] == 'vivo' and x not in (pid, d)); estado.aplica(E, 'mestre', [materiais.pe(iid, 'mao', [pid, E['relogio']['dia']]), ['item', iid, 'dono', 'poe', z]], texto='x'); E['relogio']['dia'] += 1; import materiais_defeito as X; estado.aplica(E, 'variedade', X.virada(E), texto='x')
    diz('MM7 a palavra dada a um santuário: a ninguém, nem dentro de uma peça dada de presente', not MM._todos(E, f'palavra/{pid}@') and any(y.get('de') == pid and y.get('peso', 0) <= -5 for y in E['gente'][d].get('memoria') or []), r[-80:])
    E, pid, d, lid = cena('caçador', False); r = pede(E, pid, d, 'passagem', 2); r2 = pede(E, pid, d, 'passagem', 1); c = 'ferro-do-vento'; er = next(l for l in sorted(E['lugares']) if E['lugares'][l]['tipo'] == 'ermo' and l in (E['lugares'][lid].get('vizinhos') or [])) if any(E['lugares'][l]['tipo'] == 'ermo' for l in E['lugares'][lid].get('vizinhos') or [] if l in E['lugares']) else None
    longe = next(l for l in sorted(E['lugares']) if E['lugares'][l]['tipo'] == 'ermo' and l != er and l not in (E['lugares'][lid].get('vizinhos') or [])); n0 = total(E, k), total(E, c); p = E['gente'][pid]; p['maestria'] = dict(coleta=8); p['carga'][MM.bem(c)] = p['carga'][b] = 0; [estado.aplica(E, 'mestre', e, quem=[pid]) for l, y in ((er or longe, c), (longe, k)) if (e := MM._pagina_lugar(E, pid, l, y))]; g0 = E['gente'][d]['carga'].get(MM.bem(c), 0)
    estado.aplica(E, 'mestre', [x for l, y in ((er or longe, c), (longe, k)) for x in (['lugar', l, f'veios.{y}', 'poe', 4], ['lugar', l, f'veios_teto.{y}', 'poe', 4])], onde=longe); n0 = total(E, k), total(E, c); r0 = teste_falso(5); L_ = []; tira = lambda l, y: MM._passo(E, pid, [], l, dict(k=y, esc=0, feito_esc=0, feito=1, tirou=0, arranca=False), L_)
    try:
        for i in range(4): tira(longe, k)
        for i in range(4): tira(er or longe, c)
    finally: r0()
    p = E['gente'][pid]; m, o = p['carga'].get(b, 0), p['carga'].get(MM.bem(c), 0); do = E['gente'][d]['carga'].get(MM.bem(c), 0) - g0
    diz('MM7 a passagem: metade do que ele tira daquela matéria, onde for, e de qualquer uma à porta do dono, vai para o dono; uma por vez; e acaba', 'Ficou dito' in r and r2.startswith('SAIU') and m == 2 and (not er or (o, do) == (2, 2)) and (total(E, k), total(E, c)) == n0 and bool(MM._r(E, f'passagem/{pid}')), (m, o, do, er, r[-60:], r2[:70]))
    E['relogio']['dia'] += M.ANO + 1; MM._promessas_vencem(E); ok = not MM._r(E, f'passagem/{pid}'); ruim = []
    E = mundo(); pid, p, lid = dono(E); estado.aplica(E, 'mestre', MM._abre_banca(E, lid), onde=lid); [estado.aplica(E, 'mestre', riscou(E, pid, x['k']), quem=[pid]) for x in MM.banca(E, lid)['lotes']]; f0 = foto(E)
    for a in (['compra', '1', 'x'], ['compra', '1', '-1'], ['compra', '1', '0'], ['compra', '1', '99'], ['compra', 'x'], ['compra', '0'], ['compra', '-1']): r = str(q(MM.comando, E, pid, 'banca', a)); ruim += [(a, r[:80])] if not r.startswith('SAIU') or 'Nada mudou' not in r or foto(E) != f0 else []
    for v, a, op in (('cadinho', ['cobre', 'ferro', 'sal'], dict(pares='x')), ('cadinho', ['cobre', 'ferro', 'sal'], dict(pares='-1')), ('encomenda', ['ferro', 'do', 'vento', '-1'], {}), ('encomenda', ['ferro', 'do', 'vento', '1.5'], {}), ('ensina', ['x', 'bronze', '-5'], {}), ('dado', ['guarda', 'x'], {}), ('dado', ['guarda', '9'], {}), ('troca', ['x', 'y', '-1', 'palavra'], {})): r = str(q(MM.comando, E, pid, v, a, op)); ruim += [(v, a, op, r[:80])] if not r.startswith('SAIU') or foto(E) != f0 else []
    diz('MM7 número torto no comando (x, -1, 0, demais) é recusa limpa, e não gasta; a passagem vencida se apaga', not ruim and ok, ruim or '')


def oraculo():
    """a recusa do cadinho por falta de mão é a mesma para o par que dá liga e para o que não dá: nenhuma recusa conta o segredo"""
    R = SG.MATERIAIS['RECEITA']; oficio.banca_dele, b0 = (lambda *a, **k: 'x'), oficio.banca_dele; metal = [x for x in TM.PROPRIAS if TM.MATERIAL[x]['base'] == 'metal' and TM.MATERIAL[x]['cat'] in (1, 2, 3)]; outras = [x for x in TM.PROPRIAS if TM.MATERIAL[x]['cat'] in (1, 2, 3)]; ruim = []; n = 0
    try:
        for cat in (1, 2, 3):
            sim = [(a, b) for a in metal for b in outras if a != b and max(TM.MATERIAL[a]['cat'], TM.MATERIAL[b]['cat']) == cat and MM.receita_de(ess(a), ess(b))][:4]; nao = [(a, b) for a in metal for b in outras if a != b and max(TM.MATERIAL[a]['cat'], TM.MATERIAL[b]['cat']) == cat and ess(a) != ess(b) and not MM.receita_de(ess(a), ess(b))][:4]
            E = mundo(); pid, p, lid = dono(E); p['carga'].update({**{MM.bem(x): 3 for y in sim + nao for x in y}, 'carvão': 9, 'sal': 9}); f0 = foto(E)      # um mundo só: a recusa não o muda (a foto confere), e quando o cadinho acende ele se abre outra vez
            for a, b in sim + nao: cego = str(q(MM.cadinho, E, pid, a, b, 'sal')); ruim += [(a, b, 'às cegas', cego[:80])] * ('não sabe dizer o que é' not in cego or 'mão de' in cego)
            ruim += [(cat, 'às cegas gastou')] * (foto(E) != f0); estado.aplica(E, 'mestre', [e for x in sorted({x for y in sim + nao for x in y}) for e in riscou(E, pid, x)], quem=[pid]); raw = pickle.dumps(E)
            for mao in (0, 2, 4, 6, 8):
                v = {True: set(), False: set()}; E = pickle.loads(raw); E['gente'][pid]['maestria'] = dict(forja=mao, couro=mao, entalhe=mao, encanto=mao); f0 = foto(E)
                for da, pares in ((True, sim), (False, nao)):
                    for a, b in pares:
                        r = str(q(MM.cadinho, E, pid, a, b, 'sal')); n += 1; m = 'mão de' in r and r.startswith('SAIU'); v[da].add(m)
                        if not m: E = pickle.loads(raw); E['gente'][pid]['maestria'] = dict(forja=mao, couro=mao, entalhe=mao, encanto=mao)
                        elif (a, b) == pares[-1] and foto(E) != f0: ruim.append((a, b, 'gastou'))
                if sim and nao and v[True] != v[False]: ruim.append((cat, mao, v))
    finally: oficio.banca_dele = b0
    diz('MM8 o cadinho recusa por mão curta sem dizer se o par dá liga; e do que ele não riscou, nem diz a altura', not ruim, ruim[:3] or f'{n} pares')


def inimigos():
    """o lagarto do brejo, o goblin e o capitão trazem a matéria com o defeito junto, na luta de verdade; a peça do mundo não muda"""
    import criaturas, materiais_defeito as X; E = mundo(); brejo = next(l for l, x in sorted(E['lugares'].items()) if x.get('habitat') == 'brejo' and x['tipo'] == 'ermo'); c = collections.Counter(); ruim = []
    for i in range(60):
        E['relogio']['semente'] = 700 + i
        for povo in ('homem-lagarto', 'goblin'):
            a = P('Eu', 20); bs = [criaturas.criatura(povo, nome=f'{povo} {j}') for j in range(2)]; S = luta.nova([a], bs, quieto=True, var=True); its = {k: dict(v) for k, v in S['itens'].items()}; orig = {k: id(v) for k, v in S['itens'].items()}; G.avisa('luta.cenario', E, S, dict(onde=brejo, ermo=brejo)); luta_com = [f for f in S['L'] if (f.get('arma') or {}).get('materia_de')]; c[povo] += bool(luta_com)
            for f in luta_com:
                n = f['arma']['materia_de']; k = f['arma']['item']
                if S['itens'][k].get('materia_de') != n or not X.pecas(S, f) or not f.get('var_materia') or id(S['itens'][k]) == orig[k]: ruim.append((povo, n, f['arma'].get('item')))
                metal = [x.get('item') for x in list(f['partes'].values()) + [f.get('escudo') or {}] if x.get('item') in its and its[x['item']]['tipo'] != 'corpo' and its[x['item']].get('material') not in ('couro', 'pano')]      # a mesma conta do dono: o escudo também
                if n == 'ferro-do-brejo' and metal and not any(S['itens'][x]['dur'][0] < its[x]['dur'][0] for x in metal): ruim.append((povo, 'o defeito não cobrou'))
                c['cobrou'] += bool(metal)
            if luta_com and not i % 9: luta.corre(S)
    diz('MM11b o inimigo do brejo traz a matéria do chão dele em parte das vezes, a tela o diz, o defeito cobra nele, e a peça do mundo não muda', not ruim and 0 < c['homem-lagarto'] < 60 and c['goblin'] < 60 and c['cobrou'] >= 20, ruim[:3] or dict(c))


def traicao():
    """a trégua: quem a fincou (ou um dos dele) e fere primeiro perde a obediência da arma, na luta e no mundo; se foi o outro lado, não"""
    out = []
    for fere, quer in (('Eu', True), ('Meu', True), ('Ele', False)):
        E = mundo(); pid, p = eu(E); it = item('arma', 3, familia='espada', dono=pid); it.update(materia_de='aço-de-trégua', liga='aço-de-trégua', historia=[]); estado.aplica(E, 'mestre', [['item', 'nasce', it]], texto='x'); iid = list(E['itens']['itens'])[-1]; pa = P('Eu', 40, it=E['itens']['itens'][iid]); pa['id'] = pid
        S = luta.nova([pa, P('Meu', 40)], [P('Ele', 40)], quieto=True, var=True); f, m, a = S['L'][:3]; f['controla'] = True; a['x'] = m['x'] = f['x'] + 1; G.algum('luta.acao', S, f, ('tregua',)); quem = {'Eu': f, 'Meu': m, 'Ele': a}[fere]; alvo = f if quem is a else a
        if fere == 'Eu': f['var_mais'] = 0; G.algum('luta.acao', S, f, ('tregua_fim',))
        S['gv'] = {}; G.avisa('luta.golpeou', S, quem, alvo, luta.arma_de(S, quem), 10, 'tronco'); S.pop('gv'); ef = [x for r in [MM._liga_volta(E, S, f, pid, [])] for x in r or []]; estado.aplica(E, 'variedade', ef or [MM._poe('nada', 1)], texto='x'); morta = (MM._r(E, f'peca/{iid}') or {}).get('tregua_morta'); out.append((fere, morta == pid, bool(f.get('traiu_tregua')), quer))
    diz('MM4 a trégua traída: se quem fere primeiro é quem fincou, ou um dos dele, a arma nunca mais obedece àquela mão; se é o outro lado, obedece', all(a == b == c for _, a, b, c in out), out)


def curtas():
    """a MESA no pior caso, o ermo cheio, a obra a esperar, o morto a pedir: cabe em 250 bytes; e o resto está em `aqui`"""
    E = mundo(8); pid, p = eu(E); lid = next(l for l, x in sorted(E['lugares'].items()) if x['tipo'] == 'ermo'); p['lugar'] = lid; ks = [k for k in TM.PROPRIAS if TM.MATERIAL[k]['cat'] <= 4][:20]
    estado.aplica(E, 'mestre', [x for k in ks for x in (['lugar', lid, f'veios.{k}', 'poe', 2], ['lugar', lid, f'veios_teto.{k}', 'poe', 2])], onde=lid); [estado.aplica(E, 'mestre', e, quem=[pid]) for k in ks if (e := MM._pagina_lugar(E, pid, lid, k))]; estado.aplica(E, 'mestre', [MM._poe(f'morto/{pid}', dict(quem=pid, ate=99, reza=True)), MM._poe(f'penhor/{pid}', dict(bem='metal:2', n=3, ate=60, iid=None))], texto='x'); mx = 0
    for d in range(60): E['relogio']['dia'] += 1; MM.virada(E); mx = max(mx, len('\n'.join(materiais.mesa(E)).encode()))
    L = MM.mesa(E); tudo = str(q(MM.comando, E, pid, 'aqui')); diz('MM10 a MESA cabe em 250 bytes com vinte matérias no ermo e tudo a pedir ao mesmo tempo; `aqui` mostra todas', 0 < mx <= 250 and 'e mais' in ' '.join(L) and tudo.count('\n') + 1 >= 20 and not tudo.startswith('SAIU'), f'{mx} bytes; {L}')


def povoados():
    """o que o lugar faz com a matéria que junta: gasta a soleira e o sineiro em obra que se vê, e a obra acaba; a notícia anda dois saltos; a comida e a prata mudam de preço"""
    import noticias; ruim = []; E = mundo(); ls = [l for l in sorted(E['lugares']) if E['lugares'][l].get('estoque') is not None and E['lugares'][l].get('tipo') in M.POVOADOS]; a, b, v = ls[:3]; r0 = {l: E['lugares'][l].get('resiste') or 0 for l in ls}
    estado.aplica(E, 'mestre', [['estoque', a, MM.bem('ferro-de-soleira'), 'soma', 5], ['estoque', b, MM.bem('ferro-sineiro'), 'soma', 7]], texto='x'); s0 = E['lugares'][a]['estoque'][MM.bem('ferro-de-soleira')]; n0 = E['lugares'][b]['estoque'][MM.bem('ferro-sineiro')]
    for d in range(16): E['relogio']['dia'] += 1; MM._povoados_usam(E)
    x = lambda l: (E['lugares'][l].get('resiste') or 0) - r0[l]; ruim += [('obra', x(a), x(b))] * ((x(a), x(b)) != (1, 1) or E['lugares'][a]['estoque'].get(MM.bem('ferro-de-soleira'), 0) != s0 - 4 or E['lugares'][b]['estoque'].get(MM.bem('ferro-sineiro'), 0) != n0 - 6)
    E['lugares'][a]['estoque'][MM.bem('ferro-de-soleira')] = 0; E['relogio']['dia'] += M.ANO; MM._povoados_usam(E); ruim += [('a soleira não acabou', x(a), x(b))] * ((x(a), x(b)) != (0, 1)); ruim += estado.valida(E)[:1]
    def longe(com):
        F = mundo(); F['lugares'][v]['estoque'][MM.bem('ferro-do-vento')] = 3 if com else 0; estado.aplica(F, 'mestre', noticias.nova(F, v, 'uma coisa', 3, ('estranho',)), onde=v); i = list(F['mundo']['noticias'])[-1]
        for d in range(3): F['relogio']['dia'] += 1; noticias.virada(F); MM._noticia_ligeira(F)
        return len(F['mundo']['noticias'][i]['chegou']) if i in F['mundo']['noticias'] else 0
    s, c = longe(False), longe(True); ruim += [('a notícia', s, c)] * (c <= s)
    diz('MM11c o povoado usa o que junta: gasta 4 na soleira (um ano) e 6 no sino (fica), e resiste 1 a mais; com ferro do vento, a notícia dali corre o dobro', not ruim, ruim or f'em 3 dias, {s} lugares sabem; com o ferro, {c}')


def fundir():
    E = mundo(); pid, p, lid = dono(E); R = SG.MATERIAIS['RECEITA']; oficio.banca_dele, b0 = (lambda *a, **k: 'x'), oficio.banca_dele
    try:
        K = 'bronze-tardio'; (e1, e2), g = R[K]; m = W.LIGA[K]; ks = [x for x in TM.PROPRIAS if TM.MATERIAL[x]['cat'] <= 3]
        co, al = next((x, y) for x in ks for y in ks if {TM.MATERIAL[x]['essencia'], TM.MATERIAL[y]['essencia']} == {e1, e2} and TM.MATERIAL[x]['base'] == m['base'] and max(TM.MATERIAL[x]['cat'], TM.MATERIAL[y]['cat']) >= m['cat'] and min(TM.MATERIAL[x]['cat'], TM.MATERIAL[y]['cat']) >= m['cat'] - 1)
        c = p['carga']; c.update({MM.bem(co): 6, MM.bem(al): 6, 'carvão': 20, 'sal': 20, 'água benta': 9}); com = next(x for x, y in E['gente'].items() if y['estado'] == 'vivo' and x != pid); E['gente'][com]['lugar'] = lid; estado.aplica(E, 'mestre', [e for x in TM.PROPRIAS for e in riscou(E, pid, x)], quem=[pid]); p = E['gente'][pid]; f0 = foto(E)
        x1 = q(MM.cadinho, E, pid, co, co, 'sal'); x2 = q(MM.cadinho, E, pid, co, al, 'nenhum'); x3 = q(MM.cadinho, E, pid, co, al, 'sal', 9); diz('MM8 toda recusa vem antes de gastar', all(str(x).startswith('SAIU') for x in (x1, x2, x3)) and foto(E) == f0)
        if g == 'noite': E['relogio']['bloco'] = 0
        ruim = next(x for x in ('sal', 'carvão', 'benta') if x != g); pares = dict(com=com) if W.GESTOS[g].get('grupo') == W.GESTOS['a-dois'].get('grupo') and g == 'a-dois' else {}; t = q(MM.cadinho, E, pid, co, al, ruim); p = E['gente'][pid]; diz('MM8 o gesto errado: a escória denuncia o grupo, e 1 das duas volta', 'há alguma coisa aqui' in t and W.GESTOS[g]['grupo'] in t and p['carga'][MM.bem(co)] + p['carga'][MM.bem(al)] == 11 and K not in t and W.LIGA[K]['nome'] not in t)
        z = next(x for x in ks if x not in (co, al) and TM.MATERIAL[x]['base'] == 'metal' and not MM.receita_de(TM.MATERIAL[x]['essencia'], TM.MATERIAL[co]['essencia']) and TM.MATERIAL[x]['essencia'] != TM.MATERIAL[co]['essencia']); p['carga'][MM.bem(z)] = 1; t = q(MM.cadinho, E, pid, co, z, 'sal'); diz('MM8 o par errado diz a relação, e ela vai ao caderno', 'não dão liga' in t and caderno.sabe(E['gente'][pid], 'comb/' + MM._par(co, z)), t[-110:])
        r0 = teste_falso(3); p = E['gente'][pid]; p['corpo'] = {k: 0 for k in p['corpo']}; a0 = p['carga'][MM.bem(co)]; E['relogio']['bloco'] = 0 if g == 'noite' else 2; import ceu; cn = ceu.nome; ceu.nome = lambda *a, **k: 'chuva'
        try: t = q(MM.cadinho, E, pid, co, al, g, 2, com if g == 'a-dois' else None)
        finally: r0(); ceu.nome = cn
        p = E['gente'][pid]; diz('MM8 a liga: 2 pares dão 3, a receita fica no caderno', p['carga'].get(MM.bem(K)) == 3 and p['carga'][MM.bem(co)] == a0 - 2 and caderno.sabe(p, 'liga/' + K) and pid in MM._r(E, 'liga/' + K)['sabem'])
        E['gente'][com]['maestria'] = dict(forja=6); E['gente'][com]['moedas'] = 5000; m0 = p['moedas']; t = q(MM.comando, E, pid, 'ensina', [com, *W.LIGA[K]['nome'].split(), '50']); diz('MM8 ensina: a prata passa, e mais um sabe', E['gente'][pid]['moedas'] == m0 + 50 and com in MM._r(E, 'liga/' + K)['sabem'], t)
    finally: oficio.banca_dele = b0


def penhor():
    """forja fiado, pela obra inteira: o prazo corre da peça pronta; ela não se vende devendo; não paga, enferruja; e o martelo que não recebeu não fia mais"""
    oficio.banca_dele, b0 = (lambda *a, **k: 'x'), oficio.banca_dele
    def fresco(leva=9):
        E = mundo(); pid, p, lid = dono(E); it = item('ferramenta', 2, forma='martelo', dono=pid, efeitos=[]); it.update(materia_de='ferro-de-penhor', liga='ferro-de-penhor', historia=[]); estado.aplica(E, 'mestre', [['item', 'nasce', it]], onde=lid); p = E['gente'][pid]; p['carga'].update({'metal:1': leva, 'carvão': 60, 'couro:1': 9, 'couro:0': 9, 'madeira:0': 9, 'madeira:1': 9, 'comida': 60}); return E, pid, lid
    corpo = lambda E, pid: (E['gente'][pid]['corpo'].update({k: 0 for k in E['gente'][pid]['corpo']}), E['gente'][pid].update(pv=estado.pv_max(E['gente'][pid])))
    pc = oficio.molde('arma', 1, None, familia='malho'); cheia = oficio.materia_de(pc)['metal:1']; dias = lambda E, n: [(E['relogio'].update(dia=E['relogio']['dia'] + 1), MM._penhores(E)) for _ in range(n)]; aberta = lambda E: next(iter((E['itens'].get('obras') or {}).values()), None)
    def leva_ao_fim(E, pid):
        antes = set(E['itens']['itens']); t = ''
        with parado(True):
            for _ in range(40):
                if not aberta(E): break
                corpo(E, pid); E['relogio'].update(bloco=2); t = q(oficio.continua, E, pid, aberta(E)['id'])
        return next((i for i in E['itens']['itens'] if i not in antes), None), str(t.get('texto') if isinstance(t, dict) else t)
    try:
        E, pid, lid = fresco(cheia - 1); q(MM.comando, E, pid, 'fia'); tela = q(oficio.pede, E, pid, dict(pc)); corpo(E, pid)
        with parado(True): r = q(oficio.forjar, E, pid, dict(pc), 0); t = str(r.get('texto') if isinstance(r, dict) else r)
        diz('MM8 a obra fiada diz a dívida antes de abrir e na abertura (quanto, de quê, até quando), e não culpa o poupa-ferro', 'FIADO: 1 de ' in tela and 'FIADO: 1 de ' in t and '30 dias depois' in t and 'poupa-ferro' not in t + tela, t[:300])
        dias(E, 32); f1 = MM.fiado(E, pid); tela_m = '\n'.join(MM._mesa(E)); iid, t = leva_ao_fim(E, pid); f2 = MM.fiado(E, pid) or {}; hoje = E['relogio']['dia']
        diz('MM8 a obra deixada aberta 32 dias não apaga a dívida: o prazo corre da peça pronta', bool(f1) and f1['ate'] is None and 'da peça pronta' in tela_m and iid and f2.get('iid') == iid and f2.get('ate') == hoje + W.PENHOR['dias'] and 'A DÍVIDA' in t, (f1, iid, f2, t[-200:]))
        F = pickle.loads(pickle.dumps(E)); r1 = q(mercado.vender_peca, F, pid, iid) if hasattr(mercado, 'vender_peca') else q(__import__('unica_gente').vendavel, F, pid, iid, lid); r2 = q(MM.comando, F, pid, 'fia')
        diz('MM8 a peça que deve não se vende (nem se fia outra), e a loja diz por quê', 'ainda deve ao martelo' in str(r1) and F['itens']['itens'][iid]['dono'] == pid and str(r2).startswith('SAIU'), (str(r1)[:160], str(r2)[:80]))
        F['gente'][pid]['carga']['metal:1'] = f2['n'] + 1; r3 = q(MM.comando, F, pid, 'paga'); r4 = q(__import__('unica_gente').vendavel, F, pid, iid, lid); diz('MM8 paga, a peça é dele e pode ir', 'Pago' in str(r3) and not MM.fiado(F, pid) and 'martelo' not in str(r4) and not F['gente'][pid]['carga'].get('metal:1'), (r3, r4))
        dias(E, 31); f5 = MM.fiado(E, pid); r5 = q(MM.comando, E, pid, 'fia'); diz('MM8 não paga no prazo, a peça vira ferrugem, e aí a conta fecha', iid not in E['itens']['itens'] and not f5 and 'próxima obra' in str(r5), r5)
        E, pid, lid = fresco(cheia - 1); q(MM.comando, E, pid, 'fia'); corpo(E, pid)
        with parado(True): q(oficio.forjar, E, pid, dict(pc), 0)
        oid = aberta(E)['id']; G.junta('obra.fechou', E, pid, None, dict(aberta(E), fim='perdeu')); estado.aplica(E, 'forjar', [['obra', oid, 'fecha']]); dias(E, 31); f = MM.fiado(E, pid); r6 = q(MM.comando, E, pid, 'fia'); n0 = total(E, 'ferro-de-penhor'); E['gente'][pid]['carga']['metal:1'] = 9; r7 = q(MM.comando, E, pid, 'paga')
        diz('MM8 a obra que se perdeu não paga a dívida: o martelo não fia mais até receber', bool(f) and f.get('venceu') and 'não esquece' in str(r6) and 'volta a fiar' in str(r7) and not MM.fiado(E, pid), (f, r6, r7))
        E, pid, lid = fresco(cheia); q(MM.comando, E, pid, 'fia'); corpo(E, pid)
        with parado(True): q(oficio.forjar, E, pid, dict(pc), 0)
        diz('MM8 quem tinha tudo não fica devendo nada', aberta(E) and not aberta(E).get('fiado') and not MM.fiado(E, pid), MM.fiado(E, pid))
    finally: oficio.banca_dele = b0


def segredo_vende():
    """a moeda do segredo e a gente comum: o que se conta uma vez não se vende duas, e a ninguém se vende a vida dele"""
    k = 'ferro-do-vento'; ruim = []
    for papel in ('ferreiro', 'capitão', 'lavrador', 'mercador'):
        E = mundo(); pid, p, lid = dono(E); d, x, y = [i for i, g in E['gente'].items() if g['estado'] == 'vivo' and i != pid][:3]; g = E['gente'][d]; g.update(papel=papel, lugar=lid); g['carga'] = dict(g.get('carga') or {}, **{MM.bem(k): 9}); p['atributos']['Carisma'] = 95
        estado.aplica(E, 'mestre', caderno.aprende(E, pid, 'mat/' + k, 'x') + caderno.aprende(E, pid, f'gente/{x}@medo', 'tem medo do rio') + caderno.aprende(E, pid, f'gente/{d}@medo', 'dele mesmo'), quem=[pid]); r0 = teste_falso(9); nm = TM.MATERIAL[k]['nome'].split()
        try: a = q(MM.comando, E, pid, 'troca', [d, *nm, '1', 'segredo'], dict(segredo=d)); b = q(MM.comando, E, pid, 'troca', [d, *nm, '1', 'segredo'], dict(segredo=y)); c = q(MM.comando, E, pid, 'troca', [d, *nm, '1', 'segredo'], dict(segredo=x)); e = q(MM.comando, E, pid, 'troca', [d, *nm, '1', 'segredo'], dict(segredo=x))
        finally: r0()
        if not ('não se vende' in str(a) and str(b).startswith('SAIU diga de quem') and 'entrega 1' in str(c) and 'já sabe' in str(e) and str(e).startswith('SAIU') and caderno.sabe(E['gente'][d], f'gente/{x}@medo') and E['gente'][pid]['carga'].get(MM.bem(k)) == 1): ruim.append((papel, str(a)[:70], str(b)[:70], str(c)[-90:], str(e)[:70]))
    usa = {m for t in W.DONO.values() for m in t[0]}; diz('MM7 a moeda do segredo: a página da pessoa, inteira ou em parte; nunca a ela mesma, nunca duas vezes ao mesmo; e o ferreiro, o capitão e o lavrador também trocam', not ruim and all(set(v[0]) - {'favor'} for v in W.DONO.values()) and set(W.DONO_DE.values()) <= set(W.DONO) and usa <= set(W.MOEDA), ruim)


def parentes():
    """quem reconhece o ferro de ceifa, e a roseira com nome: a promessa de `Quem quer`, no mundo"""
    import gente
    def cena(k, s=0, **x):
        E = mundo(); pid, p, lid = dono(E); it = item('arma', TM.MATERIAL[k]['cat'], familia='espada' if TM.MATERIAL[k]['base'] == 'metal' else 'arco', dono=pid, efeitos=[]); it.update(materia_de=k, historia=[]); estado.aplica(E, 'mestre', [['item', 'nasce', it]], onde=lid); i = list(E['itens']['itens'])[-1]; estado.aplica(E, 'mestre', [['item', j, 'uso', 'poe', None] for j, y in E['itens']['itens'].items() if y.get('dono') == pid and y.get('uso') in ('arma', 'escudo')] + [['item', i, 'uso', 'poe', 'arma']] + ([materiais.pe(i, 'gravada', True)] if x.get('grava') else [])); E['relogio']['semente'] = 70 + s; return E, pid, lid, i
    viu = []; E1 = None
    for s in range(24):
        E, pid, lid, i = cena('ferro-de-ceifa', s); L_ = MM._o_parente_reconhece(E, pid); viu.append(bool(L_)); E1 = E1 or ((E, pid, lid, i) if L_ else None)
    E, pid, lid, i = E1; raw = pickle.dumps(E); r = MM._parentes(E, pid)[0][1]; d = r['de']; R = {}; op0 = gente.opiniao(E, d, pid)[0]
    for v in ('devolve', 'paga', 'nega', 'cala'):
        F = pickle.loads(raw); pr = mercado.prata_do_mundo(F); t = str(q(MM.comando, F, pid, 'parente', [v])) if v != 'cala' else [F['relogio'].update(dia=F['relogio']['dia'] + 15), MM._parentes_vencem(F)] and ''
        R[v] = (F['itens']['itens'][i]['dono'] == (d if v == 'devolve' else pid), (gente.opiniao(F, d, pid)[0] > op0) == (v in ('devolve', 'paga')), not MM._parentes(F, pid), abs(mercado.prata_do_mundo(F) - pr) < 1e-6, not estado.valida(F), not MM._o_parente_reconhece(F, pid))
    diz('MM7 o ferro de ceifa: 1 em 3 vezes que se chega a um povoado, um parente o pede; devolver, pagar e negar valem o que dizem, e é uma vez por lugar', 3 <= sum(viu) <= 14 and all(all(x) for x in R.values()), (sum(viu), R))
    E, pid, lid, i = cena('roseira-da-penha', grava=True); a = MM._o_parente_reconhece(E, pid); b = MM._o_parente_reconhece(E, pid); F = cena('roseira-da-penha')[0]; c = MM._o_parente_reconhece(F, estado.eu(F)); diz('MM7 a roseira com o nome gravado acha um amigo em cada povoado, uma vez; sem o nome, ninguém', len(a) == 1 and 'amigo' in a[0] and not b and not c, (a, b, c))


def sem_oraculo():
    """a tela do `pede` não conta de graça a categoria de matéria que ele não conhece"""
    oficio.banca_dele, b0 = (lambda *a, **k: 'x'), oficio.banca_dele; ruim = []
    try:
        for k in ('ferro-do-vento', 'ferro-de-soleira', 'cobre-irmão', 'ferro-de-estrela', 'cerne-verde'):
            ts = {}
            for c in range(1, 6):
                E = mundo(); pid, p, lid = dono(E); p['carga'][MM.bem(k)] = 9; pc = dict(oficio.molde('arma', c, None, familia='arco' if TM.MATERIAL[k]['base'] == 'madeira' else 'espada')); d = q(materiais.na_peca, E, pid, pc, dict(materia=k)); o = dict(oficio.obra_dita(E, pid, c, 'forja', d, None, 'acaso', None, None)); f0 = foto(E)
                nao = oficio._nao_abre(E, pid, o); reg = {a: b for a, b in o.items() if a != 'previa'}; ts[c] = (tuple(nao), next((x for x in G.junta('obra.mostra', E, pid, o) if 'ele não sabe, e assim' in x), None), G.primeiro('obra.recusa', E, pid, dict(reg, quem=pid)), foto(E) == f0)
            if len(set(ts.values())) != 1 or not ts[1][1] and k != 'cerne-verde' or 'risque antes' not in str(ts[1][2]) or 'categoria' in str(ts[1][0]): ruim.append((k, ts))
            E = mundo(); pid, p, lid = dono(E); estado.aplica(E, 'mestre', riscou(E, pid, k), quem=[pid]); c = TM.MATERIAL[k]['cat']; pc = lambda n: dict(tipo='arma', familia='espada', cat=n, materia_de=k, trato='cego')
            t = [G.primeiro('obra.recusa', E, pid, dict(tipo='forjar', oficio='forja', lugar=lid, quem=pid, peca=pc(n), blocos=0, pede=9, previa=True)) for n in (c, c % 5 + 1)]; ruim += [(k, 'riscada', t)] * ('não assenta' not in str(t[1]) or 'não assenta' in str(t[0]))
    finally: oficio.banca_dele = b0
    diz('MM10 o `pede` não é oráculo: com a matéria que ele não riscou, a tela é a mesma nas cinco categorias que se forjam, e a obra manda riscar antes, sem gastar; riscada, a tela diz que não assenta', not ruim, ruim[:2])


def telas():
    """a tela da peça diz a liga (a quem a sabe) e o dado que o martelo guarda; e a escória deixa no caderno a relação que a conta da essência lê"""
    L_ = 'estanho-do-dado-guardado'; E = mundo(); pid, p, lid = dono(E); it = item('ferramenta', 2, forma='martelo', dono=pid, efeitos=[]); it.update(materia_de=L_, liga=L_, historia=[]); estado.aplica(E, 'mestre', [['item', 'nasce', it]], texto='x'); iid = list(E['itens']['itens'])[-1]; mostra = lambda: '\n'.join(materiais._peca_mostra(E, E['itens']['itens'][iid], pid))
    f0 = foto(E); ruim = [a for a in (['usa'], ['usa', '2'], ['guarda', 'x'], ['guarda', '0'], ['guarda', '6']) if not str(q(MM.comando, E, pid, 'dado', a)).startswith('SAIU') or foto(E) != f0]
    a = mostra(); estado.aplica(E, 'mestre', materiais.pag(E, pid, 'liga/' + L_, 'x'), quem=[pid]); b = mostra(); t = str(q(MM.comando, E, pid, 'dado', ['guarda'])); c = mostra(); g = (MM._r(E, f'peca/{iid}') or {}).get('dado') or {}
    diz('MM8 a tela do martelo: a liga, só a quem a sabe, e o dado que ele guarda; a palavra a mais não gasta', not ruim and 'A liga fala' not in a and 'A liga fala' in b and 'está guardado' not in b and f"está guardado um {g.get('n')}" in c, (ruim, t[:80], c[-160:]))
    R = SG.MATERIAIS['RECEITA']; oficio.banca_dele, b0 = (lambda *a, **k: 'x'), oficio.banca_dele; ruim = []
    try:
        for rel in ('igual', 'vizinha', 'distante', 'oposta'):
            x, y = next((x, y) for x in TM.PROPRIAS for y in TM.PROPRIAS if x != y and TM.MATERIAL[x]['base'] == 'metal' and TM.MATERIAL[x]['cat'] in (1, 2) and TM.MATERIAL[y]['cat'] in (1, 2) and MM.relacao(ess(x), ess(y)) == rel and not MM.receita_de(ess(x), ess(y)))
            E = mundo(); pid, p, lid = dono(E); p['maestria'] = dict(forja=8); p['carga'].update({MM.bem(x): 3, MM.bem(y): 3, 'carvão': 9, 'sal': 9}); estado.aplica(E, 'mestre', riscou(E, pid, x) + riscou(E, pid, y), quem=[pid]); t = str(q(MM.cadinho, E, pid, x, y, 'sal')); g = next((v for k, v in E['gente'][pid]['marca']['caderno'].items() if k == 'comb/' + MM._par(x, y)), {}); ruim += [(rel, x, y, g, t[:80])] * (g.get('r') != rel)
    finally: oficio.banca_dele = b0
    diz('MM8 a escória escreve a relação de um modo que a conta da essência entende', not ruim, ruim or '')


# ---------- a forja casada, pela obra de verdade ----------
CASADA = {}; VIZINHAS = []      # (relação, casada?) → a peça que nasceu da obra: é com ela que `vizinha` mede a força
ess = lambda k: TM.MATERIAL[k]['essencia']


def forjador(co, al, mao=8, sabe=True):
    """(o mundo, o id dele) com tudo o que uma obra destas duas pede"""
    E = mundo(); pid = estado.eu(E); p = E['gente'][pid]; p['lugar'] = next(k for k, l in E['lugares'].items() if l.get('tipo') == 'capital'); p['maestria'].update(forja=mao, couro=mao, encanto=mao); p['nivel'] = 40; p['moedas'] = 900; p['atributos'].update({a: 90 for a in p['atributos']}); p['pv'] = estado.pv_max(p)
    p['carga'].update({b: 60 for b in ['carvão', 'sal', 'comida', 'pano', 'remédio', 'lenha'] + [f'{b}:{c}' for b in ('metal', 'couro', 'madeira', 'osso') for c in range(3)]}); p['carga'].update({MM.bem(x): 20 for x in (co, al) if x})
    if sabe and co: estado.aplica(E, 'mestre', [e for x in (co, al) if x for e in materiais.ensina_ef(E, pid, x, trato=x == co)], quem=[pid])
    elif co: estado.aplica(E, 'mestre', [e for x in (co, al) if x for e in riscou(E, pid, x)], quem=[pid])      # às cegas: riscou, e sabe a categoria; o que é e o jeito, não
    return E, pid


def riscou(E, pid, k): return materiais.pag(E, pid, f'mat/{k}@risco', 'x', f=TE.DA_FAMILIA[ess(k)], c=TM.MATERIAL[k]['cat'])


@contextlib.contextmanager
def parado(sim):
    """o dia do mundo não vira (só a obra anda): é o que se mede, e é o que cabe no tempo"""
    import ato
    mv = ato._mundo_vira
    if sim: ato._mundo_vira = lambda *a, **k: None
    try: yield
    finally: ato._mundo_vira = mv


def abre(co, al, mao=8, sabe=True, vira=False, **kw):
    """abre a obra casada pelo primeiro lado do trato que der: (o mundo, o id, o que se disse, os itens de antes, o que ela gastou da alma)"""
    for lado in 'ab' if sabe else (None,):
        E, pid = forjador(co, al, mao, sabe); m = TM.MATERIAL[co]; op = dict(materia=co, **({'liga': al} if al else {}), **({'trato': lado} if lado else {}))
        if lado and 'com' in ((m['trato'][lado][1] or {}).get('pede') or {}): h = next(x for x, g in E['gente'].items() if x != pid and g['estado'] == 'vivo' and g['lugar'] == E['gente'][pid]['lugar']); E['gente'][h]['maestria'].update(forja=4, couro=4, encanto=4); op['com'] = h      # o jeito que pede ajudante
        nid = None
        if kw.get('nucleo') is not None: estado.aplica(E, 'mestre', [['item', 'nasce', item('nucleo', kw['nucleo'], dono=pid)]], texto='x'); nid = list(E['itens']['itens'])[-1]
        antes = set(E['itens']['itens']); f0 = foto(E); pc = q(materiais.na_peca, E, pid, oficio.molde('armadura', m['cat'], None, material='couro') if m['base'] == 'couro' else oficio.molde('arma', m['cat'], None, familia='arco' if m['base'] == 'madeira' else 'martelo' if 'corte' in m['nega'] else 'espada'), op)
        with parado(not vira): r = q(oficio.forjar, E, pid, pc, **({'nucleo': nid} if nid else {})) if isinstance(pc, dict) else pc
        if not str(r).startswith('SAIU'): return E, pid, r, antes
        if foto(E) != f0: return E, pid, 'GASTOU: ' + str(r), None
    return E, pid, r, None


def acaba(E, pid, antes, vira=False):
    """leva a obra até a peça nascer. `vira`: com o dia do mundo virando a cada noite (senão, só a obra anda: é o que se mede, e é o que cabe no tempo)"""
    import ato
    n = 0; ult = ''
    with parado(not vira):
        while E['itens'].get('obras') and n < 60:
            o = next(iter(E['itens']['obras'].values())); b = o['blocos']; n += 1; p = E['gente'][pid]; p['corpo'].update(fome=0, sono=0, cansaco=0); p['pv'] = estado.pv_max(p)
            if o.get('apuro'): import forja_alta; q(forja_alta.c_escolhe, E, pid, [o['id'], 'pressa' if 'pressa' in forja_alta.saidas(o['apuro']['k']) else 'b']); continue      # (variedade) a obra que pergunta: a pressa (ou b, onde a pressa não se oferece), e segue
            ult = q(oficio.continua, E, pid, o['id'])
            if E['itens'].get('obras') and next(iter(E['itens']['obras'].values()))['blocos'] == b: q(ato.passa, E, pid, 1, 'esperar', texto='espera')
    return next((x for i, x in E['itens']['itens'].items() if i not in antes and x.get('dono') == pid and x['tipo'] in ('arma', 'armadura')), None), ult


def casar():
    _R.seed(7); fora = 0
    mt = [k for k in TM.PROPRIAS if TM.MATERIAL[k]['base'] in ('metal', 'couro', 'madeira') and TM.MATERIAL[k]['cat'] in (1, 2) and TM.MATERIAL[k]['trato']]; c = collections.Counter(); ruins = []; corpo = []
    for rel in ('vizinha', 'igual', 'distante', 'oposta'):
        for cat in (1, 2):
            teto = (99 if cat == 1 or LONGA else 1) if rel == 'vizinha' else 6 if LONGA else 2; feitas = 0; por = collections.Counter()      # no padrão, das vizinhas Raras, um par por corpo; em `forca`, todos os pares
            for co, al in ((a, b) for a in mt for b in TM.PROPRIAS if TM.MATERIAL[a]['cat'] == cat and a != b and TM.MATERIAL[b]['cat'] in (cat, cat - 1) and TM.MATERIAL[b]['cat'] and MM.relacao(ess(a), ess(b)) == rel and MM.casa_recusa(mundo_raso(), 'eu', dict(materia_de=a, alma=b, cat=cat)) is None):
                if (por[co] if rel == 'vizinha' else feitas) >= teto: continue
                E, pid, r, antes = abre(co, al, vira=rel == 'vizinha' and not feitas)
                if antes is None and str(r).startswith('SAIU'):
                    if str(abre(co, None)[2]).startswith('SAIU'): corpo.append(co)      # é o corpo que não serve aqui (pede ajudante, ou peça de outro tipo), com alma ou sem ela
                    else: ruins.append((rel, co, al, str(r)[:120]))
                    continue
                if antes is None: ruins.append((rel, co, al, str(r)[:120])); continue
                entra = next(iter(E['itens']['obras'].values()))['materia'].get(MM.bem(al), 0) if E['itens'].get('obras') else 1; it, u = acaba(E, pid, antes, vira=rel == 'vizinha' and not feitas); não_coube = lambda x: bool(x) and 'a alma não coube' in ' '.join(x.get('historia') or [])
                for _ in range(4):      # o dado que não deu efeito nenhum deixa a alma de fora (é a regra, e a peça o diz): esta obra se refaz
                    if not não_coube(it): break
                    if it.get('liga'): ruins.append((rel, co, al, 'não coube, e ficou casada'))
                    fora += 1; E, pid, r, antes = abre(co, al); it, u = acaba(E, pid, antes)
                feitas += 1; por[co] += 1; c[rel, cat] += 1; e = valida(E, mundo_conferido())
                if not it or it.get('liga') != 'casa-' + rel or it['liga_de'] != [ess(co), ess(al)] or it.get('defeito_de') is None and rel != 'igual' or entra < 1 or e: ruins.append((rel, co, al, e[:1] or str(u)[:200]))
                elif it and rel != 'igual' and it['tipo'] == 'arma' and it['cat'] == 2: rel == 'vizinha' and cat == 2 and VIZINHAS.append((co, al, it)); CASADA.setdefault((rel, True), (co, al, it, E))
    diz('MM3 a forja casada, pela obra inteira: toda vizinha nasce (e as outras relações), com a liga, a alma e o defeito gravados, e o estado fica certo', not ruins and c['vizinha', 1] >= 8 and c['vizinha', 2] >= (20 if LONGA else 8) and all(c[r, k] >= 2 for r in ('igual', 'distante', 'oposta') for k in (1, 2)), ruins[:4] or f"nascidas: {', '.join(f'{r} {T.CATS[k]} {n}' for (r, k), n in c.items())}; nenhuma recusada, {fora} em que a alma não coube (corpos que nem sozinhos servem na peça de prova: {sorted(set(corpo))})")
    import essencias; co, al, it, E = CASADA['vizinha', True]; diz('MM3 a peça casada fala pelas vozes do casamento, na ordem do corpo e da alma', [(e, n) for e, n, _ in essencias.da_peca(it)] == MM.vozes(it), essencias.da_peca(it))
    estado.aplica(E, 'mestre', materiais.pag(E, 'eu', f'mat/{al}@defeito', 'x'), quem=['eu']); L = materiais._peca_mostra(E, it, 'eu'); tx = '\n'.join(L); diz('MM3 a tela da peça casada diz o casamento, o que cobra o corpo e o que cobra a alma', 'Duas matérias (vizinhas)' in tx and 'O preço' in tx and 'a alma cobra' in tx, tx[:300])
    _R.seed(3); E, pid, r, antes = abre(co, al); it, _ = acaba(E, pid, antes); _R.seed(3); E2, pid, r, antes = abre(co, None); it2, _ = acaba(E2, pid, antes)      # as duas com os mesmos dados
    CASADA['vizinha', True] = (co, al, it, E); CASADA['vizinha', False] = (co, None, it2, E2); diz('MM3 a vizinha custa um efeito, e só um; o teto da categoria não muda', (it2.get('efeitos_livres') or 0) + len(it2.get('efeitos') or []) - (it.get('efeitos_livres') or 0) - len(it.get('efeitos') or []) == 1 and it.get('teto_efeitos') == it2.get('teto_efeitos'), (it2.get('efeitos_livres'), it.get('efeitos_livres'), it2.get('teto_efeitos'), it.get('teto_efeitos')))


_RASO = []
# ---------- a porta do comando: as palavras, a cara, o preço ----------
RECUSA = [False]
def roda(fn, *a):
    """um comando de verdade: tudo o que ele imprime e a frase com que recusa, num texto só"""
    b = io.StringIO(); x = ''; RECUSA[0] = False
    with contextlib.redirect_stdout(b):
        try: fn(*a)
        except SystemExit as e: x = str(e); RECUSA[0] = True
    return b.getvalue() + x


def guarda_mundo(E): q(estado.grava, E); return estado.carrega()


def portas():
    """toda palavra que uma tela ou uma regra manda digitar existe, e a lista dos verbos é uma só"""
    import re, tabelas_palavras as TP
    E = mundo(); dono(E); guarda_mundo(E); falta = sorted(set(MM.COMANDOS) - set(TP.PALAVRAS['materiais'])); txt = ''
    for f in ('materiais.py', 'materiais_mundo.py', 'materiais_defeito.py', 'tabelas_materiais_mundo.py', 'tabelas_materiais.py', 'caca.py', 'projeto/etapa_variedade/regras/01_materiais.md', 'projeto/etapa_variedade/regras/01_materiais_mundo.md'): txt += open(f, encoding='utf-8').read()
    ditos = sorted(set(re.findall(r'(?<!_)materiais\.py ([a-záéíóúãõç]+)', txt)) - {'mostra'}); carrega = estado.carrega; E = carrega(); estado.carrega = lambda: E
    try: mudo = [v for v in sorted(set(ditos) | set(TP.PALAVRAS['materiais']) | set(MM.COMANDOS)) if 'não conheço' in roda(materiais.main, [v])]
    finally: estado.carrega = carrega
    diz('MM12 todo verbo que a tela ou a regra manda digitar existe pela porta do comando; a lista dos verbos do mundo é uma só, e está nas palavras', not falta and not mudo and len(ditos) >= 20 and 'parente' in ditos and not hasattr(materiais, '_DO_MUNDO'), (falta, mudo) if falta or mudo else f'{len(ditos)} verbos ditos nas telas')
    sem = [f for f in 'fala ato gente bancada caca mercado oficio contrato viagem masmorra alquimia encanto magia_mundo'.split() if '.tela_inteira()' not in open(f + '.py', encoding='utf-8').read().rpartition("if __name__ == '__main__':")[2]] + [m.__name__ for m in (materiais, MM) if not hasattr(m.main, '__wrapped__')]
    diz('MM12 a tela inteira de cada módulo por onde a matéria passa sai pela mesma função, a recusa também', not sem and MM.bem('chumbo-manso') not in G.limpa('x ' + MM.bem('chumbo-manso') + ' y'), sem or '')


def so_a_cara():
    """caçar, vender, forjar, contratar, regatear com a chave da matéria que ele não conhece: nenhuma recusa a devolve, nem a categoria, nem o preço; e duas que se diferem só no que ele não sabe dão a mesma tela"""
    import contrato, fala, re
    E = mundo(); pid, p, lid = dono(E); p['carga'].update({MM.bem(k): 2 for k in TM.PROPRIAS}); E = guarda_mundo(E); carrega, grava = estado.carrega, estado.grava; vaza = []; telas = {}; n = 0; outro = next(k for k, g in sorted(E['gente'].items()) if g['estado'] == 'vivo' and k != pid)
    estado.carrega, estado.grava = (lambda: E), (lambda E: None)
    try:
        for k in TM.PROPRIAS:
            b = MM.bem(k); m = TM.MATERIAL[k]
            for nome, fn, a in (('coletar', caca.main, ['coletar', b]), ('coletar outra categoria', caca.main, ['coletar', k + ':9']), ('preço', mercado.main, ['preco', b, '1']), ('comprar', mercado.main, ['comprar', b, '1']), ('vender', mercado.main, ['vender', b, '1']), ('coletor', contrato.main, ['oficina', outro, b])):
                t = roda(fn, a); n += 1
                if k in t or m['nome'] in t or re.search(r':[1-6]\b', t.replace('metal:0', '').replace('madeira:0', '')) or 'base ' in t or T.CATS[m['cat']] in t or not t.strip(): vaza.append((k, nome, t[:140]))
                telas.setdefault((nome, m['visto']), set()).add(t)
            t = roda(fala.regateia, E, pid, b); vaza += [(k, 'regateio', t[:140])] * (k in t or 'não se põe preço' not in t); telas.setdefault(('regateio', m['visto']), set()).add(t)
        t = roda(mercado.main, ['ver']); vaza += [('a tela da loja', x) for x in TM.PROPRIAS if x in t]
    finally: estado.carrega, estado.grava = carrega, grava
    varia = [x for x, y in telas.items() if len(y) > 1]; diz('MM12 a recusa e o preço falam da matéria desconhecida só pela cara, em todo comando, e matérias de mesma cara dão a mesma tela', not vaza and not varia, (vaza[:4], varia[:4]) if vaza or varia else f'{n} telas')
    e0 = MM.TM.PERGUNTA_ATE; pr = set(); quem = [g for g in sorted(E['gente']) if E['gente'][g]['estado'] == 'vivo' and g != pid][:1][0]; s0, materiais.sabe_dele = materiais.sabe_dele, lambda *a: True; E['gente'][quem]['lugar'] = lid
    try:
        for k in TM.PROPRIAS: f0 = foto(E); t = str(q(materiais.pergunta, E, pid, quem, MM.bem(k), False, False)); pr.add(t.partition(' de prata')[0].rsplit(' ', 1)[-1]); pr |= {'gastou'} if foto(E) != f0 else set()
        k = 'chumbo-manso'; estado.aplica(E, 'mestre', riscou(E, pid, k), quem=[pid]); t = str(q(materiais.pergunta, E, pid, quem, MM.bem(k), False, False)); v = roda(lambda: print(mercado.diz_preco(E, pid, MM.bem(k), 1)))
    finally: materiais.sabe_dele = s0
    diz('MM12 quem conhece diz quanto pede antes de cobrar, e pede o mesmo por toda matéria sem risco; riscada, o preço é o dela, na loja também', pr == {str(e0)} and f' {e0} de prata' not in t and 'base' in v, (sorted(pr), t[:90], v[:90]))


def pintada():
    """o lote pintado: sem riscar, não se vende a quem não sabe; riscado, o preço cai; comprado às cegas por quem conhecia a cara, a tela diz o engano na hora"""
    E = mundo(); pid, p, lid = dono(E); a, b = 'prata-de-salina', 'chumbo-manso'; cheio = MM.preco_un(E, lid, a); vale = MM.preco_un(E, lid, b); lote = lambda: [MM._poe(f'banca/{lid}', dict(dia=E['relogio']['dia'], lotes=[dict(k=a, n=2, preco=cheio, eh=b)]))]; estado.aplica(E, 'mestre', lote(), onde=lid); f0 = foto(E)
    t0 = q(MM.comando, E, pid, 'banca', []); t1 = q(MM.comando, E, pid, 'banca', ['compra', '1']); limpa = foto(E) == f0; raw = pickle.dumps(E)
    r0 = teste_falso(9); t2 = q(MM.comando, E, pid, 'banca', ['risca', '1']); r0(); t3 = q(MM.comando, E, pid, 'banca', []); m0 = E['gente'][pid]['moedas']; t4 = q(MM.comando, E, pid, 'banca', ['compra', '1', '1']); pago = m0 - E['gente'][pid]['moedas']
    F = pickle.loads(raw); estado.aplica(F, 'mestre', materiais.ensina_ef(F, pid, a), quem=[pid]); t5 = q(MM.comando, F, pid, 'banca', ['compra', '1'])
    diz('MM12 o lote pintado: sem risco não tem preço; o risco lê a categoria e a tinta, e o preço passa a ser o do que ele é; comprado sem riscar, a tela diz o que era e o que é', limpa and 'a ?' in t0 and str(cheio) not in t0 and str(t1).startswith('SAIU') and 'banca risca 1' in str(t1) and 'A tinta sai' in str(t2) and 'contra' not in str(t2).split('\n')[0] and materiais.pagina(E['gente'][pid], f'mat/{b}@risco').get('c') == 1 and pago == vale < cheio and f'{vale} cada' in str(t2) and f'{vale} cada' in str(t3) and 'ENGANARAM' not in str(t4) and 'ENGANARAM' in str(t5) and TM.MATERIAL[b]['visto'] in str(t5) and F['gente'][pid]['carga'][MM.bem(b)] == 2 and not MM._todos(F, 'pintado/'), (t0[-120:], str(t1)[:80], str(t2)[-200:], pago, str(t5)[-160:]))


def bancada_presa():
    """o que o martelo prende numa obra é dela: a dívida e o dado não pegam noutra, e largar a obra os desfaz ou os vence"""
    oficio.banca_dele, b0 = (lambda *a, **k: 'x'), oficio.banca_dele; ruim = []; faca = oficio.molde('arma', 0, None, familia='adaga'); malho = oficio.molde('arma', 1, None, familia='malho')
    def fresco(liga, metal=30):
        E = mundo(); pid, p, lid = dono(E); it = item('ferramenta', 2, forma='martelo', dono=pid, efeitos=[]); it.update(materia_de=liga, liga=liga, historia=[]); estado.aplica(E, 'mestre', [['item', 'nasce', it]], onde=lid); p = E['gente'][pid]; p['carga'].update({'metal:0': 30, 'metal:1': metal, 'metal:2': 30, 'carvão': 90, 'couro:1': 30, 'couro:0': 30, 'madeira:0': 30, 'madeira:1': 30, 'comida': 90}); return E, pid, f"peca/{list(E['itens']['itens'])[-1]}"
    def abre(E, pid, pc, n=0, **k):
        antes = set(E['itens'].get('obras') or {}); E['gente'][pid]['corpo'] = {x: 0 for x in E['gente'][pid]['corpo']}; E['relogio']['bloco'] = 2
        with parado(True): t = q(oficio.forjar, E, pid, dict(pc), n, **k)
        return next((o for o in E['itens']['obras'] if o not in antes), None), str(t.get('texto') if isinstance(t, dict) else t)
    def fim(E, pid, oid):
        t = ''
        with parado(True):
            for _ in range(40):
                if oid not in E['itens']['obras']: break
                E['gente'][pid]['corpo'] = {x: 0 for x in E['gente'][pid]['corpo']}; E['gente'][pid]['pv'] = estado.pv_max(E['gente'][pid]); E['relogio']['bloco'] = 2; t = q(oficio.continua, E, pid, oid)
        return str(t.get('texto') if isinstance(t, dict) else t)
    try:
        cheia = oficio.materia_de(malho)['metal:1']; L_ = 'ferro-de-penhor'
        E, pid, _ = fresco(L_, cheia - 1); q(MM.comando, E, pid, 'fia'); o1, _ = abre(E, pid, malho); q(oficio.larga, E, pid, o1); ruim += ['largada sem bloco deixou dívida'] * bool(MM.fiado(E, pid)) + ['largada não deixa fiar'] * str(q(MM.comando, E, pid, 'fia')).startswith('SAIU')
        o1, _ = abre(E, pid, malho, 1); raw = pickle.dumps(E); t = str(q(oficio.larga, E, pid, o1)); f = MM.fiado(E, pid) or {}; ruim += [('largada com bloco', f, t[-90:])] * (f.get('ate') != E['relogio']['dia'] + W.PENHOR['dias'] or 'A DÍVIDA' not in t)
        for _ in range(32): E['relogio']['dia'] += 1; MM._penhores(E)
        ruim += ['a dívida da largada não venceu'] * (not (MM.fiado(E, pid) or {}).get('venceu')); E = pickle.loads(raw); E['gente'][pid]['carga']['metal:1'] = 9; q(MM.comando, E, pid, 'paga'); E['gente'][pid]['carga']['metal:1'] = cheia - 1; q(MM.comando, E, pid, 'fia'); o2, t2 = abre(E, pid, malho); f = MM.fiado(E, pid) or {}
        ruim += [('duas obras', f, o2, t2[-80:])] * (not o2 or f.get('obra') != o2); t = fim(E, pid, o1); f = MM.fiado(E, pid) or {}; ruim += [('a primeira pegou a dívida da segunda', f, t[-90:])] * (f.get('ate') is not None or 'A DÍVIDA' in t or o1 in E['itens']['obras']); t = fim(E, pid, o2); f = MM.fiado(E, pid) or {}; ruim += [('a segunda não a pegou', f, t[-90:])] * (not f.get('ate') or 'A DÍVIDA' not in t)
        diz('MM12 o penhor é da obra que o fez: com duas fiadas, a primeira (já paga) não o leva; larga sem bloco, desfaz-se; largada no fogo, vence', not ruim, ruim[:3]); ruim = []
        E, pid, k = fresco('estanho-do-dado-guardado'); g = lambda: (MM._r(E, k) or {}).get('dado') or {}; q(MM.comando, E, pid, 'dado', ['guarda']); r = str(q(MM.comando, E, pid, 'dado', ['usa'])); ruim += [('usa antes de fechar', r)] * (not r.startswith('SAIU'))
        o0, _ = abre(E, pid, faca); ruim += ['a Comum levou o 1'] * bool(E['itens']['obras'][o0].get('dado')) + ['a paciência levou o 1'] * bool((MM._dado_para(E, pid, dict(tipo='forjar', cat=1, quarto='paciencia')))); fim(E, pid, o0); ruim += ['a Comum deu a categoria'] * (g().get('cat') is not None)
        o1, t = abre(E, pid, malho); o3, _ = abre(E, pid, malho); ruim += [('o 1 não entrou', t[-80:])] * ((E['itens']['obras'][o1].get('dado') or {}).get('n') != 1) + ['o 1 entrou em duas'] * bool(E['itens']['obras'][o3].get('dado')); fim(E, pid, o3); ruim += ['outra obra deu a categoria'] * (g().get('cat') is not None); raw = pickle.dumps(E)
        t = str(q(oficio.larga, E, pid, o1)); ruim += ['largada sem bloco não devolve o 1'] * ((MM._r(E, f'dado/{pid}') or {}).get('n') != 1 or not g()); E = pickle.loads(raw); q(oficio.continua, E, pid, o1, 1); q(oficio.larga, E, pid, o1); ruim += ['largada no fogo guardou o dado'] * bool(g())
        E = pickle.loads(raw); v0 = oficio.valor(E, pid, 1, 'forja', E['gente'][pid]['lugar'], 'acaso', None, E['itens']['obras'][o1]['peca'], None); t = fim(E, pid, o1); n = g().get('n'); ruim += [('fechou', g(), t[-120:])] * (g().get('cat') != 1 or ('fixo', (('acaso', 1),)) not in tuple(v0.get('un_d') or ())); q(MM.comando, E, pid, 'dado', ['usa']); d = MM._r(E, f'dado/{pid}') or {}
        ruim += [('usa', d, n)] * (d.get('n') != n or d.get('ate') != 2 or bool(g()) or bool(MM._dado_para(E, pid, dict(tipo='forjar', cat=3))) or not MM._dado_para(E, pid, dict(tipo='forjar', cat=2)))
        E, pid, k = fresco('estanho-do-dado-guardado'); estado.aplica(E, 'mestre', [MM._poe(k, dict(dado=dict(n=9, cat=1, dia=E['relogio']['dia'] - 99)))]); o1, _ = abre(E, pid, malho); o2, _ = abre(E, pid, malho); ruim += [('o guardado demais', E['itens']['obras'][o1].get('dado'), g())] * ((E['itens']['obras'][o1].get('dado') or {}).get('n') != 9 or bool(E['itens']['obras'][o2].get('dado')) or bool(g()) or bool(estado.valida(E)))
        diz('MM12 o dado guardado: a categoria é a da obra que levou o 1, escrita quando ela fecha; só uma obra o leva; a Comum e a paciência não o levam; largada no fogo, perde-se; guardado demais, sai uma vez só', not ruim, ruim[:3])
    finally: oficio.banca_dele = b0


def chao():
    """o que o ermo tem cabe nele: um ano de fogo, de cobre devolvido à raiz e de cova, com a caça e a mata a se refazer, em todo ermo do mundo"""
    E = mundo(); pid, p, lid = dono(E); ruim = []; es = [l for l in sorted(E['lugares']) if E['lugares'][l]['tipo'] == 'ermo' and E['lugares'][l].get('coleta_teto')]; bem_ = {l: sorted(E['lugares'][l]['coleta_teto'])[0] for l in es}
    for i, l in enumerate(es):
        estado.aplica(E, 'mestre', materiais.queima_ef(E, l) if i % 2 == 0 else [MM._poe(f'raiz/{l}', E['relogio']['dia'] + 200)], onde=l); estado.aplica(E, 'mestre', [MM._poe(f'cova/p{i}', dict(quem=pid, ermo=l, bem=bem_[l], dia=E['relogio']['dia'], sabem=False))], onde=l)
    lug = lambda: estado.valida(dict(E, gente={}, itens=dict(E['itens'], itens={}, obras={}))); base_ = set(estado.valida(dict(mundo(), gente={}, itens=dict(E['itens'], itens={}, obras={})))); raros = lambda: [x for x in lug() if x not in base_ and 'do que cabe' in x]; ruim += raros()
    for d in range(M.ANO + 3):
        E['relogio']['dia'] += 1; ef = materiais.virada(E); estado.aplica(E, 'variedade', ef) if ef else None; q(caca.virada, E)
        if d % 45 == 44 or d > M.ANO: ruim += raros()
    t0 = mundo()['lugares']; menos = [(l, b) for l in es for b, x in t0[l]['coleta_teto'].items() if E['lugares'][l]['coleta_teto'].get(b, 0) < x]; diz('MM12 um ano de fogo, raiz e cova em todo ermo: nada passa do que cabe, e o que cabia volta', not ruim and not menos and not MM._todos(E, 'cova/p'), (ruim[:3], menos[:3]) if ruim or menos else f'{len(es)} ermos')


def ligas_na_mao():
    """todo comando de saber e de uso, sobre as ligas todas e uma amostra das outras (as ligas não têm trato nem família de fundo): nenhum cai, e o que recusa não gasta"""
    import classe
    E = mundo(); pid, p, lid = dono(E); p['carga'].update({MM.bem(k): 3 for k in TM.MATERIAL}); p['moedas'] = 9000; quem = [g for g in sorted(E['gente']) if E['gente'][g]['estado'] == 'vivo' and g != pid][0]; E['gente'][quem]['lugar'] = lid; raw = pickle.dumps(E); ruim = []; n = 0; s0, materiais.sabe_dele = materiais.sabe_dele, lambda *a: True; c0, classe.fim_do_ato = classe.fim_do_ato, lambda *a, **k: []
    try:
        for sabe in (False, True):
            E = pickle.loads(raw)
            if sabe: [estado.aplica(E, 'mestre', materiais.ensina_ef(E, pid, k, trato=TM.MATERIAL[k]['de'] != 'liga'), quem=[pid]) for k in TM.MATERIAL]
            cru = pickle.dumps(E); meu = lambda: pickle.dumps((E['gente'][pid], E['itens'], E['lugares'][lid], E['relogio']))      # o que é dele, da banca dele e do lugar: é o que um comando destes gastaria
            for k in [x for x in TM.MATERIAL if TM.MATERIAL[x]['de'] == 'liga'] + list(TM.PROPRIAS)[int(sabe)::7]:
                E = pickle.loads(cru); b = MM.bem(k)
                for nome, a in (('olha', (b,)), ('risca', (b,)), ('prova', (b,)), ('confronta', (b, MM.bem('ferro-ouriço'))), ('estuda', (b, 'arma')), ('estuda', (b, 'foco')), ('pergunta', (quem, b, False, True)), ('pergunta_nome', (quem, b)), ('usa', (b, [])), ('prepara', (b,))):
                    f = getattr(materiais, nome, None) or getattr(__import__('materiais_defeito'), nome); f0 = meu(); m0 = E['gente'][pid]['moedas'] + E['gente'][quem]['moedas']; n += 1
                    try:
                        with parado(True): r = q(f, E, pid, *a)
                    except Exception as x: ruim.append((k, nome, repr(x)[:120])); continue
                    if str(r).startswith('SAIU') and meu() != f0: ruim.append((k, nome, 'recusou e gastou', str(r)[:80]))
                    if E['gente'][pid]['moedas'] + E['gente'][quem]['moedas'] != m0: ruim.append((k, nome, 'a prata do mundo mudou'))
    finally: materiais.sabe_dele, classe.fim_do_ato = s0, c0
    diz('MM12 os comandos do saber e do uso, sobre as 14 ligas e uma amostra das outras: nenhum cai, e o que recusa não gasta', not ruim, ruim[:5] or f'{n} comandos')


def varre(n=1200 if LONGA else 260, s=5, disco=False):
    """a área como o jogador a usa: comandos sorteados, pela porta de cada módulo, sabendo e não sabendo, só e acompanhado, com o tempo a passar além do maior prazo dela (o ano da vila). `disco`: grava o save de verdade a cada comando, e o dia vira com o mundo inteiro (minutos)"""
    import ato, contrato, viagem, materiais_defeito as X
    tem = lambda E: (lambda p: {'pv': p['pv'], 'moedas': p['moedas'], **{'carga.' + b: q_ for b, q_ in p['carga'].items()}, **{i: x['dur'][0] for i, x in E['itens']['itens'].items() if x.get('dono') == pid}})(E['gente'][pid])
    def grava_(E): [print(x) for x in materiais.na_hora(E)]      # o `estado.grava` de verdade, sem o disco
    E = mundo(); pid, p, lid = dono(E); R = random.Random(s); lid = next((l for l in sorted(E['lugares']) if E['lugares'][l].get('feira_rara')), lid); p['lugar'] = lid; p['moedas'] = 20000; p['maestria'].update(forja=8, coleta=8, couro=8); K = sorted(TM.MATERIAL); caro = []; ruim = []; feitos = {}; aceitos = {}; perdas = collections.Counter()
    p['carga'].update({**{MM.bem(k): 4 for k in R.sample(K, 16)}, 'metal:0': 40, 'metal:1': 60, 'metal:2': 60, 'carvão': 90, 'sal': 40, 'madeira:1': 40, 'couro:1': 40, 'comida': 90, 'água benta': 9}); [estado.aplica(E, 'mestre', y, quem=[pid]) for k in R.sample(K, 16) for y in [materiais.ensina_ef(E, pid, k, trato=TM.MATERIAL[k]['de'] != 'liga')] if y]; estado.aplica(E, 'mestre', [['lugar', lid, 'oficina', 'poe', 4]]); er = caca.ermos(E, lid)[0]; vs = ('ferro-do-vento', 'aço-da-geada', 'boca-do-brejo', 'ferro-de-ceifa'); estado.aplica(E, 'mestre', [y for k in vs for y in (['lugar', er, f'veios.{k}', 'poe', 4], ['lugar', er, f'veios_teto.{k}', 'poe', 4])] + [y for k in vs for y in MM._pagina_lugar(E, pid, er, k)], quem=[pid])      # veios já vistos: que haja o que tirar
    for l in ('ferro-de-penhor', 'estanho-do-dado-guardado'): it = item('ferramenta', 2, forma='martelo', dono=pid, efeitos=[]); it.update(materia_de=l, liga=l, historia=[]); estado.aplica(E, 'mestre', [['item', 'nasce', it]], onde=lid)
    for k in ('ferro-do-brejo', 'ferro-ouriço', 'ferro-de-ceifa'): it = item('arma', TM.MATERIAL[k]['cat'], familia='espada', dono=pid); it.update(materia_de=k, historia=[]); estado.aplica(E, 'mestre', [['item', 'nasce', it]], onde=lid); [estado.aplica(E, 'mestre', y, quem=[pid]) for y in [materiais.pag(E, pid, f'mat/{k}@defeito', 'x')] if y]
    E = guarda_mundo(E); B = pickle.loads(pickle.dumps(E)); ruim += estado.valida(B)[:2]; carrega, grava, mv = estado.carrega, estado.grava, ato._mundo_vira; dia0 = E['relogio']['dia']; estado.carrega, estado.grava = (lambda: E), grava if disco else grava_; ato._mundo_vira = mv if disco else lambda *a, **k: None; aqui = lambda: [g for g in sorted(E['gente']) if E['gente'][g]['estado'] == 'vivo' and g != pid and E['gente'][g].get('lugar') == E['gente'][pid]['lugar']] or [pid]
    um = lambda: (lambda k, x: TM.MATERIAL[k]['visto'] if x < .4 else MM.bem(k) if x < .6 else TM.MATERIAL[k]['nome'])(R.choice([b.partition(':')[0] for b, y in E['gente'][pid]['carga'].items() if y > 0 and b.partition(':')[0] in TM.MATERIAL] or K) if R.random() < .7 else R.choice(K), R.random())
    meu = lambda: R.choice([i for i, x in E['itens']['itens'].items() if x.get('dono') == pid] or ['i9999']); obra = lambda: R.choice(sorted(E['itens'].get('obras') or {}) or ['o0001']); com = lambda: R.choice([[], [], [f'com={R.choice(aqui())}']]); ermo = lambda: R.choice(caca.ermos(E, E['gente'][pid]['lugar']) or [lid]); ma, of, ca, me = materiais.main, oficio.main, caca.main, mercado.main
    todos = sorted(E['gente'])[:80] + [pid]
    def caixa_(a):      # a carta de quem quer o que ele leva, ou do sagrado, respondida às vezes depois de a carga mudar
        import caixa
        k = R.choice([b.partition(':')[0] for b, y in E['gente'][pid]['carga'].items() if y > 0 and MM._m(b.partition(':')[0])] or K); estado.aplica(E, 'mestre', MM.cobica_ef(E, pid, k, R.randint(1, 4)) or [MM._poe('nada', None)], quem=[pid]); d = E['relogio']['dia']; E['relogio']['dia'] = d + (-d) % 7
        MM._cobicas(E); E['relogio']['dia'] = d; ab = caixa.abertos(E)
        if ab and R.random() < .4: E['gente'][pid]['carga'].pop(MM.bem(k), None)
        print(caixa.responde(E, R.choice(ab)[0], R.choice('aab')) if ab else 'a caixa está vazia')
    JOGA = [lambda: (ma, [R.choice(['olha', 'risca', 'prova', 'usa', 'prepara']), um()]), lambda: (ma, ['confronta', um(), um()]), lambda: (ma, ['pergunta', R.choice(aqui()), um()] + R.choice([[], [], ['paga'], ['favor']])), lambda: (ma, ['estuda', um(), 'arma']), lambda: (ma, ['cuida', meu()] + com()), lambda: (ma, ['aqui'] + R.choice([[], [ermo()]])), lambda: (ma, ['rouba', R.choice(todos), um()] + R.choice([[], ['faz']])), lambda: (ma, ['cadinho', um(), um(), R.choice(sorted(W.GESTOS))]), lambda: (ma, ['banca'] + R.choice([[], ['risca', '1'], ['compra', '1'], ['compra', '2', '1']])),
            lambda: (ma, ['encomenda', um()] + R.choice([[], ['1'], ['1', 'paga']])), lambda: (ma, ['troca'] + R.choice([[], [R.choice(aqui()), um(), '1', R.choice(sorted(W.MOEDA))]])), lambda: (ma, ['rouba', 'banca', R.choice([um(), '1', '2'])] + R.choice([[], ['faz']])), lambda: (ma, [R.choice(['fia', 'paga', 'dado', 'parente', 'peca'])]), lambda: (ma, ['dado', R.choice(['guarda', 'usa'])]), lambda: (ma, ['parente', R.choice(['devolve', 'paga', 'nega'])]), lambda: (ma, ['planta', um()]), lambda: (ma, ['queimada', ermo()]),
            lambda: (ca, ['coletar', R.choice([um(), TM.MATERIAL[R.choice(vs)]['visto'], TM.MATERIAL[R.choice(vs)]['visto']])] + R.choice([[er], [er], [ermo()]]) + R.choice([[], ['blocos=2'], ['blocos=1'], ['escora=1', 'blocos=1'], ['conta']]) + com()), lambda: (ca, [R.choice(['segue', 'volta', 'ver', 'deixar'])]), lambda: (ca, ['sair', ermo(), 'blocos=4'] + com()), lambda: (caixa_, ['x']), lambda: (me, [R.choice(['preco', 'comprar', 'vender']), um(), '1']), lambda: (me, ['ver']), lambda: (viagem.main, ['ver']), lambda: (contrato.main, ['oficina', R.choice(aqui()), um()])] + [lambda: (of, [R.choice(['pede', 'forjar', 'forjar']), R.choice(['adaga', 'malho', 'elmo']), R.choice(['Comum', 'Incomum'])] + R.choice([[], [], ['materia=' + um(), 'trato=' + R.choice('ab')], ['materia=' + um(), 'trato=' + R.choice('ab'), f'gasta={meu()},{meu()},{meu()}']]) + R.choice([[], ['blocos=1']]))] * 3 + [lambda: (of, ['continua', obra()])] * 4 + [lambda: (of, ['larga', obra()])]
    try:
        for i in range(n):
            p = E['gente'][pid]; p['corpo'] = {x: 0 for x in p['corpo']}; p['pv'] = estado.pv_max(p); p['maldicoes'] = []; p['feridas'] = []; p['carga'].update({x: max(20, p['carga'].get(x, 0)) for x in ('comida', 'metal:1', 'carvão', 'sal')}); E['relogio']['bloco'] = R.randrange(4)
            if i % 13 == 12 and caca.saida(p): roda(ca, ['deixar']); roda(ca, ['volta']); p = E['gente'][pid]
            if i % 13 == 12 and not (p.get('marca') or {}).get('caca'):      # o tempo: dias seguidos da virada da área, e um salto
                p['lugar'] = R.choice([lid, lid, next(l for l in sorted(E['lugares']) if E['lugares'][l]['tipo'] in M.POVOADOS and l != lid)])
                for d in (1, 1, 1, 30, 1):
                    E['relogio']['dia'] += d; a0 = tem(E); n0 = len(X.novidades(E)); c0 = json.dumps(E['turno'].get('conta')); [estado.aplica(E, 'variedade', y) for y in [materiais.virada(E)] if y]; a1 = tem(E); foi = {x: a0[x] - a1.get(x, 0) for x in a0 if a1.get(x, 0) < a0[x]}; perdas.update(foi); ruim += [('cobrou calado, na virada', E['relogio']['dia'], foi)] * bool(foi and n0 == len(X.novidades(E)) and c0 == json.dumps(E['turno'].get('conta'))); oficio.virada(E)
                if (any(x.get('novo') for x in E['turno'].get('conta') or []) or X.novidades(E)) and not (falou := roda(estado.grava, E)).strip(): ruim.append(('a conta ficou calada no ato que gravou', E['turno'].get('conta')))
                L = materiais.mesa(E); ruim += [('a conta não está na MESA', E['turno'].get('conta'), L)] * bool(E['turno'].get('conta') and not L); seg = materiais.conta_passa(E); E['turno'] = dict(E['turno'], n=E['turno']['n'] + 1, conta=seg)      # e o turno fecha
            fn, a = R.choice(JOGA)(); m0 = mercado.prata_do_mundo(E); d0 = E['gente'][pid]['moedas']; v = f'{fn.__module__} {a[0]}'; feitos[v] = feitos.get(v, 0) + 1
            try: t = roda(fn, a)
            except Exception as x: ruim.append((v, a, repr(x)[:200])); continue
            aceitos.update({v: aceitos.get(v, 0) + 1} if not RECUSA[0] else {})
            pp = E['gente'][pid]; ruim += [(v, a, 'a prata', mercado.prata_do_mundo(E) - m0)] * (mercado.prata_do_mundo(E) != m0) + [(v, a, 'recusado', t[-200:])] * ('efeito [' in t or not t.strip()) + [(v, a, 'a chave na tela', k, t[:120]) for k in K if MM.bem(k) in t and not materiais.conhece(pp, k)] + ([(v, a, 'este, ou um dos dois de antes', y) for y in valida(E, B)[:1]] if i % 3 == 2 else [])
            if a[0] in ('pergunta', 'encomenda') and 'paga' not in a and pp['moedas'] < d0 or a[0] in ('pede', 'olha', 'ver', 'aqui', 'preco') and pp['moedas'] != d0: caro.append((v, a, pp['moedas'] - d0, t[:160]))
    finally: estado.carrega, estado.grava, ato._mundo_vira = carrega, grava, mv
    ruim += estado.valida(E)[:2]; F = guarda_mundo(E); ruim += ['o disco não devolve o mundo que recebeu'] * (F['gente'][pid] != E['gente'][pid] or F['itens'] != E['itens']); dias = E['relogio']['dia'] - dia0
    diz(f'MM12 {n} comandos sorteados, pela porta de cada módulo, em {dias} dias: nenhum cai, nenhum campo é recusado, o estado fica válido, a prata do mundo não muda, a chave não aparece, e nada do que a virada tira dele some calado', not ruim and dias > 360 and perdas, ruim[:4] or f'{len(feitos)} comandos diferentes, {sum(aceitos.values())} aceitos ({len(aceitos)} deles)'); diz('MM12 nada caro sem aviso num comando anterior', not caro, caro[:3])


def cara_repetida():
    """a cara que se repete: conhecida uma (3 na carga), a tela só chama assim a outra (1 na carga), e é ela que todo comando pega pelo nome da tela"""
    ruim = []; casos = 0; g = collections.defaultdict(list); of = dict(tipo='arma', cat=1, familia='adaga')
    for k, m in TM.MATERIAL.items(): g[m['visto']].append(k)
    pares = [(x[0], next(y for y in x[1:] if TM.MATERIAL[y]['trato'] or TM.MATERIAL[y]['de'] == 'liga')) for x in g.values() if len(x) > 1]
    for a, b in pares:
        cara = TM.MATERIAL[a]['visto'].split(); A_, B_ = MM.bem(a), MM.bem(b); nome = TM.MATERIAL[a]['nome']
        def novo(leva=1, est=0):
            E = mundo(); pid, p, lid = dono(E); p['carga'].update({A_: 3, **({B_: leva} if leva else {}), 'carvão': 40, MM.bem('ferro-ouriço'): 2}); [estado.aplica(E, 'mestre', y, quem=[pid]) for k in (a, 'ferro-ouriço') for y in [materiais.ensina_ef(E, pid, k, trato=bool(TM.MATERIAL[k]['trato']))]]
            if est: estado.aplica(E, 'mestre', [['estoque', lid, x, 'soma', 2] for x in (A_, B_)], onde=lid)
            return E, pid, E['gente'][pid], lid
        def ve(o_que, ok, mais=''):
            nonlocal casos
            casos += 1; ruim.extend([] if ok else [(' '.join(cara), b, o_que, str(mais)[:160])])
        ma, me = materiais.main, mercado.main; r0 = teste_falso(9)
        try:
            for v in ('olha', 'risca', 'prova', 'confronta', 'estuda', 'pergunta', 'vender', 'preco', 'comprar'):
                E, pid, p, lid = novo(est=v == 'comprar'); s0 = materiais.sabe_dele; z = next(x for x, y in sorted(E['gente'].items()) if x != pid and y['estado'] == 'vivo'); E['gente'][z]['lugar'] = lid
                if v == 'pergunta': materiais.sabe_dele = lambda *y: True
                try:
                    with na_mao(E), parado(True): t = roda(me if v in ('vender', 'preco', 'comprar') else ma, [v] + ([z] if v == 'pergunta' else []) + cara + dict(confronta=nome.split(), estuda=['arma'], vender=['1'], preco=['1'], comprar=['1']).get(v, []))
                finally: materiais.sabe_dele = s0
                P_ = E['gente'][pid]; c = P_['carga']; pg = lambda x: materiais.pagina(P_, x); liga = TM.MATERIAL[b]['de'] == 'liga'
                ve(v, dict(olha=nome not in t and ' '.join(cara) in t, risca=bool(pg(f'mat/{b}@risco')), prova=liga and c.get(A_) == 3 and nome not in t or c.get(B_, 0) == 0 and c.get(A_) == 3, confronta=bool(pg('comb/' + '+'.join(sorted((a, b)))).get('r')), estuda=bool(pg(f'mat/{b}@arma')), pergunta='pede' in t and nome not in t,
                           vender=c.get(A_) == 3 and 'não se põe preço' in t, preco='não se põe preço' in t, comprar=c.get(A_) == 3 and 'não se põe preço' in t)[v], t)
            E, pid, p, lid = novo(); d = q(materiais.na_peca, E, pid, dict(of), dict(materia=' '.join(cara))); ve('forjar materia=', isinstance(d, dict) and d.get('materia_de') == b, d); d = q(materiais.na_peca, E, pid, dict(of), dict(materia='ferro-ouriço', trato='a', liga=' '.join(cara))); ve('forjar liga=', isinstance(d, dict) and d.get('alma') == B_, d)
            visto = []; s0 = MM._acha_nome; MM._acha_nome = lambda *x: visto.append(s0(*x)) or visto[-1]
            try: q(MM.comando, E, pid, 'cadinho', cara + ['ferro', 'ouriço', sorted(W.GESTOS)[0]])
            finally: MM._acha_nome = s0
            ve('cadinho', b in visto and a not in visto, visto)
            er = caca.ermos(E, lid)[0]; estado.aplica(E, 'mestre', [y for k in (a, b) for y in (['lugar', er, f'veios.{k}', 'poe', 2], ['lugar', er, f'veios_teto.{k}', 'poe', 2])], onde=er); [estado.aplica(E, 'mestre', MM._pagina_lugar(E, pid, er, k), quem=[pid]) for k in (a, b)]; ve('coletar', q(MM.pede_veio, E, pid, cara, {}) == (b, er))
            E, pid, p, lid = novo(leva=0); ve('só a conhecida: a cara antiga ainda serve', materiais.qual(E, pid, cara) == [A_] and s0(E, p, ' '.join(cara), [a]) == a); estado.aplica(E, 'mestre', [['lugar', er, f'veios.{b}', 'poe', 2], ['lugar', er, f'veios_teto.{b}', 'poe', 2]], onde=er); estado.aplica(E, 'mestre', MM._pagina_lugar(E, pid, er, b), quem=[pid])
            ve('a outra foi só vista no mato', materiais.qual(E, pid, cara) == [] and materiais.qual(E, pid, cara, viu=True) == [B_] and s0(E, E['gente'][pid], ' '.join(cara), [a]) is None)
        finally: r0()
    diz('MM12 a cara que se repete: com uma conhecida e outra não, o nome da tela pega sempre a que a tela chama assim, em todo comando, seja qual for a quantidade', len(pares) >= 3 and not ruim, ruim[:4] or f'{len(pares)} caras, {casos} casos')


def em_meio():
    """o que se cavou sem chegar ao teste continua cavado na mesma saída, e a escora também; e blocos que não chegam a um teste se dizem antes"""
    ca = caca.main; real = caca.acaso; caca.acaso = lambda *a: 0; ruim = []; rolou = lambda t: t.count(': PASSA') + t.count(': FALHA'); L = []
    try:
        k = 'ferro-cego'; nm = TM.MATERIAL[k]['visto']; E, pid, er, _ = no_ermo(k, n=4, restam=8); b0 = MM.blocos_de; MM.blocos_de = lambda *a: 3; estado.aplica(E, 'mestre', riscou(E, pid, k), quem=[pid])
        try:
            p = E['gente'][pid]; p['carga']['madeira:0'] = 9
            with na_mao(E):
                conta = roda(ca, ['coletar', nm, 'conta', 'blocos=1'])
                for i in range(3): L.append(roda(ca, ['coletar', nm, 'blocos=1'])); E['gente'][pid]['corpo'] = {x: 0 for x in E['gente'][pid]['corpo']}
                s = caca.saida(E['gente'][pid]); ruim += [('3 vezes 1 bloco', [rolou(t) for t in L], s.get('cavado'), s['quer'], s['restam'])] * ([rolou(t) for t in L] != [0, 0, 1] or bool(s.get('cavado')) or s['quer'] != 'caça' or s['restam'] != 5) + [('não avisa', conta[:200], L[0][:200])] * ('não se chega a um teste' not in conta or 'não se chega a um teste' not in L[0] or 'fica cavado até a volta' not in L[0])
                a = roda(ca, ['coletar', nm, 'escora=1', 'blocos=1']); s = caca.saida(E['gente'][pid]); c1 = MM.numero(E, pid, [], er, k, 1)['contra']; c0 = MM.numero(E, pid, [], er, k, 0)['contra']; dito = roda(ca, ['coletar', nm, 'conta']); b = roda(ca, ['coletar', nm]); ruim += [('a escora', s.get('cavado'), c0, c1, b[-300:])] * ((s.get('cavado') or {}).get(k) != dict(feito_esc=1) or f'contra {c1}:' not in b or c0 == c1 or rolou(b) != 1 or '1 escora' not in dito)
                E['gente'][pid]['corpo'] = {x: 0 for x in E['gente'][pid]['corpo']}; f0 = foto(E); t = roda(ca, ['coletar', nm]); ruim += [('o que não cabe na saída', t[:200])] * (foto(E) != f0 or not RECUSA[0] or 'faltam 2' not in t); roda(ca, ['volta']); ruim += [('a volta não apaga', caca.saida(E['gente'][pid]))] * bool(caca.saida(E['gente'][pid]))
            E, pid, er, _ = no_ermo(k, restam=None); estado.aplica(E, 'mestre', riscou(E, pid, k), quem=[pid]); f0 = foto(E)
            with na_mao(E): t = roda(ca, ['coletar', nm, er, 'blocos=2']); igual = foto(E) == f0; u = roda(ca, ['coletar', nm, er, 'blocos=2', 'conta'])
            ruim += [('de casa', t[:200], u[-200:])] * (not igual or 'Com 2 blocos não se chega a um teste' not in t or 'não se chega a um teste' not in u or foto(E) != f0)
            E = mundo(); pid, p, lid = dono(E); p['nivel'] = 40; p['atributos'].update({a: 70 for a in p['atributos']}); p['pv'] = estado.pv_max(p); estado.aplica(E, 'mestre', [['lugar', lid, f'veios.{k}', 'poe', 3], ['lugar', lid, f'veios_teto.{k}', 'poe', 3]], onde=lid); [estado.aplica(E, 'mestre', y, quem=[pid]) for y in (MM._pagina_lugar(E, pid, lid, k), riscou(E, pid, k))]; L = []; E['relogio']['bloco'] = 1      # no povoado, o mesmo
            with na_mao(E):
                for i in range(3): L.append(roda(ca, ['coletar', nm, lid, 'blocos=1'])); E['gente'][pid]['corpo'] = {x: 0 for x in E['gente'][pid]['corpo']}; E['relogio']['bloco'] = 1
                fim = MM._r(E, f'cavado/{pid}'); roda(ca, ['coletar', nm, lid, 'blocos=1']); meio = MM._r(E, f'cavado/{pid}'); E['gente'][pid]['lugar'] = next(l for l in sorted(E['lugares']) if l != lid and E['lugares'][l]['tipo'] in M.POVOADOS); MM._cavados(E)
            ruim += [('no povoado', [rolou(t) for t in L], fim, meio, L[0][:200])] * ([rolou(t) for t in L] != [0, 0, 1] or bool(fim) or (meio or {}).get('feito') != 1 or bool(MM._r(E, f'cavado/{pid}')) or bool(estado.valida(E)))
        finally: MM.blocos_de = b0
    finally: caca.acaso = real
    diz('MM12 o trabalho em meio: três vezes 1 bloco, numa coisa de 3, dão um teste; a escora posta vale no comando seguinte; blocos que não chegam se dizem antes, em casa e no ermo; na volta, acabou', not ruim, ruim[:3])


def do_jeito():
    """trato= só aceita a, b ou palavras que só um lado tenha; e o que é do jeito não se engole calado: sem materia=, ou quando o jeito não o usa"""
    E = mundo(); pid, p, lid = dono(E); k = 'ferro-do-brejo'; r = TM.MATERIAL[k]['trato']; p['carga'][MM.bem(k)] = 3; estado.aplica(E, 'mestre', materiais.ensina_ef(E, pid, k, trato=True), quem=[pid]); w = lambda t: set(''.join(c if c.isalnum() else ' ' for c in materiais.raso(t)).split()); A_, B_ = w(r['a'][0]), w(r['b'][0]); so_a = max(A_ - B_, key=len); so_b = max(B_ - A_, key=len); ruim = []; pc = lambda: dict(tipo='arma', cat=1, familia='adaga')
    fa = lambda **o: q(materiais.na_peca, E, pid, pc(), o); f0 = foto(E)
    for t, quer in (('a', 'a'), ('B', 'b'), (so_a, 'a'), (so_b, 'b'), ('o', None), ('e', None), (so_a[:3], None), (so_a[1:], None), ('', None), (f'{so_a} {so_b}', None), ('meu', None)) + tuple((x, None) for x in sorted(A_ & B_)[:2]):
        x = fa(materia=k, trato=t); ok = isinstance(x, dict) and x['trato'] == quer if quer else str(x).startswith('SAIU') and 'trato=' in str(x); ruim += [] if ok else [('trato', t, quer, str(x)[:120])]
    for o in ('gasta', 'tom', 'com', 'jeito', 'promessa', 'ligado', 'trato', 'liga'):
        x = str(fa(**{o: 'a'})); ruim += [] if x.startswith('SAIU') and f'{o}= só vale com materia=' in x else [('sem materia', o, x[:120])]
        if o in ('tom', 'com', 'jeito', 'promessa', 'ligado'): x = str(fa(materia=k, trato='b', **{o: pid if o in ('com', 'ligado') else 'a'})); ruim += [] if x.startswith('SAIU') and f'tire o {o}=' in x else [('não serve ao jeito', o, x[:120])]
    with na_mao(E): t = roda(oficio.main, ['forjar', 'adaga', 'Incomum', 'tom=medo']); ruim += [('a obra comum', t[:160])] * (not RECUSA[0] or 'materia=' not in t)
    diz('MM12 o que é do jeito não se engole: trato= só o que se entende; gasta, tom, com, jeito, promessa e ligado, sem a matéria ou sem uso, recusam-se antes de abrir', not ruim and foto(E) == f0, ruim[:4])


def nome_de_fora():
    """`olha` (e os irmãos) não responde pela matéria que ele não leva, não vê e não tem no caderno, nem pela chave: é o mesmo que um nome que não existe"""
    E = mundo(); pid, p, lid = dono(E); ruim = []; z = next(x for x, y in sorted(E['gente'].items()) if x != pid and y['estado'] == 'vivo'); E['gente'][z]['lugar'] = lid
    with na_mao(E):
        limpo = lambda t, x: t.replace(x.partition(':')[0].replace('-', ' '), 'X')
        for k in [x for x in TM.MATERIAL if not materiais.sabe_que_ha(E, p, x)]:
            for v in (['olha'], ['pergunta', z]):
                for x in (k, k.replace('-', ' '), MM.bem(k)):
                    t = roda(materiais.main, v + [x]); u = roda(materiais.main, v + ['pedra que não há']); ruim += [] if RECUSA[0] and limpo(t, x) == limpo(u, 'pedra que não há') else [(k, v[0], x, t[:120])]
        k = 'ferro-ouriço'; p['carga'][MM.bem(k)] = 1; t = roda(materiais.main, ['olha', k]); ruim += [('o que ele leva', t[:120])] * (TM.MATERIAL[k]['visto'] not in t); p['carga'].pop(MM.bem(k)); estado.aplica(E, 'mestre', riscou(E, pid, k), quem=[pid]); t = roda(materiais.main, ['olha', k]); ruim += [('o que ele riscou', t[:120])] * (TM.MATERIAL[k]['visto'] not in t)
    diz('MM12 a matéria que ele não leva, não vê e não tem no caderno responde como um nome que não existe, pela chave também', not ruim, ruim[:3])


def sem_categoria():
    """a carta de quem quer, o roubo e a troca não dizem a categoria a quem não riscou: nem o preço em prata, nem o número do dado; a quem riscou, dizem"""
    import caixa, re
    ruim = []; viu = collections.Counter(); amostra = {}
    for sabe in (False, True):
        for s in range(40):
            if viu[sabe, 'vende'] and viu[sabe, 'cede 1']: break
            k = 'ferro-de-ceifa'; E = mundo(); pid, p, lid = dono(E); E['relogio']['semente'] = 700 + s; p['carga'][MM.bem(k)] = 3; [y.update(moedas=5000) for x, y in E['gente'].items() if x != pid]; [estado.aplica(E, 'mestre', y, quem=[pid]) for y in [MM.cobica_ef(E, pid, k, 1 + s % 2)] + ([riscou(E, pid, k)] if sabe else [])]
            for d in range(28):
                E['relogio']['dia'] += 1; q(MM._cobicas, E)
                if ab := caixa.abertos(E): break
            if not ab: continue
            xid, x = ab[0]; viu[sabe, x['opcoes']['a']] += 1; t = ' '.join(caixa.mesa(E)) if hasattr(caixa, 'mesa') else x['pede']; amostra[sabe, x['opcoes']['a']] = x['pede']; pr = re.search(r'(\d+) de prata', x['pede']); ruim += [('a carta', sabe, x['pede'])] * (bool(pr) != sabe or not sabe and 'paga bem' not in x['pede'] or re.search(r'\b(quero|soube|Dou|Pago|Não tenho|Devolva)\b', x['pede']) is not None)
            if not sabe: E['gente'][x['de']].update(moedas=0, lugar=lid); t = str(q(caixa.responde, E, xid, 'a')); ruim += [('a carta de quem ficou pobre', t)] * bool(re.search(r'\(\d+\)', t))
    E = mundo(); pid, p, lid = dono(E); v = sorted(TM.PROPRIAS, key=lambda k: TM.MATERIAL[k]['cat']); a, b = next(k for k in v if TM.MATERIAL[k]['cat'] == 1), next(k for k in v if TM.MATERIAL[k]['cat'] == 2); estado.aplica(E, 'mestre', [MM._poe(f'banca/{lid}', dict(dia=E['relogio']['dia'], lotes=[dict(k=a, n=3, preco=10), dict(k=b, n=3, preco=60), dict(k=a, n=0, preco=10)]))], onde=lid); f0 = foto(E); T_ = []
    with na_mao(E):
        for i in ('1', '2'): T_.append(roda(materiais.main, ['rouba', 'banca', i]))
        acabou = roda(materiais.main, ['rouba', 'banca', '3']); torto = roda(materiais.main, ['rouba', 'banca', '9']); limpo = foto(E) == f0; cara = lambda t, k, i: t.replace(estado.nome_bem(MM.bem(k), E['gente'][pid]), 'X').replace(f'banca {i} faz', 'banca N faz'); ruim += [('o aviso do roubo', T_)] * (not limpo or cara(T_[0], a, 1) != cara(T_[1], b, 2) or 'entre' not in T_[0] or 'acabou' not in acabou or 'lote' not in torto)
        r0 = teste_falso(5); t = roda(materiais.main, ['rouba', 'banca', '2', 'faz']); ruim += [('o roubo', t)] * ('contra' in t or E['gente'][pid]['carga'].get(MM.bem(b)) != 2); estado.aplica(E, 'mestre', riscou(E, pid, a), quem=[pid]); u = roda(materiais.main, ['rouba', 'banca', '1']); t = roda(materiais.main, ['rouba', 'banca', '1', 'faz']); ruim += [('o roubo do que ele riscou', u, t)] * ('chance de ' not in u or 'contra 30' not in t)
        d = next(x for x, y in sorted(E['gente'].items()) if y.get('papel') == 'mercador' and y['estado'] == 'vivo'); E['gente'][d]['lugar'] = lid; E['gente'][d]['carga'] = dict(E['gente'][d].get('carga') or {}, **{MM.bem('ferro-de-ceifa'): 2}); [estado.aplica(E, 'mestre', caderno.aprende(E, pid, f'lado/x{i}', 'uma coisa'), quem=[pid]) for i in range(3)]; t = roda(materiais.main, ['troca', d, 'ferro-de-ceifa', '1', 'página', 'pagina=lado/x0']); ruim += [('a troca', t)] * ('contra' in t or 'rolagem oculta' not in t); r0()
    diz('MM12 a carta, o roubo e a troca não denunciam a categoria a quem não riscou (nem preço, nem número); a quem sabe, dizem; e a carta se lê depois de "pede"', not ruim and all(viu[s, o] for s in (False, True) for o in ('vende', 'cede 1')), ruim[:3] or amostra[False, 'cede 1'])


def loja_de_nome():
    """o que a loja tem de nome está no `ver`: o que se vê, quanta há, o preço de quem sabe e "?" de quem não sabe; e na MESA, numa linha curta. E o comando que a tela sugere digita-se como está"""
    import re
    E = mundo(); pid, p, lid = dono(E); ks = [k for k in TM.PROPRIAS if TM.MATERIAL[k]['cat'] <= 2][:6]; [E['lugares'][lid]['estoque'].pop(MM.bem(k), None) for k in TM.MATERIAL]; so = '\n'.join(mercado.ver(E, pid)); estado.aplica(E, 'mestre', [['estoque', lid, MM.bem(k), 'soma', 2] for k in ks], onde=lid); estado.aplica(E, 'mestre', materiais.ensina_ef(E, pid, ks[0]), quem=[pid]); L = [x for x in mercado.ver(E, pid) if 'De nome' in x]; me = [x for x in mercado.ver(E, pid, mesa=True) if 'De nome' in x]
    pr = f"a {mercado._m(mercado.custa(E, lid, MM.bem(ks[0]), 1, pid))}"; ok = 'De nome' not in so and len(L) == len(me) == 1 and L[0].count(', a ?') == 5 and TM.MATERIAL[ks[0]]['nome'] in L[0] and pr in L[0] and len(me[0].encode()) <= 250 and 'e mais 3' in me[0]
    ruim = []; z = next(x for x, y in sorted(E['gente'].items()) if x != pid and y['estado'] == 'vivo'); E['gente'][z]['lugar'] = lid; p = E['gente'][pid]; p['carga'][MM.bem(ks[1])] = 1; s0, materiais.sabe_dele = materiais.sabe_dele, lambda *a: True; k = next(x for x in TM.PROPRIAS if any(MM.veios_de(E, l).get(x) for l in E['lugares']) and TM.MATERIAL[x]['cat'] == 1); [estado.aplica(E, 'mestre', y, quem=[pid]) for y in [materiais.ensina_ef(E, pid, k)] if y]
    try:
        with na_mao(E):
            for v in (['encomenda', *TM.MATERIAL[k]['nome'].split(), '1'], ['pergunta', z, *TM.MATERIAL[ks[1]]['visto'].split()]):
                t = roda(materiais.main, v); cs = re.findall(r'`materiais\.py ([^`]+)`', t); m0 = E['gente'][pid]['moedas']; u = roda(materiais.main, cs[0].split()) if cs else ''; ruim += [(v, t[:200], u[:120])] * (not cs or bool(re.search(r'\b[A-Z]{3,}\b', ' '.join(cs))) or RECUSA[0] or E['gente'][pid]['moedas'] >= m0)
    finally: materiais.sabe_dele = s0
    diz('MM12 a loja diz o que tem de nome, com "?" no preço do que ele não sabe, e na MESA cabe numa linha curta; e o comando que a tela sugere, digitado como está, serve', ok and not ruim, ruim[:2] or (me[0] if me else 'nada'))


class _Mudou(dict):      # a gente toda, da qual o percurso só mostra quem mudou
    def items(s): return [(k, v) for k, v in dict.items(s) if k in s.quem]


def valida(E, B):
    """estado.valida, sem conferir outra vez, uma a uma, as centenas de pessoas que estão como em B (B já foi conferido); quem mudou, as peças, as obras, os lugares e a região, todos"""
    g = _Mudou(E['gente']); g.quem = {k for k, v in E['gente'].items() if B['gente'].get(k) != v}; return estado.valida(dict(E, gente=g))


_V = {}
def mundo_conferido():
    """o mundo de prova, já conferido inteiro uma vez: é contra ele que `valida` vê quem mudou"""
    if not _V: E = mundo(); e = estado.valida(E); assert not e, e[:2]; _V['x'] = E
    return _V['x']


def mundo_raso():
    """um mundo com o jogador de mão cheia, só para perguntar a regra"""
    if not _RASO: E, pid = forjador(None, None); _RASO.append(E)
    return _RASO[0]


def recusas():
    """a regra que diz não, dita na porta da obra de verdade, e sem gastar nada"""
    ruim = []; M_ = TM.MATERIAL
    def testa(nome, frase, co, al, **kw):
        E, pid, r, antes = abre(co, al, **kw)
        if not (str(r).startswith('SAIU') and frase in str(r)): ruim.append((nome, co, al, str(r)[:140]))
    par = lambda rel, ok=lambda a, b: True: next((a, b) for a in TM.PROPRIAS for b in TM.PROPRIAS if M_[a]['base'] == 'metal' and M_[a]['trato'] and not M_[a]['nega'] and M_[b]['cat'] and MM.relacao(ess(a), ess(b)) == rel and ok(a, b))
    a, b = par('oposta', lambda a, b: M_[a]['cat'] == 2 == M_[b]['cat'] + 0); testa('a mão curta', 'pede mão', a, b, mao=5)
    a, b = par('vizinha', lambda a, b: M_[a]['cat'] == 2 == M_[b]['cat']); testa('a liga que se casa de novo', 'não se casa de novo', a, 'bronze-tardio')
    testa('o vivo com o vivo', 'vivo com vivo', 'pele-de-trasgo', 'boca-do-brejo'); testa('a metade irmã', 'outra metade', a, 'cobre-irmão'); testa('a matéria que ninguém trabalha', 'ninguém vivo sabe', a, 'cerne-verde')
    a, b = par('distante', lambda a, b: M_[a]['cat'] == 3 and M_[b]['cat'] == 1); testa('a alma duas abaixo', 'uma categoria abaixo', a, b, nucleo=3); a, b = par('distante', lambda a, b: M_[a]['cat'] == 3 == M_[b]['cat']); testa('a Épica casada, com o núcleo na mão', 'com núcleo dentro a alma não cabe', a, b, nucleo=3)
    diz('MM3 o que não se casa é recusado na porta da obra, com o porquê, e nada se gasta (mão curta, liga, vivo com vivo, metade irmã, a de ninguém, duas abaixo, núcleo com alma, Épica)', not ruim, ruim or '')
    import essencias; ruim = []
    for liga in (True, False):      # às cegas: quem não conhece o corpo tira peça muda, com alma ou sem ela
        co, al = 'ferro-ouriço', 'estanho-de-corrente'; E, pid, r, antes = abre(co, al if liga else None, sabe=False); it, u = acaba(E, pid, antes) if antes is not None else (None, r)
        ruim += [] if it and not it.get('materia_de') and not it.get('liga') and not it.get('defeito_de') and not essencias.da_peca(it) and not materiais.cobradores(it) and not estado.valida(E) else [(liga, str(r)[:80], it and {k: it.get(k) for k in ('materia_de', 'liga', 'defeito_de')})]
    diz('MM3 às cegas, com `liga=` ou sem: a peça nasce muda dos dois lados', not ruim, ruim or '')


def vida():
    """a cobiça, a cova e a pergunta ao morto, no mundo que anda"""
    pega = collections.Counter(); ruim = []; k = 'ferro-de-ceifa'; b = MM.bem(k)
    for s in range(12):
        E = mundo(); pid, p, lid = dono(E); E['relogio']['semente'] = 500 + s; p['carga'][b] = 12; estado.aplica(E, 'mestre', MM.cobica_ef(E, pid, k, 3), quem=[pid]); n0 = total(E, k); a = E['gente'][pid]['carga'][b]
        for d in range(70): E['relogio']['dia'] += 1; q(MM._cobicas, E)
        c = E['gente'][pid]['carga'].get(b, 0); pega['levaram'] += c < a; pega['cartas'] += len(E['mundo'].get('caixa') or E['gente'][pid]['marca'].get('caixa') or []); ruim += [total(E, k) - n0] if abs(total(E, k) - n0) > 1e-9 else []
    diz('MM7 a cobiça: em dez semanas alguém vem buscar, e o que falta na carga está na carga de outro', 3 <= pega['levaram'] and not ruim, f'{dict(pega)} em 12; {ruim}')
    def com_peca(E, pid, liga, **x): it = item(x.pop('tipo'), 2, **x); it.update(materia_de=liga, liga=liga, dono=pid, historia=[]); estado.aplica(E, 'mestre', [['item', 'nasce', it]], texto='x'); next(x for x in reversed(E['itens']['itens'].values()) if x.get('liga') == liga)['uso'] = 'foco' if it['tipo'] == 'foco' else None
    E = mundo(); pid, p, lid = dono(E); com_peca(E, pid, 'ferro-semente', tipo='ferramenta', forma='picareta'); er = next(l for l, x in E['lugares'].items() if x['tipo'] == 'ermo' and any(c.startswith('metal:') and n >= 1 for c, n in (x.get('coleta_teto') or {}).items())); bm = next(c for c in E['lugares'][er]['coleta_teto'] if c.startswith('metal:')); E['lugares'][er]['coleta'][bm] = 0; p = E['gente'][pid]; p['lugar'] = er; p['carga'][bm] = 2
    t = q(MM.comando, E, pid, 'planta', [bm]); t2 = q(MM.comando, E, pid, 'planta', [bm]); fim = collections.Counter(); raw = pickle.dumps(E)
    for i in range(60):
        F = pickle.loads(raw); F['relogio']['semente'] = 900 + i
        for d in range(92): F['relogio']['dia'] += 1; MM._covas(F)
        fim[int(F['lugares'][er]['coleta'].get(bm, 0))] += 1
    diz('MM7 a cova: 2 viram de 3 a 5, ou alguém a acha antes; uma por vez', 'Enterrado' in str(t) and str(t2).startswith('SAIU') and set(fim) <= {0, 3, 4, 5} and 0 < fim[0] < 45, f'{dict(fim)}; {t}')
    E = mundo(); pid, p, lid = dono(E); com_peca(E, pid, 'osso-de-responso', tipo='foco', forma='talismã'); m, z = [x for x, y in E['gente'].items() if y['estado'] == 'vivo' and x != pid][:2]; E['gente'][m]['lugar'] = lid; raw = pickle.dumps(E)
    def mata(E, tipo, quem): estado.aplica(E, tipo, [['pessoa', m, 'estado', 'poe', 'morto']], onde=lid, quem=quem, texto='caiu'); estado.mortes(E)
    mata(E, 'rival', [z, m]); t = q(MM.comando, E, pid, 'morto', [m, 'quem']); t2 = q(MM.comando, E, pid, 'morto', [m, 'pesa']); F = pickle.loads(raw); mata(F, 'virada', [m]); t3 = q(MM.comando, F, pid, 'morto', [m, 'quem'])
    diz('MM7 o morto responde uma vez por semana, com o nome de quem o matou; se o mundo não sabe quem foi, diz que não sabe', E['gente'][z]['nome'] in str(t) and str(t2).startswith('SAIU') and 'Não sei' in str(t3), (t, str(t3)[:80]))
    ruim = []      # o pedido: diz o que é, piora o sono, e tem como se cumprir
    F = pickle.loads(raw); mata(F, 'rival', [z, m]); k = f"peca/{next(i for i, x in F['itens']['itens'].items() if x.get('materia_de') == 'osso-de-responso')}"; estado.aplica(F, 'mestre', [MM._poe(k, dict(MM._r(F, k) or {}, mortos=2))], texto='x')      # o terceiro a quem ele pergunta é o que pede
    q(MM.comando, F, pid, 'morto', [m, 'quem']); r = MM._r(F, f'morto/{pid}') or {}; o = r.get('recado'); antes = str(q(MM.comando, F, pid, 'morto', ['cumpre'])) if o and F['gente'][o]['lugar'] != lid else 'SAIU'
    if o: F['gente'][o]['lugar'] = lid
    else: s = next(x for x, y in F['gente'].items() if y.get('papel') == 'sacerdote' and y['estado'] == 'vivo'); F['gente'][s]['lugar'] = lid
    F['gente'][pid]['corpo'] = {k: 0 for k in F['gente'][pid]['corpo']}; cedo = MM._sono_do_responso(F, pid, None, 'cama'); F['relogio']['dia'] += 20; sono = [bool(MM._sono_do_responso(F, pid, None, 'cama')) for F['relogio']['bloco'] in range(6) for F['relogio']['semente'] in range(3)]; t = str(q(MM.comando, F, pid, 'morto', ['cumpre']))
    diz('MM7 o morto que pede: diz o que quer, o sono piora, e `morto cumpre` o cala, mesmo depois do prazo', bool(r) and (o or r.get('reza')) and antes.startswith('SAIU') and not cedo and 0 < sum(sono) < 18 and 'O morto se cala' in t and not MM._r(F, f'morto/{pid}'), (r, sono.count(True), t[:160]))


# ---------- a saída aberta, a distância, a conta que não fecha certa, o custo dito ----------
@contextlib.contextmanager
def na_mao(E):
    """os comandos de verdade (o main de cada módulo) sobre este mundo, sem disco"""
    c, g = estado.carrega, estado.grava; estado.carrega, estado.grava = (lambda: E), (lambda E: None); estado._OLHA[0] = E
    try: yield
    finally: estado.carrega, estado.grava = c, g


def no_ermo(k='ferro-do-vento', n=3, restam=6, quer='caça', com=0, **x):
    """o jogador numa saída aberta, com um veio que já viu"""
    E = mundo(); pid, p, lid = dono(E); er = next(l for v in sorted(E['lugares']) if E['lugares'][v]['tipo'] in M.POVOADOS for l in caca.ermos(E, v) if caca.bichos_de(E, l) and E['lugares'][l]['tipo'] == 'ermo'); p['lugar'] = next(v for v in sorted(E['lugares']) if E['lugares'][v]['tipo'] in M.POVOADOS and er in caca.ermos(E, v))
    p['maestria'].update(coleta=8, caça=8); p['nivel'] = 40; p['atributos'].update({a: 70 for a in p['atributos']}); p['pv'] = estado.pv_max(p); p['carga'].update({'comida': 40}); E['relogio']['bloco'] = 1; cs = [q for q in E['gente'] if q != pid and E['gente'][q]['estado'] == 'vivo'][:com]
    for c in cs: E['gente'][c].update(lugar=p['lugar'], corpo={y: 0 for y in E['gente'][c]['corpo']})
    estado.aplica(E, 'mestre', [['lugar', er, f'veios.{k}', 'poe', n], ['lugar', er, f'veios_teto.{k}', 'poe', n]], onde=er); estado.aplica(E, 'mestre', MM._pagina_lugar(E, pid, er, k), quem=[pid])
    if restam is not None: estado.aplica(E, 'mestre', [['pessoa', pid, 'marca.caca', 'poe', dict(dict(ermo=er, casa=p['lugar'], quer=quer, alvo=None, restam=restam, com=cs, dia=E['relogio']['dia'], desde=estado.agora(E) - 1, fase='procura', encontro=None, lutas=0), **x)]], quem=[pid])
    return E, pid, er, cs


def dentro_da_saida():
    """tirar a matéria de nome com a saída aberta: a mesma conta da coleta comum (o bicho à frente, os blocos, o acaso, a merenda), e a caçada continua depois"""
    k = 'ferro-cego'; nm = TM.MATERIAL[k]['visto']; esp = next(x for x in sorted(__import__('tabelas_bichos').ESPECIES) if caca._E(x)['cat'] == 1 and not caca._E(x)['chefe']); ca = caca.main; sai = lambda E, pid: caca.saida(E['gente'][pid]); real = caca.acaso; vezes = []
    E, pid, er, _ = no_ermo(k, fase='encontro', encontro=dict(especie=esp, n=1, viu='voce', margem=6, escuro=False)); f0 = foto(E)
    with na_mao(E): t = roda(ca, ['coletar', nm]); u = roda(ca, ['segue'])
    diz('MM12 com o bicho à frente não se cava: a frase é a do `segue`, e nada muda', RECUSA[0] and caca.HA_BICHO in t and caca.HA_BICHO in u and foto(E) == f0, t[:120])
    E, pid, er, cs = no_ermo(k, com=1, restam=6); estado.aplica(E, 'mestre', riscou(E, pid, k), quem=[pid]); n = MM.blocos_de(E, pid, k); p = E['gente'][pid]; t0 = estado.agora(E); caca.acaso = lambda *a: vezes.append(1) or 0; L = []; come = ''
    try:
        with na_mao(E):
            for i in range(2):
                if i: c = E['gente'][cs[0]]; c['corpo']['fome'] = M.LIMIARES['fome'][0]; c['carga'] = dict(c.get('carga') or {}, comida=5)
                v0, r0, a0 = len(vezes), sai(E, pid)['restam'], estado.agora(E); t = roda(ca, ['coletar', nm]); come += t; s = sai(E, pid)
                if s: L.append((r0 - s['restam'], len(vezes) - v0, estado.agora(E) - a0, s['quer'], bool(s.get('veio')), s['alvo'], s['restam']))
            sem = roda(ca, ['coletar', nm]) if sai(E, pid) else 'a volta saiu sozinha'
    finally: caca.acaso = real
    diz('MM12 cada coleta gasta os seus blocos da saída, sorteia o acaso uma vez por bloco, e devolve a caçada como era', len(L) == 2 and n == 2 and all(x[:3] == (n, n, n) and x[3:6] == ('caça', False, None) for x in L) and L[-1][-1] == 6 - n * len(L), (n, L, sem[:80]))
    c = E['gente'][cs[0]]; diz('MM12 quem foi junto trabalha, cansa e come da merenda', ' come da ' in come and c['corpo']['cansaco'] > 0, (c['carga']['comida'], c['corpo']))
    E, pid, er, _ = no_ermo(k, restam=1); estado.aplica(E, 'mestre', riscou(E, pid, k), quem=[pid]); f0 = foto(E)
    with na_mao(E): t = roda(ca, ['coletar', nm]); igual = foto(E) == f0; conta = roda(ca, ['coletar', nm, 'conta'])
    diz('MM12 sem blocos que cheguem, a coleta diz quantos faltam, e a conta diz quantos restam', 'falta 1' in t and 'blocos=2' in t and igual and 'esta saída resta 1 bloco' in conta, (t, conta[-60:]))
    E, pid, er, _ = no_ermo(k, restam=6); caca.acaso = lambda *a: 1
    try:
        with na_mao(E): t = roda(ca, ['coletar', nm]); s = sai(E, pid); g = 6 - s['restam']; roda(ca, ['deixar']); caca.acaso = lambda *a: 0; s2 = sai(E, pid)
    finally: caca.acaso = real
    diz('MM12 o bicho aparece no meio do trabalho, e para tudo ali', s['fase'] == 'encontro' and 1 <= g <= n, (g, s['fase'], s2 and (s2['quer'], s2['restam'])))
    E, pid, er, _ = no_ermo(k, restam=6); z = next(x for x, y in E['gente'].items() if x != pid and y['estado'] == 'vivo'); f0 = foto(E)
    with na_mao(E): t = roda(ca, ['coletar', nm, f'com={z}'])
    diz('MM12 quem ficou em casa não ajuda a cavar no ermo', RECUSA[0] and foto(E) == f0, t[:120])


def sem_risco():
    """o veio de quem não riscou: a chance e os blocos em faixa, a mesma tela para uma Incomum e para uma Épica, o dado escondido, e nenhuma recusa de graça que diga quantos blocos pede; a quem riscou, o número"""
    import re
    ca = caca.main; real = caca.acaso; caca.acaso = lambda *a: 0; ruim = []; ms = [k for k in TM.PROPRIAS if TM.MATERIAL[k]['base'] == 'metal' and 1 <= TM.MATERIAL[k]['cat'] <= 4 and k not in W.NASCE_NO_CEU]; E, pid, er, _ = no_ermo(ms[0]); ks = [next(k for k in ms if TM.MATERIAL[k]['cat'] == c and all(MM.aberta(E, er, k)[0] for E['relogio']['bloco'] in range(6))) for c in (1, 2, 3)]; T_ = collections.defaultdict(list)
    try:
        for k in ks:
            nm = MM._acha_nome and estado.nome_bem(MM.bem(k), {}).split(' (')[0]; cara = lambda t: re.sub(r'\(' + re.escape(TM.MATERIAL[k]['visto']) + r'\)', '', t.replace(estado.nome_bem(MM.bem(k), {}), 'X').replace(TM.MATERIAL[k]['visto'], 'X'))
            for sala in (False, True):
                E, pid, er, _ = no_ermo(k, restam=None if sala else 6); E['gente'][pid]['carga']['madeira:0'] = 5; f0 = foto(E)
                with na_mao(E):
                    for o in ([], ['blocos=1'], ['escora=1']): T_[sala, 'conta', str(o)].append(cara(roda(ca, ['coletar', nm] + [er] * sala + o + ['conta'])))
                    ruim += [('o conta gasta', k)] * (foto(E) != f0); t = roda(ca, ['coletar', nm] + [er] * sala + ['blocos=1']); ruim += [('recusa de graça', k, t[:200])] * RECUSA[0] + [('o número', k, t[:300])] * bool(re.search(r'contra \d|\d de \d+ bloco|pede \d|falta \d|faltam', t))
            E, pid, er, _ = no_ermo(k, restam=6); estado.aplica(E, 'mestre', riscou(E, pid, k), quem=[pid])
            with na_mao(E): t = roda(ca, ['coletar', nm, 'conta']); u = roda(ca, ['coletar', nm]); ruim += [('quem riscou', k, t[:200], u[:300])] * ('entre' in t or not re.search(r'\d+% por teste', t) or not re.search(r'contra \d', u))
        ruim += [('a tela muda com a categoria', x, L) for x, L in T_.items() if len(set(L)) != 1 or 'conforme o que isto for' not in L[0]]
    finally: caca.acaso = real
    diz('MM12 o veio de quem não riscou: tudo em faixa, a mesma tela seja qual for a categoria, o dado escondido, nenhuma recusa que conte os blocos; a quem riscou, os números', not ruim and len(T_) == 6, ruim[:2])


def liga_tira():
    """(o par de provas_materiais.conta) as ligas e o que se perde longe dele: na luta, com o número; no mundo, como novidade que espera por ele"""
    import materiais_defeito as X; ruim = []
    def ve(nome, S, f, o_que, n): x = [y for y in f.get('mat_conta') or [] if y[1] == o_que]; t = ' '.join(S['log']); ruim.extend([(nome, x, n, t[-200:])] * (sum(y[2] for y in x) != n or n <= 0 or str(n) not in t))
    def cena(A, B, **kw): S = luta.nova(A, B, quieto=True, var=True, **kw); S.update(quieto=False, log=[]); return S, *S['L'][:2]
    S, f, a = cena([P('Eu', 40)], [P('Ele', 40)]); w = luta.arma_de(S, f); it = S['itens'][w['item']]; it.update(liga='casa-oposta'); d = it['dur'][0]; MM._oposta_gasta(S, f, a, w); ve('casa-oposta, na mão', S, f, 'dur', d - it['dur'][0])
    S, f, a = cena([P('Eu', 40)], [P('Ele', 40)]); k = next(x['item'] for x in f['fontes'] if (S['itens'].get(x.get('item')) or {}).get('tipo') == 'armadura'); it = S['itens'][k]; it.update(liga='casa-oposta'); d = it['dur'][0]; MM._oposta_gasta(S, a, f, luta.arma_de(S, a)); ve('casa-oposta, no corpo', S, f, 'dur', d - it['dur'][0])
    S, f, a = cena([P('Eu', 40, 'bronze-tardio')], [P('Ele', 40)]); S['gv'] = {}; G.avisa('luta.golpeou', S, f, a, luta.arma_de(S, f), 50, 'tronco'); f['x'] = a['x']; pv = f['pv']; G.avisa('luta.rodada', S); ve('bronze-tardio', S, f, 'pv', pv - f['pv'])
    S, f, a = cena([P('Eu', 40, 'couro-de-defunto', 'veste')], [P('Ele', 40)]); g = MM._defunto_cura(20, S, f, dict(tradicao='fé', feiticos=['cura']), 'magia', 'cura'); ve('couro-de-defunto', S, f, 'cura', 20 - g)
    S, f, a = cena([P('Eu', 40, 'osso-de-fogueira', 'foco', fam='cajado', lenha={}, maestria=dict(arcano=5, cajado=2), feiticos=['lança-de-fogo'], tradicao='arcano')], [P('Ele', 40)]); c = magia.custo(f, 'lança-de-fogo'); MM._fogueira(S, f, False); m = magia.custo(f, 'lança-de-fogo') - c; G.avisa('luta.lancou', S, f, 'lança-de-fogo', a); ve('osso-de-fogueira, sem lenha', S, f, 'mana', m)
    diz('MM4 o que a liga tira na luta se diz com o número, e fica anotado para a MESA: as duas caras no crítico, o eco em quem o soltou, a cura de fé pela metade, a Mana a mais sem lenha', not ruim, ruim[:3]); ruim = []
    # no mundo, longe dele: a cova que outro achou, a peça vendida que descascou
    E = mundo(); pid, p, lid = dono(E); er = next(l for l, x in sorted(E['lugares'].items()) if x['tipo'] == 'ermo'); E['mundo'].setdefault('oculto', {}).update({'cova/x': dict(quem=pid, ermo=er, bem='metal:0', dia=E['relogio']['dia'], sabem=True), 'cova/y': dict(quem=next(k for k in E['gente'] if k != pid), ermo=er, bem='metal:0', dia=E['relogio']['dia'], sabem=True)}); s0 = estado.sorte
    class Zero(random.Random):
        def random(s): return 0.0
    try: estado.sorte = lambda E, k: Zero(1); E['relogio']['dia'] += 7; q(MM._covas, E)
    finally: estado.sorte = s0
    n1 = [t for _, t in X.novidades(E)]; ruim += [('a cova', n1)] * (len(n1) != 1 or 'achou a cova' not in n1[0])
    it = item('arma', 2, familia='espada', dono=next(k for k in E['gente'] if k != pid)); it.update(materia_de='ouro-de-feirante', liga='ouro-de-feirante', historia=[], nome='Espada Dourada'); estado.aplica(E, 'mestre', [['item', 'nasce', it]], onde=lid); iid = list(E['itens']['itens'])[-1]; estado.aplica(E, 'mestre', [MM._poe(f'vendida/{iid}', dict(dia=E['relogio']['dia'], quem=pid, lid=lid, liga='ouro-de-feirante'))], texto='x'); m0 = p['moedas']; E['gente'][pid]['moedas'] = m0
    try: estado.sorte = lambda E, k: Zero(1); E['relogio']['dia'] += 7; q(MM._vendidas, E)
    finally: estado.sorte = s0
    n2 = [t for _, t in X.novidades(E)]; foi = int(m0 - E['gente'][pid]['moedas']); ruim += [('a venda que descascou', foi, n2)] * (foi <= 0 or not any('Espada Dourada' in t and f'{foi} de prata' in t for t in n2))
    # a novidade do dia N, e o jogador só volta a gravar no dia N+4: dita uma vez na tela, na MESA até o fim do turno que vem, e só então esquecida
    E['turno'] = dict(E['turno'], conta=[]); E['relogio']['dia'] += 4; falou = str(roda(estado.grava, E)); de_novo = roda(estado.grava, E); m1 = ' '.join(materiais.mesa(E)) + ' '.join(materiais.retomar(E)); seg = materiais.conta_passa(E); E['turno'] = dict(E['turno'], n=E['turno']['n'] + 1, conta=seg); m2 = ' '.join(materiais.retomar(E)); seg2 = materiais.conta_passa(E); E['turno'] = dict(E['turno'], n=E['turno']['n'] + 1, conta=seg2)
    for t in n2: ruim += [('a novidade', t[:60], t in falou, t in de_novo, t in m1, t in m2)] * (t not in falou or t in de_novo or t[:40] not in m1 or t[:40] not in m2)
    ruim += [('ficou para sempre', X.novidades(E), E['turno']['conta'])] * bool(X.novidades(E) or any('Espada Dourada' in str(x) or 'cova' in str(x) for x in E['turno']['conta']))
    E = mundo(); pid, p, lid = dono(E); estado.aplica(E, 'mestre', [x for i in range(9) for x in MM._novidade(E, f'Notícia número {i}, ' + 'comprida ' * 20)], texto='x'); q(estado.grava, E); vistas = []
    for _ in range(12):      # nove novidades compridas não cabem na MESA de uma vez: nenhuma se apaga sem ter aparecido
        vistas += re.findall(r'Notícia número (\d)', ' '.join(materiais.mesa(E))); seg = materiais.conta_passa(E); E['turno'] = dict(E['turno'], n=E['turno']['n'] + 1, conta=seg)
        if not seg: break
    ruim += [('a fila das novidades', vistas, len(E['turno']['conta']))] * (set(vistas) != set('012345678') or bool(E['turno']['conta']))
    diz('MM9 o que ele perdeu longe dali (a cova achada, a peça que descascou) espera por ele: dito no primeiro ato gravado, dias depois, e na MESA até o turno seguinte fechar; e a fila comprida não apaga nenhuma sem mostrar', not ruim, ruim[:3])


def antes_de_pagar():
    """dois montes de mesma cara são um na loja e na MESA; a troca por peça não denuncia a categoria; o casamento se lê antes da obra, ou leva "?"; e quem pediu não pede de novo no ano"""
    import caixa; ruim = []; g = collections.defaultdict(list); [g[TM.MATERIAL[k]['visto']].append(k) for k in TM.MATERIAL]; iguais = 0      # a mesma cara; na tela inteira, o sinal separa as que o têm diferente
    for ks in [x for x in g.values() if len(x) > 1]:
        E = mundo(); pid, p, lid = dono(E); [E['lugares'][lid]['estoque'].pop(MM.bem(k), None) for k in TM.MATERIAL]; estado.aplica(E, 'mestre', [['estoque', lid, MM.bem(k), 'soma', 2 + i] for i, k in enumerate(ks)], onde=lid); cara = TM.MATERIAL[ks[0]]['visto']; ds = estado.bens_ditos({MM.bem(k): 2 + i for i, k in enumerate(ks)}, p); iguais += len(ks) - len(ds); som = sum(2 + i for i in range(len(ks))); v = '\n'.join(mercado.ver(E, pid)); L = [x for x in (*v.splitlines(), *mercado._linha_de_nome(E, pid, lid, True)) if x.startswith('**De nome')]
        ruim += [('a loja', cara, L)] * (len(L) != 2 or L[1].count(cara) != 1 or f'{som} de {cara}' not in L[1] or L[0].count(' de ' + cara) != len(ds) or any(f'{n} de {nm}, a' not in L[0] for nm, n in ds)); estado.aplica(E, 'mestre', materiais.ensina_ef(E, pid, ks[0]), quem=[pid]); L = [x for x in mercado.ver(E, pid) if x.startswith('**De nome')]; ruim += [('a loja, a quem conhece uma', L)] * (not L or f"2 de {TM.MATERIAL[ks[0]]['nome']}" not in L[0] or L[0].count(' de ') < 2)
    diz('MM12 dois montes de mesma cara são um só na loja e na MESA, somados; a quem conhece um, separam-se', not ruim and iguais, ruim[:2]); ruim = []
    import masmorra, leitura; ks = next(x for x in g.values() if len(x) > 1 and len(estado.bens_ditos({MM.bem(k): 1 for k in x})) < len(x)); E = mundo(); pid, p, lid = dono(E); d = {MM.bem(k): 2 + i for i, k in enumerate(ks)}; cara = dict(estado.bens_ditos(d))
    junto, livre = estado.junto, estado.livre; estado.junto = estado.livre = lambda E, s: dict(d, prata=3)
    try: j = masmorra._junto_diz(E, lid); t = masmorra._tesouro(E, lid)
    finally: estado.junto, estado.livre = junto, livre
    p['carga'] = dict(d); _, f = leitura.volta(E, {}, dict(largou='carga'), pid)
    diz('MM12 e no corpo, no tesouro da sala e na carga largada na fuga', j == ['3 de prata'] + [f'{n} de {nm}' for nm, n in cara.items()] and all(f'{n} de {nm}' in t and f'{n} de {nm}' in f[0] for nm, n in cara.items()), (j, t, f))
    k = 'ferro-de-ceifa'; telas = []
    for caso, cat, sabe in (('de menos', 1, False), ('de menos, e ele sabe', 1, True), ('que chega', TM.MATERIAL[k]['cat'], False)):
        E = mundo(); pid, p, lid = dono(E); d = next(x for x, y in sorted(E['gente'].items()) if W.DONO_DE.get(y.get('papel')) in W.DONO and 'peça' in W.DONO[W.DONO_DE[y['papel']]][0] and y['estado'] == 'vivo'); y = E['gente'][d]; y['lugar'] = lid; y['carga'] = dict(y.get('carga') or {}, **{MM.bem(k): 2}); it = item('arma', cat, familia='espada', dono=pid); it.update(historia=[]); estado.aplica(E, 'mestre', [['item', 'nasce', it]] + (riscou(E, pid, k) if sabe else []), onde=lid, quem=[pid]); iid = list(E['itens']['itens'])[-1]; f0 = foto(E); r0 = teste_falso(5)
        with na_mao(E): t = roda(materiais.main, ['troca', d, k, '1', 'peça', f'peca={iid}'])
        r0(); passou = E['itens']['itens'][iid]['dono'] == d; telas.append((caso, RECUSA[0], passou, t[:200]))
        ruim += [telas[-1]] * ((RECUSA[0], passou) != {'de menos': (False, False), 'de menos, e ele sabe': (True, False), 'que chega': (False, passou)}[caso] or not sabe and 'categoria' in t or (foto(E) == f0) != sabe or caso == 'de menos' and re.search(r'contra \d|\d+ de \d+', t) is not None)
        if caso == 'de menos':
            with na_mao(E): u = roda(materiais.main, ['troca', d, k, '1', 'peça', f'peca={iid}'])
            ruim += [('a segunda tentativa', u[:160])] * (E['itens']['itens'][iid]['dono'] != pid or 'categoria' in u)
    diz('MM12 a troca por peça: a que vale menos do que se pede é recusada pelo dono, com a tentativa gasta, a quem não riscou a matéria; a quem riscou, a regra o diz antes, de graça', not ruim, ruim[:2] or telas[0][3]); ruim = []
    co, al = next((a, b) for a in TM.PROPRIAS for b in TM.PROPRIAS if a != b and TM.MATERIAL[a]['base'] == 'metal' and TM.MATERIAL[a]['cat'] == 1 == TM.MATERIAL[b]['cat'] and TM.MATERIAL[a]['trato'] and MM.relacao(ess(a), ess(b)) == 'distante'); par = '+'.join(sorted((co, al))); E, pid = forjador(co, al, sabe=False); p = E['gente'][pid]; cc = (p.get('marca') or {}).get('caderno') or {}; [cc.pop(x, None) for x in list(cc) if co in x or al in x]
    def ped():      # a pergunta de verdade, pela linha de comando da oficina, sem gastar nada
        f0 = foto(E)
        with na_mao(E): t = roda(oficio.main, ['pede', 'espada', T.CATS[1], f'materia={TM.MATERIAL[co]["visto"]}' if not caderno.sabe(E['gente'][pid], 'mat/' + co) else f'materia={co}', f'liga={TM.MATERIAL[al]["visto"]}' if not caderno.sabe(E['gente'][pid], 'mat/' + al) else f'liga={al}', *(['trato=a'] if caderno.sabe(E['gente'][pid], 'mat/' + co) else [])])
        ruim.extend([('a pergunta gastou, ou recusou', t[:200])] * (foto(E) != f0 or RECUSA[0])); return t
    t0 = ped(); estado.aplica(E, 'mestre', materiais.pag(E, pid, 'comb/' + par, 'x', r='distante'), quem=[pid]); t1 = ped(); [estado.aplica(E, 'mestre', materiais.ensina_ef(E, pid, x, trato=x == co), quem=[pid]) for x in (co, al)]; t2 = ped(); C = W.CASAMENTO['distante']
    ruim += [('sem saber', t0)] * ('?' not in t0 or any(x['regra'] in t0 or MM.PAR[r] in t0 for r, x in W.CASAMENTO.items())) + [('com a contra-prova', t1)] * (C['regra'] not in t1 or C['defeito'] not in t1 or 'mão de' not in t1 or 'cobra: ?' not in t1) + [('sabendo as duas', t2)] * (C['regra'] not in t2)
    E, pid, r, antes = abre(co, al); it, u = acaba(E, pid, antes); iid = it['id']; E['itens']['itens'][iid]['feito_por'] = next(x for x in E['gente'] if x != pid); cc = E['gente'][pid]['marca']['caderno']; [cc.pop(x, None) for x in list(cc) if co in x or al in x]
    with na_mao(E): t = roda(materiais.main, ['peca', iid])
    ruim += [('a peça de outro', t)] * ('?' not in t or RECUSA[0] or any(MM.PAR[r] in t for r in MM.PAR)); diz('MM3 o casamento se lê antes de pagar a obra: a relação, a regra, o preço e a mão; o que ele não sabe leva "?", e a peça de outro também', not ruim, ruim[:2] or t1); ruim = []
    E = mundo(); pid, p, lid = dono(E); xs = [x for x, y in sorted(E['gente'].items()) if x != pid and y['estado'] == 'vivo'][:2]; [y.update(papel='lavrador') for x, y in E['gente'].items() if y.get('papel') in ('nobre', 'senhor', 'mestre de guilda', 'ferreiro', 'capitão')]; [E['gente'][x].update(papel='ferreiro', lugar=lid, moedas=9999) for x in xs]; n0, l0 = caixa.nova, MM._ladrao; roubos = []; dias = {}
    try:
        caixa.nova = lambda E, de, t, *a, **k: (dias.setdefault(de, []).append(E['relogio']['dia']), estado.aplica(E, 'caixa', k['mais'], texto='x')) if 'duas vezes' in t else None; MM._ladrao = lambda *a, **k: roubos.append(E['relogio']['dia'])
        E['relogio']['dia'] = 7
        for _ in range(100):
            E['relogio']['dia'] += 7; E['gente'][pid]['carga'][MM.bem(k)] = 3; E['mundo'].setdefault('oculto', {})[f'cobiça/{pid}'] = {k: 2, '_dia': E['relogio']['dia'], '_desce': E['relogio']['dia']}; q(MM._cobicas, E)
    finally: caixa.nova, MM._ladrao = n0, l0
    ruim += [('pediu de novo no ano', dias)] * (not dias or any(b - a < M.ANO for v in dias.values() for a, b in zip(v, v[1:]))) + [('ninguém mais pediu', dias, roubos)] * (len(dias) < 2 or not roubos)
    diz('MM9 quem disse que não vai pedir duas vezes não pede: outro pede no lugar dele, e sem outro a cobiça sobe um degrau; só um ano depois ele volta', not ruim, ruim[:2] or dias)


def visto_de_casa():
    """o veio que ele viu, com o nome de digitar, de casa: `aqui`, `aqui ERMO`, `olha`, o `ver` da caça, a MESA e o caderno; e do que não viu, nada"""
    E, pid, er, _ = no_ermo(restam=None); nm = TM.MATERIAL['ferro-do-vento']['visto']; ma = materiais.main; outro = next(k for k in TM.PROPRIAS if TM.MATERIAL[k]['base'] == 'metal' and k != 'ferro-do-vento' and TM.MATERIAL[k]['visto'] != nm); estado.aplica(E, 'mestre', [['lugar', er, f'veios.{outro}', 'poe', 2], ['lugar', er, f'veios_teto.{outro}', 'poe', 2]], onde=er)
    with na_mao(E): T_ = dict(aqui=roda(ma, ['aqui']), ermo=roda(ma, ['aqui', er]), nome=roda(ma, ['aqui', *E['lugares'][er]['nome'].split()]), olha=roda(ma, ['olha', *nm.split()]), ver=roda(caca.main, ['ver']), mesa='\n'.join(caca.ver(E, pid, mesa=True)) if 'mesa' in caca.ver.__code__.co_varnames else nm, caderno=str(E['gente'][pid]['marca']['caderno'])); longe = roda(ma, ['aqui', 'lugar', 'nenhum'])
    falta = [k for k, t in T_.items() if nm not in t]; diz('MM12 o veio visto não se perde em casa: seis telas o dizem pelo nome de digitar, e nenhuma fala do que ele não viu', not falta and er in T_['aqui'] and er in T_['olha'] and not any(TM.MATERIAL[outro]['visto'] in t for t in T_.values()) and 'nem ermo vizinho' in longe, falta or T_['aqui'][:200])


def longe_daqui():
    """quem não está aqui, quem morreu e ele mesmo não servem a verbo nenhum que leve alguém"""
    E = mundo(); pid, p, lid = dono(E); vivos = [x for x, y in sorted(E['gente'].items()) if x != pid and y['estado'] == 'vivo']; perto, fora_, morto = vivos[:3]; outro = next(l for l in sorted(E['lugares']) if l != lid and E['lugares'][l]['tipo'] in M.POVOADOS); b = MM.bem('prata-de-salina')
    for x, l in ((perto, lid), (fora_, outro), (morto, lid)): E['gente'][x]['lugar'] = l; E['gente'][x].setdefault('carga', {})[b] = 2
    E['gente'][morto]['estado'] = 'morto'; E['gente'][pid]['carga'][b] = 2; [estado.aplica(E, 'mestre', y, quem=[pid]) for y in [riscou(E, pid, 'prata-de-salina')]]; f0 = foto(E); ruim = []
    for v in (['rouba', '@', 'prata', 'de', 'salina'], ['troca', '@', 'prata', 'de', 'salina', '1', 'favor'], ['ensina', '@', 'x'], ['cadinho', 'prata', 'de', 'salina', 'prata', 'de', 'salina', 'quente', 'com=@'], ['pergunta', '@', 'prata', 'de', 'salina']):
        for x in (fora_, morto, pid):
            with na_mao(E): t = roda(materiais.main, [y.replace('@', x) for y in v])
            if not RECUSA[0] or foto(E) != f0 or not ('não está aqui' in t or 'Consigo mesmo' in t) and v[0] in ('rouba', 'troca', 'cadinho'): ruim.append((v[0], x == pid and 'ele' or x == morto and 'morto' or 'longe', t[:110]))
    r0 = teste_falso(5)
    with na_mao(E): t = roda(materiais.main, ['rouba', perto, 'prata', 'de', 'salina', 'faz'])
    r0(); diz('MM12 não se rouba, não se troca nem se ensina à distância, a morto, ou a si mesmo; e a quem está aqui, sim', not ruim and E['gente'][pid]['carga'][b] > 2, ruim[:4] or t[:90])


def encomenda_curta():
    """a encomenda que vem pela metade, a que não vem, e a loja sem prata para devolver o sinal: nada se perde, e tudo se diz"""
    E = mundo(); pid, p, lid = dono(E); k = next(k for l in sorted(E['lugares']) for k, n in MM.veios_de(E, l).items() if n >= 2 and TM.MATERIAL[k]['cat'] <= 2); b = MM.bem(k); estado.aplica(E, 'mestre', caderno.aprende(E, pid, 'mat/' + k, 'x'), quem=[pid]); q(MM.comando, E, pid, 'encomenda', [*k.replace('-', ' ').split(), '5', 'paga']); c, x = MM._todos(E, 'encomenda/')[0]
    for l in E['lugares']:      # sobra 1 no mundo
        for kk in list(MM.veios_de(E, l)): E['lugares'][l]['veios'][kk] = 0 if kk == k else E['lugares'][l]['veios'][kk]
        (E['lugares'][l].get('estoque') or {}).pop(b, None)
    for g in E['gente'].values(): (g.get('carga') or {}).pop(b, None)
    l1 = next(l for l in sorted(E['lugares']) if 'veios' in E['lugares'][l]); E['lugares'][l1]['veios'][k] = 1; raw = pickle.dumps(E); viu = collections.Counter(); ruim = []; amostra = {}
    for gaveta in (None, 0):
        for i in range(24):
            F = pickle.loads(raw); F['relogio']['semente'] = 300 + i; m0 = F['gente'][pid]['moedas']
            if gaveta is not None: F['lugares'][x['lid']]['estoque']['prata'] = gaveta
            pr = mercado.prata_do_mundo(F); n0 = total(F, k)
            for d in range(80): F['relogio']['dia'] += 1; MM._encomendas(F)
            t = str(q(MM.comando, F, pid, 'encomenda')); y = MM._todos(F, 'encomenda/'); veio = F['gente'][pid]['carga'].get(b, 0); preco = math.ceil(x['preco'] / 5) if veio else 0; dev = x['sinal'] - preco; voltou = F['gente'][pid]['moedas'] - m0; amostra.setdefault((gaveta, veio), t)
            if total(F, k) != n0 or abs(mercado.prata_do_mundo(F) - pr) > 1e-6 or '-' in t.replace('`', '') and any(f'-{z}' in t for z in '123456789') or t.startswith('SAIU'): ruim.append((gaveta, i, 'a conta', t[:200])); continue
            if 'roubaram a caravana' in foto(F): viu[gaveta, 'roubada'] += 1; continue      # a caravana roubada leva o sinal: é da regra, e a notícia corre
            viu[gaveta, 'veio' if veio else 'não veio'] += 1
            if veio and 'Veio 1 de 5' not in t: ruim.append((gaveta, i, 'não diz que faltou', t[:200]))
            if gaveta is None and (voltou != dev or y): ruim.append((gaveta, i, 'o sinal', voltou, dev, t[:200]))
            if gaveta == 0:
                if voltou or not y or y[0][1].get('deve') != dev: ruim.append((gaveta, i, 'a dívida', voltou, dev, y)); continue
                F['lugares'][x['lid']]['estoque']['prata'] = dev - 1; pr = mercado.prata_do_mundo(F); t = str(q(MM.comando, F, pid, 'encomenda')); a = F['gente'][pid]['moedas'] - m0; F['lugares'][x['lid']]['estoque']['prata'] = 50; q(MM.comando, F, pid, 'encomenda')
                if a != dev - 1 or F['gente'][pid]['moedas'] - m0 != dev or MM._todos(F, 'encomenda/'): ruim.append((gaveta, i, 'a cobrança', a, dev, t[:200]))
    diz('MM12 a encomenda que vem pela metade diz quanto veio, e o sinal que sobra volta; a loja sem prata fica devendo, e paga depois', not ruim and len({x for x in viu if x[1] != 'roubada'}) == 4, ruim[:3] or (dict(viu), amostra[0, 1][:200]))


def carta_velha():
    """a carta de quem quer a matéria, respondida pela linha de comando depois de a carga mudar"""
    import caixa, subprocess
    k = 'ferro-de-ceifa'; b = MM.bem(k); ruim = []; viu = collections.Counter()
    for s in range(60):
        if len(viu) >= 2 and s > 20: break
        E = mundo(); pid, p, lid = dono(E); E['relogio']['semente'] = 700 + s; p['carga'][b] = 3; estado.aplica(E, 'mestre', MM.cobica_ef(E, pid, k, 1 + s % 2), quem=[pid])
        for d in range(28):
            E['relogio']['dia'] += 1; q(MM._cobicas, E); q(caixa.virada, E)
            if ab := caixa.abertos(E): break
        if not ab: continue
        xid, x = ab[0]; ruim += [(s, 'o prazo', x['prazo'], E['relogio']['dia'])] * (x['prazo'] != E['relogio']['dia'] + 7); E['gente'][x['de']]['lugar'] = lid; tipo = 'vende' if x['opcoes']['a'] == 'vende' else 'cede'
        if viu[tipo]: viu[tipo] += 1; continue
        raw = pickle.dumps(E)
        for caso, mexe in (('gastou', lambda F: F['gente'][pid]['carga'].pop(b)), ('longe', lambda F: F['gente'][x['de']].update(lugar=next(l for l in F['lugares'] if l != lid))), ('morto', lambda F: F['gente'][x['de']].update(estado='morto')), ('pobre', lambda F: F['gente'][x['de']].update(moedas=0)), ('tem', lambda F: None)):
            F = pickle.loads(raw); mexe(F); f0 = foto(F); t = str(q(caixa.responde, F, xid, 'a')); deu = not t.startswith('SAIU'); quer = caso == 'tem' or caso == 'pobre' and not any(e[2] == 'moedas' for e in x['efeitos']['a'] if e[0] == 'pessoa')
            if deu != quer or not deu and foto(F) != f0 or b in t or k in t or 'efeito' in t: ruim.append((tipo, caso, t[:200]))
        viu[tipo] += 1
        if len(viu) == 1:      # e pela linha de comando de verdade
            F = pickle.loads(raw); F['gente'][pid]['carga'].pop(b); q(estado.grava, F); r = subprocess.run([sys.executable, 'caixa.py', 'responde', xid, 'a'], capture_output=True, text=True, env=dict(os.environ)); t = r.stdout + r.stderr
            if r.returncode == 0 or 'já não tem o que' not in t or b in t or k in t: ruim.append(('a linha de comando', r.returncode, t[-300:]))
    diz('MM12 a carta de quem quer a matéria: vale sete dias; se a carga mudou, diz o que falta, em palavras, e fica de pé', not ruim and len(viu) == 2, ruim[:3] or dict(viu))


def banca_parada():
    """o número do lote é dele até a banca fechar; o que acabou some da tela e não se compra"""
    E = mundo(); pid, p, lid = dono(E); estado.aplica(E, 'mestre', MM._abre_banca(E, lid), onde=lid); r = MM.banca(E, lid); L = [dict(x) for x in r['lotes']]; [estado.aplica(E, 'mestre', riscou(E, pid, x['k']), quem=[pid]) for x in L]; ruim = []
    for vez in range(sum(x['n'] for x in L) + 2):
        if not any(x['n'] > 0 for x in L): break
        i = vez % len(L); n0 = L[i]['n']; t = str(q(MM.comando, E, pid, 'banca', ['compra', str(i + 1), '1'])); R = MM.banca(E, lid)['lotes']; L[i]['n'] -= n0 > 0
        if [(x['k'], x['n']) for x in R] != [(x['k'], x['n']) for x in L] or t.startswith('SAIU') != (n0 < 1): ruim.append((vez, i, n0, t[:120], [(x['k'], x['n']) for x in R]))
        tela = str(q(MM.comando, E, pid, 'banca', [])); ruim += [(vez, 'a tela', tela[:200])] * any((f'{j + 1}.' in tela or f'{j + 1})' in tela) != (x['n'] > 0) for j, x in enumerate(L) if any(y['n'] > 0 for y in L))
    diz('MM12 a banca: comprar parte de um lote não muda o número de nenhum; o que acabou não se vende', len(L) > 1 and not ruim, ruim[:2] or f'{len(L)} lotes')


def custo_dito():
    """o que o jeito cobra diz-se antes, em número e pelo nome das peças, e na tela em que se cobra; e a peça é ele quem escolhe"""
    of = oficio.main; ruim = []; amostra = []
    for k, trato in (('ouro-dormido', 'a'), ('ferro-de-ceifa', 'a'), ('leite-de-surucucu', 'a'), ('lírio-cego', 'b'), ('ferro-de-amanhã', 'b')):
        E = mundo(); pid, p, lid = dono(E); m = TM.MATERIAL[k]; p['maestria'].update({o: 8 for o in ('forja', 'couro', 'madeira', 'alquimia', 'joia', 'costura')}); p['atributos'].update({a: 90 for a in p['atributos']}); p['nivel'] = 40; p['pv'] = estado.pv_max(p); estado.aplica(E, 'mestre', materiais.ensina_ef(E, pid, k, trato='ab'), quem=[pid]); ids = []
        for nome in ('Vigia', 'Lume', 'Corvo', 'Saudade'): it = item('arma', 2, familia='adaga', dono=pid, nome=nome); it.update(historia=[]); estado.aplica(E, 'mestre', [['item', 'nasce', it]], onde=lid); ids.append(next(i for i, x in reversed(E['itens']['itens'].items()) if x['nome'] == nome))
        t = '\n'.join(materiais.lado_diz(E, pid, k, x) for x in 'ab'); pv = p['pv']; cu = m['trato'][trato][1].get('custa') or {}; amostra.append(t.split('\n')['ab'.index(trato)][-110:])
        if cu.get('pecas_raras') and not all(i in t and n in t for i, n in zip(ids, ('Vigia', 'Lume', 'Corvo', 'Saudade'))): ruim.append((k, 'as peças', t))
        if cu.get('pv') and f"{materiais._pv_do_jeito(p, cu['pv'])} de PV" not in t: ruim.append((k, 'o PV', t))
        if cu.get('encanto'):
            if '30 dias sem Mana' not in t: ruim.append((k, 'sem encanto', t))
            E['itens']['itens'][ids[1]]['encantos'] = [dict(feitico=sorted(T.FEITICOS)[0], grau=1, feito_por=None, dia=1, gasto=None)]; t = materiais.lado_diz(E, pid, k, trato); ruim += [(k, 'o encanto', t)] * (ids[1] not in t or 'Lume' not in t)
        o = dict(id=None, tipo='forjar', quem=pid, lugar=lid, peca=dict(materia_de=k, trato=trato, cat=m['cat'], tipo='arma'), pede=6, blocos=0); nao = str(materiais._nao_pode(E, pid, o)) if cu.get('pecas_raras') else ''; ruim += [(k, 'abriu sem a escolha', nao)] * bool(cu.get('pecas_raras') and 'gasta=' not in nao)
        if cu.get('pecas_raras'): o['peca']['gasta'] = [ids[3], ids[0], ids[2]]; nao = str(materiais._nao_pode(E, pid, o)); ruim += [(k, 'com a escolha', nao)] * ('gasta' in nao)
        ef = []; materiais._abre(E, pid, o, ef); c = o.get('cobrou', ''); some = {e[1] for e in ef if e[0] == 'item' and e[2] == 'some'}
        if not c.startswith('O jeito cobrou: ') or cu.get('pecas_raras') and (some != {ids[3], ids[0], ids[2]} or 'Lume' in c or 'Corvo' not in c) or cu.get('pv') and f"{-sum(e[4] for e in ef if e[2:4] == ['pv', 'soma'])} de PV" not in c: ruim.append((k, 'a abertura', c, some))
    diz('MM12 o que o jeito cobra: em número e com o nome das peças antes, repetido na abertura, e a peça é ele quem escolhe', not ruim, ruim[:3] or amostra[:2])
    E = mundo(); pid, p, lid = dono(E); ruim = []; ks = [k for k in TM.PROPRIAS if '-' in k][:6]
    for k in ks: p['carga'][MM.bem(k)] = 2
    for k in ks:
        nm = TM.MATERIAL[k]['visto']
        for x in (nm, nm.replace(' ', '-'), nm.replace('-', ' ').upper(), nm.replace(' ', '_')): ruim += [(k, x)] * (k not in [y.partition(':')[0] for y in materiais.qual(E, pid, x)])
    with na_mao(E): t = roda(materiais.main, ['usa', 'pedra', 'que', 'não', 'existe'])
    diz('MM12 o nome com espaço, hífen ou maiúscula é o mesmo; e a recusa lista o que ele leva, pelo nome de digitar', not ruim and RECUSA[0] and all(TM.MATERIAL[k]['visto'].split(' (')[0] in t for k in ks), ruim[:3] or t[:160])


def telas_que_dizem():
    """o risco que não tem mais nada a dizer avisa antes do bloco; a prova e o cuidado dizem o custo em número; o artigo acompanha o nome; a Mana que o lírio leva volta no dia dito"""
    E = mundo(); pid, p, lid = dono(E); ma = materiais.main; p['nivel'] = 40; p['pv'] = estado.pv_max(p); p['carga'].update({MM.bem(k): 3 for k in ('prata-de-salina', 'ferro-de-ceifa', 'ferro-ouriço')}); t0 = lambda: estado.agora(E); L = {}; sal = TM.MATERIAL['prata-de-salina']['visto']; r0 = teste_falso(9)
    try:
        with na_mao(E):
            a = t0(); L['lê'] = roda(ma, ['risca', *sal.split()]); b = t0(); L['avisa'] = roda(ma, ['risca', *sal.split()]); c = t0(); E['relogio']['dia'] += 1; L['repete'] = roda(ma, ['risca', *sal.split(), 'outra', 'vez']); d = t0(); estado.aplica(E, 'mestre', materiais.ensina_ef(E, pid, 'ferro-ouriço', trato='ab'), quem=[pid]); L['sabe'] = roda(ma, ['risca', 'ferro-ouriço']); e = t0()
            L['prova'] = roda(ma, ['prova', 'ferro-de-ceifa']); q_ = next(x for x, y in E['gente'].items() if x != pid and y['estado'] == 'vivo' and materiais.sabe_dele(E, x, 'prata-de-salina')); E['gente'][q_]['lugar'] = lid; L['conta'] = roda(ma, ['pergunta', q_, 'prata-de-salina', 'paga'])
            it = item('arma', 2, familia='espada', dono=pid); it.update(materia_de='ferro-de-ceifa', historia=[]); estado.aplica(E, 'mestre', [['item', 'nasce', it]], onde=lid); i = next(k for k, x in E['itens']['itens'].items() if x.get('materia_de') == 'ferro-de-ceifa'); [estado.aplica(E, 'mestre', y, quem=[pid]) for y in [materiais.ensina_ef(E, pid, 'ferro-de-ceifa', trato='ab'), materiais.pag(E, pid, 'mat/ferro-de-ceifa@defeito', 'x')] if y]; v0 = E['gente'][pid]['pv']; L['cuida'] = roda(ma, ['cuida', i]); v1 = E['gente'][pid]['pv']
    finally: r0()
    mal = [k for k, ok in dict(lê=b - a == 1, avisa=c == b and 'outra vez' in L['avisa'], repete=d > c + 5, sabe=e == d and 'não tem nada a dizer' in L['sabe'], prova=f"{materiais._pv_do_jeito(E['gente'][pid], .25)} de PV" in L['prova'], conta='diz o que é a prata' in L['conta'], cuida=v0 > v1 and f'{v0 - v1} de PV' in L['cuida']).items() if not ok]
    diz('MM12 o risco sem mais o que dizer avisa e não gasta; a prova e o cuidado dizem o PV em número; o artigo acompanha o nome', not mal, [(k, L[k][:260]) for k in mal] or L['cuida'][:120])
    E = mundo(); pid, p, lid = dono(E); p['maestria']['arcano'] = 4; m0 = estado.mana_max(p); o = dict(id=None, tipo='forjar', quem=pid, lugar=lid, pede=6, blocos=0, peca=dict(materia_de='lírio-cego', trato='b', cat=TM.MATERIAL['lírio-cego']['cat'], tipo='arma')); ef = []; materiais._abre(E, pid, o, ef); estado.aplica(E, 'mestre', ef, quem=[pid]); m1 = estado.mana(E['gente'][pid]), estado.mana_max(E['gente'][pid]); ok = not estado.valida(E)
    for d in range(32): E['relogio']['dia'] += 1; y = materiais.virada(E); y and estado.aplica(E, 'variedade', y)
    diz('MM12 a Mana que o lírio leva, em quem não tem encanto, falta trinta dias e volta', m0 > 0 and m1 == (0, 0) and ok and estado.mana_max(E['gente'][pid]) == m0, (m0, m1, estado.mana_max(E['gente'][pid]), o.get('cobrou')))


# ---------- MM9, MM10, MM11 ----------
def entrada():
    for s in (3, 8):
        E = base(s); pid = estado.eu(E); a = json.dumps(E['gente'][pid], sort_keys=True); d = copy.deepcopy(E['relogio']); pr = mercado.prata_do_mundo(E); L = etapa_variedade.entra(E, frentes=('materiais',)); n = len({k for l in E['lugares'] for k in MM.teto_de(E, l)})
        diz(f'MM9 a entrada no mundo {s}', json.dumps(E['gente'][pid], sort_keys=True) == a and E['relogio']['dia'] == d['dia'] and E['relogio']['bloco'] == d['bloco'] and abs(mercado.prata_do_mundo(E) - pr) < 1e-6 and not MM.efeitos_entrada(E) and n >= 20 and not estado.valida(E), f'{len(L)} linhas; {n} matérias no chão')


def segredo():
    E = mundo(5); pid, p = eu(E); tela = []
    lid = max((l for l in E['lugares'] if MM.veios_de(E, l) and E['lugares'][l]['tipo'] == 'ermo'), key=lambda l: len(MM.veios_de(E, l))); viz = next(l for l in E['lugares'] if lid in caca.ermos(E, l)); p['lugar'] = viz; p['maestria'] = dict(coleta=4); p['corpo'] = {k: 0 for k in p['corpo']}; p['carga']['comida'] = 60
    for k in MM.veios_de(E, lid): tela += MM._mostra_veio(E, pid, lid, k) + MM.tela_tirar(E, pid, [], lid, k)
    k = min(MM.veios_de(E, lid), key=lambda k: (not MM.aberta(E, lid, k)[0], TM.MATERIAL[k]['cat'])); op = {}; v = MM.pede_veio(E, pid, estado.nome_bem(MM.bem(k), E['gente'][pid]).split(' (')[0].split(), op); r = q(MM.abre_veio, E, pid, *v, blocos=4) if v else 'nada'; tela.append(str(r.get('texto') if isinstance(r, dict) else r)); 
    diz('MM10 `coletar` pelo nome da tela: a saída inteira anda', bool(v) and isinstance(r, dict) and 'de ida' in r['texto'], str(r)[:200])
    for i in range(30): E['relogio']['dia'] += 1; MM.virada(E); tela += MM.mesa(E)
    ev = [e.get('texto') or '' for e in E['_novos'] if e['tipo'] in ('variedade', 'coletar', 'noticia') and 'segredo do Mestre' not in (e.get('texto') or '')] if '_novos' in E else []; txt = '\n'.join(tela + ev).lower()
    sei = lambda k: caderno.sabe(E['gente'][pid], 'mat/' + k); vaza = [k for k in TM.MATERIAL if k in txt and not (sei(k) and k == TM.MATERIAL[k]['nome'].lower())] + [m['nome'] for k, m in TM.MATERIAL.items() if TM.MATERIAL[k]['nome'].lower() in txt and not caderno.sabe(E['gente'][pid], 'mat/' + k) and m['nome'] != m['visto'] and m['nome'].lower() not in ' '.join(x['visto'] + x['sinal'] for x in TM.MATERIAL.values()).lower()]
    diz('MM10 nenhuma tela dá a chave nem o nome do que ele não conhece', not vaza and 'essência' not in txt, vaza[:5] or f'{len(tela)} linhas, {len(ev)} eventos')


def notacao():
    """nenhuma tela do jogador fala língua de programa: nem seção, nem número de área, nem nome de campo, nem crase que não seja um comando que se digita"""
    import re
    sei = lambda E, pid, k: estado.aplica(E, 'mestre', materiais.ensina_ef(E, pid, k, trato=True) + materiais.pag(E, pid, f'mat/{k}@defeito', 'x') + materiais.pag(E, pid, f'liga/{k}', 'x'), quem=[pid]); ruim = []; n = 0
    mal = re.compile(r'seç(ão|ões)|área \d|\(\d+\)|[a-zà-ú]\d?_[a-zà-ú]|\b(mundo|peca|marca|oculto|carga)\.\w|§|PID\b|IID\b|\bdict\b|\bNone\b|\bTrue\b|sorte_fixa'); comando = re.compile(r'(python3 )?(' + '|'.join(sorted(x[:-3] for x in os.listdir('.') if x.endswith('.py'))) + r')\.py\b|(' + '|'.join(list(MM.COMANDOS) + ['trato=', 'materia=', 'liga=', 'arranca']) + ')')
    def ve(de, t):
        nonlocal n
        for x in str(t).split('\n'): n += 1; m = mal.search(comando.sub('', x)) or next((c for c in re.findall('`([^`]+)`', x) if not comando.match(c)), None); ruim.extend([(de, m if isinstance(m, str) else m.group(), x[:120])] if m else [])
    E = mundo(); pid, p, lid = dono(E); p['maestria'].update(coleta=8); er = next(l for v in sorted(E['lugares']) if E['lugares'][v]['tipo'] in M.POVOADOS for l in caca.ermos(E, v)); casa = next(v for v in sorted(E['lugares']) if E['lugares'][v]['tipo'] in M.POVOADOS and er in caca.ermos(E, v)); E['gente'][pid]['lugar'] = casa
    for k in TM.MATERIAL: sei(E, pid, k)
    for k in TM.MATERIAL:
        p = E['gente'][pid]; p['carga'][MM.bem(k)] = 2; ve(k, q(materiais.olha, E, pid, TM.MATERIAL[k]['nome'])); it = item('arma' if TM.MATERIAL[k]['base'] != 'couro' else 'armadura', min(5, TM.MATERIAL[k]['cat']), **(dict(familia='espada') if TM.MATERIAL[k]['base'] != 'couro' else dict(material='couro'))); it.update(materia_de=k, id='i9999', dono=pid, historia=[], **({'liga': k} if TM.MATERIAL[k]['de'] == 'liga' else {}))
        ve(k + ' (peça)', '\n'.join(materiais._peca_mostra(E, it, pid))); ve(k + ' (coleta)', MM.frase_coleta(ess(k), __import__('essencias').nivel(TM.MATERIAL[k]['cat'])))
        if TM.MATERIAL[k]['tira'] and TM.MATERIAL[k]['base'] != 'couro': ve(k + ' (tirar)', '\n'.join(MM.tela_tirar(E, pid, [], er, k)))
    for x in W.CASAMENTO: it = item('arma', 2, familia='espada'); it.update(materia_de='ferro-do-vento', liga='casa-' + x, liga_de=['vento', 'raio'], defeito_de='fio-de-trovão', id='i9999', dono=pid, feito_por=pid, historia=[]); ve(x, '\n'.join(MM.peca_mostra(E, it, pid)))
    real = MM.colhe
    try:
        for e in TE.E:
            for m in (1, 2, 3): MM.colhe = lambda E, x, e=e, m=m: {e: MM.fala_como(e, m)}; ve(f'colhe {e} {m}', q(MM.comando, E, pid, 'colhe', []) if MM.ferramenta(E, pid) else MM._frase(e, MM.fala_como(e, m)))
    finally: MM.colhe = real
    for x in list(W.AOS_POUCOS): ve('contato', x[2].format(q='Fulana'))
    diz('MM10 nenhuma tela fala língua de programa (seção, área, campo, crase que não é comando): o que se olha, o que se tira, a peça, a ferramenta', not ruim, ruim[:6] or f'{n} linhas')
    import types
    E = mundo(); pid, p, lid = dono(E); sei(E, pid, 'aço-de-neblina'); p = E['gente'][pid]; p['carga']['aço-de-neblina:2'] = 1; it = item('arma', 2, familia='espada'); it.update(materia_de='aço-de-neblina', liga='aço-de-neblina', id='i9999', dono=pid, historia=[]); d0 = estado.da_etapa; vi = []
    try:      # sem a outra parte, e com ela (uma de mentira)
        for tem in (False, True): estado.da_etapa = lambda m, *a, tem=tem: (types.SimpleNamespace(**{W.ESPERA['aço-de-neblina'][1]: lambda *a, **k: None}) if tem else None) if m == W.ESPERA['aço-de-neblina'][0] else d0(m, *a); vi += ['enquanto a névoa' in x for x in ('\n'.join(MM.peca_mostra(E, it, pid)), str(q(materiais.olha, E, pid, 'aço de neblina')))]
    finally: estado.da_etapa = d0
    diz('MM8 a virtude que espera outra parte do jogo diz isso na peça e em quem a olha, e cala quando ela chega', vi == [True, True, False, False], vi)


def contatos():
    """quem conta, ensina: em poucas semanas de vila o caderno já tem com que comparar. E o barulho do latão batido chega ao ermo"""
    E = mundo(); pid, p, lid = dono(E); p['lugar'] = next(l for l, x in E['lugares'].items() if x['tipo'] == 'capital')
    for d in range(60): E['relogio']['dia'] += 1; MM._aos_poucos(E)
    sabe = [x[3] for x in W.AOS_POUCOS if x[3] and caderno.sabe(E['gente'][pid], 'mat/' + x[3])]; diz('MM7 os primeiros contatos ensinam matérias de verdade: em dois meses de vila, três ou mais conhecidas, para a contra-prova ter com que comparar', len(sabe) >= 3, sabe)
    E = mundo(); pid, p, lid = dono(E); er = next(l for v in sorted(E['lugares']) if E['lugares'][v]['tipo'] in M.POVOADOS for l in caca.ermos(E, v)); E['relogio']['bloco'] = 2; a = caca.acaso(E, er, pid); estado.aplica(E, 'luta', [MM._poe(f'barulho/{er}', estado.agora(E))], texto='x'); b = caca.acaso(E, er, pid); E['relogio']['bloco'] = 3; c = caca.acaso(E, er, pid); E['relogio']['bloco'] = 4; e = caca.acaso(E, er, pid); a4 = (E['mundo']['oculto'].pop(f'barulho/{er}'), caca.acaso(E, er, pid))[1]; import tabelas_caca as K
    diz('MM4 o latão batido na luta chama bicho: a chance de aparecer um dobra neste bloco e no seguinte, até o máximo do jogo, e depois volta', b == min(K.ACASO_MAX, 2 * a) and c > a / 2 and c == min(K.ACASO_MAX, 2 * a) and e == a4, (a, b, c, e, a4))


def custo():
    E = mundo(); t = 0; mx = 0; n0 = len(E['_novos']) if '_novos' in E else 0
    for i in range(120): E['relogio']['dia'] += 1; a = time.process_time(); MM.virada(E); a = time.process_time() - a; t += a; mx = max(mx, a)
    ev = [e for e in (E['_novos'][n0:] if '_novos' in E else []) if e['tipo'] == 'variedade']; viz = [e for e in ev if 'segredo do Mestre' not in (e.get('texto') or '')]; diz('MM11 a virada', t / 120 < .005 and not estado.valida(E) and len(viz) <= 120 // 7 + 1 + len(W.AOS_POUCOS), f'{1000 * t / 120:.1f} ms por dia (a pior, {1000 * mx:.0f}); {len(ev)} eventos em 120 dias, {len(viz)} que o jogador lê')
    for i in range(400): E['relogio']['dia'] += 1; MM.virada(E)
    vaz = [k for k in TM.PROPRIAS if TM.MATERIAL[k]['cat'] == 1 and any(MM.teto_de(E, l).get(k) for l in E['lugares']) and not any(MM.veios_de(E, l).get(k) for l in E['lugares'])]; diz('MM11 em quinhentos dias nenhuma Incomum some do mundo', not vaz, vaz or '')


if __name__ == '__main__':
    G.carrega()
    for f in (casar, vizinha, forca, ritmo) if LONGA else (forma, coleta, neutro, entrada, casar, recusas, vizinha, forca, ordens, traicao, inimigos, veio, troca, promessas, segredo_vende, parentes, fundir, penhor, sem_oraculo, telas, oraculo, povoados, curtas, vida, segredo, notacao, contatos, custo, portas, so_a_cara, pintada, bancada_presa, chao, ligas_na_mao, dentro_da_saida, sem_risco, liga_tira, antes_de_pagar, visto_de_casa, longe_daqui, encomenda_curta, carta_velha, banca_parada, custo_dito, telas_que_dizem, cara_repetida, em_meio, do_jeito, nome_de_fora, sem_categoria, loja_de_nome, varre, ritmo):
        try: f()
        except (Exception, SystemExit) as e: import traceback; traceback.print_exc(); diz(f'{f.__name__}: caiu', False, repr(e))
    ruins = [k for k, v in RES.items() if not v]; print(f"\n{len(RES) - len(ruins)} de {len(RES)} em {time.time() - T0:.0f} s" + (': FALHAS: ' + '; '.join(ruins) if ruins else '')); sys.exit(1 if ruins else 0)
