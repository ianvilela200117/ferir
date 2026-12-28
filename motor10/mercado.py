#!/usr/bin/env python3
"""mercado.py — MOTOR 10: O MERCADO. O preço sai do estoque, e toda compra mexe nele, a do jogador também.
O lugar tem prata contada: loja sem prata não compra. Tudo por evento (`compra`, `venda`, `producao`, `consumo`); os números moram no tabelas_mercado.py.

  O PREÇO de um bem: base × √(alvo ÷ estoque), entre 0,4 e 3 vezes a base. O alvo são tantos dias de consumo do povo do lugar.
    Um lote é pago unidade a unidade (cada uma já mexe no preço da seguinte): o preço do lote é o mesmo de uma vez ou aos poucos. O troco, não:
    quem compra ou vende aos poucos paga o arredondamento a cada vez.
    Comprar custa 10% a mais. A loja paga 60% do preço, e 5 pontos a mais por grau de comércio de quem vende (até 80%).
    A prata é inteira: a compra arredonda para cima, a venda para baixo (a cesta de vários bens arredonda uma vez só). Comprar e vender de volta sempre perde.
    A FOLGA DA LOJA: com o Carisma, os nós e as únicas de quem vende, a loja nunca lhe paga mais do que o menor preço que cobraria DELE (a Astúcia, os nós e o regateio da compra), menos 5 pontos.
  A PRATA NÃO NASCE NEM SOME: passa do bolso da pessoa (moedas) para o estoque do lugar (estoque.prata) e de volta. Loja sem prata recusa a compra.
  AS PEÇAS DA LOJA são itens do Livro de Itens com "onde" no lugar, sem dono e que não estão SOLTOS (caídos no chão), até o Épico. Valem o preço da categoria
    (30 a Comum, vezes 6 por categoria: é o da espada. A ARMA VALE PELA MATÉRIA QUE LEVA: a adaga, de 1 de metal, um terço; o montante, de 5, cinco terços.
    A armadura, na proporção do que cobre: o elmo vale um quarto) menos o conserto que pedem (2% por ponto gasto); quebrada, a sucata (10%); sob medida, uma categoria abaixo.
    A loja pede o valor; PELAS PEÇAS PAGA MENOS QUE PELOS BENS: 40% do valor, e 5 pontos a mais por grau de comércio de quem vende (até 60%);
    e 20% a menos por cada peça igual (tipo, família ou material, categoria) que já tem na prateleira.
    O BALCÃO (Dia 310): cada peça que a loja compra ocupa lugares do balcão dela (lugar.balcao: a obra nova, de autor vivo, a Comum 1, a Incomum 2, a Rara 4, a Épica 8; a achada, tomada ou antiga, 1), e por lugar ocupado ela paga 30% a menos
    pela seguinte, seja qual for; o tempo desocupa um lugar a cada 7 (capital), 8 (cidade), 10 (vila) ou 14 dias (aldeia, posto). UMA PEÇA SÓ, na loja que não a tem e de balcão livre,
    rende sempre a parte inteira: a regra pesa na repetição. O que o povo do lugar faz para a prateleira não ocupa o balcão. A mesa diz o balcão antes da venda.
    A peça que está EM USO não se vende: guarda-se antes (`ato.py tirar ITEM`).
  A MAGIA NO MERCADO (etapa da magia): as POÇÕES do Comum ao Raro são bens como os outros ("cura:0", "antídoto:1"), com preço pelo estoque e o povo que gasta;
    a peçonha (matéria) e a água benta também. O VENENO DE LÂMINA a loja não negocia: é crime nas vilas (quem vende é a bruxa). O "vender tudo" não leva as poções
    nem a água benta (são de usar: venda pelo nome). O FOCO, o AMULETO e o ESCRITO a loja negocia como peça (40% do valor, mais a mão de comércio; ocupam
    o balcão como as armas). O elixir (a poção do Épico para cima) não tem loja. A parte da magia de um mercado abre-se à parte (`mercado.py magia`).
  A DESCIDA NO MERCADO (etapa 4b): a TOCHA é bem como os outros (1 de prata de base; o povo a gasta), e a GAZUA a loja negocia como peça (vale pela matéria, a da adaga:
    Comum 10; paga-se 40%, mais a mão de comércio). A CHAVE a loja não compra nem vende. A parte da masmorra de um mercado abre-se à parte (`mercado.py masmorra`):
    a tocha no alvo, com a produção no consumo, e a gazua na prateleira. O "vender tudo" não leva a tocha (é de usar: venda pelo nome).
  A FEIRA RARA (etapa do Dia 310): a capital e as cidades têm à venda um pouco da matéria Rara (metal, couro, osso, madeira, erva), que as caravanas trazem menos do que o povo de lá
    gasta: o estoque se assenta em ~30% do alvo (~10 de metal na capital, 3 a 5 nas cidades) e o preço em ~1,8 da base (o metal a ~200). Nenhum outro lugar a tem. Abre-se à parte (`mercado.py rara`).
  A VIRADA DO DIA, em cada lugar com povo: o lugar produz (tudo acompanha o preço: falta, produz mais; sobra, menos; e a colheita, além disso, segue a estação)
    e o povo consome. A prata não mexe.
  LUGAR SEM POVO (sem o campo `pop`) NÃO TEM MERCADO: ali não se compra, não se vende, e a virada não faz nada.
  Negociar não gasta bloco (como comer).

Uso (o personagem do jogador, ou quem=ID):
  python3 mercado.py ver                          os preços daqui, a prateleira, o que você carrega e quanto a loja paga
  python3 mercado.py preco BEM [N] | preco ITEM   quanto custam N e quanto a loja paga por N (ou pela peça), sem negociar nada
  python3 mercado.py comprar BEM N                compra N de um bem (comida, lenha, sal, metal:0, couro:1 ...)
  python3 mercado.py vender BEM N|tudo            vende N de um bem que você carrega
  python3 mercado.py vender tudo                  vende, num negócio só, tudo o que você carrega e a loja negocia (a prata arredonda uma vez)
  python3 mercado.py comprar ITEM                 compra uma peça da prateleira (o id dela no Livro de Itens: i0007)
  python3 mercado.py vender ITEM                  vende uma peça sua à loja
  python3 mercado.py funda POVO ["como foi"]      o Mestre abre um mercado onde a pessoa está: o povo, a produção, o estoque no alvo, a prateleira e a prata
  python3 mercado.py magia ["como foi"]           o Mestre abre a parte da magia do mercado onde a pessoa está: as poções que a botica dali faz (e a água benta, se há
                                                  santuário), no alvo; e na prateleira, amuletos, focos e um escrito
  python3 mercado.py masmorra ["como foi"]        (etapa 4b) o Mestre abre a parte da masmorra do mercado onde a pessoa está: a tocha no alvo (o povo a gasta) e a gazua na prateleira
  python3 mercado.py rara ["como foi"]            (etapa do Dia 310) o Mestre abre a feira rara onde a pessoa está (só capital e cidade): um pouco de matéria Rara, cara, e a reposição pequena
BEM: comida lenha carvão sal pano remédio ferramenta · a matéria, com a categoria: metal:0 couro:1 osso:2 madeira:0 erva:1 peçonha:1 (0 Comum, 1 Incomum, 2 Raro)
     · as poções, com a categoria (até 2): cura:0 antídoto:0 mana:0 guarda:0 fúria:0 vigília:0 quebra-maldição:0 · água benta · tocha
     · o nome por extenso também serve, sem aspas: `mercado.py comprar poção de cura Comum` (compra 1), `mercado.py vender 3 couro Comum`
"""
import math, sys
import tabelas as T
import tabelas_mundo as M
import tabelas_mercado as C
import tabelas_talento as TT
import estado, corpo, talento
import ganchos as G      # (variedade)
from itens import item, rotulo

PECAS = ('arma', 'armadura', 'escudo')
LOJA_PECAS = PECAS + C.PECAS_MAGIA + C.PECAS_LADINO         # o que a loja negocia como peça (etapa da magia: mais o foco, o amuleto e o escrito; etapa 4b: a gazua)
FEM = ['Comum', 'Incomum', 'Rara', 'Épica', 'Única', 'Lendária', 'Mítica', 'Primordial']       # a categoria, quando o nome que vem antes é feminino


# ---------- dizer ----------
def _n(x, casas=2): return f'{x:.{casas}f}'.replace('.', ',')           # 1,17
def _m(n): return f'{n:,}'.replace(',', '.') if isinstance(n, int) else _n(n, 1)        # 26.400
def _em(E, lid): l = E['lugares'][lid]; return l.get('em', 'em ' + l['nome'])


def nome_bem(bem, p=None):      # (variedade)
    """o nome de um bem para a mesa: 'metal:1' → 'metal Incomum'; 'madeira:2' → 'madeira Rara'; 'comida' → 'comida'; a poção, 'cura:0' → 'poção de cura Comum' (o nome do estado)"""
    return estado.nome_bem(bem, p)      # (variedade)


# ---------- ler: o povo, o alvo, o preço ----------
def _vivo(E, pid): p = estado.presente(E, pid, 'negociar na vila'); __import__('unica_gente').porta(E, pid, p['lugar']) if p.get('marca') else None; return p        # vivo e no lugar onde mora: quem saiu para o ermo não compra nem vende


def povo(E, lid):
    """quanta gente o lugar tem (lugar.pop), ou 0: lugar sem povo não tem mercado"""
    v = E['lugares'][lid].get('pop')
    return v if isinstance(v, (int, float)) and not isinstance(v, bool) and v > 0 else 0


def tem_mercado(E, lid): return povo(E, lid) > 0
def mao(p): m = p.get('maestria'); return m.get('comércio', 0) if isinstance(m, dict) else 0              # a maestria de comércio (0 a 8)
def _dom(p, vista): return TT.DOM_COMERCIO.get(talento.dom_visto(p, 'comércio') if vista else talento.dom(p, 'comércio'), 0)       # o dom do comércio (etapa da magia): a mesa só vê o que a pessoa já viu
def parte(p, vista=False): return min(C.parte(8), C.parte(mao(p)) + _dom(p, vista))                       # a fração do preço que a loja paga a esta pessoa (o dom soma, sem passar do teto)
def parte_peca(p, vista=False): return min(C.parte_peca(8), C.parte_peca(mao(p)) + _dom(p, vista))         # a fração do valor de uma PEÇA que a loja paga a esta pessoa (menos que pelos bens)
def caixa(E, lid): return E['lugares'][lid]['estoque'].get('prata', 0)                                    # a prata do lugar


def _primeira(E, pid):
    """(a parte 2, fase 3) o VÍCIO DA PRIMEIRA VENDA (comércio): +1 ponto no que a loja paga, na primeira venda do dia (marca.usos.primeira_venda)"""
    import dons
    p = E['gente'][pid]
    return dons.TD.PRIMEIRA_VENDA if dons.tem_vicio(p, 'primeira_venda') and dons.usos_hoje(E, p, 'primeira_venda') == 0 else 0.0


def _vendeu(E, pid, ja=()):
    """os efeitos da venda nos dons: a primeira venda do dia gasta (só de quem tem o vício)"""
    import dons
    return dons.gasta(E, pid, 'primeira_venda', ja=ja) if dons.tem_vicio(E['gente'][pid], 'primeira_venda') else []


def parte_de(E, pid, vista=False):
    """a fração do preço que a loja paga a esta pessoa pelos bens, com o vício da primeira venda (no teto de hoje)"""
    p = E['gente'][pid]; import unica_gente; pv = _primeira(E, pid) + unica_gente.parte(E, pid) - unica_gente.balcao(E, pid)      # (a etapa 310, a parte 10) as únicas
    return max(0, min(C.parte(8), parte(p, vista) + pv)) if pv else parte(p, vista)      # (variedade) max(0: a má fala dele nunca faz a loja cobrar para levar


def parte_peca_de(E, pid, it, lid=None, vista=False):
    """a fração do valor desta PEÇA que a loja deste lugar paga a esta pessoa, com os dons (fase 3): a alcunha de ofício que chegou aqui e o Nome de Praça (nas peças
    da própria forja), o Olho de Liga (em todas: −2,5), a primeira venda do dia (+1); sem passar do teto de hoje"""
    import dons
    p = E['gente'][pid]; lid = lid or p['lugar']
    dn = dons.loja_paga(E, pid, lid, propria=it.get('feito_por') == pid, vista=vista) + _primeira(E, pid) + __import__('unica_gente').parte(E, pid, it, lid)      # (a etapa 310, a parte 10) as únicas
    return max(0, min(C.parte_peca(8), parte_peca(p, vista) + dn)) if dn else parte_peca(p, vista)      # (variedade) max(0


def carisma(E, pid):
    """(a etapa dos atributos) o Carisma na venda: a fração a mais (ou a menos) do que a loja paga (1% a cada 5 acima de 50, até +10%; abaixo de 50, até −5%). A prata sai da caixa
    da loja: nunca nasce, e a loja sem prata não paga"""
    import atributos, tabelas_atributos as TA
    import arvore                                           # (a build) o preço de venda dos nós (a Banca Cheia...): prata da caixa da loja, nunca nova
    return TA.venda(atributos.le(E, E['gente'][pid], 'Carisma')) + arvore.mod(E['gente'][pid], 'venda') if pid in E['gente'] else 0.0


def compra_vezes(E, pid):
    """(a etapa dos atributos) a Astúcia na compra: os 10% a mais da loja caem 1% a cada 5 acima de 50 (até 0%): quantas vezes o preço do dia se paga"""
    import atributos, tabelas_atributos as TA
    if pid not in E['gente']: return C.COMPRA
    m = TA.compra(atributos.le(E, E['gente'][pid], 'Astúcia'), C.COMPRA - 1)
    import arvore                                           # (a build) o desconto dos nós (o Olho de Compra...), até 10% abaixo do preço do dia
    v = C.COMPRA if m >= C.COMPRA - 1 else 1 + m
    import povos                                            # (o Dia 310) a loja cobra mais do meio-orc
    return max(0.9, v - max(arvore.mod(E['gente'][pid], 'compra'), __import__('unica_gente').compra(E, pid))) + povos.mod(E['gente'][pid], 'preco') + __import__('unica_gente').balcao(E, pid)      # (a parte 10) o mercador que tem a sua única puxa o balcão


def _com_regateio(cv, ps=None):
    """quantas vezes o preço do dia a loja cobra com `ps` passos de regateio (None: todos): 5 pontos a menos por passo (até 2), nunca abaixo do preço do dia; quem já compra abaixo dele
    (a Astúcia, os nós) não paga mais por regatear"""
    import tabelas_habilidades as HT
    return min(cv, max(1.0, cv - HT.PASSO_PRECO * (HT.PASSOS_COMPRA if ps is None else min(ps, HT.PASSOS_COMPRA))))


def teto_venda(E, pid):
    """(o conserto da prata) A FOLGA DA LOJA: quantas vezes o preço do dia a loja paga, no máximo, a esta pessoa pelos bens: o menor preço que ela cobraria DELA hoje (a Astúcia, os nós da compra,
    a única, e o regateio inteiro), menos a folga (tabelas_mercado.FOLGA). O que a loja paga na venda nunca alcança o que ela cobra na compra: comprar e vender de volta sempre perde, com qualquer ficha"""
    return _com_regateio(compra_vezes(E, pid)) - C.FOLGA


def _vezes(E, pid, pt, ca):
    """a parte que a loja paga (`pt`) e o Carisma (`ca`) DENTRO da folga da loja: (a parte, o Carisma, e `segura`: quantas vezes a parte dele cabe no teto da venda dele, para a venda de preço seguro).
    Cabendo, voltam como vieram (a conta de sempre, dígito por dígito); passando, a venda inteira vale o teto"""
    t = teto_venda(E, pid); v = pt * (1 + ca)
    return (pt, ca, t / v if v > 0 else 1.0) if v <= t else (t, 0.0, 1.0)


def _passos(E, pid, alvo):
    """(a parte 2, fase 2) os passos do regateio ganho hoje nesta loja para este alvo (fala.py regateia): 0 se nenhum"""
    import fala
    return fala.passos(E, pid, alvo)
def prata_do_mundo(E): return sum(p['moedas'] for p in E['gente'].values()) + sum((l.get('estoque') or {}).get('prata', 0) for l in E['lugares'].values()) + estado.nas_arcas(E)      # gente mais lugares: a conta que tem de fechar · (variedade) nas_arcas


def _loja(E, lid):
    l = E['lugares'][lid]
    if not tem_mercado(E, lid): sys.exit(f"{l['nome']} não tem mercado (lugar sem povo contado): aqui não se compra nem se vende")
    return l


def _base(bem, E=None, pid=None):      # (variedade)
    b = C.base(bem)
    if (x := _sem_preco(E, pid, bem)): sys.exit(x + '. Nada mudou.')      # (variedade)
    if M.le_materia(bem)[0] in C.CRIME: sys.exit(f'a loja não negocia {estado.nome_bem(bem)}: é crime nas vilas (quem vende é a bruxa, de pessoa a pessoa)')
    if b is None: sys.exit(f'a loja não negocia "{bem}" (negocia: {", ".join(C.BASE)}; e a matéria com a categoria, de 0 a {M.MATERIA_ATE}: {", ".join(n + ":0" for n in C.BASE_MATERIA)})')
    return b


def _sem_preco(E, pid, bem):
    """(variedade) a matéria de nome que o jogador não sabe de que categoria é: a loja não lhe põe preço (materiais.sem_preco, a recusa), ou None"""
    return estado.da_etapa('materiais').sem_preco(E, pid, bem) if E is not None and G.vale(E) else None


def alvo(E, lid, bem):
    """o estoque que o lugar quer ter deste bem: tantos dias do consumo do povo dele"""
    return max(C.ALVO_MIN, C.alvo_dias(bem) * povo(E, lid) * C.consumo(bem))


def fator_de(alvo_, estoque):
    """√(alvo ÷ estoque), entre 0,4 e 3: quantas vezes a base o bem vale"""
    if estoque <= 0: return C.FATOR_MAX
    return max(C.FATOR_MIN, min(C.FATOR_MAX, math.sqrt(alvo_ / estoque)))


def fator(E, lid, bem): return fator_de(alvo(E, lid, bem), E['lugares'][lid]['estoque'].get(bem, 0))
def vezes_hoje(E, lid, bem):      # (variedade)
    """quantas vezes a base o preço do dia está valendo, com tudo o que o mexe (a loja, o reino, o boato, o saque): é o que as telas mostram. A produção segue só a loja: `fator`"""
    b = C.base(bem); return preco(E, lid, bem) / b if b and G.vale(E) else fator(E, lid, bem)
def preco(E, lid, bem):
    """o preço do dia de UMA unidade (sem os 10% da compra nem o desconto da venda), ou None se a loja não negocia isto"""
    b = C.base(bem); return None if b is None else G.passa('materia.preco', b * fator(E, lid, bem), E, lid, bem)      # (variedade)


def refeicao(E, lid):
    """o que valeria UMA refeição servida no lugar, hoje: o preço do dia da comida, em prata inteira (a mais perto; nunca menos que 1). Lugar sem mercado: o preço fixo.
    NINGUÉM USA AINDA: o `ato.py comer` cobra o preço fixo (tabelas_mundo.REFEICAO_PRECO). Está aqui para o dia em que a taverna seguir o celeiro."""
    if not tem_mercado(E, lid): return M.REFEICAO_PRECO
    return max(1, math.floor(preco(E, lid, 'comida') + 0.5))


def lote(E, lid, bem, n, compra=True, segura=1.0):
    """a soma dos preços de n unidades, uma a uma. Cada unidade vale o preço com o estoque no MEIO do passo dela: por isso a ida e a volta passam pelos mesmos preços.
    A VENDA DE PREÇO SEGURO (o fresco, o provado: unica_gente.VENDA['sem_fartura']): cada unidade vale o preço da PRIMEIRA, mas nunca mais do que `segura` vezes o preço dela mesma
    (o `segura` vem do _vezes: o teto da venda dele sobre a parte dele). Assim a loja nunca paga por uma unidade mais do que cobraria dele por ela, menos a folga: quem esvazia a prateleira
    para vender no preço de falta recebe o preço da curva. Sem o `segura`, a venda segue a curva de sempre."""
    b = C.base(bem); a = alvo(E, lid, bem); s = E['lugares'][lid]['estoque'].get(bem, 0); sinal = -1 if compra else 1
    if not compra and __import__('unica_gente').VENDA.get('sem_fartura'):      # (a etapa 310, a parte 10) o fresco, e o provado: o preço não cai a cada unidade desta venda (o conserto da prata: dentro da folga da loja)
        f0 = fator_de(a, s + 0.5); return _soma_lote(E, lid, bem, b, [min(f0, segura * fator_de(a, s + k + 0.5)) for k in range(int(n))])      # (variedade)
    return _soma_lote(E, lid, bem, b, [fator_de(a, s + sinal * (k + 0.5)) for k in range(int(n))])      # (variedade)


def _soma_lote(E, lid, bem, b, fs):      # (variedade)
    """(variedade) a base vezes a soma dos fatores; com alguém no ponto 'materia.preco', cada unidade passa por ele, como o preço do dia: o que a mesa diz é o que se cobra e o que se paga"""
    return sum(G.passa('materia.preco', b * f, E, lid, bem) for f in fs) if G.ha('materia.preco') and G.vale(E) else b * sum(fs)


def custa(E, lid, bem, n, pid=None):
    """quanta prata custa comprar n unidades aqui, agora (inteira, arredondada para cima); (a etapa dos atributos) com `pid`, os 10% a mais pela Astúcia de quem compra"""
    return max(1, math.ceil(round((compra_vezes(E, pid) if pid else C.COMPRA) * lote(E, lid, bem, n, compra=True), 6)))


def paga(E, pid, bem, n, lid=None, vista=False):
    """quanta prata a loja paga a esta pessoa por n unidades, agora (inteira, arredondada para baixo). `vista`: a conta que a pessoa faz (sem o dom que ela ainda não viu)"""
    p = E['gente'][pid]; pt, ca, sg = _vezes(E, pid, parte_de(E, pid, vista), carisma(E, pid))      # (a etapa dos atributos) o Carisma de quem vende: a loja paga até 10% a mais; (o conserto da prata) tudo dentro da folga da loja
    return math.floor(round(pt * lote(E, lid or p['lugar'], bem, n, compra=False, segura=sg) * (1 + ca), 6)) if ca else math.floor(round(pt * lote(E, lid or p['lugar'], bem, n, compra=False, segura=sg), 6))


def custa_regateado(E, lid, bem, n, pid, ps):
    """(a equipe, a estrada) o que n unidades custam com `ps` passos de regateio: a conta da compra e a do `preco` são a mesma"""
    return max(1, math.ceil(round(_com_regateio(compra_vezes(E, pid), ps) * lote(E, lid, bem, n, compra=True), 6)))


def paga_regateado(E, pid, bem, n, ps):
    """(a equipe, a estrada) o que a loja paga por n unidades com `ps` passos de regateio, dentro da folga da loja: a conta da venda e a do `preco` são a mesma"""
    import tabelas_habilidades as HT
    pt, ca, sg = _vezes(E, pid, min(HT.TETO_BENS, max(parte_de(E, pid), parte_de(E, pid) + HT.PASSO_PRECO * ps)), carisma(E, pid))      # (o conserto da prata) o regateio também fica dentro da folga da loja
    return math.floor(round(pt * lote(E, E['gente'][pid]['lugar'], bem, n, compra=False, segura=sg) * (1 + ca), 6))


def cabe(E, pid, bem, lid=None, conta=None):
    """quantas unidades deste bem a loja consegue pagar agora a esta pessoa (no máximo, o que ela carrega). (a equipe, acertos) pela conta da própria venda (`conta`: a do regateio), e não por uma parte sem a
    única, sem a primeira venda e sem o regateio: "hoje ela compra até 12" era recusado logo em seguida"""
    p = E['gente'][pid]; lid = lid or p['lugar']; tem = int(p.get('carga', {}).get(bem, 0))
    if C.base(bem) is None or not tem_mercado(E, lid): return 0
    conta = conta or (lambda k: paga(E, pid, bem, k, lid)); cx = caixa(E, lid)
    if conta(tem) <= cx: return tem
    a, b = 0, tem                                           # (a paga nunca desce com mais uma unidade: procura ao meio)
    while b - a > 1: m = (a + b) // 2; a, b = (m, b) if conta(m) <= cx else (a, m)
    return a


# ---------- a maestria de comércio ----------
def _treino(E, pid, prata):
    """os efeitos de um negócio na mão de quem negocia: o dia de negócio (um por dia) e o feito (um negócio grande)"""
    p = E['gente'][pid]; m = p.get('marca', {}); ef = []
    if prata >= C.NEGOCIO_MIN and m.get('negocio_dia') != E['relogio']['dia']:
        ef += [['pessoa', pid, 'treino.comércio', 'soma', 1], ['pessoa', pid, 'marca.negocio_dia', 'poe', E['relogio']['dia']]]
        import atributos, tabelas_atributos as TA            # (a etapa dos atributos) o dia de negócio treina o Carisma e a Astúcia (um por dia, não por peça)
        ef += atributos.treina(E, pid, atributos.de(TA.NEGOCIO))
    for grau, quer in sorted(C.FEITO_NEGOCIO.items()):
        if prata >= quer and m.get('feito_comércio', 0) < grau: ef.append(['pessoa', pid, 'marca.feito_comércio', 'poe', grau])
    return ef


def sobe(E, pid):
    """a maestria de comércio sobe quando os dias de negócio chegam; de Mestre para cima, só com o FEITO (um negócio grande)"""
    p = p0 = E['gente'][pid]; tem = mao(p); dias = (p.get('treino') or {}).get('comércio', 0); txt = ''; sob = ''; gns = []
    for grau in sorted(C.COMERCIO_DIAS):
        quer = talento.pede(p, 'comércio', C.COMERCIO_DIAS, grau)         # os dias vezes o talento (etapa da magia), até o teto dele
        if grau <= tem: continue
        if quer is None:
            if dias >= C.COMERCIO_DIAS[grau]: txt = f" (a mão não sobe mais em comércio: o talento para em {T.MAESTRIAS[talento.teto(p, 'comércio')]})"
            break
        if dias < quer: continue
        if grau in C.FEITO_NEGOCIO and p.get('marca', {}).get('feito_comércio', 0) < grau:
            txt = f" (tem os dias para {T.MAESTRIAS[grau]} em comércio; falta o feito: um negócio só de {_m(C.FEITO_NEGOCIO[grau])} de prata ou mais)"; break
        import nivel                                       # (a parte 2, fase 3) o grau novo é feito: a experiência, o vício do Treinado
        gn = nivel.grau_novo(E, pid, 'comércio', grau); gns += gn
        estado.aplica(E, 'treinar', [['pessoa', pid, 'maestria.comércio', 'poe', grau]] + gn, onde=p['lugar'], quem=[pid], texto=f"{p['nome']} chega a {T.MAESTRIAS[grau]} em comércio")
        p = E['gente'][pid]; tem = grau; sob += f'. MAESTRIA: {T.MAESTRIAS[grau]} em comércio'
    fr_n = __import__('nivel').frase_de(E, pid, p0, gns) if gns else ''      # (a conferência do Dia 59) os graus de uma vez: as frases juntas, e a experiência de todos numa frase só (a subida e o dom que acordou)
    return sob + (f' ({fr_n})' if fr_n else '') + txt


# ---------- comprar e vender um bem ----------
def _quantos(n):
    try: q = int(str(n).strip())
    except ValueError: q = 0
    if q < 1: sys.exit(f'diga quantas unidades, em número inteiro (1 ou mais); veio "{n}"')
    return q


def comprar(E, pid, bem, n):
    """a pessoa compra n unidades de um bem da loja do lugar onde está: a prata vai para o lugar, o bem sai do estoque e entra na carga"""
    p = _vivo(E, pid); lid = p['lugar']; l = _loja(E, lid); _base(bem, E, pid); n = _quantos(n); tem = l['estoque'].get(bem, 0)      # (variedade)
    if tem < n: sys.exit(f"{l['nome']} não tem {nome_bem(bem)} à venda" if tem < 1 else f"{l['nome']} só tem {_m(tem)} de {nome_bem(bem)} (pediu {_m(n)})")
    prata = custa(E, lid, bem, n, pid); antes = preco(E, lid, bem); ps = _passos(E, pid, bem)
    if ps:                                                  # (fase 2) o regateio: cada passo tira 5 pontos do que a loja cobra, nunca abaixo da base (os 10% de cima); (o conserto da prata) e nunca acima do que ele já pagava
        import fala
        prata = custa_regateado(E, lid, bem, n, pid, ps)
    if p['moedas'] < prata: sys.exit(f"{_m(n)} de {nome_bem(bem)} {'custa' if n == 1 else 'custam'} {_m(prata)} de prata {_em(E, lid)}; {p['nome']} tem {_m(p['moedas'])}")
    ef = [['pessoa', pid, 'moedas', 'soma', -prata], ['estoque', lid, 'prata', 'soma', prata], ['estoque', lid, bem, 'soma', -n], ['pessoa', pid, 'carga.' + bem, 'soma', n]] + _treino(E, pid, prata) + ([fala.gasta(pid)] if ps else [])
    ef += __import__('unica_gente').comprou(E, pid, lid, bem, n)      # (o conserto da prata) o Gole de Prova não vale para a dose comprada hoje nesta loja: a compra fica anotada
    txt = f"{p['nome']} compra {_m(n)} de {nome_bem(bem)} por {_m(prata)} de prata {_em(E, lid)}" + (' (o regateio valeu)' if ps else '')
    estado.aplica(E, 'compra', ef, onde=lid, quem=[pid], texto=txt); depois = preco(E, lid, bem)
    return dict(bem=bem, n=n, prata=prata, antes=antes, depois=depois, texto=f"{txt}. O preço do dia: {_n(antes)} → {_n(depois)}" + (sobe(E, pid) or '.'))


def vender(E, pid, bem, n):
    """a pessoa vende à loja n unidades de um bem que carrega (ou 'tudo'): o bem entra no estoque, a prata sai do lugar. Loja sem prata recusa."""
    p = _vivo(E, pid); lid = p['lugar']; l = _loja(E, lid); _base(bem, E, pid); tem = p.get('carga', {}).get(bem, 0)      # (variedade)
    if n == 'tudo': n = int(tem) or sys.exit(f"{p['nome']} não carrega {nome_bem(bem)}")
    n = _quantos(n)
    if tem < n: sys.exit(f"{p['nome']} carrega {_m(tem)} de {nome_bem(bem)} (quis vender {_m(n)})")
    prata = paga(E, pid, bem, n); antes = preco(E, lid, bem); cx = caixa(E, lid); ps = _passos(E, pid, bem); conta = None
    if ps:                                                  # (fase 2) o regateio: cada passo põe 5 pontos no que a loja paga, nunca acima de 80% pelos bens
        import fala
        conta = lambda q: paga_regateado(E, pid, bem, q, ps); prata = conta(n)
    if prata < 1: sys.exit(f"{_m(n)} de {nome_bem(bem)} não {'vale' if n == 1 else 'valem'} uma moeda de prata {_em(E, lid)}: junte mais para vender")
    if cx < prata:
        k = cabe(E, pid, bem, conta=conta); sys.exit(f"a loja {estado.de(E, lid)} tem {_m(cx)} de prata e não paga {_m(prata)} por {_m(n)} de {nome_bem(bem)}" + (f': hoje ela compra até {_m(k)}' if k and (conta or (lambda q: paga(E, pid, bem, q)))(k) >= 1 else ': hoje ela não compra'))
    ef = [['estoque', lid, 'prata', 'soma', -prata], ['pessoa', pid, 'moedas', 'soma', prata], ['pessoa', pid, 'carga.' + bem, 'soma', -n], ['estoque', lid, bem, 'soma', n]] + _treino(E, pid, prata) + ([fala.gasta(pid)] if ps else []) + _vendeu(E, pid)
    dom = talento.mostra(E, pid) if not ps and prata > paga(E, pid, bem, n, vista=True) else []; ef += dom      # o dom escondido pagou a mais: a pessoa vê que tem jeito
    un = __import__('unica_gente').vendeu(E, pid, bem, prata, ef)      # (a etapa 310, a parte 10) as únicas
    txt = f"{p['nome']} vende {_m(n)} de {nome_bem(bem)} por {_m(prata)} de prata {_em(E, lid)}" + (' (o comprador paga mais do que costuma: você tem jeito para o negócio)' if dom else '') + un
    if G.vale(E): e_, t_ = estado.da_etapa('materiais').vendeu_bem(E, pid, [bem], lid); ef += e_; txt += t_      # (variedade) a palavra dada numa troca
    estado.aplica(E, 'venda', ef, onde=lid, quem=[pid], texto=txt); depois = preco(E, lid, bem)
    return dict(bem=bem, n=n, prata=prata, antes=antes, depois=depois, texto=f"{txt}. O preço do dia: {_n(antes)} → {_n(depois)}" + (sobe(E, pid) or '.'))


def vender_cesta(E, pid, cesta=None):
    """a pessoa vende vários bens num negócio só ({bem: quanto}; sem cesta: tudo o que carrega e a loja negocia). A prata é arredondada UMA vez, na soma:
    quem junta a venda do dia perde menos no troco. Loja sem prata para a cesta inteira recusa a cesta inteira."""
    p = _vivo(E, pid); lid = p['lugar']; l = _loja(E, lid); carga = p.get('carga', {})
    if cesta is None: cesta = {b: int(q) for b, q in carga.items() if C.base(b) is not None and q >= 1 and not C.de_usar(b) and M.le_materia(b)[0] not in C.CRIME and not C._proprio(M.le_materia(b)[0])}      # (variedade) nem a matéria de nome · as poções, a água benta e a tocha não vão no "tudo": são de usar
    if not cesta: sys.exit(f"{p['nome']} não carrega nada que a loja negocie")
    cesta = {b: _quantos(q) for b, q in cesta.items()}
    for b, q in cesta.items():
        _base(b, E, pid)      # (variedade)
        if carga.get(b, 0) < q: sys.exit(f"{p['nome']} carrega {_m(carga.get(b, 0))} de {nome_bem(b)} (quis vender {_m(q)})")
    soma = sum(lote(E, lid, b, q, compra=False) for b, q in cesta.items())
    pt, ca, _ = _vezes(E, pid, parte_de(E, pid), carisma(E, pid)); ca = 1 + ca      # (a etapa dos atributos) o Carisma de quem vende: até 10% a mais (com 50, nada); (o conserto da prata) dentro da folga da loja
    prata = math.floor(round(pt * soma * ca, 6)) if ca != 1 else math.floor(round(pt * soma, 6)); cx = caixa(E, lid); lista = ', '.join(f'{_m(q)} de {nome_bem(b)}' for b, q in cesta.items())
    ptv, cav, _ = _vezes(E, pid, parte_de(E, pid, vista=True), carisma(E, pid)); cav = 1 + cav
    dom = talento.mostra(E, pid) if prata > (math.floor(round(ptv * soma * cav, 6)) if cav != 1 else math.floor(round(ptv * soma, 6))) else []       # o dom escondido pagou a mais: a pessoa vê que tem jeito
    if prata < 1: sys.exit(f"{lista}: isso não vale uma moeda de prata {_em(E, lid)}: junte mais para vender")
    if cx < prata: sys.exit(f"a loja {estado.de(E, lid)} tem {_m(cx)} de prata e não paga {_m(prata)} pela cesta ({lista}): venda aos poucos (`mercado.py preco BEM N` diz quanto ela paga)")
    ef = [['estoque', lid, 'prata', 'soma', -prata], ['pessoa', pid, 'moedas', 'soma', prata]]
    for b, q in cesta.items(): ef += [['pessoa', pid, 'carga.' + b, 'soma', -q], ['estoque', lid, b, 'soma', q]]
    un = __import__('unica_gente').vendeu(E, pid, cesta, prata, ef)      # (a etapa 310, a parte 10) as únicas
    txt = f"{p['nome']} vende {lista} por {_m(prata)} de prata {_em(E, lid)}" + un
    if G.vale(E): e_, t_ = estado.da_etapa('materiais').vendeu_bem(E, pid, list(cesta), lid); ef += e_; txt += t_      # (variedade) a palavra dada numa troca
    estado.aplica(E, 'venda', ef + _treino(E, pid, prata) + dom + _vendeu(E, pid), onde=lid, quem=[pid], texto=txt)
    return dict(cesta=cesta, prata=prata, texto=txt + (' (o comprador paga mais do que costuma: você tem jeito para o negócio)' if dom else '') + (sobe(E, pid) or '.'))


# ---------- as peças da loja ----------
def valor(it):
    """o valor de uma peça do Livro de Itens (antes de arredondar): a categoria, menos o desgaste; quebrada, a sucata; sob medida, uma categoria abaixo"""
    return C.valor_peca(it['cat'], it['dur'][0], it['dur'][1], sob_medida=bool(it.get('sob_medida')), peso=min(M.peso_do_item(it), it.get('vale_peso') or 99))      # (variedade) a reforjada maior vale pela que foi


def preco_peca(it): return max(1, math.ceil(round(valor(it), 6)))                                         # o que a loja pede por ela
def valor_em(E, lid, it): return G.passa('peca.preco', valor(it), E, lid, it)      # (variedade) o valor da peça nesta praça, com o que os módulos da etapa sabem dela (o ponto peca.preco)
def preco_peca_em(E, lid, it): return max(1, math.ceil(round(valor_em(E, lid, it), 6)))      # (variedade) o que a loja de lá pede por ela
def _e_peca(it): return it.get('tipo') in LOJA_PECAS and it['cat'] <= M.PECA_LOJA_ATE
def _feitio(it): return (it['tipo'], it['cat'], it.get('familia'), it.get('material'), it.get('forma'), tuple(it.get('feiticos') or ()), it.get('tipo_fino'))      # (variedade) o tipo fino      # o que faz duas peças serem "iguais" para a loja (o recorte da armadura não conta; o foco, pela forma; o escrito, pelo que ensina)


def prateleira(E, lid):
    """{id: item} das peças da loja deste lugar: no Livro de Itens, com "onde" aqui, sem dono, até o Épico. O que está SOLTO (caído no chão: de quem morreu ali) não é da loja."""
    return {i: it for i, it in E['itens']['itens'].items() if it.get('onde') == lid and not it.get('dono') and not it.get('solto') and _e_peca(it)}


def iguais(E, lid, it):
    """quantas peças iguais a esta (tipo, família ou material, categoria) a loja do lugar já tem na prateleira"""
    return sum(1 for i, x in prateleira(E, lid).items() if i != it.get('id') and _feitio(x) == _feitio(it))


def alvo_pecas(E, lid):
    """{categoria: quantas peças} com que o gerador abriu a prateleira do lugar (lugar.alvo_pecas). Não entra no que a loja paga (desde o Dia 310 quem pesa é o balcão). Categoria sem alvo: zero.
    O lugar que não guardou alvo nenhum (o mercado aberto antes de a regra existir) vale o da tabela do tipo dele: o que o gerador poria na prateleira."""
    l = E['lugares'][lid]; a = l.get('alvo_pecas')
    if not isinstance(a, dict): return C.alvo_pecas(l.get('tipo'))
    return {int(k): v for k, v in a.items() if isinstance(k, str) and k.isdigit() and isinstance(v, (int, float)) and not isinstance(v, bool)}


# ---------- (a etapa do Dia 310) O BALCÃO: o que a loja comprou há pouco pesa na peça seguinte, seja qual for (tabelas_mercado.BALCAO) ----------
def balcao(E, lid):
    """quantos lugares do balcão da loja estão ocupados HOJE: os que as vendas ocuparam (lugar.balcao), menos os que o tempo já desocupou. O lugar que nunca comprou peça de ninguém: zero"""
    l = E['lugares'][lid]; b = l.get('balcao')
    if not isinstance(b, dict): return 0
    return max(0, int(b.get('n', 0)) - max(0, E['relogio']['dia'] - b.get('dia', 0)) // C.balcao_dias(l.get('tipo')))


def obra_nova(E, it):
    """a peça é OBRA DE GENTE DESTE TEMPO (tem autor, e ele vive)? É ela que enche o balcão depressa: quem forja para vender faz outra amanhã. A achada na descida, a tomada de um morto,
    a herdada e a antiga não se repetem: ocupam um lugar só"""
    q = E['gente'].get(it.get('feito_por') or ''); return bool(q) and q.get('estado') == 'vivo'


def lugares_peca(E, it):
    """quantos lugares do balcão esta peça ocupa ao ser vendida (tabelas_mercado.balcao_ocupa): a obra nova, 1, 2, 4, 8... pela categoria; a que não tem autor vivo, 1"""
    return C.balcao_ocupa(it['cat'], obra_nova(E, it))


def ocupa_balcao(E, lid, it):
    """o efeito de uma peça que a loja compra: ocupa o balcão. O dia guardado é o do último lugar que se desocupou: vender de novo não apaga os dias que já correram"""
    n = balcao(E, lid); b = E['lugares'][lid].get('balcao'); hoje = E['relogio']['dia']; ritmo = C.balcao_dias(E['lugares'][lid].get('tipo'))
    return ['lugar', lid, 'balcao', 'poe', dict(n=n + lugares_peca(E, it), dia=b['dia'] + (hoje - b['dia']) // ritmo * ritmo if n else hoje)]


def farta(E, lid, it, ja=0):
    """a parte do preço inteiro que a loja paga por esta peça hoje: 20% a menos por igual na prateleira, 30% a menos por lugar ocupado do balcão (e pelos `ja` que ainda vão ocupá-lo).
    A conta é uma só: a venda, o regateio, a mesa e a parte dos companheiros na descida (masmorra.parte_peca) usam esta"""
    return C.FARTA ** iguais(E, lid, it) * C.BALCAO ** (balcao(E, lid) + ja)


def diz_balcao(E, lid, curto=False):
    """o balcão em palavras, para a mesa e a venda ('' com ele livre): quanto a loja paga hoje, e em quantos dias volta ao preço inteiro"""
    n = balcao(E, lid)
    if not n: return ''
    ritmo = C.balcao_dias(E['lugares'][lid].get('tipo')); b = E['lugares'][lid]['balcao']; anda = max(0, E['relogio']['dia'] - b['dia']) % ritmo
    return f"{_pct(round(C.BALCAO ** n, 2))} do que pagaria por qualquer peça" + ('' if curto else f", porque comprou há pouco (o balcão tem {estado.tantos(n, 'lugar ocupado', 'lugares ocupados')}; desocupa um a cada {ritmo} dias, e volta ao preço inteiro em {estado.tantos(n * ritmo - anda, 'dia', 'dias')})")


def paga_peca(E, pid, it, lid=None, vista=False):
    """o que a loja paga por esta peça a esta pessoa: a parte dela no valor (tabelas_mercado.PAGA_PECA: 40%, mais a mão de comércio), menos o que tiram as iguais da prateleira e o balcão (farta)"""
    p = E['gente'][pid]; lid = lid or p['lugar']; ca = carisma(E, pid)       # (a etapa dos atributos) o Carisma de quem vende a peça: até 10% a mais (a prata sai da loja)
    return math.floor(round(parte_peca_de(E, pid, it, lid, vista) * valor_em(E, lid, it) * farta(E, lid, it) * (1 + ca), 6)) if ca else math.floor(round(parte_peca_de(E, pid, it, lid, vista) * valor_em(E, lid, it) * farta(E, lid, it), 6))      # (variedade) valor_em


def _regateio(E, pid, it, lid, ps, vista=False):
    """(fase 2) o que a loja paga pela peça com o regateio de hoje: cada passo põe 5 pontos, nunca acima de 60%; `vista` (o conserto F): a conta da mesa, sem o dom escondido"""
    import tabelas_habilidades as HT
    pp = parte_peca_de(E, pid, it, lid, vista)
    return math.floor(round(min(HT.TETO_PECAS, max(pp, pp + HT.PASSO_PRECO * ps)) * valor_em(E, lid, it) * farta(E, lid, it) * (1 + carisma(E, pid)), 6))      # (variedade) valor_em


def _cats(c): return FEM[c][:-1] + 'ns' if FEM[c].endswith('m') else FEM[c] + 's'          # o plural da categoria que vem depois de "peças": Comuns, Incomuns, Raras, Épicas
def _diz_farta(E, lid, k, curto=False):
    """por que a loja paga menos por esta peça, em palavras: "tem 2 iguais na prateleira e paga hoje 49% do que pagaria por qualquer peça" (ou '' se paga o preço inteiro)"""
    return ' e '.join(x for x in (f"tem {estado.tantos(k, 'igual', 'iguais')} na prateleira" if k else '', f"paga hoje {diz_balcao(E, lid, curto)}" if balcao(E, lid) else '') if x)


def _diz_peca(it): return rotulo(it, f"{it['dur'][0]}/{it['dur'][1]}", 'QUEBROU' if it['dur'][0] <= 0 else '', f"sob medida para {it['sob_medida'].get('dono')}" if it.get('sob_medida') else '')


def comprar_peca(E, pid, iid):
    """a pessoa compra uma peça da prateleira do lugar onde está: a prata vai para o lugar e o dono entra no Livro de Itens"""
    p = _vivo(E, pid); lid = p['lugar']; l = _loja(E, lid); it = E['itens']['itens'].get(iid) or sys.exit(f'não há o item "{iid}" no Livro de Itens')
    if iid not in prateleira(E, lid):
        sys.exit(f"{it['nome']} ({iid}) não está na prateleira {estado.de(E, lid)}" + (f": é de {E['gente'][it['dono']]['nome']}" if it.get('dono') in E['gente']
                 else ': está no chão, não é da loja (quem fica com ela entra por evento do Mestre)' if it.get('onde') == lid and it.get('solto')
                 else f": a loja só negocia arma, armadura, escudo, foco, amuleto, escrito e gazua, até o {T.CATS[M.PECA_LOJA_ATE]}" if it.get('onde') == lid else ''))
    ps = _passos(E, pid, iid); prata = preco_peca_de(E, pid, it, passos=ps)      # (fase 3) o fardo do Olho de Liga: a cara o entrega; (fase 2) o regateio da prateleira (a Língua de Feira do Perito)
    if ps: import fala
    if p['moedas'] < prata:                                 # (a conferência do Dia 59) a recusa diz o preço da mesa: o fardo do Olho de Liga escondido não aparece, e o dom não se mostra nela
        mesa = preco_peca_de(E, pid, it, vista=True, passos=ps)
        sys.exit(f"{_diz_peca(it)} custa {_m(mesa)} de prata; {p['nome']} tem {_m(p['moedas'])}" + (': o mercador não fecha por esse preço' if p['moedas'] >= mesa else ''))
    ef = [['pessoa', pid, 'moedas', 'soma', -prata], ['estoque', lid, 'prata', 'soma', prata], ['item', iid, 'dono', 'poe', pid],
          ['item', iid, 'historia', 'junta', f"Dia {E['relogio']['dia']}: {p['nome']} comprou {_em(E, lid)}, por {_m(prata)} de prata"]] + _treino(E, pid, prata) + ([fala.gasta(pid)] if ps else [])
    import dons
    ef += dons.desperta(E, pid, 'pecas', 1, ja=ef)          # (fase 3) a conta do Olho de Liga: 30 peças negociadas em loja
    ol, ol_txt = dons.olho_liga(E, pid, it); ef += ol       # (o conserto da fase 3) o Olho de Liga lê a peça (o escondido se mostra no primeiro olhar)
    txt = f"{p['nome']} compra {_diz_peca(it)} por {_m(prata)} de prata {_em(E, lid)}" + ol_txt
    ac = dons.acordou(E, pid, ef)                           # (o conserto da fase 3) o Olho de Liga que desperta pelas 30 peças: a frase vai na saída
    estado.aplica(E, 'compra', ef, onde=lid, quem=[pid], texto=txt)
    gr = sobe(E, pid); mesa = [ac[:1].upper() + ac[1:] + '.'] if ac else []; jm = ''.join(' ' + x for x in mesa)      # (o conserto H) como na venda (o conserto F, REGRAS 31.12): o grau de comércio firma DEPOIS do evento da compra: a frase do dom que acordou vem antes, com ponto, e a do grau por último
    fim = (gr or '.') if not mesa else '.' + jm + ' ' + gr[2:] + '.' if gr.startswith('. ') else gr + '.' + jm      # antes, '(40 de 100)) Algo acordou'
    return dict(item=iid, prata=prata, texto=txt + fim)


def _liga(p, vista=False):
    """(fase 3) os pontos a mais que a loja cobra de quem tem o Olho de Liga (o fardo: a cara o entrega); na conta da MESA (`vista`: a conferência do Dia 59), só depois de mostrado"""
    import dons
    return dons.TD.LIGA if dons.raro(p) == 'olho_liga' and (dons.visto(p) or not vista) else 0.0


def preco_peca_de(E, pid, it, vista=False, passos=0):
    """(a conferência do Dia 59) o que a loja pede DESTA pessoa por esta peça (o comprar_peca cobra; a prateleira do `ver` mostra, `vista`): o preço de tabela, com o regateio
    ganho hoje (até dois passos de 5 pontos) e o fardo do Olho de Liga (no negócio, sempre; na conta da mesa, só depois de mostrado)"""
    import tabelas_habilidades as HT
    lg = _liga(E['gente'][pid], vista) + __import__('povos').mod(E['gente'][pid], 'preco'); rg = HT.PASSO_PRECO * min(passos, HT.PASSOS_COMPRA) if passos else 0
    lid = E['gente'][pid]['lugar']; return max(1, math.ceil(round(valor_em(E, lid, it) * (1 - rg + lg), 6))) if lg or rg else preco_peca_em(E, lid, it)      # (variedade) valor_em


def _pct(x): return f"{x:.0%}" if abs(x * 100 - round(x * 100)) < 1e-9 else _n(x * 100, 1) + '%'      # (a conferência do Dia 59) 60% · 37,5%
def parte_peca_vista(p): return parte_peca(p, vista=True) - _liga(p, vista=True)      # (a conferência do Dia 59) a parte das peças que a mesa mostra: com o fardo do Olho de Liga já mostrado


def vender_peca(E, pid, iid, quebra=False):
    """a pessoa vende à loja uma peça sua: a peça fica sem dono, com "onde" no lugar (vai para a prateleira), e a prata sai do lugar. Loja sem prata recusa.
    (Fase 3) Quem tem a Jura do Ferro Dado e vende o que forjou: a venda PERGUNTA antes (a jura quebra); `quebra` é a resposta "quebro"."""
    p = _vivo(E, pid); lid = p['lugar']; l = _loja(E, lid); it = E['itens']['itens'].get(iid) or sys.exit(f'não há o item "{iid}" no Livro de Itens')
    if it.get('dono') != pid: sys.exit(f"{it['nome']} ({iid}) não é de {p['nome']}")
    __import__('unica_gente').vendavel(E, pid, iid, lid)     # (a etapa 310, a parte 10) a coisa trocada, e a que encalhou no leilão daqui · (variedade) lid: a loja, e o ponto venda.recusa
    if it.get('tipo') == 'chave': sys.exit(f"a loja {estado.de(E, lid)} não compra {it['nome']}: a chave abre uma porta só, e ninguém paga pela chave de uma porta que não conhece")
    if it.get('tipo') not in LOJA_PECAS: sys.exit(f"{it['nome']} não é peça que a loja negocie (núcleo e elixir não se vendem em loja: é coisa de leilão, de encomenda ou de quem precisa)")
    if it['cat'] > M.PECA_LOJA_ATE: sys.exit(f"{it['nome']} é {T.CATS[it['cat']]}: a loja só negocia peça até o {T.CATS[M.PECA_LOJA_ATE]} (daí para cima, leilão ou encomenda)")
    if any(o.get('item') == iid for o in E['itens'].get('obras', {}).values()): sys.exit(f"{it['nome']} está num ajuste aberto: feche ou largue a obra antes de vender")
    if it.get('maldita'): sys.exit(f"o mercador {estado.de(E, lid)} pega {it['nome']} para avaliar e larga depressa: não compra (há algo de errado nela, e ele não sabe dizer o quê)")      # antes do "em uso" (a peça maldita presa na mão não sai): a peça maldita não vira prata na loja (a etapa da magia): a armadilha não é mina
    if it.get('uso'): sys.exit(f"{it['nome']} está em uso: guarde antes de vender (`ato.py tirar {iid}`)")
    import dons
    jura = dons.jura(p) == 'ferro_dado' and it.get('feito_por') == pid
    if jura and not quebra:                                 # (fase 3) a Jura do Ferro Dado: nunca vende o que forja. A venda pergunta antes de qualquer conta
        sys.exit(f"{p['nome']} jurou o Ferro Dado: nunca vende nem troca o que forja (dá, ou guarda). Vender {it['nome']} QUEBRA A JURA (o prumo +4 acaba, quem vê lembra, "
                 f"a alcunha ruim). (a) quebro: `mercado.py vender {iid} quebra` · (b) não vendo (nada muda)")
    prata = paga_peca(E, pid, it); cx = caixa(E, lid); k = iguais(E, lid, it); bc = balcao(E, lid); porque = _diz_farta(E, lid, k, curto=True); ps = _passos(E, pid, iid)
    if ps:                                                  # (fase 2) o regateio: cada passo põe 5 pontos no que a loja paga pela peça, nunca acima de 60%
        import fala
        prata = _regateio(E, pid, it, lid, ps)
    mesa_p = _regateio(E, pid, it, lid, ps, vista=True) if ps else paga_peca(E, pid, it, vista=True)      # (o conserto F) a recusa diz o número da mesa: o fardo do Olho de Liga escondido não aparece, e o dom não se mostra nela
    if prata < 1: sys.exit(f"{_diz_peca(it)} não vale uma moeda de prata {_em(E, lid)}" + (f": a loja {_diz_farta(E, lid, k)}" if porque else '') if mesa_p < 1
                           else f"o mercador {estado.de(E, lid)} não fecha {_diz_peca(it)} por {_m(mesa_p)} de prata")
    if cx < prata: sys.exit(f"a loja {estado.de(E, lid)} tem {_m(cx)} de prata e não paga {_m(mesa_p)} por {_diz_peca(it)}" if cx < mesa_p
                            else f"a loja {estado.de(E, lid)} tem {_m(cx)} de prata, e o mercador não fecha {_diz_peca(it)} por esse preço")
    ef = [['estoque', lid, 'prata', 'soma', -prata], ['pessoa', pid, 'moedas', 'soma', prata], ['item', iid, 'dono', 'poe', None], ['item', iid, 'onde', 'poe', lid],
          ['item', iid, 'historia', 'junta', f"Dia {E['relogio']['dia']}: {p['nome']} vendeu à loja {estado.de(E, lid)}, por {_m(prata)} de prata"], ocupa_balcao(E, lid, it)] + _treino(E, pid, prata) + ([fala.gasta(pid)] if ps else [])
    dom = talento.mostra(E, pid) if not ps and prata > paga_peca(E, pid, it, vista=True) else []; ef += dom      # o dom escondido pagou a mais: a pessoa vê que tem jeito
    ef += _vendeu(E, pid, ja=ef) + dons.desperta(E, pid, 'pecas', 1, ja=ef)          # (fase 3) a primeira venda do dia; a conta do Olho de Liga
    ol, ol_txt = dons.olho_liga(E, pid, it); ef += ol       # (o conserto da fase 3) o Olho de Liga lê a peça (o escondido se mostra no primeiro olhar)
    mesa = [ol_txt.lstrip('. ') + '.'] if ol_txt else []     # (o conserto G) a frase do Olho fecha com ponto, como as outras da mesa (a do grau não cola nela)
    ac = dons.acordou(E, pid, ef)                           # (o conserto da fase 3) o Olho de Liga que desperta pelas 30 peças: a frase vai na saída
    if ac: mesa.append(ac[:1].upper() + ac[1:] + '.')
    if jura:                                                # (fase 3) a jura quebrada: quem estava na loja viu
        viram = [q for q, o in E['gente'].items() if q != pid and isinstance(o, dict) and o.get('estado') == 'vivo' and o.get('lugar') == lid and o.get('papel')]
        ef += dons.quebra(E, pid, f"vendeu {it['nome']}, da própria forja", viram=viram, ja=ef); mesa.append(f"A JURA DO FERRO DADO QUEBROU: {p['nome']} vendeu o que forjou.")
    if it.get('feito_por') == pid and prata >= dons.TD.NOME_PRACA:      # (fase 3) o feito primeiro: vender numa loja, por 1.000 ou mais, uma peça que ele forjou
        fe = dons.feito(E, pid, 'nome_praca', lid, ja=ef); ef += fe; t = dons.mudou(E, pid, fe)
        if t: mesa.append(t[:1].upper() + t[1:] + '.')
        if p.get('jogador') and any(isinstance(y, list) and y[:3] == ['pessoa', pid, 'experiencia'] for y in fe): mesa.append(__import__('nivel').diz_subida(E, pid, fe) + '.')      # (a conferência do Dia 59) a experiência do feito e a subida que ela fecha (a venda não dá outra)
    og = __import__('nome_lamina').vendida(E, pid, iid, ef)  # (a equipe, nome) o orgulho da obra vai embora com a peça vendida
    if og: mesa.append(og)
    un = __import__('unica_gente').vendeu(E, pid, it, prata, ef) + __import__('unica_oficio').vendeu(E, it, pid, ef)      # (a etapa 310, a parte 10) as únicas: a de quem vende; a que está na peça (a prometida, a do forro de carne)
    txt = f"{p['nome']} vende {_diz_peca(it)} por {_m(prata)} de prata {_em(E, lid)}" + (' (o comprador paga mais do que costuma: você tem jeito para o negócio)' if dom else '') + un
    estado.aplica(E, 'venda', ef, onde=lid, quem=[pid], texto=txt)
    import pecas
    if pecas.vale(E) and E['itens']['itens'][iid].get('efeitos_livres'):      # (fase 5a, 5.7) a peça com efeito por escolher que muda de mão: a loja escolhe ao comprar, pelo jeito do lugar
        import oficio; oficio.escolhe_sozinho(E, iid, quem=lid)
    gr = sobe(E, pid); jm = ''.join(' ' + x for x in mesa)      # (o conserto F) o grau de comércio firma DEPOIS do evento da venda: a frase do feito (a conta da venda) vem antes, e a do grau (a conta de agora) por último
    fim = (gr or '.') if not mesa else '.' + jm + ' ' + gr[2:] + '.' if gr.startswith('. ') else gr + '.' + jm
    return dict(item=iid, prata=prata, iguais=k, balcao=bc, texto=txt + (f" (pagou menos: {porque})" if porque else '') + fim + f" O balcão {estado.de(E, lid)}: agora a loja paga {diz_balcao(E, lid)}." + ''.join('\n' + x for x in G.junta('peca.vendida', E, pid, iid, lid)))      # (variedade)


# ---------- a virada do dia ----------
def _inteiro(E, x, chave):
    """x em unidades inteiras: a parte quebrada vira a chance de mais uma (o acaso do mundo: mesma semente, mesmo mundo)"""
    n = math.floor(x); resto = x - n
    return n + (1 if resto > 1e-9 and estado.sorte(E, chave).random() < resto else 0)


def virada(E):
    """o dia virou: em cada lugar com povo, o lugar produz (tudo acompanha o preço; a colheita, além disso, segue a estação do dia que acabou) e o povo consome.
    A prata não mexe. Lugar sem povo: nada acontece."""
    junto = []      # (variedade) o dia dos lugares das terras de fora vai num evento só, com o saldo de cada bem
    ontem = max(1, E['relogio']['dia'] - 1); est = ((ontem - 1) % M.ANO) // M.ESTACAO
    for lid in list(E['lugares']):
        pop = povo(E, lid)
        if not pop: continue
        l = E['lugares'][lid]; ef = []
        for bem, q in (l.get('produz') if isinstance(l.get('produz'), dict) else {}).items():
            if bem == 'prata' or not isinstance(q, (int, float)) or isinstance(q, bool) or q <= 0: continue        # prata não se produz: só nasce em evento "gera" ou "mestre"
            vezes = 1 if C.base(bem) is None else max(C.RESPOSTA[0], min(C.RESPOSTA[1], fator(E, lid, bem)))       # a produção acompanha o preço: falta, produz mais; sobra, menos
            if bem in C.SAFRA: vezes *= M.COLHEITA[est]                                                             # ... e a colheita, além disso, segue a estação
            n = _inteiro(E, q * vezes, f'mercado|{lid}|{bem}|produz')
            if n: ef.append(['estoque', lid, bem, 'soma', n])
        fora_ = l.get('reino') not in (None, 'r_hoje'); fez = {x[2]: x[4] for x in ef} if fora_ else {}      # (variedade)
        if ef and not fora_: estado.aplica(E, 'producao', ef, onde=lid)      # (variedade) só o `not fora_`
        l = E['lugares'][lid]; ef = []
        for bem, tem in ({b: l['estoque'].get(b, 0) + fez.get(b, 0) for b in [*l['estoque'], *(b for b in fez if b not in l['estoque'])]} if fora_ else l['estoque']).items():      # (variedade) come-se do que há depois de produzir, como em Belogar
            c = C.consumo(bem)
            if bem == 'prata' or not c or tem <= 0: continue
            n = min(tem, _inteiro(E, pop * c * C.CONSUMO_ESTACAO.get(bem, [1] * len(M.ESTACOES))[est], f'mercado|{lid}|{bem}|consome'))
            if n: ef.append(['estoque', lid, bem, 'soma', -n])
        if fora_:      # (variedade)
            for x in ef: fez[x[2]] = fez.get(x[2], 0) + x[4]      # (variedade)
            junto += [['estoque', lid, b, 'soma', n] for b, n in fez.items() if n]; continue      # (variedade)
        if ef: estado.aplica(E, 'consumo', ef, onde=lid)
    if junto: estado.aplica(E, 'consumo', junto)      # (variedade)


# ---------- o gerador: abrir um mercado ----------
def funda(E, lid, pop, prata=None, prateleira_=True, como=''):
    """o gerador (ou o Mestre) abre um mercado EQUILIBRADO num lugar, por um evento "gera": o povo; a produção (o que esse povo consome: preço de equilíbrio na base);
    o estoque no alvo (a comida, no ponto do ano em que o mundo está); a prateleira do tipo do lugar, e o alvo de peças por categoria (o que ela nasce tendo);
    e a prata (se o lugar não tem nenhuma: 5 por pessoa).
    `prata`: a prata que o lugar passa a ter (None: fica a que tem; sem nenhuma, a de tabela)."""
    l = E['lugares'].get(lid) or sys.exit(f'não há o lugar "{lid}"')
    if not isinstance(pop, (int, float)) or isinstance(pop, bool) or pop < 1: sys.exit(f'o povo de um mercado é 1 ou mais (veio {pop})')
    if tem_mercado(E, lid): sys.exit(f"{l['nome']} já tem mercado ({_m(povo(E, lid))} de povo): não se abre outro por cima")
    ef = [['lugar', lid, 'pop', 'poe', pop]]
    for bem in C.bens():
        c = pop * C.consumo(bem); _, cat = M.le_materia(bem); feito = cat is None or cat <= C.PRODUZ_ATE
        if not feito: continue                                                                             # o que o povo não tira (a matéria Rara) fica como está: nem produção, nem estoque posto
        ef.append(['lugar', lid, 'produz.' + bem, 'poe', round(c, 4)])
        quer = round((C.celeiro_dias(E['relogio']['dia']) if bem in C.SAFRA else C.alvo_dias(bem)) * c)
        if quer != l['estoque'].get(bem, 0): ef.append(['estoque', lid, bem, 'soma', quer - l['estoque'].get(bem, 0)])
    tem = l['estoque'].get('prata', 0); quer = tem or round(pop * C.PRATA_CABECA) if prata is None else prata
    if quer != tem: ef.append(['estoque', lid, 'prata', 'soma', quer - tem])
    if prateleira_:
        for tipo, qual, cat, cobre in C.prateleira_de(l.get('tipo')):
            ef.append(['item', 'nasce', item(tipo, cat, familia=qual if tipo == 'arma' else None, material=qual if tipo == 'armadura' else None, cobre=cobre, onde=lid)])
    ef.append(['lugar', lid, 'alvo_pecas', 'poe', {str(c): q for c, q in C.alvo_pecas(l.get('tipo')).items()} if prateleira_ else {}])       # o alvo de peças do lugar, por categoria: o que a prateleira nasce tendo (sem prateleira: nenhum)
    txt = f"{l['nome']} abre o mercado: {_m(pop)} de povo, {_m(quer)} de prata" + (f': {como}' if como else '')
    estado.aplica(E, 'gera', ef, onde=lid, texto=txt)
    return txt + '.'


def funda_magia(E, lid, como=''):
    """o gerador (ou o Mestre) abre A PARTE DA MAGIA de um mercado que já existe, por um evento "gera" (etapa da magia): as poções que a botica do lugar faz para o povo
    (tabelas_magia_mundo.POVO_POCOES; o quebra-maldição, se há também santuário), até a categoria que a botica alcança: produção no consumo e estoque no alvo; as de uma
    categoria acima, só o estoque no alvo (vêm de quem traz); a água benta, onde há santuário; e na prateleira, os amuletos, os focos e o escrito do tipo do lugar
    (entram no alvo de peças da categoria). Recusa abrir duas vezes. Lugar sem botica: as poções Comuns ficam no alvo, sem produção."""
    import tabelas_magia_mundo as W
    from itens import cat_escrito
    l = E['lugares'].get(lid) or sys.exit(f'não há o lugar "{lid}"')
    if not tem_mercado(E, lid): sys.exit(f"{l['nome']} não tem mercado: abra-o antes (`mercado.py funda POVO`)")
    if l.get('feira_magia'): sys.exit(f"{l['nome']} já tem a magia no mercado (desde o Dia {l['feira_magia']}): não se abre por cima")
    pop = povo(E, lid); bot = l.get('botica'); faz = W.BOTICA_FAZ.get(bot, -1) if isinstance(bot, int) and not isinstance(bot, bool) else -1; ef = []; est = l['estoque']
    santo = l.get('santuario') is not None; povo_faz = list(W.POVO_POCOES) + (list(W.SANTUARIO_POCOES) if santo else [])
    for nome in M.POCOES:
        if nome in C.CRIME or (nome in W.SANTUARIO_POCOES and not santo): continue
        for cat in range(min(M.POCAO_ATE, faz + 1) + 1):                         # a prateleira tem cada poção que a loja negocia até uma categoria acima do que a botica faz
            bem = M.materia(nome, cat); c = pop * C.consumo(bem)
            if cat <= faz and nome in povo_faz and c: ef.append(['lugar', lid, 'produz.' + bem, 'poe', round(c, 4)])       # a botica faz para o povo o que o povo gasta
            quer = max(C.ALVO_MIN, round(C.alvo_dias(bem) * c))                  # a prateleira no alvo (nunca menos que o mínimo)
            if quer > est.get(bem, 0): ef.append(['estoque', lid, bem, 'soma', quer - est.get(bem, 0)])
    if santo:
        c = pop * C.consumo('água benta'); quer = round(C.alvo_dias('água benta') * c); ef.append(['lugar', lid, 'produz.água benta', 'poe', round(c, 4)])
        if quer > est.get('água benta', 0): ef.append(['estoque', lid, 'água benta', 'soma', quer - est.get('água benta', 0)])
    quer_pecas = dict(alvo_pecas(E, lid)); novas = 0
    for tipo, qual, cat, nome in C.prateleira_magia_de(l.get('tipo')):
        c = cat_escrito(qual) if tipo == 'escrito' else cat
        ef.append(['item', 'nasce', item(tipo, c, nome, onde=lid, **({'forma': qual} if tipo == 'foco' else {'feiticos': list(qual)} if tipo == 'escrito' else {}))])
        quer_pecas[c] = quer_pecas.get(c, 0) + 1; novas += 1
    ef.append(['lugar', lid, 'alvo_pecas', 'poe', {str(c): q for c, q in quer_pecas.items()}])       # o que entra na prateleira entra no alvo da categoria
    ef.append(['lugar', lid, 'feira_magia', 'poe', E['relogio']['dia']])
    txt = f"{l['nome']} abre a magia no mercado: " + (f"a {W.BOTICAS[bot]} faz poções até a {FEM[faz]}" if faz >= 0 else 'sem botica que faça poção') + (', há água benta do santuário' if santo else '') + f"; {novas} peças de magia na prateleira" + (f': {como}' if como else '')
    estado.aplica(E, 'gera', ef, onde=lid, texto=txt)
    return txt + '.'


def funda_masmorra(E, lid, como=''):
    """o gerador (ou o Mestre) abre A PARTE DA MASMORRA de um mercado que já existe, por um evento "gera" (etapa 4b): a TOCHA, que o povo gasta (a produção no consumo
    e o estoque no alvo, como os outros bens), e A GAZUA na prateleira (a da tabela do tipo do lugar: a vila, uma Comum), que entra no alvo de peças da categoria, como as
    peças da magia. Recusa abrir duas vezes, e recusa o lugar sem mercado. A prata não mexe."""
    l = E['lugares'].get(lid) or sys.exit(f'não há o lugar "{lid}"')
    if not tem_mercado(E, lid): sys.exit(f"{l['nome']} não tem mercado: abra-o antes (`mercado.py funda POVO`)")
    if l.get('feira_masmorra'): sys.exit(f"{l['nome']} já tem a tocha e a gazua no mercado (desde o Dia {l['feira_masmorra']}): não se abre por cima")
    pop = povo(E, lid); est = l['estoque']; ef = []; tochas = {}
    for bem in C.bens_masmorra():
        c = pop * C.consumo(bem); ef.append(['lugar', lid, 'produz.' + bem, 'poe', round(c, 4)])          # o povo faz a tocha que gasta
        quer = max(C.ALVO_MIN, round(C.alvo_dias(bem) * c)); tochas[bem] = max(quer, est.get(bem, 0))
        if quer > est.get(bem, 0): ef.append(['estoque', lid, bem, 'soma', quer - est.get(bem, 0)])
    quer_pecas = dict(alvo_pecas(E, lid)); novas = []
    for tipo, _, cat, nome in C.prateleira_ladino_de(l.get('tipo')):
        it = item(tipo, cat, nome, onde=lid); ef.append(['item', 'nasce', it]); novas.append(it['nome']); quer_pecas[cat] = quer_pecas.get(cat, 0) + 1
    ef.append(['lugar', lid, 'alvo_pecas', 'poe', {str(c): q for c, q in quer_pecas.items()}])       # o que entra na prateleira entra no alvo da categoria
    ef.append(['lugar', lid, 'feira_masmorra', 'poe', E['relogio']['dia']])
    txt = (f"{l['nome']} abre a descida no mercado: " + ', '.join(f"{_m(n)} de {nome_bem(b)} (a {_m(C.base(b))} de prata de base)" for b, n in tochas.items())
           + (f"; na prateleira, {', '.join(novas)}" if novas else '') + (f': {como}' if como else ''))
    estado.aplica(E, 'gera', ef, onde=lid, texto=txt)
    return txt + '.'


def efeitos_rara(E, lid):
    """(a etapa do Dia 310) os efeitos que abrem A FEIRA RARA neste lugar, sem aplicar nada (o gerador, o Mestre e a entrada da etapa usam os mesmos): a reposição pequena de cada matéria
    Rara (tabelas_mercado.FEIRA_RARA_PRODUZ do que o povo gasta) e o estoque em que ela se assenta. Não tira o que o lugar já tenha. [] se o lugar não é de feira rara, ou já a tem."""
    l = E['lugares'].get(lid) or {}
    if l.get('tipo') not in C.FEIRA_RARA_EM or not tem_mercado(E, lid) or l.get('feira_rara'): return []
    pop = povo(E, lid); est = l['estoque']; ef = []
    for nome in C.BASE_MATERIA:
        bem = M.materia(nome, C.FEIRA_RARA_CAT); c = pop * C.consumo(bem)
        if not c: continue
        quer = C.feira_rara_estoque(C.alvo_dias(bem) * c); ef.append(['lugar', lid, 'produz.' + bem, 'poe', round(C.FEIRA_RARA_PRODUZ * c, 4)])
        if quer > est.get(bem, 0): ef.append(['estoque', lid, bem, 'soma', quer - est.get(bem, 0)])
    return ef + [['lugar', lid, 'feira_rara', 'poe', E['relogio']['dia']]]


def rara_diz(E, lid, ef):
    """a frase da feira rara que abre (os efeitos de `efeitos_rara`): o que há de cada matéria"""
    tem = {x[2]: x[4] for x in ef if x[0] == 'estoque'}
    return f"{E['lugares'][lid]['nome']} abre a feira rara: " + ', '.join(f"{_m(E['lugares'][lid]['estoque'].get(b, 0) + q)} de {nome_bem(b)}" for b, q in tem.items())


def funda_rara(E, lid, como=''):
    """o gerador (ou o Mestre) abre A FEIRA RARA de um mercado que já existe, por um evento "gera" (a etapa do Dia 310, o pedido do jogador: a matéria Rara à venda, pouca e cara).
    Só capital e cidade. Recusa abrir duas vezes, e recusa o lugar sem mercado. A prata não mexe."""
    l = E['lugares'].get(lid) or sys.exit(f'não há o lugar "{lid}"')
    if l.get('tipo') not in C.FEIRA_RARA_EM: sys.exit(f"{l['nome']} não tem feira rara: a matéria Rara só chega à capital e às cidades")
    if not tem_mercado(E, lid): sys.exit(f"{l['nome']} não tem mercado: abra-o antes (`mercado.py funda POVO`)")
    if l.get('feira_rara'): sys.exit(f"{l['nome']} já tem a feira rara (desde o Dia {l['feira_rara']}): não se abre por cima")
    ef = efeitos_rara(E, lid); txt = rara_diz(E, lid, ef) + (f': {como}' if como else '')
    estado.aplica(E, 'gera', ef, onde=lid, texto=txt)
    return txt + '.'


# ---------- a mesa ----------
def _linha_rara(E, pid, lid, curta=False):
    """a feira rara numa linha só (a MESA da cidade não estoura): de cada matéria Rara, quanto há, o que custa uma e o que a loja paga por uma"""
    l = E['lugares'][lid]; carga = E['gente'][pid].get('carga', {}); out = []
    for b in raras(E, lid):
        tem = l['estoque'].get(b, 0); leva = carga.get(b, 0)
        out.append(f"{nome_bem(b)} " + (f"{_m(tem)}, a {_m(custa(E, lid, b, 1, pid))}" if tem >= 1 else 'acabou') + f" (paga {_m(paga(E, pid, b, 1, vista=True))}" + (f"; você leva {_m(leva)}" if leva else '') + ')')
    if out and curta: return ['**A feira rara** (o que há, o preço de uma e o que a loja paga): ' + ' · '.join(out)]
    return ['', '**A feira rara** (pouca; cada uma encarece a seguinte, e volta em semanas): ' + ' · '.join(out)] if out else []


def _linha_de_nome(E, pid, lid, mesa=False):      # (variedade)
    """(variedade) a matéria de nome que a loja tem, numa linha: o que a tela mostra, quanta há e quanto custa uma; "?" a quem não sabe de que categoria é. Na MESA, no máximo três, sem o sinal"""
    A = estado.da_etapa('materiais')      # (variedade)
    if not A or not G.vale(E): return []      # (variedade)
    p = E['gente'][pid]; de = {}; L = estado.bens_ditos({b: int(q) for b, q in sorted(E['lugares'][lid]['estoque'].items()) if A.reg(b) and q >= 1 and not de.setdefault(estado.nome_bem(b, p), b) == ''}, p)     # (variedade) os montes que o olho não separa são um só: a mesma soma da carga
    ja = {}      # (variedade) na MESA, sem o sinal, o que ficou com o mesmo nome e o mesmo preço também é um monte só
    for nm, q in L: b = de[nm]; ch = (nm.split(' (')[0] if mesa else nm, '?' if _sem_preco(E, pid, b) else _m(custa(E, lid, b, 1, pid))); ja[ch] = ja.get(ch, 0) + q      # (variedade)
    L = list(ja.items()); n = 3 if mesa else len(L); out = [f'{_m(q)} de {nm}, a {pr}' for (nm, pr), q in L[:n]]      # (variedade)
    return ['**De nome, nesta loja**' + ('' if mesa or not any(x.endswith('a ?') for x in out) else ' (o preço, só a quem sabe de que categoria é)') + ': ' + ' · '.join(out) + (f' · e mais {len(L) - n}: `mercado.py ver`' if len(L) > n else '')] if out else []      # (variedade)


def _tabela_curta(E, pid, lid, bens):
    """os bens na MESA do mundo novo: duas linhas em vez de uma tabela de vinte. De cada um, o que ele paga e o que a loja lhe paga; o que há no lugar só entra quando é pouco
    (a tabela, com o estoque e o preço do dia: `mercado.py ver`)"""
    carga = E['gente'][pid].get('carga', {}); g = {10: [], 1: []}
    for b in bens:
        tem = E['lugares'][lid]['estoque'].get(b, 0); un = 1 if C.base(b) >= 5 else 10; x = vezes_hoje(E, lid, b); k = int(tem) >= un      # (variedade)
        diz = ([f'há {_m(int(tem))}'] if tem < 5 * un else []) + (['caro hoje'] if x >= 1.2 else ['barato hoje'] if x <= .8 else []) + ([f'você leva {_m(carga[b])}'] if carga.get(b) else [])
        g[un].append(f"{nome_bem(b)} {_m(custa(E, lid, b, un, pid)) if k else 'não há'}/{_m(paga(E, pid, b, un, vista=True))}" + (f" ({', '.join(diz)})" if diz else ''))
    return [f"**Os bens, {'de 10 em 10' if u == 10 else 'um a um'}** (o que você paga/o que a loja paga): " + ' · '.join(g[u]) for u in (10, 1) if g[u]]


def _prateleira_curta(E, pid, loja):
    """a prateleira para quem já a leu uma vez: um id por feitio, o preço e quantas iguais; o que a bolsa de hoje não paga entra só pelo nome, sem id (`mercado.py ver` diz todos)"""
    tem = E['gente'][pid].get('moedas', 0); novas = {}; caras = {}; gastas = []
    for i, it in loja.items():
        pr = preco_peca_de(E, pid, it, vista=True); nome = it['nome'].removesuffix(' ' + T.CATS[it['cat']]).removesuffix(' ' + FEM[it['cat']])
        if pr > tem: x = caras.setdefault(it['cat'], [set(), []]); x[0].add(nome); x[1].append(pr)
        elif it['dur'][0] == it['dur'][1] and not it.get('sob_medida'): novas.setdefault((it['cat'], pr), {}).setdefault(nome, []).append(i)
        else: gastas.append(f"{i} {_diz_peca(it)}, a {_m(pr)}")
    L = ['**A prateleira** (cada uma nova, com um id de cada feitio; no parêntese, quantas iguais):']
    L += [f"- {T.CATS[c]}, a {_m(pr)}: " + ' · '.join(f"{nome} {ids[0]}" + (f' ({len(ids)})' if len(ids) > 1 else '') for nome, ids in v.items()) for (c, pr), v in sorted(novas.items(), key=lambda x: x[0])]
    if gastas: L.append('- gastas: ' + ' · '.join(gastas[:5]) + (f' · e mais {len(gastas) - 5}' if len(gastas) > 5 else ''))
    if caras: L.append('- acima da sua bolsa: ' + '; '.join(f"{T.CATS[c]} ({f'de {_m(min(ps))} a {_m(max(ps))}' if min(ps) < max(ps) else f'a {_m(ps[0])}'}): {', '.join(sorted(ns, key=str.lower)[:5])}" + (f' e mais {len(ns) - 5}' if len(ns) > 5 else '') for c, (ns, ps) in sorted(caras.items())))
    return L


def raras(E, lid): return [M.materia(n, C.FEIRA_RARA_CAT) for n in C.BASE_MATERIA] if E['lugares'][lid].get('feira_rara') else []      # a matéria Rara que vai na linha da feira rara (e não na tabela)


def _linha_bem(E, pid, lid, bem):
    p = E['gente'][pid]; tem = E['lugares'][lid]['estoque'].get(bem, 0); b = C.base(bem); un = 1 if b >= 5 else 10; carrega = p.get('carga', {}).get(bem, 0)
    k = min(un, int(tem)); compra = f'{k} por {_m(custa(E, lid, bem, k, pid))}' if k else 'não há'
    q = paga(E, pid, bem, un, vista=True); return f"| {nome_bem(bem)} | {_m(tem)} | {_n(preco(E, lid, bem))} (× {_n(vezes_hoje(E, lid, bem))}) | {compra} | {_m(q)} por {un} | {_m(carrega) if carrega else ''} |"      # (variedade)


def _compra_diz(E, pid):
    """(a equipe, acertos) o que mexe no que ela paga à loja, cada coisa pelo nome dela (dizia "a sua Astúcia" fosse o que fosse: os nós, a única, o mercador do balcão)"""
    import atributos, tabelas_atributos as TA, arvore, povos, unica_gente as UG
    p = E['gente'][pid]; no, un, pv, b = arvore.mod(p, 'compra'), UG.compra(E, pid), povos.mod(p, 'preco'), UG.balcao(E, pid)
    return (['a sua Astúcia'] if TA.compra(atributos.le(E, p, 'Astúcia'), C.COMPRA - 1) < C.COMPRA - 1 else []) + (['os seus nós' if no >= un else 'a sua única'] if max(no, un) > 0 else []) \
        + ([f'{_pct(pv)} porque a loja desconfia de você'] if pv else []) + ([f'{_pct(b)} que o mercador do balcão puxa'] if b else [])


def _venda_diz(E, pid):
    """(a equipe, acertos) (a parte que a loja paga hoje pelos bens, a das peças, o que entrou nelas além da mão): a única conta UMA vez, dentro da parte, no teto da casa; a folga da loja se mede sobre ela"""
    import unica_gente as UG
    p = E['gente'][pid]; pt = parte_de(E, pid, vista=True); base = parte_peca_vista(p); v, nm = UG._parte(E, pid); vp, nmp = UG._parte(E, pid, it=dict(encantos=[])); b = UG.balcao(E, pid)      # (it: uma peça qualquer)
    ptp = min(C.parte_peca(8), base + vp + _primeira(E, pid)) if vp or _primeira(E, pid) else base; q = lambda x: f"{'+' if x > 0 else '−'}{_n(abs(x) * 100, 1).removesuffix(',0')}"
    diz = [f'{nm}: {q(v)}'] if v and nm else []; diz += [f'{nmp}: {q(vp)} nas peças'] if vp and nmp and nmp != nm else []; diz += [f'a primeira venda do dia: {q(_primeira(E, pid))}'] if _primeira(E, pid) else []
    return pt, ptp, ''.join('; ' + x for x in diz + ([f'o mercador do balcão: {q(-b)} nos bens'] if b else []))


def _mais_diz(E, pid):
    """(a equipe, acertos) o que ela lhe paga por cima da parte: o Carisma e os nós da venda, cada um com o número dele (dizia "o seu Carisma" da soma dos dois)"""
    import atributos, tabelas_atributos as TA, arvore
    p = E['gente'][pid]; return ''.join(f"; {q}: {_pct(abs(x))} {'a mais' if x > 0 else 'a menos'}" for q, x in (('o seu Carisma', TA.venda(atributos.le(E, p, 'Carisma'))), ('os seus nós', arvore.mod(p, 'venda'))) if x)


def leva_e_traz(E, pid):
    """(o jogador de ofício) O QUE O BALCÃO CONTA a quem tem mão de comércio (Iniciante): [(ganho, bem, lugar, blocos)] dos bens que hoje, comprados aqui e vendidos num lugar a até C.CONTA_ATE blocos de estrada, pagam
    a compra e sobram. Sem isto, o mercador saía com a bolsa cheia e às cegas: de cada vila só se via o preço dela. A mesa diz o bem e o lugar, sem o número (o número é do Preço do Outro Lado, a única)"""
    import unica_gente
    p = E['gente'][pid]; lid = p['lugar']; l = E['lugares'][lid]; out = []
    if (p.get('maestria') or {}).get('comércio', 0) < C.CONTA_MAO or not tem_mercado(E, lid): return []
    for d, o in unica_gente._perto(E, lid):
        if o == lid or d > C.CONTA_ATE or not tem_mercado(E, o): continue
        for b in C.bens():
            n = min(C.CONTA_LOTE, int(l['estoque'].get(b, 0)))
            if n < 1 or b not in E['lugares'][o]['estoque'] or preco(E, o, b) < C.CONTA_VALE * preco(E, lid, b): continue
            g = paga(E, pid, b, n, o, vista=True) - custa(E, lid, b, n, pid)
            if g > 0: out.append((g, b, o, d))
    return sorted(out, key=lambda x: (-x[0], x[3], x[1]))


def _balcao_conta(E, pid):
    if (E['gente'][pid].get('maestria') or {}).get('comércio', 0) < C.CONTA_MAO: return []
    v = []; ja = set()
    for g, b, o, d in leva_e_traz(E, pid):                  # um lugar por bem (o que mais paga)
        if b not in ja: ja.add(b); v.append(f"{nome_bem(b)} a {E['lugares'][o]['nome']} ({estado.tantos(d, 'bloco')})")
    return ['', '**O que o balcão conta** (a sua mão em comércio): ' + (f"hoje paga a compra levar {' · '.join(v[:4])}, os primeiros {C.CONTA_LOTE} (depois o preço de lá cede)." if v else f'hoje nada daqui, levado a um lugar a até {C.CONTA_ATE} blocos, paga a compra.')]


def ver(E, pid, mesa=False):
    """as linhas do mercado para esta pessoa: os preços do lugar ONDE ELA ESTÁ, a prateleira, o que ela carrega e o que a loja paga. Na `mesa`, o que já se explicou uma vez sai curto (explica.py)"""
    curta = lambda k: mesa and __import__('explica').sabe(E, pid, k)
    p = E['gente'][pid]; lid = p['lugar']; l = E['lugares'][lid]; pop = povo(E, lid)
    if estado.fora(E, pid): return [f"**{p['nome']} está fora, {_em(E, estado.fora(E, pid))}:** lá não há mercado. Vende-se o despojo na volta."]
    if not pop: return [f"**{l['nome']}:** não há mercado aqui (lugar sem povo contado: não se compra nem se vende)."]
    carga = p.get('carga', {}); itens = E['itens']['itens']
    cv = compra_vezes(E, pid); pq = _compra_diz(E, pid); ca = carisma(E, pid); pt, ptp, mais = _venda_diz(E, pid)      # (a equipe, acertos) a parte de hoje com a única dentro, uma vez só, e cada coisa pelo nome dela         # (a etapa dos atributos) a Astúcia na compra e o Carisma na venda (com 50, nada: a frase de sempre)
    L = [f"**{l['nome']}** · {_m(pop)} de povo · a loja tem {_m(caixa(E, lid))} de prata (sem prata, ela não compra) · comprar custa " + (f"{_pct(cv - 1)} a mais" if cv > 1 + 1e-9 else f"{_pct(1 - cv)} a menos que o preço do dia" if cv < 1 - 1e-9 else 'o preço do dia') + (f" ({', '.join(pq)})" if pq else '') + ' · '
         f"a loja paga {_pct(pt)} do preço pelos bens e {_pct(ptp)} do valor pelas peças (a sua mão em comércio: {T.MAESTRIAS.get(mao(p), mao(p))}{mais})" + _mais_diz(E, pid)
         + (f"; a folga da loja: pelos bens ela não lhe paga mais que {_pct(round(teto_venda(E, pid), 4))} do preço do dia ({_pct(C.FOLGA)} abaixo do que cobraria de você)" if pt * (1 + ca) > teto_venda(E, pid) + 1e-9 else '')]
    mg = [b for b in C.bens_magia() if l['estoque'].get(b, 0) > 0 or carga.get(b, 0) > 0]       # a magia no mercado: só o que há no lugar ou na carga
    ms = [b for b in C.bens_masmorra() if l['estoque'].get(b, 0) > 0 or carga.get(b, 0) > 0]      # a descida no mercado (etapa 4b): só o que há no lugar ou na carga
    so = [b for b in mg + ms if M.le_materia(b)[1] is None]                                     # (a equipe, a junção: a MESA cresceu) a água benta, a peçonha e a tocha não têm categoria: linha da mesma tabela
    fr = raras(E, lid); tem = [b for b in C.bens() if b not in fr and (l['estoque'].get(b, 0) > 0 or carga.get(b, 0) > 0)]; falta = [nome_bem(b) for b in C.bens() if b not in tem and C.consumo(b) and M.le_materia(b)[1] in (None, 0)]
    if (tem or so) and curta('tabela'): L += _tabela_curta(E, pid, lid, tem + so)
    elif tem or so: L += ['', '| bem | no lugar | preço do dia (× a base) | comprar | a loja paga | você carrega |', '| --- | --- | --- | --- | --- | --- |'] + [_linha_bem(E, pid, lid, b) for b in tem + so]
    if falta: L.append(f"Em falta aqui (preço no teto, × {C.FATOR_MAX:g}): {', '.join(falta)}.")
    L += _linha_rara(E, pid, lid, curta('tabela'))
    L += _linha_de_nome(E, pid, lid, mesa)      # (variedade)
    L += _balcao_conta(E, pid)                              # (o jogador de ofício) para onde levar o quê
    L += __import__('bancada').na_loja(E, pid, lid, [b for b in mg if b not in so], curta('pocoes'))     # (a bancada inteira) as poções de sempre e as novas numa linha só por categoria (eram uma tabela de 14 linhas)
    outros = [f'{_m(q)} de {nm}' for nm, q in estado.bens_ditos({b: q for b, q in carga.items() if C.base(b) is None or M.le_materia(b)[0] in C.CRIME or _sem_preco(E, pid, b)})]      # (variedade)
    if outros: L.append('A loja não negocia: ' + ', '.join(outros) + '.')
    loja = prateleira(E, lid)
    if loja and curta('loja'): L += _prateleira_curta(E, pid, loja)
    elif loja:
        novas = {}; outras = []
        L += ['', '**A prateleira** (o preço de tabela, menos o desgaste'
              + (f"; para {p['nome']}, {_n(_liga(p, vista=True) * 100, 1)} pontos a mais: o fardo do Olho de Liga" if _liga(p, vista=True) else '') + '):']
        for i, it in loja.items():                          # (a conferência do Dia 59) o preço que o comprar_peca cobra desta pessoa (o Olho de Liga já mostrado conta o fardo; o escondido, não)
            if it['dur'][0] == it['dur'][1] and not it.get('sob_medida'): novas.setdefault((it['cat'], preco_peca_de(E, pid, it, vista=True)), {}).setdefault(it['nome'].removesuffix(' ' + T.CATS[it['cat']]).removesuffix(' ' + FEM[it['cat']]), []).append(i)      # o nome sem a categoria (o título da linha já a diz), e as iguais juntas
            else: outras.append(f"- {i} {_diz_peca(it)}: {_m(preco_peca_de(E, pid, it, vista=True))} de prata")
        L += [f"- novas, a {_m(pr)} de prata cada ({T.CATS[cat]}): " + ' · '.join(f"{', '.join(ids[:3])} {nome}" + (f' (e mais {len(ids) - 3})' if len(ids) > 3 else '') for nome, ids in list(v.items())[:14]) + (f' · e mais {len(v) - 14} feitios' if len(v) > 14 else '') for (cat, pr), v in sorted(novas.items(), key=lambda x: x[0])]
        L += outras[:8] + ([f"- ... e mais {estado.tantos(len(outras) - 8, 'peça gasta', 'peças gastas')}"] if len(outras) > 8 else [])
    minhas = [(i, it) for i, it in itens.items() if it.get('dono') == pid and _e_peca(it)]
    bc = diz_balcao(E, lid)                                 # O BALCÃO dito antes da venda (a etapa do Dia 310): quanto a loja paga hoje e quando volta ao preço inteiro; livre, a regra numa frase
    if curta('balcao'):
        L += ['**O balcão** ' + (f'hoje paga {bc}.' if bc else 'livre: paga o preço inteiro pela primeira peça.') + (' **As suas peças**, o que a loja paga hoje por uma: ' + ' · '.join(f"{i} {_diz_peca(it)}: {_m(paga_peca(E, pid, it, vista=True))}" for i, it in guarda[:8]) + (f' · e mais {len(guarda) - 8}' if len(guarda) > 8 else '') if (guarda := [(i, it) for i, it in minhas if not it.get('uso')]) else '')]
        minhas = bc = None
    if minhas or bc: L += ['', f"**O balcão** (a loja comprando peça sua: {_pct(ptp)} do valor, {1 - C.FARTA:.0%} a menos por igual que ela já tem): " + (f'hoje paga {bc}.' if bc else
                     f"livre, paga o preço inteiro pela primeira; cada peça vendida tira {1 - C.BALCAO:.0%} da seguinte, seja qual for (a obra nova, de autor vivo, pesa mais: a Incomum por 2, a Rara por 4; a achada ou tomada, por 1), e um lugar se desocupa a cada {C.balcao_dias(l.get('tipo'))} dias.")]
    if minhas: L += ['**As suas peças** (o que a loja paga hoje por uma; a que está em uso não se vende sem guardar): '
                     + ' · '.join(f"{i} {_diz_peca(it)}{' EM USO' if it.get('uso') else ''}: {_m(paga_peca(E, pid, it, vista=True))}" for i, it in minhas[:8]) + (f' · e mais {len(minhas) - 8}' if len(minhas) > 8 else '')]
    if curta('tabela'): return L + ['Negociar não gasta bloco (`mercado.py ...`): `comprar BEM N` · `vender BEM N` · `vender tudo` · `comprar ITEM` · `vender ITEM` · `preco BEM N` · tudo, com os ids e os preços: `mercado.py ver`']
    L += ['', 'Negociar não gasta bloco (`python3 mercado.py ...`): `comprar BEM N` · `vender BEM N|tudo` · `vender tudo` (a cesta: um troco só) · `comprar ITEM` · `vender ITEM` · `preco BEM N` (só olha)']
    return L


def mesa(E):
    """as linhas do mercado para a MESA.md: os preços do lugar onde o personagem está"""
    pid = estado.eu(E)
    if not pid: return []
    if estado.fora(E, pid): return []                        # quem está no ermo não tem mercado à frente: a MESA não o mostra
    return ['## O mercado'] + ver(E, pid, mesa=True)


def preco_de_peca(E, pid, iid, it):
    """(o jogador de ofício) `mercado.py preco ITEM`: o que a loja daqui paga por uma peça dele, ou o que pede por uma da prateleira, sem negociar nada. Só se sabia vendendo, ou pela MESA"""
    lid = E['gente'][pid]['lugar']
    if not _e_peca(it): sys.exit(f"{_diz_peca(it)}: a loja não negocia isto")
    if it.get('dono') == pid:
        q = paga_peca(E, pid, it, lid, vista=True); tem = caixa(E, lid); k = iguais(E, lid, it)
        return (f"{_diz_peca(it)}: a loja {estado.de(E, lid)} paga {_m(q)} de prata por ela, hoje" + (f" (e tem {_m(tem)} no caixa)" if tem < q else '') + (f"; já tem {k} {'igual' if k == 1 else 'iguais'} na prateleira" if k else '')
                + ('; está em uso: guarde antes (`ato.py tirar ' + iid + '`)' if it.get('uso') else '') + '.' + ''.join('\n' + x for x in G.junta('peca.mostra', E, it, pid)))      # (variedade)
    if it.get('dono') is None and it.get('onde') == lid and iid in {x['id'] for x in prateleira(E, lid)}: return f"{_diz_peca(it)}: a loja pede {_m(preco_peca_de(E, pid, it, vista=True))} de prata (`mercado.py comprar {iid}`)." + ''.join('\n' + x for x in G.junta('peca.mostra', E, it, pid))      # (variedade)
    sys.exit(f"{_diz_peca(it)}: não é sua, nem está na prateleira daqui")


def diz_preco(E, pid, bem, n=1):
    """quanto custam n e quanto a loja paga por n, aqui e agora, sem negociar nada"""
    p = _vivo(E, pid); lid = p['lugar']; l = _loja(E, lid); it = E['itens']['itens'].get(str(bem))
    if it: return preco_de_peca(E, pid, bem, it)
    if (x := _sem_preco(E, pid, bem)): return f'O preço: ? {x[:1].upper() + x[1:]}.'      # (variedade)
    b = _base(bem); n = _quantos(n); tem = l['estoque'].get(bem, 0); k = min(n, int(tem))
    if n > 10000: sys.exit(f'a conta do preço vai até 10.000 por vez (veio {_m(n)}): o preço anda a cada unidade')      # (a equipe, acertos) um número sem tamanho prendia a máquina
    L = [f"{nome_bem(bem)} {_em(E, lid)}: base {_n(b)} · preço do dia {_n(preco(E, lid, bem))} (× {_n(vezes_hoje(E, lid, bem))}) · no lugar {_m(tem)} (o alvo: {_m(round(alvo(E, lid, bem)))})"]      # (variedade)
    L.append(f"Comprar {_m(k)}: {_m(custa(E, lid, bem, k, pid))} de prata" + (f' (o lugar só tem {_m(tem)})' if k < n else '') if k else 'Comprar: não há no lugar.')
    q = paga(E, pid, bem, n, vista=True); pct = min(parte_de(E, pid, vista=True) * (1 + carisma(E, pid)), teto_venda(E, pid))      # (a equipe, acertos: com a única) (o conserto da prata) a parte de verdade: com o Carisma, e dentro da folga da loja (dizia 80% a quem ela pagava 88%)
    L.append(f"Vender {_m(n)}: a loja paga {_m(q)} de prata ({pct:.0%} do preço)" + (f"; ela tem {_m(caixa(E, lid))}" if caixa(E, lid) < q else '') + (f"; você carrega {_m(p.get('carga', {}).get(bem, 0))}" if p.get('carga', {}).get(bem, 0) < n else ''))
    ps = _passos(E, pid, bem)                               # (a equipe, a estrada) o regateio ganho hoje muda a conta do negócio: o `preco` dizia o preço sem ele, e a loja cobrava outro
    if ps: L.append('Com o regateio que você ganhou hoje: ' + (f"comprar {_m(k)} sai por {_m(custa_regateado(E, lid, bem, k, pid, ps))}; " if k else '') + f"vender {_m(n)} rende {_m(paga_regateado(E, pid, bem, n, ps))} (vale no próximo negócio de {nome_bem(bem)} nesta loja)")
    return '\n'.join(L) + __import__('unica_gente').vizinhos(E, pid, bem)      # (a etapa 310, a parte 10) o Preço do Outro Lado


# ---------- a linha de comando ----------
@G.na_tela      # (variedade)
def main(a=None):
    a = sys.argv[1:] if a is None else list(a)
    a = __import__('porta').por_nome(a)                     # (a equipe, porta) o bem pelo nome, com espaço e sem crase: `comprar poção de cura Comum` é `comprar cura:0 1`
    if not a: print(__doc__); return
    op = dict(x.split('=', 1) for x in a if '=' in x); pos = [x for x in a if '=' not in x]
    if not pos or pos[0] not in ('ver', 'preco', 'comprar', 'vender', 'funda', 'magia', 'masmorra', 'rara'): print(__doc__); return
    pos = __import__('sombra').palavras('mercado', pos, op)      # (o que sobra) a palavra e a opção que o comando não conhece recusam aqui: tabelas_palavras.py
    if pos[0] not in ('ver', 'magia', 'masmorra', 'rara') and len(pos) < 2:                    # uma frase por erro, em vez do uso inteiro
        sys.exit(dict(preco='diga de que bem quer o preço: `python3 mercado.py preco comida 10`', funda='diga quanta gente tem o lugar, em número inteiro (1 ou mais): `python3 mercado.py funda 400 "como foi"`')
                 .get(pos[0], f'diga o que {pos[0]}: um bem e quantas unidades (`python3 mercado.py {pos[0]} comida 3`) ou o id de uma peça (`python3 mercado.py {pos[0]} i0007`)'))
    if pos[0] == 'funda' and (not pos[1].isdigit() or int(pos[1]) < 1): sys.exit(f'o povo de um mercado é um número inteiro, 1 ou mais (veio "{pos[1]}"): `python3 mercado.py funda 400 "como foi"`')
    E = estado.carrega(); pid = op.get('quem') or estado.eu(E)
    if pid not in E['gente']: sys.exit(estado.falta_pessoa(pid))
    if pos[0] == 'ver': print('\n'.join(ver(E, pid))); return
    if pos[0] == 'magia':
        out = funda_magia(E, E['gente'][pid]['lugar'], como=pos[1] if len(pos) > 1 else ''); estado.grava(E); print(out); return
    if pos[0] == 'masmorra':
        out = funda_masmorra(E, E['gente'][pid]['lugar'], como=pos[1] if len(pos) > 1 else ''); estado.grava(E); print(out); return
    if pos[0] == 'rara':
        out = funda_rara(E, E['gente'][pid]['lugar'], como=pos[1] if len(pos) > 1 else ''); estado.grava(E); print(out); return
    if pos[0] == 'preco': print(diz_preco(E, pid, pos[1], pos[2] if len(pos) > 2 else 1)); return
    e_item = pos[1] in E['itens']['itens']
    if e_item: __import__('sombra').sobrou('mercado', [x for x in pos[2:] if x not in ('1', 'quebra')], f'{pos[0]} {pos[1]} (a peça é uma só)')
    if pos[0] == 'vender' and pos[1:] == ['tudo']: out = vender_cesta(E, pid)['texto']
    elif pos[0] == 'comprar' and e_item: out = comprar_peca(E, pid, pos[1])['texto']
    elif pos[0] == 'vender' and e_item: out = vender_peca(E, pid, pos[1], quebra='quebra' in pos[2:])['texto']
    elif pos[0] == 'comprar' and len(pos) > 2: out = comprar(E, pid, pos[1], pos[2])['texto']
    elif pos[0] == 'vender' and len(pos) > 2: out = vender(E, pid, pos[1], pos[2])['texto']
    elif pos[0] == 'funda': out = funda(E, E['gente'][pid]['lugar'], int(pos[1]), como=pos[2] if len(pos) > 2 else '')
    else: sys.exit(f'diga quantas unidades de "{pos[1]}" (ou o id de uma peça do Livro de Itens: i0007). Veja o uso: python3 mercado.py')
    estado.grava(E)                                         # grava ANTES de falar
    print(out)
    import ato
    print(ato.ultima_linha(E, pid, prata=_m))


if __name__ == '__main__':
    __import__('ganchos').tela_inteira()      # (variedade)
    import signal; hasattr(signal, 'SIGPIPE') and signal.signal(signal.SIGPIPE, signal.SIG_DFL)      # a saída cortada (`| head`) acaba o comando calada, sem erro de programa: tudo já foi gravado antes de falar
    if __import__('unica_gente').comando('mercado'): sys.exit()      # (a etapa 310, a parte 10) a ordem de uma única da gente
    main()
