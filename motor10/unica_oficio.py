# MOTOR 10 — AS HABILIDADES ÚNICAS DO OFÍCIO (a etapa 310, a parte 10): a obra, a coleta, o rastro, a viagem, o encanto, a alquimia. O núcleo é o unica.py; os números, dados/unicas.
"""AS PORTAS que o oficio.py, o encanto.py, o alquimia.py, o caca.py e o viagem.py chamam. Quem não tem classe passa por elas sem mudar nada (o unica.mod devolve 0).
Quem faz uma única daqui registra a função: a que se usa por comando (`python3 unica.py usa CHAVE [alvo=...]`), `@unica.faz('fio_assentado')` `def _f(E, pid, k, n, **x)` → o texto à mesa (ela
mesma aplica o evento, com os efeitos do unica.gasta no MESMO evento); a que fica à espera de uma porta (a obra que fecha, o rastro que passa) arma-se na marca.unica_obra... do domínio e
responde aqui; a passiva, `@unica.passiva('fogo_certo', 'prumo')` `def _f(E, p, n, **x)` → o que soma. O uso pequeno NA LUTA (luta_numeros) é `@unica.faz(chave, onde='luta')`: a forma é a do unica_luta.py."""
import unica


def _p(E, pid): return E['gente'].get(pid) or {}


# ---------- A OBRA (oficio.py) ----------
def valor(E, pid, oficio, c):
    """(o oficio.valor, a conta dos quatro dados pronta) o prumo das passivas entra no prumo da obra, dentro do teto de todas as fontes; nunca na soma nem na categoria"""
    pr = unica.mod(E, _p(E, pid), 'prumo', oficio=oficio, c=c)
    if pr:
        import tabelas_oficio as O
        c['fx'] = dict(c['fx'], prumo=min(O.PRUMO_MAX, c['fx']['prumo'] + pr)); c['unica_prumo'] = pr
    return c


def soma(E, pid, oficio, cat): return 0                       # o que soma no TESTE DE PASSAR (o ajuste, o encanto, a leva: oficio.conta)
def dados(E, o, c, rola): return rola()                       # (o oficio._remata_valor) os quatro dados: `rola()` os rola, uma vez. Quem mexe neles para a obra com eles à vista: guarda-os na obra e sai antes do evento
def nasce(E, o, c, r, it, ef): return ''                      # (idem) a obra fechou, antes do evento: `it` é a peça (None: perdeu-se), `ef` os efeitos (mudam-se aqui) → o que a mesa lê a mais
def conserto(E, pid, oficio, por_bloco): return max(por_bloco, unica.mod(E, _p(E, pid), 'conserto', oficio=oficio))      # os pontos por bloco de conserto: vale a melhor fonte


# ---------- O ENCANTO E A ALQUIMIA ----------
def gravacao(E, pid, grau, mat, blocos): return mat, blocos    # (encanto.gravar) a essência {bem: quanto} e os blocos que esta gravação pede
def gravou(E, o, k, r, fim, ef): return ''                     # (encanto.remata) antes do evento: fim é 'acertou', 'abaixo', 'perdeu' ou 'maldita'
def doses(E, pid, pocao, cat, n): return n + unica.mod(E, _p(E, pid), 'doses', pocao=pocao, cat=cat)      # (alquimia.remata) quantas doses a leva que passou rende
def leva(E, o, k, r, fim, ef): return ''                       # (alquimia.remata) antes do evento (a matéria que volta da leva perdida: o gancho 'materia_volta')


# ---------- O ERMO (caca.py) ----------
def rastro(E, p, **x): return unica.mod(E, p, 'rastro', **x)   # o que soma no teste do rastro (x: escuro=, alvo=, sangue=)
def tira(E, p, bem): return 0                                  # o que soma no teste da coleta
def rendeu(E, pid, tq, bem, q, ha): return max(0, min(ha - q, unica.mod(E, _p(E, tq), 'coleta', bem=bem))) if q > 0 else 0      # as unidades a mais do bloco de coleta que passou (o que o ermo ainda tem)
def carcaca(E, leva, esp, bens): return bens                   # {bem: quanto} de todas as carcaças da luta de caça, antes de repartir
def acha(E, pid, enc, ermo): return enc                        # o encontro que o bloco deu (o que o rastro achou, ou o que achou o caçador)
def surpresa(E, pid, surp, **x): return None if surp == 'A' and unica.mod(E, _p(E, pid), 'surpresa', **x) else surp      # quem perde o primeiro turno ('A': os de casa)
def ermo(E, pid, s): return s                                  # (caca._abre) a saída que abre: o registro dela
def acaso(E, pid, chance, onde): return chance * (1 - unica.mod(E, _p(E, pid), 'encontro', onde=onde)) if chance else chance      # a chance do encontro ruim deste bloco (no ermo, na estrada)


# ---------- A ESTRADA (viagem.py) ----------
def parte(E, pid, v): return v                                 # (viagem.ir) a viagem que abre: o registro dela
def noite(E, pid, vezes):
    """o quanto a noite multiplica o encontro da estrada: a passiva que anda de noite tira a parte dela"""
    pena = unica.mod(E, _p(E, pid), 'escuro_estrada'); return vezes if not pena else 1 + (vezes - 1) * max(0, 1 - pena)
def pedagio(E, pid, taxa): return max(1, round(taxa * (1 - unica.mod(E, _p(E, pid), 'pedagio')))) if taxa else taxa
def chega(E, pid, v, ef): return ''                            # (viagem.chega) antes do evento da chegada
