#!/usr/bin/env python3
"""reinos.py — MOTOR 10, A ETAPA DA VARIEDADE: OS REINOS E A POLÍTICA (área 12; o desenho: projeto/etapa_variedade/areas/12_reinos.md). O módulo principal da área: só ele está em MODULOS.

=== COMO AS QUATRO PARTES SE ENCAIXAM (para quem programa) ===
  reinos.py + tabelas_reinos.py (os registros, as cidades e o que só elas fazem, as casas, a gente de peso, a história, o caderno, os comandos, a entrada)
  reinos_leis.py (as leis, o tom, o cordão, as letras, as moedas, Grundar, Marés) · reinos_mesa.py (os pares, a semana, Belogar, a guerra) · reinos_vida.py (os papéis, as pontes, a cidade que acorda, a matéria própria)
Cada parte faz `import reinos as R` no topo e pendura os pontos dela com `@G.em(...)` no próprio arquivo. reinos.py importa as três no FIM do arquivo (o que falta, cala). Uma parte chama a outra por `R.parte('mesa')` (o módulo ou None),
ou por estas portas daqui, que delegam: R.crime(E, pid, k, viu=()) [leis] · R.coroa(E) [mesa] · R.acorda(E, cid) [vida] · R.estado_par(E, a, b) [mesa] · R.acende(E, a, b, mot) e R.apaga(E, a, b, mot) [mesa: efeitos] · R.prata_total(E) [aqui]
O QUE CADA PARTE PODE TER, e reinos.py chama na ordem leis, vida, mesa (sempre já com o marco):
  virada(E)   ·  mesa(E), voce(E), so_mestre(E), retomar(E) → [linhas]   ·  registra(E)   ·  efeitos_entrada(E) → [(tipo, efeitos, texto, lugar)]
  COMANDOS = {'nome': (fn, 'como se escreve')}, fn(E, pid, a) → texto (a: o que vem depois do nome); recusa: sys.exit. Quem grava e imprime é reinos.py. Os `ver` das partes: ver(E, pid, r) → [linhas] a mais na tela do reino r
  fatores(E, lid, bem) → [números] do preço de um bem (fecho, guerra, MOVES: mesa; lei da vez: leis). SÓ reinos.py pendura `materia.preco`, porque o produto de tudo fica entre 0,6 e 1,8
  chegou(E, pid, lid, r) → [linhas] da chegada (a revista: leis; o papel e a ponte: vida). SÓ reinos.py pendura `viagem.chega` (a cara do lugar, uma lei, a lei da vez; no máximo 3 linhas, mais o que as partes disserem)
PONTOS QUE SÓ reinos.py PENDURA: materia.preco, viagem.chega, capital, noticia.diz (use R.nova(..., longe=, lados=)), fala.conta do `fala` do registro, luta.cenario do S['reino'] e S['dobra'], gente.ver da gente de peso.
OS SINAIS DA ENTRADA (o passo 1 da semana) saem daqui, em reinos.virada, ANTES das partes: a mesa não os faz. `R.saiu_sinal(E)` diz se saiu um hoje (aí os passos 2 a 4 da semana calam: é um evento de reino por semana). O sinal 4
  traz o lance `emprestimo`: aqui se chama `mesa.abre_lance(E, 'emprestimo', 'r_quitania', 'r_hoje', alvo)` → [efeitos], se a mesa o tem.
AS CIDADES QUE VENDEM O QUE SÓ ELAS TÊM: reinos_cidades.py (daqui também). MOEDA: quem cobra em prego ou furada usa `reinos_leis.paga_ef(E, pid, lid, 'prego'|'furada', n)` → [efeitos] ou o porquê (texto); sem ela, vale a conta simples de reinos.paga.
QUEM FAZ O COMANDO: leis: compra troca tom selo no letra prego toque · passa guia (reinos_leis.guia) · barco · mesa: pares lance arma resgata · vida: passa jura terra · aqui: ver servico
"""
import sys
import ganchos as G
import tabelas_reinos as TR

HOJE = 'r_hoje'
IDS = ('r_orvalia', 'r_quitania', 'r_grundar', 'r_mares')      # os de fora; TODOS = estes e Belogar
TODOS = (HOJE,) + IDS


# ---------- ler ----------
def vale(E): return G.vale(E) and bool((E['mundo'].get('fora') or {}))
def fora(E): return (E.get('mundo') or {}).get('fora') or {}
def reg(E, r):
    """o registro inteiro do reino: o que é fixo (tabelas_reinos.FORA) e, por cima, o que muda no save (mundo.fora[r] guarda só nome, cofre, sabido, acordou, coroa...)"""
    if r == HOJE: return TR.BELOGAR
    return dict(TR.FORA[r], **(fora(E).get(r) or {})) if r in TR.FORA else None
def nome(E, r): return (reg(E, r) or {}).get('nome', r)
def nome_em(E, r): n = nome(E, r); return 'nas ' + n[3:] if n[:3] == 'As ' else 'em ' + n
def nome_de(E, r): n = nome(E, r); return 'das ' + n[3:] if n[:3] == 'As ' else 'de ' + n
def nome_a(E, r): n = nome(E, r); return 'às ' + n[3:] if n[:3] == 'As ' else 'a ' + n
def reino_de(E, lid):
    """o reino de um LUGAR (r_hoje, se não diz outro). Estrada: o da ponta de fora, se as duas são do mesmo; senão, Belogar (a lei começa na ponte). Ermo e masmorra: o do vizinho de povo"""
    l = E['lugares'].get(lid) or {}
    if not l and lid in TR.CID: return TR.CID[lid]['reino']      # a cidade de fora que ainda não acordou já é do reino dela
    if l.get('reino'): return l['reino'] if l['reino'] in TODOS else HOJE
    if l.get('tipo') == 'estrada': a, b = [reino_de(E, x) for x in l['ponta']]; return a if a == b else HOJE
    if l.get('tipo') == 'sala': return reino_de(E, l.get('masmorra'))
    return next((E['lugares'][v].get('reino') for v in l.get('vizinhos') or [] if (E['lugares'].get(v) or {}).get('reino') in IDS), HOJE)
def de(E, pid): import estado; return reino_de(E, estado.onde(E, pid))      # em que reino a pessoa está agora
def gent(r): return (TR.FORA.get(r) or TR.BELOGAR)['gent']
def povoados(E, r): return [k for k, l in E['lugares'].items() if l.get('reino') == r and l.get('pop') and l.get('tipo') in ('capital', 'cidade', 'vila', 'aldeia', 'posto')]      # os acordados (r_hoje: todos)
def borda(r): return TR.FORA[r]['borda']                    # a vila de Belogar que faz fronteira com ele
def ponte(r): return TR.PONTE_DE[r]                         # o id da ponte (pode ainda não existir: `ponte(r) in E['lugares']`)
def perto(E, r): p = ponte(r); return p if (E['lugares'].get(p) or {}).get('pop') else borda(r)      # "a ponte" de um lance: fechada ou dormindo, a vila da borda faz o papel dela
def cidade(cid): return TR.CID.get(cid)                     # o dict da cidade (tabelas_reinos.CIDADES), com `reino` e `id`; None se não é de fora
def rid(txt):
    """'grundar', 'a serra', 'Orvália', 'r_mares' → o id do reino, ou None"""
    t = str(txt or '').strip().lower(); t = t.split(' ', 1)[1] if t[:2] in ('a ', 'o ') or t[:3] in ('as ', 'os ') else t
    if t in TODOS: return t
    return next((r for r in TODOS if t in (r[2:], (TR.FORA.get(r) or TR.BELOGAR)['nome'].lower())), None) or next((r for k, r in TR.APELIDO.items() if t == k), None) or ('r_mares' if t in ('sete marés', 'marés', 'mares') else None)


# ---------- o que já se ouviu ----------
def falado(E, r): return r == HOJE or bool((fora(E).get(r) or {}).get('sabido'))      # o reino já tem voz no mundo (o sinal dele saiu, ou a ponte abriu): só assim a semana mexe nele
def pagina(r, assunto=None): return f'reino/{r}' + (f'@{assunto}' if assunto else '')      # assunto: lei_K, moeda, cid_CID, ponte, tom, nos, letra, prego, toque, porta, furada, vez, feira, sino, selos
def sabe(E, pid, r, assunto=None):
    import caderno; return caderno.sabe(E['gente'].get(pid), pagina(r, assunto))
def aprende(E, pid, r, assunto=None, texto=None):
    """os efeitos que escrevem a página do reino (nada, se já está escrita). O texto, se não vier: o de tabelas_reinos.PAGINA"""
    import caderno; k = pagina(r, assunto)
    if sabe(E, pid, r, assunto): return []
    ef = [] if assunto is None or sabe(E, pid, r) or r == HOJE else aprende(E, pid, r)      # quem aprende uma coisa do reino já ouviu falar dele
    if r in IDS and 'ouviu' not in (fora(E).get(r) or {}).get('sabido', []) and not ef and fora(E).get(r): ef.append(['mundo', 'fora', r, 'sabido', 'junta', 'ouviu'])
    return ef + caderno.aprende(E, pid, k, texto or TR.pagina_txt(r, assunto))
def ouvido(E, pid, r): return r == HOJE or sabe(E, pid, r)  # ELE já ouviu falar do reino? (senão, a tela não diz o nome)


# ---------- a prata ----------
def cofre(E, r): return (fora(E).get(r) or {}).get('cofre') or 0
def cofre_ef(r, n): return ['mundo', 'fora', r, 'cofre', 'soma', n]      # a outra ponta (o caixa do lugar, a bolsa) vai no MESMO evento: a soma não muda
def prata_total(E):
    """a conta que tem de fechar: a prata do mundo e a dos quatro cofres"""
    import mercado; return mercado.prata_do_mundo(E) + sum(cofre(E, r) for r in fora(E))


# ---------- a notícia, com a versão torta e a de cada lado ----------
def nova(E, onde, texto, peso=1, tags=(), ja=(), longe=None, lados=None, abre=None, **k):
    """noticias.nova com a etiqueta 'fora'. longe: o texto a mais de 4 saltos · lados: {RID: o texto que se conta naquele reino} · abre: (RID, assunto ou None), a página do caderno que se escreve quando a notícia chega
    onde o personagem está"""
    import noticias; ef = noticias.nova(E, onde, texto, peso, tuple(tags) + ('fora',), ja=ja, **k)
    v = {**({'longe': longe} if longe else {}), **(lados or {}), **({'abre': list(abre)} if abre else {})}
    if ef and v: ef.append(['mundo', 'oculto', f'reinos/versao.{ef[1][2]}', 'poe', v])
    return ef


# ---------- as portas para as outras três partes ----------
def parte(n): return sys.modules.get('reinos_' + n)          # 'leis', 'mesa', 'vida': o módulo, ou None
def _manda(n, f, senao):
    def g(*a, **k): x = getattr(parte(n), f, None); return x(*a, **k) if x else senao() if callable(senao) else senao
    g.__name__ = f; return g


crime = _manda('leis', 'crime', list)                       # crime(E, pid, k, viu=()) → linhas: confere o reino do lugar, avisa ou pune, e grava
coroa = _manda('mesa', 'coroa', lambda: ('una', []))        # ('una', [casa]) ou ('partida', [casa_a, casa_b])
estado_par = _manda('mesa', 'estado_par', 'frio')           # 'aliados', 'trato', 'frio', 'fecho' ou 'guerra', entre dois ids
acende = _manda('mesa', 'acende', list)                     # acende(E, a, b, motivo) → efeitos
apaga = _manda('mesa', 'apaga', list)                       # apaga(E, a, b, motivo) → efeitos
acorda = _manda('vida', 'acorda', None)                     # acorda(E, cid) → linhas: a cidade nasce por `gera`, com tabelas_reinos.nasce(cid)


def paga(E, pid, lid, moeda, n):
    """(efeitos, como se diz) de pagar n `prego` ou `furada` ao lugar, ou sys.exit com o porquê. A furada que falta e o prego de quem não os bate pagam-se em prata, 10 cada furada e 3 cada prego"""
    f = getattr(parte('leis'), 'paga_ef', None); p = E['gente'][pid]
    x = f(E, pid, lid, moeda, n) if f else None
    if isinstance(x, (list, tuple)) and x: return list(x), f'{n} {moeda}' + ('s' if n > 1 else '')
    if not f and moeda == 'furada' and (p.get('marca') or {}).get('furadas', 0) >= n: return [['pessoa', pid, 'marca.furadas', 'poe', p['marca']['furadas'] - n], ['estoque', lid, 'sal', 'soma', 3 * n]], f'{n} furadas'
    c = n * dict(prego=3, furada=10)[moeda]
    if p['moedas'] < c: sys.exit(f"custa {n} {moeda}{'s' if n > 1 else ''}" + (f' ({x})' if isinstance(x, str) else '') + f", ou {c} de prata, e {p['nome']} tem {p['moedas']}. Nada mudou.")
    return [['pessoa', pid, 'moedas', 'soma', -c], ['estoque', lid, 'prata', 'soma', c]], f'{c} de prata, no lugar de {n} {moeda}' + ('s' if n > 1 else '')


# ---------- os sete sinais (§21) ----------
SEMANA = 4                                                  # a virada da semana: dia % 7 == 4
ESPERA_MAX = 5                                              # quantas semanas um dos quatro primeiros espera a vez grande; na seguinte sai como notícia comum, sem ocupar a fila (a prova: os quatro em até 26)


def _oc(E, k, d=None): return (E['mundo'].get('oculto') or {}).get(k, d)
def saiu_sinal(E): return (_oc(E, 'reinos/saiu') or {}).get('dia') == E['relogio']['dia']
def _eu(E):
    import estado; k = estado.eu(E); return k if k and E['gente'][k]['estado'] == 'vivo' else None
def _faminto(E):
    """o povoado de Belogar com menos comida por pessoa"""
    L = [(((E['lugares'][k].get('estoque') or {}).get('comida') or 0) / max(1, E['lugares'][k]['pop']), k) for k in povoados(E, HOJE) + [k for k, l in E['lugares'].items() if not l.get('reino') and l.get('pop') and l.get('tipo') in ('capital', 'cidade', 'vila', 'aldeia', 'posto')]]
    return min(L)[1] if L else None


def sinal(E):
    """o próximo sinal da entrada: dict(n, onde, texto, longe, abre, lance), ou None se já saíram todos. O lugar que o save não tem vira a borda do reino, e a pessoa que não está lá, a figura sem nome"""
    n = _oc(E, 'reinos/sinal') or 0; s = TR.SINAIS.get(n)
    if not s: return None
    r = s['abre'][0]; eu = _eu(E); o = {'fome': _faminto(E), 'ele': E['gente'][eu]['lugar'] if eu else None}.get(s['onde'], s['onde'])
    if o not in E['lugares'] or not E['lugares'][o].get('pop'): o = borda(r) if borda(r) in E['lugares'] else _faminto(E)
    q = E['gente'].get(s.get('pessoa')) or {}; t = s['texto'].replace('{%s}' % s.get('pessoa'), q['nome'] if q.get('estado') == 'vivo' and q.get('lugar') == o else s.get('senao', 'alguém'))
    return dict(n=n, onde=o, texto=t[0].upper() + t[1:], longe=s.get('longe'), abre=s['abre'], lance=s.get('lance'), r=r)


def _semana(E):
    """o sinal da semana: na vez da fila, ou por fora dela depois de ESPERA_MAX semanas; sem vez, fica na espera"""
    import estado, fila
    s = sinal(E); d = E['relogio']['dia']
    if not s or d % 7 != SEMANA or not s['onde']: return
    n = s['n']; w = (_oc(E, 'reinos/saiu') or {}); ult = w.get('dia') or _oc(E, 'entrada/reinos') or _oc(E, G.MARCO) or d; miuda = n > TR.GRANDES
    vez = fila.vez(E, 'reinos', miuda); fora_da_fila = not vez and d - ult > 7 * ESPERA_MAX
    if not vez and not fora_da_fila:
        ef = fila.espera_ef(E, 'reinos', miuda)
        if ef: estado.aplica(E, 'reino', ef, texto='(segredo do Mestre) o que vem de fora espera a vez')
        return
    ef = [['mundo', 'oculto', 'reinos/sinal', 'poe', n + 1], ['mundo', 'oculto', 'reinos/saiu', 'poe', dict(dia=d, n=n, fila=vez)]] + (fila.marca_ef(E, 'reinos', f'sinal/{n}', miuda) if vez else [])
    if 'sinal' not in (reg(E, s['r']).get('sabido') or []): ef.append(['mundo', 'fora', s['r'], 'sabido', 'junta', 'sinal'])
    if n == 4: ef.append(['mundo', 'oculto', 'reinos/sinal4', 'poe', d])      # o dia de que outras áreas contam
    f = getattr(parte('mesa'), 'abre_lance', None)
    if s['lance'] and f: ef += f(E, s['lance'], s['r'], HOJE, s['onde']) or []
    ef += nova(E, s['onde'], s['texto'], 2, ('sinal',), ja=ef, longe=s['longe'], abre=s['abre'])
    estado.aplica(E, 'reino', ef, onde=s['onde'], texto='notícia: ' + s['texto'])


def _paginas(E):
    """a notícia chegou aonde ele está: a página do reino se escreve. A versão da notícia que já morreu some"""
    import estado
    V = _oc(E, 'reinos/versao') or {}; N = E['mundo'].get('noticias') or {}; eu = _eu(E); ef = []; L = []
    mortas = [k for k in V if not N.get(k)]
    ef += [['mundo', 'oculto', f'reinos/versao.{k}', 'poe', None] for k in mortas]
    if eu and not estado.fora(E, eu):
        for k, v in V.items():
            if k in mortas or not v or not v.get('abre') or E['gente'][eu]['lugar'] not in N[k].get('chegou', {}): continue
            r, a = v['abre']; novo = [x for x in aprende(E, eu, r, a) if x not in ef]
            ef += novo; L += [nome_de(E, r)] if novo else []
    if ef: estado.aplica(E, 'reino', ef, onde=E['gente'][eu]['lugar'] if L else None, quem=[eu] if L else [], texto=f"{E['gente'][eu]['nome']} ouve falar {' e '.join(dict.fromkeys(L))}" if L else '(segredo do Mestre) as conversas velhas de fora se apagam')


def livre(E, pid, iid):
    """a peça pode sair da mão dele? Empenhada, ou no meio de um pedido aberto: não (sys.exit). Todo ato da área que entrega, funde ou dá uma peça passa por aqui; a venda e o presente, pelo mesmo ponto (venda.recusa)"""
    if (x := __import__('forja_alta').ocupada_nao(E, iid)): sys.exit(x)      # a peça numa obra, ou na bancada de outro
    if (x := G.primeiro('venda.recusa', E, pid, iid, 'r_quitania')): sys.exit(f"{E['itens']['itens'][iid]['nome']} {x}. Nada mudou.")


def furto_diz(E, lid): f = getattr(parte('leis'), 'furto_diz', None); return f(E, lid) if f and vale(E) else None      # (sombra.py) o preço de ser pego fora de Belogar
def furto(E, pid): f = getattr(parte('leis'), 'furto', None); return f(E, pid) if f and vale(E) else None               # (sombra.py) quem foi pego responde à lei de lá


def disse(E, k=None): x = _oc(E, 'reinos/disse') or {}; return x.get(k) if k else x      # o que ele respondeu na caixa e ainda não se cumpriu: a opção só escreve a resposta, e a virada a cumpre com o mundo como ele está
def disse_ef(k, v=None): return ['mundo', 'oculto', f'reinos/disse.{k}', 'poe', v]


def _bate(E):
    """BATE_PORTA dias depois do último sinal, se ele nunca foi a reino de fora: alguém bate à porta, uma vez"""
    import estado, fila, caixa
    w = _oc(E, 'reinos/saiu') or {}; d = E['relogio']['dia']; eu = _eu(E)
    if not eu or sinal(E) or not w.get('dia') or d - w['dia'] < TR.BATE_PORTA or _oc(E, 'reinos/bateu') or estado.fora(E, eu) or not fila.vez(E, 'reinos'): return
    m = E['gente'][eu].get('marca') or {}
    if any(ponte(r) in (m.get('conheceu') or []) for r in IDS): return
    import tabelas_magia as TM
    cura = any((TM.FEITICOS.get(k) or {}).get('tipo') == 'cura' for k in E['gente'][eu].get('feiticos') or []); r, quem = ('r_orvalia', 'um Ouvidor de Orvália') if cura else ('r_quitania', 'Gualter, cobrador de Quitânia')
    ops = dict(a='ouve: ' + ('ele ensina a prova do tom, e dá uma guia de 90 dias sem dízimo' if cura else 'ele explica o cordão, e deixa pago o que a ponte cobraria de caução por 90 dias'), b='fecha a porta')
    caixa.nova(E, quem, 'um dedo de conversa, sem pressa', d + 7, ops, dict(a=[disse_ef('bate', [r, 'lei_dizimo' if cura else 'caucao', d + 90])] + aprende(E, eu, r, 'tom' if cura else 'nos') + [x for x in aprende(E, eu, r, 'ponte') if x[0] == 'pessoa' and x[2].endswith('@ponte')], b=[]), 'b', motivo='veio de longe, e só vem uma vez',
               mais=[['mundo', 'oculto', 'reinos/bateu', 'poe', d]] + fila.marca_ef(E, 'reinos', 'bate'))


# ---------- a tela ----------
def _partes(): return [m for m in map(parte, ('leis', 'vida', 'mesa', 'cidades', 'materia')) if m]
def _junta(E, f): return [x for m in _partes() if hasattr(m, f) for x in (getattr(m, f)(E) or [])]


def _bateu(E):
    """quem bateu à porta foi ouvido: a guia que ele deixou entra ao lado das que já houver"""
    import estado
    x, eu = disse(E, 'bate'), _eu(E)
    if not x or not eu: return
    r, k, ate = x; g = dict((E['gente'][eu].get('marca') or {}).get('guias') or {}); g[r] = dict(g.get(r) or {}, **{k: max(ate, (g.get(r) or {}).get(k) or 0)})
    estado.aplica(E, 'reino', [['pessoa', eu, 'marca.guias', 'poe', g], disse_ef('bate')], onde=E['gente'][eu]['lugar'], quem=[eu], texto=f"{E['gente'][eu]['nome']} guarda a guia que lhe deixaram à porta")


def virada(E):
    if not vale(E): return
    _semana(E); _paginas(E); _bateu(E); _bate(E)
    for m in _partes():
        if hasattr(m, 'virada'): m.virada(E)


MESA_MAX = 200
def mesa(E):
    if not vale(E): return []
    L = _mesa_toda(E); out = []; b_diz = lambda k: ' (+%d: `reinos.py ver`)' % k; b = lambda k: len(b_diz(k).encode()) if k else 0
    for x in L:                                             # o teto da área: a linha que não cabe fica para o `reinos.py ver`, e a mesa diz quantas ficaram
        if sum(len(y.encode()) + 1 for y in out + [x]) + b(len(L) - len(out) - 1) <= MESA_MAX: out.append(x)
    if L and not out:                                       # nem a primeira linha coube: corta-se por partes, e o que sai entra na conta
        P = L[0].rstrip('.').split('. '); k = len(L) - 1; n = next((n for n in range(len(P) - 1, 0, -1) if len('. '.join(P[:n]).encode()) + 2 + b(k + len(P) - n) <= MESA_MAX), 0)
        return [('. '.join(P[:n]) + '.' if n else 'Prazos de fora') + b_diz(k + len(P) - n)]
    if out and len(out) < len(L): out[-1] += b_diz(len(L) - len(out))
    return out
def _mesa_toda(E):
    """as linhas da mesa, a que prende primeiro (detido, escolha, dever: a parte da vida); depois, a ordem das partes"""
    v = parte('vida'); P = v.mesa(E) if v else []; return P + [x for x in _junta(E, 'mesa') if x not in P]
def voce(E): return _junta(E, 'voce') if vale(E) else []
def retomar(E): return _junta(E, 'retomar') if vale(E) else []
def so_mestre(E):
    if not vale(E): return []
    s = sinal(E); L = [f"Reinos: o próximo sinal de fora é o {s['n']} de {len(TR.SINAIS)} ({nome(E, s['r'])}), em {E['lugares'][s['onde']]['nome']}: {s['texto']}"] if s and s['onde'] else []
    return L + _junta(E, 'so_mestre')
def registra(E):
    for m in _partes():
        if hasattr(m, 'registra'): m.registra(E)


def pena(g): return TR.PENA[max(1, min(3, int(g or 1)))]      # a pena de quem é procurado, em palavra: aviso, cartaz, prêmio
def pena_desce(g): return TR.PENA_DESCE[max(1, min(3, int(g or 1)))]
def _cap(t): return t[0].upper() + t[1:] if t else t
def chave_bem(n):
    """o bem como a carga e a loja o guardam: a matéria de nome próprio leva a categoria junto ('linho-de-jura:2'), como na área 1; sem a tabela dela, o nome como veio"""
    try: import tabelas_materiais as TM
    except ModuleNotFoundError as e:
        if e.name != 'tabelas_materiais': raise
        return n
    x = TM.MATERIAL.get(n); return f"{n}:{x['cat']}" if x and ':' not in n else n
def _bem(b): import estado; return estado.nome_bem(b) if estado.bem_conhecido(b) else b      # 'erva:1' diz-se 'erva Incomum'; a família ('metal', 'poções') já é palavra


def ver(E, pid, r=None):
    """a tela dos reinos: sem a página, "?" e o sinal; com ela, o que ELE já descobriu"""
    if r is None:
        L = ['As terras de fora:' if any(ouvido(E, pid, x) for x in IDS) else 'As terras de fora: ? (ninguém daqui fala delas)']
        for x in IDS:
            if ouvido(E, pid, x): L.append(f"- {nome(E, x)}, " + (reg(E, x)['cara'] if reg(E, x)['lado'] in reg(E, x)['cara'].split(',')[0] else f"a {reg(E, x)['lado']}: {reg(E, x)['cara']}") if x != 'r_grundar' else f"- {nome(E, x)}, ao norte: debaixo da serra, os anões")
        M = _mesa_toda(E) if vale(E) and pid == _eu(E) else []      # o que não coube na mesa lê-se aqui, inteiro
        return '\n'.join(L + [f"- Belogar: {TR.BELOGAR['cara']}"] + (['O que corre, para ele:'] + ['- ' + x for x in M] if M else []) + ["`reinos.py ver NOME` abre um."])
    F = reg(E, r)
    if not ouvido(E, pid, r): return '? (esse nome ele ainda não ouviu)'
    sb = lambda a: sabe(E, pid, r, a); q = lambda a, t: t if sb(a) else '?'
    if r == HOJE:
        L = [f"{F['nome']}: {F['cara']}", f"- Costume: {F['costume']}", f"- Falta: {F['falta']}. Permite: {F['permite']}"]
        for c, x in F['cidades'].items():
            if c in E['lugares']: L.append(f"- {E['lugares'][c]['nome']}: {x['orgulho']}; {x['problema']}")
    else:
        foi = (E['gente'][pid].get('marca') or {}).get('conheceu') or []; pisou = ponte(r) in foi or any((TR.CID.get(c) or {}).get('reino') == r for c in foi)
        t = TR.pagina_txt(r); L = [t if t.startswith(F['nome']) else f"{F['nome']}: {t}", f"- Fica a {F['lado']}: quem vai, vai por {E['lugares'][borda(r)]['nome'] if borda(r) in E['lugares'] else 'um caminho de que ninguém lembra'}" if ouvido(E, pid, r) else '', f"- A moeda: {q('moeda', TR.pagina_txt(r, 'moeda'))}"]
        if pisou:
            L += [f"- Quem manda: {F['coroa']}. {_cap(F['governo'])}", f"- Orgulho: {F['orgulho']}. Vergonha: {F['vergonha']}", f"- Crença: {F['crenca']}", f"- Costume: {F['costume']}", f"- Festa: {F['festa']['nome']}, {F['festa']['quando']}: {F['festa']['regra']}", f"- Compram caro: {', '.join(map(_bem, F['compra']))}. Vendem barato: {', '.join(map(_bem, F['vende']))}",
                  '- A história que contam: ' + ' '.join(TR.HISTORIA[r][:3])]
        else: L.append('- Quem manda, o que creem, o que compram: ? (só indo, ou por quem veio de lá)')
        cs = [c for c in TR.CIDADES if TR.CID[c]['reino'] == r]; sei = [c for c in cs if sb('cid_' + c)]
        L += [f"- {TR.pagina_txt(r, 'cid_' + c)}" for c in sei] + ([f"- Outras cidades: {len(cs) - len(sei)} que ele não viu"] if pisou and len(sei) < len(cs) else [])
    pre = f"marca.caderno"; liv = ((E['gente'][pid].get('marca') or {}).get('caderno') or {})
    L += [f"- {v['t']}" for k, v in liv.items() if v and k.startswith(f'reino/{r}@') and not k.split('@')[1].startswith('cid_') and k.split('@')[1] != 'moeda']
    for m in _partes():
        if hasattr(m, 'ver'): L += m.ver(E, pid, r) or []
    return '\n'.join(x for x in L if x)


# ---------- os pontos ----------
def _do_reino(x, bem):
    """o fator do bem num dict de compra ou vende: o nome inteiro, o nome sem a categoria, ou a família das poções"""
    if bem in x: return x[bem]
    b = bem.split(':')[0]
    if b in x: return x[b]
    if 'poções' in x:
        import tabelas_mundo as M
        if b in M.POCOES or b.startswith('poção'): return x['poções']
    return 1.0


FATOR = (0.6, 1.8); PRATA_MAIS = 1.10                       # Orvália e Grundar põem 10% em quem paga em prata (a moeda da terra sai sem eles: reinos_leis, `compra`)
def fator_de(E, lid, bem):                                      # (variedade) o miolo do preço do reino: a área 16 (oficina) põe o vento sobre ele, sem somar os dois
    r = (E['lugares'].get(lid) or {}).get('reino'); f = 1.0
    if r in IDS:
        F = TR.FORA[r]; f = _do_reino(F['compra'], bem) * _do_reino(F['vende'], bem) * (PRATA_MAIS if r in ('r_orvalia', 'r_grundar') else 1.0)
    for m in _partes():
        if hasattr(m, 'fatores'):
            for x in m.fatores(E, lid, bem) or (): f *= x
    return min(FATOR[1], max(FATOR[0], f)) if f != 1.0 else 1.0


@G.em('materia.preco')
def _preco(preco, E, lid, bem):
    if not vale(E): return None
    f = fator_de(E, lid, bem)                                   # (variedade)
    return preco * f if f != 1.0 else None


@G.em('viagem.chega')
def _chega(E, pid):
    """a cara do lugar (na primeira vez, inteira), e uma coisa que ali se faz; a cidade entra no caderno"""
    import estado
    if not vale(E): return None
    lid = E['gente'][pid]['lugar']; r = reino_de(E, lid); c = cidade(lid); L = []; ef = []
    if r in IDS:
        nova_ = c and not sabe(E, pid, r, 'cid_' + lid)
        if c: L.append(f"{c['nome']} cheira a {c['cheiro']}. " + (f"Orgulho da casa: {c['orgulho']}. {_cap(c['problema'])}." if nova_ else f"{_cap(c['problema'])}."))
        if not ouvido(E, pid, r) or nova_ and len(L) < 3 or not c: L.append(TR.CHEGA[r])
        s = _servico(lid)
        if c and s: L.append(f"SÓ AQUI: {c['so_aqui']} (`reinos.py servico`).")
        ef = aprende(E, pid, r, 'cid_' + lid) if c else aprende(E, pid, r)
        if ef: estado.aplica(E, 'reino', ef, onde=lid, quem=[pid], texto=f"{E['gente'][pid]['nome']} vê com os próprios olhos: {(c or E['lugares'][lid])['nome']}")
    for m in _partes():
        if hasattr(m, 'chegou'): L += m.chegou(E, pid, lid, r) or []
    return L


@G.em('capital')
def _capital(lid, E):
    if not vale(E) or lid is None or E['lugares'].get(lid, {}).get('reino') not in IDS: return None
    return next((k for k, l in E['lugares'].items() if l.get('tipo') == 'capital' and l.get('reino') in (None, HOJE)), None)


@G.em('mapa.lugares')
def _de_ca(L, E):
    """só o que é de Belogar: sem os lugares de fora e sem a estrada que toca um deles (o mapa e os livros de Belogar seguem os mesmos)"""
    if not vale(E): return None
    fora_ = {k for k, l in L.items() if isinstance(l, dict) and l.get('reino') in IDS}
    return {k: l for k, l in L.items() if k not in fora_ and not (isinstance(l, dict) and (set(l.get('ponta') or []) | set(l.get('vizinhos') or [])) & fora_)} if fora_ else None


def _ouvi(E, pid, r):
    """os textos do caderno dele sobre um reino, o do nome primeiro"""
    c = (E['gente'][pid].get('marca') or {}).get('caderno') or {}; k = pagina(r)
    return [str(v['t']) for x, v in sorted(c.items()) if v and v.get('t') and (x == k or x.startswith(k + '@'))]


@G.em('historia.secao')
def _livro(E):
    """As terras de fora, no livro que o jogador abre: só o nome e o que ELE já ouviu"""
    if not vale(E): return []
    eu = _eu(E); L = [r for r in IDS if eu and sabe(E, eu, r)]
    if not L: return []
    out = ['## As terras de fora: o que já se ouviu', '']
    for r in L: out += [f"- **{nome(E, r)}** ({TR.FORA[r]['lado']}). " + ' '.join(x.rstrip('.') + '.' for x in _ouvi(E, eu, r))]
    return out + ['']


@G.em('noticia.fica')
def _nao_atravessa(E, n, de_, para):
    """a conversa de vila (peso 1) não atravessa a fronteira; a notícia grande e a que fala das terras de fora, sim"""
    if not vale(E) or n.get('peso', 1) >= 2 or 'fora' in (n.get('tags') or ()): return None
    L = E['lugares']; a, b = [(L.get(x) or {}).get('reino') for x in (de_, para)]
    return True if (a in IDS or b in IDS) and a != b else None


@G.em('noticia.diz')
def _diz(E, n, saltos):
    if not vale(E): return None
    v = (_oc(E, 'reinos/versao') or {}).get(n.get('_nid'))
    if not v: return None
    r = reino_de(E, n['_lid']) if n.get('_lid') else HOJE
    if v.get(r): return v[r]
    import tabelas_regiao as TG
    return f"dizem que {v['longe']}" if v.get('longe') and saltos >= TG.BOATO_SALTO else None


def _quem_e(p):
    """as palavras do registro que servem a esta pessoa"""
    L = [p.get('povo') or 'humano']
    if p.get('feiticos'): L.append('mago')
    if ((p.get('maestria') or {}).get('forja') or 0) >= 2: L.append('ferreiro')
    if p.get('papel') in ('nobre', 'senhor') or (p.get('marca') or {}).get('senhorio') and not (p.get('marca') or {}).get('anel'): L.append('nobre')
    return L


@G.em('fala.conta', ordem=40)
def _fala(E, pid, ouvinte, degrau, jeito):
    """como a gente do reino recebe quem pede: das palavras do registro que servem, vale só a que mais pesa; o cidadão, +1"""
    if not ouvinte or not vale(E): return []
    r = de(E, ouvinte)
    if r not in IDS: return []
    F = TR.FORA[r]['fala']; m = E['gente'][pid].get('marca') or {}; cid_ = (m.get('cidadania') or {}).get(r)
    L = [(F[k], k) for k in _quem_e(E['gente'][pid]) if k in F] + ([(F['estrangeiro'], 'estrangeiro')] if 'estrangeiro' in F and not cid_ and (E['gente'][pid].get('marca') or {}).get('de_reino') != r else [])
    v, k = max(L, key=lambda x: (abs(x[0]), x[0])) if L else (0, '')
    return ([(v, f"{k} {nome_em(E, r)}")] if v else []) + ([(1, f"cidadão {nome_de(E, r)}")] if cid_ else [])


@G.em('luta.cenario')
def _cenario(E, S, C):
    if not vale(E): return
    lid = C.get('onde') if C.get('onde') in E['lugares'] else next((estado_onde(E, x['id']) for x in (C.get('A') or []) + (C.get('B') or []) if isinstance(x, dict) and x.get('id') in E['gente']), None)
    if not lid: return
    r = reino_de(E, lid)
    if r in IDS: S['reino'] = r
    if lid == 'vau_do_eco' or (_oc(E, 'fora/r_orvalia/dobra') or {}).get(lid): S['dobra'] = True
def estado_onde(E, pid): import estado; return estado.onde(E, pid)


@G.em('gente.ver')
def _gente(E, pid):
    g = TR.GENTE.get(pid)
    if not g or not vale(E): return []
    import tabelas_segredo as TS
    r = TR.CID[g['onde']]['reino']; s = TS.REINOS; o = s['OCULTO'].get(f'fora/{r}/{pid}') or {}; t = s['PESSOA'].get(pid) or o.get('segredo')
    return [f"{g['quem']}. Quer {g['quer']}; teme {g['teme']}; deve {g['deve']}; nunca {g['nunca']}. Fala: {g['fala']}"] + ([f"O QUE ESCONDE: {t}"] if t else [])


# ---------- a entrada (§21) ----------
def efeitos_entrada(E):
    """os quatro registros, os segredos deles e o primeiro sinal. Nenhum povoado, nenhuma pessoa, nenhuma prata em Belogar"""
    import copy, tabelas_segredo as TS
    if fora(E): return []
    S = TS.REINOS; ef = [['mundo', 'fora', r, 'poe', dict(nome=TR.FORA[r]['nome'], cofre=TR.COFRE, sabido=[], acordou=None)] for r in IDS]; oc = {k: copy.deepcopy(v) for k, v in S['OCULTO'].items()}
    for c, v in S['SEGREDO'].items(): oc[f"fora/{TR.CID[c]['reino']}/{c}"] = dict(pistas=0)
    oc.update({'fora/r_orvalia/torres': dict(S['TORRES']), 'fora/r_quitania/selo': dict(S['SELO']), 'reinos/clausula': {k: v for k, v in S['CLAUSULA'].items() if k != 'noticia'}, 'reinos/sinal': 1})
    oc = {k: v for k, v in oc.items() if not k.startswith(('fora/r_grundar/', 'fora/r_mares/')) or k.split('/')[2] in ('dolga', 'quinado')}      # o que é fixo lê-se da tabela; no save, só o que muda e quem ainda vai nascer
    out = [('reino', ef + [['mundo', 'oculto', k, 'poe', v] for k, v in oc.items()], '(segredo do Mestre) há terras além das quatro fronteiras', None)]
    for m in _partes():
        if hasattr(m, 'efeitos_entrada'): out += m.efeitos_entrada(E) or []
    tem = {x[2] for _, es, _, _ in out for x in es if x[:2] == ['mundo', 'oculto']}
    if 'reinos/lances' not in tem: out[0][1].append(['mundo', 'oculto', 'reinos/lances', 'poe', []])
    return out


# ---------- os comandos (§18) ----------
def _servico(lid): m = parte('cidades'); return bool(m and m.pronto(lid))


def comandos():
    """{nome: (função, como se escreve)}: os daqui e os das partes (a primeira que o tem, vale)"""
    C = {}
    for m in _partes():
        for k, v in (getattr(m, 'COMANDOS', None) or {}).items(): C.setdefault(k, v)
    return C


def _uso():
    C = comandos(); return 'os comandos: ' + ' · '.join(['ver [REINO]', 'servico'] + [v[1] for k, v in C.items() if k not in TR.COMANDO_DE and k != 'compra' and k != 'troca'] + ['e o que cada terra ensina a quem a conhece'])


def _nao_ouviu(E, pid, c, a):
    """o crivo único dos comandos: o que é de um reino que ELE nunca ouviu (nem está pisando) responde "?", e não faz nada. O prego pede mais: a página dele"""
    r = {'claro': 'r_orvalia', 'papel': 'r_quitania', 'furada': 'r_mares', 'prego': 'r_grundar'}.get(next((x for x in (y.partition('=')[2] if y.startswith('com=') else y for y in a) if x in ('claro', 'papel', 'furada', 'prego')), '')) if c in ('compra', 'troca') else TR.COMANDO_DE.get(c)
    if c in ('compra', 'troca') and not r and not any(ouvido(E, pid, x) for x in IDS): return True
    if not r or de(E, pid) == r: return False
    m = E['gente'][pid].get('marca') or {}
    return not (sabe(E, pid, r, 'prego') or m.get('pregos')) if c == 'prego' else not ouvido(E, pid, r)


def comando(E, pid, a):
    """a linha de comando, sem ler nem gravar arquivo: (o texto, se mexeu no mundo)"""
    if not vale(E): sys.exit('este mundo ainda não tem as terras de fora')
    C = comandos(); c = a[0] if a else 'ver'; resto = list(a[1:])
    if c == 'ver':
        r = rid(' '.join(resto)) if resto else None
        if resto and not r or r and not ouvido(E, pid, r): sys.exit(f'"{" ".join(resto)}"? Esse nome ele ainda não ouviu.')      # o que não existe e o que ele não conhece dizem o mesmo
        return ver(E, pid, r), False
    if c in C and _nao_ouviu(E, pid, c, resto): return '? (disso ele ainda não ouviu falar)', False
    if c not in C and c != 'servico': sys.exit(f'não entendi "{c}": {_uso()}. Nada mudou.')
    if E['gente'][pid]['estado'] != 'vivo': sys.exit(f"{E['gente'][pid]['nome']} não pode mais nada")
    if (pq := G.primeiro('ato.tranca', E)): sys.exit(pq)
    if c == 'servico':
        m = parte('cidades'); return (m.servico(E, pid, resto) if m else 'Aqui não há nada que só aqui se tenha.'), True
    return C[c][0](E, pid, resto), True


def _main(a):
    import estado
    G.carrega(); E = estado.carrega(); pid = estado.eu(E)
    if not pid: sys.exit('não há personagem neste mundo')
    a = a or ['ver']; __import__('sombra').palavras('reinos', [x for x in a if '=' not in x], dict(x.split('=', 1) for x in a if '=' in x))
    t, mexe = comando(E, pid, [x for x in a if x.strip()])
    if mexe:
        import ato
        estado.grava(E); t += '\n' + ato.ultima_linha(E, pid)
    print(t)


import importlib
for _n in ('leis', 'vida', 'mesa', 'cidades', 'materia'):   # as três partes, as cidades e as duas matérias daqui: a que falta, cala
    try: importlib.import_module('reinos_' + _n)
    except ModuleNotFoundError as _e:
        if _e.name != 'reinos_' + _n: raise
import caderno
@(lambda f: caderno.soma_total('reino', f))
def _quantas(E): return len(IDS) if vale(E) else 0          # as páginas de reino: quatro (os assuntos de cada um não se contam: ninguém sabe quantos são)


if __name__ == '__main__':
    import reinos; reinos._main(sys.argv[1:])               # o módulo de verdade é o importado, não o __main__
