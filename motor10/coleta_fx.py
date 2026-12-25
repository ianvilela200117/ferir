#!/usr/bin/env python3
"""coleta_fx.py — OS EFEITOS DA FERRAMENTA DE COLETA no bloco (o jogador, Dia 417; REGRAS 38.10). A tabela mora no tabelas_oficio.COLETA_EFEITOS.
Vale a ferramenta EM USO de quem tira: a melhor inteira daquela matéria (a de maior categoria; no empate, a de mais efeitos). O caca._bloco_coleta e o contrato._dia_do_coletor chamam:
  abre (o que vale antes do dado) · bate (o teste, com a Segunda Batida e o Golpe Certo) · rende (as unidades a mais) · efeitos (o que entra no evento) · acaso (o bicho)
O caderno do dia fica em marca.coleta_fx = {dia, n: os blocos de coleta do dia, usou: [o de uma vez por dia], insiste, par}. Quem não leva efeito de coleta não ganha marca nenhuma."""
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
    """quanto pesa o veio vazio (K.COLETA_FALTA), com o Olho do Veio: a metade"""
    return K.COLETA_FALTA * (O.COLETA_FX['olho_do_veio'] if p and 'olho_do_veio' in tem(E, p, bem) else 1)


def corpo_leve(E, p, bem):
    """o Braço de Pedra: o que ele devolve da pena do cansaço, da fome e do sono no teste da coleta (a maldição e o enjoo ficam)"""
    import corpo
    return -corpo.pena_corpo(p) if 'braco_de_pedra' in tem(E, p, bem) else 0


def foge(E, p):
    """o Pé na Trilha: o que soma para fugir do bicho que aparece na coleta (numa saída de coleta aberta, com a ferramenta da matéria dela)"""
    s = (p.get('marca') or {}).get('caca')
    return O.COLETA_FX['pe_na_trilha'] if isinstance(s, dict) and s.get('quer') == 'coleta' and s.get('alvo') and 'pe_na_trilha' in tem(E, p, s['alvo']) else 0


def abre(E, p, bem, dia, c=None):
    """o bloco começa: {fx, dia, n, usou, insiste, par, ...}; `c`: o caderno do bloco de antes (o coletor, que faz o dia inteiro de uma vez), senão o que está na marca"""
    a = c or (p.get('marca') or {}).get('coleta_fx') or {}; hoje = a.get('dia') == dia
    return dict(fx=tem(E, p, bem), dia=dia, n=(a.get('n', 0) if hoje else 0) + 1, usou=list(a.get('usou') or []) if hoje else [], insiste=bool(hoje and a.get('insiste')), par=a.get('par', 0), diz=[])


def _uma(b, k):
    """o de uma vez por dia: ainda há? (e gasta)"""
    if k not in b['fx'] or k in b['usou']: return False
    b['usou'].append(k); return True


def treino(b):
    """os blocos que este conta para a mão: a Mão que Aprende conta 3 a cada 2"""
    if 'mao_que_aprende' not in b['fx']: return 1
    b['par'] = 1 - b['par']; return 1 if b['par'] else 2


def soma(b): return O.COLETA_FX['insistencia'] if 'insistencia' in b['fx'] and b['insiste'] else 0


def bate(b, rola):
    """o teste do bloco: `rola()` rola uma vez e devolve o registro. Devolve (os registros, a margem que vale)"""
    if soma(b): b['diz'].append(f"Insistência: o bloco de antes falhou, e este leva +{soma(b)}.")
    R = [rola()]; m = R[0]['total'] - R[0]['contra']
    if m < 0 and b['n'] == 1 and _uma(b, 'golpe_certo'): m = 0; b['diz'].append('Golpe Certo: o primeiro bloco do dia passa assim mesmo.')
    elif m < 0 and _uma(b, 'segunda_batida'): b['diz'].append('Segunda Batida: o teste que falhou se refaz.'); R.append(rola()); m = R[1]['total'] - R[1]['contra']
    b['insiste'] = m < 0
    return R, m


def rende(b, bem, m, q, ha, tem_de):
    """depois do teste: {tira: as unidades desta matéria que saem do ermo, carga: {matéria: o que entra na carga}, ermo: {matéria: o que sai do ermo}}. `q`: o que o bloco rendeu até
    aqui (com a classe e a sorte); `ha`: o que há no ermo; `tem_de(bem)`: quanto o ermo tem de outra matéria"""
    if q > 0 and ha > q and m >= O.COLETA_FX['veio_farto'] and _uma(b, 'veio_farto'): q += 1; b['diz'].append('Veio Farto: 1 a mais.')
    carga = {bem: q} if q > 0 else {}; ermo = dict(carga)
    if q > 0:
        nome, cat = M.le_materia(bem)
        baixo = f'{nome}:{cat - 1}'
        if cat > 0 and tem_de(baixo) >= 1 and _uma(b, 'veio_irmao'): carga[baixo] = ermo[baixo] = 1; b['diz'].append('Veio Irmão: veio junto 1 da categoria de baixo.')
        if cat < M.MATERIA_ATE and _uma(b, 'sangue_da_terra'):
            carga[bem] -= 1; carga[f'{nome}:{cat + 1}'] = 1; b['diz'].append('Sangue da Terra: 1 unidade saiu da categoria de cima.')
            if not carga[bem]: carga.pop(bem)
        if _uma(b, 'veio_vivo'): ermo.pop(bem); b['diz'].append('Veio Vivo: o que saiu não faz falta ao veio.')
    return dict(q=q, carga=carga, ermo=ermo)


def acaso(b, chance):
    """a chance do bicho neste bloco: a Terra Calma (os dois primeiros do dia) e o Passo Manso"""
    if 'terra_calma' in b['fx'] and b['n'] <= O.COLETA_FX['terra_calma']: return 0
    return chance * (O.COLETA_FX['passo_manso'] if 'passo_manso' in b['fx'] else 1)


def caderno(b): return {k: b[k] for k in ('dia', 'n', 'usou', 'insiste', 'par')}
def marca(b, pid): return [['pessoa', pid, 'marca.coleta_fx', 'poe', caderno(b)]] if b['fx'] else []
