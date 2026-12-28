"""tabelas_oficio.py — MOTOR 10: TODOS os números do ofício (forjar, consertar, ajustar) num lugar só.

Os números do mundo moram no tabelas_mundo.py; os da luta e dos itens, no tabelas.py. Mudar o ofício é mudar esta página
e rodar `provas_oficio.py` (ou `provas_mundo.py`, que o chama).
"""
import math
import tabelas as T
import tabelas_mundo as M

# ---------- a obra (forjar) ----------
FORJA_ATE = 5               # forja-se até o Lendário (o índice da categoria); acima disso, ninguém forja ainda
def blocos(cat): return 3 ** cat                # blocos PESADOS de bancada: Comum 1, Incomum 3, Raro 9, Épico 27, Único 81, Lendário 243
TESTE_BASE = 28             # O TESTE DE PASSAR (o encanto, a alquimia, a gravação, o ajuste): 2d20 + maestria do ofício + o atributo ÷ 10 + a bancada + o preparo, contra isto...
TESTE_CAT = 6               # ... mais isto por categoria
def contra(cat): return TESTE_BASE + TESTE_CAT * cat
def bonus_teste(a): return int(a) // 10     # o bônus do atributo no teste de passar da bancada: a régua dele (÷ 10, sem dado do atributo), ligado ou não o peso novo (tabelas.PESO_NOVO): a CD de cima é medida com ela
INTEL_LEVA = (-2, 5)        # o que a Inteligência soma na leva da alquimia: (Inteligência − 50) ÷ 10, entre isto e isto
def intel_leva(a): return max(INTEL_LEVA[0], min(INTEL_LEVA[1], (int(a) - 50) // 10))      # pela régua da bancada, como a Afinidade: com a do peso novo (÷ 5) ela pesaria o dobro do atributo do ofício, contra uma CD que não mudou
POR_POUCO = 5               # falhar por MENOS disto: a peça sai uma categoria abaixo. Por isto ou mais: a matéria some (o núcleo também)
TOSCA = 0.5                 # abaixo do Comum não há categoria: o Comum que falha por pouco sai TOSCO (nasce com esta fração da durabilidade)

# ---------- a oficina do lugar (lugar.oficina, de 0 a 4; lugar sem o campo não tem oficina) ----------
OFICINAS = ['bancada', 'forja de vila', 'forja de cidade', 'grande forja', 'forja mestra']      # o nível soma no teste (0 a 4)
OFICINA_CONSERTA = 1        # o ferreiro do lugar conserta (pago) até a categoria nível + isto: a forja de vila, até o Raro

# ---------- o preparo (cada um vale +2; até +8) ----------
# cada preparo é uma marca com ALCANCE: o índice da categoria mais alta a que ele serve (0 Comum ... 5 Lendário). Só soma na obra que ele alcança.
# os dois da pessoa moram em pessoa.marca; os dois do lugar, em lugar.preparo
PREPAROS = dict(receita=('pessoa', 'prep_receita'), ajudante=('pessoa', 'prep_ajudante'), fogo=('lugar', 'fogo'), bigorna=('lugar', 'bigorna'))
PREPARO_CADA = 2
PREPARO_MAX = 8

# ---------- a maestria do ofício (forja, couro): sobe por blocos de bancada, como a das armas ----------
OFICIO_BLOCOS = {2: 50, 4: 150, 6: 375, 8: 1000}        # blocos de bancada (forjar, consertar, ajustar, jornal) para cada grau
FEITO_OBRA = {6: 3, 8: 4}   # de Mestre para cima, além dos blocos, um FEITO: uma obra nascida desta categoria ou melhor (Mestre: Épico; Lendário: Único)
MAO_DA_OBRA = [0, 0, 2, 4, 6, 8]    # a mão que a obra pede, por categoria (Comum e Incomum: Leigo; Raro: Iniciante; Épico: Treinado; Único: Mestre; Lendário: Lendário)
                                    # para FORJAR é conselho, não tranca (abaixo dela a conta quase não fecha); para CONSERTAR sozinho, é o que se pede

# ---------- a matéria de cada peça (na categoria da obra; do Épico para cima, matéria Rara mais um núcleo da categoria) ----------
MATERIA_ARMA = M.MATERIA_ARMA                   # adaga 1 de metal ... montante 5 (tabelas_mundo: o mercado tira o preço da arma da mesma tabela); as mãos ("punho") não se forjam
MATERIA_ARMADURA = dict(couro=('couro', 1), malha=('metal', 1), placa=('metal', 2))     # a matéria, e quanto por ponto de corpo coberto
PARTE_PESO = M.PARTE_PESO                                                               # cabeça 1, tronco 2, braços 1, pernas 1 (tabelas_mundo: o mercado usa o mesmo peso no preço)
MATERIA_ESCUDO = M.MATERIA_ESCUDO                                                       # 2 de madeira e 1 de metal (tabelas_mundo)
OFICIO_COURO = ('couro',)   # as armaduras deste material são do ofício "couro"; todo o resto é da "forja"
PECAS_ENCANTO = ('foco', 'amuleto')     # (etapa da magia) o foco e o amuleto se fazem no ofício do ENCANTO, na mesa de runas, com os blocos, o teste e a falha da forja
PECAS_LADINO = ('gazua',)   # (etapa 4b) a GAZUA se forja na oficina, como a adaga: 1 de metal da categoria (tabelas_mundo.MATERIA_GAZUA), os blocos, o teste e a falha da forja;
                            # do Épico para cima, matéria Rara e um núcleo (a lei da forja). Conserta-se na bancada como as outras peças. A chave não se forja
TALHES = (None, 'miúdo')    # (etapa 4b) a armadura se forja para um corpo: de gente (sem talhe) ou miúda (o pequenino e o gnomo: `forjar armadura ... talhe=miúdo`); a matéria é a mesma

# ---------- A LEI DO VALOR EM QUATRO PARTES (decisão do jogador, Dia 310: a forja de matéria, processo, técnica e acaso, onde tudo o que ele sobe conta) ----------
# Na FORJA e no COURO a categoria da peça NÃO SE ESCOLHE: escolhe-se a peça e o que entra nela (a matéria da categoria dita; do Épico para cima, a matéria Rara e um
# núcleo da categoria). A obra rola QUATRO dados, um por parte, cada um 1d20 que rola de novo no 20 e soma; cada parte soma o dado dela, os DOIS ATRIBUTOS dela, a MÃO
# (a maestria, 0 a 8, em cada uma das quatro) e o que é dela (a matéria, o fogo, a ferramenta...). O TOTAL é a soma das quatro. A peça sai na MAIOR categoria cuja CD o
# total alcança, até o TETO; abaixo da CD do Comum, a matéria se perde. O encanto (o foco e o amuleto), a alquimia, a gravação e o ajuste seguem com a categoria escolhida
# e o teste de passar (7.3 a 7.6). Os números foram medidos pela conta exata (projeto/etapa_310/DESENHO.md, seção 1; as metas: provas_oficio, Q1 e Q2).
VALOR_OFICIOS = ('forja', 'couro')
PARTE_BASE, PARTE_MEIO, PARTE_PASSO, PARTE_ATE = 5, 50, 5, 100      # o bônus de um atributo na obra: 5 com 50, e mais (ou menos) 1 a cada 5 pontos (100: +15). Régua própria da obra: não olha o peso novo (tabelas.PESO_NOVO)
def bonus_parte(a): return PARTE_BASE + (min(PARTE_ATE, int(a)) - PARTE_MEIO) // PARTE_PASSO
PARTES = ('materia', 'processo', 'tecnica')         # as três de toda obra; a QUARTA é a que quem forja escolhe ao abrir (QUARTOS)
QUARTOS = ('acaso', 'paciencia')
PARTE_NOME = dict(materia='MATÉRIA', processo='PROCESSO', tecnica='TÉCNICA', acaso='ACASO', paciencia='PACIÊNCIA')
PARTE_ATRIBUTOS = dict(materia=('Percepção', 'Inteligência'), processo=('Vigor', 'Sabedoria'), tecnica=('Força', 'Agilidade'), acaso=('Sorte', 'Sorte'), paciencia=('Vontade', 'Vontade'))
PARTE_NUCLEO = ('Afinidade', 'Sabedoria')           # o PROCESSO da obra com núcleo: o núcleo se acorda, não se malha
PARTE_COURO = ('Agilidade', 'Agilidade')            # a TÉCNICA do couro: a faca e a sovela são mão leve
PREPARO_DA_PARTE = dict(receita='materia', fogo='processo', bigorna='tecnica', ajudante='quarto')      # onde soma cada um dos quatro preparos (+2)
def atributos_da_parte(parte, oficio='forja', cat=0):
    """os dois atributos de uma parte da obra, pelo ofício e pela matéria (com núcleo, o processo é outro). Quando os dois são o mesmo, ele vale dobrado"""
    if parte == 'tecnica' and oficio == 'couro': return PARTE_COURO
    if parte == 'processo' and pede_nucleo(cat): return PARTE_NUCLEO
    return PARTE_ATRIBUTOS[parte]
# AS ESCOLHAS DE QUEM FORJA (ditas ao abrir a obra e guardadas nela). O QUARTO: o ACASO (a Sorte; o 20 dele vale dois efeitos) ou a PACIÊNCIA (a Vontade; o dado dela não
# explode, e nem o 1 nem o 20 dele pesam). O CAPRICHO: uma parte rola duas vezes e fica a melhor. A paciência e o capricho custam tempo: METADE a mais dos blocos cada um.
ACASO_VINTE = 2
TEMPO_A_MAIS = 0.5
def blocos_a_mais(cat): return max(1, math.ceil(blocos(cat) * TEMPO_A_MAIS))      # quantos blocos custa cada uma das duas escolhas (para cima, no mínimo 1)
def blocos_da_obra(cat, quarto='acaso', capricho=None): return blocos(cat) + blocos_a_mais(cat) * ((quarto == 'paciencia') + bool(capricho))
VALOR_CD = [80, 120, 160, 204, 260, 324]     # Comum, Incomum, Raro, Épico, Único, Lendário (os quatro dados dão 44 em média, com desvio de 14)
LENDARIA_ATE = 0.90                          # O TETO DA LENDÁRIA (a revisão do Dia 310): o dado conta sempre. Nenhuma obra de teto Lendário passa desta chance de sair Lendária, seja de quem for:
                                             # o que a pessoa soma acima da maior soma que cabe aqui não conta naquela obra (oficio.soma_da_lendaria; +296 sem capricho e +292 com ele: os
                                             # quatro dados têm de dar 28, ou 32). Sem ele o anão com tudo no máximo (+304) tirava a Lendária em 97% (99% com o capricho). As outras categorias não têm teto.
                                             # É o teto da conta dos QUATRO DADOS: as únicas da peça rubra agem depois deles (unica_oficio.DADOS), por cima, e a mesa diz de quanto para quanto
VALOR_MATERIA = [0, 20, 40]                  # a matéria: Comum, Incomum, Rara
VALOR_NUCLEO = {3: 20, 4: 40, 5: 60}         # o núcleo, somado à matéria Rara que a obra leva: a obra inteira vale 60, 80, 100
VALOR_MARTELO = [1, 3, 5, 7, 9, 11]          # o martelo de forja, pela categoria dele (1 + 2 por categoria)
VALOR_TENAZ = [1, 3, 5, 7, 9, 11]            # a tenaz: a mesma tabela
VALOR_AFINADA = 1                            # a ferramenta de obra-prima (afinada) soma mais isto, uma vez só por obra
TETO_ACIMA = 1                               # sem núcleo, a peça sobe no máximo tanto acima da matéria, e nunca acima do Raro; com núcleo, até a categoria dele
PORTA_DEGRAU = 4                             # A PORTA DO DEGRAU: subir acima da matéria pede mão de Treinado (maestria 4); Leigo e Iniciante param na categoria da matéria
def teto(cat, maestria=None, ferramenta_cat=None):
    """o teto da obra: com núcleo, a categoria dele (e uma acima, com ferramenta Lendária); sem núcleo, a matéria + 1 (nunca acima do Raro), e a matéria só, sem a mão de Treinado"""
    if cat > M.MATERIA_ATE: return min(cat + (1 if (ferramenta_cat or -1) >= ACIMA_DO_FERRO else 0), FORJA_ATE)
    if maestria is not None and maestria < PORTA_DEGRAU: return cat
    return min(cat + TETO_ACIMA, M.MATERIA_ATE)
def cat_do_total(total, teto_):
    """a maior categoria cuja CD o total alcança, até o teto; None: abaixo da CD do Comum (a matéria se perde)"""
    k = None
    for c in range(min(teto_, len(VALOR_CD) - 1) + 1):
        if total >= VALOR_CD[c]: k = c
    return k
# OS DADOS ESPECIAIS (as faces de partida dos quatro dados; o da paciência não conta): cada 20 da cadeia dá +1 efeito (o do acaso, ACASO_VINTE), somado aos da FAIXA, abaixo,
# até o teto de efeitos da categoria. UM abrindo em 1: um efeito a menos. DOIS abrindo em 1: a peça sai uma categoria abaixo do que o total deu (a Comum, tosca), e a faixa
# fica (o 1 tira a categoria, não os efeitos). TRÊS ou mais: a matéria e o núcleo se perdem, qualquer que seja o total. DOIS ou mais abrindo em 20: a OBRA-PRIMA, a peça sobe
# uma categoria se o teto deixa, e a faixa fica; no teto, +1 efeito, que pode passar do teto de efeitos. Dois 1 e dois 20 na mesma obra: um apaga o outro.
# A peça salva pela ferramenta (a Rara e a Épica, abaixo) sai sem efeito.
UNS_TIRA, UNS_CAI, UNS_PERDE = 1, 2, 3
VINTES_PRIMA = 2
# OS PODERES DAS FERRAMENTAS (a maior das duas; os de cima trazem os de baixo): Rara, a matéria não se perde se o total ficou a VALOR_SEGURA ou menos abaixo da CD do Comum
# (sai Comum, tosca; não vale contra os três 1); Épica, a matéria nunca se perde, nem nos três 1; Única, o QUASE (+1 efeito quando faltou QUASE_JANELA ou menos para a CD
# de cima e ela podia ser alcançada, isto é, abaixo do teto; com ou sem dado especial); Lendária, ACIMA DO FERRO (na obra com núcleo, o teto sobe uma categoria).
VALOR_SEGURA = 8
QUASE_JANELA = 9

# ---------- AS FERRAMENTAS DO OFÍCIO e A OBRA-PRIMA (a etapa dos efeitos, parte 1) ----------
# A FERRAMENTA é uma peça do Livro de Itens (tipo "ferramenta"), de um ofício: o JOGO DE FORJA (o martelo de forja e a tenaz) serve à forja; o JOGO DE COURO (a faca e a
# sovela), ao couro. Forja-se na oficina, como a adaga: a matéria, os blocos (3^k), o teste e a falha da forja; do Épico para cima, matéria Rara e um núcleo.
# Quem tem a ferramenta (dono, inteira) soma o BÔNUS dela no teste do ofício (forjar e ajustar), FORA do teto do preparo; vale a melhor que a pessoa tiver.
PECAS_FERRAMENTA = ('ferramenta',)
FERRAMENTA_OFICIOS = ('forja', 'couro')
# A LEI DO VALOR separa o MARTELO DE FORJA e a TENAZ (cada um soma: VALOR_MARTELO, VALOR_TENAZ); o JOGO (o par de uma vez) vale pelos dois. A chave da matéria: a forma
# (martelo, tenaz) ou o ofício do jogo (forja, couro).
MATERIA_FERRAMENTA = dict(martelo={'metal': 2, 'madeira': 1}, tenaz={'metal': 1, 'madeira': 1}, forja={'metal': 3, 'madeira': 2}, couro={'metal': 1, 'couro': 1},
                          picareta={'metal': 2, 'madeira': 1}, serrote={'metal': 2, 'madeira': 1}, foice={'metal': 2, 'madeira': 1})      # (o Dia 402) as de coleta: a mesma matéria do martelo de forja
NOME_FERRAMENTA = dict(martelo='martelo de forja', tenaz='tenaz', forja='jogo de forja', couro='jogo de couro', picareta='picareta', serrote='serrote', foice='foice')
# (o jogador, Dia 402; REGRAS 38.8) A FERRAMENTA DE COLETA: forja-se como o martelo de forja, e soma no teste da coleta de quem a leva (caca.ferramenta_coleta), só na matéria dela
FERRAMENTA_COLETA = dict(picareta='metal', serrote='madeira', foice='erva')
VALOR_COLETA = [1, 3, 5, 7, 9, 11, 13]     # da Comum à Mítica (as quatro de cima: o jogador, Dia 424, "2a"); a Primordial segue a Mítica
FERRAMENTA_FORMAS = ('martelo', 'tenaz', 'jogo') + tuple(FERRAMENTA_COLETA)        # o jogo de forja e o de couro (da parte 1) valem pelo martelo e pela tenaz juntos
def chave_ferramenta(forma, oficio): return forma if forma in ('martelo', 'tenaz') or forma in FERRAMENTA_COLETA else oficio
def bonus_ferramenta(t, k):
    """o bônus de uma ferramenta de categoria t numa obra de categoria k: 1 + t (Comum +1 ... Lendária +6) na obra da categoria dela ou abaixo; na obra uma acima, +1; acima disso, nada"""
    return 1 + t if t >= k else 1 if t == k - 1 else 0
# OS PODERES DA FERRAMENTA, pela categoria dela (os de cima trazem os de baixo). Na FORJA e no COURO (a Lei do Valor) eles valem como está escrito acima, na LEI DO VALOR
# (a Rara segura a matéria a VALOR_SEGURA, a Épica nunca a perde, a Única dá o QUASE, a Lendária sobe o teto da obra com núcleo: REGRAS 7.14); os números de baixo são
# os da regra da categoria escolhida, que SÓ O ENCANTO (o foco e o amuleto, no teste de passar) ainda segue:
POR_POUCO_RARA = 8          # (só o encanto, que segue no teste de passar) Rara ou melhor: a matéria só some se a obra falhar por isto ou mais
NADA_SE_PERDE = 3           # Épica ou melhor: a matéria nunca some (na Lei do Valor: nem nos três 1; a peça sai Comum, tosca, sem efeito); no encanto, a obra que falha feio sai uma abaixo
OBRA_PRIMA_FACIL = 4        # Única ou melhor: na Lei do Valor, o QUASE (QUASE_JANELA); (só o encanto) os degraus da obra-prima descem OBRA_PRIMA_DESCE
ACIMA_DO_FERRO = 5          # Lendária: na Lei do Valor, o teto da obra com núcleo sobe uma categoria (teto()); (só o encanto) a peça que passa por ACIMA_MARGEM nasce uma acima
ACIMA_MARGEM = 25
# A OBRA-PRIMA DO ENCANTO (só o encanto, que segue no teste de passar): a peça que PASSA por OBRA_PRIMA[i] ou mais ganha i+1 efeitos, até o teto de efeitos da categoria
# dela (EFEITOS_MAX). A forja e o couro tiram os efeitos da FAIXA (abaixo) e dos dados; quem escolhe, e o quê: REGRAS 7.3 e 7.16 (na fase 1a, só a ferramenta escolhe).
OBRA_PRIMA = (10, 20, 30)
OBRA_PRIMA_DESCE = 5
EFEITOS_MAX = (2, 4, 4, 5, 5, 6, 6, 7)    # (a parte 2, fase 1a) O TETO DE EFEITOS: a Comum leva 2; a Incomum e a Rara, 4; e daí +1 a cada duas categorias (antes: 1, 1, 2, 2, 3...)
def efeitos_max(cat): return EFEITOS_MAX[max(0, min(cat, len(EFEITOS_MAX) - 1))]
def efeitos_da_obra(margem, cat, facil=False):
    """(o encanto, que segue no teste de passar) quantos efeitos a obra-prima dá: os degraus que a margem alcançou (10, 20, 30), até o teto de efeitos da categoria"""
    if margem < 0: return 0
    d = OBRA_PRIMA_DESCE if facil else 0; return min(efeitos_max(cat), sum(1 for x in OBRA_PRIMA if margem >= x - d))

# ---------- A FAIXA DA FORJA (a parte 2, fase 1a; o contrato: projeto/etapa_efeitos/DESENHO.md, seção 5) ----------
# Na forja e no couro (a Lei do Valor), a CATEGORIA sai como sempre (a maior CD que o total alcança, até o teto). Os EFEITOS saem de quanto FALTOU para a CD de cima:
# quanto mais perto dela, sem passar, mais efeitos. Passou, é a categoria de cima. NADA DISTO MEXE NO TOTAL: a chance de cada categoria é a de antes, linha por linha.
REGUA_FAIXA = ((3, 4), (8, 3), (13, 2), (25, 1))     # faltou até 3 → 4 efeitos; 4 a 8 → 3; 9 a 13 → 2; 14 a 25 → 1; 26 ou mais → 0 (a régua proporcional da fase 1a, no passo da escada de quatro partes)
TETO_FAIXA = 2              # NA CATEGORIA DO TETO (a de cima está trancada: a matéria, a porta do degrau, o núcleo, a Lendária) a régua para em 2, e passar da CD trancada dá 2
VALOR_CD_ACIMA = 390        # a CD de cima da Lendária (a da Mítica, que ninguém forja): fecha a faixa da Lendária, que vive sempre no teto
FAIXA_NOME = ('o terço de baixo', 'o terço do meio', 'o terço de cima', 'colada', 'no fio')       # o nome à mesa de cada degrau da régua (0 a 4 efeitos da faixa)
PRUMO_MAX = 5               # o prumo soma de todas as fontes (ferramentas; depois habilidades, dons e classe), até isto
PRUMO_CONTA = (0, 1, 3, 5, 7, 9)      # quanto cada prumo (0 a 5) tira do que FALTA para a CD de cima, na escada de quatro partes: a força de antes, em pontos de feitio (FJ7), menos a do prumo 1:
                                      # com 2, ele passava do teto do efeito fraco (0,15) no primeiro grau do Malho Quente e do Brio de Oficina (HB10)
def do_prumo(prumo): return PRUMO_CONTA[max(0, min(prumo or 0, PRUMO_MAX))]
FAGULHA_PARTES = ('processo', 'tecnica')      # a FAGULHA (o dado que abre em 19) vale nestas duas partes, o fogo e o martelo: em dois dados de quatro, a força dela é a de antes
def cd_de_cima(k): return VALOR_CD[k + 1] if k + 1 < len(VALOR_CD) else VALOR_CD_ACIMA
def da_regua(falta):
    """quantos efeitos dá a régua para o que faltou à CD de cima (falta ≤ 0, que só existe no teto ou com o prumo, conta como colada no fio)"""
    for ate, n in REGUA_FAIXA:
        if falta <= ate: return n
    return 0
def faixa(total, k, teto_, prumo=0, lastro=False):
    """os efeitos da FAIXA de uma obra cujo total deu a categoria k (antes dos dados especiais), com este teto: a régua pelo que faltou à CD de cima (o prumo tira dela o PRUMO_CONTA);
    na categoria do teto, no máximo TETO_FAIXA (e TETO_FAIXA se o total passou da CD trancada); o LASTRO faz o 0 virar 1. Devolve (efeitos da faixa, o que faltou)."""
    if k is None: return 0, None
    falta = cd_de_cima(k) - total; conta = falta - do_prumo(prumo)
    if k >= teto_: n = TETO_FAIXA if falta <= 0 else min(TETO_FAIXA, da_regua(conta))
    else: n = da_regua(conta)
    return (max(n, 1) if lastro else n), falta

# AS FORÇAS DO EFEITO e a PORTA de cada uma: a categoria que abre a força (fraco na Comum, normal na Incomum, forte na Épica, apelão na Lendária). Só cabe na peça o efeito
# cuja porta a categoria FINAL dela abre. A mesma régua mede tudo: no duelo, 5 · 10 · 20 · 40 pontos de vitória; na ferramenta, em PONTOS DE FEITIO POR OBRA (efeitos + metade dos cheios).
FORCAS = ('fraco', 'normal', 'forte', 'apelão')
FORCA_PORTA = dict(fraco=0, normal=1, forte=3, apelão=5)
FORCA_FEITIO = dict(fraco=0.15, normal=0.30, forte=0.60, apelão=1.20)      # o teto da régua das ferramentas, em pontos de feitio por obra (o passo ×2 da régua do duelo)
def forca_da_cat(cat):
    """a força mais alta que a categoria abre (a porta)"""
    return [f for f in FORCAS if FORCA_PORTA[f] <= max(0, cat)][-1]
def cabe_forca(forca, cat, emprestado=False):
    """a força cabe na peça desta categoria? (com o DEGRAU EMPRESTADO, uma força acima da que a categoria abre)"""
    i = FORCAS.index(forca_da_cat(cat)) + (1 if emprestado else 0)
    return FORCAS.index(forca) <= min(i, len(FORCAS) - 1)

# OS DOZE EFEITOS DE FERRAMENTA (5.8). O martelo de forja, a tenaz e o jogo nascem pela mesma lei, com faixa e efeitos; quem forja escolhe (o `oficio.py efeito`).
# Valem os efeitos das ferramentas EM USO (a melhor no lugar do martelo e a melhor no lugar da tenaz: a de maior categoria; no empate, a de mais efeitos, depois a afinada;
# o jogo que é o melhor nos dois lugares vale uma vez). O MESMO EFEITO EM DUAS NÃO SOMA (vale o maior), menos o PRUMO, que soma até PRUMO_MAX.
# NENHUM mexe no total (a chance da categoria), menos a afinada, que é a de hoje (+1).
# chave: (força, porta, números por categoria da ferramenta (Comum ... Primordial) ou None, o que faz, o que vale (medido: pontos de feitio por obra, ou o que ele poupa))
# O NÚMERO NUNCA SE GUARDA NA PEÇA: sai da categoria dela (valor_ferramenta). O CHEIO leva o número da categoria de cima (o prumo cheio de uma tenaz Incomum é 2).
# O POUPA-FERRO poupa o FERRO: a matéria principal da peça, quando é o metal (a espada, a maça, o martelo, a placa...); o arco e a armadura de couro não (o banco: com ele poupando
# também a madeira, o arco Incomum barato fazia da loja uma mina na sorte, 15 de prata por dia, acima dos 12 da meta FJ8; poupando só o metal, 5,8 no pior caso). É uma LEITURA
# do contrato (5.8 diz "a matéria principal"), para o Mestre confirmar (DESENHO 12.2). Por ela, a ferramenta de COURO não leva o poupa-ferro (a obra do couro não tem metal).
# Para voltar à leitura literal: oficio.materia_da_obra (uma linha) e o _efeito_erro/efeitos_que_cabem (o couro), e a FJ8 pede outro freio.
# Só o prumo e a têmpera têm número que cresce: são os efeitos de NÚMERO da ferramenta (só eles levam cheio). Os números da Comum e da Incomum na têmpera, e o da Comum
# no prumo, só servem ao degrau emprestado (a força de cima, "com o número da categoria da peça").
FERRAMENTA_EFEITOS = {
    'afinada':       ('fraco', 0, None, '+1 no total do ofício, uma vez por obra (a única que mexe no total; não cresce)', '+1,8 ponto na chance da Incomum da tenaz; nos efeitos, quase nada'),
    'fagulha':       ('fraco', 0, None, 'o dado do PROCESSO ou da TÉCNICA que abre em 19 dá +1 efeito, como o 20 (não rola de novo)', '+0,09'),
    'recobro':       ('fraco', 0, None, 'a obra perdida devolve metade da matéria, arredondada para cima no total, a começar pela principal (o núcleo se perde como sempre)', 'matéria'),
    'remendo':       ('fraco', 0, None, 'o conserto na bancada devolve 8 pontos por bloco, não 5', 'tempo'),
    'mao_de_medida': ('fraco', 0, None, 'o ajuste sob medida leva metade dos blocos e soma +2 no teste', 'tempo'),
    'sinete':        ('fraco', 0, None, 'a peça nasce com o sinete de quem a forjou: a janela diz, e a notícia de um feito com ela (a arma em uso) leva o nome dele', 'assinatura'),
    'prumo':         ('normal', 1, (1, 1, 2, 3, 4, 5, 5, 5), '{valor} de prumo: o que falta para a CD de cima conta {falta} a menos, só para os efeitos (no teto, até 2)', '+0,08 · +0,25 · +0,41 · +0,57 · +0,73 (Incomum a Lendária)'),
    'poupa_ferro':   ('normal', 1, None, 'a obra gasta 1 de metal a menos, se o metal é a matéria principal da peça e ela leva 3 ou mais dele (o ferro: a madeira e o couro não; não cabe na ferramenta de couro)', 'um terço da espada'),
    'lastro':        ('forte', 3, None, 'a peça que alcança uma categoria nasce com pelo menos 1 efeito da faixa', '+0,33'),
    'tempera':       ('forte', 3, (1, 1, 1, 1, 2, 3, 3, 3), 'na peça que ela forja, até {valor} efeito(s) de número nasce(m) cheio(s) (o número da categoria de cima)', '+0,31 · +0,47 · +0,55 (Épica a Lendária)'),
    'molde':         ('apelão', 5, None, 'ao abrir a obra, diz-se um efeito (molde=CHAVE): se a peça sai na categoria da obra ou acima, nasce com ele, fora do teto; se sai abaixo, o molde se perde', '+0,58'),
    'degrau':        ('apelão', 5, None, 'um efeito da peça que ela forja pode ser da força de cima, com o número da categoria da peça (o degrau emprestado; só em peça de até 3 efeitos)', 'dentro da régua da força de cima'),
}
# (o jogador, Dia 417: "3a, porém falta efeitos para rara, única, lendária e mítica"; REGRAS 38.10) OS EFEITOS DA FERRAMENTA DE COLETA (a picareta, o serrote, a foice): só eles saem no
# sorteio dela, e só nela. A PORTA é a categoria escrita aqui (dois por degrau), e não a força. Nenhum tem número que cresce (o cheio se perde ao nascer). O que cada um faz: coleta_fx.py.
COLETA_EFEITOS = {
    'cabo_leve':       ('fraco', 0, None, 'o bloco de coleta não cansa (só quem leva a ferramenta)', 'fôlego'),
    'passo_manso':     ('fraco', 0, None, 'na coleta, a chance de aparecer bicho cai pela metade', 'risco'),
    'olho_do_veio':    ('normal', 1, None, 'o veio meio vazio não atrapalha nada', 'até +8 no teste'),
    'mao_que_aprende': ('normal', 1, None, 'cada bloco de coleta conta 2 para a mão', 'treino'),
    'insistencia':     ('normal', 2, None, 'cada bloco que falha dá +5 no seguinte do mesmo dia, e soma até passar', 'matéria'),
    'pe_na_trilha':    ('normal', 2, None, '+8 para fugir do bicho que aparece na coleta', 'risco'),
    'segunda_batida':  ('forte', 3, None, 'todo teste de coleta que falha se refaz uma vez', 'matéria'),
    'veio_farto':      ('forte', 3, None, 'todo bloco que passa rende o dobro (até o que o ermo tem)', 'matéria'),
    'braco_de_pedra':  ('forte', 4, None, 'o cansaço, a fome e o sono não tiram nada do teste de coleta, e ele leva +5', 'teste'),
    'veio_irmao':      ('forte', 4, None, 'todo bloco que passa traz também 3 da mesma matéria, da categoria de baixo, sem gastar o ermo', 'matéria'),
    'terra_calma':     ('apelão', 5, None, 'na coleta nunca aparece bicho, e o bloco que passa rende 5 vezes, sem gastar o veio', 'risco e matéria'),
    'veio_vivo':       ('apelão', 5, None, 'o bloco que passa rende 10 vezes, sem gastar o veio', 'matéria'),
    'golpe_certo':     ('apelão', 6, None, 'todo bloco de coleta passa, e rende 30 vezes, sem gastar o veio', 'matéria'),
    'sangue_da_terra': ('apelão', 6, None, 'o bloco que passa rende 30 vezes, sem gastar o veio, e sai tudo da categoria de cima (até a Rara)', 'matéria'),
}
COLETA_FX = dict(passo_manso=0.5, mao_que_aprende=2, insistencia=5, pe_na_trilha=8, braco_de_pedra=5, veio_irmao=3)      # os números deles (o jogador, Dia 424: "os efeitos têm que ser mais apelões")
COLETA_VEZES = dict(veio_farto=2, terra_calma=5, veio_vivo=10, golpe_certo=30, sangue_da_terra=30)      # quantas vezes o de sempre o bloco que passa rende
COLETA_VIVO = ('terra_calma', 'veio_vivo', 'golpe_certo', 'sangue_da_terra')      # os que não gastam o veio (basta 1 nele)
FERRAMENTA_EFEITOS.update(COLETA_EFEITOS)
def cabe_efeito(k, cat, forma=None, emprestado=False):
    """o efeito cabe nesta ferramenta? O de coleta, só na de coleta, pela categoria dele (com o degrau emprestado, uma acima); o de forja, só nas outras, pela força"""
    if (k in COLETA_EFEITOS) != (forma in FERRAMENTA_COLETA): return False
    return FERRAMENTA_EFEITOS[k][1] <= max(0, cat) + (1 if emprestado else 0) if k in COLETA_EFEITOS else cabe_forca(FERRAMENTA_EFEITOS[k][0], cat, emprestado)
def porque_nao_cabe(k, forma=None):
    """a frase da recusa, depois do nome do efeito"""
    if k in COLETA_EFEITOS and forma not in FERRAMENTA_COLETA: return 'é da ferramenta de coleta (a picareta, o serrote, a foice)'
    if k not in COLETA_EFEITOS and forma in FERRAMENTA_COLETA: return 'é de forja: na ferramenta de coleta só entram os de coleta'
    return f"pede a ferramenta {('Comum', 'Incomum', 'Rara', 'Épica', 'Única', 'Lendária', 'Mítica')[FERRAMENTA_EFEITOS[k][1]]} ou acima"
REMENDO_BLOCO = 8           # o conserto por bloco com o remendo (hoje, sem ele: CONSERTO_BLOCO, 5)
MEDIDA_TESTE = 2            # a mão de medida: +2 no teste do ajuste (e metade dos blocos, para cima)
DEGRAU_ATE = 3              # o degrau emprestado só em peça de até tantos efeitos (a porta adiantada: 4.5 do contrato)
APELIDOS_EFEITO = {'têmpera': 'tempera', 'mão_de_medida': 'mao_de_medida', 'medida': 'mao_de_medida', 'poupa-ferro': 'poupa_ferro', 'poupaferro': 'poupa_ferro',
                   'molde_de_mestre': 'molde', 'degrau_emprestado': 'degrau', 'brasa': 'fagulha', 'mão_de_reparo': 'remendo',
                   'mão_que_aprende': 'mao_que_aprende', 'insistência': 'insistencia', 'pé_na_trilha': 'pe_na_trilha', 'braço_de_pedra': 'braco_de_pedra', 'veio_irmão': 'veio_irmao'}
def chave_efeito(k):
    """a chave do efeito como o jogador a escreve (com acento, espaço ou hífen): a do catálogo"""
    k = str(k).strip().lower().replace(' ', '_'); return APELIDOS_EFEITO.get(k, APELIDOS_EFEITO.get(k.replace('-', '_'), k.replace('-', '_')))
def de_numero(chave): return chave in FERRAMENTA_EFEITOS and FERRAMENTA_EFEITOS[chave][2] is not None       # o efeito de ferramenta que tem número que cresce (leva cheio)
def apelao_de_regra(chave):
    """o efeito é APELÃO DE REGRA (apelão e sem número: o molde de mestre e o degrau emprestado)? A peça leva um só (4.5 do contrato: um apelão de regra por peça)"""
    return chave in FERRAMENTA_EFEITOS and FERRAMENTA_EFEITOS[chave][0] == 'apelão' and FERRAMENTA_EFEITOS[chave][2] is None
def numeros_que_cabem(cat, emprestado=False, forma=None):
    """os efeitos de número (o prumo, a têmpera) cuja porta a categoria da ferramenta abre (com o degrau emprestado, a força de cima): na Comum nenhum, na Incomum e na Rara
    o prumo, da Épica para cima os dois. É onde o CHEIO pode cair numa ferramenta"""
    return [k for k in FERRAMENTA_EFEITOS if de_numero(k) and cabe_efeito(k, cat, forma, emprestado)]
def valor_ferramenta(chave, cat, cheio=False):
    """o número de um efeito de ferramenta numa peça desta categoria (cheio: o da categoria de cima); None se o efeito não tem número"""
    n = FERRAMENTA_EFEITOS.get(chave, (None, None, None))[2]
    return None if n is None else n[max(0, min(cat + (1 if cheio else 0), len(n) - 1))]
# A RECEITA DO JEITO (o mundo escolhe sozinho: 5.7). O ferreiro do mundo tem um jeito, que sai da semente e do id dele (não muda com o dia); a receita põe primeiro os
# efeitos de NÚMERO (para o cheio ter onde cair), depois os do jeito, e o resto na ordem da semente. Na ferramenta (a fase 1a), o jeito se lê assim:
JEITOS = ('gume', 'guarda', 'fôlego', 'tranco')
JEITO_DIZ = dict(gume='do gume (dano, crítico, sangue)', guarda='da guarda (defesa, firmeza, aparar)', fôlego='do fôlego (leveza, não quebrar, fôlego)', tranco='do tranco (derrubar, atordoar, medo)')
JEITO_FERRAMENTA = dict(gume=('fagulha', 'molde', 'degrau', 'afinada'),             # o do gume quer mais efeito e mais forte
                        guarda=('lastro', 'recobro', 'afinada', 'remendo'),         # o da guarda não quer perder: o efeito garantido, a matéria de volta, o +1
                        fôlego=('poupa_ferro', 'mao_de_medida', 'remendo', 'recobro'),      # o do fôlego poupa: a matéria, o tempo
                        tranco=('afinada', 'fagulha', 'sinete', 'lastro'))          # o do tranco quer a peça certa e o nome nela
RECEITA_AUTO = dict(ferramenta='guarda')    # `oficio.py efeito ITEM auto` sem receita do jogador: a da guarda (a do gume é a da arma, quando o catálogo de luta chegar)
# A BANCADA DE CADA OFÍCIO (etapa da magia): o campo do lugar que é a bancada dele (0 a 4; o lugar sem o campo não a tem), e o tipo de evento do trabalho nela
BANCA = dict(forja='oficina', couro='oficina', encanto='runas', alquimia='botica', fé='santuario')
EVENTO_OFICIO = dict(encanto='encantar', alquimia='alquimia', fé='rito')        # o evento do bloco de bancada (a forja e o couro: o tipo da obra, forjar ou ajustar)


def oficio_da(tipo, material=None): return 'encanto' if tipo in PECAS_ENCANTO else 'couro' if tipo == 'armadura' and material in OFICIO_COURO else 'forja'
def cat_materia(cat): return min(cat, M.MATERIA_ATE)        # a categoria da matéria que a obra gasta
def pede_nucleo(cat, E=None): return cat > (5 if E is not None and __import__('ganchos').vale(E) else M.MATERIA_ATE)      # (variedade) no mundo da variedade, da Rara para cima a matéria de nome abre a porta: o núcleo só é obrigatório na Mítica
def aceita_nucleo(cat): return cat > M.MATERIA_ATE      # (variedade)


def materia(tipo, cat, familia=None, material=None, cobre=None):
    """{chave "nome:categoria": quanto} que a peça gasta"""
    if tipo == 'arma': base = MATERIA_ARMA[familia]
    elif tipo == 'foco': base = M.MATERIA_FOCO[familia]             # o foco: a forma vem no lugar da família (varinha, cajado, símbolo, talismã)
    elif tipo == 'amuleto': base = M.MATERIA_AMULETO
    elif tipo == 'gazua': base = M.MATERIA_GAZUA                   # a gazua (etapa 4b): 1 de metal, como a adaga
    elif tipo == 'ferramenta': base = MATERIA_FERRAMENTA[familia]   # a ferramenta: o ofício dela vem no lugar da família (forja, couro)
    elif tipo == 'armadura':
        nome, por = MATERIA_ARMADURA[material]; base = {nome: por * sum(PARTE_PESO[x] for x in (cobre or ['tronco', 'braços', 'pernas']))}
    else: base = MATERIA_ESCUDO
    return {M.materia(k, cat_materia(cat)): n for k, n in base.items()}


def materia_conserto(tipo, cat, familia=None, material=None, cobre=None):
    """a chave da matéria principal da peça (a que mais entra nela): é dela que o conserto gasta"""
    m = materia(tipo, cat, familia, material, cobre); return max(m, key=lambda k: m[k])


# ---------- consertar ----------
CONSERTO_BLOCO = 5          # pontos de durabilidade que um bloco de bancada devolve (feito por você)
CONSERTO_MATERIA = 10       # cada tantos pontos (ou parte) gastam 1 de matéria principal da peça
PAGO_BLOCO = 10             # pago à oficina: um bloco de espera a cada tantos pontos (ou parte)
def preco(cat): return M.PECA_BASE * M.PECA_VEZES ** cat                # o preço de tabela da peça nova (30 a Comum, vezes 6 por categoria): o da espada
def conserto_pago(cat, pontos, peso=1.0): return max(1, math.ceil(round(preco(cat) * peso * M.CONSERTO_PONTO * pontos, 6)))     # 2% do preço da peça por ponto, em prata inteira (o preço segue o tamanho dela: a armadura, o que cobre; a arma, a matéria que leva: tabelas_mundo.peso_da_peca)

# ---------- ajustar (sob medida) ----------
AJUSTE_BASE = 22            # o teste do ajuste: a mesma soma da forja, contra isto mais 6 por categoria da peça
def ajuste_contra(cat): return AJUSTE_BASE + TESTE_CAT * cat
def ajuste_blocos(cat): return cat + 1          # blocos de bancada: Comum 1 ... Lendário 6
def ajuste_grau(maestria): return max(0, min(T.SOB_MEDIDA_GRAUS[1], maestria // 2))     # o grau do sob medida sai da mão de quem ajusta: Iniciante 1 ... Lendário 4
AJUSTE_ESTRAGO = 5          # ajuste que falha por 5 ou mais gasta isto da durabilidade da peça

# ---------- o jornal (trabalhar na oficina do lugar) ----------
JORNAL_ESFORCO = 'pesado'   # bloco de bancada é sempre pesado
JORNAL_GRAU = {2: 'aprendiz', 4: 'oficial', 6: 'mestre'}        # quem serve na bancada ganha pelo que a mão vale (tabelas_mundo.SALARIO): de Iniciante, o salário de aprendiz;
                                                                # de Treinado, o de oficial; de Mestre para cima, o de mestre. Nunca menos que o grau de ofício que a pessoa já tem.
def jornal_grau(maestria, grau='diarista'):
    """o grau de ofício pelo qual a oficina paga o jornal a quem tem esta maestria no ofício e este grau de ofício: o que pagar mais"""
    da_mao = next((g for m, g in sorted(JORNAL_GRAU.items(), reverse=True) if maestria >= m), grau)
    return max((grau if grau in M.SALARIO else 'diarista', da_mao), key=lambda g: M.SALARIO[g])
