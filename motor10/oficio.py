#!/usr/bin/env python3
"""oficio.py — MOTOR 10: O OFÍCIO. Forjar é uma obra de vários dias, com matéria contada, que pode falhar e custa caro.
Consertar é o pão do ferreiro. Ajustar faz a peça servir a um dono. Tudo por evento; os números moram no tabelas_oficio.py.

  A FAIXA (a parte 2, fase 1a; projeto/etapa_efeitos/DESENHO.md, seção 5): a categoria sai da soma; os EFEITOS saem de quanto faltou para a CD de cima (a régua:
    faltou até 3, 4 efeitos; 4 a 8, 3; 9 a 13, 2; 14 a 25, 1; 26 ou mais, nenhum; na categoria do teto, no máximo 2), mais 1 por cada 20 (2 no do acaso), até o teto de efeitos
    (Comum 2, Incomum e Rara 4, Épica e Única 5, Lendária e Mítica 6, Primordial 7); o que passa vira CHEIO. Os doze efeitos de ferramenta (o prumo, a têmpera, o lastro...). REGRAS 7.3, 7.6, 7.14 a 7.16.
  FORJAR, NA FORJA E NO COURO: A LEI DO VALOR EM QUATRO PARTES (decisão do jogador, Dia 310: tudo o que ele sobe conta na forja). A CATEGORIA dita no comando é a da OBRA, o que
    entra nela (a matéria da categoria; do Épico para cima, a matéria Rara e um NÚCLEO da categoria), e dá os blocos (3^k, PESADOS, numa oficina). A categoria da PEÇA sai da soma,
    uma vez, no último bloco: QUATRO dados, um por parte, cada um 1d20 que rola de novo no 20 e soma:
      MATÉRIA    Percepção + Inteligência, a matéria (Comum 0, Incomum 20, Rara 40), o núcleo (+20 por categoria acima), a receita
      PROCESSO   Vigor + Sabedoria (com núcleo, Afinidade + Sabedoria), a oficina, o fogo
      TÉCNICA    Força + Agilidade (no couro, a Agilidade em dobro), o martelo de forja e a tenaz, a bigorna, o dom, a árvore, a pena do corpo
      ACASO      a Sorte em dobro, o ajudante; o 20 dele vale DOIS efeitos   ·   ou PACIÊNCIA: a Vontade em dobro, o dado não explode nem pesa no 1 e no 20, metade a mais dos blocos
    Cada atributo dá 5 com 50, mais 1 a cada 5 pontos; a MÃO (a maestria, 0 a 8) soma em cada parte. O CAPRICHO (uma parte, ao abrir): ela rola duas vezes e fica a melhor; metade a
    mais dos blocos. A peça sai na maior categoria cuja CD o total alcança (Comum 80, Incomum 120, Rara 160, Épica 204, Única 260, Lendária 324), até o TETO (com núcleo, a categoria
    dele; sem núcleo, uma acima da matéria e nunca acima da Rara; subir acima da matéria pede mão de Treinado: a PORTA DO DEGRAU); abaixo de 80, a matéria se perde.
    OS DADOS: cada 20 dá +1 efeito; dois em 20, a peça sobe; um em 1, um efeito a menos; dois em 1, cai uma (a faixa fica); três em 1, perde (REGRAS 7.3 e 7.6).
  O ENCANTO (o foco e o amuleto) segue com a categoria escolhida: UM teste contra 28 + 6 × k; falhar por menos de 5, uma categoria abaixo; por 5 ou mais, a matéria some.
  A OBRA FICA ABERTA entre um dia e outro: a matéria entra quando ela abre, os blocos somam, o ato para quando o corpo pede, o teste só sai quando os blocos fecham.
  O PREPARO tem alcance: receita e ajudante (da pessoa), fogo e bigorna (do lugar), +2 cada um, só na obra da categoria que ele alcança.
  A MAESTRIA do ofício (forja; couro, para a armadura de couro) sobe por blocos de bancada; de Mestre para cima pede um feito (uma obra nascida).
  CONSERTAR: você na bancada (tempo e um pouco de matéria; pede a mão da categoria), ou pago à oficina do lugar (2% do preço por ponto).
  AJUSTAR (sob medida): grava o dono na peça; o grau (1 a 4) sai da mão de quem ajusta; custa blocos e um teste (2d20 + a média dos dois atributos da técnica ÷ 10 + a mão e a bancada).
  A BANCADA SERVE A TODO OFÍCIO (etapa da magia): a forja e o couro na oficina; o ENCANTO na mesa de runas (o foco e o amuleto se forjam ali, com a mão de encanto,
    e a gravação de um feitiço numa peça é obra dele: encanto.py); a ALQUIMIA na botica (a leva: alquimia.py); o jornal também no santuário (fé). A obra é uma só:
    abre com a matéria, soma blocos, e o teste sai quando os blocos fecham; quem remata a leva e a gravação é o módulo dela.

Uso (o personagem do jogador, ou quem=ID):
  python3 oficio.py ver                                   a oficina daqui, a sua mão, o preparo, as obras abertas, a matéria que você carrega
  python3 oficio.py pede arma FAMILIA CATEGORIA           o que a obra pede (matéria, núcleo, blocos), a conta das quatro partes, o que mais paga e as escolhas, sem abrir nada
  python3 oficio.py pede armadura MATERIAL CATEGORIA [cobre=cabeça]   ·   python3 oficio.py pede escudo CATEGORIA
  python3 oficio.py forjar arma FAMILIA CATEGORIA ["Nome"] [blocos=N] [nucleo=ID]    abre a obra (a matéria entra) e trabalha N blocos
  python3 oficio.py forjar armadura MATERIAL CATEGORIA ["Nome"] [cobre=tronco,braços,pernas] [blocos=N] [nucleo=ID]    (elmo: cobre=cabeça)
  python3 oficio.py forjar escudo CATEGORIA ["Nome"] [blocos=N] [nucleo=ID]
  python3 oficio.py pede|forjar ... quarto=acaso|paciencia capricho=materia|processo|tecnica|acaso|paciencia     (o Dia 310; a forja e o couro) as duas escolhas de quem forja, ditas ao abrir
                                                          a obra e guardadas nela; o padrão é o acaso, sem capricho; cada uma das outras custa metade a mais dos blocos (o `pede` mostra todas)
  python3 oficio.py forjar foco FORMA CATEGORIA ["Nome"] · forjar amuleto CATEGORIA ["Nome"]    (etapa da magia) no ofício do encanto, na mesa de runas (o mesmo que encanto.py fazer)
  python3 oficio.py forjar gazua CATEGORIA ["Nome"] [blocos=N]       (etapa 4b) a ferramenta do ladino, como a adaga: 1 de metal da categoria
  python3 oficio.py forjar armadura MATERIAL CATEGORIA ... talhe=miúdo     (etapa 4b) a armadura do corpo miúdo (o pequenino, o gnomo): a mesma matéria, o mesmo teste
                                                          (ou para=ID: a armadura sai no corpo dessa pessoa, miúda ou de gente)
  python3 oficio.py continua [OBRA] [blocos=N]            mais N blocos na obra aberta (sem N: até fechar, ou até o corpo parar)
  python3 oficio.py larga OBRA                            abandona a obra. ANTES dos dados: a matéria que já foi ao fogo se perde; o núcleo fica. DEPOIS dos dados (a PEÇA RUBRA):
                                                          a obra já aconteceu, e largar leva a matéria E O NÚCLEO (a leva e a gravação com o dado que falhou fecham como ele mandou)
  python3 oficio.py consertar ITEM [pontos=N] [pago]      devolve durabilidade: você na bancada, ou `pago` à oficina do lugar
  python3 oficio.py ajustar ITEM [para=ID] [blocos=N]     sob medida para alguém que está aqui (sem para: para você)
  python3 oficio.py jornal N [oficio=forja|couro|alquimia|encanto|fé]    N blocos de bancada a serviço do lugar (a oficina, a botica, a mesa de runas ou o santuário;
                                                          ele paga o seu salário por bloco, até a jornada:
                                                          2 blocos pagos por dia, contados junto com o `ato.py trabalhar`; depois disso a bancada é sua, sem paga)
  python3 oficio.py pede|forjar ferramenta martelo|tenaz CATEGORIA ["Nome"]     as FERRAMENTAS (a Lei do Valor): o martelo de forja (2 de metal, 1 de madeira) e a tenaz
                                                          (1 de metal, 1 de madeira), cada um +1, +3, +5, +7, +9, +11 do Comum ao Lendário; `ferramenta forja|couro CAT`, o jogo
                                                          (os dois de uma vez); a afinada +1; os poderes da Rara para cima (REGRAS 7.14)
  python3 oficio.py efeito ITEM [CHAVE|auto] [cheio] [emprestado] [perde]    (a parte 2, fase 1a) escolhe UM dos efeitos por escolher da peça (cada escolha, um evento): sem CHAVE,
                                                          a lista do que cabe (a porta pela força, o número, o cheio, o que vale); `auto`, pela sua receita; `cheio`, o número da
                                                          categoria de cima num efeito de número (o de número que é o último lugar do cheio o leva sozinho); `perde`, escolher assim
                                                          mesmo o que deixa um cheio sem efeito de número onde cair (sem `perde`, a escolha é recusada, com a frase).
                                                          DA FASE 1b, A PEÇA DE LUTA TAMBÉM ESCOLHE, pelo catálogo de luta (tabelas_efeitos; `efeitos.py ver ITEM`):
                                                          a arma, a armadura, o escudo, o foco e o amuleto (e os que a 1a guardou por escolher); a Caçadora pede contra=TIPO
  python3 oficio.py efeito ITEM sorteia                  (o Dia 323) no mundo com o sorteio ligado: os efeitos por escolher saem ao acaso (a obra nova já nasce sorteada)
  python3 oficio.py receita [TIPO chave,chave|nada]      a SUA RECEITA, uma ordem que vale sempre (TIPO: martelo, tenaz, jogo, ou ferramenta para todas; e, da fase 1b, arma, armadura,
                                                          escudo, foco, amuleto: `oficio.py receita arma gume,critico,certeira`; a Caçadora com o tipo, cacadora:bicho): a peça que nasce com efeitos
                                                          escolhe por ela, na hora, e a mesa só relata (`oficio.py receita tenaz prumo,afinada,fagulha`); sem nada, mostra as suas
  python3 oficio.py batiza ITEM|BEM "Nome"                (a bancada inteira) dá nome à peça que você fez ou à que já conhece a sua mão; a obra SUA (a peça, a poção, o frasco, a pedra) vira RECEITA PRÓPRIA:
                                                          mais prumo ou mais teste a cada obra dela · `batiza esquece "Nome"` larga a receita, e a vaga volta
  python3 oficio.py entrega [ITEM|BEM]                    entrega a ENCOMENDA COM HISTÓRIA que você aceitou, onde mora quem pediu (sem dizer o quê: a obra sua que serve)
  python3 oficio.py forjar arma|armadura|escudo ... reforca=ITEM      O REFORÇO DA PEÇA DE LUTA: a que CRESCE COM O DONO (o laço no grau 3) sobe de categoria e guarda o nome, a história e os efeitos, pelo preço da obra nova
  python3 oficio.py forjar ferramenta FORMA CAT reforca=ITEM   (o turno 77) O REFORÇO: a ferramenta própria volta à bigorna com a matéria da obra; a soma é a da obra nova; sai acima dela: ela sobe e guarda os efeitos; senão fica como estava e a matéria se gasta
  python3 oficio.py forjar ... molde=CHAVE                (com o MOLDE DE MESTRE de uma ferramenta Lendária em uso) o efeito dito ao abrir: a peça que sai na categoria da obra ou acima nasce com ele
  python3 oficio.py forjar arma ... rancor=QUEM          (fase 5a) A OBRA COM RANCOR (a vingança contra alguém com nome, ou o luto de alguém com nome morto): a arma Épica ou acima,
                                                          com um efeito por escolher, nasce com a SEDE (ele toma esse lugar) e maldita (a maldição só anda pelo uso; quebra com a contrapeça)
  python3 oficio.py efeito ITEM CHAVE vidro               (fase 5a) O EFEITO DE VIDRO: um de regra da força de cima, ou um de número com o valor de duas categorias acima; quando o dono cai
                                                          numa luta, a peça se parte (durabilidade 0) e o efeito de vidro some. Uma porta adiantada por peça (o vidro, a Sede ou o degrau)
  AS HABILIDADES ÚNICAS (a etapa 310, a parte 10; cada uma só para quem a tem, e `unica.py ver` diz quais; o `pede` com a mesma palavra diz a conta exata, com e sem ela):
  python3 oficio.py pede|forjar ... firme | rebite | dente=BICHO | runa=FEITIÇO | azeda=FRASCO | sem_lenha | solda=MATÉRIA | casca | empenha | carcaca=SER | real | fria | uma_vez | fole | vigilia
                                    | para=INIMIGO | para=QUEM promessa      o que se diz ao abrir a obra
  python3 oficio.py martelada OBRA parte=P · avesso OBRA parte=P · cinza OBRA parte=P · brasa OBRA parte=P · sede OBRA parte=P      A PEÇA RUBRA: com os quatro dados na mesa, a obra
                                    pára só para quem tem uma destas; `python3 oficio.py fecha OBRA` a deixa como está (lá onde ela está). Retomar não rola outra vez; e LARGAR a peça rubra
                                    perde a matéria e o núcleo (os dados já caíram: a obra aconteceu)
  python3 oficio.py atica OBRA · acende · hoste consertar|fazer [ARMA] · pedra ITEM · consertar ITEM junto=ITEM,ITEM · derrete ITEM      na bancada
  python3 oficio.py assenta ITEM · empena · forrar ITEM · ferve ITEM contra=fogo|veneno|feitiço [em=FRASCO] · enterra ITEM[,ITEM]      o que se põe na peça pronta
  python3 oficio.py preparo receita|ajudante|fogo|bigorna CATEGORIA|nada "como foi ganho" [oficio=alquimia|encanto]     o Mestre registra um preparo ganho no mundo
                                                          (a alquimia: receita, ajudante, fogo, vidraria; o encanto: receita, ajudante, tinta, pedra)
  python3 oficio.py oficina NIVEL|nada "como foi"         o Mestre registra a oficina do lugar onde a pessoa está (0 a 4; nada: o lugar fica sem)
FAMILIA: adaga espada maça machado martelo lança montante alabarda malho arco besta · MATERIAL: couro malha placa · e a gazua (sem família): forjar gazua CATEGORIA
CATEGORIA: Comum Incomum Raro Épico Único Lendário
"""
import math, sys
import tabelas as T
import tabelas_mundo as M
import tabelas_oficio as O
import tabelas_efeitos as TE
import estado, ato, corpo, teste, talento
import tabelas_vestes_coro as TVC      # (variedade)
from itens import item, cat_i, rotulo, tem as item_tem, EFEITOS, ESCOLHE_NAO
import ganchos as G      # (variedade)

PECAS = ('arma', 'armadura', 'escudo')
FORJA = PECAS + O.PECAS_ENCANTO + O.PECAS_LADINO + O.PECAS_FERRAMENTA      # o que se forja (o foco e o amuleto, no ofício do encanto; a gazua e a ferramenta, na oficina)
SEM_FAMILIA = ('escudo', 'amuleto', 'gazua')                # o que se forja sem família, forma nem material: só a categoria
FEM = ['Comum', 'Incomum', 'Rara', 'Épica', 'Única', 'Lendária', 'Mítica', 'Primordial']       # a categoria, quando o nome que vem antes é feminino (a peça, a obra)


# ---------- o dado, contado (para dizer a chance antes de abrir a obra) ----------
def _somas():
    """a distribuição de 2d20 em que cada 20 rola de novo e soma (como o teste.py rola)"""
    um = {}
    for k in range(5):
        for x in range(1, 20): um[20 * k + x] = 0.05 ** (k + 1)
    dois = {}
    for a, pa in um.items():
        for b, pb in um.items(): dois[a + b] = dois.get(a + b, 0) + pa * pb
    return dois
_SOMAS = _somas()


_D4 = {0: {0: 1.0}}
_MEMO = {}                  # (o peso, turno 52) as contas exatas da Lei do Valor já feitas (dist_valor, dist_efeitos): puras, pelos números do tabelas_oficio
def d4_dist(n):
    """(o peso, turno 41) a soma de n d4: {soma: chance}"""
    n = int(n or 0)
    if n not in _D4:
        d = {}
        for s, q in d4_dist(n - 1).items():
            for x in range(1, T.DADO_ATR + 1): d[s + x] = d.get(s + x, 0) + q / T.DADO_ATR      # (turno 50) o d6
        _D4[n] = d
    return _D4[n]


def chance_de(precisa, n4=0):
    """a chance de 2d20 (com o 20 que rola de novo) e mais os n4 d4 do atributo dar `precisa` ou mais"""
    if n4: return sum(w * chance_de(precisa - s) for s, w in d4_dist(n4).items())
    return min(1.0, sum(p for s, p in _SOMAS.items() if s >= precisa))


def chances(soma, contra, n4=0, folga=0):
    """(acerta, sai uma abaixo, perde tudo) para quem soma `soma` ao 2d20 (e os n4 d4) contra `contra`; a `folga` (a equipe, catálogo: a Medida Certa, o Traço Fiel) é a falha por pouco que ainda acerta"""
    acerta = chance_de(contra - soma - folga, n4); pouco = chance_de(contra - soma - (O.POR_POUCO - 1), n4) - acerta
    return acerta, pouco, max(0.0, 1 - acerta - pouco)


# ---------- ler: a oficina, a mão, o preparo, a conta ----------
def _vivo(E, pid): return estado.presente(E, pid, 'trabalhar na bancada')        # vivo e no lugar onde mora: quem saiu para o ermo não forja nem conserta


def oficina(E, lid):
    """o nível da oficina do lugar (0 a 4), ou None se o lugar não tem oficina"""
    v = E['lugares'][lid].get('oficina')
    if v is None or v is False or not isinstance(v, (int, float)): return None
    return max(0, min(len(O.OFICINAS) - 1, int(v)))


def nome_oficina(v): return f'{O.OFICINAS[v]} (+{v})'


def banca(E, lid, oficio='forja'):
    """o nível da bancada do ofício no lugar (0 a 4): a oficina (forja, couro), a mesa de runas (encanto), a botica (alquimia), o santuário (fé); None se o lugar não a tem"""
    if O.BANCA.get(oficio, 'oficina') == 'oficina': return oficina(E, lid)
    v = E['lugares'][lid].get(O.BANCA[oficio])
    return None if not isinstance(v, int) or isinstance(v, bool) else max(0, min(M.BANCADA_MAX, v))


def banca_dele(E, pid, lid, oficio='forja'):      # (variedade)
    """(variedade) a banca do lugar; onde não há, a bigorna de carroça dele, armada ali (oficina_viva.carroca), serve de oficina de nível 0"""
    v = banca(E, lid, oficio)      # (variedade)
    if v is None and G.vale(E) and O.BANCA.get(oficio, 'oficina') == 'oficina' and (f := getattr(estado.da_etapa('oficina_viva'), 'carroca', None)) and f(E, pid, lid): v = 0      # (variedade)
    return v      # (variedade)


def nomes_banca(oficio):
    import tabelas_magia_mundo as W
    return dict(encanto=W.RUNAS, alquimia=W.BOTICAS, fé=['altar', 'capela', 'santuário', 'templo', 'grande templo']).get(oficio, O.OFICINAS)
def nome_banca(oficio, v): return f'{nomes_banca(oficio)[v]} (+{v})'
def evento_de(oficio, tipo='forjar'): return O.EVENTO_OFICIO.get(oficio, tipo if tipo in ('forjar', 'ajustar') else 'forjar')        # o tipo de evento do trabalho na bancada deste ofício
def _sem_banca(E, lid, oficio):
    nome = dict(encanto='mesa de runas', alquimia='botica', fé='santuário').get(oficio, 'oficina')
    return f"{E['lugares'][lid]['nome']} não tem {nome}"
def _fam(x): return x.get('forma') if x.get('tipo') == 'foco' else O.chave_ferramenta(x.get('forma') or 'jogo', x.get('oficio')) if x.get('tipo') == 'ferramenta' else x.get('familia')        # o foco leva a forma, e a ferramenta a forma ou o ofício do jogo, onde a arma leva a família
def mao(p, oficio='forja'): m = p.get('maestria'); return m.get(oficio, 0) if isinstance(m, dict) else 0             # a maestria no ofício (0 a 8)
def bancada(p, oficio='forja'): t = p.get('treino'); return t.get(oficio, 0) if isinstance(t, dict) else 0         # os blocos de bancada já feitos


def tabela_preparos(oficio='forja'):
    """os quatro preparos do ofício: a forja e o couro (receita, ajudante, fogo, bigorna); a alquimia (receita, ajudante, fogo, vidraria); o encanto (receita, ajudante, tinta, pedra)"""
    import tabelas_magia_mundo as W
    return dict(alquimia=W.PREPAROS_ALQUIMIA, encanto=W.PREPAROS_ENCANTO).get(oficio, O.PREPAROS)


def preparos(E, pid, lid=None, oficio='forja'):
    """{os quatro preparos do ofício: o índice da categoria que ele alcança, ou None se não há}"""
    p = E['gente'][pid]; l = E['lugares'][lid or p['lugar']]; out = {}; do_lugar = l.get('preparo') if isinstance(l.get('preparo'), dict) else {}
    for nome, (de, chave) in tabela_preparos(oficio).items():
        v = p.get('marca', {}).get(chave) if de == 'pessoa' else do_lugar.get(chave)
        out[nome] = int(v) if isinstance(v, (int, float)) and not isinstance(v, bool) else None
    fm = (p.get('marca') or {}).get('fogo_manso')            # (a segunda leva) o fogo manso de hoje conta como o fogo, ou, se o fogo já chega, como o ajudante
    if 'fogo' in out and isinstance(fm, dict) and fm.get('dia') == E['relogio']['dia']:
        nome = next((k for k in ('fogo', 'ajudante') if out[k] is None or out[k] < fm['cat']), None)
        if nome: out[nome] = fm['cat']
    return out


def preparo(E, pid, cat, lid=None, oficio='forja'):
    """o preparo que vale numa obra de categoria `cat`: +2 por preparo que a alcança, até +8"""
    return min(O.PREPARO_MAX, O.PREPARO_CADA * sum(1 for v in preparos(E, pid, lid, oficio).values() if v is not None and v >= cat))


def ferramentas(E, pid, oficio='forja'):
    """(a Lei do Valor) as ferramentas deste ofício que a pessoa tem, inteiras: a melhor no lugar do MARTELO DE FORJA e a melhor no lugar da TENAZ (o jogo, da parte 1,
    serve nos dois lugares). Devolve {martelo: (id, item) | None, tenaz: (id, item) | None}"""
    out = dict(martelo=None, tenaz=None)
    if oficio not in O.FERRAMENTA_OFICIOS: return out
    boas = [(k, it) for k, it in E['itens']['itens'].items() if it.get('tipo') == 'ferramenta' and it.get('oficio') == oficio and it.get('dono') == pid and it['dur'][0] > 0]
    chave = lambda x: (x[1]['cat'], len(x[1].get('efeitos') or []), bool(item_tem(x[1], 'afinada')), x[0])     # a de maior categoria; no empate, a de mais efeitos (fase 1a), depois a afinada
    for lugar in ('martelo', 'tenaz'):
        cabem = [x for x in boas if (x[1].get('forma') or 'jogo') in (lugar, 'jogo')]
        if cabem: out[lugar] = max(cabem, key=chave)
    if oficio == 'forja' and G.viva(E) and (av_ := estado.da_etapa('armas_var')): out = av_.ferramenta(E, pid, out)      # (variedade) o martelo de dois ofícios
    return out


def efeitos_em_uso(E, pid, oficio='forja'):
    """(a parte 2, fase 1a) os EFEITOS DAS FERRAMENTAS EM USO (a do lugar do martelo e a do lugar da tenaz; o jogo que está nos dois vale uma vez): o mesmo efeito em duas
    não soma (vale o maior), menos o PRUMO, que soma até PRUMO_MAX. Devolve {prumo, tempera, remendo (os de número), e cada um dos outros: True/False; de: {chave: [ids]}}"""
    fx = dict(prumo=0, tempera=0, remendo=0, de={})
    usadas = {x[0]: x[1] for x in ferramentas(E, pid, oficio).values() if x}
    em = G.primeiro('oficio.emprestado', E, pid, oficio) if G.vale(E) else None      # (variedade) o efeito da ferramenta de outro, nesta obra: (o id da peça dele, a peça com esse efeito só)
    if em and em[0] not in usadas: usadas[em[0]] = em[1]
    for iid, it in usadas.items():
        for e in it.get('efeitos') or []:
            k = e.get('chave') if isinstance(e, dict) else None
            if k not in O.FERRAMENTA_EFEITOS: continue
            fx['de'].setdefault(k, []).append(iid)
            v = O.valor_ferramenta(k, it['cat'], bool(e.get('cheio')))
            if k == 'prumo': fx['prumo'] += v
            elif k == 'tempera': fx['tempera'] = max(fx['tempera'], v)
            elif k == 'remendo': fx['remendo'] = O.REMENDO_BLOCO
            else: fx[k] = True
    fx['prumo'] = min(O.PRUMO_MAX, fx['prumo'])
    return fx


def valor_ferramentas(E, pid, oficio='forja'):
    """o que as ferramentas somam (a Lei do Valor): o martelo de forja e a tenaz, cada um pela categoria dele, e a afinada (obra-prima) mais VALOR_AFINADA uma vez.
    Devolve (martelo, tenaz, a maior categoria entre as duas ou None)"""
    f = ferramentas(E, pid, oficio); vm = vt = 0; cats = []
    if f['martelo']: it = f['martelo'][1]; vm = O.VALOR_MARTELO[min(it['cat'], len(O.VALOR_MARTELO) - 1)]; cats.append(it['cat'])
    if f['tenaz']: it = f['tenaz'][1]; vt = O.VALOR_TENAZ[min(it['cat'], len(O.VALOR_TENAZ) - 1)]; cats.append(it['cat'])
    if any(x and item_tem(x[1], 'afinada') for x in f.values()): vm += O.VALOR_AFINADA
    return vm, vt, (max(cats) if cats else None)


def _bonus_teste(p, oficio):
    """o bônus do atributo no TESTE DE PASSAR da bancada, de agora (o nascimento, o nível e o uso: tudo o que ele sobe conta), pela régua dele (÷ 10). Na forja e no couro (o
    ajuste), a média dos dois atributos da TÉCNICA do ofício (o Dia 310); nos outros (o encanto, a alquimia), a Afinidade. Devolve (o bônus, os atributos que entram)"""
    at = p['atributos']; quais = O.atributos_da_parte('tecnica', oficio) if oficio in O.VALOR_OFICIOS else ('Afinidade',)
    return O.bonus_teste(sum(at[a] for a in quais) / len(quais)), tuple(dict.fromkeys(quais))


def _bonus_lei(p, c):
    """o que o teste.rola leva numa obra que segue no teste de passar (o ajuste, o encanto, a leva, a gravação, a runa): o bônus da conta que a mesa viu, e nenhum dado do atributo.
    Sem isto, o dado sairia pela régua de fora da luta (tabelas.PESO_NOVO), e a conta da mesa não bateria com ele"""
    return {'bonus': c['afinidade'], 'n4': 0}


def conta(E, pid, cat, oficio='forja', lid=None, contra=None):
    """a conta do teste desta pessoa, hoje, numa obra desta categoria: o que soma, contra quanto, e as três chances"""
    p = E['gente'][pid]; lid = lid or p['lugar']; v = banca(E, lid, oficio) or 0; prep = preparo(E, pid, cat, lid, oficio)
    # O DOM da bancada (etapa da magia) é um preparo que nasce com a pessoa: preparo e dom juntos não passam de +8. O dom que a pessoa ainda não viu não entra na conta
    # que vai à mesa: vai escondido no dado (c['oculto'], o dom= do teste.rola)
    bn, quais = _bonus_teste(p, oficio)                     # (a chave segue 'afinidade'; na forja e no couro é a média da técnica: c['bonus_de'] diz de quem)
    c = dict(maestria=mao(p, oficio), afinidade=bn, bonus_de=quais, oficina=v, preparo=min(O.PREPARO_MAX, prep + talento.dom_visto(p, oficio)), pena=corpo.pena(p, estado.agora(E)), contra=O.contra(cat) if contra is None else contra)
    c['oculto'] = min(O.PREPARO_MAX, prep + talento.dom(p, oficio)) - c['preparo']
    vm, vt, fc = valor_ferramentas(E, pid, oficio); c['ferramenta'] = vm + vt; c['ferramenta_cat'] = fc       # o martelo de forja e a tenaz somam também no teste de passar (o ajuste)
    import atributos                                        # (a etapa dos atributos) a leva da alquimia (fora da Lei do Valor): a Inteligência soma por cima, pela régua da bancada (o peso não mexe na obra)
    c['intel'] = O.intel_leva(atributos.le(E, p, 'Inteligência')) if oficio == 'alquimia' else 0
    import arvore; c['arvore'] = arvore.mod(p, 'soma', oficio=oficio)        # (a build) a soma dos nós do ofício
    c['mais'] = c['maestria'] + c['oficina'] + c['preparo'] + c['ferramenta'] + c['intel'] + c['arvore']      # o que entra como "mais" no teste.rola (a Afinidade e a pena, ele mesmo soma)
    if oficio == 'encanto': import povos; c['povo'] = povos.mod(p, 'encanto'); c['mais'] += c['povo']      # (os povos, Dia 310) o encanto do gnomo (+) e o do meio-orc (−)
    import unica_oficio; c['unica'] = unica_oficio.soma(E, pid, oficio, cat); c['mais'] += c['unica']      # (a etapa 310, a parte 10) as únicas: o que soma no teste de passar
    c['titulo'] = __import__('nome_lamina').tecnica(E, pid, oficio); c['mais'] += c['titulo']      # (a equipe, nome) a alcunha de obra que vale: +1 (sem ela, 0)
    c['soma'] = c['mais'] + c['afinidade'] + c['pena']
    c['acerta'], c['pouco'], c['perde'] = chances(c['soma'], c['contra'])
    if oficio == 'alquimia': import catalogo; catalogo.folga_na_conta(p, c, 'medida_certa')      # (a equipe, catálogo) a Medida Certa: a falha por pouco que ela salva já está na chance
    return c


# ---------- A LEI DO VALOR EM QUATRO PARTES (a forja e o couro: a soma decide a categoria) ----------
# A CONTA EXATA dos quatro dados: cada dado é {(abriu em 1, abriu em 20, abriu em 19, quantos 20 na cadeia, a soma): chance}; juntam-se os quatro numa tabela só, e dela saem
# a chance de cada categoria (dist_valor) e a de cada efeito (dist_efeitos). Nada disto rola nada: é o que a mesa lê antes de abrir a obra.
_VINTES_MAX = 2 * O.EFEITOS_MAX[-1]                         # daqui para cima, um 20 a mais não muda nada (o teto de efeitos e o dos cheios já fecharam)


def _dado(parte, prof=4):
    """a distribuição do dado de UMA parte: 1d20 que rola de novo no 20 e soma (cortado em `prof` voltas); o 20 do acaso conta dois; o 19 só se marca
    nas partes da fagulha; o dado da paciência é seco (1d20, sem marca nenhuma)"""
    if parte == 'paciencia': return {(0, 0, 0, 0, x): 1 / 20 for x in range(1, 21)}
    d = {}; vale = O.ACASO_VINTE if parte == 'acaso' else 1; faisca = parte in O.FAGULHA_PARTES
    def rec(acc, p, k, abre):
        for x in range(1, 21):
            q = p / 20; a = abre or x
            if x == 20 and k < prof: rec(acc + 20, q, k + 1, a)
            else: c = (int(a == 1), int(a == 20), int(a == 19 and faisca), (k + (x == 20)) * vale, acc + x); d[c] = d.get(c, 0) + q
    rec(0, 1.0, 0, None); return d


def _melhor(d):
    """o CAPRICHO: a parte rola duas vezes e fica a de maior soma"""
    por = {}
    for c, p in d.items(): por.setdefault(c[-1], []).append((c, p))
    out = {}; abaixo = 0.0
    for s in sorted(por):
        aqui = sum(p for _, p in por[s])
        for c, p in por[s]: out[c] = p * (2 * abaixo + aqui)          # a outra saiu abaixo (de um lado ou do outro), ou empatou
        abaixo += aqui
    return out


def _dado_un(parte, u):
    """(a etapa 310, a parte 10) o dado de uma parte com o que as únicas ditas ao abrir a obra fazem nele (u, o unica_oficio.dados_un): fixo (não rola e não pesa), firme (o 20 não rola de novo),
    anula (o 1 dela não conta), vinte2 (o 20 dela vale dois). O que rola duas vezes (duas) é do dados_da_obra"""
    if parte in dict(u.get('fixo') or ()): return {(0, 0, 0, 0, dict(u['fixo'])[parte]): 1.0}
    if u.get('firme') and parte != 'paciencia':
        vale = O.ACASO_VINTE if parte == 'acaso' else 1; d = {(int(x == 1), int(x == 20), int(x == 19 and parte in O.FAGULHA_PARTES), vale * (x == 20), x): 1 / 20 for x in range(1, 21)}
    else: d = _dado(parte)
    if parte in (u.get('anula') or ()) or parte in (u.get('vinte2') or ()):
        out = {}
        for (a1, a20, a19, n20, s), p in d.items():
            c = (0 if parte in (u.get('anula') or ()) else a1, a20, a19, n20 * (2 if parte in (u.get('vinte2') or ()) else 1), s); out[c] = out.get(c, 0) + p
        d = out
    return d


def _junta(a, b, uns=O.UNS_PERDE):
    """as duas distribuições numa só: somam-se as marcas (até onde a regra lê) e as somas"""
    A, B = {}, {}
    for d, D in ((a, A), (b, B)):
        for c, p in d.items(): D.setdefault(c[:4], []).append((c[4], p))
    out = {}
    for ka, la in A.items():
        for kb, lb in B.items():
            k = (min(uns, ka[0] + kb[0]), min(O.VINTES_PRIMA, ka[1] + kb[1]), ka[2] + kb[2], min(_VINTES_MAX, ka[3] + kb[3])); d = out.setdefault(k, {})
            for s, p in la:
                for t, q in lb: d[s + t] = d.get(s + t, 0) + p * q
    return {k + (s,): p for k, d in out.items() for s, p in d.items()}


def dados_da_obra(quarto='acaso', capricho=None, un=()):
    """(guardada) a conta exata dos QUATRO dados da obra, pela escolha de quem forja: {(quantos abrem em 1 (até 3), quantos em 20 (até 2), quantos em 19, os 20 da cadeia
    (o do acaso vale dois), a soma dos quatro): chance}"""
    k = ('dados', quarto, capricho, un)
    if k not in _MEMO:
        d = None; u = dict(un); n1 = u.get('anula_n', 0)      # (a etapa 310, a parte 10) un: o que as únicas fazem nos dados (o _dado_un); anula_n: quantos 1 não contam, caiam onde caírem
        for parte in O.PARTES + (quarto,):
            um = _dado_un(parte, u) if u else _dado(parte)
            if parte == capricho or parte in (u.get('duas') or ()): um = _melhor(um)
            d = um if d is None else _junta(d, um, O.UNS_PERDE + n1)
        if n1:
            out = {}
            for c, p in d.items(): kk = (min(O.UNS_PERDE, max(0, c[0] - n1)),) + c[1:]; out[kk] = out.get(kk, 0) + p
            d = out
        _MEMO[k] = d
    return _MEMO[k]


def media_dos_dados(quarto='acaso', capricho=None, un=()):
    """(guardada) quanto os quatro dados somam em média, pela escolha de quem forja (44 no acaso; perto de 48 com um capricho)"""
    k = ('media', quarto, capricho, un)
    if k not in _MEMO: _MEMO[k] = round(sum(c[-1] * p for c, p in dados_da_obra(quarto, capricho, un).items()))
    return _MEMO[k]


def _acumula(quarto, capricho, fagulha, un=()):
    """(guardada) os quatro dados pelo que a regra lê: {(os que abrem em 1, a obra-prima): {efeitos dos dados: [a chance de a soma dar até s, para cada s]}}"""
    k = ('acumula', quarto, capricho, bool(fagulha), un)
    if k not in _MEMO:
        d = {}; topo = 0
        for (uns, v, n19, n20, s), p in dados_da_obra(quarto, capricho, un).items():
            x = d.setdefault((uns, v >= O.VINTES_PRIMA), {}).setdefault(min(_VINTES_MAX, n20 + (n19 if fagulha else 0)), {}); x[s] = x.get(s, 0) + p; topo = max(topo, s)
        for g in d.values():
            for n, x in g.items():
                ac = []; t = 0.0
                for s in range(topo + 1): t += x.get(s, 0); ac.append(t)
                g[n] = ac
        _MEMO[k] = d
    return _MEMO[k]


def _resolve(total, uns, vintes, teto, fc, prumo=0, lastro=False):
    """o que sai de uma obra pela Lei do Valor, dado o total das quatro partes, quantos dados abriram em 1 e quantos em 20 (só os que contam: o da paciência, não): {cat: a categoria ou
    None (perde), tosca, sobe, mais_efeito, menos, quase, salva, k, falta, faixa, como}. fc: a maior categoria das ferramentas (ou -1). UM em 1: um efeito a menos (menos); DOIS: a
    peça sai uma categoria abaixo do que o total deu (a Comum, tosca); TRÊS: perde (só a ferramenta Épica segura). DOIS em 20, a OBRA-PRIMA (sobe uma categoria se o teto deixa; no
    teto, +1 efeito); dois 1 e dois 20: um apaga o outro. Os poderes: a ferramenta Rara segura a matéria até VALOR_SEGURA abaixo da CD do Comum; a Épica nunca a perde; a Única dá o QUASE.
    A FAIXA (a parte 2, fase 1a): k é a categoria que o TOTAL deu (antes dos dados especiais); falta, o que faltou para a CD de cima; faixa, os efeitos da régua (com o prumo e o
    lastro; na categoria do teto, no máximo 2). O prumo e o lastro só mexem nos efeitos, nunca na categoria. A obra-prima e os dois 1 mexem na categoria e deixam a faixa; a peça
    salva pela ferramenta sai sem efeito (salva). O QUASE vale com ou sem dado especial, só abaixo do teto (a CD de cima alcançável)."""
    k = O.cat_do_total(total, teto)
    nf, falta = O.faixa(total, k, teto, prumo, lastro)
    x = dict(cat=k, k=k, tosca=False, sobe=False, mais_efeito=0, menos=0, quase=False, salva=False, falta=falta, faixa=nf, como='')
    if uns >= O.UNS_PERDE:
        x.update(cat=None, faixa=0, como='três dados abrindo em 1: a matéria se perde')
        if fc >= O.NADA_SE_PERDE: x.update(cat=0, tosca=True, salva=True, como=x['como'] + '; a ferramenta Épica a segura: a peça sai Comum, tosca, sem efeito')
        return x
    cai = uns >= O.UNS_CAI; prima = vintes >= O.VINTES_PRIMA
    if k is not None:
        if uns == O.UNS_TIRA: x['menos'] = 1
        if cai and prima: x['como'] = 'dois dados abrindo em 1 e dois em 20: um apaga o outro'
        elif cai and k > 0: x.update(cat=k - 1, como='dois dados abrindo em 1: a peça sai uma categoria abaixo (a faixa fica)')
        elif cai: x.update(tosca=True, como='dois dados abrindo em 1: a peça Comum sai tosca (a faixa fica)')
        elif prima and k < teto: x.update(cat=k + 1, sobe=True, como='OBRA-PRIMA, dois dados abrindo em 20: a peça sobe uma categoria (a faixa fica)')
        elif prima: x.update(mais_efeito=1, como='OBRA-PRIMA, dois dados abrindo em 20: no teto, +1 efeito')
    if k is not None and fc >= O.OBRA_PRIMA_FACIL and k < teto and falta <= O.QUASE_JANELA:
        x.update(quase=True, como=(x['como'] + '; ' if x['como'] else '') + f'QUASE (o poder da ferramenta Única): faltaram {falta} para a CD de cima, +1 efeito')
    if x['cat'] is None and (fc >= O.NADA_SE_PERDE or (fc >= 2 and total >= O.VALOR_CD[0] - O.VALOR_SEGURA)):
        x.update(cat=0, tosca=True, salva=True, faixa=0, como=(x['como'] + '; ' if x['como'] else '') + f"a ferramenta {'Épica' if fc >= O.NADA_SE_PERDE else 'Rara'} segura a matéria: a peça sai Comum, tosca, sem efeito")
    if x['cat'] is None and not x['como']: x['como'] = f'a soma ficou abaixo da CD do Comum ({O.VALOR_CD[0]}): a matéria se perde'
    return x


def le_dados(dados):
    """o que a regra lê dos quatro dados rolados: dados = [(a parte, a cadeia do dado)]. Devolve (quantos abriram em 1, quantos em 20, quantos em 19 nas partes da
    fagulha, os 20 da cadeia: o do acaso vale dois). O dado da paciência não conta"""
    contam = [(q, d) for q, d in dados if q != 'paciencia']; abre = lambda f, de=None: sum(1 for q, d in contam if d[0] == f and (de is None or q in de))
    return abre(1), abre(20), abre(19, O.FAGULHA_PARTES), sum(d.count(20) * (O.ACASO_VINTE if q == 'acaso' else 1) for q, d in contam)


def conta_efeitos(x, n20=0, n19=0, fagulha=False, tempera=0, molde=False, molde_num=False, laco=0):
    """(a parte 2, fase 1a: a conta em ordem do contrato, 5.4) os efeitos de uma obra já resolvida: n = os da faixa + os dos 20 (n20: o do acaso vale dois) + as fagulhas (os 19 que
    abrem, com a fagulha) + o quase, menos o que o 1 tira (um dado abrindo em 1: um a menos, nunca abaixo de zero); efeitos = o mínimo entre o teto de efeitos da categoria FINAL e n, mais a obra-prima no teto; o que passa do teto (e a têmpera) vira CHEIO
    (cheios = mínimo entre os efeitos que podem levá-lo e a sobra + a têmpera: os por escolher, e o do molde se ele é de número). O MOLDE (se a peça sai na categoria da obra
    ou acima: quem chama decide) é +1 fora do teto, já escolhido; molde_num: o efeito dito no molde tem número (o prumo, a têmpera), e leva o primeiro cheio.
    A peça perdida ou salva pela ferramenta sai sem efeito. (A parte 2, fase 3) `laco`: o Laço de Núcleo (a peça com o núcleo da própria caça), +1 em n: no teto, e a sobra enche.
    Devolve {n, faixa, vintes, fagulhas, quase, laco, tirado, livres, cheios, molde, efeitos, teto, sobra}."""
    if x['cat'] is None or x.get('salva'):
        return dict(n=0, faixa=0, vintes=0, fagulhas=0, quase=0, laco=0, tirado=0, livres=0, cheios=0, molde=0, efeitos=0, teto=O.efeitos_max(x['cat'] or 0), sobra=0)
    cap = O.efeitos_max(x['cat']); fag = n19 if fagulha else 0; q = 1 if x.get('quase') else 0
    n = x['faixa'] + n20 + fag + q + laco; tira = min(n, x.get('menos') or 0); n -= tira
    livres = min(cap, n) + x.get('mais_efeito', 0)
    m = 1 if molde else 0
    cheios = min(livres + (1 if m and molde_num else 0), max(0, n - cap) + tempera)
    return dict(n=n, faixa=x['faixa'], vintes=n20, fagulhas=fag, quase=q, laco=laco, tirado=tira, livres=livres, cheios=cheios, molde=m, efeitos=livres + m, teto=cap + x.get('mais_efeito', 0) + m, sobra=max(0, n - cap))


def _pedacos(uns, prima, teto, fc, prumo=0, lastro=False):
    """(guardada) o _resolve como função do total: os pedaços [(de, até, a saída)] em que ele não muda, do menor total ao maior (as pontas abertas: None)"""
    k = ('pedacos', tuple(O.VALOR_CD), O.REGUA_FAIXA, uns, prima, teto, fc, prumo, lastro)
    if k not in _MEMO:
        out = []; marca = lambda x: tuple(x[c] for c in ('cat', 'k', 'tosca', 'mais_efeito', 'menos', 'quase', 'salva', 'faixa'))
        for t in range(O.VALOR_CD[0] - O.VALOR_SEGURA - 1, O.VALOR_CD_ACIMA + 2):
            x = _resolve(t, uns, O.VINTES_PRIMA if prima else 0, teto, fc, prumo, lastro)
            if out and marca(out[-1][2]) == marca(x): out[-1][1] = t
            else: out.append([t, t, x])
        out[0][0] = None; out[-1][1] = None; _MEMO[k] = [tuple(x) for x in out]
    return _MEMO[k]


def _entre(ac, de, ate):
    """a chance de a soma dos dados cair de `de` até `ate` (None: a ponta aberta), pela lista acumulada"""
    ate_ = lambda s: 0.0 if s < 0 else ac[min(s, len(ac) - 1)]
    return (ac[-1] if ate is None else ate_(ate)) - (0.0 if de is None else ate_(de - 1))


def dist_valor(soma, teto, fc=-1, quarto='acaso', capricho=None, un=()):
    """a chance de cada categoria (e de perder: None) pela Lei do Valor, para quem soma `soma` aos quatro dados, com o teto, os dados especiais e a escolha de quem forja (o quarto, o capricho)"""
    k = ('v', tuple(O.VALOR_CD), soma, teto, fc, quarto, capricho, un)      # a conta é pura: guardada (os robôs da loja e a mesa a pedem muitas vezes)
    if k not in _MEMO:
        res = {}
        for (uns, prima), g in _acumula(quarto, capricho, False, un).items():
            ac = [sum(x) for x in zip(*g.values())]
            for de, ate, x in _pedacos(uns, prima, teto, fc):
                p = _entre(ac, None if de is None else de - soma, None if ate is None else ate - soma)
                if p > 1e-15: res[x['cat']] = res.get(x['cat'], 0) + p
        _MEMO[k] = res
    return dict(_MEMO[k])


def soma_da_lendaria(fc=-1, quarto='acaso', capricho=None, un=()):
    """(a revisão do Dia 310) O TETO DA LENDÁRIA: o dado conta sempre. A maior soma com que a chance de a peça sair Lendária não passa de O.LENDARIA_ATE, com estes dados (o quarto, o
    capricho, a ferramenta e as únicas ditas mexem neles). O que alguém soma acima disto NÃO CONTA na obra de teto Lendário: o valor() o corta, e a mesa o diz. Sem o teto, o anão com
    tudo no máximo somava +304 e tirava a Lendária em 97% (99% com o capricho): os quatro dados já não decidiam nada. É a conta exata (dist_valor), guardada"""
    L = len(O.VALOR_CD) - 1; k = ('lendaria', tuple(O.VALOR_CD), O.LENDARIA_ATE, fc, quarto, capricho, un)
    if k not in _MEMO:
        a, b = 0, O.VALOR_CD[L]                              # com a CD inteira na soma os dados só confirmam: a resposta mora abaixo dela (a chance só sobe com a soma)
        while a < b:
            m = (a + b + 1) // 2
            if dist_valor(m, L, fc, quarto, capricho, un).get(L, 0) <= O.LENDARIA_ATE: a = m
            else: b = m - 1
        _MEMO[k] = a
    return _MEMO[k]


def dist_efeitos(soma, teto, fc=-1, prumo=0, lastro=False, fagulha=False, tempera=0, molde_cat=None, detalhe=False, molde_num=False, quarto='acaso', capricho=None, un=()):
    """(a parte 2, fase 1a) a conta exata da obra inteira: {(categoria ou None, efeitos, cheios): chance} para quem soma `soma` aos quatro dados, com o teto, a ferramenta
    (fc: o poder; prumo, lastro, fagulha, têmpera: os efeitos dela), o molde (a categoria da obra: o molde vale na peça que sai nela ou acima; molde_num: o efeito do molde
    tem número) e a escolha de quem forja. A categoria é a do dist_valor.
    detalhe: as chaves levam também os efeitos da faixa e se foram os três 1 ((cat, efeitos, cheios, faixa, três_1)), para a conta da peça colada."""
    k = ('e', tuple(O.VALOR_CD), O.REGUA_FAIXA, soma, teto, fc, prumo, lastro, fagulha, tempera, molde_cat, detalhe, molde_num, quarto, capricho, un)      # guardada, como a dist_valor
    if k not in _MEMO:
        res = {}
        for (uns, prima), g in _acumula(quarto, capricho, fagulha, un).items():
            for de, ate, x in _pedacos(uns, prima, teto, fc, prumo, lastro):
                a = None if de is None else de - soma; b = None if ate is None else ate - soma
                molde_ = molde_cat is not None and x['cat'] is not None and not x['salva'] and x['cat'] >= molde_cat
                for n, ac in g.items():
                    p = _entre(ac, a, b)
                    if p <= 1e-15: continue
                    c = conta_efeitos(x, n, tempera=tempera, molde=molde_, molde_num=molde_num)
                    kk = (x['cat'], c['efeitos'], c['cheios']) + ((x['faixa'], uns >= O.UNS_PERDE) if detalhe else ())
                    res[kk] = res.get(kk, 0) + p
        _MEMO[k] = res
    return dict(_MEMO[k])


def resumo_efeitos(d):
    """o que a mesa e o banco leem da conta exata: efeitos e cheios por obra, os pontos de feitio (efeitos + metade dos cheios), a obra com efeito, a com 3 ou mais, e por categoria"""
    ef = sum(k[1] * q for k, q in d.items() if k[0] is not None); ch = sum(k[2] * q for k, q in d.items() if k[0] is not None)
    out = dict(efeitos=ef, cheios=ch, feitio=ef + ch / 2, com=sum(q for k, q in d.items() if k[0] is not None and k[1] >= 1),
               tres=sum(q for k, q in d.items() if k[0] is not None and k[1] >= 3), perde=sum(q for k, q in d.items() if k[0] is None), cat={})
    for k, q in d.items():
        if k[0] is None: continue
        c = out['cat'].setdefault(k[0], dict(chance=0.0, ef={}, cheios=0.0)); c['chance'] += q; c['ef'][k[1]] = c['ef'].get(k[1], 0) + q; c['cheios'] += k[2] * q
    feitas = 1 - out['perde']; out['com_peca'] = out['com'] / feitas if feitas else 0
    if d and len(next(iter(d))) == 5:          # o detalhe: a COLADA (3 ou 4 efeitos só da faixa), entre as peças feitas (fora a dos três 1, que a ferramenta Épica salva)
        f = sum(q for k, q in d.items() if k[0] is not None and not k[4]); out['colada'] = sum(q for k, q in d.items() if k[0] is not None and not k[4] and k[3] >= 3) / f if f else 0
    return out


def regua(teto, prumo=0, lastro=False):
    """a régua de cada faixa até o teto, em totais: [(categoria, [(efeitos da faixa, de, até ou None: em diante)])]; o prumo desloca os degraus, o lastro tira o zero"""
    out = []
    for k in range(min(teto, len(O.VALOR_CD) - 1) + 1):
        degraus = []; top = O.cd_de_cima(k); fim = top + 40 if k >= teto else top - 1
        for t in range(O.VALOR_CD[k], fim + 1):
            n = O.faixa(t, k, teto, prumo, lastro)[0]
            if degraus and degraus[-1][0] == n: degraus[-1][2] = t
            else: degraus.append([n, t, t])
        if k >= teto: degraus[-1][2] = None                                       # no teto, o último degrau não acaba: passar da CD trancada dá o mesmo
        out.append((k, [tuple(x) for x in degraus]))
    return out


def diz_regua(teto, prumo=0, lastro=False, fc=-1, fagulha=False):
    """a régua em uma linha, para a mesa: o que faltou para a CD de cima dá efeitos, até o teto da obra"""
    partes = []
    for k, degraus in regua(teto, prumo, lastro):
        cab = f"{FEM[k]}" + (f' (o teto desta obra: a régua para em {O.TETO_FAIXA})' if k >= teto else '')
        partes.append(cab + ' ' + ' · '.join(f"{de}–{ate}: {n}" if ate is not None and ate != de else f"{de}: {n}" if ate is not None else f"{de} em diante: {n}" for n, de, ate in degraus))
    extra = ([f'mais 1 por cada 20 dos dados ({O.ACASO_VINTE} no do acaso)', 'menos 1 se um dado abre em 1'] + (['mais 1 por dado do PROCESSO ou da TÉCNICA que abre em 19 (a fagulha)'] if fagulha else [])
             + ([f'o quase: +1 quando faltam {O.QUASE_JANELA} ou menos para a CD de cima, abaixo do teto'] if fc >= O.OBRA_PRIMA_FACIL else []))
    if prumo: extra.insert(0, f'com o prumo {prumo} (a falta conta {O.do_prumo(prumo)} a menos)')
    if lastro: extra.insert(0, 'com o lastro (a faixa dá pelo menos 1)')
    tetos = ', '.join(f"{FEM[k]} {O.efeitos_max(k)}" for k in range(min(teto, len(O.VALOR_CD) - 1) + 1))
    return 'a RÉGUA DA FAIXA (o que faltou para a CD de cima dá efeitos): ' + ' | '.join(partes) + f"; {'; '.join(extra)}; até o teto de efeitos ({tetos}), e o que passa vira CHEIO"


def _povo(p, oficio, metal):
    """(a etapa dos povos) o que o povo de quem forja soma em Matéria, em Processo e em Técnica (povos.mod: o anão na obra de metal). 0 onde o povo não tem nada a dizer da obra"""
    import povos
    mod = getattr(povos, 'mod', None)
    return int(mod(p, 'obra', oficio=oficio, metal=metal) or 0) if mod else 0


def de_metal(peca, oficio='forja'):
    """a obra é de metal? (a matéria principal da peça; sem a peça, a da forja é, a do couro não é)"""
    if oficio != 'forja': return False
    if not peca: return True
    mat = materia_de(peca); return M.le_materia(max(mat, key=lambda k: mat[k]))[0] == 'metal'


def escolha_ok(quarto=None, capricho=None):
    """as duas escolhas de quem forja, conferidas: (o quarto, o capricho ou None). O quarto: acaso (o padrão) ou paciencia; o capricho: uma das quatro partes desta obra"""
    import unicodedata
    limpa = lambda x: ''.join(c for c in unicodedata.normalize('NFD', str(x).strip().lower()) if not unicodedata.combining(c)) if x else None
    q = limpa(quarto) or O.QUARTOS[0]; c = limpa(capricho)
    if q not in O.QUARTOS: sys.exit(f'quarto= pede acaso (a Sorte; o padrão) ou paciencia (a Vontade) (veio "{quarto}")')
    if c in ('nada', 'nenhum', 'nenhuma'): c = None
    if c is not None and c not in O.PARTES + (q,): sys.exit(f'capricho= pede uma parte desta obra: {", ".join(O.PARTES + (q,))} (veio "{capricho}")')
    return q, c


def _parcela(E, cat, peca, w):      # (variedade)
    """(variedade) (matéria, núcleo): as duas portas da área 4 (forja_alta.parcela); sem o marco, ou sem o módulo, a conta de sempre"""
    f = getattr(estado.da_etapa('forja_alta'), 'parcela', None) if G.vale(E) else None      # (variedade)
    if f: return f(E, cat, peca, w)      # (variedade)
    return O.VALOR_MATERIA[min(cat, M.MATERIA_ATE)], O.VALOR_NUCLEO.get(cat, 0) if not w or w['nucleo'] is None else w['nucleo']      # (variedade)


def partes_da_obra(E, pid, cat, oficio='forja', lid=None, quarto='acaso', capricho=None, peca=None, w=None):
    """AS QUATRO PARTES da obra desta pessoa, hoje e aqui: uma lista de {parte, nome, atributos: [(qual, o valor, o bônus)], mais: [(o que é, quanto)], soma, treina, seco, duas}.
    A soma de cada uma é tudo o que se junta ao dado dela, parcela por parcela: a mesa mostra todas (o dom que a pessoa ainda não viu fica de fora: valor()['oculto']).
    w (a etapa 310, a parte 10): o que as únicas ditas nesta obra fazem na conta (unica_oficio.conta_obra)"""
    import atributos, arvore; w = w or {}
    p = E['gente'][pid]; lid = lid or p['lugar']; m = mao(p, oficio); v = banca(E, lid, oficio) or 0; vm, vt, _ = valor_ferramentas(E, pid, oficio); couro = oficio == 'couro'
    prep = {}; tem = preparos(E, pid, lid, oficio)
    for k, onde in O.PREPARO_DA_PARTE.items():
        if tem.get(k) is not None and tem[k] >= cat: prep.setdefault(quarto if onde == 'quarto' else onde, []).append((k, O.PREPARO_CADA))
    n_prep = sum(x for l in prep.values() for _, x in l); dom = min(O.PREPARO_MAX, n_prep + talento.dom_visto(p, oficio)) - n_prep; pv = _povo(p, oficio, de_metal(peca, oficio))
    pm_, pn_ = _parcela(E, cat, peca, w)      # (variedade) as duas portas: a matéria de nome, da Rara para cima, vale a soma inteira
    dela = dict(materia=[('matéria', pm_), ('núcleo', pn_)] + prep.get('materia', []),
                processo=[('oficina', v)] + prep.get('processo', []),
                tecnica=[('faca' if couro else 'martelo de forja', vm), ('sovela' if couro else 'tenaz', vt)] + prep.get('tecnica', [])
                        + [('o seu dom', dom), ('árvore', arvore.mod(p, 'soma', oficio=oficio)), ('o corpo', corpo.pena(p, estado.agora(E)))])
    dela['tecnica'].append(('o seu título', __import__('nome_lamina').tecnica(E, pid, oficio)))      # (a equipe, nome) a alcunha de obra que vale: +1 (sem ela, 0: a parcela não aparece)
    out = []
    for q in O.PARTES + (quarto,):
        at = [(a, atributos.le(E, p, a)) for a in (w.get('atr') or {}).get(q) or O.atributos_da_parte(q, oficio, cat)]
        at = [(a, x, O.bonus_parte(x)) for a, x in at]
        mais = [(k, x) for k, x in [('mão', m)] + dela.get(q, prep.get(q, [])) + ([('povo', pv)] if q in O.PARTES else []) + ((w.get('soma') or {}).get(q) or []) if x]
        out.append(dict(parte=q, nome=O.PARTE_NOME[q], atributos=at, mais=mais, soma=sum(b for _, _, b in at) + sum(x for _, x in mais), treina=min(at, key=lambda t: t[1])[0],
                        seco=q == 'paciencia', duas=q == capricho or q in (w.get('duas') or ()), **_marcas_un(q, w)))
    return out


def _marcas_un(q, w):
    """(a etapa 310, a parte 10) o que as únicas marcam no dado desta parte: o teste.rola_partes e a conta exata leem as mesmas"""
    out = {}
    if q in dict(w.get('fixo') or ()): out.update(fixo=dict(w['fixo'])[q], calado=True, nota='não rolou: é da carcaça')
    if w.get('firme') and q != 'paciencia': out['firme'] = True
    if q in (w.get('anula') or ()): out['anula'] = True
    if q in (w.get('vinte2') or ()): out['vinte2'] = True
    if q in (w.get('duas') or ()): out['bis'] = True
    return out


def obra_dita(E, pid, cat, of, peca=None, lid=None, quarto=None, capricho=None, un=None):      # (variedade)
    """(variedade) a obra que os pontos obra.valor, obra.recusa e obra.mostra recebem: a aberta, se esta peça é a dela; senão, a que se abriria assim, na mesma forma (previa=True: a mesa ainda
    pergunta; sem núcleo escolhido)"""
    if peca is not None:
        for o in E['itens'].get('obras', {}).values():
            if o.get('peca') is peca: return o
    try: mat = materia_da_obra(E, pid, peca) if peca else {}
    except (KeyError, SystemExit): mat = {}                  # a peça do mundo sem matéria na tabela
    return dict(quem=pid, lugar=lid or E['gente'][pid]['lugar'], tipo='forjar', oficio=of, peca=dict(peca or {}), cat=cat, blocos=0, materia=mat, nucleo=None, previa=True, **({'quarto': quarto} if quarto else {}), **({'capricho': capricho} if capricho else {}), **({'un': un} if un else {}))


def na_parte(c, parte, nome, n):      # (variedade)
    """(variedade) para o gancho de obra.valor: soma n (com nome, na mesa e no dado) numa das quatro partes da conta ('materia', 'processo', 'tecnica', 'acaso' ou 'paciencia')"""
    x = next((y for y in c['partes'] if y['parte'] == parte), None)
    if x and n: x['mais'].append((nome, n)); x['soma'] += n


def valor(E, pid, cat, oficio='forja', lid=None, quarto='acaso', capricho=None, peca=None, un=None):
    """a conta da LEI DO VALOR desta pessoa, hoje, numa obra cuja matéria (ou núcleo) é da categoria `cat`, com o quarto e o capricho que ela escolhe: as quatro partes, o que somam,
    o teto, e a chance de cada categoria. `peca`: o que se forja (só o povo que é da obra de metal a olha)"""
    p = E['gente'][pid]; lid = lid or p['lugar']; v = banca(E, lid, oficio) or 0; prep = preparo(E, pid, cat, lid, oficio); vm, vt, fc = valor_ferramentas(E, pid, oficio)
    import unica_oficio; w = unica_oficio.conta_obra(E, pid, un, oficio, cat, peca, quarto, capricho, lid) if un else None      # (a etapa 310, a parte 10) un: as únicas ditas nesta obra (obra['un'])
    P = partes_da_obra(E, pid, cat, oficio, lid, quarto, capricho, peca, w); un_d = unica_oficio.dados_un(w) if w else ()
    c = dict(partes=P, un=w, un_d=un_d, quarto=quarto, capricho=capricho, blocos=O.blocos_da_obra(cat, quarto, capricho), oficio=oficio,
             maestria=mao(p, oficio), oficina=v, preparo=min(O.PREPARO_MAX, prep + talento.dom_visto(p, oficio)),
             materia=_parcela(E, cat, peca, w)[0], nucleo=_parcela(E, cat, peca, w)[1], martelo=vm, tenaz=vt, ferramenta=vm + vt, ferramenta_cat=fc,
             pena=corpo.pena(p, estado.agora(E)), teto=O.teto(cat, mao(p, oficio), fc), cat=cat, contra=O.VALOR_CD[min(cat, len(O.VALOR_CD) - 1)])
    c['porta'] = cat <= M.MATERIA_ATE and c['maestria'] < O.PORTA_DEGRAU             # a porta do degrau: sem a mão de Treinado, a peça não passa da matéria
    c['oculto'] = min(O.PREPARO_MAX, prep + talento.dom(p, oficio)) - c['preparo']
    if G.ha('obra.valor'): c = G.passa('obra.valor', c, E, pid, obra_dita(E, pid, cat, oficio, peca, lid, quarto, capricho, un)); P = c['partes']      # (variedade) antes da soma, das chances e do teto da Lendária: o que o gancho põe (na_parte, c['teto'], c['fx_mais']) vale na mesa e no dado
    c['soma'] = sum(x['soma'] for x in P); c['soma_ate'] = None; c['corte'] = 0
    un_d = c.get('un_d') or ()                               # (variedade) o gancho pode ter posto um dado certo (`fixo`): a chance da tela e o teto da Lendária o contam
    for q, n in dict(un_d).get('fixo') or ():                # (variedade) e o dado de verdade também: a parte que o gancho fixou não rola (teste.rola_partes lê x['fixo'])
        for x in P:      # (variedade)
            if x['parte'] == q and not x.get('fixo') and not x.get('caiu'): x.update(fixo=n, calado=True); x.setdefault('nota', 'não rolou: já se sabia')      # (variedade)
    if c['teto'] >= len(O.VALOR_CD) - 1:                     # (a revisão do Dia 310) O TETO DA LENDÁRIA: o que passa da maior soma que cabe em 90% não conta nesta obra. Sai da TÉCNICA (onde já mora
        ate = c['soma_ate'] = soma_da_lendaria(-1 if fc is None else fc, quarto, capricho, un_d); corte = c['soma'] - ate      # a pena do corpo), numa parcela com nome: a mesa e o dado leem as mesmas partes
        if corte > 0:
            x = next(y for y in P if y['parte'] == 'tecnica'); x['mais'].append(('o teto da Lendária', -corte)); x['soma'] -= corte; c['soma'] = ate; c['corte'] = corte
        c['oculto'] = min(c['oculto'], max(0, ate - c['soma']))      # o dom escondido vai no dado por fora das partes: também não passa do teto
    if w: c['blocos'] = max(1, c['blocos'] + w['blocos'])
    c['chances'] = dist_valor(c['soma'], c['teto'], -1 if fc is None else fc, quarto, capricho, un_d)
    c['fx'] = efeitos_em_uso(E, pid, oficio)                                          # (fase 1a) os efeitos das ferramentas em uso: o prumo, o lastro, a fagulha, a têmpera...
    import habilidade                                       # (a parte 2, fase 2) as habilidades de trabalho: o prumo (soma de todas as fontes até 5) e a têmpera (vale o maior); nunca no total
    c['hab'] = habilidade.trabalho(E, pid, oficio, lid)
    if c['hab']['prumo']: c['fx'] = dict(c['fx'], prumo=min(O.PRUMO_MAX, c['fx']['prumo'] + c['hab']['prumo']))
    import dons                                             # (a parte 2, fase 3) o prumo dos dons: a Mão de Ourives, a Fome de Crescer, a Jura do Ferro Dado, o Fogo Guardado (soma de todas as fontes até 5; nunca no total)
    pd, quem, fogo = dons.prumo(E, pid, oficio); po, qo = dons.prumo_oculto(E, pid, oficio)
    c['dons'] = dict(prumo=pd, diz=quem, fogo=fogo, oculto=po, quem_oculto=qo)          # (o conserto da fase 3) o prumo do dom raro escondido vai no dado, não na conta da mesa
    if pd: c['fx'] = dict(c['fx'], prumo=min(O.PRUMO_MAX, c['fx']['prumo'] + pd))
    import bancada; pb = bancada.receita_prumo(p, peca)      # (a bancada inteira) a receita própria: o prumo da obra que ele já fez e batizou
    if pb: c['fx'] = dict(c['fx'], prumo=min(O.PRUMO_MAX, c['fx']['prumo'] + pb)); c['dons']['diz'] = list(c['dons']['diz'] or []) + [f'a sua receita: +{pb} de prumo']
    import arvore; pr, sobra = arvore.prumo(p, oficio, c['fx']['prumo'], O.PRUMO_MAX)      # (a build: nenhum nó morto) o prumo dos nós; o que passa do teto vira cheio
    if pr != c['fx']['prumo'] or sobra: c['fx'] = dict(c['fx'], prumo=pr, tempera=c['fx'].get('tempera', 0) + sobra); c['arvore_cheio'] = sobra
    c = unica_oficio.valor(E, pid, oficio, c)               # (a etapa 310, a parte 10) as únicas: o prumo das passivas da classe, e o das ditas nesta obra
    if c.get('fx_mais'): c['fx'] = dict(c['fx'], **{k: min(O.PRUMO_MAX, c['fx'].get(k, 0) + v) if k == 'prumo' else c['fx'].get(k, 0) + v if k == 'tempera' else v for k, v in c['fx_mais'].items()})      # (variedade)
    if unica_oficio.fora_da_propria(E, pid, lid): c['fx'] = dict(c['fx'], prumo=0); c['dons']['oculto'] = 0; c['sem_prumo'] = True      # (o Dia 395) a fraqueza do Temperador: só a faixa, o total nunca muda
    return c


def cheios_da_ferramenta(cat, degrau=False, forma=None):
    """quantos cheios uma FERRAMENTA desta categoria pode guardar: um por efeito de número que a porta dela abre (Comum 0; Incomum e Rara 1, o prumo; da Épica para cima 2,
    com a têmpera), e mais 1 com o degrau emprestado, se ele abre um de número (a têmpera na Incomum e na Rara; o prumo na Comum). O resto se perde ao nascer"""
    n = len(O.numeros_que_cabem(cat, forma=forma))
    return n + (1 if degrau and len(O.numeros_que_cabem(cat, True, forma)) > n else 0)


def efeitos_de(c, molde_cat=None, ferramenta=False, molde_num=False, forma=None):
    """(fase 1a) a conta exata dos efeitos desta conta da Lei do Valor (o valor() não a faz sozinho: é a conta mais pesada, e só a mesa a pede). ferramenta: a obra é de uma
    ferramenta, e os cheios de cada saída ficam nos que ela pode guardar (o resto se perde ao nascer: cheios_da_ferramenta)"""
    fx = c.get('fx') or {}; fc = -1 if c.get('ferramenta_cat') is None else c['ferramenta_cat']
    d = dist_efeitos(c['soma'], c['teto'], fc, fx.get('prumo', 0), bool(fx.get('lastro')), bool(fx.get('fagulha')), fx.get('tempera', 0), molde_cat, detalhe=True, molde_num=molde_num,
                     quarto=c.get('quarto', 'acaso'), capricho=c.get('capricho'), un=c.get('un_d') or ())
    if ferramenta:
        corta = {}
        for k, q in d.items():
            ch = 0 if k[0] is None else min(k[2], k[1], cheios_da_ferramenta(k[0], bool(fx.get('degrau')), forma))
            kk = (k[0], k[1], ch) + tuple(k[3:]); corta[kk] = corta.get(kk, 0) + q
        d = corta
    c['efeitos'] = resumo_efeitos(d); return c['efeitos']


def _pct(x, casas=0): return f"{100 * x:.{casas}f}%".replace('.', ',')       # a vírgula da mesa
def _dec(x, casas=2): return f"{x:.{casas}f}".replace('.', ',')


def diz_efeitos(c, peca=None):
    """os efeitos em uma linha: por obra, a peça com efeito, a colada; e a categoria de baixo colada na de cima (a Incomum de 3 ou 4). Na obra de uma FERRAMENTA, os cheios
    contados são os que ela guarda (a Comum, nenhum; a Incomum e a Rara, só o prumo)"""
    ferr = bool(peca) and peca.get('tipo') == 'ferramenta'
    r = c.get('efeitos') if c.get('efeitos') and not ferr else efeitos_de(c, ferramenta=ferr, forma=(peca or {}).get('forma'))
    col = {k: sum(q for e, q in v['ef'].items() if e >= 3) for k, v in r['cat'].items()}
    alto = ' · '.join(f"{FEM[k]} com 3 ou mais {_pct(col[k], 1)}" for k in sorted(col) if col[k] >= 0.0005)
    cheio = (f"{_dec(r['cheios'])} cheio guardado por obra: na ferramenta o cheio só cai no prumo e na têmpera (a Comum não guarda nenhum; a Incomum e a Rara, só o do prumo), e a sobra se perde ao nascer"
             if ferr else f"{_dec(r['cheios'])} cheio")
    return (f"os efeitos, pela conta exata: {_dec(r['efeitos'])} efeito por obra ({cheio}), obra com efeito {_pct(r['com'])}, peça colada (3 ou 4 só da faixa) {_pct(r.get('colada', 0))}"
            + (f"; {alto}" if alto else ''))


def _sinal(n): return f"+{n}" if n >= 0 else f"−{-n}"
def _na(q): return f"{'no' if q in ('processo', 'acaso') else 'na'} {O.PARTE_NOME[q]}"        # "no ACASO", "na TÉCNICA"
def _dela(x):
    """o que uma parte soma ao dado dela, parcela por parcela, com os atributos pelo nome (o que é o mesmo nos dois lugares vale dobrado)"""
    a, b = x['atributos']
    at = [f"{a[0]} {a[1]} ({_sinal(a[2])}, em dobro)"] if a[0] == b[0] else [f"{q} {v} ({_sinal(n)})" for q, v, n in (a, b)]
    return ', '.join(at + [f"{k} {_sinal(n)}" for k, n in x['mais']])


def _alvo(c):
    """a categoria em jogo nesta conta: a que está mais perto de meio a meio (ela ou melhor), entre as que o teto deixa. Devolve (a categoria, a chance de ela ou melhor sair)"""
    ou_mais = lambda k: sum(q for x, q in c['chances'].items() if x is not None and x >= k)
    return min(((k, ou_mais(k)) for k in range(c['teto'] + 1)), key=lambda t: (abs(t[1] - 0.5), -t[0]))


def o_que_paga(c):
    """O QUE MAIS PAGA nesta obra: para cada atributo dela, o que 10 pontos a mais dariam: [(o atributo, a parte, quanto soma, a chance da categoria em jogo com ele)], do que mais paga ao
    que menos paga (a mesma conta exata, com a soma nova). A categoria em jogo é a do _alvo"""
    alvo, _ = _alvo(c); fc = -1 if c['ferramenta_cat'] is None else c['ferramenta_cat']; out = []
    for x in c['partes']:
        for a in dict.fromkeys(q for q, _, _ in x['atributos']):
            d = sum(O.bonus_parte(v + 10) - n for q, v, n in x['atributos'] if q == a)
            ch = dist_valor(c['soma'] + d if c.get('soma_ate') is None else min(c['soma'] + d, c['soma_ate']), c['teto'], fc, c['quarto'], c['capricho'], c.get('un_d') or ()); out.append((a, x['parte'], d, sum(q for k, q in ch.items() if k is not None and k >= alvo)))
    return sorted(out, key=lambda t: -t[2])


def _diz_paga(c):
    """o que mais paga, em uma linha: "+10 de Sorte: +4 no ACASO (Incomum ou melhor: de 60% para 71%)" e o resto junto"""
    alvo, ch = _alvo(c); L = [x for x in o_que_paga(c) if x[2]]
    if not L: return 'O QUE MAIS PAGA: nenhum atributo desta obra sobe mais (todos no topo)'
    onde_paga = f"na chance de {FEM[alvo]}{' ou melhor' if alvo < c['teto'] else ''}, hoje {_pct(ch)}"; diz = _pct
    if all(_pct(n) == _pct(ch) for *_, n in L):             # (a equipe, o jogador de ofício) a categoria já é certa, ou quase: o que o atributo ainda dá são os EFEITOS da peça (antes a linha dizia "100%", ou o mesmo 99%, em todos, e parecia que nenhum atributo mudava a obra)
        com = lambda d: efeitos_de(dict(c, soma=c['soma'] + d if c.get('soma_ate') is None else min(c['soma'] + d, c['soma_ate'])))['efeitos']
        L = [(a, q, d, com(d)) for a, q, d, _ in L]; onde_paga = f"nos efeitos por obra, hoje {_dec(com(0))}: a categoria {'já é certa' if _pct(ch) == '100%' else 'já é quase certa' if ch > 0.5 else 'de cima ainda está longe'}"; diz = _dec
        if all(_dec(n) == _dec(com(0)) for *_, n in L): return f"O QUE MAIS PAGA: nesta obra, mais nada: a categoria é certa e os efeitos já estão no alto ({_dec(com(0))} por obra); o atributo passa a pagar na categoria de cima"
    grupos = {}
    for a, q, d, n in L: grupos.setdefault((d, n), {}).setdefault(q, []).append(a)
    onde = lambda q, d, quais: f"{' e '.join(quais)} (+{d} {_na(q)})"
    return (f"O QUE MAIS PAGA (10 pontos a mais, {onde_paga}): "
            + ' · '.join(', '.join(onde(q, d, quais) for q, quais in v.items()) + f': {diz(n)}' for (d, n), v in grupos.items()))


def escolhas(E, pid, cat, oficio='forja', lid=None, peca=None, un=None):
    """AS ESCOLHAS de quem abre esta obra: a conta de cada uma: o acaso e a paciência, sem capricho e com ele (o capricho numa das três primeiras partes dá o mesmo em qualquer delas,
    menos com a fagulha, que só vale em duas; no acaso, o 20 dele vale dois). Devolve [(o nome, a conta (valor), os blocos)]"""
    out = []; junta = {'materia': 'materia|processo|tecnica'} if not efeitos_em_uso(E, pid, oficio).get('fagulha') else {'materia': 'materia', 'tecnica': 'processo|tecnica'}
    for q in O.QUARTOS:
        for cap in (None,) + tuple(junta) + (q,):
            nome = f"quarto={q}" + ('' if cap is None else f" capricho={junta.get(cap, cap)}")
            if un and __import__('unica_oficio').dobra(E, pid, un, cap): continue      # (a etapa 310, a parte 10) um dado só se rola de novo uma vez: a parte que a única já rola duas não leva o capricho
            c = valor(E, pid, cat, oficio, lid, q, cap, peca, un); out.append((nome, c, c['blocos']))
    return out


def _diz_escolhas(E, pid, cat, oficio, peca, atual, un=None, mais=0):
    """as escolhas em linhas: a chance da categoria em jogo (a da conta de agora) e, se não é ela, a da que se pediu; a de perder, os efeitos por obra e os blocos de cada uma"""
    alvo, _ = _alvo(atual); L = []; pedida = lambda c: f" · {FEM[atual['teto']]} {_pct(c['chances'].get(atual['teto'], 0))}" if alvo < atual['teto'] else ''      # (a equipe, o jogador de ofício) quem pedia a Épica só lia a chance da Rara em cada escolha
    for nome, c, b in escolhas(E, pid, cat, oficio, None, peca, un):
        ch = sum(q for k, q in c['chances'].items() if k is not None and k >= alvo); r = efeitos_de(c, ferramenta=bool(peca) and peca.get('tipo') == 'ferramenta', forma=(peca or {}).get('forma'))
        L.append(f"  {nome:<50} {FEM[alvo]}{' ou melhor' if alvo < c['teto'] else ''} {_pct(ch)}{pedida(c)} · {_dec(r['efeitos'], 1)} efeito por obra · perde {_pct(c['chances'].get(None, 0))} · {tantos(max(1, b + mais), 'bloco')}")
    return ('AS ESCOLHAS (ditas ao abrir a obra; o quarto dado: o ACASO é a Sorte, e o 20 dele vale dois efeitos; a PACIÊNCIA é a Vontade, e o dado dela não explode nem pesa no 1 e no 20; '
            'o CAPRICHO rola a parte duas vezes e fica a melhor):\n' + '\n'.join(L))


def _diz_teto_lendaria(c):
    """(a mesa diz quando morde) o teto da Lendária nesta obra: quanto do que a pessoa soma não contou, e quanto os quatro dados têm de dar. O teto é o da conta dos QUATRO DADOS: as
    únicas da peça rubra (a Última Martelada, o Ferro com Sede) agem depois deles, e o `pede` diz à parte de quanto para quanto; por isso a frase não promete mais do que o teto faz"""
    if not c.get('corte'): return ''
    L = len(O.VALOR_CD) - 1
    return (f"\n  O TETO DA LENDÁRIA: o dado conta sempre. Nenhuma obra Lendária passa de {_pct(O.LENDARIA_ATE)} de chance nos quatro dados: do que ele soma ({_sinal(c['soma'] + c['corte'])}), {c['corte']} não "
            f"{'conta' if c['corte'] == 1 else 'contam'} nesta obra (ficam {_sinal(c['soma'])}, e os quatro dados têm de dar {O.VALOR_CD[L] - c['soma']} ou mais)")


def diz_valor(c):
    """a conta da Lei do Valor na mesa: as quatro partes, uma por linha (os atributos pelo nome, o que soma e quanto), o total, a chance de cada categoria, o que mais paga, e a régua da faixa"""
    ch = c['chances']; cats = [k for k in range(c['teto'] + 1) if ch.get(k, 0) >= 0.0005]
    tab = ' · '.join(f"{FEM[k]} {_pct(ch.get(k, 0))}" for k in cats) + f" · perde {_pct(ch.get(None, 0))}"
    cds = ' · '.join(f"{FEM[k]} {O.VALOR_CD[k]}" for k in range(min(c['teto'], len(O.VALOR_CD) - 1) + 1))
    porta = f" (a porta do degrau: sem a mão de Treinado, a peça não passa da matéria)" if c.get('porta') else ''
    fx = c.get('fx') or {}; fc = -1 if c.get('ferramenta_cat') is None else c['ferramenta_cat']
    L = [f"  {x['nome']:<10} d20 {_sinal(x['soma'])}{' (rola duas vezes, fica a melhor)' if x['duas'] else ''}{' (o dado não explode)' if x['seco'] or x.get('firme') else ''}{f" (vale {x['fixo']}, sem rolar)" if x.get('fixo') else ''}{' (o 1 não conta)' if x.get('anula') else ''}{' (o 20 vale dois)' if x.get('vinte2') else ''}: {_dela(x)}" for x in c['partes']]
    return ('quatro partes, um dado em cada (1d20; o 20 rola de novo e soma):\n' + '\n'.join(L)
            + f"\n  TOTAL      os quatro dados ({media_dos_dados(c['quarto'], c['capricho'], c.get('un_d') or ())} em média) {_sinal(c['soma'])}. A peça sai na maior categoria que ele alcança ({cds}; o teto desta obra: {FEM[c['teto']]}{porta})"
            + _diz_teto_lendaria(c) + f"\nA CHANCE: {tab}\n{_diz_paga(c)}\n"
            + f"{diz_regua(c['teto'], fx.get('prumo', 0), bool(fx.get('lastro')), fc, bool(fx.get('fagulha')))}")


def _diz_bonus(c): return ' e '.join(c.get('bonus_de') or ('Afinidade',))      # de quem é o bônus do teste de passar: a Afinidade, ou a Força e a Agilidade (o ajuste)
def _diz_resto(c, junto=' + '):
    """as parcelas do teste de passar que nem toda conta tem: a ferramenta, a Inteligência (a alquimia), a árvore, o povo (o encanto do gnomo e o do meio-orc), a mão de medida
    (a conta escrita fecha com o dado)"""
    return ''.join((junto if c[k] > 0 else junto.replace('+', '−')) + f"{nome} {abs(c[k]) if c[k] > 0 or '+' in junto else '−' + str(-c[k])}" for k, nome in (('ferramenta', 'ferramenta'), ('intel', 'Inteligência'), ('arvore', 'árvore'), ('povo', 'o povo'), ('receita', 'a sua receita'), ('jeito', 'o jeito da matéria'), ('titulo', 'o seu título'), ('fogo', 'o fogo'), ('medida', 'mão de medida')) if c.get(k))
def diz_conta(c, pouco='sai uma abaixo', perde='perde tudo', banca='oficina'):
    partes = f"maestria {c['maestria']} + {_diz_bonus(c)} {c['afinidade']} + {banca} {c['oficina']} + preparo {c['preparo']}{_diz_resto(c)}" + (f" − {-c['pena']} do corpo" if c['pena'] else '')
    return f"2d20 + {c['soma']} ({partes}) contra {c['contra']}: acerta {c['acerta']:.0%} · {pouco} {c['pouco']:.0%} · {perde} {c['perde']:.0%}" + (f" (quem falha por até {c['folga']} ainda acerta: {c['folga_de']})" if c.get('folga') else '')


def _em(E, lid): l = E['lugares'][lid]; return l.get('em', 'em ' + l['nome'])
def _peca(x): return rotulo(x)                                                 # "Adaga da Cira (Comum)"; "espada Rara" (o nome que já diz a categoria não a repete)
tantos = estado.tantos
def obras_de(E, pid): return {k: o for k, o in E['itens'].get('obras', {}).items() if o.get('quem') == pid}
def _mat(chave): n, c = M.le_materia(chave); return estado._nome_proprio(chave) or f"{n} {(FEM if n.endswith('a') else T.CATS)[c]}" if c is not None else chave        # "metal Raro", "madeira Rara"      # (variedade)
def _lista(d): return ', '.join(f'{n} de {_mat(k)}' for k, n in d.items())
def _falta(d): return ('falta ' if list(d.values()) == [1] else 'faltam ') + _lista(d)      # (a equipe, o jogador de ofício) "falta 1 de metal", "faltam 2 de madeira"


def materia_do_mundo(E):
    """toda a matéria com categoria que existe: nas cargas, nos estoques e dentro das obras abertas (para as provas: a conta tem de fechar)"""
    tot = {}
    def junta(d):
        for k, n in (d or {}).items():
            if M.le_materia(k)[1] is not None: tot[k] = tot.get(k, 0) + n
    for p in E['gente'].values(): junta(p.get('carga'))
    for l in E['lugares'].values(): junta(l.get('estoque'))
    for o in E['itens'].get('obras', {}).values(): junta(o.get('materia'))
    return tot


def prata_do_mundo(E): return sum(p['moedas'] for p in E['gente'].values()) + sum(l['estoque'].get('prata', 0) for l in E['lugares'].values()) + estado.nas_arcas(E)      # (variedade) nas_arcas


# ---------- a peça que se quer ----------
def molde(tipo, cat, nome=None, familia=None, material=None, cobre=None, forma=None, talhe=None, oficio=None):
    """o que se vai forjar, conferido ANTES de qualquer coisa mudar: {tipo, cat, nome, familia | material e cobre (e o talhe da armadura miúda) | forma (o foco)}"""
    if tipo not in FORJA: sys.exit(f'não se forja "{tipo}" (forja-se: {", ".join(FORJA)})')
    c = cat_i(cat)
    if c > O.FORJA_ATE: sys.exit(f'ninguém forja acima do {T.CATS[O.FORJA_ATE]} (veio {T.CATS[c]})')
    if tipo == 'arma' and familia not in O.MATERIA_ARMA: sys.exit(f'não se forja a arma "{familia}" (forja-se: {", ".join(O.MATERIA_ARMA)})')
    if tipo == 'foco' and forma not in M.MATERIA_FOCO: sys.exit(f'não se faz o foco "{forma}" (faz-se: {", ".join(M.MATERIA_FOCO)})')
    if talhe not in O.TALHES + ('gente',): sys.exit(f'talhe desconhecido: "{talhe}" (a armadura é de gente, ou miúda: talhe=miúdo)')
    if talhe == 'miúdo' and tipo != 'armadura': sys.exit('só a armadura se forja para o corpo miúdo (a arma, o escudo e a gazua servem em todo corpo)')
    if tipo == 'ferramenta':                                # (a etapa dos efeitos, parte 1) a ferramenta do ofício: o jogo de forja ou o jogo de couro
        if oficio in ('martelo', 'tenaz') or oficio in O.FERRAMENTA_COLETA: forma, of = oficio, 'forja'
        elif oficio in O.FERRAMENTA_OFICIOS: forma, of = 'jogo', oficio
        else: sys.exit(f'a ferramenta: forjar ferramenta martelo|tenaz CATEGORIA (o martelo de forja, a tenaz) ou ferramenta forja|couro CATEGORIA (o jogo, os dois de uma vez), ou ferramenta picareta|serrote|foice CATEGORIA (a de coleta) (veio "{oficio}")')
        it = item('ferramenta', c, nome, oficio=of, forma=forma); return dict(tipo='ferramenta', cat=c, nome=it['nome'], oficio=of, forma=forma)
    it = item(tipo, c, nome, **({'forma': forma} if tipo == 'foco' else {} if tipo in ('amuleto', 'gazua') else dict(familia=familia, material=material, cobre=cobre, talhe=None if talhe == 'gente' else talhe)))        # confere o material e as partes, e dá o nome padrão
    d = dict(tipo=tipo, cat=c, nome=it['nome'])
    if tipo == 'foco': d['forma'] = forma
    if tipo == 'arma': d['familia'] = familia
    if tipo == 'armadura':
        d['material'] = material; d['cobre'] = it['cobre']
        if it.get('talhe'): d['talhe'] = it['talhe']            # a armadura miúda (etapa 4b): a peça nasce com o talhe
    return d


def _materia_conserto(it):
    """a chave da matéria que o conserto desta peça gasta, ou None se a tabela não sabe de que ela é feita"""
    try: return O.materia_conserto(it['tipo'], it['cat'], _fam(it), it.get('material'), it.get('cobre'))
    except KeyError: return None
def oficio_de(x): return O.oficio_da(x['tipo'], x.get('material'))
def materia_de(x, cat=None): return O.materia(x['tipo'], x['cat'] if cat is None else cat, _fam(x), x.get('material'), x.get('cobre'))


def _nucleo(E, pid, cat, nid=None):
    """o núcleo que entra na obra: da categoria da obra, na mão de quem forja, e fora de outra obra aberta"""
    ocupados = {o.get('nucleo') for o in E['itens'].get('obras', {}).values()}; L = E['itens']['itens']
    if nid:
        it = L.get(nid) or sys.exit(f'não há o item "{nid}" no Livro de Itens')
        if it['tipo'] != 'nucleo': sys.exit(f"{it['nome']} ({nid}) não é um núcleo")
        hoje = __import__('nucleos').cat_de(E, nid) if G.vale(E) else it['cat']      # (variedade) o que calou na mochila vale uma categoria a menos
        if hoje != cat and not (G.vale(E) and max(3, cat - 1) <= hoje < cat): sys.exit(f"{it['nome']} é um núcleo {T.CATS[it['cat']]}" + (f" que calou na mochila, e para obra vale {T.CATS[hoje]}" if hoje != it['cat'] else '') + f": a obra {FEM[cat]} pede um núcleo {T.CATS[cat]}" + (f" (ainda serve a estudo, `nucleos.py olha|abre|desfaz {nid}`, a venda" + (', e ao elixir Épico, `alquimia.py fazer`' if it['cat'] == 3 else '') + ')' if hoje != it['cat'] else ''))
        if it.get('dono') != pid: sys.exit(f"{it['nome']} não está na mão de quem forja")
        if nid in ocupados and G.vale(E): k_ = __import__('nucleos').na_obra(E, nid); sys.exit(f"{it['nome']} já está dentro da obra {k_} (`oficio.py continua {k_}`, ou `oficio.py larga {k_}`). Nada mudou.")      # (variedade)
        if nid in ocupados: sys.exit(f"{it['nome']} já está dentro de outra obra aberta")
        return nid
    for iid, it in L.items():
        if it['tipo'] == 'nucleo' and (__import__('nucleos').cat_de(E, iid) if G.vale(E) else it['cat']) == cat and it.get('dono') == pid and iid not in ocupados: return iid
    sys.exit(f'uma obra {FEM[cat]} pede um núcleo {T.CATS[cat]} na mão de quem forja (item do Livro de Itens, tipo "nucleo"). Não há nenhum livre.')


def _poupou(E, pid, peca):      # (variedade)
    """(variedade) o poupa-ferro tira 1 desta obra? (só ele: o que uma matéria de nome, ou o martelo que fia, mudam na conta não é poupança)"""
    mat = materia_de(peca); k = max(mat, key=lambda x: mat[x]) if mat else None; of = oficio_de(peca)
    return bool(k and of in O.VALOR_OFICIOS and mat[k] >= 3 and M.le_materia(k)[0] == 'metal' and not peca.get('materia_de') and efeitos_em_uso(E, pid, of).get('poupa_ferro'))


def materia_da_obra(E, pid, peca):
    """a matéria que a obra gasta: a da peça, e (fase 1a) com o POUPA-FERRO de uma ferramenta em uso, 1 de metal a menos, se o metal é a matéria principal da peça e ela leva
    3 ou mais dele (a espada com 2 de metal; o arco e a armadura de couro, não: é o ferro que ele poupa)"""
    mat = dict(materia_de(peca)); of = oficio_de(peca)
    if of in O.VALOR_OFICIOS and efeitos_em_uso(E, pid, of).get('poupa_ferro'):
        k = max(mat, key=lambda x: mat[x])
        if mat[k] >= 3 and M.le_materia(k)[0] == 'metal': mat[k] -= 1
    return G.passa('obra.materia', mat, E, pid, peca)      # (variedade)


def _nucleo_diz(E, pid, cat):
    """(a equipe, o jogador de ofício) os núcleos desta categoria que ele leva, livres; sem nenhum, de onde vêm: a loja não os vende, e a tela pedia um sem dizer onde se acha"""
    presos = {o.get('nucleo') for o in E['itens'].get('obras', {}).values()}; n = sum(1 for i, x in E['itens']['itens'].items() if x['tipo'] == 'nucleo' and x.get('dono') == pid and (__import__('nucleos').cat_de(E, i) if G.vale(E) else x['cat']) == cat and i not in presos)
    return f'você tem {n}' if n else f'você não tem: fica no corpo da fera ou do chefe de masmorra de categoria {FEM[cat]}, e quem o matou o tira'


def _a_prata(E, pid, peca, mat, c=None):
    """(o jogador de ofício) A PRATA DA OBRA, hoje e aqui, sem negociar nada: o que custa comprar o que falta, e o que a loja daqui paga pela peça nova (sem contar os efeitos: a loja não paga por
    eles). `c`: a conta das quatro partes, para dizer as categorias que de fato podem sair. Linhas, ou []; e, da matéria Rara que falta, de onde ela vem (contrato.de_onde)"""
    import mercado, itens, contrato
    p = E['gente'][pid]; lid = p['lugar']; L = []; falta = {k: n - p.get('carga', {}).get(k, 0) for k, n in mat.items() if p.get('carga', {}).get(k, 0) < n}
    for k in falta: L += [x for x in [contrato.de_onde(E, pid, k)] if x]
    if not mercado.tem_mercado(E, lid) or peca['tipo'] not in mercado.LOJA_PECAS or peca['cat'] > M.PECA_LOJA_ATE: return L
    ha = all(E['lugares'][lid]['estoque'].get(k, 0) >= n for k, n in falta.items()); cega = next((x for x in (mercado._sem_preco(E, pid, k) for k in falta) if x), None)      # (variedade) a matéria que falta e que ele não riscou não tem preço dito
    cats = [k for k, x in sorted(((k, x) for k, x in c['chances'].items() if k is not None and k <= M.PECA_LOJA_ATE and x >= 0.05), reverse=True)] if c else [peca['cat']]
    novo = lambda k: dict(dict(familia=None, material=None, forma=None, efeitos=[], sob_medida=None, historia=[], onde=None, id=None), **dict(peca, cat=k, dur=[T.DUR[k]] * 2, dono=pid, feito_por=pid))
    paga = ' · '.join(f"{FEM[k]} {mercado.paga_peca(E, pid, novo(k), lid, vista=True)}" for k in cats)
    return L + ['A PRATA, hoje e aqui: ' + ('a matéria você já tem' if not falta else f"comprar o que falta custa {sum(mercado.custa(E, lid, k, n, pid) for k, n in falta.items())}" if ha and not cega else cega or 'a loja não tem toda a matéria que falta') + (f'; a loja paga pela peça: {paga}' if paga else '') + ' (o que o balcão paga cai a cada venda; quem encomenda paga mais).']      # (variedade)


def a_prata_leva(E, pid, mat, bem, n):
    """(o jogador de ofício) a mesma linha, da leva: o que custa a matéria inteira, comprada hoje aqui, e o que a loja paga pelas doses. Quem aceita encomenda de poção sabe assim se ela paga a matéria"""
    import mercado
    lid = E['gente'][pid]['lugar']; carga = E['gente'][pid].get('carga', {}); falta = {k: x - carga.get(k, 0) for k, x in mat.items() if carga.get(k, 0) < x}
    if not mercado.tem_mercado(E, lid) or not estado.bem_conhecido(bem): return []
    ha = all(E['lugares'][lid]['estoque'].get(k, 0) >= x for k, x in falta.items())
    return ['A PRATA, hoje e aqui: ' + ('a matéria você já tem' if not falta else f"comprar o que falta custa {sum(mercado.custa(E, lid, k, x, pid) for k, x in falta.items())}" if ha else 'a loja não tem toda a matéria que falta')
            + f"; a loja paga {mercado.paga(E, pid, bem, n, vista=True)} pela leva que sai certa."]


def pede(E, pid, peca, quarto=None, capricho=None, un=None, molde=None, reforca=None):
    """o que a obra pede e a conta de hoje, sem abrir nada (na forja e no couro, com o quarto e o capricho ditos: o padrão é o acaso, sem capricho)"""
    p = _vivo(E, pid); cat = peca['cat']; of = oficio_de(peca); v = banca_dele(E, pid, p['lugar'], of); mat = materia_da_obra(E, pid, peca); carga = p.get('carga', {})      # (variedade) banca_dele, e na linha de baixo o materia_de
    poupa = _poupou(E, pid, peca); lei = of in O.VALOR_OFICIOS; q, cap = escolha_ok(quarto, capricho) if lei else _sem_escolha(of, quarto, capricho)      # (variedade)
    import unica_oficio; A = unica_oficio.abre(E, pid, peca, of, q, cap, un, None, molde) if lei else None      # (a etapa 310, a parte 10) as únicas ditas nesta obra: a conta já as leva
    if A: mat = A['muda'](mat); un = A['un']
    L = [f"{_peca(peca)} · ofício: {of} · {tantos(max(1, O.blocos_da_obra(cat, A['quarto_paga'] if A else q, cap) + (A['blocos'] if A else 0)) if lei else O.blocos(cat), 'bloco pesado', 'blocos pesados')} de bancada" + (_diz_escolha(q, cap) if lei else ''),
         'Matéria: ' + ', '.join(f"{n} de {_mat(k)} (você tem {carga.get(k, 0)})" for k, n in mat.items())
         + (' (o poupa-ferro da sua ferramenta tira 1 do metal)' if poupa else '') + (f' · e um núcleo {T.CATS[cat]} ({_nucleo_diz(E, pid, cat)})' if O.pede_nucleo(cat, E) else '')]
    if v is None or not lei: L += _a_prata(E, pid, peca, mat)
    if v is None and not (A and A['sem_banca']): L.append(_sem_banca(E, p['lugar'], of) + ': a obra não abre.')
    elif lei:
        c = valor(E, pid, cat, of, quarto=q, capricho=cap, peca=peca, un=un); L.append('A obra, hoje e aqui (a Lei do Valor): ' + diz_valor(c))
        L += _a_prata(E, pid, peca, mat, c)
        L.append('E ' + diz_efeitos(c, peca) + (f" · {diz_quem_escolhe(peca, E)}")); L.append(_diz_escolhas(E, pid, cat, of, peca, c, un, A['blocos'] if A else 0))
        L += unica_oficio.rende(E, pid, peca, of, q, cap, un, c)
        L += __import__('catalogo').talho_pede(E, pid, peca, of, molde, FEM[cat]) if not (A and 'molde' in A['un']) else []      # (a equipe, catálogo) o livro de talhos, na conta de antes
    else: L.append('O teste final, hoje e aqui: ' + diz_conta(__import__('forja_alta').conta_passar(E, pid, dict(obra_dita(E, pid, cat, of, peca), quem=pid)), pouco='sai uma abaixo' if cat else 'sai tosca', banca='runas' if of == 'encanto' else 'oficina'))
    if mao(p, of) < O.MAO_DA_OBRA[cat]:
        L.append(f"AVISO: a obra {FEM[cat]} pede mão de {T.MAESTRIAS[O.MAO_DA_OBRA[cat]]}; a sua é de {T.MAESTRIAS[mao(p, of)]}. Pode tentar; o que entra na obra não volta.")
    if G.ha('obra.mostra') or G.ha('obra.recusa'): 
        od = dict(obra_dita(E, pid, cat, of, peca, None, q, cap, un), materia=mat); rv = E['itens']['itens'].get(reforca) if reforca and G.vale(E) else None      # (variedade)
        if reforca and G.vale(E): nao = _reforca_nao(E, pid, peca, rv, valor(E, pid, cat, of, quarto=q, capricho=cap, peca=peca, un=un)['teto'] if lei else None) if rv else f'não há o item "{reforca}" no Livro de Itens'; L += [f'O reforço não abre: {nao}'] if nao else []      # (variedade)
        if rv and not nao: od.update(reforca=reforca, reforca_nome=rv['nome'])      # (variedade)
        L += _nao_abre(E, pid, od) + G.junta('obra.mostra', E, pid, od)      # (variedade)
    return '\n'.join(L)


def _nao_abre(E, pid, o):      # (variedade)
    """(variedade) o ponto obra.recusa em linha, para quem só pergunta: [o porquê] ou []"""
    x = G.primeiro('obra.recusa', E, pid, o); return [f'A obra não abre: {x}'] if x else []


def _sem_escolha(of, quarto, capricho):
    """o encanto (o foco, o amuleto) segue no teste de passar: não tem quatro partes, nem o que escolher"""
    if quarto or capricho: sys.exit(f'quarto= e capricho= são da obra de quatro partes (a forja e o couro): o ofício de {of} segue no teste de passar')
    return None, None


def _diz_escolha(q, cap):
    """a escolha que não é a do padrão, em palavras (ou '')"""
    P = (['a paciência no lugar do acaso'] if q == 'paciencia' else []) + ([f"capricho {_na(cap).lower()}"] if cap else [])
    return f" ({' e '.join(P)}: metade a mais dos blocos{', cada uma' if len(P) > 1 else ''})" if P else ''


# ---------- a maestria ----------
def sobe(E, pid, oficio='forja'):
    """a maestria do ofício sobe quando os blocos de bancada chegam; de Mestre para cima, só com o FEITO (marca.feito_OFICIO)"""
    p = p0 = E['gente'][pid]; tem = mao(p, oficio); bl = bancada(p, oficio); txt = ''; sob = ''; gns = []
    for grau in sorted(O.OFICIO_BLOCOS):
        quer = talento.pede(p, oficio, O.OFICIO_BLOCOS, grau)             # os blocos vezes o talento (etapa da magia), até o teto dele
        if grau <= tem: continue
        if quer is None:
            if bl >= O.OFICIO_BLOCOS[grau]: txt = f" (a mão não sobe mais em {oficio}: o talento para em {T.MAESTRIAS[talento.teto(p, oficio)]})"
            break
        if bl < quer: continue
        if grau in O.FEITO_OBRA and p.get('marca', {}).get(f'feito_{oficio}', 0) < grau:
            txt = f" (tem os blocos para {T.MAESTRIAS[grau]} em {oficio}; falta o feito: uma obra {FEM[O.FEITO_OBRA[grau]]}, ou melhor, nascida da sua mão)"; break
        import nivel                                       # (a parte 2, fase 3) o grau novo é feito: a experiência, o vício do Treinado
        gn = nivel.grau_novo(E, pid, oficio, grau); gns += gn
        estado.aplica(E, 'treinar', [['pessoa', pid, 'maestria.' + oficio, 'poe', grau]] + gn, onde=p['lugar'], quem=[pid], texto=f"{p['nome']} chega a {T.MAESTRIAS[grau]} em {oficio}")
        p = E['gente'][pid]; tem = grau; sob += f'. MAESTRIA: {T.MAESTRIAS[grau]} em {oficio}'
    fr_n = __import__('nivel').frase_de(E, pid, p0, gns) if gns else ''      # (a conferência do Dia 59) os graus de uma vez: as frases juntas, e a experiência de todos numa frase só (a subida e o dom que acordou)
    return sob + (f' ({fr_n})' if fr_n else '') + txt


# ---------- forjar ----------
def escolhe_agora(it):
    """a peça escolhe os efeitos agora? A FERRAMENTA (os efeitos de ferramenta, fase 1a) e, da fase 1b, a peça de LUTA (arma, armadura, escudo, foco, amuleto: o catálogo de luta,
    tabelas_efeitos). As armas e armaduras forjadas na 1a, que guardaram os efeitos por escolher, escolhem agora"""
    return (it.get('tipo') == 'ferramenta' or it.get('tipo') in TE.PECAS_LUTA) and not TVC.sem_efeito(it)      # (variedade) a peça de por cima não leva


def de_numero(k): return O.de_numero(k) or TE.de_numero(k)              # o efeito de número (o de ferramenta ou o de luta: só ele leva o cheio)
def apelao_de_regra(k): return O.apelao_de_regra(k) or TE.apelao_de_regra(k)
def chave_de(k):
    """a chave do efeito como o jogador a escreve: a de ferramenta, ou a de luta (com acento, espaço ou hífen)"""
    k1 = O.chave_efeito(k); return k1 if k1 in O.FERRAMENTA_EFEITOS else TE.chave(k)


def diz_quem_escolhe(peca, E=None):
    if E is not None and escolhe_agora(peca) and sorteio_vale(E): return 'os efeitos saem no sorteio, na hora em que a peça nasce'      # (o Dia 323)
    return ('quem forjou escolhe os efeitos (`oficio.py efeito ITEM CHAVE [cheio]`), ou a sua receita os escolhe sozinha (`oficio.py receita TIPO chave,chave`)'
            if escolhe_agora(peca) else 'esta peça não leva efeito')


def _molde_ok(E, pid, peca, chave, ferramenta=True):
    """o MOLDE DE MESTRE dito ao abrir a obra (molde=CHAVE): pede uma ferramenta com o molde em uso; o efeito tem de caber na peça (na fase 1a, só na ferramenta) e na porta que
    a obra abre (a categoria da obra). Devolve a chave do catálogo, ou sai com a frase. ferramenta=False (a etapa 310, a parte 10): o molde da habilidade única, sem a ferramenta"""
    k = O.chave_efeito(chave); of = oficio_de(peca)
    if of not in O.VALOR_OFICIOS: sys.exit('o molde de mestre é da forja e do couro (a Lei do Valor)')
    if ferramenta and not efeitos_em_uso(E, pid, of).get('molde'): sys.exit('o molde (molde=CHAVE) pede uma ferramenta com o MOLDE DE MESTRE em uso (o efeito apelão, da ferramenta Lendária)')
    if not escolhe_agora(peca): sys.exit('esta peça não leva efeito: o molde não tem onde nascer')
    if peca.get('tipo') in TE.PECAS_LUTA:                   # (fase 1b) o molde de uma peça de luta: um efeito do catálogo de luta, na porta da obra
        k = TE.chave(chave)
        if k not in TE.EFEITOS or TE.escolhe_nao(k): sys.exit(f'"{chave}" não é efeito de luta que se escolha (os que há: {", ".join(x for x in TE.EFEITOS if not TE.escolhe_nao(x))})')
        x = TE.cabe(k, peca['tipo'], peca['cat'], peca.get('familia'), material=peca.get('material'))
        if x: sys.exit(f'o molde "{k}": {x}')
        if k == 'cacadora': sys.exit('a Caçadora pede contra quem (bicho, morto, povo, gente, dragão): ela se escolhe depois, com `oficio.py efeito ITEM cacadora contra=TIPO`')
        return k
    if k not in O.FERRAMENTA_EFEITOS or k in ESCOLHE_NAO: sys.exit(f'"{chave}" não é efeito de ferramenta (os que há: {", ".join(O.FERRAMENTA_EFEITOS)})')
    if (k in O.COLETA_EFEITOS or peca.get('forma') in O.FERRAMENTA_COLETA) and not O.cabe_efeito(k, peca['cat'], peca.get('forma')): sys.exit(f'o molde "{k}" {O.porque_nao_cabe(k, peca.get("forma"))}')
    if not O.cabe_efeito(k, peca['cat'], peca.get('forma')): sys.exit(f'o molde "{k}" é {O.FERRAMENTA_EFEITOS[k][0]}: a obra {FEM[peca["cat"]]} não abre essa porta (fraco na Comum, normal na Incomum, forte na Épica, apelão na Lendária)')
    if k == 'poupa_ferro' and peca.get('oficio') == 'couro': sys.exit('o poupa-ferro poupa o metal: a ferramenta de couro não o leva (a obra do couro não tem metal)')
    return k


def _reforca_nao(E, pid, peca, rv, teto=None):
    """por que esta peça não vai a este reforço, ou None (teto: o da conta inteira da obra, na Lei do Valor da variedade)"""
    p = E['gente'][pid]; cat = peca['cat']; of = oficio_de(peca); reforca = rv['id']
    if rv.get('dono') != pid: return f"{rv['nome']} não é de {p['nome']}: só se reforça a peça própria"
    if rv['tipo'] != peca['tipo'] or rv['tipo'] != 'ferramenta' and not __import__('bancada').reforca_ok(E, pid, rv): return 'o reforço é da ferramenta (o martelo de forja, a tenaz, o jogo) e da peça de luta que CRESCE com o dono (o laço no grau 3: a mesa mostra os pontos): a obra tem de ser da mesma peça'      # (a bancada inteira)
    if _fam(rv) != _fam(peca): return f"o reforço pede a obra da mesma peça: {rv['nome']} é {_fam(rv)}, e a obra é {_fam(peca)}"
    if not __import__('bancada').reforca_mesma(rv, peca): return f"o reforço pede a obra da mesma peça: {rv['nome']} é de {rv.get('material')} e cobre {', '.join(rv.get('cobre') or [])} (`forjar armadura {rv.get('material')} CATEGORIA cobre={','.join(rv.get('cobre') or [])} reforca={reforca}`)"      # (a bancada inteira)
    if rv['dur'][0] <= 0: return f"{rv['nome']} está quebrada: conserte antes de reforçar"
    if rv['cat'] >= (O.teto(cat, mao(p, of), valor_ferramentas(E, pid, of)[2]) if teto is None else teto): return f"{rv['nome']} já está no teto desta obra: o reforço não a sobe"      # (variedade) o teto da conta inteira: a obra só de matéria de nome não passa da categoria dela
    if x_ := __import__('forja_alta').ocupada_nao(E, reforca): return x_      # (variedade) uma peça, uma obra; e a que está com outro, nenhuma
    if any(x.get('reforca') == reforca for x in E['itens'].get('obras', {}).values()): return f"{rv['nome']} já está num reforço aberto"
    return None


def forjar(E, pid, peca, blocos=None, nucleo=None, molde=None, rancor=None, reforca=None, quarto=None, capricho=None, un=None):
    """abre a obra (a matéria sai da carga e entra nela) e trabalha `blocos` blocos (None: até fechar, ou até o corpo parar; 0: só abre).
    (fase 1a) Com o POUPA-FERRO de uma ferramenta em uso, a obra gasta 1 a menos da matéria principal (se a peça leva 3 ou mais dela); com o MOLDE DE MESTRE, molde=CHAVE.
    (o Dia 310) Na forja e no couro, quem forja diz ao abrir o QUARTO dado (acaso ou paciencia) e o CAPRICHO (uma parte que rola duas vezes): ficam guardados na obra, e cada um custa metade a mais dos blocos.
    (a etapa 310, a parte 10) un={CHAVE: o que se disse}: as únicas da classe ditas ao abrir (unica_oficio.abre): entram na conta, na matéria e nos blocos, e pagam-se neste evento."""
    p = _vivo(E, pid); lid = p['lugar']; cat = peca['cat']; of = oficio_de(peca); lei = of in O.VALOR_OFICIOS
    if banca_dele(E, pid, lid, of) is None and not (un and lei): sys.exit(_sem_banca(E, lid, of) + ': a obra não abre')      # (variedade) banca_dele
    q, cap = escolha_ok(quarto, capricho) if lei else _sem_escolha(of, quarto, capricho)
    import unica_oficio
    if un and not lei: sys.exit(f'as únicas da obra são da obra de quatro partes (a forja e o couro): o ofício de {of} segue no teste de passar')
    A = unica_oficio.abre(E, pid, peca, of, q, cap, un, nucleo, molde) if lei else None
    if banca_dele(E, pid, lid, of) is None and not (A and A['sem_banca']): sys.exit(_sem_banca(E, lid, of) + ': a obra não abre')      # (variedade)
    mat = materia_da_obra(E, pid, peca); mat = A['muda'](mat) if A else mat; carga = p.get('carga', {}); falta = {k: n - carga.get(k, 0) for k, n in mat.items() if carga.get(k, 0) < n}
    if falta: sys.exit(f"falta matéria para {_peca(peca)}: {_lista(falta)} (a obra pede {_lista(mat)})")
    import catalogo; ta = catalogo.talho_abre(E, pid, peca, of, molde) if molde and not (A and 'molde' in A['un']) else None      # (a equipe, catálogo) o efeito do LIVRO DE TALHOS, dito ao abrir
    km = _molde_ok(E, pid, peca, molde) if molde and not ta and not (A and 'molde' in A['un']) else None
    nucleo = nucleo or peca.get('nucleo')      # (variedade)
    nid = _nucleo(E, pid, cat, nucleo) if (O.pede_nucleo(cat, E) or nucleo and G.vale(E) and O.aceita_nucleo(cat)) and not (A and A.get('sem_nucleo')) else None      # (a parte 10) a carcaça do ser faz a vez do núcleo
    if nucleo and not nid: sys.exit(f'uma obra {FEM[cat]} não leva núcleo (só do {T.CATS[M.MATERIA_ATE + 1]} para cima)')
    reg = dict(quem=pid, lugar=lid, tipo='forjar', oficio=of, peca=dict(peca), cat=cat, blocos=0, pede=O.blocos_da_obra(cat, q, cap) if lei else O.blocos(cat), materia=mat, nucleo=nid)
    if A: reg.update(un=A['un'], pede=max(1, O.blocos_da_obra(cat, A['quarto_paga'], cap) + A['blocos']), **({'sem_banca': True} if A['sem_banca'] else {}))
    if lei: reg['quarto'] = q
    if nid and peca.get('assenta'): reg['assenta'] = peca['assenta']      # (variedade)
    if A and A.get('sem_nucleo'): reg['sem_nucleo'] = True      # (variedade)
    if cap: reg['capricho'] = cap
    if km: reg['molde'] = km
    if ta: reg['talho'] = ta      # (a equipe, catálogo) ocupa um dos lugares da peça (não é a mais, como o molde)
    if reforca:                                             # (o turno 77, o pedido do jogador) O REFORÇO: a ferramenta volta à bigorna com a matéria da obra; a soma é a da obra nova
        rv = E['itens']['itens'].get(reforca) or sys.exit(f'não há o item "{reforca}" no Livro de Itens')
        if nao := _reforca_nao(E, pid, peca, rv, valor(E, pid, cat, of, quarto=q, capricho=cap, peca=peca, un=A['un'] if A else None)['teto'] if lei and G.vale(E) else None): sys.exit(nao)
        reg['reforca'] = reforca
        if G.vale(E): reg['reforca_nome'] = rv['nome']      # (variedade) para a tela a chamar pelo nome, se ela sumir do Livro no meio
        if ta: catalogo.talho_reforco(rv, ta, cat)      # (a equipe, catálogo) a peça que já tem o efeito, ou já está cheia, não leva o talho: diz antes de gastar o mês
    if rancor:                                              # (fase 5a, 4.6) A OBRA COM RANCOR (rancor=QUEM: a vingança contra alguém com nome, ou o luto de alguém com nome morto): a arma Épica ou acima nasce com a Sede, maldita
        if rancor not in E['gente'] or rancor == pid: sys.exit(f'rancor= pede alguém com nome (o id de uma pessoa, viva ou morta, que não seja quem forja): "{rancor}" não serve')
        if peca['tipo'] != 'arma': sys.exit('a Sede é de arma: a obra com rancor é uma arma')
        reg['rancor'] = rancor
    if nao := G.primeiro('obra.recusa', E, pid, reg): sys.exit(nao)      # (variedade) antes de a matéria sair da carga
    ef = [['pessoa', pid, 'carga.' + k, 'soma', -n] for k, n in mat.items() if n] + [['obra', 'abre', reg]] + (A['ef'] if A else []) + ([catalogo.talho_gasta(E, pid, ta)] if ta else [])
    if lei and p.get('classe'): __import__('unica_gente').ouvido(E, pid, reg, ef)      # (a etapa 310, a parte 10) o Ferro Me Contou: o dado que já caiu vai com a obra
    if nid: ef.append(['item', nid, 'historia', 'junta', f"Dia {E['relogio']['dia']}: entrou na obra de {peca['nome']}"])
    G.avisa('obra.abre', E, pid, reg, ef)      # (variedade)
    fiou = ''.join('. ' + x.rstrip('.') for x in ((reg.get('fiado') or {}).get('diz'), reg.pop('cobrou', None)) if x)      # (variedade) o fiado, e o que o jeito da matéria cobrou ao abrir
    poupa = ' (o poupa-ferro poupou 1 de metal)' if (_poupou(E, pid, peca) if G.vale(E) else mat != materia_de(peca)) else ''; diz_molde = f'; o molde: {km}' if km else ''      # (variedade)
    if reforca: diz_molde += f"; o REFORÇO de {E['itens']['itens'][reforca]['nome']} ({reforca})"
    estado.aplica(E, evento_de(of), ef, onde=lid, quem=[pid], texto=f"{p['nome']} abre a obra: {_peca(peca)}; entram {_lista(mat)}" + (f" e {E['itens']['itens'][nid]['nome']}" if nid else '') + poupa + diz_molde + _diz_escolha(q, cap) + (A['diz'] if A else '') + fiou)      # (variedade)
    oid = f"o{E['itens']['oseq']:04d}"; ferro_ = __import__('nucleos').entra_diz(E, nid) if nid and G.vale(E) else ''      # (variedade)
    R = continua(E, pid, oid, __import__('forja_alta').abre_parada(E, E['itens']['obras'][oid], blocos)); ferro_ = ferro_ if R['feitos'] else ''      # (variedade)
    R['texto'] = f"Obra {oid} aberta: {_peca(peca)}" + (f". Entraram {_lista(mat)}" + (f" e o núcleo {nid}{ferro_}" if nid else '') + poupa if mat or nid or not G.vale(E) else '') + _diz_escolha(q, cap) + (A['diz'] if A else '') + (f". O MOLDE DE MESTRE: se a peça sair {FEM[cat]} ou acima, nasce com {km}, fora do teto" if km else '') + (catalogo.talho_diz(ta, FEM[cat]) if ta else '') + fiou + '.\n' + R['texto']      # (variedade)
    return R


def _obra(E, pid, oid=None):
    minhas = obras_de(E, pid)
    if oid:
        if oid not in minhas: sys.exit(f'não há a obra "{oid}" aberta em nome de {E["gente"][pid]["nome"]}' + (f' (abertas: {", ".join(minhas)})' if minhas else '') + ('. Nada mudou.' if G.vale(E) else ''))
        return minhas[oid]
    if len(minhas) == 1: return next(iter(minhas.values()))
    sys.exit('não há obra aberta.' if not minhas else f'há mais de uma obra aberta: diga qual ({", ".join(minhas)})')


def _nome_obra(E, o):
    if o['tipo'] == 'forjar': return _peca(o['peca'])
    if o['tipo'] == 'outro': return o.get('nome') or 'a obra'      # (variedade)
    if o['tipo'] in ('leva', 'gravar', 'pedra'): return o.get('nome') or o['tipo']                   # a leva e a gravação guardam o nome delas ao abrir
    it = E['itens']['itens'].get(o['item']); return f"o ajuste de {it['nome'] if it else o['item']}"


def _sem_dono(E, pid, o, feitos, pq):      # (variedade)
    """quem forjava morreu no meio dos blocos: a obra saiu do mundo com ele (estado: a morte), e o comando diz isso e grava o que aconteceu, em vez de cair"""
    p = E['gente'][pid]; txt = f"{p['nome']} trabalha {tantos(feitos, 'bloco')} na obra {o['id']}, {_nome_obra(E, o)}, e " + ('morre com ela por fechar' if p['estado'] != 'vivo' else 'ela já não está na bancada')
    return dict(obra=o['id'], feitos=feitos, parou=pq, fim=None, item=None, rolagem=None, morreu=p['estado'] != 'vivo', texto=txt + (f'. PAROU: {pq}' if pq else '.'))


def _com_saida(E, oid, nao):
    """toda recusa de uma obra em curso diz a saída: nenhuma fica presa sem fim na tela"""
    if not G.vale(E): return nao
    nao = nao.rstrip()
    if nao.endswith('Nada mudou.'): nao = nao[:-len('Nada mudou.')].rstrip()
    nao = nao.rstrip('.')
    if 'larga' not in nao: nao += f". Ou largue a obra, de onde estiver: `oficio.py larga {oid}`"
    return nao + '. Nada mudou.'


def continua(E, pid, oid=None, blocos=None, vigilia=False, junto=None):
    """trabalha na obra aberta. Para quando os blocos fecham (e aí sai o teste), quando acabam os blocos pedidos, ou quando o corpo cruza um limiar."""
    p = _vivo(E, pid); o = _obra(E, pid, oid); oid = o['id']; of = o['oficio']
    if p['lugar'] != o['lugar']: sys.exit(_com_saida(E, oid, f"a obra {oid} está {_em(E, o['lugar'])}: é lá que se trabalha nela"))
    if banca_dele(E, pid, o['lugar'], of) is None and not o.get('sem_banca'): sys.exit(_com_saida(E, oid, _sem_banca(E, o['lugar'], of) + f": a obra {oid} não anda"))      # (variedade)
    import unica_oficio
    if o.get('dados'): return dict(obra=oid, feitos=0, parou=None, fim=None, item=None, rolagem=o['dados'], rubra=True, texto=unica_oficio.mesa_rubra(E, o) + '\n' + _diz_larga_rubra(o))      # (a etapa 310, a parte 10) os dados já caíram e estão guardados: não se rola outra vez
    if blocos != 0 and (nao := G.primeiro('obra.recusa', E, pid, o)): sys.exit(_com_saida(E, oid, nao))      # (variedade) blocos=0 só abre: a recusa já foi perguntada antes de a matéria sair
    if vigilia:      # (variedade)
        unica_oficio.vela(E, pid, o)      # (variedade)
        if oid not in E['itens']['obras']: return _sem_dono(E, pid, o, 0, None)      # (variedade) morreu velando
        o = E['itens']['obras'][oid]      # (variedade)
    if o.get('nucleo') and E['itens']['itens'].get(o['nucleo'], {}).get('dono') != pid: sys.exit(_com_saida(E, oid, f"o núcleo da obra {oid} não está mais na mão de quem forja: a obra não anda"))
    if o['tipo'] in ('ajustar', 'gravar') and _ajuste_solto(E, o): sys.exit(_com_saida(E, oid, f"{_ajuste_solto(E, o)}: a obra {oid} não anda"))       # a gravação, como o ajuste, trabalha na peça de alguém que está ali
    falta = max(0, o['pede'] - o['blocos']); n = falta if blocos is None else max(0, min(int(blocos), falta)); nome = _nome_obra(E, o)
    fa = estado.da_etapa('forja_alta') if G.vale(E) else None      # (variedade) os marcos da obra (a área 4): ate_marco(E, o, n) -> quantos blocos até a pergunta; chegou(E, pid, oid), depois dos blocos, grava a pergunta
    if blocos != 0 and hasattr(fa, 'atrasada'): fa.atrasada(E, pid, oid); o = E['itens']['obras'][oid]      # (variedade) o marco que a obra já passou sem perguntar (aberta antes da etapa, ou andada por outra mão) pergunta agora
    if hasattr(fa, 'ate_marco'): n = max(0, min(n, fa.ate_marco(E, o, n)))      # (variedade)
    n = max(0, min(n, int(G.passa('obra.ate', n, E, pid, o))))      # (variedade)
    import habilidade
    n, por_bloco, un_txt = unica_oficio.blocos(E, pid, o, n) if o.get('un') else (n, None, '')      # (a parte 10) o que a única cobra por bloco (o frio, a bigorna do rei, a vigília, o fogo que se reacende)
    por_junto, diz_junto = unica_oficio.junto(E, pid, junto) if junto else (None, None)
    calor0 = habilidade.calor(E, pid, oid); calma = habilidade.alivio(E, pid, of, o['lugar'])      # (a parte 2, fase 2) o Malho Quente esquenta nos blocos seguidos; a Paciência tira o cansaço do bloco pesado (a equipe, catálogo: e o Brio, com alguém olhando)
    feitos, pq = ato.passa(E, pid, n, evento_de(of, o['tipo']), esforco='pesado', texto=f"{p['nome']} trabalha na obra: {nome}",
                           mais=lambda i: [['obra', oid, 'blocos', 'soma', 1], ['pessoa', pid, 'treino.' + of, 'soma', 1]] + ([['pessoa', pid, 'cansaco', 'soma', -calma]] if calma else []) + (por_bloco(i) if por_bloco else []) + (por_junto(i) if por_junto else []) + G.junta('obra.bloco', E, pid, o, i), uso=('bancada', of),      # (variedade) obra.bloco
                           para=not unica_oficio.vela_aberta(o))
    if oid not in E['itens']['obras'] or E['gente'][pid]['estado'] != 'vivo': return _sem_dono(E, pid, o, feitos, pq)      # (variedade) morreu trabalhando, e a obra foi com ele
    if feitos and hasattr(fa, 'chegou'): fa.chegou(E, pid, oid)      # (variedade)
    o = E['itens']['obras'][oid]; p = E['gente'][pid]
    if feitos and o['tipo'] == 'forjar': habilidade.esquenta(E, pid, oid, calor0, feitos)
    R = dict(obra=oid, feitos=feitos, parou=pq, fim=None, item=None, rolagem=None)
    R['texto'] = f"{p['nome']} trabalha {tantos(feitos, 'bloco')} na obra {oid}, {nome}: {o['blocos']} de {o['pede']}" + un_txt + (diz_junto() if diz_junto else '') + (sobe(E, pid, of) if feitos else '') + (f'. PAROU: {pq}' if pq else '')
    if o['blocos'] >= o['pede'] and E['gente'][pid]['estado'] == 'vivo':
        F = remata(E, oid); R.update(fim=F['fim'], item=F['item'], rolagem=F['rolagem'], cat=o['cat'], sai=F.get('sai'), **({'rubra': True} if F.get('rubra') else {})); R['texto'] += '\n' + F['texto']
    else: R['texto'] += ''.join('\n' + x for x in G.junta('obra.mostra', E, pid, o))      # (variedade)
    return R


def remata(E, oid, fecha=False):
    """os blocos fecharam: sai o teste final (dado de verdade, uma vez) e a obra fecha"""
    o = E['itens'].get('obras', {}).get(oid) or sys.exit(f'não há a obra "{oid}"')
    if o['blocos'] < o['pede']: sys.exit(f"a obra {oid} tem {o['blocos']} de {o['pede']} blocos: o teste só sai quando os blocos fecham")
    _vivo(E, o['quem'])
    if o['tipo'] == 'leva': import alquimia; F = alquimia.remata(E, o, fecha)          # a leva da alquimia e a gravação do encanto: quem remata é o módulo delas
    elif o['tipo'] == 'gravar': import encanto; F = encanto.remata(E, o, fecha)
    elif o['tipo'] == 'pedra': import bancada; F = bancada.remata_pedra(E, o)      # (a bancada inteira) a pedra de feitiço
    elif o['tipo'] == 'outro': import forja_alta; F = dict(dict(item=None, rolagem=None), **forja_alta.oo_remata(E, o, fecha))      # (variedade) a obra que não é nenhuma das de sempre
    else: F = _remata_forja(E, o, fecha) if o['tipo'] == 'forjar' else _remata_ajuste(E, o)
    if F.get('fim') in ('acertou', 'abaixo', 'perdeu', 'maldita') and G.ha('obra.fechou') and G.vale(E):      # (variedade) a obra fechou: a peça, a leva, a gravação, a pedra, o ajuste e a `outro` (o['tipo'] diz qual), com a coisa já no Livro, ou perdida (iid None)
        o2 = dict(o, fim=F['fim'], dados=F.get('rolagem'), sai=F.get('sai'), volta=dict(F.get('volta') or {})); vai = (F.get('itens') or [F.get('item')]) if F['fim'] in ('acertou', 'abaixo') else [None]      # (variedade) a mesma cópia para todos: o que um escreve nela, o de ordem maior lê
        F['texto'] += ''.join('\n' + x for i in vai for x in G.junta('obra.fechou', E, o['quem'], i, o2))      # (variedade)
    if F.get('rubra'): F['texto'] += '\n' + _diz_larga_rubra(o)      # (a revisão do Dia 310) a obra parou com o dado à vista (a peça, a leva ou a gravação): a mesa diz já aqui o que custa largar; a leva e a gravação só o diziam ao retomar
    return F


def fecha(E, pid, oid=None):
    """(a etapa 310, a parte 10) A PEÇA RUBRA fecha como está: os dados guardados na obra decidem, sem rolar outra vez. Fecha-se onde a obra está, como se trabalha nela; de longe, só se larga"""
    o = _obra(E, pid, oid)
    if not o.get('dados'): sys.exit(f"a obra {o['id']} não está rubra: os dados dela ainda não caíram (`oficio.py continua {o['id']}`)")
    if E['gente'][pid]['lugar'] != o['lugar']: sys.exit(f"a obra {o['id']} está {_em(E, o['lugar'])}: é lá que se fecha (de longe, só se larga: `oficio.py larga {o['id']}`)")      # (a revisão do Dia 310) sem isto a peça nascia na mão de quem estava noutra cidade
    return remata(E, o['id'], fecha=True)


def _remata_valor(E, o, fecha=False):
    """(a LEI DO VALOR) os blocos fecharam: saem os quatro dados, um por parte (uma vez; as faces de partida decidem os dados especiais), e a soma decide a categoria da peça. O quarto e
    o capricho são os que a obra guardou ao abrir (a obra aberta antes do Dia 310 não os tem: o acaso, sem capricho)"""
    estado.em_cena(E, o['quem'])                            # quem não é o personagem descansou em casa antes de voltar à bancada: a pena do corpo é a de agora
    oid = o['id']; pid = o['quem']; p = E['gente'][pid]; cat = o['cat']; peca = o['peca']; lid = o['lugar']; of = o['oficio']; nid = o.get('nucleo'); L = E['itens']['itens']
    if nid and nid not in L: sys.exit(f'o núcleo da obra {oid} não está mais no Livro de Itens: a obra não fecha (largue-a com `larga`)')
    if nid: o['nuc_antes'] = dict(de=L[nid].get('de'), cat=L[nid]['cat'])      # (variedade)
    c = valor(E, pid, cat, of, lid, o.get('quarto') or 'acaso', o.get('capricho'), peca, o.get('un'))
    if o.get('rubra'): c.update(teto=o['rubra']['teto'], ferramenta_cat=o['rubra']['fc'], fx=o['rubra']['fx'])      # (a parte 10) a conta é a da hora em que os dados caíram
    nuc = L[nid]['nome'] if nid else None; dia = E['relogio']['dia']; fam = _fam(peca); fc = -1 if c['ferramenta_cat'] is None else c['ferramenta_cat']
    fx = c['fx']; prumo = fx['prumo']; lastro = bool(fx.get('lastro')); fagulha = bool(fx.get('fagulha')); tempera = fx['tempera']; km = o.get('molde')
    th = c['hab']['tempera']; so_teto = c['hab']['tempera_so_teto']                # (fase 2) a Têmpera Certa do dia (do Iniciante e do Aprendiz, só no teto); vale o maior com a da ferramenta
    import unica_oficio                                     # (a etapa 310, a parte 10) as únicas que mexem nos quatro dados param a obra com eles à vista
    r = unica_oficio.dados(E, o, c, lambda: teste.rola_partes(E, f"forjar {_peca(peca)}", __import__('unica_gente').ouvidos(o, c['partes']), c['contra'], quem=pid, pena=c['pena'], dom=c['oculto']), fecha)
    if r is None: o = E['itens']['obras'][oid]; return dict(obra=oid, fim=None, item=None, rolagem=o['dados'], sai=None, cat=cat, efeitos=None, rubra=True, texto=unica_oficio.mesa_rubra(E, o))      # a peça está rubra: nada fechou ainda (o que custa largar, quem diz é o `remata`)
    uns, vintes, n19, n20 = (0, 0, 0, 0) if r.get('posto_a_mao') else unica_oficio.le(r)      # o dado posto à mão (só na prova): sem dado especial
    import dons                                             # (a parte 2, fase 3) o LAÇO DE NÚCLEO: a peça com o núcleo da própria caça nasce com +1 efeito (no teto; a sobra enche)
    laco = 1 if nid and 'laco_nucleo' in dons.feitos(p) and (L.get(nid) or {}).get('abatido') == pid else 0
    po = (c.get('dons') or {}).get('oculto') or 0; prumo_r = min(O.PRUMO_MAX, prumo + po)      # (o conserto da fase 3) o prumo do dom raro escondido entra no dado, não na mesa
    def saida(total, pr=None):
        x_ = _resolve(total, uns, vintes, c['teto'], fc, prumo_r if pr is None else pr, lastro)
        tp = max(tempera, th if th and (not so_teto or x_['cat'] == c['teto']) else 0)
        return x_, conta_efeitos(x_, n20, n19, fagulha, tp, molde=bool(km) and x_['cat'] is not None and not x_['salva'] and x_['cat'] >= cat, molde_num=de_numero(km), laco=laco)
    x, ce = saida(r['total']); degrau = bool(fx.get('degrau'))
    raro_fez = None
    if po and prumo_r > prumo and x['cat'] is not None:       # o dom raro escondido FEZ a diferença: sem ele, a peça sairia com menos efeitos (ou menos cheios); aí ele se mostra
        _, cs_ = saida(r['total'], prumo)
        if (cs_['efeitos'], cs_['cheios']) != (ce['efeitos'], ce['cheios']): raro_fez = cs_
    if c['oculto']:                                          # o dom escondido FEZ a diferença se, sem ele, a peça sairia noutra categoria (ou se perderia), ou (fase 1a) com outro número de efeitos,
        xs, cs = saida(r['total'] - c['oculto'])             # ou com menos cheios (os que a peça guarda: a mesa mostra a soma sem o dom, e ela tem de bater com o que a peça leva)
        cheios_de = lambda ce_: (lambda g: g[2] + sum(1 for e in g[0] if e.get('cheio')))(_guarda(peca['tipo'], x['cat'], ce_, km, degrau, peca.get('forma'), o.get('corte'))) if x['cat'] is not None else 0
        r['fez'] = ((True if xs['cat'] is None else 'faixa') if xs['cat'] != x['cat'] else 'efeitos' if cs['efeitos'] != ce['efeitos']
                    else 'cheio' if cheios_de(cs) != cheios_de(ce) else False)
    sai = x['cat']; ef = []; it = None
    fim = 'perdeu' if sai is None else 'acertou' if sai >= cat else 'abaixo'
    if sai is not None:
        padrao = molde(peca['tipo'], cat, familia=peca.get('familia'), material=peca.get('material'), cobre=peca.get('cobre'), forma=peca.get('forma') if peca['tipo'] == 'foco' else None, talhe=peca.get('talhe'), oficio=(peca.get('forma') if peca.get('forma') in ('martelo', 'tenaz') else peca.get('oficio')) if peca['tipo'] == 'ferramenta' else None)['nome']
        nome = None if sai != cat and peca['nome'] == padrao else peca['nome']           # a peça sem nome próprio ganha o nome da categoria em que nasceu
        forma = {'oficio': peca.get('oficio'), 'forma': peca.get('forma') or 'jogo'} if peca['tipo'] == 'ferramenta' else {} if peca['tipo'] in ('amuleto', 'gazua') else dict(familia=peca.get('familia'), material=peca.get('material'), cobre=peca.get('cobre'), **({'talhe': peca['talhe']} if peca.get('talhe') else {}))
        it = item(peca['tipo'], sai, nome, dono=pid, feito_por=pid, dia=dia, **forma)
        era = f"matéria {FEM[min(cat, M.MATERIA_ATE)]}" + (f" e núcleo {T.CATS[cat]}" if cat > M.MATERIA_ATE else '')
        if cat > M.MATERIA_ATE and not nuc and peca.get('materia_de') and G.vale(E): era = f"categoria {FEM[cat]} só pela matéria, {estado.nome_bem(__import__('materiais').chave(peca['materia_de']), p)}"      # (variedade) a porta usada
        elif cat > M.MATERIA_ATE and nuc and peca.get('materia_de') and G.vale(E): era = f"categoria {FEM[cat]}, de {estado.nome_bem(__import__('materiais').chave(peca['materia_de']), p)} e núcleo {T.CATS[L[nid]['cat']]}"      # (variedade) as duas coisas que entraram
        como = f"Dia {dia}: {p['nome']} forjou {_em(E, lid)}" + (f', com {nuc}' if nuc else '') + f" (a soma: {teste.total_visto(r)}; a obra era de {era})"
        if x['tosca']: it['dur'][0] = max(1, int(it['dur'][1] * O.TOSCA)); como += '; a peça saiu tosca'
        if o.get('corte') and G.vale(E): it['corte'] = o['corte']; degrau = degrau and escolhe_agora(it)      # (variedade) o corte vem antes: a peça de por cima não guarda efeito
        it['teto_efeitos'] = ce['teto']                      # (fase 1a) o teto de efeitos, gravado ao nascer: o da categoria, mais a obra-prima no teto e o molde
        do_molde, livres, cheios, perdidos = _guarda(peca['tipo'], sai, ce, km, degrau, peca.get('forma'), o.get('corte'))     # o MOLDE DE MESTRE (fora do teto; o de número leva o primeiro cheio); os cheios que a peça guarda
        it['efeitos'].extend(do_molde)
        import catalogo; do_talho, livres, cheios, talho_txt = catalogo.talho_nasce(o, sai, livres, cheios, ce['teto'], do_molde); it['efeitos'].extend(do_talho)      # (a equipe, catálogo) o efeito riscado do livro
        sede = _sede(o, peca, sai, livres)                   # (fase 5a, 4.6) A SEDE: a obra com rancor, arma Épica ou acima, com um efeito por escolher: a Sede toma o lugar dele, e a peça sai maldita
        if sede:
            it['efeitos'].append(dict(chave='sede')); livres -= 1; cheios = min(cheios, livres); it['maldita'] = sede; it['obra_rancor'] = o['rancor']; degrau = False
            como += f"; forjada com rancor contra {E['gente'][o['rancor']]['nome']}: nasce com a SEDE, e maldita"
        elif o.get('rancor'): como += f"; forjada com rancor contra {E['gente'][o['rancor']]['nome']}, mas a Sede não pegou (só na arma Épica ou acima, com um efeito para tomar)"
        if livres: it['efeitos_livres'] = livres
        if cheios: it['cheios_livres'] = cheios
        if fx.get('sinete') and not dons.calado(E, pid): it['sinete'] = pid              # o SINETE: a peça leva o nome de quem a forjou (o conserto da fase 3: a Jura do Nome Calado, nenhuma peça o leva)
        if degrau: it['degrau'] = True                       # o DEGRAU EMPRESTADO: um efeito dela pode ser da força de cima (só em peça de até 3 efeitos)
        xt, ct = (x, ce) if raro_fez is not None else saida(r['total'], prumo)      # (a conferência do Dia 59) o prumo escondido que não decidiu fica fora do texto (a mesa e a história); o que decidiu se conta, com a frase do dom
        faixa_txt = _diz_faixa(xt, ct, c['teto'], prumo_r if raro_fez is not None else prumo, it, perdidos=perdidos, molde_cheio=any(e.get('cheio') for e in do_molde))
        if faixa_txt: como += f"; {faixa_txt}"
        if talho_txt: como += f'; {talho_txt}'
        if x['como']: como += f"; {x['como']}"
        if nid and L[nid].get('de'): it['nucleo_de'] = L[nid]['de']
        G.avisa('obra.nasce', E, pid, o, it)      # (variedade)
        it['historia'].append(como); ef.append(['item', 'nasce', it])
        for grau, quer in sorted(O.FEITO_OBRA.items()):                     # o feito: uma obra nascida da categoria certa (ou melhor)
            if it['cat'] >= quer and p.get('marca', {}).get(f'feito_{of}', 0) < grau: ef.append(['pessoa', pid, f'marca.feito_{of}', 'poe', grau])
    ref = o.get('reforca'); ref_txt = ''
    if ref:                                                  # (o turno 77) O REFORÇO: a peça sobe se a soma a passa; se não, fica como estava e a matéria se gasta
        velho = L.get(ref)
        if it is not None and velho is not None and velho.get('dono') == pid and it['cat'] > velho['cat']:
            vpad = molde('ferramenta', velho['cat'], oficio=velho.get('forma') if velho.get('forma') in ('martelo', 'tenaz') + tuple(O.FERRAMENTA_COLETA) else velho.get('oficio'))['nome'] if velho['tipo'] == 'ferramenta' else None
            if velho['nome'] != vpad: it['nome'] = velho['nome']
            it['efeitos'] = [dict(e) for e in velho.get('efeitos') or []] + [e for e in it['efeitos'] if e.get('chave') not in {x.get('chave') for x in velho.get('efeitos') or []}]
            if velho['tipo'] != 'ferramenta': import bancada; ef += bancada.cresceu(E, pid, velho, it, o)      # (a bancada inteira) a peça de luta que cresce: o sob medida, os encantos, o laço
            elif G.vale(E): ef += __import__('forja_alta').segue(E, o, velho, it)      # (variedade) a ferramenta também é a mesma
            cabe = max(0, it['teto_efeitos'] - sum(1 for e in it['efeitos'] if not e.get('runa')))
            if (it.get('efeitos_livres') or 0) > cabe: it['efeitos_livres'] = cabe
            if not it.get('efeitos_livres'): it.pop('efeitos_livres', None); it.pop('cheios_livres', None)
            elif (it.get('cheios_livres') or 0) > it['efeitos_livres']: it['cheios_livres'] = it['efeitos_livres']
            it['historia'] = list(velho.get('historia') or []) + [h + f"; REFORÇADA: era {velho['nome']} ({ref}, {T.CATS[velho['cat']]})" for h in it['historia']]
            ef.append(['item', ref, 'some'])
            ef += __import__('bancada').no_lugar(E, velho)      # (a bancada inteira) a peça de luta volta para a mão, ou para o corpo, de quem a usava
            ref_txt = f"o REFORÇO pega: {velho['nome']} volta da bigorna {FEM[sai]}, com os efeitos que tinha" + ('. ' + __import__('forja_alta').reforco_diz(E, pid, o, velho, feito=True).rstrip('.') if G.vale(E) else '')      # (variedade)
        else:
            ef = [e for e in ef if not (e[0] == 'item' and e[1] == 'nasce') and not (e[0] == 'pessoa' and str(e[2]).startswith('marca.feito_'))]
            ref_txt = f"o REFORÇO não pega (a peça sairia {FEM[sai] if sai is not None else 'perdida'}): {velho['nome'] if velho else o.get('reforca_nome') or ref} fica como estava, e a matéria se gasta" + (f": {_lista(o['materia'])}" if G.vale(E) and o.get('materia') else '')      # (variedade) o que se gastou, com o número
            it = None
    volta = recobro(o.get('materia') or {}) if sai is None and fx.get('recobro') else {}       # o RECOBRO: a obra perdida devolve metade da matéria (para cima, no total)
    salvou = sai is None and not volta and bool(c['hab'].get('salva'))      # (a equipe, catálogo) a Têmpera Certa do dia: sem o recobro da ferramenta, é ela que salva parte da matéria
    if salvou: import catalogo; volta = catalogo.devolve(o.get('materia') or {}, c['hab']['salva'])
    ef += [['pessoa', pid, 'carga.' + k, 'soma', n] for k, n in volta.items()]
    if nid: ef += __import__('forja_alta').destino(E, o, it)      # (variedade) o núcleo vai conforme o jeito de assentar; a frase dele se lê dos efeitos, depois das únicas (nd_txt)
    rf = __import__('bancada').receita_feita(E, pid, peca['tipo'], peca.get('familia') or peca.get('material') or peca.get('forma') or peca.get('oficio'), ja=ef) if it is not None else []; ef += rf      # (a bancada inteira) a receita própria
    ef.append(['obra', oid, 'fecha'])
    if talento.decidiu(r): ef += talento.mostra(E, pid)
    raro_txt = ''
    if raro_fez is not None and it is not None and not dons.visto(p):          # (o conserto da fase 3) o dom raro escondido se mostra quando decide ("sem o dom, ...")
        ef.append(['pessoa', pid, 'marca.raro_visto', 'poe', dia]); k_ = dons.raro(p)
        raro_txt = (f"\nHá alguma coisa nas mãos de {p['nome']}: {dons.nome_raro(k_)} ({dons.TD.RAROS[k_]['faz']}; o fardo: {dons.TD.RAROS[k_]['fardo']}). "
                    f"Sem o dom, a peça saía com {raro_fez['efeitos']} efeito{'s' if raro_fez['efeitos'] != 1 else ''}" + (f" e {raro_fez['cheios']} cheio{'s' if raro_fez['cheios'] != 1 else ''}" if raro_fez['cheios'] != ce['cheios'] else '') + '.')
    import habilidade                                       # (a parte 2, fase 2) a marca da obra (a cena), a Têmpera Certa gasta, o calor que esfria
    errar = sum(q for k, q in c['chances'].items() if k is None or k < cat)
    ef += habilidade.marca_obra(E, pid, c['hab'], errar, usou_tempera=salvou or bool(th) and sai is not None and (not so_teto or sai == c['teto']), venceu=fim == 'acertou')
    dons_txt = _dons_da_obra(E, pid, of, lid, it, nid, c, ef) if it is not None else ''      # (a parte 2, fase 3) a experiência da obra, os dons
    conta_txt = f"soma {teste.total_visto(r)}"
    if sai is None: txt = (('o reforço: ' if ref else '') + f"a obra de {_peca(peca)} se perde ({conta_txt}" + (f"; {x['como']}" if x['como'] else f", abaixo da CD do Comum, {O.VALOR_CD[0]}") + f"): some a matéria ({_lista(o['materia'])})" + (f' e some {nuc}' if nid and not G.vale(E) else '')      # (variedade) nd_txt vem depois
                           + (f"; {'a Têmpera Certa' if salvou else 'o recobro'} devolve {_lista(volta)}" if volta else '; o recobro não tinha o que devolver' if fx.get('recobro') else ''))
    elif it is None: txt = f"{p['nome']} tenta o reforço: {conta_txt}; " + ref_txt
    else:
        txt = f"{p['nome']} forja {it['nome'] if ref else peca['nome'] if nome else _peca(it)}: {conta_txt}, a peça sai {FEM[sai]}" + (' (tosca)' if x['tosca'] else '')
        txt += (f"; {faixa_txt}" if faixa_txt else '') + (f"; {x['como']}" if x['como'] else '')
        if talho_txt: txt += f'; {talho_txt}'
        if it.get('sinete') and (it['sinete'] == pid or not G.vale(E)): txt += '; leva o seu sinete'      # (variedade) a reforçada segue com o de quem a fez
        if ref_txt: txt += '; ' + ref_txt
        txt += __import__('bancada').receita_diz(E, pid, rf)      # (a bancada inteira) a receita que cresceu
    un_txt = unica_oficio.nasce(E, o, c, r, it, ef)
    if nid and G.vale(E): fa_ = __import__('forja_alta'); fa_.rebaixou(E, o, it, ef); un_txt += fa_.destino_diz(E, o, it, ef, nuc)      # (variedade) o que houve com o núcleo e com a mão que o segurava, em todo fim
    if it is not None: dons_txt = '\n'.join(t for t in (dons_txt, __import__('nome_lamina').orgulho(E, pid, it, r, x, ef, ref, c['partes'])) if t)      # (a equipe, nome) O ORGULHO DA OBRA: a primeira de cada categoria fica no corpo (depois da única: a runa que racha na brasa ainda baixa a categoria)
    estado.aplica(E, evento_de(of), ef, onde=lid, quem=[pid], texto=txt + un_txt)
    iid = f"i{E['itens']['seq']:04d}" if it else None
    escolhas = _escolhe_ao_nascer(E, pid, iid, o) if iid else ''          # (fase 1a) a ferramenta escolhe na hora: pela receita do jogador, ou sozinha (quem não é o jogador)      # (variedade)
    gr = sobe(E, pid, of); gr_fim = bool(dons_txt) and gr.startswith('. ')      # (o conserto F) o grau firma DEPOIS do evento da obra: com a frase da obra, a do grau (a conta de agora) vem por último
    out = (_cola(teste.diz(E, r) + "\n  as CDs: " + ' · '.join(f"{FEM[k]} {O.VALOR_CD[k]}" for k in range(min(c['teto'], len(O.VALOR_CD) - 1) + 1))
           + f" (o teto: {FEM[c['teto']]}" + (', a porta do degrau' if c.get('porta') else '') + (f", e o teto da Lendária: {c['corte']} do que ele soma não contou" if c.get('corte') else '') + ')'
           + (f" · {_diz_fx_obra(E, pid, of, c, fx)}" if _diz_fx_obra(E, pid, of, c, fx) else '') + '\n' + txt + un_txt
           + (f'. Entrou no Livro de Itens: {iid}' if iid else '') + (f'. {escolhas}' if escolhas else ''), _diz_dom(E, pid, r), '' if gr_fim else gr)      # (o conserto H) a frase do dom que decidiu entra pelo _cola: com o ponto antes dela
           + ''.join(f'\n{x}' for x in habilidade.sobe_mesa(E, pid)) + (f"\n(as habilidades: {c['hab']['diz']})" if c['hab']['diz'] else '')
           + (f"\n(os dons: {', '.join(c['dons']['diz'])})" if c.get('dons', {}).get('diz') else '') + raro_txt + (f"\n{dons_txt}" if dons_txt else '') + (f"\n{gr[2:]}" if gr_fim else ''))
    return dict(obra=oid, fim=fim, item=iid, rolagem=r, texto=out, sai=sai, cat=cat, efeitos=ce, **({'volta': dict(volta)} if volta else {}))      # (variedade) volta: a matéria que o recobro ou a Têmpera Certa já devolveu


def _dons_da_obra(E, pid, of, lid, it, nid, c, ef):
    """(a parte 2, fase 3) o que a obra que nasceu traz de dons e de nível, no mesmo evento dela (ef ganha os efeitos): A EXPERIÊNCIA pela categoria que saiu (a primeira de cada categoria,
    da Rara para cima, conta o dobro); o Fogo Guardado gasto; a conta da Mão de Ourives desperta (a peça de 3 efeitos ou mais); os feitos primeiros da forja (a peça de 4 efeitos ou mais;
    o núcleo da própria caça); a alcunha da obra Única ou maior. Devolve a frase da mesa (ou '')"""
    import nivel, dons
    p = E['gente'][pid]; sai = it['cat']; L = []
    prim = nivel.primeira_obra(p, sai)
    x = nivel.feito(E, pid, [nivel.nivel_obra(sai, primeira=prim)], of, f"a obra {FEM[sai]}", ja=ef); ef += x
    if prim: ef.append(['pessoa', pid, 'marca.primeiras', 'poe', sorted(set(((p.get('marca') or {}).get('primeiras') or []) + [sai]))])
    if c.get('dons', {}).get('fogo'): ef += dons.gasta(E, pid, 'fogo_guardado', ja=ef)
    n_ef = len(it.get('efeitos') or []) + (it.get('efeitos_livres') or 0)
    if n_ef >= 3: ef += dons.desperta(E, pid, 'obra3', 1, ja=ef)
    a = dons.acordou(E, pid, ef)
    if a: L.append(a)
    fe = []
    if n_ef >= 4: fe += dons.feito(E, pid, 'fogo_guardado', lid, ja=ef + fe)
    if nid and (E['itens']['itens'].get(nid) or {}).get('abatido') == pid: fe += dons.feito(E, pid, 'laco_nucleo', lid, ja=ef + fe)
    ef += fe; t = dons.mudou(E, pid, fe)
    if p.get('jogador') and any(isinstance(y, list) and y[:3] == ['pessoa', pid, 'experiencia'] for y in x + fe): L.insert(0, nivel.diz_subida(E, pid, x + fe))      # (a conferência do Dia 59) UMA frase sobre toda a experiência do evento: a da obra e a do feito primeiro
    if t: L.append(t)
    if sai >= 4: ef += dons.alcunha(E, pid, 'obra', lid, ja=ef, texto=f"{p['nome']} forjou uma peça {FEM[sai]}", agente=dons.TD.AGENTE.get(of, 'Ferreiro'), cat=FEM[sai], oficio=of)
    return '\n'.join(x for x in L if x)


def _sede(o, peca, sai, livres):
    """(fase 5a, 4.6) o molde da maldição da Sede, se a obra com rancor a dá: arma, da porta Épica para cima, com um efeito por escolher para a Sede tomar; senão, None.
    A maldição anda pelo uso (cada luta em que a Sede acorda), desce um passo a cada 7 dias sem ela, e sai com a CONTRAPEÇA (uma arma da mesma categoria, forjada em paz)."""
    import tabelas_pecas as TP
    if not o.get('rancor') or peca.get('tipo') != 'arma' or sai is None or sai < TP.SEDE['porta'] or livres < 1: return None
    x = TP.SEDE['maldicao']
    return dict(nome=x['nome'], cat=sai, tipo=x['tipo'], condicao=dict(tipo='contrapeca', cat=sai), anda='uso', desce=TP.SEDE['desce_dias'])


def _guarda(tipo, sai, ce, km=None, degrau=False, forma=None, corte=None):      # (variedade) corte
    """o que a peça guarda ao nascer, pela conta (ce): (o efeito do molde, os efeitos por escolher, os cheios por escolher, os cheios que se perdem). O MOLDE de número leva o
    primeiro cheio. Na FERRAMENTA, o cheio sem efeito de número onde cair se perde já ao nascer (a Comum não tem nenhum; a Incomum e a Rara, só o prumo; com o degrau
    emprestado, mais um de número da força de cima)."""
    if not escolhe_agora(dict(tipo=tipo, corte=corte)): return [], 0, 0, 0      # (a equipe, acertos) a gazua não leva efeito: não nasce com "2 por escolher" que nenhum comando deixa escolher
    do_molde = []; cheios = ce['cheios']
    if ce['molde'] and km:
        m = {'chave': km}
        if de_numero(km) and cheios: m['cheio'] = True; cheios -= 1
        do_molde.append(m)
    livres = ce['livres']; perdidos = max(0, cheios - livres); cheios -= perdidos       # (um cheio por efeito por escolher: a conta já os limita)
    falsa = dict(tipo=tipo, cat=sai, forma=forma, efeitos=list(do_molde), efeitos_livres=livres, **({'degrau': True} if degrau else {}))
    if escolhe_agora(falsa): mais = max(0, cheios - cheios_possiveis(falsa)); cheios -= mais; perdidos += mais
    return do_molde, livres, cheios, perdidos


def recobro(mat):
    """o RECOBRO (fase 1a): a matéria que a obra perdida devolve: a METADE, arredondada para cima no total, a começar pela principal. De cada matéria volta a metade, para
    baixo; a meia unidade que sobra no total volta das matérias de conta ímpar, a principal primeiro (a tenaz, 1 de metal e 1 de madeira: volta 1 de metal; o martelo de forja,
    2 e 1: volta 1 e 1; a espada, 3 de metal: volta 2)"""
    volta = {k: n // 2 for k, n in mat.items()}; quer = (sum(mat.values()) + 1) // 2
    for k in sorted((k for k, n in mat.items() if n % 2), key=lambda k: -mat[k]):
        if sum(volta.values()) >= quer: break
        volta[k] += 1
    return {k: n for k, n in volta.items() if n}


def _diz_fx(fx):
    """os efeitos das ferramentas em uso, em palavras (ou ''): os que mexem na obra e os do conserto e do ajuste"""
    P = []
    if fx.get('prumo'): P.append(f"prumo {fx['prumo']}")
    if fx.get('lastro'): P.append('lastro')
    if fx.get('fagulha'): P.append('fagulha')
    if fx.get('tempera'): P.append(f"têmpera {fx['tempera']}")
    if fx.get('afinada'): P.append(f'afinada +{O.VALOR_AFINADA}')
    if fx.get('recobro'): P.append('recobro')
    if fx.get('sinete'): P.append('sinete')
    if fx.get('poupa_ferro'): P.append('poupa-ferro')
    if fx.get('remendo'): P.append(f"remendo {fx['remendo']} por bloco")
    if fx.get('mao_de_medida'): P.append(f'mão de medida (o ajuste: metade dos blocos, +{O.MEDIDA_TESTE})')
    if fx.get('molde'): P.append('molde de mestre')
    if fx.get('degrau'): P.append('degrau emprestado')
    return ('os efeitos das suas ferramentas: ' + ', '.join(P)) if P else ''


def _diz_fx_obra(E, pid, of, c, fx):
    """(a revisão do Dia 310) os efeitos que valeram NESTA OBRA, cada um com o seu dono. O `fx` da obra junta o das ferramentas em uso com o prumo das habilidades, dos dons, da árvore e
    da classe (e a têmpera, o lastro e a fagulha que a árvore e as únicas ditas dão): dizer tudo como "os efeitos das suas ferramentas" punha na conta do martelo o prumo de uma
    Paciência, até de quem não tem ferramenta de efeito nenhuma. A ferramenta leva só o que é dela; o resto sai como da obra, com o nome de quem o deu"""
    so = efeitos_em_uso(E, pid, of); dela = dict(fx, **{k: so.get(k) for k in ('prumo', 'tempera', 'lastro', 'fagulha')}); ferr = _diz_fx(dela); P = []
    if (fx.get('prumo') or 0) != (so.get('prumo') or 0):
        fora = [nome for nome, tem in (('das habilidades', (c.get('hab') or {}).get('prumo')), ('dos dons', (c.get('dons') or {}).get('prumo')),
                                       ('da árvore', __import__('arvore').mod(E['gente'][pid], 'prumo', oficio=of)), ('da classe', c.get('unica_prumo'))) if tem]
        dono = ([f"{so['prumo']} das ferramentas"] if so.get('prumo') else []) + ([('o resto ' if so.get('prumo') else '') + ' e '.join(fora)] if fora else [])
        P.append(f"prumo {fx['prumo']}" + (f" ({'; '.join(dono)})" if dono else ''))
    if (fx.get('tempera') or 0) != (so.get('tempera') or 0): P.append(f"têmpera {fx['tempera']}")
    P += [nome for k, nome in (('lastro', 'lastro'), ('fagulha', 'fagulha')) if fx.get(k) and not so.get(k)]
    if c.get('sem_prumo'): P = [x for x in P if not x.startswith('prumo')] + ['prumo 0 (o Temperador está fora da própria oficina)']
    return ' · '.join(x for x in (ferr, 'nesta obra valeu: ' + ', '.join(P) if P else '') if x)


def _diz_faixa(x, ce, teto, prumo=0, it=None, perdidos=0, molde_cheio=False):
    """A FAIXA EM PALAVRAS (fase 1a), para o remate e a história da peça: "faltaram 2 para a Rara (80): no fio, 4 da faixa, 1 dos 20: 4 efeitos por escolher (o teto da Incomum)
    e 1 cheio". '' se a peça se perdeu ou foi salva pela ferramenta (sai sem efeito). perdidos: os cheios que a peça não guarda (a ferramenta sem efeito de número onde cair)."""
    k = x.get('k')
    if k is None or x['cat'] is None or x.get('salva'): return ''
    cima = O.cd_de_cima(k); nome_cima = FEM[k + 1] if k + 1 < len(FEM) else 'Mítica'
    conta_prumo = f" (com o prumo {prumo}, contam {max(0, x['falta'] - O.do_prumo(prumo))})" if prumo and x['falta'] > 0 else ''
    if k >= teto and x['falta'] <= 0: inicio = f"a {FEM[k]} é o teto desta obra e a soma passou da CD trancada ({nome_cima} {cima}): {ce['faixa']} da faixa"
    elif k >= teto: inicio = f"a {FEM[k]} é o teto desta obra (a régua para em {O.TETO_FAIXA}): faltaram {x['falta']} para a {nome_cima} ({cima}){conta_prumo}: {ce['faixa']} da faixa"
    else:
        cru = O.da_regua(x['falta'] - O.do_prumo(prumo))
        inicio = f"faltaram {x['falta']} para a {nome_cima} ({cima}){conta_prumo}: {O.FAIXA_NOME[cru]}, {ce['faixa']} da faixa" + (' (o lastro dá 1)' if ce['faixa'] > cru else '')
    if it is not None and not escolhe_agora(it): return inicio.rsplit(': ', 1)[0] + f" (a {'peça de por cima' if TVC.sem_efeito(it) else it['tipo']} não leva efeito)"      # (a equipe, acertos)
    partes = [f"{ce['vintes']} dos 20"] + ([f"{ce['fagulhas']} da fagulha"] if ce['fagulhas'] else []) + (['1 do quase'] if ce['quase'] else []) + (['1 do laço de núcleo'] if ce.get('laco') else []) + (['1 da obra-prima no teto'] if x.get('mais_efeito') else []) + (['1 a menos pelo dado que abriu em 1'] if ce.get('tirado') else [])
    cap = O.efeitos_max(x['cat']); n = ce['livres']; total = ce['n'] + x.get('mais_efeito', 0)
    if not n and not ce['molde']: fim = 'nenhum efeito'
    else:
        fim = (f"{tantos(n, 'efeito por escolher', 'efeitos por escolher')}" if n else '') + (f" (o teto da {FEM[x['cat']]}: {cap})" if ce['sobra'] else '')
        fica = ce['cheios'] - perdidos - (1 if molde_cheio else 0)          # os cheios por escolher que a peça guarda
        if fica > 0: fim += f", e {tantos(fica, 'cheio', 'cheios')} (o número da categoria de cima num efeito de número" + (', com a têmpera' if ce['cheios'] > ce['sobra'] else '') + ')'
        if ce['molde']: fim = (fim + ', e ' if n else '') + 'o efeito do molde, fora do teto' + (' (cheio)' if molde_cheio else '')
        if perdidos: fim += f"; a sobra de {tantos(perdidos, 'cheio', 'cheios')} se perde: não há efeito de número onde cair numa ferramenta {FEM[x['cat']]}"
    return f"{inicio}, {', '.join(partes)} = {total}: {fim}"


def passa_acima(E, o, peca, fc):
    """o teste de passar pode fazer a peça nascer uma categoria acima da obra? (variedade) da Épica para cima, só com o núcleo no fogo, como na Lei do Valor"""
    if G.vale(E) and o['cat'] >= 3 and not __import__('forja_alta').do_fogo(dict(peca, nucleo=o.get('nucleo') or peca.get('nucleo'), assenta=o.get('assenta') or peca.get('assenta'))): return False      # (variedade)
    return fc >= O.ACIMA_DO_FERRO and o['cat'] < O.FORJA_ATE


def _remata_forja(E, o, fecha=False):
    if o.get('oficio') in O.VALOR_OFICIOS: return _remata_valor(E, o, fecha)       # a forja e o couro: a Lei do Valor (o encanto segue com a categoria escolhida)
    oid = o['id']; pid = o['quem']; p = E['gente'][pid]; cat = o['cat']; peca = o['peca']; lid = o['lugar']; of = o['oficio']; nid = o.get('nucleo'); L = E['itens']['itens']
    if nid and nid not in L: sys.exit(f'o núcleo da obra {oid} não está mais no Livro de Itens: a obra não fecha (largue-a com `larga`)')
    c = __import__('forja_alta').conta_passar(E, pid, o); nuc = L[nid]['nome'] if nid else None; dia = E['relogio']['dia']; fam = _fam(peca)      # (variedade) a conta, com a receita própria do foco e do amuleto (a bancada inteira) e o jeito da matéria: a mesma da tela
    r = teste.rola(E, f"forjar {_peca(peca)}", 'Afinidade', c['contra'], mais=c['mais'], quem=pid, **_bonus_lei(p, c), **({'dom': c['oculto']} if c['oculto'] else {}))
    margem = r['total'] - r['contra']; fc = c.get('ferramenta_cat'); fc = -1 if fc is None else fc        # o poder da ferramenta que a pessoa tem (a categoria dela)
    por_pouco = O.POR_POUCO_RARA if fc >= 2 else O.POR_POUCO
    sai = cat if margem >= 0 else cat - 1 if (margem > -por_pouco or fc >= O.NADA_SE_PERDE) else None; ef = []; it = None
    acima = margem >= O.ACIMA_MARGEM and passa_acima(E, o, peca, fc)      # a ferramenta Lendária: a peça que passa muito nasce uma categoria acima
    if acima: sai = cat + 1
    _faixa_do_dom(r, c, margem)
    fim = 'acertou' if margem >= 0 else 'abaixo' if sai is not None else 'perdeu'
    if sai is not None:
        padrao = molde(peca['tipo'], cat, familia=peca.get('familia'), material=peca.get('material'), cobre=peca.get('cobre'), forma=peca.get('forma') if peca['tipo'] == 'foco' else None, talhe=peca.get('talhe'), oficio=(peca.get('forma') if peca.get('forma') in ('martelo', 'tenaz') else peca.get('oficio')) if peca['tipo'] == 'ferramenta' else None)['nome']       # o nome que a obra ganha quando não se dá nome: diz a categoria DA OBRA
        nome = None if max(0, sai) != cat and peca['nome'] == padrao else peca['nome']      # a peça sem nome próprio que sai uma categoria abaixo ganha o nome da categoria em que saiu ("arco Incomum", e não "arco Raro")
        forma = {'forma': fam} if peca['tipo'] == 'foco' else {'oficio': peca.get('oficio'), 'forma': peca.get('forma') or 'jogo'} if peca['tipo'] == 'ferramenta' else {} if peca['tipo'] in ('amuleto', 'gazua') else dict(familia=peca.get('familia'), material=peca.get('material'), cobre=peca.get('cobre'), **({'talhe': peca['talhe']} if peca.get('talhe') else {}))
        it = item(peca['tipo'], max(0, sai), nome, dono=pid, feito_por=pid, dia=dia, **forma)
        como = f"Dia {dia}: {p['nome']} forjou {_em(E, lid)}" + (f', com {nuc}' if nuc else '')
        if sai < 0: it['dur'][0] = max(1, int(it['dur'][1] * O.TOSCA)); como += '; a peça saiu tosca'
        elif sai < cat: como += f'; a obra era {FEM[cat]} e a peça saiu {FEM[sai]}'
        elif acima: como += f'; a obra era {FEM[cat]} e a ferramenta Lendária a fez nascer {FEM[sai]}'
        livres = O.efeitos_da_obra(margem, it['cat'], facil=fc >= O.OBRA_PRIMA_FACIL) if margem >= 0 else 0
        if livres: it['efeitos_livres'] = livres; como += f'; OBRA-PRIMA: passou por {margem}, {livres} efeito{"s" if livres > 1 else ""} por escolher'
        if nid and L[nid].get('de'): it['nucleo_de'] = L[nid]['de']
        G.avisa('obra.nasce', E, pid, o, it)      # (variedade)
        it['historia'].append(como); ef.append(['item', 'nasce', it])
        for grau, quer in sorted(O.FEITO_OBRA.items()):                     # o feito: uma obra nascida da categoria certa (ou melhor)
            if it['cat'] >= quer and p.get('marca', {}).get(f'feito_{of}', 0) < grau: ef.append(['pessoa', pid, f'marca.feito_{of}', 'poe', grau])
    ref_txt = ''
    if o.get('reforca'): it, ef, ref_txt = __import__('bancada').reforca_foco(E, o, it, ef); ref_txt = '; ' + ref_txt      # (a bancada inteira) o REFORÇO do foco
    nd_ef = __import__('forja_alta').destino(E, o, it) if nid else []; ef += nd_ef; nd_txt = __import__('forja_alta').destino_diz(E, o, it, nd_ef, nuc) if nid and G.vale(E) else ''      # (variedade) depois do reforço: o que não pegou não leva o núcleo posto a frio ou na mão
    if it is not None: rf = __import__('bancada').receita_feita(E, pid, peca['tipo'], peca.get('forma'), ja=ef); ef += rf; ref_txt += __import__('bancada').receita_diz(E, pid, rf)      # ... e a receita própria que cresceu
    ef.append(['obra', oid, 'fecha'])
    if talento.decidiu(r): ef += talento.mostra(E, pid)                    # o dom escondido fez a diferença: a pessoa vê que tem
    fr_n = ''
    if it is not None:                                                     # (a parte 2, fase 3) a obra é feito: a experiência pela categoria que saiu
        import nivel
        xp = nivel.feito(E, pid, [nivel.nivel_obra(it['cat'], primeira=nivel.primeira_obra(p, it['cat']))], of, 'a obra', ja=ef); ef += xp
        if p.get('jogador'): fr_n = nivel.frase(E, pid, xp)             # (a conferência do Dia 59) a frase da subida e do dom que acordou (o amuleto, o foco), antes do evento, como no encanto
        if nivel.primeira_obra(p, it['cat']): ef.append(['pessoa', pid, 'marca.primeiras', 'poe', sorted(set(((p.get('marca') or {}).get('primeiras') or []) + [it['cat']]))])
        fr_n = '\n'.join(t for t in (fr_n, __import__('nome_lamina').orgulho(E, pid, it, r, {}, ef)) if t)      # (a equipe, nome) O ORGULHO DA OBRA, no amuleto e no foco (um dado só)
    conta_txt = f"{teste.total_visto(r)} contra {r['contra']}"
    if fim == 'acertou': txt = f"{p['nome']} forja {_peca(peca)}: {conta_txt}" + (f"; a ferramenta Lendária a fez nascer {FEM[sai]}" if acima else '') + (f"; OBRA-PRIMA: {it['efeitos_livres']} efeito{'s' if it['efeitos_livres'] > 1 else ''} por escolher" if it and it.get('efeitos_livres') else '')
    elif fim == 'abaixo': txt = f"{p['nome']} erra por pouco ({conta_txt}): {peca['nome']} sai " + (f'{FEM[sai]}, uma categoria abaixo' if sai >= 0 else 'Comum e tosca') + (f'; {nuc} se gasta nela' if nuc and not G.vale(E) else '')      # (variedade) nd_txt vem depois, em todo fim
    else: txt = f"a obra de {_peca(peca)} se perde ({conta_txt}): some a matéria ({_lista(o['materia'])})" + (f' e some {nuc}' if nid and not G.vale(E) else '')      # (variedade)
    txt += ref_txt + nd_txt      # (variedade)
    estado.aplica(E, evento_de(of), ef, onde=lid, quem=[pid], texto=txt)
    iid = f"i{E['itens']['seq']:04d}" if it else None
    escolhas = _escolhe_ao_nascer(E, pid, iid, o) if iid and p.get('jogador') and sorteio_vale(E) else ''      # (o Dia 323) o foco e o amuleto também sorteiam      # (variedade)
    gr = sobe(E, pid, of); gr_fim = bool(fr_n) and gr.startswith('. ')      # (o conserto F) o grau firma DEPOIS do evento da obra: com a frase da obra, a do grau (a conta de agora) vem por último
    out = _cola(teste.diz(E, r) + f"\n  (o +{c['mais']}: maestria {c['maestria']}, {'runas' if of == 'encanto' else 'oficina'} {c['oficina']}, preparo {c['preparo']}{_diz_resto(c, ', ')})\n" + txt + (f'. Entrou no Livro de Itens: {iid}' if iid else '') + (f'. {escolhas}' if escolhas else ''), _diz_dom(E, pid, r), '' if gr_fim else gr) + (f"\n{fr_n}" if fr_n else '') + (f"\n{gr[2:]}" if gr_fim else '')      # (o conserto H) o dom pelo _cola
    return dict(obra=oid, fim=fim, item=iid, rolagem=r, texto=out)


def _faixa_do_dom(r, c, margem):
    """o teste da bancada tem três faixas (acerta, sai uma abaixo, perde tudo): o dom escondido FEZ a diferença se mudou a faixa (r['fez'], que o teste.diz e o talento.decidiu leem)"""
    if not c.get('oculto'): return
    faixa = lambda m: 0 if m >= 0 else 1 if m > -O.POR_POUCO else 2
    sem = margem - c['oculto']
    r['fez'] = (True if margem >= 0 else 'faixa') if faixa(sem) != faixa(margem) else False


def _diz_poder(fc):
    """o poder das ferramentas pela maior categoria delas, em palavras (a Lei do Valor)"""
    P = []
    if fc >= 2: P.append(f'a matéria só se perde {O.VALOR_SEGURA} abaixo da CD do Comum (a peça sai Comum, tosca)' if fc < O.NADA_SE_PERDE else 'a matéria nunca se perde, nem nos três 1 (a peça sai, no pior, Comum e tosca)')
    if fc >= O.OBRA_PRIMA_FACIL: P.append(f'o QUASE: +1 efeito quando faltam {O.QUASE_JANELA} ou menos para a CD de cima, abaixo do teto da obra (com ou sem dado especial)')
    if fc >= O.ACIMA_DO_FERRO: P.append('ACIMA DO FERRO: na obra com núcleo, o teto sobe uma categoria')
    return (' · poder: ' + '; '.join(P)) if P else ''


def _diz_dom(E, pid, r):
    """a frase do dom escondido que fez a diferença (ou ''). (o conserto H) Começa com '. ' e entra pelo _cola: depois da linha da obra que não fecha com ponto (a forja, o couro,
    o amuleto, o foco, a leva), o ponto vem antes dela; depois da que já fecha (a gravação, o ajuste), não se repete. Antes começava com espaço: 'i0003 Foi o dom'"""
    return f". Foi o dom que fez a diferença: há alguma coisa nas mãos de {E['gente'][pid]['nome']}." if talento.decidiu(r) else ''


def _cola(txt, *gr):
    """(a junção ao jogo) o grau que vai na mesma linha da obra (sem a frase da experiência: o teto do dia já cheio): o '. ' do começo dele não se repete depois de uma frase que
    já fecha com ponto (a gravação, o dom que decidiu); antes saía '(97 contra 46).. MAESTRIA'. (o conserto H) As partes colam na ordem, cada uma por esta regra (a frase do dom,
    que começa com '. ', e depois o grau)"""
    for g in gr: txt += g[1:] if g.startswith('. ') and txt.endswith('.') else g
    return txt


def _fogo_leva(o): return bool(o.get('nucleo')) and (o.get('assenta') or 'no-fogo') == 'no-fogo'      # (variedade) largada com os dados caídos, a obra só leva o núcleo que foi ao fogo


def _diz_larga_rubra(o):
    """(a mesa diz ANTES) o que custa largar a obra cujos dados já caíram: a linha que vai com a obra que pára (`remata`) e com a que se retoma (`continua`); a oficina (`ver`) o diz curto"""
    if o['tipo'] in ('leva', 'gravar'): return f"LARGAR AGORA (`python3 oficio.py larga {o['id']}`) é o mesmo que fechar assim: o dado já caiu, e a falha acontece inteira."
    return (f"LARGAR AGORA (`python3 oficio.py larga {o['id']}`) não devolve nada: os dados já caíram, a obra aconteceu, e " + ('a matéria e o núcleo se perdem' if _fogo_leva(o) else 'a matéria se perde') + ' com ela.')      # (variedade)


def larga(E, pid, oid):
    """abandona a obra. ANTES dos dados: a matéria que já foi ao fogo se perde (com zero blocos, volta à carga), e o núcleo fica com o dono. DEPOIS dos dados (a revisão do Dia 310: a
    PEÇA RUBRA, que pára com os quatro dados à vista): a obra já aconteceu, e largar leva a matéria E O NÚCLEO, como o teste que se perde; senão quem tem a única via os dados, largava a
    obra ruim e guardava o núcleo para rolar outra vez. A leva e a gravação só guardam o dado que FALHOU: largá-las é aceitar a falha, e elas fecham como o dado mandou (o `fecha`)."""
    p = _vivo(E, pid); o = _obra(E, pid, oid); caiu = bool(o.get('dados'))
    if caiu and o['tipo'] in ('leva', 'gravar'):
        try: F = remata(E, o['id'], fecha=True)
        except SystemExit: F = None                          # a peça mudou de mão, ou o núcleo saiu do Livro: a obra não fecha mais; fica o largar de baixo (sem devolver nada)
        if F: F['texto'] = f"{p['nome']} larga a obra com o dado já caído: ela fecha como ele mandou.\n" + F['texto']; return F
    ef = [['obra', o['id'], 'fecha']]; leva_materia = o['tipo'] in ('forjar', 'leva', 'gravar', 'pedra') or o['tipo'] == 'outro' and bool(o.get('materia')); volta = leva_materia and o['blocos'] == 0 and not caiu      # (variedade)
    nid = o.get('nucleo') if caiu and _fogo_leva(o) else None; nuc = E['itens']['itens'].get(nid) if nid else None      # (variedade)
    if volta: ef += [['pessoa', pid, 'carga.' + k, 'soma', n] for k, n in o['materia'].items()]
    if nuc: ef.append(['item', nid, 'some'])
    txt = f"{p['nome']} larga a obra: {_nome_obra(E, o)}" + ('' if not leva_materia or G.vale(E) and not o.get('materia') else f" (a matéria volta: {_lista(o['materia'])})" if volta else f" (a matéria se perde: {_lista(o['materia'])})")
    if caiu: txt += f"; os dados já tinham caído: a obra aconteceu" + (f", e o núcleo se perde com ela ({nuc['nome']})" if nuc else ', e nada volta')
    if o.get('comeu'): txt += f"; o que o jeito cobrou ao abrir não volta: {o['comeu']}"      # (variedade)
    if o.get('un'): import unica_oficio; ef += unica_oficio.larga(E, o)      # (a etapa 310, a parte 10) a única de uma de cada vez se solta
    volta_nuc = o.get('nucleo') if G.vale(E) and not nuc and (E['itens']['itens'].get(o.get('nucleo')) or {}).get('dono') == pid else None
    estado.aplica(E, evento_de(o.get('oficio', 'forja'), o['tipo']), ef, onde=p['lugar'], quem=[pid], texto=txt)
    if volta_nuc:
        import nucleos
        it = E['itens']['itens'][volta_nuc]; txt += f"; o núcleo {it['nome']} volta à mochila" + ('' if nucleos.cat_de(E, volta_nuc) < it['cat'] or it['cat'] < 3 else f", e cala daqui a {tantos(nucleos.faltam_cala(E, volta_nuc), 'dia', 'dias')}")
    return dict(obra=o['id'], fim='largada', item=None, rolagem=None, texto=txt + '.' + ''.join('\n' + x for x in G.junta('obra.largada', E, pid, dict(o, volta=volta))))      # (variedade)


# ---------- consertar ----------
def falta_solta(E, it):      # (variedade)
    """(variedade) os pontos que um remendo fora do `consertar` (o feitiço, a única, o fio que volta) pode devolver a esta peça: não leva matéria de nome, e por isso, na peça que é dela, para nos três quartos"""
    d = it['dur']
    if not G.vale(E) or it.get('materia_de') not in __import__('materiais').MAT: return max(0, d[1] - d[0])      # (variedade)
    return max(0, __import__('forja_alta').tres_quartos(it) - d[0])      # (variedade)


def solta_diz(E, pid, it, curto=False):      # (variedade)
    """(variedade) por que o remendo solto não passa dali, ou '' na peça que não é de matéria de nome"""
    if not G.vale(E) or it.get('materia_de') not in __import__('materiais').MAT: return ''      # (variedade)
    nm = estado.nome_bem(__import__('materiais').chave(it['materia_de']), E['gente'][pid]).partition(' (')[0]; lim = __import__('forja_alta').tres_quartos(it)      # (variedade)
    return f"o último quarto pede 1 de {nm}, em `oficio.py consertar`" if curto else f"{it['nome']} já está em {it['dur'][0]} de {it['dur'][1]}: fora da oficina ela só volta até {lim}, e o último quarto pede 1 de {nm} (`oficio.py consertar {it['id']}`)"      # (variedade)


def recusa_solta(E, pid, it, q):      # (variedade)
    """(variedade) recusa_conserto, para o remendo que não leva a matéria de nome"""
    return recusa_conserto(E, pid, it, q) or (solta_diz(E, pid, it) if falta_solta(E, it) <= 0 < it['dur'][1] - it['dur'][0] else None)      # (variedade)


def recusa_conserto(E, pid, it, q, pago=False):      # (variedade)
    """(variedade) o porquê de esta peça não ir ao conserto de pid (o ponto obra.recusa, com o['tipo'] = 'conserto'), ou None. Pergunta-se antes de gastar"""
    return G.primeiro('obra.recusa', E, pid, dict(tipo='conserto', quem=pid, lugar=E['gente'][pid]['lugar'], oficio=oficio_de(it), item=it['id'], iid=it['id'], cat=it['cat'], pontos=q, pago=bool(pago), blocos=0, materia={}, nucleo=None))      # (variedade)


def peso_preco(it): return min(M.peso_do_item(it), it.get('vale_peso') or 99)      # (variedade) o tamanho que a praça paga nesta peça (a que voltou ao fogo maior vale pela que foi): o conserto cobra por ele, como a venda


def conta_conserto(E, pid, it, pontos=None, pago=False):      # (variedade)
    """a conta do conserto de uma peça, a mesma que o comando cobra e que a oficina e a ficha dizem antes: o que falta, até onde ela volta (`ate`; a de matéria de nome, sem 1 dela, só até três quartos),
    os pontos deste conserto (`q`), se ele passa dos três quartos e gasta 1 da matéria dela (`entra`, `bem`), o `aviso` de antes, e o porquê de não se fazer (`nao`)"""
    fa = __import__('forja_alta'); tem, cheia = it['dur']; ate = fa.teto_conserto(E, it['id']); marco = G.vale(E); MT = __import__('materiais') if marco else None
    bem = MT.chave(it['materia_de']) if marco and it.get('materia_de') in MT.MAT else None; nm = estado.nome_bem(bem, E['gente'][pid]).partition(' (')[0] if bem else ''; lim = fa.tres_quartos(it)
    gasto = max(0, ate - tem); q = gasto if pontos is None else min(int(pontos), gasto); segue = bem and fa.segue_conserto(E, it)
    entra = bool(bem and tem + q > lim and not segue); nao = aviso = None
    if ate <= 0: nao = f"{it['nome']} se partiu para sempre: não se conserta"
    elif gasto <= 0 and tem < cheia: nao = f"sem 1 de {nm} ela não sobe mais que isto"
    elif gasto <= 0: nao = f"{it['nome']} não precisa de conserto"
    elif pago and marco and (x := banca(E, E['gente'][pid]['lugar'], oficio_de(it))) is not None and it['cat'] > x + O.OFICINA_CONSERTA: nao = 'esta oficina não conserta'
    elif marco and (x := recusa_conserto(E, pid, it, q, pago)): nao = str(x).replace(' Nada mudou.', '').rstrip('.')
    if bem and not nao:
        so = f"`oficio.py consertar {it['id']}{' pago' if pago else ''} pontos={lim - tem}` para aí, sem gastar" if tem < lim else ''
        if entra: aviso = (f"passar de {lim} gasta também 1 de {nm}, uma vez ({so})" if so else f"gasta também 1 de {nm}, uma vez")
        elif segue: aviso = f"a unidade de {nm} deste conserto já entrou"
        elif ate < cheia: aviso = f"sem 1 de {nm}, só até {ate}"
    tarda = fa.tarda(E, it['id'])
    if tarda and not nao: aviso = (aviso + '; ' if aviso else '') + 'consertada, ela deixa de esperar o dia que lhe falta'
    return dict(ate=ate, lim=lim, gasto=gasto, q=q, bem=bem, nome=nm, entra=entra, nao=nao, aviso=aviso, tarda=tarda)


def consertar(E, pid, iid, pontos=None, pago=False, junto=None):
    """devolve durabilidade a uma peça da pessoa: ela mesma na bancada (blocos pesados e um pouco de matéria), ou paga à oficina do lugar (2% do preço por ponto)"""
    p = _vivo(E, pid); lid = p['lugar']; l = E['lugares'][lid]; it = E['itens']['itens'].get(iid) or sys.exit(f'não há o item "{iid}" no Livro de Itens')
    if it['tipo'] not in FORJA: sys.exit(f"{it['nome']} não é peça que se conserte")
    if it.get('dono') != pid: sys.exit(f"{it['nome']} não é de {p['nome']}")
    of = oficio_de(it); v = banca(E, lid, of) if pago else banca_dele(E, pid, lid, of); nb = nomes_banca(of)      # (variedade) banca_dele: a carroça não é oficina de aluguel
    if v is None: sys.exit(_sem_banca(E, lid, of) + ': não se conserta aqui')
    gasto = it['dur'][1] - it['dur'][0]
    if gasto <= 0: sys.exit(f"{it['nome']} não precisa de conserto ({it['dur'][0]}/{it['dur'][1]})")
    K_ = conta_conserto(E, pid, it, pontos, pago); teto_ = K_['ate']; fa_txt = ''      # (variedade) a peça de nome pede a matéria dela para voltar inteira
    if K_['gasto'] < gasto:      # (variedade)
        fa_txt = f" Sem 1 de {K_['nome']}, ela só volta até {teto_}." if teto_ else ' Ela se partiu para sempre.'
        gasto = K_['gasto']
        if gasto <= 0: sys.exit(f"{it['nome']} não sobe mais que isto ({it['dur'][0]}/{it['dur'][1]}).{fa_txt}")
    q = gasto if pontos is None else min(int(pontos), gasto)
    if q < 1: sys.exit('diga quantos pontos consertar (1 ou mais)')
    entra_ = [['pessoa', pid, 'carga.' + K_['bem'], 'soma', -1]] if K_['entra'] else []; entrou_ = f" Passou dos três quartos ({K_['lim']}): entrou nela 1 de {K_['nome']}." if entra_ else ''; tarda_ = ' Ela deixou de esperar: o dia que lhe faltava não vem mais.' if K_['tarda'] else ''      # (variedade) passou dos três quartos: 1 da matéria dela sai, e se diz
    segue_ = lambda ate: [__import__('forja_alta').poe(f'peca/{iid}.conserto', ate)] if K_['bem'] and ate > K_['lim'] else []      # (variedade) parou depois dos três quartos: enquanto ela não se gastar, é o mesmo conserto, e não paga outra unidade
    cat = it['cat']; sobra = f" Pediu {pontos}; a peça só tinha {tantos(gasto, 'ponto gasto', 'pontos gastos')}." if pontos is not None and int(pontos) > gasto else ''
    if nao := recusa_conserto(E, pid, it, q, pago): sys.exit(nao)      # (variedade)
    if pago:
        if cat > v + O.OFICINA_CONSERTA: sys.exit(f"a {nb[v]} {estado.de(E, lid)} só conserta até o {T.CATS[min(v + O.OFICINA_CONSERTA, len(T.CATS) - 1)]}; {it['nome']} é {T.CATS[cat]}")
        custo = O.conserto_pago(cat, q, peso_preco(it))      # (variedade) peso_preco
        if p['moedas'] < custo: sys.exit(f"consertar {tantos(q, 'ponto')} de {_peca(it)} custa {custo} de prata; {p['nome']} tem {p['moedas']}")
        estado.aplica(E, 'consertar', [['pessoa', pid, 'moedas', 'soma', -custo], ['estoque', lid, 'prata', 'soma', custo], ['item', iid, 'dur', 'soma', q]] + entra_ + segue_(it['dur'][0] + q), onde=lid, quem=[pid],      # (variedade) entra_, segue_
                      texto=f"{p['nome']} paga {custo} de prata à {nb[v]} pelo conserto de {it['nome']} ({tantos(q, 'ponto')})" + (f"; entra nela 1 de {K_['nome']}" if entra_ else ''))      # (variedade) a matéria
        n, pq = ato.passa(E, pid, math.ceil(q / O.PAGO_BLOCO), 'consertar', esforco='nada', texto=f"{p['nome']} espera o conserto", para=False)
        G.avisa('conserto', E, pid, iid, q)      # (variedade)
        it = E['itens']['itens'].get(iid) or it      # (variedade) .get
        return dict(pontos=q, custo=custo, feitos=n, parou=pq, texto=f"A {nb[v]} conserta {it['nome']}: {tantos(q, 'ponto')} por {custo} de prata, em {tantos(n, 'bloco')}. Durabilidade {it['dur'][0]}/{it['dur'][1]}.{sobra}" + fa_txt + entrou_ + tarda_)      # (variedade) fa_txt, entrou_
    pede_mao = 8 if cat == 6 and G.vale(E) else O.MAO_DA_OBRA[cat] if cat < len(O.MAO_DA_OBRA) else None      # (variedade)
    if pede_mao is None or mao(p, of) < pede_mao:
        sys.exit(f"consertar uma peça {FEM[cat]} pede mão de {T.MAESTRIAS[pede_mao] if pede_mao is not None else 'quem ainda não existe'} em {of}; a de {p['nome']} é de {T.MAESTRIAS[mao(p, of)]}. Pago à oficina: {O.conserto_pago(cat, q, peso_preco(it))} de prata.")      # (variedade) peso_preco
    chave = _materia_conserto(it) or sys.exit(f"{it['nome']} não é peça que a bancada saiba consertar"); unidades = math.ceil(q / O.CONSERTO_MATERIA)
    if p.get('carga', {}).get(chave, 0) < unidades: sys.exit(f"consertar {tantos(q, 'ponto')} de {it['nome']} gasta {unidades} de {_mat(chave)}; {p['nome']} carrega {p.get('carga', {}).get(chave, 0)}")
    pb = conserto_bloco(E, pid, of)                         # (fase 1a) o REMENDO de uma ferramenta em uso: 8 por bloco, não 5
    import dons; tb = 0.5 if dons.raro(p) == 'mao_ourives' else 1      # (a parte 2, fase 3) o fardo da Mão de Ourives: o conserto conta metade dos blocos para a maestria
    antes0 = it['dur'][0]      # (variedade)
    def mais(i):
        antes = i * pb; agora = min(pb, q - antes); un = math.ceil((antes + agora) / O.CONSERTO_MATERIA) - math.ceil(antes / O.CONSERTO_MATERIA)
        ja_ = antes0 + antes; md_ = (entra_ if ja_ + agora > K_['lim'] and (i == 0 or ja_ <= K_['lim']) else []) + segue_(ja_ + agora)      # (variedade) a matéria sai no bloco que passa dos três quartos
        return md_ + [['item', iid, 'dur', 'soma', agora], ['pessoa', pid, 'treino.' + of, 'soma', tb]] + ([['pessoa', pid, 'carga.' + chave, 'soma', -un]] if un else [])
    import unica_oficio; por_junto, diz_junto = unica_oficio.junto(E, pid, junto, (iid,)) if junto else (None, None)      # (a etapa 310, a parte 10) Dois Ferros no Fogo: as outras peças no mesmo bloco
    antes = it['dur'][0]; tinha = p.get('carga', {}).get(chave, 0)
    n, pq = ato.passa(E, pid, math.ceil(q / pb), 'consertar', esforco='pesado', mais=(lambda i: mais(i) + por_junto(i)) if por_junto else mais, texto=f"{p['nome']} conserta {it['nome']}", uso=('bancada', of))
    it = E['itens']['itens'].get(iid) or it; p = E['gente'][pid]; feito = it['dur'][0] - antes      # (variedade) .get
    if p['estado'] != 'vivo' and G.vale(E): return dict(pontos=feito, custo=0, feitos=n, parou=pq, texto=f"{p['nome']} morre na bancada, com {it['nome']} por consertar ({it['dur'][0]}/{it['dur'][1]}). PAROU: {pq}")      # (variedade)
    if feito > 0: G.avisa('conserto', E, pid, iid, feito); it = E['itens']['itens'][iid]; p = E['gente'][pid]      # (variedade)
    fim_ = sobra + fa_txt + (entrou_ if it['dur'][0] > K_['lim'] else '') + (tarda_ if feito > 0 else ''); ponto_ = '.' if pq and fim_ and G.vale(E) and not str(pq).endswith('.') else ''      # (variedade) fa_txt, entrou_, tarda_; o ponto entre a parada e o que vem depois
    return dict(pontos=feito, custo=0, feitos=n, parou=pq, texto=f"{p['nome']} conserta {it['nome']}: {tantos(feito, 'ponto')} em {tantos(n, 'bloco')}, com {tinha - p.get('carga', {}).get(chave, 0)} de {_mat(chave)}" + (f" (o remendo: {pb} por bloco)" if pb != O.CONSERTO_BLOCO else '') + f". Durabilidade {it['dur'][0]}/{it['dur'][1]}"
                + (diz_junto() if diz_junto else '') + sobe(E, pid, of) + (f'. PAROU: {pq}' if pq else '.') + ponto_ + fim_)      # (variedade) ponto_, fim_


def conserto_bloco(E, pid, oficio='forja'):
    """os pontos que um bloco de conserto na bancada devolve: 5; com o REMENDO de uma ferramenta em uso do ofício da peça (fase 1a), 8 (vale a melhor fonte)"""
    import habilidade, dons, tabelas_dons as TD
    fogo = TD.CONSERTO_FOGO if oficio == 'forja' and dons.tem_vicio(E['gente'][pid], 'olho_fogo') else 0      # (fase 3) o olho do fogo (o vício da forja): +2 por bloco, por cima da melhor fonte
    import unica_oficio
    return unica_oficio.conserto(E, pid, oficio, max(O.CONSERTO_BLOCO, efeitos_em_uso(E, pid, oficio).get('remendo') or 0, habilidade.reparo(E, pid))) + fogo      # (fase 2) a Mão de Reparo: vale a melhor fonte


def ajuste_blocos(E, pid, cat, oficio='forja'):
    """os blocos do ajuste sob medida: um por degrau da categoria; com a MÃO DE MEDIDA de uma ferramenta em uso (fase 1a), a metade, para cima"""
    import habilidade
    b = O.ajuste_blocos(cat); b = math.ceil(b / 2) if efeitos_em_uso(E, pid, oficio).get('mao_de_medida') else b
    return max(1, b - habilidade.ajuste(E, pid)[0])          # (fase 2) o Ajuste Fino: menos blocos (no mínimo 1)


# ---------- ajustar (sob medida) ----------
def _ajuste_solto(E, o):
    """por que o ajuste não pode seguir (ou None): a peça saiu do Livro ou mudou de mão, ou o dono dela foi embora"""
    it = E['itens']['itens'].get(o['item']); a = E['gente'].get(o['para'])
    if not it: return 'a peça não está mais no Livro de Itens'
    if it.get('dono') not in (o['quem'], o['para']): return f"{it['nome']} mudou de mão"
    if not a or a['estado'] != 'vivo' or a['lugar'] != o['lugar']: return 'quem ia receber a peça não está mais aqui'
    return None


def _medida_perde(E, pid, it, alvo):      # (variedade)
    """o que a peça perde se este ajuste pegar: (a medida de outra pessoa, o corpo para que foi feita), em frase, ou ''"""
    a = E['gente'][alvo]; sm = it.get('sob_medida'); L = []
    if isinstance(sm, dict) and sm.get('id') != alvo: L.append(f"o sob medida de {sm.get('dono') or 'outra pessoa'} (grau {sm.get('grau')})")
    corpo = estado.corpo_de(a); era = it.get('talhe') or 'gente'
    if it['tipo'] == 'armadura' and era != corpo: L.append(f"o talhe {'de gente' if era == 'gente' else era}, e deixa de servir em quem tem esse corpo")
    return ', e '.join(L)


def ajustar(E, pid, iid, para=None, blocos=None, troca=None):
    """sob medida: abre o ajuste de uma peça para alguém que está aqui (sem `para`: para quem ajusta) e trabalha nele; no fim, um teste"""
    p = _vivo(E, pid); lid = p['lugar']; alvo = para or pid; a = _vivo(E, alvo); it = E['itens']['itens'].get(iid) or sys.exit(f'não há o item "{iid}" no Livro de Itens')
    if it['tipo'] not in PECAS: sys.exit(f"{it['nome']} não é peça que se ajuste")
    if banca_dele(E, pid, lid) is None: sys.exit(f"{E['lugares'][lid]['nome']} não tem oficina: não se ajusta aqui")      # (variedade) banca_dele
    if a['lugar'] != lid: sys.exit(f"{a['nome']} não está aqui: o ajuste pede o corpo de quem vai usar a peça")
    if it.get('dono') not in (pid, alvo): sys.exit(f"{it['nome']} não é de {p['nome']}" + (f" nem de {a['nome']}" if alvo != pid else ''))
    of = oficio_de(it)
    if O.ajuste_grau(mao(p, of)) < T.SOB_MEDIDA_GRAUS[0]: sys.exit(f"ajustar pede pelo menos mão de {T.MAESTRIAS[2]} em {of}; a de {p['nome']} é de {T.MAESTRIAS[mao(p, of)]}")
    if x_ := __import__('forja_alta').ocupada_nao(E, iid): sys.exit(x_)      # (variedade)
    if any(o['tipo'] == 'ajustar' and o['item'] == iid for o in E['itens'].get('obras', {}).values()): sys.exit(f"{it['nome']} já está num ajuste aberto")
    if G.vale(E):      # (variedade) o que se perde se diz antes, e só se perde com a palavra dita
        perde = _medida_perde(E, pid, it, alvo); sm = it.get('sob_medida'); meu = O.ajuste_grau(mao(p, of))
        if isinstance(sm, dict) and sm.get('id') == alvo and (sm.get('grau') or 0) > meu and not perde: sys.exit(f"{it['nome']} já está sob medida para {a['nome']}, grau {sm.get('grau')}: a mão de {p['nome']} a deixaria pior (grau {meu}). Nada mudou.")
        if perde and troca != 'medida': sys.exit(f"se o ajuste para {a['nome']} pegar, {it['nome']} perde para sempre {perde}. Se é isso, diga troca=medida: `oficio.py ajustar {iid} para={alvo} troca=medida`. Nada mudou.")
        if troca and not perde: sys.exit(f"troca=: neste ajuste não há o que trocar, nada nela se perde. Tire o troca=. Nada mudou.")
    reg = dict(quem=pid, lugar=lid, tipo='ajustar', oficio=of, item=iid, para=alvo, cat=it['cat'], blocos=0, pede=ajuste_blocos(E, pid, it['cat'], of))
    if nao := G.primeiro('obra.recusa', E, pid, reg): sys.exit(nao)      # (variedade)
    estado.aplica(E, 'ajustar', [['obra', 'abre', reg]], onde=lid, quem=[pid, alvo] if alvo != pid else [pid], texto=f"{p['nome']} abre o ajuste de {it['nome']} para {a['nome']}")
    oid = f"o{E['itens']['oseq']:04d}"
    R = continua(E, pid, oid, blocos); R['texto'] = f"Ajuste {oid} aberto: {_peca(it)} para {a['nome']}.\n" + R['texto']
    return R


def _remata_ajuste(E, o):
    oid = o['id']; pid = o['quem']; p = E['gente'][pid]; lid = o['lugar']; of = o['oficio']
    solto = _ajuste_solto(E, o)
    if solto:
        estado.aplica(E, 'ajustar', [['obra', oid, 'fecha']], onde=lid, quem=[pid], texto=f"o ajuste {oid} se desfaz: {solto}")
        return dict(obra=oid, fim='desfeito', item=o['item'], rolagem=None, texto=f"O ajuste {oid} se desfaz: {solto}.")
    it = E['itens']['itens'][o['item']]; a = E['gente'][o['para']]; cat = it['cat']; grau = O.ajuste_grau(mao(p, of)); c = conta(E, pid, cat, of, lid, contra=O.ajuste_contra(cat))
    medida = O.MEDIDA_TESTE if efeitos_em_uso(E, pid, of).get('mao_de_medida') else 0       # (fase 1a) a MÃO DE MEDIDA: +2 no teste do ajuste
    import habilidade
    medida += habilidade.ajuste(E, pid)[1]                   # (fase 2) o Ajuste Fino soma no teste
    if medida: c['mais'] += medida; c['soma'] += medida; c['medida'] = medida
    at = E['gente'][pid]['atributos']; qual = min(O.atributos_da_parte('tecnica', of), key=lambda x: at[x])      # (o Dia 310) o ajuste é a técnica do ofício: a média dos dois atributos dela, e treina o menor
    r = teste.rola(E, f"ajustar {it['nome']} para {a['nome']}", qual, c['contra'], mais=c['mais'], quem=pid, rotulo=f"ajuste ({_diz_bonus(c)}, a mão e a bancada)", **_bonus_lei(E['gente'][pid], c), **({'dom': c['oculto']} if c['oculto'] else {}))
    margem = r['total'] - r['contra']; ef = [['obra', oid, 'fecha']]; _faixa_do_dom(r, c, margem); conta_txt = f"{teste.total_visto(r)} contra {r['contra']}"
    if talento.decidiu(r): ef += talento.mostra(E, pid)
    if margem >= 0 and grau >= T.SOB_MEDIDA_GRAUS[0]:
        fim = 'acertou'; txt = f"{p['nome']} ajusta {it['nome']} para {a['nome']}, grau {grau} ({conta_txt})"
        ef += [['item', o['item'], 'sob_medida', 'poe', dict(dono=a['nome'], grau=grau, id=o['para'])], ['item', o['item'], 'historia', 'junta', f"Dia {E['relogio']['dia']}: {p['nome']} ajustou para {a['nome']} (grau {grau})"]]
        corpo = estado.corpo_de(a)                          # O AJUSTE RECORTA A PEÇA (etapa 4b): a armadura passa a servir no corpo de quem a pede (tirada de uso antes, se preciso)
        if it['tipo'] == 'armadura' and (it.get('talhe') or 'gente') != corpo:
            if it.get('uso'): ef.append(['item', o['item'], 'uso', 'poe', None])
            ef.append(['item', o['item'], 'talhe', 'poe', None if corpo == 'gente' else corpo]); txt += f" (recortada para o corpo {'miúdo' if corpo == 'miúdo' else 'de gente'})"
    elif margem > -O.POR_POUCO: fim = 'falhou'; txt = f"o ajuste de {it['nome']} não assenta ({conta_txt}): fica como estava"
    else:
        fim = 'estragou'; txt = f"o ajuste de {it['nome']} sai errado ({conta_txt}): a peça perde {O.AJUSTE_ESTRAGO} de durabilidade"
        ef.append(['item', o['item'], 'dur', 'soma', -O.AJUSTE_ESTRAGO])
    estado.aplica(E, 'ajustar', ef, onde=lid, quem=[pid], texto=txt)
    return dict(obra=oid, fim=fim, item=o['item'], rolagem=r, texto=_cola(teste.diz(E, r) + f"\n  (o {_sinal(c['mais'] + c['afinidade'])}: {_diz_bonus(c)} {c['afinidade']}, maestria {c['maestria']}, oficina {c['oficina']}, preparo {c['preparo']}{_diz_resto(c, ', ')})\n" + txt + '.', _diz_dom(E, pid, r)))      # (o conserto H) o dom pelo _cola


# ---------- o jornal: a bancada a serviço da oficina do lugar ----------
def _leu_no_jornal(E, pid, oficio):
    """(o jogador, Dia 464: "3a"; REGRAS 29.14) consertar a peça dos outros na bancada treina o LER A PEÇA: a dureza de conserto (1), uma marca por dia; a dureza 1 para de ensinar no Adepto"""
    import habilidade
    if oficio != 'forja' or 'ler_peca' not in (E['gente'][pid].get('habilidades') or {}): return ''
    ef = habilidade.marca_uso(E, pid, 'ler_peca', None, False, 'leu a peça dos outros no conserto', dureza=habilidade.H.DUREZA_OBRA_SEM_RISCO)
    if not ef: return ''
    estado.aplica(E, 'habilidade', ef, onde=E['gente'][pid]['lugar'], quem=[pid], texto=f"{E['gente'][pid]['nome']}: o Ler a Peça treina no conserto da peça dos outros")
    L = habilidade.sobe_mesa(E, pid); return '. O Ler a Peça: +1 marca' + (f". {'; '.join(L)}" if L else '')


def jornal(E, pid, blocos, oficio='forja', junto=None):
    """N blocos de bancada no serviço miúdo da oficina (a ferramenta do povo): o lugar paga o salário do grau de ofício da pessoa, e os blocos contam como bancada.
    A paga segue a JORNADA (tabelas_mundo: 2 blocos pagos por dia, junto com o `ato.py trabalhar`); passado isso, ou sem prata na oficina, o bloco é só bancada."""
    p = _vivo(E, pid); lid = p['lugar']
    if oficio not in O.BANCA: sys.exit(f'o jornal é de {", ".join(O.BANCA)} (veio "{oficio}")')
    if banca(E, lid, oficio) is None: sys.exit(_sem_banca(E, lid, oficio) + ': não há onde servir')
    grau = O.jornal_grau(mao(p, oficio), p.get('grau_oficio', 'diarista')); paga = M.SALARIO[grau]; tinha = p['moedas']
    import dons; tb = 0.5 if dons.raro(p) == 'mao_ourives' else 1      # (a parte 2, fase 3) o fardo da Mão de Ourives: o jornal conta metade dos blocos para a maestria
    import porta; tr = porta.jornal(E, pid, lid, paga, int(blocos)); blocos = tr['blocos'] if tr else blocos      # (a equipe, porta) sem prata no caixa: a paga é cama e comida, ou a recusa ANTES do bloco
    def mais(i):
        ef = [['pessoa', pid, 'treino.' + oficio, 'soma', tb]]
        if tr: return ef + porta.jornal_ef(E, pid, lid, tr)
        if ato.jornada(E, pid) < M.JORNADA and E['lugares'][lid]['estoque'].get('prata', 0) >= paga: ef += ato.paga_bloco(E, pid, lid, paga)      # depois da jornada, e sem prata, a oficina não paga
        return ef
    if junto: import unica_oficio; por_junto, diz_junto = unica_oficio.junto(E, pid, junto, fregues=True); so_jornal = mais; mais = lambda i: so_jornal(i) + por_junto(i)      # (a parte 10) Dois Ferros no Fogo: de freguês, só aqui
    onde_serve = dict(encanto='na mesa de runas', alquimia='na botica', fé='no santuário').get(oficio, 'na bancada da oficina')
    n, pq = ato.passa(E, pid, int(blocos), 'trabalhar', esforco=O.JORNAL_ESFORCO if oficio in ('forja', 'couro') else 'leve', mais=mais, texto=f"{p['nome']} serve {onde_serve} ({grau})", uso=('bancada', oficio))
    ganhou = E['gente'][pid]['moedas'] - tinha; leu_txt = _leu_no_jornal(E, pid, oficio) if n else ''
    sobe_txt = leu_txt + sobe(E, pid, oficio) if oficio in ('forja', 'couro', 'alquimia', 'encanto') else __import__('magia_mundo').sobe(E, pid, oficio)       # a fé sobe pela tabela das armas (magia_mundo)
    return dict(feitos=n, parou=pq, ganhou=ganhou, texto=f"{p['nome']} serve {tantos(n, 'bloco')} {onde_serve}" + (f" e recebe {ganhou} de prata" if ganhou or not tr else '') + (porta.jornal_diz(E, pid, tr) if tr else '' if ganhou == n * paga else f' (o lugar paga {M.JORNADA} blocos por dia a cada um, e só enquanto tem prata; o resto é serviço sem paga)')
                + (diz_junto() if junto else '') + sobe_txt + (f'. PAROU: {pq}' if pq else '.'))


# ---------- escolher os efeitos (a parte 2, fase 1a: o contrato, 5.7; só a FERRAMENTA escolhe agora) ----------
def teto_de(it):
    """o teto de efeitos da peça: o gravado ao nascer (a categoria, a obra-prima no teto, o molde); a peça antiga sem o campo, o da categoria"""
    t = it.get('teto_efeitos'); return t if isinstance(t, int) and not isinstance(t, bool) else O.efeitos_max(it['cat'])


def _tem_emprestado(it): return any(isinstance(e, dict) and e.get('emprestado') for e in it.get('efeitos') or [])


def efeitos_que_cabem(it, emprestado=False):
    """os efeitos que cabem nesta peça agora: na FERRAMENTA, os de ferramenta cuja porta a categoria dela abre (com o degrau emprestado, a força de cima), que ela ainda não
    tem. (Fase 1b) Na peça de LUTA, os do catálogo de luta: o tipo de peça e a arma certa, a porta pela força (o de número, onde ele tem valor), sem repetir, sem o defeito
    nem os de antes, e um apelão de regra por peça."""
    if not escolhe_agora(it): return []
    tem_ja = {e.get('chave') for e in it.get('efeitos') or [] if isinstance(e, dict)}
    ja_apelao = any(apelao_de_regra(k) for k in tem_ja)            # um apelão de regra por peça (o molde e o degrau não andam juntos)
    if it.get('tipo') in TE.PECAS_LUTA:
        return [k for k in TE.EFEITOS if k not in tem_ja and not TE.escolhe_nao(k) and TE.cabe(k, it['tipo'], it['cat'], it.get('familia'), emprestado, it.get('material')) is None
                and not (ja_apelao and TE.apelao_de_regra(k)) and not (k == 'critico' and 'critico_19' in tem_ja)]      # (o critico_19 de antes e o Crítico são um efeito só: P5)
    return [k for k, v in O.FERRAMENTA_EFEITOS.items() if k not in tem_ja and k not in ESCOLHE_NAO and O.cabe_efeito(k, it['cat'], it.get('forma'), emprestado)
            and not (ja_apelao and O.apelao_de_regra(k)) and not (k == 'poupa_ferro' and it.get('oficio') == 'couro')]      # o poupa-ferro poupa o metal: o couro não tem


def cheios_possiveis(it):
    """quantos cheios a peça ainda pode usar: um por efeito de número que ainda cabe nela (na ferramenta, o prumo e a têmpera; com o DEGRAU EMPRESTADO ainda por usar, e a peça
    de até 3 efeitos, mais o de número que só entra emprestado), até os por escolher; na peça que não escolhe agora, os por escolher"""
    livres = it.get('efeitos_livres') or 0
    if not escolhe_agora(it): return livres
    cabem = efeitos_que_cabem(it); n = sum(1 for k in cabem if de_numero(k))
    if it.get('degrau') and not _tem_emprestado(it) and len(it.get('efeitos') or []) + livres <= O.DEGRAU_ATE and any(de_numero(k) for k in efeitos_que_cabem(it, emprestado=True) if k not in cabem): n += 1
    return min(livres, n)


def jeito(E, quem):
    """o JEITO de um ferreiro (ou de uma loja: quem é o id do lugar), sorteado pela semente e pelo id (estado.sorte_fixa: não muda com o dia): do gume, da guarda, do fôlego ou do tranco"""
    if G.vale(E) and (j := (E['mundo'].get('oculto') or {}).get(f'oficina/linha/{quem}')) in O.JEITOS: return j      # (variedade) o jeito do mestre, na obra de quem ele ensinou
    return O.JEITOS[estado.sorte_fixa(E, f'jeito|{quem}').randrange(len(O.JEITOS))]


def receita_do_jeito(E, jt, iid, papel=None):
    """a receita do jeito, numa ferramenta: os efeitos de NÚMERO primeiro (para o cheio ter onde cair), na ordem da semente; depois os do jeito; e o resto na ordem da semente (o empate).
    (Fase 1b) Na peça de LUTA: os do PAPEL do dono primeiro, se ele tem papel de luta (5.7: o guerreiro, o guarda, o caçador, quem lança); depois os do JEITO do ferreiro, os de
    número na frente; depois os outros de número e o resto, na ordem da semente"""
    it = E['itens']['itens'].get(iid) or {}
    if it.get('tipo') in TE.PECAS_LUTA:
        dele = list(TE.RECEITA_PAPEL.get(papel) or []) + [k for k in TE.JEITO_LUTA[jt] if TE.de_numero(k)] + [k for k in TE.JEITO_LUTA[jt] if not TE.de_numero(k)]
        dele = list(dict.fromkeys(dele))
        numero = [k for k in TE.EFEITOS if TE.de_numero(k) and k not in dele]; estado.sorte_fixa(E, f'numero|{iid}').shuffle(numero)
        resto = [k for k in TE.EFEITOS if k not in dele and k not in numero]; estado.sorte_fixa(E, f'efeito|{iid}').shuffle(resto)
        return dele + numero + resto
    numero = [k for k in O.FERRAMENTA_EFEITOS if O.de_numero(k)]; estado.sorte_fixa(E, f'numero|{iid}').shuffle(numero)
    dele = [k for k in O.JEITO_FERRAMENTA[jt] if k not in numero]
    resto = [k for k in O.FERRAMENTA_EFEITOS if k not in numero and k not in dele and (k in O.COLETA_EFEITOS) == (it.get('forma') in O.FERRAMENTA_COLETA)]; estado.sorte_fixa(E, f'efeito|{iid}').shuffle(resto)
    return numero + dele + resto


def perde_cheio(it, k, cheio=False, emprestado=False):
    """quantos cheios por escolher se perderiam se esta escolha entrasse agora (o cheio sem efeito de número onde cair): 0 se nenhum"""
    reg = {'chave': k, **({'cheio': True} if cheio else {}), **({'emprestado': True} if emprestado else {})}
    depois = dict(it, efeitos=list(it.get('efeitos') or []) + [reg], efeitos_livres=(it.get('efeitos_livres') or 0) - 1)
    resta = (it.get('cheios_livres') or 0) - (1 if cheio else 0)
    return max(0, resta - (cheios_possiveis(depois) if depois['efeitos_livres'] > 0 else 0))


def onde_cai_cheio(it):
    """os efeitos de número que ainda cabem na peça (onde o cheio pode cair), em palavras: "prumo", "prumo ou têmpera" """
    import itens as IT
    cabem = efeitos_que_cabem(it); nomes = [_nome_ef(k) for k in cabem if de_numero(k)]
    if it.get('degrau') and not _tem_emprestado(it): nomes += [_nome_ef(k) + ' (do degrau emprestado)' for k in efeitos_que_cabem(it, emprestado=True) if de_numero(k) and k not in cabem]
    return ' ou '.join(nomes) or 'nenhum'


def _nome_ef(k):
    """o nome à mesa de um efeito (o de ferramenta, o de luta)"""
    import itens as IT
    return TE.EFEITOS[k]['nome'] if k in TE.EFEITOS else IT.NOME_EFEITO.get(k, k)


def receita_de(E, pid, it):
    """a receita do jogador para esta peça (a ordem que vale sempre: marca.receita), ou None. Na ferramenta: a da forma (martelo, tenaz, jogo), ou a de toda ferramenta.
    (Fase 1b) Na peça de luta: a do tipo (arma, armadura, escudo, foco, amuleto)."""
    rc = (E['gente'][pid].get('marca') or {}).get('receita')
    if not isinstance(rc, dict) or not escolhe_agora(it): return None
    x = rc.get(it['tipo']) if it.get('tipo') in TE.PECAS_LUTA else rc.get(it.get('forma') or 'jogo') or rc.get('ferramenta')
    cap = receita_cabe(E, pid)                              # (a etapa dos atributos) a receita guarda tantos efeitos quanto a Inteligência deixa (o resto da lista fica, sem valer)
    return x[:cap] if x and cap is not None else x


def receita_cabe(E, pid):
    """(a etapa dos atributos, a porta da Inteligência) quantos efeitos a receita guarda: 4 com Inteligência 50, mais (Inteligência − 50) ÷ 20, nunca menos que 2. Fora do mundo
    dos doze, sem teto (None), como antes"""
    import atributos, tabelas_atributos as TA
    return TA.receita(TA.RECEITA_HOJE, atributos.le(E, E['gente'][pid], 'Inteligência')) if estado.doze(E) else None


def _diz_um(k, cat, cheio=False, emprestado=False, contra=None, vidro=False):
    import itens as IT
    return IT.frase_efeito({'chave': k, 'cheio': cheio, 'emprestado': emprestado, **({'contra': contra} if contra else {}), **({'vidro': True} if vidro else {})}, cat)
def IT_frase(k, cat): import itens as IT; return IT.frase_efeito({'chave': k}, cat, nome=False)


def _escolhe(E, iid, k, cheio=False, emprestado=False, quem=None, como='', contra=None, vidro=False, sorteado=False):
    """UMA escolha, UM evento: o efeito entra na peça, sai um dos por escolher (e um cheio, se cheio); o cheio que não tem mais onde cair se perde. Sem conferir quem é o dono
    (quem chama confere: o comando, a receita, o ferreiro do mundo, a loja). (Fase 1b) A Caçadora leva `contra`."""
    it = E['itens']['itens'][iid]; reg = {'chave': k}
    if cheio: reg['cheio'] = True
    if emprestado: reg['emprestado'] = True
    if contra: reg['contra'] = contra
    if vidro: reg['vidro'] = True                           # (fase 5a) o efeito de vidro
    perdidos = perde_cheio(it, k, cheio, emprestado)                                    # o cheio sem efeito de número para encher se perde: e a peça diz
    cheios = max(0, (it.get('cheios_livres') or 0) - (1 if cheio else 0) - perdidos)
    ef = [['item', iid, 'efeito', 'junta', reg], ['item', iid, 'cheios_livres', 'poe', cheios], ['item', iid, 'efeitos_livres', 'soma', -1]]      # (nesta ordem: o junta confere o cheio antes de ele sair)
    frase = _diz_um(k, it['cat'], cheio, emprestado, contra, vidro); nome = E['gente'][quem]['nome'] if quem in E['gente'] else (E['lugares'][quem]['nome'] if quem in E['lugares'] else 'o mundo')
    perde_txt = f" ({tantos(perdidos, 'cheio se perde', 'cheios se perdem')}: não há mais efeito de número onde cair)" if perdidos else ''
    ef.append(['item', iid, 'historia', 'junta', f"Dia {E['relogio']['dia']}: " + ('o fogo deu' if sorteado else f'{nome} deu') + f" à peça o efeito: {frase}" + (f" ({como})" if como else '') + perde_txt])
    if quem in E['gente'] and not sorteado:                 # (a etapa dos atributos) escolher o efeito treina a Inteligência (2 por escolha)
        import atributos, tabelas_atributos as TA
        ef += atributos.treina(E, quem, {'Inteligência': TA.ESCOLHA}, ef)
    tipo = 'forjar' if E['gente'].get(quem, {'jogador': True}).get('jogador') else 'querer'      # (a equipe, o jogador de ofício) a peça que a gente do mundo faz na semana dela não é fato do turno: um efeito por linha enchia o RETOMAR e empurrava para fora o que o jogador fez
    estado.aplica(E, tipo, ef, onde=E['gente'][quem]['lugar'] if quem in E['gente'] else quem if quem in E['lugares'] else None, quem=[quem] if quem in E['gente'] else [],
                  texto=(f"o fogo dá a {it['nome']}, de {nome}, o efeito: {frase}" if sorteado else f"{nome} escolhe o efeito de {it['nome']}: {frase}") + (f" ({como})" if como else '') + perde_txt)
    return frase + perde_txt


def aplica_receita(E, iid, receita, quem=None, como='pela receita', pergunta=False, contra=None):
    """escolhe pela receita, um evento por escolha: desce a lista e põe cada efeito que cabe (a porta, o tipo, o repetido), até acabarem os por escolher; o de número leva o
    cheio enquanto houver. O CHEIO NÃO SE PERDE CALADO: a escolha que deixaria um cheio sem efeito de número onde cair não entra; com `pergunta` (o jogador), a receita PARA
    ali e a mesa pergunta; sem ela (o mundo, a loja), passa ao próximo da lista. Devolve (os escolhidos em palavras, os que não couberam, a parada: (chave, cheios) ou None)."""
    feitos = []; fora = []; parou = None
    for x in receita:
        k, _, ct = str(x).partition(':'); k = chave_de(k); ct = ct or (contra if k == 'cacadora' else None)      # (fase 1b) a Caçadora na receita: "cacadora:bicho"
        it = E['itens']['itens'][iid]
        if not it.get('efeitos_livres'): break
        if k not in efeitos_que_cabem(it) or (k == 'cacadora' and ct not in TE.CONTRA):
            if k not in {e.get('chave') for e in it.get('efeitos') or []}: fora.append(k)
            continue
        cheio = de_numero(k) and (it.get('cheios_livres') or 0) > 0; n = perde_cheio(it, k, cheio)
        if n:
            if pergunta: parou = (k, n); break
            continue
        feitos.append(_escolhe(E, iid, k, cheio=cheio, quem=quem, como=como, contra=ct if k == 'cacadora' else None))
    return feitos, fora, parou


def diz_parou(E, iid, parou):
    """a frase da receita que parou para não jogar um cheio fora (a mesa pergunta ao jogador)"""
    k, n = parou; it = E['itens']['itens'][iid]; import itens as IT
    cabem = efeitos_que_cabem(it); ks = [x for x in cabem if de_numero(x)]
    emp = [x for x in efeitos_que_cabem(it, emprestado=True) if de_numero(x) and x not in cabem] if it.get('degrau') and not _tem_emprestado(it) else []
    cmd = f"`oficio.py efeito {iid} {ks[0]} cheio`" if ks else f"`oficio.py efeito {iid} {emp[0]} cheio emprestado`" if emp else f"`oficio.py efeito {iid}`"
    return (f"a receita para antes de {_nome_ef(k)}: ele deixaria {tantos(n, 'cheio', 'cheios')} sem efeito de número onde cair (o cheio só cai em: {onde_cai_cheio(it)}). "
            f"Escolha você: {cmd} (o de número leva o cheio), ou `oficio.py efeito {iid} {k} perde` (o cheio se perde)")


def escolhe_sozinho(E, iid, quem=None, jt=None, o=None):      # (variedade)
    """O MUNDO ESCOLHE SOZINHO quando a peça nasce (e a loja escolherá ao comprar, quando negociar peça com efeito por escolher: quem é o id do lugar): pelo jeito de quem
    escolhe, sorteado pela semente (mesma semente, mesma escolha). Na fase 1a, só na ferramenta. Devolve (o jeito, os escolhidos)."""
    it = E['itens']['itens'][iid]
    if not escolhe_agora(it) or not it.get('efeitos_livres'): return None, []
    if sorteio_vale(E): return None, sorteia(E, iid, quem or it.get('dono') or it.get('feito_por'), o)      # (o jogador, Dia 323: "tudo que eu e todo mundo forja") o ferreiro do mundo, o rival e a loja também sorteiam      # (variedade)
    quem = quem or it.get('dono') or it.get('feito_por'); jt = jt or jeito(E, quem)
    papel = TE.PAPEL_LUTA.get((E['gente'].get(it.get('dono')) or {}).get('papel')) if it.get('tipo') in TE.PECAS_LUTA else None      # (fase 1b) o PAPEL do dono, se é de luta; senão, o jeito
    como = f'o papel de {papel}' if papel else f'o jeito {O.JEITO_DIZ[jt]}'
    return jt, aplica_receita(E, iid, receita_do_jeito(E, jt, iid, papel), quem=quem, como=como, contra=TE.CONTRA_PAPEL.get(papel))[0]


SORTEIO = 'regra/efeito_sorteado'


def sorteio_vale(E):
    """(o jogador, Dia 323: "eu queria que os efeitos saíssem aleatório quando eu forjasse") a regra ligada neste mundo? O save sem a marca segue escolhendo, como antes"""
    return ((E.get('mundo') or {}).get('oculto') or {}).get(SORTEIO) is not None


def sorteia(E, iid, quem, o=None):      # (variedade)
    """O SORTEIO DOS EFEITOS (REGRAS 7.16): cada efeito por escolher sai ao acaso, todos com a mesma chance, entre os que cabem na peça (a porta, o tipo, sem repetir; o tipo da
    Caçadora também se sorteia; com o degrau emprestado, os da força de cima entram uma vez). O de número leva o cheio enquanto houver; se nenhum sai, o cheio se perde
    (e a frase diz): guardar o lugar do cheio faria o prumo sair sempre na ferramenta de um efeito só. A sorte é a da semente e da peça: nunca rola de novo. Devolve os efeitos em palavras."""
    feitos = []
    while True:
        it = E['itens']['itens'][iid]; livres = it.get('efeitos_livres') or 0
        if not livres or not escolhe_agora(it): return feitos
        cabem = [(k, False) for k in efeitos_que_cabem(it)]
        if it.get('degrau') and not _tem_emprestado(it) and len(it.get('efeitos') or []) + livres <= O.DEGRAU_ATE:
            ja = {k for k, _ in cabem}; cabem += [(k, True) for k in efeitos_que_cabem(it, emprestado=True) if k not in ja]
        tem_cheio = (it.get('cheios_livres') or 0) > 0
        if not cabem: return feitos
        rs = estado.sorte_fixa(E, f"sorteio|{iid}|{len(it.get('efeitos') or [])}"); k, emp = _tira(rs, sorted(cabem), G.passa('obra.pesos', {x: 1.0 for x, _ in cabem}, E, o, it) if G.ha('obra.pesos') else None)      # (variedade) `o`: a obra que a fez, ou None (a peça que sorteia depois)
        feitos.append(_escolhe(E, iid, k, cheio=tem_cheio and de_numero(k), emprestado=emp, quem=quem, como='no sorteio', contra=rs.choice(TE.CONTRA) if k == 'cacadora' else None, sorteado=True))


def _tira(rs, cabem, pesos):      # (variedade)
    """(variedade) um dos que cabem: todos com a mesma chance (o dado de sempre), ou pelo peso de cada chave (o ponto obra.pesos; peso 0: não sai, se outro puder sair)"""
    w = [max(0, (pesos or {}).get(k, 1.0)) for k, _ in cabem]
    return rs.choice(cabem) if all(x == 1.0 for x in w) or not any(w) else rs.choices(cabem, w)[0]


def _escolhe_ao_nascer(E, pid, iid, o=None):      # (variedade)
    """a ferramenta que nasce com efeitos escolhe na hora: a do jogador, pela receita dele (a mesa só relata; pergunta quando a receita não cabe); a de quem não é o jogador,
    sozinha, pelo jeito. A arma, a armadura e o resto guardam os efeitos (a fase 1b). Devolve a frase para a mesa (ou '')."""
    it = E['itens']['itens'][iid]; n = it.get('efeitos_livres') or 0
    if not n: return ''
    if not escolhe_agora(it): return f"Efeitos por escolher: {n}" + (f", e {tantos(it['cheios_livres'], 'cheio')}" if it.get('cheios_livres') else '')
    if not E['gente'][pid].get('jogador'):
        papel = TE.PAPEL_LUTA.get(E['gente'][pid].get('papel')) if it.get('tipo') in TE.PECAS_LUTA else None
        jt, feitos = escolhe_sozinho(E, iid, pid, o=o)      # (variedade)
        if sorteio_vale(E): return 'No sorteio, o fogo deu: ' + (' e '.join(feitos) or 'nada coube')
        return f"{E['gente'][pid]['nome']} escolhe " + (f"pelo papel de {papel}" if papel else f"pelo jeito {O.JEITO_DIZ[jt]}") + ': ' + (' e '.join(feitos) if feitos else 'nada coube')
    if sorteio_vale(E): return 'No sorteio, o fogo deu: ' + (' e '.join(sorteia(E, iid, pid, o)) or 'nada coube')      # (variedade)
    rc = receita_de(E, pid, it); txt = ''
    if rc:
        feitos, fora, parou = aplica_receita(E, iid, rc, quem=pid, como='pela sua receita', pergunta=True)
        txt = ('Pela sua receita: ' + ' e '.join(feitos)) if feitos else 'A sua receita não coube nesta peça'
        if fora: txt += f" (não couberam: {', '.join(fora)}: a porta da {FEM[it['cat']]}, o tipo da peça ou um apelão de regra a mais)"
        if parou: txt += '; ' + diz_parou(E, iid, parou)
    it = E['itens']['itens'][iid]; resta = it.get('efeitos_livres') or 0
    if resta: txt += ('. ' if txt else '') + f"{tantos(resta, 'efeito', 'efeitos')} por escolher" + (f" ({tantos(it['cheios_livres'], 'cheio')})" if it.get('cheios_livres') else '') + f": `oficio.py efeito {iid}` mostra o que cabe"
    return txt


def diz_cabem(E, pid, it, iid=None):
    """sem CHAVE: a lista do que cabe na peça, com o número na categoria dela, o número cheio e o que vale (na ferramenta, pontos de feitio por obra, medidos no banco; na peça
    de luta, a força e "no seu nível, perto de +X pontos de vitória", da tabela do banco)"""
    import itens as IT
    if it.get('tipo') in TE.PECAS_LUTA: return _diz_cabem_luta(E, pid, it, iid)
    L = []; nome_k = lambda k: IT.NOME_EFEITO.get(k, k) + (f' (`{k}`)' if IT.NOME_EFEITO.get(k, k) != k else '')       # o nome da mesa, com a chave do comando quando é outra
    for k in efeitos_que_cabem(it):
        forca, _porta, nums, _faz, vale = O.FERRAMENTA_EFEITOS[k]
        L.append(f"- {nome_k(k)}, {forca}: {IT_frase(k, it['cat'])}" + (f"; cheio, {O.valor_ferramenta(k, it['cat'], True)}" if nums else '') + f" · vale: {vale}")
    if it.get('degrau') and not _tem_emprestado(it):
        mais = [k for k in efeitos_que_cabem(it, emprestado=True) if k not in efeitos_que_cabem(it)]
        if mais: L.append('- com o DEGRAU EMPRESTADO (`emprestado`; só um, e só em peça de até 3 efeitos): ' + ', '.join(nome_k(k) for k in mais))
    if it.get('cheios_livres'): L.append(f"- o cheio só cai em efeito de número: {onde_cai_cheio(it)}")
    cab = (f"{it['nome']} ({FEM[it['cat']]}): {tantos(it.get('efeitos_livres') or 0, 'efeito', 'efeitos')} por escolher" + (f", {tantos(it['cheios_livres'], 'cheio')} (só em efeito de número: diga `cheio`)" if it.get('cheios_livres') else '')
           + f"; o teto de efeitos dela: {teto_de(it)}. Cabem (a porta da {FEM[it['cat']]}: {O.forca_da_cat(it['cat'])}; `oficio.py efeito {iid or 'ITEM'} CHAVE [cheio]`, ou `auto`, pela receita):")
    return '\n'.join([cab] + (L or ['- nada (a peça já tem tudo o que a porta dela abre)']))


def _vale_no_nivel(E, pid, k, cat, cheio=False):
    """(fase 1b) "no seu nível, perto de +X pontos de vitória" (a tabela do banco por nível: tabelas_efeitos.PONTOS), ou ''"""
    nv = (E['gente'].get(pid) or {}).get('nivel', 50); v = TE.pontos(k, cat, nv, cheio)
    return f"; no seu nível, perto de {v:+.1f} pontos de vitória".replace('.', ',') if v is not None else ''


def _diz_cabem_luta(E, pid, it, iid=None):
    """(fase 1b) o que cabe numa peça de luta: o número na categoria dela e o cheio (o da de cima), a força, a medida do contrato e o que vale no nível do dono"""
    L = []; cat = it['cat']
    for k in efeitos_que_cabem(it):
        x = TE.EFEITOS[k]; num = x['tipo'] == 'numero'
        L.append(f"- {x['nome']} (`{k}`), {TE.forca(k, cat)}: {TE.frase(k, cat).split(': ', 1)[1]}" + (f"; cheio, {TE.diz_valor(k, TE.valor(k, cat, True))}" if num else '')
                 + (' (pede contra=bicho|morto|povo|gente|dragão)' if k == 'cacadora' else '') + _vale_no_nivel(E, pid, k, cat))
    if it.get('degrau') and not _tem_emprestado(it):
        mais = [k for k in efeitos_que_cabem(it, emprestado=True) if k not in efeitos_que_cabem(it)]
        if mais: L.append('- com o DEGRAU EMPRESTADO (`emprestado`; só um, e só em peça de até 3 efeitos): ' + ', '.join(f"{TE.EFEITOS[k]['nome']} (`{k}`)" for k in mais))
    if it.get('cheios_livres'): L.append(f"- o cheio só cai em efeito de número: {onde_cai_cheio(it)}")
    cab = (f"{it['nome']} ({FEM[cat]}): {tantos(it.get('efeitos_livres') or 0, 'efeito', 'efeitos')} por escolher" + (f", {tantos(it['cheios_livres'], 'cheio')} (só em efeito de número: diga `cheio`)" if it.get('cheios_livres') else '')
           + f"; o teto de efeitos dela: {teto_de(it)}. Cabem (a porta da {FEM[cat]}: {TE.forca_da_cat(cat)}; `oficio.py efeito {iid or 'ITEM'} CHAVE [cheio] [contra=TIPO]`, ou `auto`, pela receita):")
    return '\n'.join([cab] + (L or ['- nada (a peça já tem tudo o que a porta dela abre)']))


def efeito(E, pid, iid, chave=None, cheio=False, emprestado=False, perde=False, contra=None, vidro=False):
    """quem tem a peça escolhe UM dos efeitos por escolher (cada escolha, um evento): a ferramenta (fase 1a) e, da fase 1b, a peça de luta, pelo catálogo de luta (a Caçadora
    pede `contra=TIPO`). Sem chave: a lista do que cabe. chave 'auto': pela receita do jogador (ou, sem ela, pela receita da guarda; na arma, a do gume).
    O CHEIO NÃO SE PERDE CALADO: o efeito de número escolhido sem `cheio`, quando o cheio não teria outro lugar, leva o cheio sozinho (e a mesa diz); a escolha que deixaria um
    cheio sem efeito de número onde cair é recusada, com a frase, a menos que venha `perde` (o jogador escolhe assim mesmo, e o cheio se perde)."""
    p = E['gente'][pid]; it = E['itens']['itens'].get(iid) or sys.exit(f'não há o item "{iid}" no Livro de Itens')
    if it.get('dono') != pid: sys.exit(f"{it['nome']} não é de {p['nome']}: escolhe os efeitos quem tem a peça")
    n = it.get('efeitos_livres') or 0
    if not escolhe_agora(it): sys.exit(f"{it['nome']} não leva efeito")
    if not n: sys.exit(f"{it['nome']} não tem efeito por escolher (os efeitos nascem da faixa da forja: `oficio.py pede` mostra a régua)")
    if sorteio_vale(E) and p.get('jogador') and not vidro:      # (o Dia 323) o efeito não se escolhe: sorteia-se
        if chave is None: return diz_cabem(E, pid, it, iid) + f"\nNESTE MUNDO O EFEITO É SORTEADO entre estes: `oficio.py efeito {iid} sorteia`" + ''.join('\n' + x for x in G.junta('peca.mostra', E, it, pid))      # (variedade)
        if chave != 'sorteia': sys.exit(f"neste mundo o efeito é sorteado, não escolhido (REGRAS 7.16): `oficio.py efeito {iid} sorteia`")
        return f"{it['nome']}, no sorteio: " + (' e '.join(sorteia(E, iid, pid)) or 'nada coube') + '.'
    if chave == 'sorteia': sys.exit('neste mundo o efeito se escolhe (o sorteio não está ligado)')
    if chave is None: return diz_cabem(E, pid, it, iid) + ''.join('\n' + x for x in G.junta('peca.mostra', E, it, pid))      # (variedade)
    luta_ = it.get('tipo') in TE.PECAS_LUTA
    if chave == 'auto':
        rc = receita_de(E, pid, it); jt = None if rc else (('gume' if it['tipo'] == 'arma' else 'guarda') if luta_ else O.RECEITA_AUTO['ferramenta'])
        feitos, fora, parou = aplica_receita(E, iid, rc or receita_do_jeito(E, jt, iid), quem=pid, como='pela sua receita' if rc else f'pela receita {O.JEITO_DIZ[jt]}', pergunta=True)
        it = E['itens']['itens'][iid]; resta = it.get('efeitos_livres') or 0
        return (f"{it['nome']}, " + ('pela sua receita' if rc else f'pela receita {O.JEITO_DIZ[jt]}') + ': ' + (' e '.join(feitos) if feitos else 'nada coube')
                + (f" (não couberam: {', '.join(fora)})" if fora else '') + (f"; {diz_parou(E, iid, parou)}" if parou else '') + '.' + (f" Ainda há {resta} por escolher." if resta else ''))
    if vidro and not luta_: sys.exit('o vidro é de peça de luta (fase 5a, 4.6)')
    if luta_: return _efeito_luta(E, pid, it, iid, TE.chave(chave), cheio, emprestado, perde, contra, vidro)
    k = O.chave_efeito(chave)
    if k not in O.FERRAMENTA_EFEITOS: sys.exit(f'"{chave}" não é efeito de ferramenta. ' + diz_cabem(E, pid, it, iid))
    if k in {e.get('chave') for e in it.get('efeitos') or []}: sys.exit(f"{it['nome']} já tem {k}: o mesmo efeito não se repete na peça")
    forca = O.FERRAMENTA_EFEITOS[k][0]
    if emprestado:
        if not it.get('degrau'): sys.exit(f"{it['nome']} não nasceu com o degrau emprestado (a ferramenta Lendária que o dá estava em uso quando ela foi forjada?)")
        if _tem_emprestado(it): sys.exit(f"{it['nome']} já tem um efeito do degrau emprestado: é a porta adiantada dela, uma só")
        if O.cabe_efeito(k, it['cat'], it.get('forma')): sys.exit(f"{k} já cabe na porta da {FEM[it['cat']]}: não precisa do degrau emprestado")
        if len(it.get('efeitos') or []) + n > O.DEGRAU_ATE: sys.exit(f"o degrau emprestado só entra em peça de até {O.DEGRAU_ATE} efeitos; {it['nome']} terá {len(it.get('efeitos') or []) + n}")
    if (k in O.COLETA_EFEITOS or it.get('forma') in O.FERRAMENTA_COLETA) and not O.cabe_efeito(k, it['cat'], it.get('forma'), emprestado): sys.exit(f"{k} {O.porque_nao_cabe(k, it.get('forma'))}")
    if not O.cabe_efeito(k, it['cat'], it.get('forma'), emprestado): sys.exit(f"{k} é {forca}: a porta da {FEM[it['cat']]} não abre essa força (fraco na Comum, normal na Incomum, forte na Épica, apelão na Lendária)")
    if cheio and not O.de_numero(k): sys.exit(f"{k} não tem número: o cheio só vale em efeito de número (o prumo, a têmpera)")
    if cheio and not it.get('cheios_livres'): sys.exit(f"{it['nome']} não tem cheio por escolher (o cheio nasce do que passa do teto de efeitos, e da têmpera)")
    if O.apelao_de_regra(k) and any(O.apelao_de_regra(e.get('chave')) for e in it.get('efeitos') or []): sys.exit(f"{k} é apelão de regra, e {it['nome']} já leva um: um apelão de regra por peça")
    if k == 'poupa_ferro' and it.get('oficio') == 'couro': sys.exit('o poupa-ferro poupa o metal: a ferramenta de couro não o leva (a obra do couro não tem metal)')
    sozinho = ''
    if O.de_numero(k) and not cheio and it.get('cheios_livres') and perde_cheio(it, k, False, emprestado):     # o cheio não teria outro lugar: vai com ele
        cheio = True; sozinho = ' (o cheio foi junto, sozinho: sem ele, o cheio se perdia)'
    n_perde = perde_cheio(it, k, cheio, emprestado)
    if n_perde and not perde:
        import itens as IT
        ks = [x for x in efeitos_que_cabem(it) if O.de_numero(x) and x != k]
        sys.exit(f"escolher {IT.NOME_EFEITO.get(k, k)} agora deixa {tantos(n_perde, 'cheio')} sem efeito de número onde cair (o cheio só cai em: {onde_cai_cheio(it)}): "
                 f"{'ele se perderia' if n_perde == 1 else 'eles se perderiam'}. Escolha antes o de número" + (f" (`oficio.py efeito {iid} {ks[0]} cheio`)" if ks else '')
                 + f", ou diga `perde` para escolher assim mesmo: `oficio.py efeito {iid} {k}{' emprestado' if emprestado else ''} perde`")
    frase = _escolhe(E, iid, k, cheio=cheio, emprestado=emprestado, quem=pid)
    it = E['itens']['itens'][iid]; resta = it.get('efeitos_livres') or 0
    return (f"{it['nome']} ganha o efeito: {frase}{sozinho}." + (f" Ainda há {resta} por escolher" + (f" ({tantos(it['cheios_livres'], 'cheio')}: só cai em {onde_cai_cheio(it)})" if it.get('cheios_livres') else '') + '.' if resta else ''))


def _efeito_luta(E, pid, it, iid, k, cheio, emprestado, perde, contra, vidro=False):
    """(fase 1b) a escolha de UM efeito de luta: o catálogo (o tipo de peça, a arma certa, a porta pela força; com o degrau emprestado, a de cima, em peça de até 3 efeitos),
    sem repetir, o cheio só em número, a Caçadora com contra, um apelão de regra por peça; o cheio não se perde calado (como na ferramenta)"""
    n = it.get('efeitos_livres') or 0
    if k not in TE.EFEITOS or TE.escolhe_nao(k): sys.exit(f'"{k}" não é efeito de luta que se escolha. ' + diz_cabem(E, pid, it, iid))
    if k in {e.get('chave') for e in it.get('efeitos') or []}: sys.exit(f"{it['nome']} já tem {TE.EFEITOS[k]['nome']}: o mesmo efeito não se repete na peça")
    if emprestado:
        if not it.get('degrau'): sys.exit(f"{it['nome']} não nasceu com o degrau emprestado (a ferramenta Lendária que o dá estava em uso quando ela foi forjada?)")
        if _tem_emprestado(it): sys.exit(f"{it['nome']} já tem um efeito do degrau emprestado: é a porta adiantada dela, uma só")
        if TE.cabe(k, it['tipo'], it['cat'], it.get('familia'), material=it.get('material')) is None: sys.exit(f"{TE.EFEITOS[k]['nome']} já cabe na porta da {FEM[it['cat']]}: não precisa do degrau emprestado")
        if len(it.get('efeitos') or []) + n > O.DEGRAU_ATE: sys.exit(f"o degrau emprestado só entra em peça de até {O.DEGRAU_ATE} efeitos; {it['nome']} terá {len(it.get('efeitos') or []) + n}")
    if vidro:                                               # (fase 5a, 4.6) A PEÇA DE VIDRO: a regra da força de cima, ou o número de duas categorias acima; some quando o dono cai numa luta
        import itens as IT
        x = IT.efeito_erro(it, dict(chave=k, vidro=True, **({'contra': contra} if k == 'cacadora' else {})), novo=True)
        if x: sys.exit(x)
        if cheio or emprestado: sys.exit('o efeito de vidro não leva cheio nem degrau emprestado (a porta adiantada é uma só)')
    x = TE.cabe(k, it['tipo'], it['cat'], it.get('familia'), emprestado or (vidro and not TE.de_numero(k)), it.get('material'))
    if x: sys.exit(x)
    if cheio and not TE.de_numero(k): sys.exit(f"{TE.EFEITOS[k]['nome']} é de regra: o cheio só vale em efeito de número")
    if cheio and not it.get('cheios_livres'): sys.exit(f"{it['nome']} não tem cheio por escolher (o cheio nasce do que passa do teto de efeitos, e da têmpera)")
    if k == 'cacadora' and contra not in TE.CONTRA: sys.exit(f"a Caçadora pede contra quem: `oficio.py efeito {iid} cacadora contra=TIPO` (TIPO: {', '.join(TE.CONTRA)})")
    if TE.apelao_de_regra(k) and any(apelao_de_regra(e.get('chave')) for e in it.get('efeitos') or []): sys.exit(f"{TE.EFEITOS[k]['nome']} é apelão de regra, e {it['nome']} já leva um: um apelão de regra por peça")
    sozinho = ''
    if TE.de_numero(k) and not cheio and it.get('cheios_livres') and perde_cheio(it, k, False, emprestado):     # o cheio não teria outro lugar: vai com ele
        cheio = True; sozinho = ' (o cheio foi junto, sozinho: sem ele, o cheio se perdia)'
    n_perde = perde_cheio(it, k, cheio, emprestado)
    if n_perde and not perde:
        ks = [y for y in efeitos_que_cabem(it) if de_numero(y) and y != k]
        sys.exit(f"escolher {TE.EFEITOS[k]['nome']} agora deixa {tantos(n_perde, 'cheio')} sem efeito de número onde cair (o cheio só cai em: {onde_cai_cheio(it)}): "
                 f"{'ele se perderia' if n_perde == 1 else 'eles se perderiam'}. Escolha antes o de número" + (f" (`oficio.py efeito {iid} {ks[0]} cheio`)" if ks else '')
                 + f", ou diga `perde` para escolher assim mesmo: `oficio.py efeito {iid} {k}{' emprestado' if emprestado else ''} perde`")
    frase = _escolhe(E, iid, k, cheio=cheio, emprestado=emprestado, quem=pid, contra=contra if k == 'cacadora' else None, vidro=vidro)
    it = E['itens']['itens'][iid]; resta = it.get('efeitos_livres') or 0
    cv = it['cat'] + (__import__('tabelas_pecas').VIDRO['numero'] if vidro and TE.de_numero(k) else 0)      # (fase 5a) o número de vidro vale o de duas categorias acima
    return (f"{it['nome']} ganha o efeito: {frase}{sozinho}." + _vale_no_nivel(E, pid, k, cv, cheio).replace('; no', ' No') + ('.' if _vale_no_nivel(E, pid, k, cv, cheio) else '')
            + (f" Ainda há {resta} por escolher" + (f" ({tantos(it['cheios_livres'], 'cheio')}: só cai em {onde_cai_cheio(it)})" if it.get('cheios_livres') else '') + '.' if resta else ''))


def receita(E, pid, tipo=None, chaves=None):
    """A RECEITA DO JOGADOR: uma ordem que vale sempre, por tipo de peça (na fase 1a, as ferramentas: martelo, tenaz, jogo, ou ferramenta para todas); a obra que nasce com efeitos
    escolhe por ela, e a mesa só relata. Sem tipo: mostra as receitas. chaves 'nada': apaga a do tipo."""
    p = E['gente'][pid]; rc = dict((p.get('marca') or {}).get('receita') or {})
    if sorteio_vale(E) and tipo is not None and chaves != 'nada': sys.exit('neste mundo os efeitos são sorteados (REGRAS 7.16): a receita não escolhe mais')
    if tipo is None: return 'As suas receitas: ' + (' · '.join(f"{t}: {', '.join(v)}" for t, v in rc.items()) if rc else 'nenhuma (`oficio.py receita tenaz prumo,afinada,fagulha`)')
    if tipo not in ('martelo', 'tenaz', 'jogo', 'ferramenta') + TE.PECAS_LUTA:
        sys.exit(f'a receita é por tipo de peça: martelo, tenaz, jogo ou ferramenta (todas), e (da fase 1b) arma, armadura, escudo, foco, amuleto (veio "{tipo}")')
    if chaves in (None, ''): sys.exit(f'diga a ordem: `oficio.py receita {tipo} prumo,afinada,fagulha` (ou `nada`, para apagar)')
    if chaves == 'nada': rc.pop(tipo, None); novo = None
    else:
        if tipo in TE.PECAS_LUTA:                           # (fase 1b) a receita de uma peça de luta: as chaves do catálogo de luta (a Caçadora com o tipo: cacadora:bicho)
            novo = [(TE.chave(x.partition(':')[0]) + (':' + x.partition(':')[2] if x.partition(':')[2] else '')) for x in chaves.split(',') if x.strip()]
            ruins = [x for x in novo if x.partition(':')[0] not in TE.EFEITOS or TE.escolhe_nao(x.partition(':')[0]) or tipo not in TE.EFEITOS[x.partition(':')[0]]['pecas']
                     or (x.startswith('cacadora') and x.partition(':')[2] not in TE.CONTRA)]
            if ruins: sys.exit(f'não são efeitos de luta de {tipo} (ou a Caçadora sem o tipo: cacadora:bicho): {", ".join(ruins)} (os que valem em {tipo}: {", ".join(k for k, v in TE.EFEITOS.items() if tipo in v["pecas"] and not TE.escolhe_nao(k))})')
        else:
            novo = [O.chave_efeito(x) for x in chaves.split(',') if x.strip()]
            ruins = [x for x in novo if x not in O.FERRAMENTA_EFEITOS]
            if ruins: sys.exit(f'não são efeitos de ferramenta: {", ".join(ruins)} (os que há: {", ".join(O.FERRAMENTA_EFEITOS)})')
        if len(set(novo)) != len(novo): sys.exit('a receita não repete efeito')
        cap = receita_cabe(E, pid)
        if cap is not None and len(novo) > cap: sys.exit(f"a receita de {p['nome']} guarda até {cap} efeitos (4 com Inteligência 50, um a mais a cada 20 acima): {len(novo)} não cabem")
        rc[tipo] = novo
    import atributos, tabelas_atributos as TA                # (a etapa dos atributos) pôr a receita treina a Inteligência (2); apagar, não
    if not estado.aplica(E, 'forjar', [['pessoa', pid, 'marca.receita', 'poe', rc or None]] + (atributos.treina(E, pid, {'Inteligência': TA.ESCOLHA}) if novo and rc.get(tipo) != ((p.get('marca') or {}).get('receita') or {}).get(tipo) else []), onde=p['lugar'], quem=[pid],
                         texto=f"{p['nome']} " + (f"apaga a receita de {tipo}" if novo is None else f"põe a receita de {tipo}: {', '.join(novo)}")): return 'A receita já era essa: nada mudou.'
    if not novo: return f"Receita de {tipo} apagada."
    artigo = dict(martelo='O martelo de forja', tenaz='A tenaz', jogo='O jogo', ferramenta='A ferramenta', arma='A arma', armadura='A armadura', escudo='O escudo',
                  foco='O foco', amuleto='O amuleto').get(tipo, 'A peça')      # (o conserto da 1b: a receita de peça de luta quebrava aqui, e o save não se gravava)
    return (f"Receita de {tipo}: {', '.join(novo)}. {artigo} que nascer com efeitos escolhe por ela, na hora; o que não couber (a porta, o repetido, um apelão de regra a mais) "
            f"fica para você, e a receita para antes de jogar um cheio fora (pergunta).")


# ---------- o preparo ganho no mundo (o Mestre registra) ----------
def ganha_preparo(E, qual, cat, pid=None, lid=None, como='', oficio='forja'):
    """registra um preparo do ofício: os da pessoa (receita, ajudante) vão para ela; os do lugar (fogo e bigorna; a vidraria da botica; a tinta e a pedra das runas), para o lugar
    onde ela está. `cat`: a categoria que ele alcança (None: perde-se)"""
    tab = tabela_preparos(oficio)
    if qual not in tab: sys.exit(f'preparo desconhecido no ofício {oficio}: "{qual}" (os que existem: {", ".join(tab)})')
    c = None if cat is None else cat_i(cat); de, chave = tab[qual]; alcance = 'nada' if c is None else f'até o {T.CATS[c]}'
    if de == 'pessoa':
        p = _vivo(E, pid); txt = f"{p['nome']} ganha o preparo: {qual} ({alcance})" + (f': {como}' if como else '')
        if not estado.aplica(E, 'mestre', [['pessoa', pid, 'marca.' + chave, 'poe', c]], onde=p['lugar'], quem=[pid], texto=txt): return f"{p['nome']} já tinha esse preparo: nada mudou."
    else:
        lid = lid or _vivo(E, pid)['lugar']; l = E['lugares'].get(lid) or sys.exit(f'não há o lugar "{lid}"')
        txt = f"{l['nome']} ganha o preparo: {qual} ({alcance})" + (f': {como}' if como else '')
        if not estado.aplica(E, 'mestre', [['lugar', lid, 'preparo.' + chave, 'poe', c]], onde=lid, texto=txt): return f"{l['nome']} já tinha esse preparo: nada mudou."
    return txt + '.'


def poe_oficina(E, lid, nivel, como=''):
    """o Mestre registra a oficina de um lugar (0 a 4), ou tira (None)"""
    l = E['lugares'].get(lid) or sys.exit(f'não há o lugar "{lid}"')
    if nivel is not None and not 0 <= nivel < len(O.OFICINAS): sys.exit(f'a oficina vai de 0 ({O.OFICINAS[0]}) a {len(O.OFICINAS) - 1} ({O.OFICINAS[-1]}); veio {nivel}')
    txt = f"{l['nome']} " + ('fica sem oficina' if nivel is None else f'tem agora uma {nome_oficina(nivel)}') + (f': {como}' if como else '')
    if not estado.aplica(E, 'mestre', [['lugar', lid, 'oficina', 'poe', nivel]], onde=lid, texto=txt): return f"{l['nome']} já estava assim: nada mudou."
    return txt + '.'


# ---------- a virada do dia ----------
def virada(E):
    """o dia virou: a obra sem dono vivo se desfaz. (A regra da morte, no estado.py, já desfaz as obras de quem morre, na hora: a matéria que estava nelas se perde,
    e o núcleo cai solto com o resto do que era dele. Isto aqui é só a rede: a obra que ficou órfã por outro caminho.)"""
    for oid, o in list(E['itens'].get('obras', {}).items()):
        q = E['gente'].get(o.get('quem'))
        if q and q['estado'] == 'vivo': continue
        estado.aplica(E, evento_de(o.get('oficio', 'forja'), o.get('tipo')), [['obra', oid, 'fecha']], onde=o.get('lugar'), quem=[o['quem']] if q else [],
                      texto=f"a obra {oid} se desfaz: {q['nome'] if q else 'quem a fazia'} morreu")
    import unica_oficio; unica_oficio.virada(E)             # (a etapa 310, a parte 10) o que as únicas deixaram com prazo (a marca na peça, a brasa, o PV preso, o canteiro)


# ---------- a mesa ----------
def _gasta(E, pid, it):      # (variedade)
    """a peça gasta que a oficina lista; a de matéria de nome entra seja qual for o tipo (o foco, o amuleto): o conserto dela pode gastar matéria, e isso se diz antes"""
    return it.get('dono') == pid and it['tipo'] in (FORJA if G.vale(E) and it.get('materia_de') else PECAS + O.PECAS_LADINO) and it['dur'][0] < it['dur'][1]


def _gastas(E, pid):      # (variedade)
    """as quatro primeiras gastas, e todas as de matéria de nome"""
    L = [(i, it) for i, it in E['itens']['itens'].items() if _gasta(E, pid, it)]; return [x for n, x in enumerate(L) if n < 4 or G.vale(E) and x[1].get('materia_de')]


def _paga_diz(E, pid, it, v):      # (variedade)
    """o conserto pago desta peça, curto: o preço do que o comando faz hoje, e a matéria que ele gasta"""
    if not G.vale(E): return f" {O.conserto_pago(it['cat'], it['dur'][1] - it['dur'][0], M.peso_do_item(it))} de prata" if it['cat'] <= v + O.OFICINA_CONSERTA else ' esta oficina não conserta'
    K = conta_conserto(E, pid, it, pago=True); return f" {K['nao']}" if K['nao'] else f" {O.conserto_pago(it['cat'], K['q'], peso_preco(it))} de prata" + (f" ({K['aviso']})" if K['aviso'] else '')


def diz_conserto(E, pid, it):      # (variedade)
    """o que o conserto desta peça pede hoje e aqui, com a mão dele e pago, pela mesma conta do comando (a oficina e a ficha da peça)"""
    of = oficio_de(it); lid = E['gente'][pid]['lugar']; K = conta_conserto(E, pid, it); Q = conta_conserto(E, pid, it, pago=True); cat = it['cat']
    if K['nao'] and K['nao'] == Q['nao']: return K['nao']
    chave = _materia_conserto(it); pede = 8 if cat == 6 else O.MAO_DA_OBRA[cat] if cat < len(O.MAO_DA_OBRA) else 99; pb = conserto_bloco(E, pid, of)
    eu_pode = False
    if K['nao']: eu = f"você: {K['nao']}"
    elif banca_dele(E, pid, lid, of) is None: eu = f"você: {_sem_banca(E, lid, of)}"
    elif not chave or mao(E['gente'][pid], of) < pede: eu = 'você não tem a mão'
    else: eu_pode = True; eu = f"você, {tantos(math.ceil(K['q'] / pb), 'bloco')} e {math.ceil(K['q'] / O.CONSERTO_MATERIA)} de {_mat(chave)}" + (f' (o remendo: {pb} por bloco)' if pb != O.CONSERTO_BLOCO else '')
    if Q['nao']: pago = Q['nao'] if Q['nao'] == 'esta oficina não conserta' else f"pago: {Q['nao']}"
    elif banca(E, lid, of) is None: pago = f"pago: {_sem_banca(E, lid, of)}"
    else: pago = f"pago, {O.conserto_pago(cat, Q['q'], peso_preco(it))} de prata e {tantos(math.ceil(Q['q'] / O.PAGO_BLOCO), 'bloco')} de espera"
    av = K['aviso'] if eu_pode else Q['aviso'] if pago.startswith('pago, ') else None
    return f'{eu}; {pago}' + (f'; {av}' if av else '')


def _diz_preparos(E, pid): return ' · '.join(f"{k}: {'não há' if v is None else 'até o ' + T.CATS[min(v, len(T.CATS) - 1)]}" for k, v in preparos(E, pid).items())


def ver(E, pid, mesa=False):
    """as linhas da oficina para esta pessoa: o lugar, a mão, o preparo, as obras, a matéria, o que dá para fazer e o que custa. Na `mesa`, o que já se explicou uma vez sai curto (explica.py)"""
    curta = lambda k: mesa and __import__('explica').sabe(E, pid, k)
    p = E['gente'][pid]; l = E['lugares'][p['lugar']]; v = oficina(E, p['lugar']); L = []; itens = E['itens']['itens']
    if estado.fora(E, pid): return [f"**{p['nome']} está fora, {_em(E, estado.fora(E, pid))}:** lá não há bancada."]
    L.append(f"**{l['nome']}:** " + ('não há oficina, e a bigorna de carroça dele serve de bancada (+0): forja, conserta e ajusta com a mão dele (`oficio.py pede ...`).' if v is None and banca_dele(E, pid, p['lugar']) is not None else 'não há oficina (não se forja, não se conserta, não se ajusta aqui).' if v is None else f"{nome_oficina(v)} · conserta, pago, até o {T.CATS[min(v + O.OFICINA_CONSERTA, len(T.CATS) - 1)]}"))      # (variedade)
    maos = []
    for of in ('forja', 'couro'):
        if not (mao(p, of) or bancada(p, of)) and of != 'forja': continue
        sabe = talento.aparece(p, of); g = next((g for g in sorted(O.OFICIO_BLOCOS) if g > mao(p, of)), None)      # (o conserto E) o limiar com o talento que já apareceu (a conta do sobe), até o teto dele
        q = (talento.pede(p, of, O.OFICIO_BLOCOS, g) if sabe else O.OFICIO_BLOCOS[g]) if g is not None else None
        prox = ('o topo' if g is None else f"o talento para em {T.MAESTRIAS[talento.teto(p, of)]}" if q is None
                else f'{T.MAESTRIAS[g]} aos {q}' + (f' e uma obra {FEM[O.FEITO_OBRA[g]]}' if g in O.FEITO_OBRA else ''))
        maos.append(f"{of} {T.MAESTRIAS[mao(p, of)]} ({tantos(bancada(p, of), 'bloco')} de bancada; {prox})")
    L.append('Mão: ' + ' · '.join(maos)); L.append('Preparo (+2 cada, na obra que ele alcança): ' + _diz_preparos(E, pid))
    f = ferramentas(E, pid, 'forja'); vm, vt, fc = valor_ferramentas(E, pid, 'forja')
    lugar = lambda k, nome: (f"{f[k][0]} {_peca(f[k][1])}" + (' (o jogo: martelo e tenaz)' if (f[k][1].get('forma') or 'jogo') == 'jogo' else '') if f[k] else f"nenhum{'a' if k == 'tenaz' else ''} ({nome})")
    if not curta('ferreiro') or f['martelo'] or f['tenaz']: L.append(f"Ferramentas (somam na Lei do Valor): martelo de forja: {lugar('martelo', 'forjar ferramenta martelo CATEGORIA')}, +{vm} · tenaz: {lugar('tenaz', 'forjar ferramenta tenaz CATEGORIA')}, +{vt}" + (_diz_poder(fc) if fc is not None else ''))
    fx = efeitos_em_uso(E, pid, 'forja')
    if _diz_fx(fx): L.append(f"Os efeitos das ferramentas em uso (o mesmo efeito em duas vale o maior; o prumo soma, até {O.PRUMO_MAX}): " + _diz_fx(fx).split(': ', 1)[1])
    rc = (p.get('marca') or {}).get('receita')
    if rc: L.append('A sua receita (a ferramenta que nasce com efeitos escolhe por ela, na hora): ' + ' · '.join(f"{t}: {', '.join(v)}" for t, v in rc.items()))
    por_escolher = [(i, it) for i, it in itens.items() if it.get('dono') == pid and it.get('efeitos_livres')]
    for i, it in por_escolher[:4]:
        L.append(f"Efeitos por escolher em {i} {_peca(it)}: {it['efeitos_livres']}" + (f" ({tantos(it['cheios_livres'], 'cheio')})" if it.get('cheios_livres') else '') + f" (`oficio.py efeito {i}` mostra o que cabe)")
    if len(por_escolher) > 4: L.append(f"... e mais {tantos(len(por_escolher) - 4, 'peça', 'peças')} com efeitos por escolher (a linha das peças mostra todas)")
    for oid, o in obras_de(E, pid).items():
        L.append(f"Obra aberta {oid}: {_nome_obra(E, o)}{_diz_escolha(o.get('quarto'), o.get('capricho'))}, {o['blocos']} de {o['pede']} blocos, {_em(E, o['lugar'])} (`oficio.py continua {oid}`)" + (f" · RUBRA: os dados caíram e esperam por ele (`oficio.py fecha {oid}` fecha como está; " + ('largar agora é o mesmo que fechar' if o['tipo'] in ('leva', 'gravar') else f"largar agora perde a matéria{' e o núcleo' if _fogo_leva(o) else ''}") + ')' if o.get('dados') else ''))      # (variedade)
        L += G.junta('obra.mostra', E, pid, o)      # (variedade)
    mat = {k: n for k, n in p.get('carga', {}).items() if M.le_materia(k)[0] in M.MATERIAS and M.le_materia(k)[1] is not None and n > 0}; na = {o['nucleo']: oid for oid, o in obras_de(E, pid).items() if o.get('nucleo')}; nuc = [f"{i} {it['nome']}" + ('' if T.CATS[it['cat']] in it['nome'] else f" ({T.CATS[it['cat']]})") + (f" (já na obra {na[i]})" if i in na else '') for i, it in itens.items() if it['tipo'] == 'nucleo' and it.get('dono') == pid]      # (a equipe, o jogador de ofício) o que já entrou numa obra não está livre
    if p.get('classe') or p.get('classe2'): import unica_oficio; L += unica_oficio.oficina_a_vista(E, pid)      # (a parte 10) o Olho de Oficina
    if mat or nuc: L.append('Matéria na carga: ' + (_lista(mat) if mat else 'nenhuma') + (' · núcleos: ' + ', '.join(nuc) if nuc else ''))
    if v is None: return L
    if not (mao(p, 'forja') or mao(p, 'couro') or bancada(p, 'forja') or bancada(p, 'couro') or any(M.le_materia(k)[0] not in M.SO_DA_BOTICA for k in mat) or nuc or obras_de(E, pid)):      # (o Dia 310: a MESA cresceu) quem nunca pegou no martelo lê a porta do ofício, e não a tabela dele
        gasta = _gastas(E, pid)      # (variedade)
        if mesa:                                             # (as pequenas coisas) quem não é do ofício lê, na MESA, o lugar e o que dá para pedir: duas linhas
            tem = [k for k in ('martelo', 'tenaz') if f[k]]
            return [L[0] + ' (`oficio.py ver`: a mão, o preparo e as ferramentas)'] + [x for x in L[1:] if not x.startswith(('Mão: ', 'Preparo (', 'Ferramentas ('))] + ([x for x in L if x.startswith('Ferramentas (')] if tem else []) + [
                f"O conserto pago (`oficio.py consertar ITEM pago`): {100 * M.CONSERTO_PONTO:g}% do preço da peça por ponto" + (': ' + ' · '.join(f"{it['nome']} ({i}, {it['dur'][0]}/{it['dur'][1]})" + _paga_diz(E, pid, it, v) for i, it in gasta) if gasta else '')      # (variedade) _paga_diz
                + f" · jornal, {M.SALARIO[O.jornal_grau(mao(p), p.get('grau_oficio', 'diarista'))]} de prata por bloco (hoje: {ato.jornada(E, pid)} de {M.JORNADA}) (`oficio.py jornal N`) · forjar: `oficio.py pede arma espada Comum` diz a matéria e a chance"]
        return L + ['', '**Na bancada**, com a mão de Leigo: `oficio.py pede arma espada Comum` diz a matéria, as quatro partes e a chance de qualquer obra antes de abrir (a prateleira vende a peça pronta) · '
                    + f"o conserto pago (`oficio.py consertar ITEM pago`): {100 * M.CONSERTO_PONTO:g}% do preço da peça por ponto, e um bloco de espera a cada {O.PAGO_BLOCO} pontos ou parte"
                    + (': ' + ' · '.join(f"{it['nome']} ({i}, {it['dur'][0]}/{it['dur'][1]})" + _paga_diz(E, pid, it, v) for i, it in gasta) if gasta else '')      # (variedade) _paga_diz
                    + f" · jornal: {M.SALARIO[O.jornal_grau(mao(p), p.get('grau_oficio', 'diarista'))]} de prata por bloco, até a jornada ({M.JORNADA} blocos pagos por dia; hoje: {ato.jornada(E, pid)}) (`oficio.py jornal N`)"]
    if curta('ferreiro'):                                   # (as pequenas coisas) quem já leu a Lei do Valor lê os quatro dados de hoje, as peças gastas e as ordens
        L.append('Na bancada (`oficio.py ver` mostra a Lei do Valor inteira; `oficio.py pede arma espada Comum`, a matéria e a chance de uma obra). Os quatro dados da obra Comum, hoje: ' + ' · '.join(f"{O.PARTE_NOME[x['parte']]} {_sinal(x['soma'])}" for x in partes_da_obra(E, pid, 0)))
    else: L += ['', '**Na bancada** (bloco pesado; `oficio.py pede ...` diz a matéria, as quatro partes, a chance e as escolhas antes de abrir):',
          '- forjar (a LEI DO VALOR): escolhe-se a peça e a matéria; os blocos vêm dela (' + ', '.join(f'{T.CATS[c]} {O.blocos(c)}' for c in range(M.MATERIA_ATE + 1))
          + (f'); da {FEM[M.MATERIA_ATE + 1]} para cima há duas portas, e basta uma: matéria de nome da categoria (`materia=NOME`) ou um núcleo (`nucleo=ID`) (' if G.vale(E) else f'); do {T.CATS[M.MATERIA_ATE + 1]} para cima, a matéria Rara e um núcleo (') +      # (variedade) as duas portas
           ', '.join(f'{T.CATS[c]} {O.blocos(c)}' for c in range(M.MATERIA_ATE + 1, O.FORJA_ATE + 1)) + ' blocos). '
          + 'Quatro dados: ' + ' · '.join(f"{O.PARTE_NOME[x['parte']]} {_sinal(x['soma'])}" for x in partes_da_obra(E, pid, 0)) + ' (obra Comum, hoje). '
          + 'A soma dá a categoria (' + ' · '.join(f'{T.CATS[c]} {O.VALOR_CD[c]}' for c in range(len(O.VALOR_CD))) + f'), até o teto (' + (f'com matéria de nome, da {FEM[M.MATERIA_ATE + 1]} para cima, a categoria dela, e acima disso só com um núcleo no fogo; sem uma nem outro, ' if G.vale(E) else 'sem núcleo, ') +      # (variedade)
           (f'a da matéria: subir uma pede a mão de {T.MAESTRIAS[O.PORTA_DEGRAU]}' if mao(p, 'forja') < O.PORTA_DEGRAU else f'uma acima da matéria e nunca acima do {T.CATS[M.MATERIA_ATE]}') + f'); abaixo de {O.VALOR_CD[0]}, a matéria se perde.']      # (a revisão do Dia 310) a quem não tem a mão de Treinado a mesa não promete "uma acima da matéria" (a porta do degrau); a frase é curta: a linha vai à MESA, que tem teto de tamanho
    gastas = _gastas(E, pid); todas_ = sum(1 for it in itens.values() if _gasta(E, pid, it))      # (variedade)
    for i, it in gastas:      # (variedade)
        if G.vale(E): L.append(f"- consertar {it['nome']} ({i}, {it['dur'][0]}/{it['dur'][1]}): {diz_conserto(E, pid, it)}"); continue      # (variedade)
        q = it['dur'][1] - it['dur'][0]; of = oficio_de(it); chave = _materia_conserto(it); pode = chave and it['cat'] < len(O.MAO_DA_OBRA) and mao(p, of) >= O.MAO_DA_OBRA[it['cat']]
        pb = conserto_bloco(E, pid, of); eu_txt = f"você, {tantos(math.ceil(q / pb), 'bloco')} e {math.ceil(q / O.CONSERTO_MATERIA)} de {_mat(chave)}" + (' (o remendo: 8 por bloco)' if pb != O.CONSERTO_BLOCO else '') if pode else 'você não tem a mão'
        pago = f"pago, {O.conserto_pago(it['cat'], q, M.peso_do_item(it))} de prata e {tantos(math.ceil(q / O.PAGO_BLOCO), 'bloco')} de espera" if it['cat'] <= v + O.OFICINA_CONSERTA else 'esta oficina não conserta'
        L.append(f"- consertar {it['nome']} ({i}, {it['dur'][0]}/{it['dur'][1]}): {eu_txt}; {pago}")
    if todas_ > len(gastas): L.append(f"- ... e mais {tantos(todas_ - len(gastas), 'peça gasta', 'peças gastas')}")      # (variedade) todas_
    if curta('ferreiro'):
        return L + [f"Outras ordens: `oficio.py forjar arma espada Comum` · `consertar ITEM` (ou `consertar ITEM pago`) · " + (f'`ajustar ITEM` (grau {O.ajuste_grau(mao(p))}) · ' if O.ajuste_grau(mao(p)) else '') + f"`jornal N`, {M.SALARIO[O.jornal_grau(mao(p), p.get('grau_oficio', 'diarista'))]} de prata por bloco (hoje: {ato.jornada(E, pid)} de {M.JORNADA})"]
    L.append(f"- o conserto pago (`oficio.py consertar ITEM pago`): {100 * M.CONSERTO_PONTO:g}% do preço da peça por ponto, em prata inteira (arredonda para cima: um ponto de uma espada Comum custa {O.conserto_pago(0, 1)} de prata), "
             f"e um bloco de espera por peça (a cada {O.PAGO_BLOCO} pontos ou parte): mandar consertar quatro peças leva quatro blocos")
    g = O.ajuste_grau(mao(p)); medida = bool(fx.get('mao_de_medida'))
    L.append('- ajustar (sob medida): ' + (f'grau {g}; de {ajuste_blocos(E, pid, 0)} (Comum) a {ajuste_blocos(E, pid, O.FORJA_ATE)} blocos ({T.CATS[O.FORJA_ATE]}) e um teste contra {O.AJUSTE_BASE} + {O.TESTE_CAT} por categoria'
                                         + (f' (a mão de medida da sua ferramenta: metade dos blocos, para cima, e +{O.MEDIDA_TESTE} no teste)' if medida else '') if g else f'pede mão de {T.MAESTRIAS[2]}'))
    L.append(f"- jornal: {M.SALARIO[O.jornal_grau(mao(p), p.get('grau_oficio', 'diarista'))]} de prata por bloco de bancada a serviço da oficina (paga-se pelo que a mão vale: {O.jornal_grau(mao(p), p.get('grau_oficio', 'diarista'))}), até a jornada ({M.JORNADA} blocos pagos por dia; hoje: {ato.jornada(E, pid)}) (`oficio.py jornal N`)")
    return L


def mesa(E):
    """as linhas do ofício para a MESA.md"""
    pid = estado.eu(E)
    if not pid: return []
    if estado.fora(E, pid): return []                        # quem está no ermo não tem bancada à frente: a MESA não a mostra
    return ['## A oficina'] + ver(E, pid, mesa=True)


# ---------- a linha de comando ----------
def recusa_diz(main):      # (variedade)
    """(variedade) o `main` de um comando: a recusa que sai antes de gravar diz sempre que nada mudou, venha de que função vier. Se o comando já gravou alguma coisa, a frase fica como veio"""
    import functools
    import os
    marca = lambda: (lambda a: os.stat(a).st_mtime_ns if os.path.exists(a) else None)(os.path.join(estado.pasta(), 'relogio.json'))
    @functools.wraps(main)
    def g(*a, **k):
        antes = marca()
        try: return main(*a, **k)
        except SystemExit as x:
            if isinstance(x.code, str) and x.code and 'ada mudou' not in x.code and antes is not None and marca() == antes and G.vale(estado.carrega()): x.code = x.code.rstrip() + ('' if x.code.rstrip().endswith(('.', '!', '?')) else '.') + ' Nada mudou.'; x.args = (x.code,)
            raise
    return g


AJUDA_MAIS = """
  A obra com matéria de nome (no `pede` e no `forjar`):
    materia=NOME [trato=a|b|meu]     a matéria de nome da categoria, e o jeito de a tratar
    reforca=ITEM [troca=materia|nucleo]     sobe a peça que você já tem: nome, matéria, núcleo e história seguem (no `pede`, diz o que fica e o que entra); troca= só quando a obra não abre sem tirar um deles
    nucleo=ID [assenta=no-fogo|frio|na-mao] [com=PESSOA]     o núcleo, como ele assenta, e quem o segura (na-mao; a peça é de quem a forja)
  A obra em curso:
    escolhe OBRA a|b|pressa          responde o que a obra perguntou
    continua OBRA com=ID             a mão do núcleo que morreu, partiu ou recusou passa a outra pessoa
    continua OBRA assenta=frio       ou o núcleo passa a entrar a frio
  Depois dela:
    falha [OBRA|ITEM] [ATO]          o que uma obra falhada deixou, e o que se faz
    jeito MATERIAL "NOME" [bens=X,Y] escreve o seu próprio jeito de uma matéria"""


@recusa_diz      # (variedade)
@G.na_tela      # (variedade)
def main(a=None):
    a = sys.argv[1:] if a is None else list(a)
    if not a: print(__doc__); return
    op = dict(x.split('=', 1) for x in a if '=' in x); pos = [x for x in a if '=' not in x]
    cmds = ('ver', 'pede', 'forjar', 'continua', 'larga', 'consertar', 'ajustar', 'jornal', 'preparo', 'oficina', 'efeito', 'receita', 'fecha', 'batiza', 'entrega', 'escolhe', 'falha', 'jeito') + tuple(__import__('unica_oficio').ORDENS_OFICIO)
    if pos and pos[0] not in cmds + ('ajuda', '-h', '--help') and G.vale(estado.carrega()): sys.exit(f'comando desconhecido: "{pos[0]}" (os que há: {", ".join(cmds)}). Nada mudou.')      # (variedade)
    if not pos or pos[0] not in cmds:
        print(__doc__)
        if G.vale(estado.carrega()): print(AJUDA_MAIS)      # (variedade)
        return
    pos = __import__('sombra').palavras('oficio', pos, op)      # (o que sobra) a palavra e a opção que o comando não conhece recusam aqui: tabelas_palavras.py
    if pos[0] == 'jornal' and (len(pos) < 2 or not pos[1].isdigit() or int(pos[1]) < 1):       # uma frase por erro, em vez do uso inteiro
        sys.exit("diga quantos blocos de jornal, em número inteiro (1 ou mais): `python3 oficio.py jornal 2`" + (f' (veio "{pos[1]}")' if len(pos) > 1 else '') + '. Um bloco são 4 horas.')
    E = estado.carrega(); pid = op.get('quem') or estado.eu(E)
    if pid not in E['gente']: sys.exit(estado.falta_pessoa(pid))
    inteiro = lambda k: int(op[k]) if op.get(k, '').isdigit() else sys.exit(f'{k}= pede um número inteiro, de zero para cima (veio "{op[k]}")') if k in op else None
    def peca(i):      # (variedade) materia=, trato=, com=, nucleo=, assenta=, tipo=...
        da = __import__('forja_alta').na_peca if G.vale(E) else getattr(estado.da_etapa('materiais'), 'na_peca', None); x = _peca_dita(i); x = da(E, pid, x, op) if da else x; av_ = estado.da_etapa('armas_var'); return av_.na_peca(E, pid, x, op) if av_ else x
    def _peca_dita(i):      # (variedade)
        if pos[i:i + 1] and pos[i] in T.FAMILIAS and pos[i] not in FORJA: pos.insert(i, 'arma')      # (a equipe, o jogador de ofício) "espada Comum" é "arma espada Comum": é assim que a MESA o escreve
        if pos[i:i + 1] and pos[i] in ('elmo', *O.MATERIA_ARMADURA):      # (o jogador de ofício) e "elmo Comum", "elmo de couro Comum" e "malha Comum" são a armadura: assim a MESA e a loja os chamam
            elmo = pos[i] == 'elmo'; r = [x for x in pos[i + elmo:] if x != 'de']; mt = r.pop(0) if r and r[0] in O.MATERIA_ARMADURA else 'malha'; pos[i:] = ['armadura', mt] + r
            if elmo: op.setdefault('cobre', 'cabeça')
        tipo = pos[i] if len(pos) > i else sys.exit('diga o que forjar: arma FAMILIA CATEGORIA, armadura MATERIAL CATEGORIA, escudo CATEGORIA ou gazua CATEGORIA. Veja o uso: python3 oficio.py')
        if tipo in SEM_FAMILIA: fam = None; resto = pos[i + 1:]
        else: fam = pos[i + 1] if len(pos) > i + 1 else None; resto = pos[i + 2:]
        if tipo in FORJA and not resto: sys.exit('falta a categoria da peça. Veja o uso: python3 oficio.py')
        resto = resto or [0]; __import__('sombra').sobrou('oficio', resto[2:], f'{pos[0]} PEÇA CATEGORIA [EFEITO]')
        return molde(tipo, resto[0], resto[1] if len(resto) > 1 else None, familia=fam if tipo == 'arma' else None, material=fam if tipo == 'armadura' else None,
                     cobre=op['cobre'].split(',') if op.get('cobre') else None, forma=fam if tipo == 'foco' else None, talhe=talhe_de(tipo), oficio=fam if tipo == 'ferramenta' else None)
    def talhe_de(tipo):
        """o talhe da armadura que se forja: o dito (talhe=miúdo), ou o do corpo de quem vai vesti-la (para=ID; etapa 4b)"""
        if 'para' not in op or tipo != 'armadura': return op.get('talhe')
        q = E['gente'].get(op['para']) or sys.exit(f'não há a pessoa "{op["para"]}" (para= diz para quem é a armadura)')
        c = estado.corpo_de(q); return None if c == 'gente' else c
    falta = lambda o_que, exemplo: sys.exit(f'{o_que}: `python3 oficio.py {exemplo}`')
    if pos[0] == 'ver': print('\n'.join(ver(E, pid))); return
    if pos[0] in ('escolhe', 'falha', 'jeito'):      # (variedade) a obra que pergunta, o que a falhada deixou, o jeito próprio
        fa_ = __import__('forja_alta')
        out = fa_.c_escolhe(E, pid, pos[1:]) if pos[0] == 'escolhe' else fa_.c_falha(E, pid, pos[1:]) if pos[0] == 'falha' else fa_.c_jeito(E, pid, pos[1:], op)
        estado.grava(E); print(out); return
    import unica_oficio; un = None; unica_oficio.ato_abre(E, pid)      # (a etapa 310, a parte 10) as únicas ditas ao abrir a obra (rebite, firme, dente=lobo...), e as ordens delas na bancada
    if pos[0] in ('pede', 'forjar'): __import__('bancada').fogo_fora(op, forja=pos[1:2] != ['foco'])      # (a bancada inteira) o fogo brando é da botica e das pedras
    if pos[0] in ('pede', 'forjar'): un, pos = unica_oficio.ditas(E, pid, pos, op); un = un or None
    if pos[0] == 'pede': print(pede(E, pid, peca(1), quarto=op.get('quarto'), capricho=op.get('capricho'), un=un, molde=op.get('molde'), reforca=op.get('reforca'))); return
    if pos[0] == 'fecha': out = fecha(E, pid, pos[1] if len(pos) > 1 else None)['texto']
    elif pos[0] == 'batiza': import bancada; out = bancada.batiza(E, pid, pos[1] if len(pos) > 1 else falta('diga a peça e o nome', 'batiza i0007 "Dente do Brejo"'), ' '.join(pos[2:]))      # (a bancada inteira)
    elif pos[0] == 'entrega' and 'entrega' not in unica_oficio.ORDENS_OFICIO: import encomendas; out = encomendas.entrega(E, pid, ' '.join(pos[1:]) or None)      # (a bancada inteira) a encomenda com história
    elif pos[0] in unica_oficio.ORDENS_OFICIO: out = unica_oficio.ordem(E, pid, 'oficio', pos, op)
    elif pos[0] == 'forjar': out = forjar(E, pid, peca(1), blocos=inteiro('blocos'), nucleo=op.get('nucleo'), molde=op.get('molde'), rancor=op.get('rancor'), reforca=op.get('reforca'), quarto=op.get('quarto'), capricho=op.get('capricho'), un=un)['texto']
    elif pos[0] == 'continua':
        oid_ = next((x for x in pos[1:] if x != 'vigilia'), None); antes_ = ''
        if 'com' in op or 'assenta' in op:      # (variedade) a obra na mão do dono que perdeu a mão: outra pessoa, ou a frio
            antes_ = __import__('forja_alta').muda_mao(E, pid, oid_, op) + '\n'; estado.grava(E)
        out = antes_ + continua(E, pid, oid_, blocos=inteiro('blocos') if 'blocos' in op or not antes_ else 0, vigilia='vigilia' in pos[1:], junto=op.get('junto'))['texto']
    elif pos[0] == 'larga': out = larga(E, pid, pos[1] if len(pos) > 1 else falta('diga qual obra largar (o id dela: `oficio.py ver` mostra)', 'larga o0001'))['texto']
    elif pos[0] == 'consertar' and 'pedra' in pos[2:]: out = unica_oficio.ordem(E, pid, 'oficio', ['pedra'] + pos[1:2], op)
    elif pos[0] == 'consertar': out = consertar(E, pid, pos[1] if len(pos) > 1 else falta('diga qual peça consertar (o id dela)', 'consertar i0007 pago'), pontos=inteiro('pontos'), pago='pago' in pos[2:], junto=op.get('junto'))['texto']
    elif pos[0] == 'ajustar': out = ajustar(E, pid, pos[1] if len(pos) > 1 else falta('diga qual peça ajustar (o id dela)', 'ajustar i0007'), para=op.get('para'), blocos=inteiro('blocos'), troca=op.get('troca'))['texto']
    elif pos[0] == 'jornal': out = jornal(E, pid, int(pos[1]), oficio=op.get('oficio', 'forja'), junto=op.get('junto'))['texto']
    elif pos[0] == 'efeito':
        if len(pos) < 2: falta('diga a peça (e o efeito; sem efeito, a lista do que cabe)', 'efeito i0007 prumo cheio')
        if 'valor' in op: sys.exit('valor= era do efeito de luta de antes (o devolve fixo): o número do efeito sai da categoria da peça (com `cheio`, da de cima): tire o valor=')
        resto = [x for x in pos[2:] if x not in ('cheio', 'emprestado', 'perde', 'vidro')]
        if len(pos) < 3 or not resto: print(efeito(E, pid, pos[1])); return            # a lista do que cabe: só olha, não grava
        out = efeito(E, pid, pos[1], resto[0], cheio='cheio' in pos[2:], emprestado='emprestado' in pos[2:], perde='perde' in pos[2:], contra=op.get('contra'), vidro='vidro' in pos[2:])
    elif pos[0] == 'receita':
        if len(pos) < 2: print(receita(E, pid)); return                                 # mostra as receitas: só olha
        out = receita(E, pid, pos[1], pos[2] if len(pos) > 2 else None)
    elif pos[0] == 'preparo':
        if len(pos) < 3: falta('diga qual preparo (receita, ajudante, fogo ou bigorna) e até que categoria ele serve (ou "nada")', 'preparo fogo Raro "como foi ganho"')
        out = ganha_preparo(E, pos[1], None if pos[2] == 'nada' else pos[2], pid=pid, como=pos[3] if len(pos) > 3 else '', oficio=op.get('oficio', 'forja'))
    else:                                                   # oficina
        if len(pos) < 2 or not (pos[1] == 'nada' or pos[1].isdigit()): falta(f'diga o nível da oficina, de 0 ({O.OFICINAS[0]}) a {len(O.OFICINAS) - 1} ({O.OFICINAS[-1]}), ou "nada"', 'oficina 1 "como foi"')
        out = poe_oficina(E, E['gente'][pid]['lugar'], None if pos[1] == 'nada' else int(pos[1]), como=pos[2] if len(pos) > 2 else '')
    out = unica_oficio.ato_fecha(E, pid, out)               # (a parte 10) o remate do trio
    estado.grava(E)                                         # grava ANTES de falar: a saída cortada não perde o que o dado rolou
    print(out)
    print(ato.ultima_linha(E, pid))


if __name__ == '__main__':
    __import__('ganchos').tela_inteira()      # (variedade)
    import signal; hasattr(signal, 'SIGPIPE') and signal.signal(signal.SIGPIPE, signal.SIG_DFL)      # a saída cortada (`| head`) acaba o comando calada, sem erro de programa: tudo já foi gravado antes de falar
    if __import__('encomendas').comando(): sys.exit()      # (a bancada inteira) `entrega`: a encomenda com história que ele aceitou; sem ela, a linha de baixo (a encomenda das únicas usa a mesma palavra)
    if __import__('unica_gente').comando('oficio'): sys.exit()      # (a etapa 310, a parte 10) a ordem de uma única da gente
    main()
