"""fila.py — MOTOR 10, A ETAPA DA VARIEDADE: A FILA DAS NOVIDADES. Uma coisa nova por vez, para o mundo não despejar tudo no jogador (o contrato, seção 8).

  fila.vez(E, area, miuda=False)        True se já dá para abrir uma novidade. GRANDE: 7 dias desde a última grande e a caixa com menos de 5 pedidos. MIÚDA (boato, espécie comum,
                                        achado): 3 dias desde a última miúda, e nunca no dia de uma grande
  fila.marca_ef(E, area, k, miuda)      o efeito que ocupa a vez: vai no MESMO evento que abre a novidade
  fila.espera_ef(E, area, miuda)        quem quer a vez e não pode agora chama isto todo dia: fica na espera, e quem espera há mais tempo passa na frente (some quem parou de querer)
O que o jogador provoca não espera fila nenhuma."""
DIAS = 7; DIAS_MIUDA = 3; CAIXA = 5; SUMIU = 7; RENOVA = 4
CHAVE = 'variedade/ultima'; CHAVE_MIUDA = 'variedade/miuda'


def _chave(miuda): return CHAVE_MIUDA if miuda else CHAVE
def _r(E, miuda=False): return (E['mundo'].get('oculto') or {}).get(_chave(miuda)) or {}


def _vivos(r, d):
    """{área: dia em que entrou na espera} de quem ainda quer"""
    return {a: x[0] for a, x in (r.get('espera') or {}).items() if d - x[1] <= SUMIU}


def vez(E, area, miuda=False):
    r = _r(E, miuda); d = E['relogio']['dia']
    if r.get('dia') is not None and d - r['dia'] < (DIAS_MIUDA if miuda else DIAS): return False
    if miuda:
        if _r(E).get('dia') == d: return False
    else:
        import caixa
        if len(caixa.abertos(E)) >= CAIXA: return False
    L = _vivos(r, d); eu = L.pop(area, d + 1)
    return not any(q < eu for q in L.values())


def espera_ef(E, area, miuda=False):
    r = _r(E, miuda); d = E['relogio']['dia']; L = {a: list(x) for a, x in (r.get('espera') or {}).items() if d - x[1] <= SUMIU}
    if area in L and d - L[area][1] < RENOVA: return []
    L[area] = [L[area][0] if area in L else d, d]; return [['mundo', 'oculto', _chave(miuda), 'poe', dict(r, espera=L)]]


def marca_ef(E, area, k, miuda=False):
    r = _r(E, miuda); d = E['relogio']['dia']
    L = {a: x for a, x in (r.get('espera') or {}).items() if a != area and d - x[1] <= SUMIU}
    return [['mundo', 'oculto', _chave(miuda), 'poe', dict(dia=d, area=area, k=k, espera=L)]]


def lua(dia):
    """a lua do mundo: 'cheia' a cada 28 dias, 'nova' catorze dias depois, senão ''. A única conta de lua do motor: E ou o número do dia"""
    d = dia['relogio']['dia'] if isinstance(dia, dict) else dia
    return {0: 'cheia', 14: 'nova'}.get(d % 28, '')
