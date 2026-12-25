#!/usr/bin/env python3
"""coleta_fx.py — OS EFEITOS DA FERRAMENTA DE COLETA no bloco (o jogador, Dia 417; REGRAS 38.10). A tabela mora no tabelas_oficio.COLETA_EFEITOS.
Vale a ferramenta EM USO de quem tira: a melhor inteira daquela matéria (a de maior categoria; no empate, a de mais efeitos). O caca._bloco_coleta e o contrato._dia_do_coletor chamam:
  abre (o que vale antes do dado) · bate (o teste, com a Segunda Batida e o Golpe Certo) · rende (as unidades a mais, e o que o veio perde) · acaso (o bicho)
O caderno do dia fica em marca.coleta_fx = {dia, insiste: quantos blocos seguidos falharam}. Quem não leva efeito de coleta não ganha marca nenhuma."""
import tabelas as T, tabelas_mundo as M, tabelas_caca as K, tabelas_oficio as O


K_FUGA = O.COLETA_FX['pe_na_trilha']


def usa(E, p, bem):
    """a ferramenta de coleta em uso desta pessoa para esta matéria, ou None"""
    nome = M.le_materia(bem)[0]
    cs = [(it['cat'], len(it.get('efeitos') or []), i) for i, it in E['itens']['itens'].items() if it.get('tipo') == 'ferramenta' and O.FERRAMENTA_COLETA.get(it.get('forma')) == nome and it['dur'][0] > 0 and E['gente'].get(it.get('dono')) is p]
    return E['itens']['itens'][max(cs)[2]] if cs else None


def tem(E, p, bem):
    """as chaves dos efeitos de coleta que valem para esta pessoa, nesta matéria"""
    it = usa(E, p, bem); return {e['chave'] for e in it.get('efeitos') or [] if e.get('chave') in O.COLETA_EFEITOS} if it else set()


def falta(E, p, bem):
    """quanto pesa o veio vazio (K.COLETA_FALTA); com o Olho do Veio, nada"""
    return 0 if p and 'olho_do_veio' in tem(E, p, bem) else K.COLETA_FALTA


def corpo_leve(E, p, bem):
    """o Braço de Pedra: devolve a pena do cansaço, da fome e do sono no teste da coleta (a maldição e o enjoo ficam), e soma o dele"""
    import corpo
    return O.COLETA_FX['braco_de_pedra'] - corpo.pena_corpo(p) if 'braco_de_pedra' in tem(E, p, bem) else 0


def vezes(fx):
    """quantas vezes o de sempre o bloco que passa rende (as vezes a mais se somam: não se multiplicam entre si)"""
    return 1 + sum(v - 1 for k, v in O.COLETA_VEZES.items() if k in fx)


def vivo(fx): return any(k in fx for k in O.COLETA_VIVO)      # o que se tira não sai do veio, e o que resta nele não limita


def conta(E, p, bem, ha, passa, media):
    """a conta que a mesa lê antes do dado, com os efeitos: (a chance de o bloco passar, as unidades em média)"""
    fx = tem(E, p, bem)
    if not fx or ha <= 0 or passa <= 0 and 'golpe_certo' not in fx: return passa, media
    q = 1 if 'golpe_certo' in fx else 1 - (1 - passa) ** 2 if 'segunda_batida' in fx else passa
    n = vezes(fx) * K.COLETA[M.le_materia(bem)[0]]['rende']
    return q, q * (n if vivo(fx) else min(ha, n))


def foge(E, p):
    """o Pé na Trilha: o que soma para fugir do bicho que aparece na coleta (numa saída de coleta aberta, com a ferramenta da matéria dela)"""
    s = (p.get('marca') or {}).get('caca')
    return O.COLETA_FX['pe_na_trilha'] if isinstance(s, dict) and s.get('quer') == 'coleta' and s.get('alvo') and 'pe_na_trilha' in tem(E, p, s['alvo']) else 0


def abre(E, p, bem, dia, c=None):
    """o bloco começa: {fx, dia, insiste, diz}; `c`: o caderno do bloco de antes (o coletor, que faz o dia inteiro de uma vez), senão o que está na marca"""
    a = c or (p.get('marca') or {}).get('coleta_fx') or {}
    return dict(fx=tem(E, p, bem), dia=dia, insiste=int(a.get('insiste') or 0) if a.get('dia') == dia else 0, diz=[])


def treino(b): return O.COLETA_FX['mao_que_aprende'] if 'mao_que_aprende' in b['fx'] else 1      # os blocos que este conta para a mão


def soma(b): return O.COLETA_FX['insistencia'] * b['insiste'] if 'insistencia' in b['fx'] else 0


def bate(b, rola):
    """o teste do bloco: `rola()` rola uma vez e devolve o registro. Devolve (os registros, a margem que vale)"""
    if soma(b): b['diz'].append(f"Insistência: este bloco leva +{soma(b)}.")
    R = [rola()]; m = R[0]['total'] - R[0]['contra']
    if m < 0 and 'golpe_certo' in b['fx']: m = 0; b['diz'].append('Golpe Certo: o bloco passa assim mesmo.')
    elif m < 0 and 'segunda_batida' in b['fx']: b['diz'].append('Segunda Batida: o teste que falhou se refaz.'); R.append(rola()); m = R[1]['total'] - R[1]['contra']
    b['insiste'] = b['insiste'] + 1 if m < 0 else 0
    return R, m


def rende(b, bem, q, ha):
    """depois do teste: {q: quantas unidades desta matéria, carga: {matéria: o que entra na carga}, ermo: {matéria: o que sai do ermo}}. `q`: o que o bloco rendeu até aqui (com a classe e a
    sorte); `ha`: o que há no ermo"""
    if q <= 0: return dict(q=0, carga={}, ermo={})
    fx = b['fx']; nome, cat = M.le_materia(bem); v = vezes(fx); n = q + (v - 1) * K.COLETA[nome]['rende']
    if not vivo(fx): n = max(q, min(int(ha), n))
    if n > q: b['diz'].append(f"{_nomes(fx, O.COLETA_VEZES)}: o bloco rende {v} vezes." if n == q + (v - 1) * K.COLETA[nome]['rende'] else f"{_nomes(fx, O.COLETA_VEZES)}: leva o que ainda havia.")
    cima = 'sangue_da_terra' in fx and cat < M.MATERIA_ATE
    if cima: b['diz'].append('Sangue da Terra: saiu tudo da categoria de cima.')
    carga = {f'{nome}:{cat + 1}' if cima else bem: n}
    if 'veio_irmao' in fx and cat > 0: k = f'{nome}:{cat - 1}'; carga[k] = carga.get(k, 0) + O.COLETA_FX['veio_irmao']; b['diz'].append('Veio Irmão: veio junto o da categoria de baixo.')
    return dict(q=n, carga=carga, ermo={} if vivo(fx) else {bem: n})


def _nomes(fx, de):
    import itens
    return ' e '.join(itens.NOME_EFEITO[k] for k in de if k in fx)


def acaso(b, chance):
    """a chance do bicho neste bloco: a Terra Calma (nunca) e o Passo Manso (a metade)"""
    return 0 if 'terra_calma' in b['fx'] else chance * (O.COLETA_FX['passo_manso'] if 'passo_manso' in b['fx'] else 1)


def caderno(b): return {k: b[k] for k in ('dia', 'insiste')}
def marca(b, pid): return [['pessoa', pid, 'marca.coleta_fx', 'poe', caderno(b)]] if b['fx'] else []
