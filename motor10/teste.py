#!/usr/bin/env python3
"""teste.py — MOTOR 10: O DADO DE QUEM ESTÁ EM CENA. Declarado ANTES, rolado UMA VEZ, e fica escrito no turno.

  2d20 (cada 20 rola de novo e soma) + os DADOS do atributo (1d6 a cada 10 acima de 40; o 5 do meio, 1d3) + o bônus dele (5 + (atributo − 50) ÷ 5) + a pena do corpo + o que mais
  somar, contra um número. Quem tem 50 rola 2d20 + 1d6 + 5; quem tem 70, 2d20 + 3d6 + 9. (O peso novo: tabelas.PESO_NOVO. A luta e a obra têm a conta delas.)
  O NÚMERO DO MESTRE (no teste solto, `contra=`): 23 o fácil (quem tem 50 passa em 4 de 5; quem tem 70, sempre), 27 o comum (2 em 3 · 9 em 10), 31 o difícil (1 em 2 · 5 em 6),
  37 o duro (1 em 4 · 2 em 3), 43 o quase impossível (1 em 9 · 2 em 5).
  Não existe rolar de novo: o comando declara e rola no mesmo passo, e o resultado vai para o caderno do turno.
  O DOM ESCONDIDO (etapa da magia; talento.py): o módulo que rola passa `dom=` com o dom que a pessoa ainda não viu. Ele entra no total; a mesa só o vê quando decidiu
  ("sem o dom, não passava"): senão a mesa vê o total sem ele, e o veredito é o mesmo. O Mestre vê sempre.
  A OBRA DA FORJA E DO COURO (rola_partes; o Dia 310): QUATRO dados numa rolagem só, um por parte da obra (matéria, processo, técnica, e o acaso ou a paciência), cada um com a
  soma dele; o total é a soma das quatro. Quem monta as partes é o oficio.valor; aqui só se rola, uma vez, e se escreve no turno.

Uso:
  python3 teste.py "o que se tenta" ATRIBUTO contra=N [mais=N] [quem=ID] [oculto]
  python3 teste.py "arrombar a porta" Força contra=26
  python3 teste.py "notar a emboscada" Percepção contra=30 oculto      (a mesa só vê "rolagem oculta"; o resultado fica para o Mestre)
  python3 teste.py ver                                                  as rolagens deste turno (as ocultas, inclusive)
"""
import secrets, sys
import tabelas as T
import estado, corpo


def d20x():
    t = [secrets.randbelow(20) + 1]
    while t[-1] == 20: t.append(secrets.randbelow(20) + 1)
    return t


def d4s(n): return [secrets.randbelow(T.DADO_ATR) + 1 for _ in range(int(n or 0))]      # (turno 50) o dado do atributo: T.DADO_ATR (o d6)
def d3s(n): return [secrets.randbelow(T.DADO_MEIO) + 1 for _ in range(int(n or 0))]      # (Dia 310) o meio dado do atributo que está no 5 do meio (tabelas.meio_dado)


def rola(E, o_que, atributo, contra, mais=0, quem=None, oculto=False, dom=0, rotulo=None, bonus=None, valor=None, n4=None):
    """`rotulo`: quando o bônus do atributo e o `mais` são, juntos, uma conta só (a Conjuração da fé, no rito), a mesa vê a soma com esse nome ("+10 de Conjuração da fé"),
    e não o atributo inteiro com o resto à parte. O total não muda. `bonus`: o bônus do atributo, quando quem chama tem o dele (a obra: a conta da bancada). `valor`: o atributo que põe os
    dados, se não é o de agora; `n4`: quantos d6 inteiros, e mais nada (a obra), ou o par (os d6, o meio dado) (o rito e a praga, que contam meio atributo: tabelas.dados_meia)."""
    pid = quem or estado.eu(E); p = E['gente'].get(pid) or sys.exit(estado.falta_pessoa(pid))
    if atributo not in T.ATRIBUTOS: sys.exit(f'atributo desconhecido: "{atributo}" (use: {", ".join(T.ATRIBUTOS)})')
    if p['estado'] != 'vivo': sys.exit(f"{p['nome']} não testa nada: {estado.morte_diz(E, p)}")
    estado.em_cena(E, pid); p = E['gente'][pid]             # quem não é o personagem e volta a agir: antes de mais nada, o descanso em casa (a pena do corpo é a de agora)
    a, b = d20x(), d20x(); bonus = T.bonus(p['atributos'][atributo]) if bonus is None else bonus; pena = corpo.pena(p, estado.agora(E))
    v = p['atributos'][atributo] if valor is None else valor; n6, meio = n4 if isinstance(n4, tuple) else (n4, 0) if n4 is not None else (T.dados_atr(v), T.meio_dado(v))
    q = d4s(n6) + d3s(meio)      # (o peso) os dados do atributo: 1d6 a cada 10 acima de 40, e 1d3 no 5 do meio; n4: quantos, quando quem chama já contou (a obra)
    total = sum(a) + sum(b) + sum(q) + bonus + pena + mais + dom
    r = dict(n=len(E['turno']['dados']) + 1, dia=E['relogio']['dia'], bloco=E['relogio']['bloco'], quem=pid, o_que=o_que, atributo=atributo, dados=[a, b],
             bonus=bonus, pena=pena, mais=mais, total=total, contra=contra, passou=total >= contra, oculto=bool(oculto))
    if q: r['d4'] = q                                       # os dados do atributo (o campo guarda o nome de quando eram d4); com `meio`, o último é o 1d3
    if meio: r['meio'] = True
    if rotulo: r['rotulo'] = rotulo
    if dom: r['dom'] = dom; r['fez'] = total >= contra and total - dom < contra       # o dom escondido: fez passar? (o teste de três faixas, quem chama acerta r['fez'])
    r = __import__('ganchos').passa('teste.rolou', r, E)      # (variedade)
    E['turno']['dados'].append(r)
    if estado.doze(E): E.setdefault('_uso', []).append((pid, atributo))      # (a etapa dos atributos) o teste treina o atributo dele: 1, no evento do ato que vem logo depois
    return r


def rola_partes(E, o_que, partes, contra, quem=None, pena=0, dom=0):
    """(o Dia 310) A OBRA EM QUATRO PARTES: um dado por parte (1d20 que rola de novo no 20 e soma), todos numa rolagem SÓ, escrita no turno como uma. `partes` são as do oficio.partes_da_obra:
    cada uma {parte, nome, soma: o que se soma ao dado dela (a pena do corpo já dentro da técnica), seco: o dado não explode (a paciência), duas: rola duas vezes e fica a melhor (o capricho),
    treina: o atributo que ela treina}. `pena` é só para o caderno (já está na soma da técnica); `dom`: o dom escondido, no total e fora das partes. O total = as quatro partes + o dom."""
    pid = quem or estado.eu(E); p = E['gente'].get(pid) or sys.exit(estado.falta_pessoa(pid))
    if p['estado'] != 'vivo': sys.exit(f"{p['nome']} não testa nada: {estado.morte_diz(E, p)}")
    um = lambda seco: [secrets.randbelow(20) + 1] if seco else d20x()
    P = []
    for x in partes:
        d = [x['fixo']] if x.get('fixo') else x.get('caiu') or um(x.get('seco') or x.get('firme')); outro = um(x.get('seco') or x.get('firme')) if x.get('duas') and not x.get('fixo') else None
        if outro is not None and sum(outro) > sum(d): d, outro = outro, d
        P.append(dict(parte=x['parte'], nome=x['nome'], dado=d, mais=x['soma'], soma=sum(d) + x['soma'], **({'outro': outro} if outro is not None else {}), **({'seco': True} if x.get('seco') else {}), **{k: x[k] for k in ('anula', 'vinte2', 'calado', 'nota', 'bis') if x.get(k)}))      # (a etapa 310, a parte 10) as marcas das únicas: o 1 que não conta, o 20 que vale dois, o dado que não pesa
    total = sum(x['soma'] for x in P) + dom
    r = dict(n=len(E['turno']['dados']) + 1, dia=E['relogio']['dia'], bloco=E['relogio']['bloco'], quem=pid, o_que=o_que, atributo='obra', dados=[x['dado'] for x in P],
             bonus=0, pena=pena, mais=sum(x['mais'] for x in P), total=total, contra=contra, passou=total >= contra, oculto=False, partes=P)
    if dom: r['dom'] = dom; r['fez'] = total >= contra and total - dom < contra
    E['turno']['dados'].append(r)
    if estado.doze(E): E.setdefault('_uso', []).extend((pid, x['treina']) for x in partes if x.get('treina'))      # cada parte treina o menor dos dois atributos dela: 1, no evento da obra
    return r


def rola_parte(E, o_que, x, quem=None):
    """(a etapa 310, a parte 10) UMA parte da obra rolada de novo (a única que bate outra vez na peça rubra): um dado só, escrito no turno como os outros. Devolve a cadeia dele"""
    d = [secrets.randbelow(20) + 1] if x.get('seco') or x.get('firme') else d20x(); p = dict(parte=x['parte'], nome=x['nome'], dado=d, mais=x['soma'], soma=sum(d) + x['soma'], **({'seco': True} if x.get('seco') else {}))
    E['turno']['dados'].append(dict(n=len(E['turno']['dados']) + 1, dia=E['relogio']['dia'], bloco=E['relogio']['bloco'], quem=quem or estado.eu(E), o_que=o_que, atributo='obra', dados=[d], bonus=0, pena=0, mais=x['soma'],
                                    total=p['soma'], contra=0, passou=True, oculto=False, partes=[p]))
    return d


def palavra(x):
    """o dado de uma parte em uma palavra, para a mesa: falhou feio (abriu em 1), fraca, firme, boa, brilhou (abriu em 20); o dado da paciência não falha feio nem brilha"""
    a = x['dado'][0]; quieto = x.get('seco') or x.get('calado')
    if not quieto and a == 1: return 'falhou feio' if not x.get('anula') else 'o 1 não conta'
    if not quieto and a == 20: return 'BRILHOU'
    return 'fraca' if a <= 7 else 'firme' if a <= 13 else 'boa'


def diz_partes(E, r, mestre=False):
    """a obra em quatro partes, na mesa: uma linha por parte (o dado, o que soma, a palavra) e o total; o dom escondido só aparece se decidiu (ou para o Mestre)"""
    p = E['gente'][r['quem']]; d = r.get('dom') or 0; mostra = bool(d) and (mestre or bool(r.get('fez')))
    L = [f"#{r['n']} {p['nome']}, {r['o_que']}: " + ('quatro partes, um dado em cada' if len(r['partes']) > 1 else 'uma parte só, de novo')]
    for x in r['partes']:
        larg = f"  {x['nome']:<10}{'+'.join(map(str, x['dado']))}" + (f" (e {'+'.join(map(str, x['outro']))}: {'a única' if x.get('bis') else 'o capricho'} fica com o melhor)" if x.get('outro') else '')
        L.append(f"{larg} {x['mais']:+d} = {x['soma']}: {palavra(x)}".replace(' -', ' −') + (f" ({x['nota']})" if x.get('nota') else ''))
    fez = (f" (sem o dom, {'saía pior' if r.get('fez') == 'faixa' else 'saía com menos efeitos' if r.get('fez') == 'efeitos' else 'saía com menos cheios' if r.get('fez') == 'cheio' else 'não passava'})") if d and r.get('fez') else ''
    L.append(f"  {'TOTAL':<10}" + ' + '.join(str(x['soma']) for x in r['partes']) + (f" + {d} do dom" + ('' if r.get('fez') else ' (escondido: não decidiu)') if mostra else '')
             + f" = {r['total'] if mostra else total_visto(r)}" + fez)
    return '\n'.join(L)


GERADOR_CEM = None          # só o banco põe aqui um random.Random de semente fixa (a meta do estalo reproduzível); no jogo é sempre o secrets


def rola_cem(E, o_que, chance, quem=None, oculto=False):
    """(a parte 2, fase 2) O DADO DE CEM, para a chance que o contrato diz em por cento (o estalo, colher o jeito, o eco de golpe): 1d100 com secrets, declarado antes (a chance
    vai à mesa, ou ao SÓ O MESTRE na oculta), rolado uma vez e escrito no turno, como o 2d20. Passa com o dado até a chance (8% passa com 1 a 8)."""
    pid = quem or estado.eu(E); p = E['gente'].get(pid) or sys.exit(estado.falta_pessoa(pid))
    d = (GERADOR_CEM.randrange(100) if GERADOR_CEM is not None else secrets.randbelow(100)) + 1; contra = max(0, min(100, round(100 * chance)))
    r = dict(n=len(E['turno']['dados']) + 1, dia=E['relogio']['dia'], bloco=E['relogio']['bloco'], quem=pid, o_que=o_que, atributo='d100', dados=[[d]], bonus=0, pena=0, mais=0,
             total=d, contra=contra, passou=d <= contra, oculto=bool(oculto), cem=True)
    E['turno']['dados'].append(r)
    return r


def total_visto(r):
    """o total como a mesa o vê: sem o dom escondido que não decidiu"""
    d = r.get('dom') or 0
    return r['total'] if not d or r.get('fez') else r['total'] - d


def diz(E, r, mestre=False):
    if r['oculto'] and not mestre: return f"#{r['n']} rolagem oculta ({r['o_que']})"
    if r.get('partes'): return diz_partes(E, r, mestre)
    p = E['gente'][r['quem']]
    if r.get('cem'): return f"#{r['n']} {p['nome']}, {r['o_que']}: d100 {r['total']} contra {r['contra']}%: {'PASSA' if r['passou'] else 'FALHA'}" + (' (OCULTA)' if r['oculto'] else '')
    partes = f"{'+'.join(map(str, r['dados'][0]))} e {'+'.join(map(str, r['dados'][1]))}, "
    if r.get('d4'): partes += f"{T.dados_txt(len(r['d4']) - bool(r.get('meio')), r.get('meio'))} ({'+'.join(map(str, r['d4']))}), "
    if r.get('rotulo'): partes += f"{r['bonus'] + r['mais']:+d} de {r['rotulo']}".replace('-', '−')       # a conta inteira com o nome dela (o atributo já está dentro)
    else: partes += f"{r['bonus']:+d} de {r['atributo']}".replace('-', '−')
    if r['pena']: partes += f", −{-r['pena']} do corpo"
    if r['mais'] and not r.get('rotulo'): partes += f", {r['mais']:+d}".replace('-', '−')
    if r.get('unica'): partes += ' (com ' + ', '.join(f"{nm} {'−' if v < 0 else '+'}{abs(v)}" for nm, v in r['unica']) + ')'      # (a etapa 310, a parte 10) a passiva da classe, pelo nome
    d = r.get('dom') or 0; mostra = bool(d) and (mestre or bool(r.get('fez')))
    if mostra: partes += f", +{d} do dom" + ('' if r.get('fez') else ' (escondido: não decidiu)')
    fez = f" (sem o dom, {'saía pior' if r.get('fez') == 'faixa' else 'saía com menos efeitos' if r.get('fez') == 'efeitos' else 'saía com menos cheios' if r.get('fez') == 'cheio' else 'não passava'})" if d and r.get('fez') else ''
    return f"#{r['n']} {p['nome']}, {r['o_que']}: {partes} = {r['total'] if mostra else total_visto(r)} contra {r['contra']}: {'PASSA' if r['passou'] else 'FALHA'}" + fez + (' (OCULTA)' if r['oculto'] else '')


if __name__ == '__main__':
    import signal; hasattr(signal, 'SIGPIPE') and signal.signal(signal.SIGPIPE, signal.SIG_DFL)      # a saída cortada (`| head`) acaba o comando calada, sem erro de programa: tudo já foi gravado antes de falar
    a = sys.argv[1:]
    if not a: print(__doc__); sys.exit()
    E = estado.carrega()
    if a[0] == 'ver':
        print('\n'.join(diz(E, r, mestre=True) for r in E['turno']['dados']) or '(nenhuma rolagem neste turno)'); sys.exit()
    op = dict(x.split('=', 1) for x in a if '=' in x); pos = [x for x in a if '=' not in x]
    if len(pos) < 2 or 'contra' not in op: sys.exit('diga o que se tenta, o atributo e contra que número: `python3 teste.py "arrombar a porta" Força contra=26`')
    def num(k, pad=None):
        v = op.get(k, pad)
        try: return int(v)
        except (TypeError, ValueError): sys.exit(f'"{k}=" pede um número inteiro (veio "{v}")')
    # (o conserto 2) NÃO EXISTE ROLAR DE NOVO: a mesma tentativa (a mesma pessoa, o mesmo atributo, o mesmo feito) não se repete com o relógio parado; e o teste solto treina o atributo UMA vez por bloco
    quem_ = op.get('quem') or estado.eu(E); ag = estado.agora(E); tb = E['turno'].get('testes')
    if not isinstance(tb, dict) or tb.get('agora') != ag: tb = dict(agora=ag, feitos=[], treinou=[])
    chave = f"{quem_}|{pos[1]}|{' '.join(pos[0].lower().split())}"
    if chave in tb['feitos']: sys.exit(f'essa tentativa já foi rolada neste bloco ("{pos[0]}", {pos[1]}): o dado rola uma vez e vale. Para tentar de novo o tempo tem de andar (`ato.py esperar 1`) ou a situação mudar de verdade. Nada foi rolado.')
    imp = __import__('improviso').no_teste(E, op, 'oculto' in pos, pos[0])      # (a equipe, céu) o improviso preparado (e o retrochoque) entra em `mais`, uma vez
    r = rola(E, pos[0], pos[1], num('contra'), mais=num('mais', 0), quem=op.get('quem'), oculto='oculto' in pos)
    __import__('improviso').usou(E, r['quem'], imp, r)      # (a equipe, céu) e some
    tb['feitos'].append(chave); ja = f"{r['quem']}|{pos[1]}" in tb['treinou']
    if E.get('_uso'):                                       # (a etapa dos atributos) o teste solto do Mestre: o treino dele vai num evento só dele
        import atributos; uso = E.pop('_uso'); ef = [] if ja else atributos.dos_testes(E, uso, [])      # (o conserto 2) o segundo teste do mesmo atributo no mesmo bloco não treina
        if ef: estado.aplica(E, 'mestre', ef, onde=estado.onde(E, r['quem']), quem=[r['quem']], texto=f"o teste treina {pos[1]}: {pos[0]}")
        if not ja: tb['treinou'].append(f"{r['quem']}|{pos[1]}")
    E['turno']['testes'] = tb
    estado.grava(E); print(diz(E, r) + (f"\n({pos[1]} já treinou neste bloco: este teste não treina de novo)" if ja else ''))
