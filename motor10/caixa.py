#!/usr/bin/env python3
"""caixa.py — MOTOR 10, ETAPA FINAL: A CAIXA DE ENTRADA DO PERSONAGEM. O que toca o personagem chega como pedido com prazo: {de, pede, prazo, opções, padrão}.
Só escreve quem tem motivo no estado (o ferreiro sem matéria, o parente com fome, o capitão contra a frente...). Cabem 7; o oitavo força o mais velho.
VENCIDO O PRAZO, VALE O PADRÃO, sempre com custo (quem pediu lembra que você calou; o cliente vai ao rival). Calar tem preço escrito.

  python3 caixa.py ver                    os pedidos abertos, por prazo (o que cada opção faz, e o padrão)
  python3 caixa.py responde XID LETRA     o jogador escolheu: vale a opção (os efeitos dela, num evento só); a opção que não cabe mais é recusada
  python3 caixa.py pergunta XID           abre a pergunta do turno ligada ao pedido (o `turno.py fecha` recusa fechar com pedido vencendo amanhã sem pergunta ligada)
(A PARTE 2, FASE 2: o pedido de quem tem nome se NEGOCIA pelo teste de fala, no pedido que o jogador declara: `fala.py caixa XID prazo|paga [DEGRAU]` (mais prazo: pequeno, +2 dias;
mais paga: médio +25%, grande +50%). Ganhar muda o pedido; perder deixa como era. O capítulo 30.)
"""
import sys, json, re      # (variedade)
import tabelas_mundo as M
import tabelas_regiao as R
import estado


def tem(E): return bool((E.get('mundo') or {}).get('meta'))
def abertos(E): return sorted(((k, x) for k, x in (E['mundo'].get('caixa') or {}).items() if x.get('fim') is None), key=lambda kx: (kx[1]['prazo'], kx[0]))


def nova(E, de, pede, prazo, opcoes, efeitos, padrao, motivo='', tipo='caixa', mais=()):
    """põe um pedido na caixa (um evento). `efeitos`: {letra: [efeitos]} (o que cada escolha faz; o padrão é o que vale se ninguém responder).
    Se a caixa está cheia, o mais velho vence antes, pelo padrão dele. Devolve o id do pedido, ou None (sem personagem vivo, ou sem região)."""
    eu = estado.eu(E)
    if not tem(E) or not eu or E['gente'][eu]['estado'] != 'vivo': return None
    if de in E['gente'] and __import__('catalogo').com_medo(E, de, eu): return None      # (a equipe, catálogo) a Ameaça Surda: quem foi ameaçado não pede nem cobra
    if __import__('ganchos').viva(E) and len(opcoes) == 1: (k_, _), = opcoes.items(); l_ = 'c' if k_ != 'c' else 'd'; opcoes = {**opcoes, l_: 'não digo nada (dá no mesmo)'}; efeitos = {**efeitos, l_: list(efeitos.get(k_) or [])}      # (variedade) quem não tem com que pagar fica com uma resposta só, e o gravador pede duas: calar vale o mesmo
    ab = abertos(E)
    if __import__('ganchos').viva(E) and any(x.get('de') == de and x.get('pede') == pede for _, x in ab): return None      # (variedade) o mesmo pedido da mesma pessoa não entra duas vezes
    while len(ab) >= M.CAIXA_MAX: vence(E, ab[0][0], forcado=True); ab = abertos(E)
    W = E['mundo']; n = ((W.get('seq') or {}).get('caixa') or 0) + 1; xid = f'cx{n:04d}'
    reg = dict(de=de, pede=pede, prazo=prazo, opcoes=dict(opcoes), efeitos={k: list(v) for k, v in efeitos.items()}, padrao=padrao, motivo=motivo, desde=E['relogio']['dia'], fim=None)
    estado.aplica(E, tipo, [['mundo', 'seq', 'caixa', 'soma', 1], ['mundo', 'caixa', xid, 'poe', reg]] + list(mais), onde=E['gente'][eu]['lugar'], quem=[eu],
                  texto=f"pedido na caixa ({xid}): {_de_quem(E, de)} pede {pede} (até o Dia {prazo})")
    return xid


def _de_quem(E, de):
    if de in E['gente']: return E['gente'][de]['nome']
    if de in E['lugares']: return E['lugares'][de]['nome']
    return str(de)


def _aplica_opcao(E, xid, letra, tipo='caixa', porque=''):
    x = E['mundo']['caixa'][xid]; ef = list(x['efeitos'].get(letra) or [])
    if __import__('ganchos').viva(E) and (eu_ := estado.eu(E)):      # (variedade) a fama do dia da resposta: o preço nunca a leva abaixo de zero
        tem_ = max(0, E['gente'][eu_].get('fama') or 0); ef = [[*y[:4], max(y[4], -tem_)] if y[:4] == ['pessoa', eu_, 'fama', 'soma'] and y[4] < 0 else y for y in ef]; ef = [y for y in ef if not (y[:4] == ['pessoa', eu_, 'fama', 'soma'] and y[4] == 0)]
    ef += [['mundo', 'caixa', xid, 'fim', 'poe', letra]]
    antes = ((E['gente'].get(x['de']) or {}).get('marca') or {}).get('desafeto', {}).get('luta')      # (variedade) o vencido da luta que ganhou nome
    r = estado.aplica(E, tipo, ef, onde=E['gente'][estado.eu(E)]['lugar'] if estado.eu(E) else None, quem=[k for k in (estado.eu(E),) if k],
                         texto=f"o pedido {xid} ({_de_quem(E, x['de'])}: {x['pede']}): {x['opcoes'][letra]}" + (f" ({porque})" if porque else ''))
    if antes is not None: _aplica_opcao.linhas = __import__('cena_fala').da_caixa(E, x['de'], letra, antes)      # (variedade)
    return r


_aplica_opcao.linhas = []


def _razao(E, x, letra, erro):      # (variedade)
    """o efeito recusado, dito a quem escolheu: o que falta, ou a razão do gravador sem o registro dele"""
    pid = estado.eu(E); p = E['gente'].get(pid) or {}; soma = {}
    for f in x['efeitos'].get(letra) or []:
        if f[:1] == ['pessoa'] and len(f) == 5 and f[1] == pid and f[3] == 'soma' and (f[2] == 'moedas' or str(f[2]).startswith('carga.')): soma[f[2]] = soma.get(f[2], 0) + f[4]
    for k, n in soma.items():
        tem_ = p.get('moedas', 0) if k == 'moedas' else (p.get('carga') or {}).get(k[6:], 0)
        if tem_ + n < 0:
            que = 'de prata' if k == 'moedas' else f"de {estado.nome_bem(k[6:], p)}"
            return f'você tem {tem_:g} {que} e não paga {-n:g}'
    m = re.match(r'evento "[^"]*"[^:]*?(?:nada mudou[.:]?|recusado[.:]?)\s*', erro)
    if not m: return erro.rstrip('.')
    r = erro[m.end():]
    if r.startswith('efeito '):
        try: _, n = json.JSONDecoder().raw_decode(r, 7); r = r[n:].lstrip(': ')
        except ValueError: r = 'o mundo não aceita isso agora'
    return r.rstrip('.')


def responde(E, xid, letra):
    x = (E['mundo'].get('caixa') or {}).get(xid) or sys.exit(f'não há o pedido "{xid}" na caixa (`caixa.py ver`)')
    if x.get('fim') is not None: sys.exit(f'o pedido {xid} já se resolveu ({x["opcoes"][x["fim"]]})')
    if __import__('ganchos').viva(E) and (ja := __import__('cena_fala').ja_decidido(E, x)): sys.exit(f'{ja}: o pedido {xid} já não decide nada, e sai sozinho da caixa. Nada mudou.')      # (variedade)
    if letra not in x['opcoes']: sys.exit(f'o pedido {xid} não tem a opção "{letra}" (tem: {", ".join(x["opcoes"])})')
    if __import__('porta').dela(E, xid):                   # (a equipe, porta) o pedido do fio e o de quem bate à porta
        try: out = __import__('porta').responde(E, xid, letra); quita(E); return out      # (variedade)
        except SystemExit as e:      # (variedade)
            if not str(e).startswith('evento "'): raise      # (variedade)
            sys.exit(f'a opção "{letra}" não cabe agora: {_razao(E, x, letra, str(e))}. O pedido continua aberto. Nada mudou.')      # (variedade)
    if (v := estado.da_etapa('oficina_viva') if estado.G.vale(E) else None) and v.da_caixa(E, xid): return v.responde_caixa(E, xid, letra)      # (variedade) quem bate à porta da oficina: a letra vale onde ele espera
    if (nao := __import__('materiais_mundo').carta_recusa(E, x, letra)): sys.exit(f'{nao.rstrip(".")}. A carta continua de pé até o Dia {x["prazo"]}. Nada mudou.')      # (variedade)
    import io, contextlib
    _aplica_opcao.linhas = []
    try:
        with contextlib.redirect_stderr(io.StringIO()): _aplica_opcao(E, xid, letra)
    except SystemExit as e: sys.exit(f'a opção "{letra}" não cabe agora: {_razao(E, x, letra, str(e))}. O pedido continua aberto. Nada mudou.')      # (variedade) só a razão, nunca o registro cru
    d = next((f[4] for f in x['efeitos'].get(letra) or [] if isinstance(f, list) and f[2:4] == ['marca.duelo_marcado', 'poe'] and isinstance(f[4], dict)), None)      # (o jogador de magia) o duelo aceito dizia só "Feito", sem a ordem nem o prazo
    quita(E); return f"{xid}: {x['opcoes'][letra]}. Feito." + __import__('materiais_mundo').carta_deu(E, x, letra) + (f" O duelo está marcado: `python3 ato.py duelo {d['com']}`, {estado.em(E, d['lugar'])}, até o Dia {d['ate']}." if d else '') + ''.join(f'\n{t}' for t in _aplica_opcao.linhas)      # (variedade) a prata da carta; o que a lei cobrou


def quita(E):
    """(a junção) o pedido que já se resolveu (pela caixa, pelo prazo, pela brecha) tira a pergunta dele das abertas: ela fica entre as respondidas do turno, com o que valeu"""
    t = E['turno']; cx = E['mundo'].get('caixa') or {}
    for q in [q for q in t['perguntas'] if q.get('caixa') and (cx.get(q['caixa']) or {}).get('fim') is not None]:
        x = cx[q['caixa']]; t['perguntas'].remove(q)
        t['respondidas'].append(dict(n=q.get('n'), texto=q['texto'], cod=str(x['fim']), opcao=f"{x['opcoes'].get(x['fim'], 'resolvido')} (já valeu)"))


def dita(E, xid):
    """a letra com que o jogador já respondeu este pedido neste turno (`turno.py responde`), e que o Mestre ainda não cumpriu; '' se não há (nem se a pergunta se abriu de novo)"""
    return next((r['cod'] for x, r in _por_cumprir(E) if x == xid and r['cod'] in E['mundo']['caixa'][xid]['opcoes']), '')


def do_morto(E):
    """(a equipe, a estrada) a cadeira mudou de dono (cria.py): o que se pedia a quem morreu sai da caixa, sem efeito nenhum. O desafio a Marta esperava a estranha que nasceu depois, apostando a lança da morta, e o sim caía no corpo"""
    ab = abertos(E); t = E['turno']; fora = {k for k, _ in ab}
    if ab: estado.aplica(E, 'caixa', [['mundo', 'caixa', k, 'fim', 'poe', x['padrao']] for k, x in ab], texto=f"o que se pedia a quem morreu sai da caixa: {', '.join(sorted(fora))}")
    t['perguntas'] = [q for q in t['perguntas'] if q.get('caixa') not in fora]


def vence(E, xid, forcado=False):
    """o prazo venceu (ou a caixa encheu): vale o que o jogador já tinha respondido (dita), e sem isso o padrão. Se a opção não cabe mais (faltou a prata, a coisa), vale só o custo do padrão na opinião."""
    x = E['mundo']['caixa'][xid]; letra = dita(E, xid)
    if __import__('ganchos').viva(E) and __import__('cena_fala').ja_decidido(E, x): estado.aplica(E, 'caixa', [['mundo', 'caixa', xid, 'fim', 'poe', x['padrao']]], texto=f'o pedido {xid} sai da caixa: outra porta já o decidiu'); return      # (variedade)
    if __import__('porta').dela(E, xid): __import__('porta').vence(E, xid, 'a caixa encheu' if forcado else 'o prazo venceu', letra); return      # (a equipe, porta)
    if letra and not __import__('materiais_mundo').carta_recusa(E, x, letra):      # (variedade) a carta da matéria que ele já não tem
        try:
            _aplica_opcao.linhas = []; _aplica_opcao(E, xid, letra, porque='o jogador já tinha respondido'); E['turno']['notas'] += [f'(à mesa) {t}' for t in _aplica_opcao.linhas]; return      # (variedade) o que a lei cobrou não fica calado
        except SystemExit: pass
    try: _aplica_opcao(E, xid, x['padrao'], porque='a caixa encheu: o mais velho vence' if forcado else 'o prazo venceu: vale o padrão')
    except SystemExit:
        ef = [y for y in (x['efeitos'].get(x['padrao']) or []) if y[:1] == ['pessoa'] and len(y) == 5 and y[2] == 'memoria'] + [['mundo', 'caixa', xid, 'fim', 'poe', x['padrao']]]
        estado.aplica(E, 'caixa', ef, texto=f"o pedido {xid} venceu: o padrão não cabia; fica o custo")


def virada(E):
    if not tem(E): return
    hoje = E['relogio']['dia']
    for xid, x in abertos(E):
        if x['prazo'] < hoje: vence(E, xid)
    quita(E)


def _pergunta_diz(E, xid, x): return f"[{xid}] {_de_quem(E, x['de'])} pede {x['pede']} (prazo: Dia {x['prazo']}; calar vale \"{x['opcoes'][x['padrao']]}\")"      # (a equipe, porta: a mesma frase, para a pergunta em dia)


def pergunta(E, xid):
    import turno
    x = (E['mundo'].get('caixa') or {}).get(xid) or sys.exit(f'não há o pedido "{xid}"')
    if x.get('fim') is not None: sys.exit(f'o pedido {xid} já se resolveu')
    t = E['turno']
    if any(q.get('caixa') == xid for q in t['perguntas']): sys.exit(f'o pedido {xid} já está nas perguntas abertas')
    out = turno.pergunta(E, _pergunta_diz(E, xid, x), [f"{k}={v}" for k, v in x['opcoes'].items()])
    t['perguntas'][-1]['caixa'] = xid
    return out


def de_agora(E, q):
    """(o jogador de guerra; turno.lista_perguntas) as opções da pergunta `q` de um pedido, com a chance de agora: as mesmas letras, a mesma conta da linha da caixa"""
    x = (E['mundo'].get('caixa') or {}).get(q['caixa']); ops = __import__('batida').fresco(E, q['caixa'], x)['opcoes'] if x and x.get('fim') is None and estado.eu(E) else q['opcoes']
    return ops if set(ops) == set(q['opcoes']) else q['opcoes']


def linhas(E):
    ab = abertos(E); hoje = E['relogio']['dia']
    return [f"- {xid} · {_de_quem(E, x['de'])} pede {x['pede']} · prazo: Dia {x['prazo']} ({'HOJE' if x['prazo'] == hoje else 'amanhã' if x['prazo'] == hoje + 1 else f'em {x['prazo'] - hoje} dias'}) · "
            + ' · '.join(f"**{k})** {v}" for k, v in x['opcoes'].items()) + f" · calar: {x['padrao']}" + (f" · ({x['motivo']})" if x.get('motivo') else '') for xid, x in ((k, __import__('batida').fresco(E, k, y)) for k, y in ab)]


def mesa(E):
    if not tem(E) or not estado.eu(E): return []
    L = linhas(E); hoje = E['relogio']['dia']; na = {q['caixa']: q.get('n') for q in E['turno']['perguntas'] if q.get('caixa')}      # (as pequenas coisas) o pedido que já é pergunta aberta sai inteiro lá embaixo: aqui, só o prazo e o que calar faz
    L = [f"- {xid} · {_de_quem(E, x['de'])}: é a pergunta {na[xid] or 'aberta'}, abaixo · prazo: Dia {x['prazo']} ({'HOJE' if x['prazo'] == hoje else 'amanhã' if x['prazo'] == hoje + 1 else f'em {x['prazo'] - hoje} dias'}) · calar: {x['padrao']}" + (f" · ({x['motivo']})" if x.get('motivo') else '') if xid in na else l for (xid, x), l in zip(abertos(E), L)]
    return ['**A caixa** (pedidos com prazo; `caixa.py pergunta XID` abre a pergunta; `caixa.py responde XID LETRA` cumpre):'] + L if L else []


def _por_cumprir(E):
    """(o jogador de guerra) os pedidos que o jogador já respondeu no caderno e ninguém cumpriu: [(xid, a resposta)]. A letra marcada no caderno não faz nada sozinha, e o pedido, calado, vencia com a
    opção de quem não respondeu. O pedido cuja pergunta se abriu de novo (a opção já não cabia) deixa de contar"""
    cx = (E.get('mundo') or {}).get('caixa') or {}; ligadas = {q.get('caixa') for q in E['turno']['perguntas']}
    return list({r['caixa']: r for r in E['turno'].get('respondidas') or [] if r.get('caixa') in cx and cx[r['caixa']].get('fim') is None and r['caixa'] not in ligadas}.items())      # (respondida duas vezes, vale a última)


def manda(E):
    """(turno.responde e turno.livre) o que cumpre a resposta que o caderno acabou de marcar"""
    return [f"Para cumprir o pedido: `python3 caixa.py responde {x} {r['cod']}`." if r['cod'] != 'livre' else f"O pedido {x} segue na caixa: `python3 caixa.py responde {x} LETRA`, com a letra que vale o que ele disse." for x, r in _por_cumprir(E)]


def recusa_fecha(E):
    if not tem(E) or not estado.eu(E) or E['gente'][estado.eu(E)]['estado'] != 'vivo': return []      # (a equipe, a estrada) o pedido feito a quem morreu não vira pergunta: o prazo o leva
    return _por_vencer(E) + [f"o jogador respondeu o pedido {x} ({r['cod']}: {r['opcao']}) e falta cumprir: `caixa.py responde {x} {r['cod']}` (se a opção não cabe mais, abra a pergunta de novo: `caixa.py pergunta {x}`)" for x, r in _por_cumprir(E) if r['cod'] != 'livre']


def _por_vencer(E):
    hoje = E['relogio']['dia']; ligadas = {q.get('caixa') for q in E['turno']['perguntas']} | {x for x, r in _por_cumprir(E) if r['cod'] != 'livre'}
    return [f"o pedido {xid} da caixa vence {'hoje' if x['prazo'] <= hoje else 'amanhã'} e não está nas perguntas abertas: `caixa.py pergunta {xid}`" for xid, x in abertos(E) if x['prazo'] <= hoje + 1 and xid not in ligadas]


if __name__ == '__main__':
    __import__('ganchos').tela_inteira()      # (variedade)
    import signal; hasattr(signal, 'SIGPIPE') and signal.signal(signal.SIGPIPE, signal.SIG_DFL)
    if __import__('unica_gente').comando('caixa'): sys.exit()      # (a etapa 310, a parte 10) a ordem de uma única da gente
    a = sys.argv[1:]
    if not a or a[0] not in ('ver', 'responde', 'pergunta'): print(__doc__); sys.exit()
    E = estado.carrega()
    if a[0] == 'ver': print('\n'.join(linhas(E)) or 'a caixa está vazia.')
    elif a[0] == 'responde':
        if len(a) != 3: sys.exit('use: `caixa.py responde XID LETRA`')
        print(responde(E, a[1], a[2])); estado.grava(E)
    else:
        if len(a) != 2: sys.exit('use: `caixa.py pergunta XID`')
        print(pergunta(E, a[1])); estado.grava(E)
