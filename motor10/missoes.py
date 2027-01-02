#!/usr/bin/env python3
"""missoes.py — MOTOR 10, ETAPA FINAL: O QUADRO DE MISSÕES. Cada lugar de povo tem um quadro; quem tem motivo no estado põe a missão nele (o caçador contra os lobos,
o mercador que quer escolta, o senhor contra a frente, a guilda contra a masmorra) e paga da bolsa dele. Qualquer um pode cumprir: o personagem e os rivais.
A MISSÃO CONTRA A FRENTE, cumprida, tira um passo dela. Quem toma e não cumpre perde fama, e quem pediu lembra.

  python3 missoes.py ver                  o quadro do lugar do personagem e as missões que ele tomou
  python3 missoes.py toma MID [mesmo]     toma a missão (só no lugar do quadro dela); a que já não cabe no prazo é recusada, com a conta (com `mesmo`, vai assim)
  python3 missoes.py entrega MID          confere e cumpre: a entrega sai da carga; a caça, a limpeza, a morte e a escolta se conferem pelo que aconteceu; a paga sai da bolsa de quem pediu
  python3 missoes.py larga MID            larga a missão tomada (perde fama; quem pediu lembra)
  python3 missoes.py fim MID LETRA        fecha a missão por um dos fins que o `tramas.py ver MID` mostra, com o preço de cada um (`entrega` é o fim a)
Tipos: caça (matar N de uma espécie num ermo) · entrega (levar N de um bem a quem pediu) · limpar (a masmorra, até o chefe) · matar (o dono da frente, ou o chefe)
· escolta (levar alguém até um lugar) · investigar (abrir o que a frente esconde)
(A PARTE 2, FASE 2: a paga da missão se negocia pelo teste de fala, no pedido que o jogador declara: `fala.py missao MID` (grande: +50%, uma vez, nunca acima de 60% da bolsa
de quem a posta). O capítulo 30.)
"""
import json, os, sys
import tabelas as T
import tabelas_mundo as M
import tabelas_regiao as R
import estado
import ganchos as G      # (variedade)


def tem(E): return bool((E.get('mundo') or {}).get('meta'))
def todas(E): return E['mundo'].get('missoes') or {}
def abertas(E, lid=None): return {k: m for k, m in todas(E).items() if m['estado'] == 'aberta' and (lid is None or m['onde'] == lid)}


def _quem(E, de):
    return E['gente'][de]['nome'] if de in E['gente'] else E['lugares'][de]['nome'] if de in E['lugares'] else str(de)


def _bolsa(E, de):
    return E['gente'][de]['moedas'] if de in E['gente'] else E['lugares'][de]['estoque'].get('prata', 0) if de in E['lugares'] else 0


def toca(E, m):
    """(a conferência do Dia 59) A MISSÃO 'limpar' CONTRA A HORDA DA TOCA: o alvo é a espécie (não um lugar) e a frente se barra pelo covil. Devolve (a frente, o ermo da toca,
    a espécie), ou None"""
    f = (E['mundo'].get('frentes') or {}).get(m.get('frente')) if m.get('frente') else None
    if m.get('tipo') != 'limpar' or m.get('alvo') in E['lugares'] or not isinstance(f, dict) or f.get('barra') != 'covil': return None
    k, _, er = str(f.get('dono') or '').partition(':')
    er = er if k == 'covil' and er in E['lugares'] else f.get('ermo')
    return (f, er, f.get('especie') or m.get('alvo')) if er in E['lugares'] else None


def texto(E, m):
    boca = m.get('vs_boca')      # (variedade) quem pede diz, do jeito dele, o que quer na roupa de quem vai
    return _texto(E, m) + (f" (quem pede resmunga: {boca.partition(': ')[2] or boca}; quem for vestido do que ele pede ganha um quarto a mais)" if boca else '')


def _texto(E, m):
    a = m.get('alvo'); t = m['tipo']
    if t == 'caça': return f"matar {estado.tantos(m['n'], (estado.especie(a) or {}).get('nome', a), (estado.especie(a) or {}).get('plural'))}" + (f" {estado.em(E, m['ermo'])}" if m.get('ermo') in E['lugares'] else '')
    if t == 'entrega' and m.get('colhe'): return f"colher no mato {m['n']} de {estado.nome_bem(a)} para {_quem(E, m['de'])} (a da loja não serve)"      # (a junção) dizia "trazer", e quem comprava na loja ouvia "colheu 0 de 2"
    if t == 'entrega' and m.get('leva'): return __import__('porta').leva_diz(E, m)      # (a equipe, porta) levar alguma coisa a quem mora na vila vizinha
    if t == 'entrega': return f"trazer {m['n']} de {estado.nome_bem(a)} a {_quem(E, m['de'])}"
    tc = toca(E, m) if t == 'limpar' else None
    if tc:                                                  # (a conferência do Dia 59) a horda: "limpar a toca dos goblins do Souto das Águas, até não sobrar goblin ali" (era "limpar goblin, até o chefe do fundo";
        import tabelas_criaturas as TC                      # na junção ao jogo, "até o chefe da toca" virou "até não sobrar goblin ali": é o que o confere pede, a toca sem cabeças, e o chefe cai ou foge com ela)
        return f"limpar {(E['lugares'][tc[1]].get('covil') or {}).get('nome') or (TC.COVIS.get(tc[2]) or {}).get('nome') or 'a toca'} {estado.de(E, tc[1])}, até não sobrar {(estado.especie(tc[2]) or {}).get('nome', tc[2])} ali"
    if t == 'limpar': return f"limpar {E['lugares'][a]['nome'] if a in E['lugares'] else a}, até o chefe do fundo"
    if t == 'matar': return f"acabar com {m.get('nome_alvo') or a}"
    if t == 'escolta': return f"levar {_quem(E, m['quem_vai'])} até {E['lugares'][a]['nome'] if a in E['lugares'] else a}, {'viva' if G.viva(E) and __import__('gente')._dela(E['gente'].get(m['quem_vai']) or {}) else 'vivo'}"      # (variedade)
    if t == 'investigar': return f"descobrir o que há por trás {estado.de_nome(m.get('nome_alvo') or 'do mistério')}"
    return t


def posta(E, de, lid, tipo, alvo, n=1, paga=None, prazo=None, frente=None, ermo=None, quem_vai=None, nome_alvo=None, cat=0, tipo_ev=None):
    """põe a missão no quadro (um evento "missao"), se há vaga e a mesma ainda não está lá. A paga é da bolsa de quem pede (até 60% dela). Devolve o id, ou None."""
    if not tem(E) or lid not in E['lugares']: return None
    if sum(1 for m in abertas(E, lid).values() if not m.get('perto')) >= R.QUADRO.get(E['lugares'][lid].get('tipo'), 1): return None      # (a equipe, porta) a missão de perto não ocupa vaga
    if any(m['tipo'] == tipo and m.get('alvo') == alvo and m['estado'] in ('aberta', 'tomada') and not m.get('perto') for m in todas(E).values()): return None
    rs = estado.sorte(E, f'missao|{lid}|{tipo}|{alvo}')
    base, vezes = R.MISSAO_PAGA[tipo]; quer = paga if paga is not None else int(base * (vezes ** cat) * (n if tipo in ('caça', 'entrega') else 1))
    paga = int(min(quer, _bolsa(E, de) * 0.6))
    if paga < 3: return None
    W = E['mundo']; k = ((W.get('seq') or {}).get('missao') or 0) + 1; mid = f'm{k:04d}'
    reg = dict(de=de, onde=lid, tipo=tipo, alvo=alvo, n=n, paga=paga, prazo=prazo or E['relogio']['dia'] + rs.randint(*R.MISSAO_PRAZO), frente=frente, estado='aberta', quem=None,
               desde=E['relogio']['dia'], cat=cat)
    if ermo: reg['ermo'] = ermo
    if quem_vai: reg['quem_vai'] = quem_vai
    if nome_alvo: reg['nome_alvo'] = nome_alvo
    reg.update(G.junta('missao.trama', E, reg))      # (variedade)
    tipo_ev = tipo_ev or ('gera' if E['relogio']['eventos'] and _gerando(E) else 'querer')      # quem põe no quadro é a gente do mundo (o querer dela), ou o gerador no Dia 1
    estado.aplica(E, tipo_ev, [['mundo', 'seq', 'missao', 'soma', 1], ['mundo', 'missoes', mid, 'poe', reg]], onde=lid, quem=[de] if de in E['gente'] else [],
                  texto=f"no quadro {estado.de(E, lid)}: {texto(E, reg)} ({paga} de prata; {_quem(E, de)})")
    return mid


_GERANDO = [False]
def _gerando(E): return _GERANDO[0]


def contra_frente(E, pid, lid):
    """quem manda (o senhor, o capitão, o mestre da guilda) põe no quadro a missão contra a frente que ameaça as terras dele"""
    import regiao
    perto = regiao.saltos(E, lid)
    for fid, f in (E['mundo'].get('frentes') or {}).items():
        if f.get('fim') or f.get('onde') is None or perto.get(regiao_lugar(E, f['onde']), 99) > 2 or f['passo'] < 2 or f.get('tipo') == 'fio': continue      # (a etapa do peso) o fio não vai ao quadro: o nome do inimigo é da camada que o abre
        tipo = 'matar' if f.get('exposta') and f.get('barra') == 'dono' else {'mistério': 'investigar'}.get(f['tipo'], 'matar' if f.get('alvo_missao') == 'matar' else f.get('alvo_missao') or 'investigar')
        if tipo == 'investigar' and f.get('exposta'): continue      # o que já veio à luz não se investiga de novo
        alvo = f.get('alvo') or fid
        if posta(E, pid, lid, tipo, alvo, frente=fid, nome_alvo=f.get('nome_alvo') or f['nome'], cat=f.get('cat', 1)): return


def regiao_lugar(E, lid):
    import noticias
    return noticias.origem(E, lid)


def limpar(E, pid, lid):
    import masmorra
    ok = lambda m: E['lugares'].get(m, {}).get('tipo') == 'masmorra' and not E['lugares'][m].get('limpa') and E['lugares'][m].get('molde') != 'covil'      # ninguém paga para acordar dragão
    ms = [m for m in (E['lugares'][lid].get('vizinhos') or []) if ok(m)]
    for e in (E['lugares'][lid].get('vizinhos') or []):
        ms += [m for m in (E['lugares'].get(e, {}).get('vizinhos') or []) if ok(m) and m not in ms]
    for m in ms:
        cat = E['lugares'][m]['niveis'][-1]['cat']
        if posta(E, pid, lid, 'limpar', m, cat=min(cat, 3)): return


# ---------- cumprir ----------
def _abates(E, pid, esp, desde_ev):
    """quantos da espécie a pessoa (ou o grupo dela) tirou da contagem desde aquele evento (pelo registro: os eventos em que ela estava)"""
    n = 0
    arq = os.path.join(estado.pasta(), 'eventos.jsonl'); evs = []
    if os.path.exists(arq): evs = [json.loads(l) for l in open(arq, encoding='utf-8').read().splitlines() if l]
    for e in evs + E['_novos']:
        if e['id'] <= desde_ev or pid not in (e.get('quem') or []): continue
        for x in e.get('efeitos') or []:
            if isinstance(x, list) and len(x) == 5 and x[0] == 'lugar' and x[2] == f'bichos.{esp}' and x[3] == 'soma' and x[4] < 0: n += -x[4]
    return n


def _na_queda(E, pid, er, esp, desde_ev):
    """(a conferência do Dia 59) a pessoa (ou o grupo dela) estava num evento, desde aquele, em que a toca do ermo caiu: o covil desfeito ou sem o chefe, as cabeças da espécie que
    saem da contagem dali (pelo registro: os eventos em que ela estava)"""
    arq = os.path.join(estado.pasta(), 'eventos.jsonl'); evs = []
    if os.path.exists(arq): evs = [json.loads(l) for l in open(arq, encoding='utf-8').read().splitlines() if l]
    for e in evs + E['_novos']:
        if e['id'] <= desde_ev or pid not in (e.get('quem') or []): continue
        for x in e.get('efeitos') or []:
            if not (isinstance(x, list) and len(x) == 5 and x[0] == 'lugar' and x[1] == er): continue
            if x[2] == 'covil' and x[3] == 'poe' and (x[4] is None or (isinstance(x[4], dict) and not x[4].get('chefe'))): return True
            if x[2] == f'bichos.{esp}' and isinstance(x[4], (int, float)) and ((x[3] == 'soma' and x[4] < 0) or (x[3] == 'poe' and x[4] <= 0)): return True
    return False


def confere(E, mid, pid):
    """a missão está cumprida por esta pessoa? (verdade, por quê)"""
    m = todas(E)[mid]; t = m['tipo']; a = m.get('alvo')
    if t == 'caça':
        k = __import__('porta').serve(E, pid, t, a, m.get('ev0', 0)) if E['gente'][pid].get('jogador') else _abates(E, pid, a, m.get('ev0', 0)); return k >= m['n'], f"{min(k, m['n'])} de {m['n']}"      # (a equipe, porta) o mesmo bicho não paga duas missões
    if t == 'entrega' and m.get('colhe'): return __import__('porta').confere_colhe(E, m, pid)      # (a equipe, porta) a missão de colher: o que saiu do mato pela mão dele
    if t == 'entrega' and m.get('leva'): return __import__('porta').confere_leva(E, m, pid)      # (a equipe, porta) entrega-se em mãos, onde a pessoa está
    if t == 'entrega':
        tem_ = (E['gente'][pid].get('carga') or {}).get(a, 0); return tem_ >= m['n'], f"carrega {tem_} de {m['n']}"
    tc = toca(E, m) if t == 'limpar' else None
    if tc:                                                  # (a conferência do Dia 59) a horda da toca: cumprida quando o dono da frente caiu (ou ela foi barrada) e a pessoa tomou parte
        import frentes                                      # (matou da espécie desde que tomou, ou estava no evento em que o chefe ou as cabeças da toca caíram); antes, procurava o lugar "goblin"
        f, er, esp = tc; caiu = not frentes.vivo_dono(E, f) or f.get('fim') == 'barrada'
        fez = caiu and (_abates(E, pid, esp, m.get('ev0', 0)) > 0 or _na_queda(E, pid, er, esp, m.get('ev0', 0)))
        return fez, ('a toca caiu, e você tomou parte' if fez else 'a toca caiu, sem você' if caiu else 'a toca ainda está de pé')
    if t == 'limpar':
        lp = E['lugares'].get(a, {}).get('limpa'); return bool(lp) and pid in (lp.get('quem') or []), ('limpa por você' if lp and pid in (lp.get('quem') or []) else 'limpa por outros' if lp else 'ainda não foi limpa')
    if t == 'matar':
        import frentes
        f = (E['mundo'].get('frentes') or {}).get(m.get('frente')) if m.get('frente') else None
        if f: return f.get('fim') == 'barrada', ('a frente foi barrada' if f.get('fim') == 'barrada' else 'a frente segue')
        return False, 'sem alvo'
    if t == 'escolta':
        q = E['gente'].get(m.get('quem_vai')) or {}; return q.get('lugar') == a and q.get('estado') == 'vivo' and E['gente'][pid]['lugar'] == a, f"{q.get('nome', '?')} está {estado.em(E, q['lugar']) if q.get('lugar') in E['lugares'] else '?'}"
    if (x := G.primeiro('missao.confere', E, m, pid)) is not None: return x      # (variedade)
    if t == 'investigar':
        oc = E['mundo'].get('oculto') or {}; k = sum(1 for c in oc if c.startswith(f"frente/{m.get('frente') or a}/")) if pid == estado.eu(E) else 0
        return k >= 2, f"{k} de 2 coisas descobertas"
    return False, '?'


def cumpre(E, mid, pid, tipo_ev='missao', frase=None, grupo=None, diz=None, var=None):      # (variedade) var: o que o fim escolhido troca na conta (a paga, a troca, a frente)
    """a missão foi cumprida: a paga sai da bolsa de quem pediu (até o que ele tem), a fama sobe, quem pediu lembra, a frente recua um passo. `grupo` (o plano do rival): a experiência
    da missão vai a cada um do grupo, vivo, no mesmo evento (a paga e a fama, a quem tomou). `diz` (o jogador de guerra): a lista onde fica a frase da experiência, para a saída da entrega"""
    import gente, noticias, nivel
    if var is None and tipo_ev == 'rival' and todas(E)[mid].get('trama') and (var := __import__('tramas').do_rival(E, mid, pid, grupo)) == 0: return 0      # (variedade) o rival escolhe o fim dele
    m = {**todas(E)[mid], **(var or {})}; de = m['de']; paga = int(min(m['paga'], _bolsa(E, de)))      # (variedade)
    fm = __import__('porta').fama(E, m, pid)                 # (a equipe, porta) a missão de perto só faz o nome de quem ainda não o tem; (fase 3) a Jura do Nome Calado: sem fama
    ef = [['mundo', 'missoes', mid, 'estado', 'poe', 'cumprida'], ['mundo', 'missoes', mid, 'quem', 'poe', pid]] + ([['pessoa', pid, 'fama', 'soma', fm]] if fm else [])
    if paga > 0: ef += ([['pessoa', de, 'moedas', 'soma', -paga]] if de in E['gente'] else [['estoque', de, 'prata', 'soma', -paga]]) + [['pessoa', pid, 'moedas', 'soma', paga]]
    ef += __import__('porta').paga_ef(E, m, pid)            # (a equipe, porta) quem não tem prata paga em casa, matéria ou ensino
    if m['tipo'] == 'entrega' and not m.get('leva') and not m.get('sem'):       # (variedade) (a equipe, porta: o que se leva à vila vizinha não é bem da carga)
        ef += [['pessoa', pid, f"carga.{m['alvo']}", 'soma', -m['n']]] + ([['pessoa', de, f"carga.{m['alvo']}", 'soma', m['n']]] if de in E['gente'] else [['estoque', de, m['alvo'], 'soma', m['n']]])
    if de in E['gente']: ef += gente.lembra(E, de, pid, f"cumpriu a missão que eu paguei ({texto_curto(E, m)})", 3, ajudou=True)
    lev = __import__('nome_lamina').leva(E, pid) if m['tipo'] in ('caça', 'limpar', 'matar') else ''      # (a equipe, nome) a missão de sangue sai na notícia com o nome de quem forjou a peça
    ef += noticias.nova(E, m['onde'], f"{E['gente'][pid]['nome']} cumpriu a missão {estado.de(E, m['onde'])}: {_texto(E, m).replace(' (a da loja não serve)', '')}{lev}", 1, ('missão',), quem=pid)
    xp = nivel.feito(E, pid, [nivel.nivel_missao(m.get('cat') or 0)], 'missao', f"a missão {mid}", ja=ef); ef += xp      # (a parte 2, fase 3) a missão cumprida é feito: 10, dobrado a cada categoria do alvo
    junto = [k for k in (grupo or []) if k != pid and E['gente'].get(k, {}).get('estado') == 'vivo']      # (a conferência do Dia 59) o grupo do rival (REGRAS 31.1: "para cada um do grupo"): a experiência a cada um, no mesmo evento
    for k in junto: ef += nivel.feito(E, k, [nivel.nivel_missao(m.get('cat') or 0)], 'missao', f"a missão {mid}", ja=ef)
    ef += G.junta('missao.fim', E, mid, pid, ef)      # (variedade)
    fr_n = nivel.frase(E, pid, xp) if E['gente'][pid].get('jogador') else ''      # (o conserto) a frase da subida e do dom que acordou vai às notas do turno (a saída da missão é do chamador)
    estado.aplica(E, tipo_ev, ef, onde=m['onde'], quem=[pid] + junto + ([de] if de in E['gente'] and E['gente'][de]['estado'] == 'vivo' else []), texto=frase or f"{E['gente'][pid]['nome']} cumpre a missão {mid}: {_texto(E, m)} ({__import__('porta').paga_diz(E, m, paga)})")
    if tipo_ev == 'rival' and m['tipo'] in ('caça', 'limpar', 'matar'): __import__('nome_lamina').feito(E, [pid] + junto, 'missao', m['onde'], f"cumpriu a missão {estado.de(E, m['onde'])}: {texto_curto(E, m)}")      # (a equipe, nome)
    if fr_n and isinstance(E.get('turno'), dict) and isinstance(E['turno'].get('notas'), list): E['turno']['notas'].append(f"a missão {mid}: {fr_n}")
    if fr_n and diz is not None: diz.append(fr_n)           # (o jogador de guerra) a subida de nível só ia às notas: a tela da entrega calava
    if m.get('frente'):
        try: import frentes; frentes.recua(E, m['frente'], f"a missão {mid} cumprida por {E['gente'][pid]['nome']}")
        except (ModuleNotFoundError, AttributeError): pass
    return paga


def texto_curto(E, m): return texto(E, m).split(',')[0].replace(' (a da loja não serve)', '')      # (a conferência) o aviso é do quadro, não da lembrança


def _sem_tempo(E, m, lid):
    """(o jogador de ofício) a missão que já não dá para cumprir no prazo, indo agora e acertando tudo: a frase, ou ''. A erva do último dia, a dois blocos dali, se tomava, falhava na volta e custava fama"""
    if not m.get('perto'): return ''
    import caca, regiao, math, tabelas_caca as K
    if m.get('leva'):
        q = E['gente'].get(m['de']) or {}; cam = regiao.caminho(E, lid, q['lugar']) if q.get('lugar') in E['lugares'] and q['lugar'] != lid else None
        if not cam: return ''
        pede = sum(E['lugares'][e]['longe'] for e, _ in cam); qual = f"{estado.tantos(pede, 'bloco')} de estrada"
    elif m.get('ermo') in E['lugares']:
        d = caca.longe(E, m['ermo']); k = math.ceil(m['n'] / K.COLETA[M.le_materia(m['alvo'])[0]]['rende']) if m['tipo'] == 'entrega' and M.le_materia(m['alvo'])[0] in K.COLETA else 1
        pede = 2 * d + k; qual = f"{estado.tantos(d, 'bloco')} de ida, {k} lá e {d} de volta"
    else: return ''
    resta = m['prazo'] * M.BLOCOS_DIA - estado.agora(E) - 1
    return '' if pede <= resta else f"não dá mais tempo: o prazo é o fim do Dia {m['prazo']}, e ela pede pelo menos {qual}, saindo agora. Tomar e falhar custa fama. Nada mudou."


def toma(E, pid, mid, mesmo=False):
    p = estado.presente(E, pid, 'tomar missão')
    m = todas(E).get(mid) or sys.exit(f'não há a missão "{mid}" (`missoes.py ver`)')
    if m['estado'] != 'aberta': sys.exit(f'a missão {mid} não está aberta ({m["estado"]})')
    if m['onde'] != p['lugar'] and not __import__('porta').tambem(E, m, p['lugar']): sys.exit(f"a missão {mid} está no quadro {estado.de(E, m['onde'])}: só se toma lá")      # (a equipe, porta) a do mato encostado aqui toma-se aqui
    if not mesmo and (x := _sem_tempo(E, m, p['lugar'])): sys.exit(x + f" Para tomar assim mesmo (quem tem com que encurtar o caminho): `missoes.py toma {mid} mesmo`.")
    estado.aplica(E, 'missao', [['mundo', 'missoes', mid, 'estado', 'poe', 'tomada'], ['mundo', 'missoes', mid, 'quem', 'poe', pid], ['mundo', 'missoes', mid, 'ev0', 'poe', E['relogio']['eventos']]],
                  onde=p['lugar'], quem=[pid], texto=f"{p['nome']} toma a missão {mid}: {texto(E, m)}")
    return f"{p['nome']} tomou a missão {mid}: {texto(E, m)} · paga: {__import__('porta').paga_diz(E, m)} · prazo: Dia {m['prazo']}{__import__('porta').como(E, m)}." + (' ' + __import__('porta').aviso(E, pid, m['alvo'], m) if m.get('briga') or m.get('leva') else '') + (__import__('tramas').tomou(E, pid, mid) if m.get('trama') else '')      # (variedade) (a equipe, porta) a conta da briga, antes de sair


def longe_da_paga(E, m, p):
    """(o Mestre, no achado do jogador da estrada) o bicho e a matéria se entregam no lugar de quem pediu (ou no povoado encostado no mesmo mato): a prata de um lugar não chega sozinha a outro"""
    return m['tipo'] in ('caça', 'entrega') and not m.get('leva') and p['lugar'] != m['onde'] and not (m['tipo'] == 'caça' and __import__('porta').tambem(E, m, p['lugar']))


def entrega(E, pid, mid):
    p = estado.presente(E, pid, 'entregar missão')          # (a equipe, a estrada) como o tomar: de dentro do mato, a dois blocos da vila, a madeira de Prisca se entregava e a prata vinha
    m = todas(E).get(mid) or sys.exit(f'não há a missão "{mid}"')
    if m['estado'] == 'falhou' and m.get('quem') == pid: sys.exit(f"a missão {mid} já não vale: " + (f"o prazo dela era o Dia {m['prazo']}, e ela falhou" if E['relogio']['dia'] > m['prazo'] else 'você a largou'))      # (a equipe, porta) dizia só que ele não a tinha tomada
    if m['estado'] != 'tomada' or m.get('quem') != pid: sys.exit(f'{p["nome"]} não tem a missão {mid} tomada')
    if m.get('trama') and G.vale(E): return __import__('tramas').entrega(E, pid, mid)      # (variedade) a missão que tem história: o fim do papel é um dos fins
    ok, pq = confere(E, mid, pid)
    if not ok: sys.exit(f"a missão {mid} ainda não está cumprida: {pq}")
    if longe_da_paga(E, m, p): sys.exit(f"a missão {mid} se entrega {estado.em(E, m['onde'])}, a {_quem(E, m['de'])}" + (f': vai-se {r}' if (r := __import__('viagem').rota(E, p['lugar'], m['onde'])) else '') + '. Nada mudou.')
    xp = []; fm = __import__('porta').fama_diz(E, m, pid); n0 = E['gente'][pid]['moedas']; paga = cumpre(E, mid, pid, diz=xp)      # (a equipe, porta) a fama dita é a que ele ganha
    if m.get('cl') == 'testemunha': paga = E['gente'][pid]['moedas'] - n0      # o que entrou, com o que o lugar adiantou
    return f"Missão {mid} cumprida ({pq}): {__import__('porta').paga_diz(E, m, paga)}, {fm}." + ''.join(f'\n{x}' for x in xp)


def _custa(E, m):
    """(o jogador de guerra) o que a missão que falha custa a quem a tomou, em palavras: a fama descia e quem pediu guardava, e a tela não dizia"""
    return f"{R.MISSAO_FALHA[0]} de fama".replace('-', '−') + (f", e {E['gente'][m['de']]['nome']} vai lembrar" if m['de'] in E['gente'] else '')


def larga(E, pid, mid):
    import gente
    m = todas(E).get(mid) or sys.exit(f'não há a missão "{mid}"')
    if m['estado'] != 'tomada' or m.get('quem') != pid: sys.exit(f'não é missão tomada por essa pessoa')
    if m.get('cl') == 'parar': __import__('tramas').encerra(E, mid, pid, [], f"{E['gente'][pid]['nome']} para no meio da missão {mid}, como estava combinado"); return f'Missão {mid} largada, como estava combinado: sem falta.'      # (variedade)
    ef = [['mundo', 'missoes', mid, 'estado', 'poe', 'falhou'], ['pessoa', pid, 'fama', 'soma', R.MISSAO_FALHA[0]]] + (gente.lembra(E, m['de'], pid, 'tomou a minha missão e largou', R.MISSAO_FALHA[1]) if m['de'] in E['gente'] else []) + __import__('porta').faltou(E, m, pid)      # (a equipe, porta) quem confiou a coisa também lembra
    estado.aplica(E, 'missao', ef, onde=m['onde'], quem=[pid], texto=f"{E['gente'][pid]['nome']} larga a missão {mid}")
    return f"Missão {mid} largada: {_custa(E, m)}."


def virada(E):
    """a missão aberta que passou do prazo vence; a tomada que passou do prazo falha (quem tomou perde fama; quem pediu lembra)"""
    if not tem(E): return
    import gente
    hoje = E['relogio']['dia']
    for mid, m in list(todas(E).items()):
        if m['prazo'] >= hoje or m['estado'] not in ('aberta', 'tomada'): continue
        if m['estado'] == 'aberta' and m.get('trama') and G.vale(E) and __import__('tramas').vence(E, mid): continue      # (variedade) a coisa acontece sem ninguém
        if m['estado'] == 'aberta': estado.aplica(E, 'missao', [['mundo', 'missoes', mid, 'estado', 'poe', 'venceu']], onde=m['onde'], texto=f"a missão {mid} venceu no quadro, sem ninguém")
        else:
            q = m['quem']; ef = [['mundo', 'missoes', mid, 'estado', 'poe', 'falhou']]
            if q in E['gente'] and E['gente'][q]['estado'] == 'vivo': ef += [['pessoa', q, 'fama', 'soma', R.MISSAO_FALHA[0]]] + (gente.lembra(E, m['de'], q, 'não cumpriu a missão no prazo', R.MISSAO_FALHA[1]) if m['de'] in E['gente'] else []) + __import__('porta').faltou(E, m, q)      # (a equipe, porta)
            estado.aplica(E, 'missao', ef, onde=m['onde'], quem=[q] if q in E['gente'] and E['gente'][q]['estado'] == 'vivo' else [], texto=f"a missão {mid} ({texto_curto(E, m)}) falhou: o prazo passou; {_custa(E, m)}")
    for mid, m in list(todas(E).items()):                   # o quadro guarda pouco do que acabou: o que acabou há mais de 60 dias sai
        if m['estado'] not in ('aberta', 'tomada') and hoje - max(m['prazo'], m['desde']) > 60:
            estado.aplica(E, 'missao', [['mundo', 'missoes', mid, 'poe', None]], texto=f"a missão {mid} sai do quadro")


def gera(E, r):
    """o Dia 1: cada quem que manda põe no quadro o que já o preocupa (a frente perto, a masmorra ao lado), e os caçadores, as bestas"""
    import gente
    n0 = len(todas(E)); _GERANDO[0] = True
    for pid, p in list(E['gente'].items()):
        if p.get('papel') in ('senhor', 'capitão', 'mestre de guilda') and p['estado'] == 'vivo':
            contra_frente(E, pid, p['lugar']); limpar(E, pid, p['lugar'])
        elif p.get('papel') == 'caçador' and p['estado'] == 'vivo':
            gente._q_recompensa(E, pid, p, r)
    _GERANDO[0] = False
    return [f"O quadro de missões do Dia 1: {len(todas(E)) - n0} missões."]


# ---------- a mesa ----------
def mesa(E):
    if not tem(E): return []
    eu = estado.eu(E)
    if not eu or E['gente'][eu]['estado'] != 'vivo': return []
    lid = E['gente'][eu]['lugar']; L = []
    minhas = [(k, m) for k, m in todas(E).items() if m['estado'] == 'tomada' and m.get('quem') == eu]
    quadro = [(k, m) for k, m in abertas(E, lid).items()] + __import__('porta').do_mato(E, lid) if not estado.fora(E, eu) else []      # (a equipe, porta) e as dos matos encostados aqui
    if quadro: L += ['**O quadro de missões daqui** (`missoes.py toma MID`):'] + [f"- {k} · {texto(E, m)} · {__import__('porta').paga_diz(E, m)} · prazo: Dia {m['prazo']} · de {_quem(E, m.get('com') or m['de'])}" + __import__('porta').porque(E, m, lid) + (' · cumprida, segura uma ameaça do mundo' if m.get('frente') else '') for k, m in quadro]
    if minhas: L += ['**As suas missões** (`missoes.py entrega MID`):'] + [f"- {k} · {texto(E, m)} · prazo: Dia {m['prazo']} · {pq}{' · **pronta**' + (f": entrega-se {estado.em(E, m['onde'])}" if longe_da_paga(E, m, E['gente'][eu]) else '') if ok else __import__('porta').como(E, m)}" for k, m in minhas for ok, pq in [confere(E, k, eu)]]      # (a equipe, a estrada) "colheu 4 de 2 · `caca.py coletar`": a que está pronta o diz, e não manda colher mais
    return L


if __name__ == '__main__':
    import signal; hasattr(signal, 'SIGPIPE') and signal.signal(signal.SIGPIPE, signal.SIG_DFL)
    if __import__('unica_gente').comando('missoes'): sys.exit()      # (a etapa 310, a parte 10) a ordem de uma única da gente
    a = sys.argv[1:]; op = dict(x.split('=', 1) for x in a if '=' in x); a = [x for x in a if '=' not in x]
    if not a or a[0] not in ('ver', 'toma', 'entrega', 'larga', 'fim'): print(__doc__); sys.exit()
    a = __import__('sombra').palavras('missoes', a, op)      # (o que sobra) a palavra e a opção que o comando não conhece recusam aqui: tabelas_palavras.py
    E = estado.carrega(); pid = op.get('quem') or estado.eu(E)
    if a[0] == 'ver':
        print('\n'.join(mesa(E)) or 'nada no quadro daqui, e nenhuma missão tomada.')
    elif a[0] == 'fim':      # (variedade)
        if len(a) != 3: sys.exit('use: `missoes.py fim MID LETRA` (`tramas.py ver MID` mostra os fins)')
        G.carrega(); print(__import__('tramas').fim(E, pid, a[1], a[2])); estado.grava(E)
    else:
        mesmo = a[0] == 'toma' and a[2:] == ['mesmo']; a = a[:2] if mesmo else a
        if len(a) != 2: sys.exit(f'use: `missoes.py {a[0]} MID`')
        print({'toma': lambda *x: toma(*x, mesmo=mesmo), 'entrega': entrega, 'larga': larga}[a[0]](E, pid, a[1])); estado.grava(E)
