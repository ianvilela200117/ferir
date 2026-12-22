# MOTOR 10 — AS HABILIDADES ÚNICAS DA GENTE (a etapa 310, a parte 10): a fala, o preço, a cura, a manha, o sono, o estudo, a magia de fora da luta. O núcleo é o unica.py; os números, dados/unicas.
"""AS PORTAS que o fala.py, o mercado.py, o manha.py, o corpo.py, o ato.py, o alquimia.py (beber) e o magia_mundo.py chamam. Quem não tem classe passa por elas sem mudar nada (o unica.mod
devolve 0). Quem faz uma única daqui registra a função: a que se usa por comando (`python3 unica.py usa CHAVE [alvo=...]`), `@unica.faz('pecado_contado')` `def _f(E, pid, k, n, **x)` → o texto à
mesa (ela mesma aplica o evento, com os efeitos do unica.gasta no MESMO evento); a passiva, `@unica.passiva('cara_briga', 'fala')` `def _f(E, p, n, **x)` → o que soma. O uso pequeno NA LUTA
(luta_numeros) é `@unica.faz(chave, onde='luta')`: a forma é a do unica_luta.py."""
import unica


def _p(E, pid): return E['gente'].get(pid) or {}


# ---------- A FALA (fala.py) ----------
def fala(E, p, o, jeito, degrau, caminho=None, ameaca=False):
    """[(o que a mesa lê, quanto)] do que as passivas somam neste pedido (o: quem ouve, ou None)"""
    v = unica.mod(E, p, 'fala', com=o, jeito=jeito, degrau=degrau, caminho=caminho, ameaca=ameaca); return [('a classe', v)] if v else []
def ofende(E, p, jeito, margem): return True                   # o pedido que falhou ofende? (False: a classe segura; só diz "não")
def falou(E, pid, ouvinte, c, fx, ef): return ''               # (fala.pede) antes do evento: fx é 'bem', 'preco', 'nao' ou 'ofende' → o que a mesa lê a mais


# ---------- O PREÇO (mercado.py): entra DENTRO do teto da casa, e com outro bônus de preço vale o maior ----------
def parte(E, pid, it=None, lid=None, bem=None): return unica.mod(E, _p(E, pid), 'venda', it=it, lid=lid, bem=bem)      # os pontos a mais na parte que a loja paga (a peça `it`, ou o bem)
def compra(E, pid): return unica.mod(E, _p(E, pid), 'compra')  # a fração a menos no que ele paga à loja
def vendeu(E, pid, o_que, prata, ef): return ''                # (mercado.vender, vender_cesta, vender_peca) antes do evento da venda: o_que é o bem, a cesta {bem: quanto} ou a peça (dict) → o que a mesa lê a mais


# ---------- A MANHA (manha.py) ----------
def manha(E, p, teste, **x): return unica.mod(E, p, 'escondido' if teste == 'escondido' else 'achar' if teste == 'achar' else 'notar' if teste in ('atencao', 'escutar') else teste, teste=teste, **x)


def falhou(E, pid, teste, r): return r                         # (manha.testa) o teste do ladino falhou ('falhou_o_teste'): o r de agora (outro, se ele o rola de novo)
def armadilha(E, pid, a, atr, contra, linhas, ef): return False      # (masmorra._dispara) a armadilha pegou ('armadilha'): True, escapou afinal; `linhas` é o que a mesa lê, `ef` o evento dela


# ---------- A CURA, O SONO E O REPOUSO (corpo.py, ato.py, alquimia.beber, magia_mundo.tratar) ----------
def bloco(E, pid, esforco, dorme): return []                   # (corpo.bloco) os efeitos de UM bloco no corpo: o sono, o esforço
def dias_ferida(p, f, dias): return max(1, dias * (unica.mod(None, p, 'ferida_leve', f=f) or 1)) if not f.get('grave') else dias      # os dias de repouso que esta ferida pede
def repousa(E, pid, dias): return dias                         # (corpo.virada) quanto o dia que acaba vale de repouso às feridas dele: 1 ou 0 pela regra (0: lutou, passou no ermo, dois blocos pesados)
def trata(E, pid, q): return unica.mod(E, _p(E, pid), 'repouso', em=q)      # os dias de repouso a mais do tratamento
def doses(E, pid, q): return 1 if unica.mod(E, _p(E, pid), 'doses_dia', em=q) else 0      # a dose a mais que o corpo aguenta de quem a preparou
def bebeu(E, pid, q, pocao, cat, ef): return ''                # (alquimia.beber) antes do evento


# ---------- A MAGIA DE FORA DA LUTA E O ESTUDO (magia_mundo.py) ----------
def mana(E, p, f, custo): return max(1, custo - unica.mod(E, p, 'mana_menos', feitico=f)) if custo else custo      # a Mana que o feitiço custa fora da luta (nunca menos de 1)
def estudo(E, pid, t, blocos): return blocos                   # os blocos que o feitiço pede
def divida(E, pid, passou, limite): return False               # a dívida passou do limite nesta virada: True, espera (ainda não vira maldição)
def virada(E): return None                                     # o dia virou (o prazo que venceu, a promessa quebrada): aplica os eventos dela
