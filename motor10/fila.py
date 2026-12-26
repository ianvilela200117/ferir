"""fila.py — MOTOR 10, A ETAPA DA VARIEDADE: A FILA DAS NOVIDADES. Uma coisa nova por vez, para o mundo não despejar tudo no jogador (o contrato, seção 8).

  fila.vez(E, area)            True se já dá para abrir uma novidade grande (7 dias desde a última, de qualquer área, e a caixa com menos de 5 pedidos)
  fila.marca_ef(E, area, k)    o efeito que ocupa a vez: vai no MESMO evento que abre a novidade
Quem abriu a última não abre a próxima enquanto outra área estiver esperando (`espera_ef`): a vez roda. A espera caduca em 28 dias."""
DIAS = 7; CAIXA = 5; CADUCA = 28; CHAVE = 'variedade/ultima'


def _r(E): return (E['mundo'].get('oculto') or {}).get(CHAVE) or {}


def vez(E, area):
    r = _r(E); d = E['relogio']['dia']
    if r.get('dia') is not None and d - r['dia'] < DIAS: return False
    import caixa
    if len(caixa.abertos(E)) >= CAIXA: return False
    return not (r.get('area') == area and any(a != area and d - q <= CADUCA for a, q in (r.get('espera') or {}).items()))


def espera_ef(E, area):
    """quem quer a vez e não pode agora: entra na espera (um efeito, ou nada se já está)"""
    r = _r(E); L = dict(r.get('espera') or {}); d = E['relogio']['dia']
    if area in L and d - L[area] <= CADUCA: return []
    L[area] = d; return [['mundo', 'oculto', CHAVE, 'poe', dict(r, espera=L)]]


def marca_ef(E, area, k):
    r = _r(E); d = E['relogio']['dia']
    L = {a: q for a, q in (r.get('espera') or {}).items() if a != area and d - q <= CADUCA}
    return [['mundo', 'oculto', CHAVE, 'poe', dict(dia=d, area=area, k=k, espera=L)]]


def lua(dia):
    """a lua do mundo: 'cheia' a cada 28 dias, 'nova' catorze dias depois, senão ''. A única conta de lua do motor: E ou o número do dia"""
    d = dia['relogio']['dia'] if isinstance(dia, dict) else dia
    return {0: 'cheia', 14: 'nova'}.get(d % 28, '')
