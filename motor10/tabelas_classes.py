"""tabelas_classes.py — MOTOR 10, A PARTE 2, FASE 4: TODOS os números e as fichas das classes (o contrato: projeto/etapa_efeitos/DESENHO.md, seção 8; as fichas inteiras no
desenho/D5_classes.md, 2.10 a 2.15; o capítulo 32).

Uma CLASSE é uma identidade que o mundo reconhece: nome, raridade, assinaturas, uma fraqueza e, da Rara para cima, um voto ou um fardo. Não se escolhe num menu: o mundo
reconhece e oferece (classe.reconhece), e o jogador aceita ou recusa. Esta página guarda:
  A ESCADA (8.1) das oito raridades · as CHAVES (8.2) numa linguagem curta de condições (COND) · o TRABALHO VISTO (VISTO), o EXAME (EXAMES) e a PROVA (PROVAS) ·
  as PASSIVAS, as PRÓPRIAS (no molde das HABILIDADES do tabelas_habilidades) e os VOTOS · o NÚCLEO de 46 (CLASSES, 8.5) ·
  o GERADOR (8.7): as LISTAS das mães, o molde de Comum, as LIGAS, os moldes de Lendária, as Únicas das medidas (8.8), o banco dos FEITOS TORTOS (32), as RAÍZES dos nomes.
As classes geradas NÃO se gravam: são função pura da semente do mundo e da crônica (`gera(semente, chave, cronica)`), calculadas na hora e guardadas na memória do processo.
O mundo guarda só o que mudou (mundo.classes: dono, fechada, ofertas) e os 12 feitos tortos (mundo.oculto, DESENHO 9.3).
Esta página não importa o tabelas_habilidades (ele importa esta); o campo de uma habilidade do catálogo, quando o gerador precisa, vem por um import dentro da função.
Mudar as classes é mudar esta página e rodar `provas_classes.py`; `python3 tabelas_classes.py` confere a página sozinha.
"""
import functools, hashlib, random
import tabelas_talento as TT

# ---------- A ESCADA (8.1) ----------
RARIDADES = ('Comum', 'Incomum', 'Rara', 'Épica', 'Única', 'Lendária', 'Mítica', 'Primordial')
RAR_N = {r: i for i, r in enumerate(RARIDADES)}
# assin: quantas assinaturas (habilidades e próprias) · passivas: quantas passivas no molde · uma: a assinatura que a raridade pede · entra: o grau de entrada da assinatura
# nova (None: por evento do Mestre) · teto: o teto do grau (3 Perito, 4 Mestre, 5 Grão-Mestre) · familias: as famílias de estado no mínimo · dano_fixo: o teto do dano fixo (%)
# valor: (entrada de, entrada até, topo até) em pontos de vitória no campo da classe · feitio: (entrada até, topo até) em pontos de feitio (a régua do D2), para as de ofício:
#   0,15 · 0,30 · 0,60 · 1,20 pela raridade, e o topo uma coluna acima (a leitura do plano; a Épica e as de cima já estão no último) · volta: quando a oferta recusada volta
ESCADA = {
    'Comum':      dict(assin=1, passivas=2, uma=None, entra=0, teto=3, familias=1, dano_fixo=0, valor=(1, 5, 10), feitio=(0.15, 0.30), volta=28),
    'Incomum':    dict(assin=2, passivas=1, uma=None, entra=1, teto=4, familias=2, dano_fixo=0, valor=(3, 7, 12), feitio=(0.30, 0.60), volta=28),
    'Rara':       dict(assin=3, passivas=0, uma='própria', entra=1, teto=5, familias=3, dano_fixo=3, valor=(5, 10, 20), feitio=(0.60, 1.20), volta=28),
    'Épica':      dict(assin=4, passivas=0, uma='forte', entra=2, teto=5, familias=4, dano_fixo=5, valor=(10, 20, 26), feitio=(1.20, 1.20), volta='estacao'),
    'Única':      dict(assin=4, passivas=0, uma=None, entra=2, teto=5, familias=4, dano_fixo=5, valor=(10, 20, 30), feitio=(1.20, 1.20), volta='segundo'),
    'Lendária':   dict(assin=5, passivas=1, uma='apelão', entra=0, teto=5, familias=5, dano_fixo=10, valor=(15, 25, 40), feitio=(1.20, 1.20), volta='outro'),
    'Mítica':     dict(assin=5, passivas=0, uma='apelão', entra=None, teto=5, familias=5, dano_fixo=10, valor=(None, None, 40), feitio=None, volta=None),
    'Primordial': dict(assin=None, passivas=None, uma=None, entra=None, teto=None, familias=None, dano_fixo=None, valor=None, feitio=None, volta=None),
}
LENDARIA_OBRA_ATE = 3       # a Lendária entra no Iniciante e sobe 1 grau por obra da cadeia, até o Perito
TETO_SEGUNDA = 4            # o tributo da segunda classe: as assinaturas dela param no Mestre
TETO_EXCECAO = {('alferes', 'brado'): 4}      # o Brado do Alferes para no Mestre (o D5 mediu +35,5 no 3 contra 3 com ele no Grão-Mestre)
# (a parte 2, fase 4) o tributo da segunda classe, o item 4 (D5 2.5; DESENHO 8.3): metade dos pontos de subida, desde que ela entra, vai ao atributo escrito nela (o nivel.sobe
# põe o ponto [ATRIBUTO] na fila do par; ele vai primeiro e sozinho). O D5 escreve só estes dois; a classe que não está aqui não paga este item (o Mestre escreve as outras)
ATRIBUTO_SEGUNDA = {'sanhudo': 'Força', 'marcador': 'Afinidade'}
DEGRAUS = ('Recebida', 'Firmada', 'Plena')
FIRMADA = dict(grau=2, dureza=3)            # todas as habilidades da classe no Adepto, e um feito de dureza 3 com ela
PLENA = dict(grau=4, dureza=5)              # todas no Mestre (ou no teto, se menor), e um feito de dureza 5 que vira notícia
DIAS_VOLTA = 28             # a Comum, a Incomum e a Rara recusadas voltam em 28 dias
DIAS_PENITENCIA = 28        # o voto quebrado: 28 dias para um feito de dureza 4 a serviço dele
DUREZA_PENITENCIA = 4
FAMA = dict(Rara=5, Épica=10, Única=20, Lendária=30)     # ganhar a classe (e ficar Plena, de novo)
PESO_FEITO_EPICA = 3        # o feito do mundo da Épica: a notícia com a pessoa nela, na janela ou de peso 3 (a escala do noticias.py: 1 o comum, 2 o feito, 3 a morte e a janela)
ENCOMENDA_CAT = dict(Comum=None, Incomum=1, Rara=2, Épica=3, Única=4, Lendária=4)        # a peça que a encomenda pede pela raridade (Comum: um conserto)
ENCOMENDA_PRAZO = 14
ENCOMENDA_CHANCE = 0.25     # por semana, a chance de uma encomenda chegar à caixa de quem tem classe acesa
SALARIO_EXAME = {2: 3, 4: 6, 6: 10, 8: 10}  # o salário de um bloco de quem examina, pela mão dele no caminho (tabelas_oficio.JORNAL_GRAU sobre tabelas_mundo.SALARIO)
OPINIAO_EXAME = -2          # quem examina "não o odeia": a opinião dele sobre a pessoa, −2 ou mais
OPINIAO_SEGREDO = 3         # quem ensina o segredo: a opinião dele, 3 ou mais
SEGREDO_BLOCOS = dict(licao=10, escrito=30)
CADEIA_OBRAS = 4            # as quatro obras do mestre
CADEIA_MAO = 8              # a mão Lendária na mãe
CADEIA_CD = 4               # o prazo vencido: +4 na dureza das obras que faltam
PRECO_LENDARIA = -2         # o preço de entrada da Lendária: a mão de arma volta um grau (2 de maestria)
VOTO_ANO = 364              # (o conserto da fase 4) o Fiador pede um voto mantido por um ano (D5): os dias desde a classe, ou desde a penitência que o acendeu
# (o Mestre decidiu, Dia 122) as PRÓPRIAS cujo uso o motor conta (a ordem `fazer chama`): sobem pela marca, como as comuns. As outras próprias não seguram o degrau: contam
# como estando no grau que o degrau pede, e sobem com ele (Firmada: Adepto; Plena: Mestre, ou o teto se é menor), no evento do degrau
PROPRIAS_CONTADAS = ('chama_voto', 'chama_reino')
# (o conserto da fase 4) o FEITO COM A CLASSE pede a classe na cena: uma assinatura dela usada que a cena conta (a luta: o hab_usos; a obra de forja e de couro: o que o
# habilidade.trabalho pôs), ou o prumo das passivas dela na obra. A classe sem assinatura que a cena conte (e, na obra, sem prumo) faz o feito com a cena vencida de classe
# acesa, como antes (a gravação: nenhuma assinatura a conta)
USO_LUTA = ('bigorna', 'brado', 'chama_reino', 'chama_voto', 'corrente', 'corte_fundo', 'estanca', 'ferro_brasa', 'golpe_quebra', 'golpe_voto', 'mana_curta', 'manter',
            'mao_rito', 'mira_firme', 'pe_lebre', 'rasteira', 'riposta', 'rito_veia', 'roda', 'sanha', 'sopro_volta', 'teima', 'tranco', 'trunfos', 'varrida', 'vigilia')
USO_OBRA = ('malho_quente', 'paciencia', 'brio', 'tempera_certa')
CAT_FERRAMENTA_MESTRE = 5   # (o conserto da fase 4) a ferramenta do mestre que a cadeia da Lendária deixa no "aceito": uma peça Lendária do ofício da mãe, só do legatário
# (o conserto da fase 4; D5 2.4) a gente do mundo aceita ou recusa pela semente: aceita quase sempre; o rival recusa o que não sobe a conta dele (a classe sem o campo
# de batalhar); quem tem família no lugar recusa a classe que o leva embora (o voto da Estrada, o fardo da estrada)
NPC_ACEITA = 0.9
NPC_ACEITA_RIVAL_SEM_LUTA = 0.25
CAMPOS_LUTA_RIVAL = ('batalhar',)
CAMPOS_LUTA_TRADICAO = ('lançar', 'curar')     # (o Mestre decidiu, junção da fase 4) o rival de tradição luta lançando e curando
NPC_ACEITA_FAMILIA_ESTRADA = 0.1
GRUPO = {c: ('mao' if c in TT.MAOS else 'tradicao' if c in TT.TRADICOES else 'oficio') for c in TT.CAMINHOS}
ARMAS = tuple(TT.MAOS)      # ('fio', 'haste', 'peso', 'tiro')
VIAS = ('oferta', 'prova', 'segredo', 'medida', 'legado', 'torto', 'gera')
SECRETA_FRASE = 'algo mudou em você'

# ---------- AS CHAVES (8.2): a linguagem curta (uma só leitura, no classe.cond) ----------
# Uma classe tem chaves = dict(numero=(COND, ...), feito=(COND, ...), segredo=bool); a oferta pede todas as condições dos grupos que existem. chaves=None: não abre por chave
# (só por evento: a Cinza-de-Voto, quando o Fiel quebra o voto; a Mítica e a Primordial, pelo Mestre).
COND = {
    'mao': "('mao', CAMINHO, n): a mão no caminho (talento.mao_no) n ou mais",
    'mao_arma': "('mao_arma', k, n): k mãos de arma diferentes com n ou mais",
    'ou': "('ou', c1, c2)", 'e': "('e', c1, c2)",
    'visto': "('visto', CONTA, n): o trabalho visto (VISTO), n ou mais",
    'exame': "('exame',): marca.exame tem a classe (o exame passado)",
    'prova': "('prova',): a prova passada (a oferta nasce na hora da prova)",
    'noticia': "('noticia',): o feito do mundo, uma notícia com a pessoa nela, na janela ou de peso PESO_FEITO_EPICA",
    'segredo': "('segredo',): marca.segredo tem a classe (quem ensina ou o escrito)",
    'classe': "('classe', CHAVE, degrau): a linha; só pesa se CHAVE é a classe de agora (ou está na linha): então pede o degrau",
    'tem': "('tem', CHAVE, degrau): a classe de agora é CHAVE, no degrau ou acima (o Fiador pede o Fiel Pleno)",
    'medida': "('medida', M): o primeiro da medida M no fim da estação; se M é um feito único (FEITOS_UNICOS), o feito marcado pelo Mestre",
    'legado': "('legado',): o legado (a peça, o caderno, o túmulo), ou a palavra do Mestre",
    'torto': "('torto', T): o feito torto T, marcado (marca.torto) e valendo neste mundo",
    'sinete_fora': "('sinete_fora', CAT): (o conserto da fase 4) uma peça da categoria CAT ou melhor, com o sinete dele (item.sinete), nas mãos de outra pessoa viva",
    'voto_ano': "('voto_ano', DIAS): (o conserto da fase 4) um voto aceso mantido DIAS dias (desde a classe, ou desde a penitência que o acendeu de novo)",
}

# o TRABALHO VISTO (a chave FEITO da Comum): contas planas em marca.visto_CONTA (ou numa marca de hoje). fonte: 'hook' (o script conta) ou 'mestre' (só o Mestre soma)
VISTO = {
    'bancada': dict(como='blocos de bancada na forja', marca=None, fonte='hook'),
    'bancada_couro': dict(como='blocos de bancada no couro', marca=None, fonte='hook'),
    'obra': dict(como='obras de forja rematadas', marca=None, fonte='hook'),
    'obra_couro': dict(como='obras de couro rematadas', marca=None, fonte='hook'),
    'gravacao': dict(como='gravações de encanto tentadas', marca=None, fonte='hook'),
    'foco': dict(como='focos e amuletos feitos', marca=None, fonte='mestre'),
    'guarda_dias': dict(como='dias de guarda num lugar', marca=None, fonte='mestre'),
    'luta_lugar': dict(como='lutas defendendo um lugar de povo', marca=None, fonte='mestre'),
    'vencida': dict(como='lutas de verdade vencidas (dureza 2 ou mais)', marca=None, fonte='hook'),
    'rastro': dict(como='saídas ao ermo com rastro', marca=None, fonte='hook'),
    'colheita': dict(como='colheitas de erva', marca=None, fonte='hook'),
    'trato': dict(como='tratamentos', marca=None, fonte='hook'),
    'negocio': dict(como='viagens de negócio com lucro', marca=None, fonte='mestre'),
    'bencao': dict(como='bênçãos dadas de graça', marca=None, fonte='hook'),
    'escondido': dict(como='vezes andou escondido ou abriu fechadura com risco', marca=None, fonte='hook'),
    'leva': dict(como='levas de poção feitas', marca=None, fonte='mestre'),
    'rito': dict(como='ritos e feitiços lançados de verdade', marca=None, fonte='mestre'),
    'caca_c': dict(como='bichos de grau C ou maior mortos', marca=None, fonte='hook'),
    'feridas_tratadas': dict(como='feridas tratadas', marca=None, fonte='hook'),
    'graves_tratadas': dict(como='feridas graves tratadas', marca=None, fonte='hook'),
    'abates': dict(como='bichos mortos na caça e na masmorra', marca='abates', fonte='hook'),
    'graves': dict(como='feridas graves vividas', marca='graves', fonte='hook'),
}

# o EXAME da Incomum: diante de quem tem a mão de Mestre num caminho da classe e não o odeia; paga um bloco do salário dele; reprovar não fecha
EXAMES = {
    'temperador': dict(como='a obra-mestra: uma peça da própria forja, Incomum ou melhor, com efeito, mostrada a quem tem forja de Mestre', item=dict(cat_min=1, efeitos_min=1, propria=True)),
    'runeiro': dict(como='gravar sem errar um feitiço de grau 1 diante de quem tem encanto de Mestre, ou numa mesa de runas 2 ou mais', item=None),
    'besteiro': dict(como='uma estação de guarda atirando, ou 10 lutas com arco ou besta, e o tiro diante de quem tem tiro de Mestre', item=None),
    'estancador': dict(como='20 feridas tratadas, 3 delas graves, e o tratamento diante de quem tem cura de Mestre', item=None, visto=(('feridas_tratadas', 20), ('graves_tratadas', 3))),
    'pregoeiro': dict(como='um leilão vencido, ou 10 vendas numa praça num dia, diante de quem tem comércio de Mestre', item=None),
    'anteparo': dict(como='ter guardado alguém numa luta em que você caiu, e contar a quem tem mão de arma de Mestre', item=None),
    'monteiro': dict(como='3 bichos de grau B ou maior caçados, e a caçada diante de quem tem caça de Mestre', item=None),
    'boticario': dict(como='10 levas de poção vendidas, e a leva diante de quem tem alquimia de Mestre', item=None),
}

# a PROVA da Rara: uma vez só, com a chance mostrada antes. kind: 'rola' (o classe.prova rola o teste.rola com a chance mostrada) · 'luta' (o luta_fecha confere; a chance
# mostrada é a do conta.chance, uma estimativa) · 'mestre' (o Mestre diz passou ou falhou) · None (as secretas: o feito torto). luta.extra: uma tupla de 'peso_propria' (arma de
# peso da própria forja), 'quase' (abaixo de 1/4 do PV, o teste do sangue_quente), ('contra', TAGS) e 'sem_voto_quebrado'
PROVAS = {
    'malheiro': dict(kind='luta', como='vencer uma luta de dureza 4 com arma de peso da própria mão', luta=dict(dureza=4, venceu=True, extra=('peso_propria',)), chance='conta.chance'),
    'marcador': dict(kind='rola', como='a peça Incomum ou melhor que forjou, gravada na primeira tentativa', luta=None, chance='encanto.chance_primeira',
                     confere=dict(afinidade=70, mesa=1, incomum=0.48, rara=0.26)),
    'fiel_santuario': dict(kind='luta', como='vencer uma luta de dureza 4 contra maldito, morto ou espírito sem quebrar o voto',
                           luta=dict(dureza=4, venceu=True, extra=(('contra', ('maldito', 'morto', 'espirito')), 'sem_voto_quebrado')), chance='conta.chance'),
    'sanhudo': dict(kind='luta', como='vencer uma luta abaixo de um quarto do PV', luta=dict(dureza=1, venceu=True, extra=('quase',)), chance='conta.chance'),
    'sangrador': dict(kind='mestre', como='salvar quem já rolava a morte no chão', luta=None, chance=None),
    'espreitador': dict(kind='mestre', como='caçar sozinho um bicho de grau C ou maior', luta=None, chance=None),
    'medianeiro': dict(kind='mestre', como='ganhar um pedido grande das duas partes de uma briga no mesmo dia', luta=None, chance=None),
    'lamina_centelha': dict(kind='mestre', como='vencer uma luta de dureza 4 lançando e golpeando na mesma rodada', luta=None, chance=None),
    'bigorna_viva': dict(kind=None, como='o feito torto', luta=None, chance=None),
    'osseiro': dict(kind=None, como='o feito torto', luta=None, chance=None),
    'insone_forja': dict(kind=None, como='o feito torto', luta=None, chance=None),
}

# ---------- OS VOTOS (8.4): o script vê; diante da ordem que quebraria, a luta PARA e pergunta, como na jura ----------
# ve: 'recuar' (a ordem de recuar ou render-se dada por ele, com um dos seus de pé) · 'rendido' (o golpe ordenado em quem se rendeu, ou está caído e desarmado) · None (o Mestre vê)
VOTOS = {
    'santuario': dict(nome='o voto do santuário', frase='o voto feito num santuário da fé (14.2): servir o que o santuário guarda', ve=None),
    'escudo': dict(nome='o ESCUDO', frase='não deixa cair quem está sob a sua guarda sem ter guardado', ve=None),
    'lamina_limpa': dict(nome='a LÂMINA LIMPA', frase='não golpeia quem se rendeu ou está no chão desarmado', ve='rendido'),
    'estrada': dict(nome='a ESTRADA', frase='não recusa escolta pedida por quem não pode pagar', ve=None),
    'nao_recua': dict(nome='não recua', frase='não recua de luta começada (a ordem de recuar ou de render-se, dada por ele, quebra, salvo se todos os seus já caíram)', ve='recuar'),
    'acordo': dict(nome='o acordo', frase='não quebra acordo que mediou', ve=None),
}


# ---------- AS PASSIVAS (valem sempre, sem grau) ----------
# luta: o que a ficha de luta lê (coragem, primeiro: acerto no primeiro golpe da luta, dano_pct: TÉCNICA, defesa, robusta: resistência à carga, familia: só aquela família de carga,
#   so_propria: o dano só com arma da própria forja) · oficio: o que a forja lê (conserto_bloco, prumo com cond, blocos_menos_g1, sinete_pct, runa_na_brasa) · motor: tem gancho
def _ps(nome, frase, luta=None, oficio=None, motor=None):
    return dict(nome=nome, frase=frase, motor=bool(luta or oficio) if motor is None else motor, luta=luta, oficio=oficio)


PASSIVAS = {
    # as Comuns
    'olho_oficina': _ps('Olho de Oficina', 'lê à vista a categoria e a durabilidade de uma peça'),
    'mao_vila': _ps('Mão de Vila', 'o conserto devolve 7 por bloco, não 5; com o remendo de uma ferramenta, ou a Mão de Reparo, vale o maior', oficio=dict(conserto_bloco=7)),
    'pedra_lembra': _ps('Pedra que Lembra', 'o feitiço de grau 1 grava com um bloco a menos', oficio=dict(blocos_menos_g1=1)),
    'olho_runa': _ps('Olho de Runa', 'sabe à vista se a peça tem encanto, e de que grau'),
    'posto': _ps('O Posto', '+2 na coragem onde serve', luta=dict(coragem=2)),
    'olho_sentinela': _ps('Olho de Sentinela', '+2 em notar a emboscada no lugar onde serve'),
    'primeiro_talho': _ps('O Primeiro Talho', '+2 no acerto no primeiro golpe da luta', luta=dict(primeiro=2)),
    'cara_briga': _ps('Cara de Briga', '+2 no jeito duro da fala'),
    'ermo_conhecido': _ps('O Ermo Conhecido', 'no ermo de 10 saídas, nunca é surpreendido'),
    'pe_no_mato': _ps('Pé no Mato', 'no ermo, o primeiro recuo da luta anda 3 casas'),
    'olho_erva': _ps('Olho da Erva', 'a coleta de erva rende 1 a mais por saída'),
    'cha_cama': _ps('Chá de Cama', 'o remédio dele soma meio dia de repouso'),
    'preco_outro_lado': _ps('O Preço do Outro Lado', 'sabe o preço de um bem no lugar vizinho'),
    'meio_pedagio': _ps('Meio Pedágio', 'o pedágio pela metade'),
    'sente_mau_olhado': _ps('Sente o Mau-Olhado', 'sabe, sem rito, se alguém perto tem maldição andando'),
    'mao_de_casa': _ps('Mão de Casa', 'a bênção custa 1 de Mana a menos'),
    'mao_no_bolso': _ps('Mão no Bolso', '+2 em achar'),
    'cara_ninguem': _ps('Cara de Ninguém', 'a notícia do furto dele anda uma estrada a menos'),
    'olho_pele': _ps('Olho de Pele', 'sabe à vista a categoria do couro de um bicho morto'),
    'mao_correia': _ps('Mão de Correia', 'o conserto de couro devolve 7 por bloco', oficio=dict(conserto_bloco=7)),
    # as Incomuns
    'fogo_certo': _ps('O Fogo Certo', '+1 de prumo na obra de matéria Incomum ou melhor', oficio=dict(prumo=1, cond='materia_incomum')),
    'runa_volta': _ps('A Runa que Volta', 'a peça que ele grava solta o feitiço duas vezes por luta (do Único, três)'),
    'recarga_muralha': _ps('Recarga de Muralha', 'a besta recarrega de graça uma vez por luta; a fresta pede −6, não −8'),
    'mao_firme': _ps('Mão Firme', 'o tratamento dele soma 2 dias de repouso, não 1'),
    'lance_alto': _ps('O Lance Alto', 'quem dá lance contra ele paga 5% a mais'),
    'corpo_frente': _ps('O Corpo na Frente', 'guardar não gasta a reação, uma vez por rodada'),
    'bicho_lido': _ps('O Bicho Lido', 'lê o grau e os traços de um bicho à vista; +1 no acerto contra o bicho que rastreou'),
    'nariz_botica': _ps('Nariz da Botica', 'sabe à vista se a poção ou o veneno é o que diz'),
    # as de cima
    'peca_canta': _ps('A Peça que Canta', 'a peça que nasce encantada ganha +1 de prumo', oficio=dict(prumo=1, cond='encantada')),
    'dano_10_propria': _ps('A Mão do Mestre', '+10% de dano com arma da própria mão (TÉCNICA)', luta=dict(dano_pct=0.10, so_propria=True)),
    'dano_10': _ps('O Golpe Jurado', '+10% de dano (TÉCNICA)', luta=dict(dano_pct=0.10)),
    # as das Lendárias geradas: +4 numa família (o número vai à ficha como o do Fiador)
    'resiste_animo': _ps('Resiste ao Pavor', '+4 na coragem (o ânimo)', luta=dict(coragem=4)),
    'resiste_coragem': _ps('Resiste ao Medo', '+4 na coragem', luta=dict(coragem=4)),
    'resiste_pernas': _ps('Resiste nas Pernas', '+4 na resistência à carga de pernas', luta=dict(robusta=4, familia='pernas')),
    'resiste_cabeca': _ps('Resiste na Cabeça', '+4 na resistência à carga de cabeça', luta=dict(robusta=4, familia='cabeca')),
    'resiste_mana': _ps('Resiste na Mana', '+4 na resistência à carga de mana', luta=dict(robusta=4, familia='mana')),
    'resiste_veneno': _ps('Resiste ao Veneno', '+4 na resistência ao veneno', luta=dict(robusta=4, familia='veneno')),
    # as duas do caminho que faltavam ao molde de Comum (8.7: só a frase; o Mestre aplica em cena)
    'ponta_atenta': _ps('Ponta Atenta', '+2 em notar quem chega pela frente, com a haste na mão'),
    'haste_firme': _ps('Haste Firme', 'a haste não cai da mão no primeiro desarme da luta'),
    'olho_armadura': _ps('Olho de Armadura', 'sabe à vista a categoria e a durabilidade de uma armadura'),
    'braco_carga': _ps('Braço de Carga', 'leva carga pesada na estrada sem o cansaço do primeiro bloco'),
    'olho_longe': _ps('Olho Longe', '+2 em notar ao longe, de dia'),
    'corda_seca': _ps('Corda Seca', 'a chuva não afrouxa a corda do arco dele'),
    'frasco_certo': _ps('Frasco Certo', 'sabe à vista quantos dias a poção ainda dura'),
    'fogo_brando': _ps('Fogo Brando', 'a leva dele não estraga se ele sai do fogo por um bloco'),
    'feitico_sabido': _ps('O Feitiço Sabido', 'um feitiço de grau 1 da tradição, sabido sem estudo'),
    'rito_barato': _ps('O Rito Barato', 'um feitiço da tradição custa 1 de Mana a menos (nunca abaixo de 1)'),
}
PASSIVAS_CAMINHO = {
    'fio': ('primeiro_talho', 'cara_briga'), 'haste': ('ponta_atenta', 'haste_firme'), 'peso': ('olho_armadura', 'braco_carga'), 'tiro': ('olho_longe', 'corda_seca'),
    'forja': ('olho_oficina', 'mao_vila'), 'couro': ('olho_pele', 'mao_correia'), 'caça': ('ermo_conhecido', 'pe_no_mato'), 'coleta': ('olho_erva', 'cha_cama'),
    'comércio': ('preco_outro_lado', 'meio_pedagio'), 'cura': ('cha_cama', 'mao_firme'), 'alquimia': ('frasco_certo', 'fogo_brando'), 'encanto': ('pedra_lembra', 'olho_runa'),
    'manha': ('mao_no_bolso', 'cara_ninguem'), 'arcano': ('feitico_sabido', 'rito_barato'), 'fé': ('sente_mau_olhado', 'mao_de_casa'), 'verde': ('feitico_sabido', 'rito_barato'),
    'pacto': ('feitico_sabido', 'rito_barato'),
}


# ---------- AS PRÓPRIAS (só daquela classe; não se copiam): o molde das HABILIDADES do tabelas_habilidades, mais propria=True e as classes ----------
# g: os números por grau (I·Ap·Ad·P·M·GM). mede 'd' com cena '(o Mestre aplica em cena)' nas que não têm gancho no motor. luta e oficio: o número fixo (sem grau) que a ficha lê.
EM_CENA = '(o Mestre aplica em cena)'


def _p(nome, campo, tipo, caminho, teto, faz, classes, g=None, ritmo='luta', custo='—', ordem=None, mede='d', cena=EM_CENA, luta=None, oficio=None, armas=None):
    return dict(nome=nome, campo=campo, tipo=tipo, ritmo=ritmo, custo=custo, caminho=caminho, teto=teto, origens=('C',), armas=armas, ordem=ordem, g=dict(g or {}), medido=None,
                mede=mede, cena=cena, faz=faz, propria=True, classes=tuple(classes), luta=luta, oficio=oficio)


_6 = lambda x: (x,) * 6
CHAMA_G = dict(escudo=(1, 1, 2, 2, 2, 3), lamina=(0.05, 0.05, 0.07, 0.08, 0.09, 0.10), firme=(2, 2, 3, 3, 4, 4))
PROPRIAS = {
    # ---- as Raras ----
    'fio_assentado': _p('o Fio Assentado', 'trabalhar', 'ativa', 'forja', 'normal', '1 bloco de bancada: a arma de um aliado (não a sua) ganha dano a mais (grupo PEÇAS) até a próxima luta',
                        ('malheiro', 'armador_hoste'), g=dict(dano=(0.05, 0.05, 0.06, 0.07, 0.08, 0.10)), ritmo='dia', custo='1 bloco de bancada', ordem='fio'),
    'runa_na_brasa': _p('a Runa na Brasa', 'trabalhar', 'declarada', 'encanto', 'forte', 'diz o feitiço ao abrir a obra de arma, armadura ou escudo; no remate, o teste do encanto rola à '
                        'parte, sem os blocos do encanto e, até o Raro, sem a essência; o encanto que falha por 5 ou mais racha a peça (cai uma categoria)', ('marcador',), ritmo='dia',
                        custo='o encanto rola à parte', ordem='runa', mede='c', cena='a obra encantada (o tempo do encanto)', oficio=dict(runa_na_brasa=True)),
    'chama_voto': _p('a Chama de Voto', 'batalhar', 'ativa', 'fé', 'forte', 'uma aura por vez, a 3 casas: do escudo, Defesa a mais; da lâmina, dano a mais (TÉCNICA); do firme, coragem a mais',
                     ('fiel_santuario',), g=dict(CHAMA_G, casas=_6(3)), ordem='chama', mede='m', cena='duelo de iguais (a chama do escudo)'),
    'pele_brasa': _p('a Pele de Brasa', 'batalhar', 'passiva', 'arma', 'normal', 'na Sanha com 3 pontos ou mais: firme; do Adepto, a primeira ferida grave da luta vira leve; do Perito, também a segunda',
                     ('sanhudo',), g=dict(pontos=_6(3), graves=(0, 0, 1, 2, 2, 2))),
    'sono_pedra': _p('o Sono de Pedra', 'curar', 'passiva', 'arma', 'fraco', 'depois de uma luta com a Sanha, a noite tira o cansaço dela e soma um dia de repouso', ('sanhudo',),
                     g=dict(repouso=_6(1)), ritmo='dia'),
    'presa_jurada': _p('a Presa Jurada', 'batalhar', 'declarada', 'caça', 'forte', 'jura uma presa (um bicho, uma espécie ou uma pessoa com nome): dano a mais contra ela (TÉCNICA) e +2 para '
                       'segui-la; troca só quando ela morre ou passa uma estação', ('espreitador',), g=dict(dano=(0.05, 0.05, 0.07, 0.08, 0.10, 0.15), seguir=_6(2)), ritmo='dia', ordem='presa'),
    'brecha': _p('a Brecha', 'convencer', 'ativa', 'comércio', 'normal', 'uma vez por pedido da caixa, troca o padrão por outra opção sem o custo; do Perito, também na missão', ('medianeiro',),
                 g=dict(missao=(False, False, False, True, True, True)), ritmo='cena'),
    'golpe_rito': _p('o Golpe de Rito', 'batalhar', 'ativa', 'arcano', 'normal', 'depois de ver o acerto, 2 de Mana: o alvo fica exposto até o fim da rodada', ('lamina_centelha',),
                     g=dict(mana=_6(2)), ritmo='mao', custo='2 de Mana'),
    'passo_raio': _p('o Passo do Raio', 'mover', 'ativa', 'arcano', 'normal', '1 de Mana: anda 4 casas sem golpe livre, uma vez por rodada', ('lamina_centelha',),
                     g=dict(mana=_6(1), casas=_6(4)), ritmo='mao', custo='1 de Mana'),
    'o_troco': _p('o Troco', 'batalhar', 'cargas', 'arma', 'forte', 'cada golpe recebido sem revidar dá 1 brasa, até o teto; o golpe seguinte solta todas: +10% de dano por brasa (TÉCNICA)',
                  ('bigorna_viva',), g=dict(teto=(3, 3, 4, 4, 5, 5), por=_6(0.10))),
    'parentela': _p('a Parentela', 'batalhar', 'passiva', 'forja', 'normal', '2 peças da mesma fera: +2 na resistência a uma carga e na coragem; 4 peças: o pavor daquela espécie não pega',
                    ('osseiro',)),
    'vigilia_brasa': _p('a Vigília da Brasa', 'trabalhar', 'passiva', 'forja', 'normal', 'trabalha de noite sem a pena do sono na bancada', ('insone_forja',), ritmo='dia'),
    # ---- as Épicas ----
    'modo_rubro': _p('o Modo Rubro', 'lançar', 'ativa', 'pacto', 'forte', 'o feitiço custa vida e sobe um grau de efeito (nunca acima do 4 até a fase 5); enquanto aceso, a cura recebida vale um décimo',
                     ('sangradeira',), g=dict(vida=_6(0.80), cura=_6(0.10))),
    'as_gotas': _p('as Gotas', 'lançar', 'cargas', 'pacto', 'normal', 'guarda até 5 gotas, do sangue de quem caiu sangrando perto; cada uma paga um rito sem PV', ('sangradeira',), g=dict(max=_6(5))),
    'o_molde': _p('o Molde', 'trabalhar', 'declarada', 'forja', 'forte', 'ao abrir a obra, diz um efeito; se a peça sai na categoria da obra ou acima, com efeito da faixa, ganha o dito, dentro do '
                  'teto; um molde por obra (não soma com o da ferramenta Lendária)', ('mestre_molde',), ritmo='dia'),
    'sinete_mestre': _p('o Sinete de Mestre', 'trabalhar', 'passiva', 'forja', 'normal', 'a peça com o sinete dele vale 25% a mais na loja, dentro do teto; a encomenda de fora vem a ele',
                        ('mestre_molde',), mede='c', cena='a loja', oficio=dict(sinete_pct=0.25)),
    'pendao': _p('o Pendão', 'batalhar', 'passiva', 'arma', 'forte', 'os aliados a 3 casas: coragem a mais; se o pendão cai, todos os seus testam a coragem', ('alferes',),
                 g=dict(coragem=(2, 2, 2, 2, 4, 4), casas=_6(3)), mede='m', cena='três contra três'),
    'formar': _p('Formar', 'batalhar', 'passiva', 'arma', 'normal', 'a ordem nova (a formação dos seus): enquanto ele está de pé, o flanco não tira Defesa dos seus a 3 casas',
                 ('alferes',), g=dict(casas=_6(3)), mede='m', cena='três contra três'),      # (fase 4, pacote D) o gancho: o luta.py (_formado); a CL1 mede no 3 contra 3
    'chamar_fera': _p('Chamar a Fera', 'batalhar', 'ativa', 'verde', 'forte', 'até 2 bichos do ermo do laço, de categoria até a do foco', ('chamador_ermo',), g=dict(bichos=_6(2)), ritmo='dia'),
    'laco_firme': _p('o Laço Firme', 'mover', 'passiva', 'verde', 'fraco', 'a fera do laço não o ataca', ('chamador_ermo',)),
    'oficina_tres_maos': _p('a Oficina de Três Mãos', 'trabalhar', 'passiva', 'forja', 'forte', 'com carpinteiro e rebitador, a tropa começa cada dia de batalha com as armas inteiras; por noite, '
                            'uma peça Comum por grau', ('armador_hoste',), g=dict(pecas=(1, 2, 3, 4, 5, 6)), ritmo='dia'),
    'golpe_cinza': _p('o Golpe de Cinza', 'batalhar', 'ativa', 'fé', 'forte', 'o Golpe de Voto vira susto: o alvo testa a coragem contra 18 + o grau', ('cinza_voto',), g=dict(cd_base=_6(18)), ritmo='mao'),
    'chama_morta': _p('a Chama Morta', 'batalhar', 'ativa', 'fé', 'normal', 'assusta todos a 3 casas, os seus também', ('cinza_voto',), g=dict(casas=_6(3))),
    'eco': _p('o Eco', 'copiar', 'passiva', 'arma', 'forte', 'a forma forte do Eco de Golpe: copia a técnica que o feriu com a força dada; guarda 3, um degrau abaixo', ('eco_ferida',),
              g=dict(copia=(0.20, 0.20, 0.25, 0.30, 0.40, 0.50), guarda=_6(3))),
    'solda_pacto': _p('a Solda de Pacto', 'trabalhar', 'declarada', 'forja', 'forte', 'junta matérias que não se juntam: +1 efeito fora do teto, uma vez por obra, no lugar do molde', ('soldador',), ritmo='dia'),
    'grilhao_soldado': _p('o Grilhão Soldado', 'batalhar', 'ativa', 'forja', 'normal', 'prende a um objeto até vencer Força contra 28', ('soldador',), g=dict(forca=_6(28))),
    # ---- as Únicas do núcleo ----
    'encomenda_rei': _p('a Encomenda do Rei', 'convencer', 'passiva', 'forja', 'forte', 'o rei e as guildas mandam a obra grande a ele (a caixa)', ('rei_malhos',), ritmo='dia'),
    'bigorna_real': _p('a Bigorna Real', 'trabalhar', 'passiva', 'forja', 'forte', 'na obra de núcleo, +1 de prumo e o QUASE da ferramenta Única, sem ela', ('rei_malhos',), g=dict(prumo=_6(1)), ritmo='dia'),
    'a_marca': _p('a Marca', 'trabalhar', 'passiva', 'caça', 'normal', 'naquela parte do corpo não se veste armadura; +2 para seguir e entender o ser e a cria', ('cacador_unico',), g=dict(seguir=_6(2))),
    'carcaca_unica': _p('a Carcaça Única', 'trabalhar', 'passiva', 'caça', 'forte', 'a matéria do ser vira peça Única por definição', ('cacador_unico',)),
    'marca_mae': _p('a Marca-Mãe', 'trabalhar', 'ativa', 'encanto', 'forte', 'o único vivo que a grava (o gancho do D2, para depois)', ('gravador_nome',), ritmo='dia'),
    'nome_que_fica': _p('o Nome que Fica', 'trabalhar', 'passiva', 'encanto', 'forte', 'a peça marcada não se apaga por magia abaixo do grau 4', ('gravador_nome',), g=dict(grau=_6(4))),
    'nome_temido': _p('o Nome Temido', 'batalhar', 'passiva', 'arma', 'forte', 'quem começa a luta contra ele testa a coragem contra 22', ('lamina_mor',), g=dict(cd=_6(22))),
    'desafio': _p('o Desafio', 'convencer', 'ativa', 'arma', 'normal', 'chama a duelo diante de testemunhas: recusar custa 5 de fama a quem foi chamado', ('lamina_mor',), g=dict(fama=_6(5)), ritmo='dia'),
    # ---- as Lendárias, a Mítica e a Primordial ----
    'golpe_mestre': _p('o Golpe do Mestre', 'batalhar', 'passiva', 'peso', 'forte', 'o fecho próprio da Roda, pelo tema da peça do mestre: "do Silêncio" ata, "do Lobo" sangra, "da Serra" expõe, '
                       '"das Cinzas" queima', ('legatario',)),
    'firmeza_mestre': _p('a Firmeza do Mestre', 'batalhar', 'passiva', 'arma', 'forte', '+4 na resistência a toda carga e na coragem (nunca imune)', ('legatario',),
                         g=dict(robusta=_6(4), coragem=_6(4)), mede='m', cena='duelo de iguais', luta=dict(robusta=4, coragem=4)),
    'chama_reino': _p('a Chama do Reino', 'batalhar', 'ativa', 'fé', 'forte', 'a Chama de Voto pega o grupo todo, a 5 casas', ('fiador',), g=dict(CHAMA_G, casas=_6(5)), ordem='chama', mede='m',
                      cena='duelo de iguais'),
    'jura_prende': _p('a Jura que Prende', 'convencer', 'ativa', 'fé', 'forte', 'quem jura diante dele não mente naquele dia', ('fiador',), ritmo='dia'),
    'morte_solta': _p('a Morte Solta', 'batalhar', 'passiva', 'arma', 'forte', 'uma vez por luta, ao cair, rola a morte com +4; estável, levanta no fim da rodada com um quarto do PV',
                      ('voltado_cova',), g=dict(morte=_6(4), levanta=_6(0.25))),
    'medo_para': _p('o Medo Para', 'batalhar', 'passiva', 'arma', 'normal', 'o medo nele para no abalado', ('voltado_cova',)),
    'mortos_falam': _p('os Mortos Falam', 'convencer', 'passiva', 'fé', 'normal', 'os mortos de Belogar o reconhecem e vêm falar', ('voltado_cova',), ritmo='dia'),
    'forja_fria': _p('a Forja Fria', 'trabalhar', 'passiva', 'forja', 'forte', 'a peça fria fere espírito e fada como prata e recusa encanto inimigo', ('ferreiro_frio',), ritmo='dia'),
    'uma_vez_vida': _p('Uma Vez na Vida', 'trabalhar', 'declarada', 'forja', 'apelão', 'uma vez, a obra nasce com o teto de efeitos da categoria que saiu, todos cheios, e o núcleo não se perde; '
                       'a categoria e o teto não mudam', ('ferreiro_frio',), ritmo='dia'),
    'primeiro_fogo': _p('o Primeiro Fogo', 'trabalhar', 'passiva', 'forja', 'apelão', 'onde acende o fogo, a obra tem o quase e o lastro sem ferramenta e +3 de prumo (soma até 5; o total não muda); '
                        'uma vez por estação, a peça nasce com uma Marca-Mãe sem gravador; nenhuma peça dele dorme na sintonia de quem ele escolhe', ('herdeiro_fole',), ritmo='dia'),
}

# ---------- O NÚCLEO (8.5): as 46 feitas à mão ----------
TODAS_MAOS = ARMAS          # 'qualquer mão de arma': as quatro mães (a linha olha a mãe em comum)


def _f(frase, motor=False, **n): return dict(frase=frase, motor=motor, **n)


def _c(nome, rar, maes, numero, feito, assin, passivas=(), fraqueza=None, segredo=False, voto=None, voto_fixo=(), fardo=None, secreta=False, campos=(), medido='(d)', motor=False,
       pista='', frase='', regua=None, dano_fixo=0, **mais):
    chaves = None if numero is None else dict(numero=tuple(numero), feito=tuple(feito), segredo=segredo)
    return dict(nome=nome, raridade=rar, maes=tuple(maes), chaves=chaves, assin=tuple(assin), passivas=tuple(passivas), fraqueza=fraqueza, voto=voto, voto_fixo=tuple(voto_fixo),
                fardo=fardo, secreta=secreta, familias=ESCADA[rar]['familias'], campos=tuple(campos), dano_fixo=dano_fixo, medido=medido, motor=motor, pista=pista, frase=frase,
                regua=regua, tipo='nucleo', **mais)


M2 = lambda c: ('mao', c, 2)
M4 = lambda c: ('mao', c, 4)
M6 = lambda c: ('mao', c, 6)
V = lambda k, n: ('visto', k, n)
CLASSES = {
    # ---- as Comuns (entram no Iniciante; teto Perito; sem voto) ----
    'malhador': _c('o Malhador', 'Comum', ('forja',), (M2('forja'),), (('ou', V('bancada', 50), V('obra', 20)),), ('malho_quente',), ('olho_oficina', 'mao_vila'),
                   _f('longe de lugar de povo, o conserto rende a metade e o Malho não esquenta', motor=True, longe_povo=0.5), campos=('trabalhar',), medido='feitio +0,12 · +0,24 (m)',
                   motor=True, regua='feitio', pista='no lugar onde trabalha, o povo chama assim o ferreiro que conserta para todos', frase='o ferreiro do lugar, que o povo chama pelo ofício'),
    'riscador': _c('o Riscador', 'Comum', ('encanto',), (M2('encanto'),), (('ou', V('gravacao', 5), V('foco', 5)),), ('traco_fiel',), ('pedra_lembra', 'olho_runa'),
                   _f('o encanto falho tira 5 de durabilidade a mais', dur=5), campos=('trabalhar',), motor=True,
                   pista='quem grava runas conta que a mão firma depois de umas cinco gravações', frase='a mão que risca a runa'),
    'guarda_linha': _c('o Guarda-Linha', 'Comum', TODAS_MAOS, (('mao_arma', 1, 2),), (('ou', V('guarda_dias', 30), V('luta_lugar', 5)),), ('bigorna',), ('posto', 'olho_sentinela'),
                       _f('−2 no acerto no turno em que anda mais de 2 casas', acerto=-2, casas=2), campos=('batalhar',), medido='+1,2 · +6,9 (m)', motor=True, regua='duelo',
                       pista='a guarda do lugar conta que o posto se ganha em um mês de guarda', frase='o que segura o posto'),
    'pelejador': _c('o Pelejador', 'Comum', ('fio',), (M2('fio'),), (V('vencida', 5),), ('riposta',), ('primeiro_talho', 'cara_briga'),
                    _f('o guarda e o senhor do lugar começam com −1 de opinião', opiniao=-1), campos=('batalhar',), medido='+3,9 · +7,4 (m)', motor=True, regua='duelo',
                    pista='na taverna, dizem que quem vence cinco lutas de verdade já tem o nome', frase='o de briga, de espada na mão'),
    'mateiro': _c('o Mateiro', 'Comum', ('caça',), (M2('caça'),), (V('rastro', 10),), ('faro_trilha',), ('ermo_conhecido', 'pe_no_mato'),
                  _f('entre muros, −2 em notar e no rastro', notar=-2), campos=('trabalhar',), pista='os caçadores contam que o ermo se conhece em dez saídas com rastro', frase='o que conhece o ermo'),
    'erveiro': _c('o Erveiro', 'Comum', ('coleta', 'cura'), (('ou', M2('coleta'), M2('cura')),), (('ou', V('colheita', 20), V('trato', 10)),), ('esquenta',), ('olho_erva', 'cha_cama'),
                  _f('−2 na coragem', coragem=-2), campos=('curar',), pista='a velha da erva conta que a mão esquenta com vinte colheitas, ou dez doentes tratados', frase='o da erva e do chá'),
    'tropeiro': _c('o Tropeiro', 'Comum', ('comércio',), (M2('comércio'),), (V('negocio', 5),), ('lingua',), ('preco_outro_lado', 'meio_pedagio'),
                   _f('com carga na estrada, o perigo sobe um', perigo=1), campos=('convencer',), medido='(c: a fala do D3)', regua='fala',
                   pista='na feira, dizem que cinco viagens de lucro fazem o tropeiro', frase='o da estrada e da feira'),
    'benzedor': _c('o Benzedor', 'Comum', ('fé',), (M2('fé'),), (V('bencao', 10),), ('benzimento',), ('sente_mau_olhado', 'mao_de_casa'),
                   _f('não cobra a bênção (o serviço dele é sempre de graça)'), campos=('curar',), pista='no santuário, contam que dez bênçãos de graça fazem o benzedor', frase='o que benze de graça'),
    'esgueiro': _c('o Esgueiro', 'Comum', ('manha',), (M2('manha'),), (V('escondido', 5),), ('passo_manso',), ('mao_no_bolso', 'cara_ninguem'),
                   _f('quem o pega lembra −3, não −2', lembra=-3), campos=('mover',), pista='no beco, dizem que cinco vezes no escuro com risco fazem o esgueiro', frase='o que anda sem ser visto'),
    'curtidor': _c('o Curtidor', 'Comum', ('couro',), (M2('couro'),), (('ou', V('bancada_couro', 50), V('obra_couro', 20)),), ('ajuste_fino',), ('olho_pele', 'mao_correia'),
                   _f('−1 na fala com nobre (o curtume fede)', fala=-1), campos=('trabalhar',), motor=True, pista='no curtume, contam que vinte obras de couro fazem o curtidor', frase='o do couro'),
    # ---- as Incomuns (entram no Aprendiz; teto Mestre; sem voto; o exame) ----
    'temperador': _c('o Temperador', 'Incomum', ('forja',), (M4('forja'), ('classe', 'malhador', 1)), (('exame',),), ('paciencia', 'ler_peca'), ('fogo_certo',),
                     _f('fora da própria oficina, o prumo de todas as fontes vale 0 e A Paciência não acende (só a faixa; o total não muda)', motor=True, fora_oficina=True),
                     campos=('trabalhar',), medido='feitio +0,12 · +0,24; com o Malho da linha, +0,48 (m)', motor=True, regua='feitio',
                     pista='o mestre ferreiro conta que a obra-mestra mostrada a quem sabe faz o temperador', frase='o que tempera certo'),
    'runeiro': _c('o Runeiro', 'Incomum', ('encanto',), (M4('encanto'), ('classe', 'riscador', 1)), (('exame',),), ('traco_fiel', 'ler_peca'), ('runa_volta',),
                  _f('cada gravação dá +1 de cansaço', cansaco=1), campos=('trabalhar',), pista='quem tem encanto de Mestre conta que examina a gravação sem erro', frase='o da runa que volta'),
    'besteiro': _c('o Besteiro', 'Incomum', ('tiro',), (M4('tiro'), ('classe', 'molde:tiro', 1)), (('exame',),), ('mira_firme', 'pe_lebre'), ('recarga_muralha',),
                   _f('colado, perde a primeira ação do turno'), campos=('batalhar', 'mover'), medido='(d: o duelo de arqueiros)',
                   pista='na muralha, contam que uma estação atirando faz o besteiro', frase='o da besta na muralha'),
    'estancador': _c('o Estancador', 'Incomum', ('cura',), (M4('cura'), ('classe', 'erveiro', 1)), (('exame',),), ('estanca', 'trato'), ('mao_firme',),
                     _f('o pedido de cura na caixa, recusado, custa −3 de opinião', opiniao=-3), campos=('curar',), pista='o físico conta que vinte feridas tratadas, três graves, fazem a mão', frase='o que estanca'),
    'pregoeiro': _c('o Pregoeiro', 'Incomum', ('comércio',), (M4('comércio'), ('classe', 'tropeiro', 1)), (('exame',),), ('fio_conversa', 'voz_praca'), ('lance_alto',),
                    _f('todo mundo o conhece: −4 em andar escondido em lugar de povo', escondido=-4), campos=('convencer',), medido='(c: a fala do D3)', regua='fala',
                    pista='na praça, dizem que quem vence um leilão já tem a voz', frase='a voz da praça'),
    'anteparo': _c('o Anteparo', 'Incomum', TODAS_MAOS, (('mao_arma', 1, 4), ('classe', 'guarda_linha', 1)), (('exame',),), ('bigorna', 'vigilia'), ('corpo_frente',),
                   _f('não golpeia no turno em que guarda'), campos=('batalhar', 'curar'), medido='+3,1 · +9,6 (m)', motor=True, regua='duelo',
                   pista='os velhos da guarda contam de quem caiu guardando outro, e se levantou anteparo', frase='o corpo na frente'),
    'monteiro': _c('o Monteiro', 'Incomum', ('caça',), (M4('caça'), ('classe', 'mateiro', 1)), (('exame',),), ('faro_trilha', 'picada'), ('bicho_lido',),
                   _f('contra gente, −1 no acerto', acerto=-1), campos=('trabalhar', 'mover'), pista='os monteiros contam que três bichos de grau B fazem o nome', frase='o que lê o bicho'),
    'boticario': _c('o Boticário', 'Incomum', ('alquimia',), (M4('alquimia'), ('classe', 'molde:alquimia', 1)), (('exame',),), ('medida_certa', 'avaliador'), ('nariz_botica',),
                    _f('−1 na opinião de sacerdote (o enxofre)', opiniao=-1), campos=('trabalhar', 'convencer'), pista='na botica, contam que dez levas vendidas fazem o boticário', frase='o da botica'),
    # ---- as Raras (entram no Aprendiz; teto Grão-Mestre; voto ou fardo; a prova uma vez só) ----
    'malheiro': _c('o Malheiro de Guerra', 'Rara', ('peso', 'forja'), (M4('peso'), M4('forja')), (('prova',),), ('trunfos', 'golpe_quebra', 'fio_assentado'), (),
                   _f('os Trunfos só valem com arma de peso'), fardo='a guerra o chama: quando uma frente de ameaça chega ao passo 4 no lugar dele, o senhor o chama (a caixa; recusar, −3 de opinião)',
                   campos=('batalhar', 'trabalhar'), medido='+6,4 · +16,5 (m)', motor=True, regua='duelo', pista='os soldados velhos contam do ferreiro que venceu a luta dura com o malho que fez',
                   frase='o ferreiro que vai à guerra'),
    'marcador': _c('o Marcador de Runas', 'Rara', ('forja', 'encanto'), (M4('forja'), M4('encanto')), (('prova',),), ('runa_na_brasa', 'traco_fiel', 'ler_peca'), ('peca_canta',),
                   _f('na Runa na Brasa, o encanto que falha por 5 ou mais racha a peça (cai uma categoria)'),
                   fardo='a peça marcada leva o sinete dele; quando uma mata alguém com nome, a notícia leva o nome dele, e a família do morto lembra (−2)',
                   campos=('trabalhar',), medido='feitio +0,12 e o tempo', motor=True, regua='feitio', pista='o escrito do gravador velho diz que a peça gravada na primeira tentativa marca o ferreiro',
                   frase='o ferreiro que grava no fogo'),
    'fiel_santuario': _c('o Fiel do Santuário', 'Rara', ('fé',) + TODAS_MAOS, (M4('fé'), ('mao_arma', 1, 4)), (('prova',),), ('golpe_voto', 'chama_voto', 'penhor'), (),
                         _f('o voto'), voto=('escudo', 'lamina_limpa', 'estrada'), voto_fixo=('santuario',), campos=('batalhar', 'convencer'), medido='+7,3 · +17,9 (m)', motor=True,
                         regua='duelo', pista='no santuário, contam do guarda que venceu o morto sem quebrar o voto', frase='o paladino: o voto e a chama'),
    'sanhudo': _c('o Sanhudo', 'Rara', TODAS_MAOS, (('ou', ('mao_arma', 1, 6), ('mao_arma', 2, 4)),), (('prova',),), ('sanha', 'pele_brasa', 'sono_pedra'), (),
                  _f('−2 na fala com quem o viu na Sanha', fala=-2), voto=('nao_recua',), campos=('batalhar', 'curar'), medido='+6,2 · +16,3 (m)', motor=True, regua='duelo',
                  pista='os mercenários contam de quem venceu já quase morto, e não recuou mais', frase='o berserker: não recua'),
    'sangrador': _c('o Sangrador de Campo', 'Rara', ('cura', 'fio'), (M4('cura'), M4('fio')), (('prova',),), ('sopro_volta', 'corte_fundo', 'estanca'), (),
                    _f('−2 na fala com quem ele não tratou (o povo o teme)', fala=-2), fardo='no ermo, o encontro com bicho de matilha vem com um a mais (o cheiro de sangue)',
                    campos=('curar', 'batalhar'), medido='duelo +3,2 · +7,1 (m); o campo dele é o grupo', motor=True, regua='duelo',
                    pista='na guerra, contam do físico que trouxe de volta quem já rolava a morte', frase='o que corta e cose'),
    'espreitador': _c('o Espreitador', 'Rara', ('caça', 'tiro'), (M4('caça'), M4('tiro')), (('prova',),), ('presa_jurada', 'mira_firme', 'faro_trilha'), (),
                      _f('−2 contra gente que não é a presa', acerto=-2), fardo='a presa jurada que escapa volta a caçá-lo; no ermo dela, a primeira rodada é dela',
                      campos=('batalhar', 'trabalhar'), pista='os caçadores contam de quem caçou sozinho o bicho grande', frase='o que jura a presa'),
    'medianeiro': _c('o Medianeiro', 'Rara', ('comércio', 'manha'), (M4('comércio'), M4('manha')), (('prova',),), ('fio_conversa', 'palavra_firme', 'brecha'), (),
                     _f('quem perde a mediação lembra −3', lembra=-3), voto=('acordo',), campos=('convencer',), medido='(c: a fala do D3)', regua='fala',
                     pista='na praça, contam de quem ganhou das duas partes da briga no mesmo dia', frase='o que acha a brecha'),
    'lamina_centelha': _c('a Lâmina de Centelha', 'Rara', ('arcano', 'fio'), (M4('arcano'), M4('fio')), (('prova',),), ('golpe_rito', 'riposta', 'passo_raio'), (),
                          _f('de placa, nenhum feitiço'), fardo='a luta em que lança e golpeia dá +1 de cansaço', campos=('batalhar', 'mover'), medido='(c: perto de +9 · +18)', regua='duelo',
                          pista='o arcanista velho conta de quem lançou e golpeou na mesma rodada e venceu', frase='a espada e o rito'),
    'bigorna_viva': _c('a Bigorna-Viva', 'Rara', TODAS_MAOS, (), (('torto', 'vinte_golpes'),), ('o_troco', 'bigorna', 'teima'), (), _f('−2 no acerto enquanto junta', acerto=-2),
                       fardo='soltar 5 brasas dá +1 de cansaço na manhã seguinte', secreta=True, campos=('batalhar',), pista='dizem que houve quem apanhou vinte golpes sem revidar, e viveu',
                       frase='a que apanha e devolve'),
    'osseiro': _c('o Osseiro', 'Rara', ('forja', 'couro'), (), (('torto', 'tres_feras'),), ('parentela', 'ler_peca'), ('olho_pele',), _f('—'),
                  fardo='aquela espécie o caça (no ermo dela, o encontro vem a ele)', secreta=True, campos=('batalhar', 'trabalhar'),
                  pista='contam do ferreiro que forjou com três feras que ele mesmo matou', frase='o do osso das feras'),
    'insone_forja': _c('o Insone da Forja', 'Rara', ('forja',), (), (('torto', 'tres_noites'),), ('vigilia_brasa', 'malho_quente', 'paciencia'), (), _f('a cama cura pela metade'),
                       fardo='os olhos fundos: −1 na fala com quem o vê de dia', secreta=True, campos=('trabalhar',), pista='contam do ferreiro que não dormiu três dias e tirou uma Rara do fogo',
                       frase='o que não dorme'),
    # ---- as Épicas (entram no Adepto; o feito do mundo e o segredo) ----
    'sangradeira': _c('a Sangradeira', 'Épica', ('pacto', 'fio'), (M6('pacto'), M4('fio')), (('noticia',),), ('rito_veia', 'modo_rubro', 'as_gotas', 'corte_fundo'), (),
                      _f('sem cura de magia na cena do rito; a MANCHA que o povo vê (−2 na fala com quem viu)', fala=-2), segredo=True, fardo='a mancha que o povo vê',
                      campos=('batalhar', 'lançar'), medido='+14,0 · +25,2 (m)', motor=True, regua='duelo', pista='uma sangradeira viva ensina, ou o escrito', frase='a bruxa de sangue'),
    'mestre_molde': _c('o Mestre de Molde', 'Épica', ('forja', 'encanto'), (M6('forja'), M4('encanto')), (('sinete_fora', 3),), ('o_molde', 'tempera_certa', 'risco_talho', 'sinete_mestre'), (),
                       _f('o rival que forja copia, por estação, um efeito de uma peça dele'), segredo=True, fardo='o rival copia', campos=('trabalhar', 'copiar'),
                       medido='feitio +0,44 · +0,63 (m)', motor=True, regua='feitio', pista='o caderno de um mestre, ou a lição de quem tem forja de Mestre e o estima', frase='o do molde e do sinete'),
    'alferes': _c('o Alferes', 'Épica', TODAS_MAOS, (('mao_arma', 1, 6), ('mao_arma', 2, 4)), (('noticia',),), ('brado', 'bigorna', 'pendao', 'formar'), (),
                  _f('se o pendão cai, todos os seus testam a coragem'), segredo=True, fardo='o pendão que cai', campos=('batalhar',), medido='3 contra 3: +13,4 · +26,2 (m)', motor=True,
                  regua='grupo', pista='um alferes velho passa o pendão', frase='o do pendão'),
    'chamador_ermo': _c('o Chamador do Ermo', 'Épica', ('verde', 'caça'), (M6('verde'), M4('caça')), (('noticia',),), ('chamar_fera', 'laco_firme', 'faro_trilha', 'picada'), (),
                        _f('o ermo caçado o enfraquece'), segredo=True, fardo='o ermo caçado', campos=('batalhar', 'trabalhar', 'mover'), pista='o druida do lugar, de opinião 3 ou mais',
                        frase='o que chama a fera'),
    'armador_hoste': _c('o Armador de Hoste', 'Épica', ('forja',) + TODAS_MAOS, (M6('forja'), ('mao_arma', 1, 4)), (('noticia',),), ('oficina_tres_maos', 'varrida', 'reparo', 'fio_assentado'), (),
                        _f('o inimigo manda matar o ferreiro (a frente o põe como alvo)'), segredo=True, fardo='o alvo da frente', campos=('trabalhar', 'batalhar'),
                        pista='o caderno da oficina de três mãos', frase='a oficina da tropa'),
    'cinza_voto': _c('a Cinza-de-Voto', 'Épica', ('fé',) + TODAS_MAOS, None, (), ('golpe_cinza', 'chama_morta', 'teima', 'ameaca_surda'), (), _f('sem a Mana da fé, para sempre'),
                     fardo='a chama virou medo', secreta=True, campos=('batalhar', 'convencer'), pista='o Fiel que quebra o voto (o script vê)', frase='o paladino caído',
                     abre='quebrar o voto do Fiel do Santuário (classe.virada abre a oferta)'),
    'eco_ferida': _c('o Eco de Ferida', 'Épica', TODAS_MAOS, (), (('torto', 'tres_tecnicas'),), ('eco', 'olho_luta', 'teima', 'colher_jeito'), (), _f('a técnica copiada custa o dobro'),
                     fardo='a técnica copiada pesa', secreta=True, campos=('copiar', 'batalhar'), pista='dizem que houve quem caiu por três técnicas e voltou com elas', frase='o que guarda o golpe que o feriu'),
    'soldador': _c('o Soldador da Encruzilhada', 'Épica', ('forja', 'pacto'), (), (('torto', 'pacto_encruzilhada'),), ('solda_pacto', 'grilhao_soldado', 'malho_quente', 'ler_peca'), (),
                   _f('a entidade vem cobrar (o preço no SÓ O MESTRE)'), fardo='a entidade cobra', secreta=True, campos=('trabalhar', 'batalhar'),
                   pista='contam do ferreiro que fez pacto na encruzilhada', frase='o ferreiro do pacto'),
    # ---- as Únicas (uma viva por vez) ----
    'rei_malhos': _c('o Rei dos Malhos', 'Única', ('forja',), (M6('forja'),), (('medida', 'malhos'),), ('encomenda_rei', 'bigorna_real', 'ler_peca', 'brio'), (),
                     _f('o segundo do rol sabe, e o rei quer exclusividade'), campos=('trabalhar', 'convencer'), pista='o rol dos malhos, no fim da estação', frase='o primeiro do rol dos malhos'),
    'cacador_unico': _c('o Caçador do Único', 'Única', ('caça',), (M6('caça'),), (('medida', 'cacador_unico'),), ('a_marca', 'carcaca_unica', 'faro_trilha', 'pe_lebre'), (),
                        _f('o ser, ou a cria, vem atrás'), campos=('trabalhar', 'mover'), pista='quem sobreviveu a um ser único e ficou com uma parte dele', frase='o que tem a marca do ser'),
    'gravador_nome': _c('o Gravador do Nome', 'Única', ('encanto', 'forja'), (M6('encanto'), M6('forja')), (('medida', 'gravador_nome'),),
                        ('marca_mae', 'nome_que_fica', 'traco_fiel', 'ler_peca'), (), _f('cada Marca-Mãe custa um ano de vida'), campos=('trabalhar',),
                        medido='(d; depois da marca-mãe)', pista='o escrito da Marca-Mãe', frase='o que grava a Marca-Mãe'),
    'lamina_mor': _c('a Lâmina-Mor', 'Única', TODAS_MAOS, (('mao_arma', 1, 6),), (('medida', 'ranking'),), ('nome_temido', 'desafio', 'riposta', 'teima'), (),
                     _f('todo novato quer o lugar: o desafio chega à caixa'), campos=('batalhar', 'convencer'), pista='o primeiro do ranking, no fim da estação', frase='o primeiro do ranking'),
    # ---- as Lendárias (uma por mundo cada; a cadeia), a Mítica e a Primordial ----
    'legatario': _c('o Legatário da Bigorna', 'Lendária', ('forja', 'peso'), (('mao', 'forja', 8), M4('peso')), (('legado',),),
                    ('roda', 'golpe_mestre', 'firmeza_mestre', 'ler_peca', 'reparo'), ('dano_10_propria',),
                    _f('o preço de entrada: a mão de arma volta um grau (e volta em metade dos blocos)', mao=PRECO_LENDARIA), campos=('batalhar', 'trabalhar'), dano_fixo=10,
                    medido='+20,4 · +28,0 (m); o conjunto Épico sem classe vence 83,7%', motor=True, regua='duelo', cadeia=True,
                    pista='o legado do mestre ferreiro morto (a peça, o caderno ou a oficina)', frase='a dança do malho do mestre'),
    'fiador': _c('o Fiador de Juras', 'Lendária', ('fé',) + TODAS_MAOS, (('mao', 'fé', 8), ('tem', 'fiel_santuario', 2), ('voto_ano', VOTO_ANO)), (('legado',),),
                 ('golpe_voto', 'chama_reino', 'jura_prende', 'bigorna', 'penhor'), ('dano_10',), _f('se quebra um voto, vira Cinza-de-Voto na hora, e a chama vira medo dos seus'),
                 voto=('escudo', 'lamina_limpa', 'estrada'), voto_fixo=('santuario',), campos=('batalhar', 'convencer'), dano_fixo=10, medido='+15,1 · +24,0 (m)', motor=True,
                 regua='duelo', cadeia=True, pista='o legado de uma lenda morta que fechou a fenda dos mortos ou curou a peste', frase='o que prende a jura'),
    'voltado_cova': _c('o Voltado da Cova', 'Lendária', TODAS_MAOS, (), (('torto', 'tres_quedas'),), ('morte_solta', 'medo_para', 'mortos_falam', 'teima', 'vigilia'), (),
                       _f('a cura de magia nele vale a metade'), secreta=True, campos=('batalhar', 'convencer', 'curar'), pista='dizem que houve quem caiu três vezes e voltou sozinho',
                       frase='o que voltou da cova'),
    'ferreiro_frio': _c('o Ferreiro do Frio', 'Mítica', ('forja',), None, (), ('forja_fria', 'uma_vez_vida', 'malho_quente', 'ler_peca', 'tempera_certa'), (),
                        _f('o fogo não o aquece (o frio vira pena do corpo)'), campos=('trabalhar',), medido='por evento', pista='um núcleo Mítico e um rito numa noite do latido',
                        frase='o que forja frio', abre='só por evento do Mestre (o núcleo Mítico e o rito)'),
    'herdeiro_fole': _c('o Herdeiro do Primeiro Fole', 'Primordial', ('forja',), None, (), ('primeiro_fogo',), (), _f('o fogo o reconhece; a coroa e a igreja querem o fogo de volta'),
                        campos=('trabalhar',), medido='por evento', pista='onde a crônica diz que o primeiro fogo dorme', frase='o dono do primeiro fogo', abre='só por evento do Mestre'),
}
for _k, _r in CLASSES.items(): _r['chave'] = _k
assert len(CLASSES) == 46, len(CLASSES)
# os 8 pares feitos à mão entre as cruzadas (para a conta dos 130: o Fiel e o Sanhudo presos a um par só aqui; as chaves deles aceitam qualquer mão)
CRUZ_MAO = dict(malheiro=('peso', 'forja'), marcador=('forja', 'encanto'), sangrador=('cura', 'fio'), espreitador=('caça', 'tiro'), medianeiro=('comércio', 'manha'),
                lamina_centelha=('arcano', 'fio'), fiel_santuario=('fé', 'fio'), sanhudo=('haste', 'peso'))


# ---------- O GERADOR (8.7) ----------
LISTAS = {      # a semente escolhe uma assinatura de cada mãe nesta lista
    'fio': ('riposta', 'corte_fundo', 'varrida'), 'haste': ('rasteira', 'manter'), 'peso': ('tranco', 'golpe_quebra', 'varrida'), 'tiro': ('mira_firme', 'pe_lebre'),
    'forja': ('malho_quente', 'paciencia', 'ler_peca', 'reparo', 'brio'), 'couro': ('ajuste_fino', 'reparo'), 'caça': ('faro_trilha', 'pe_lebre', 'picada'),
    'coleta': ('picada', 'marcha_longa'), 'comércio': ('lingua', 'avaliador', 'fio_conversa'), 'cura': ('estanca', 'esquenta', 'trato', 'ferro_brasa'),
    'alquimia': ('medida_certa', 'avaliador'), 'encanto': ('traco_fiel', 'ler_peca'), 'manha': ('passo_manso', 'romper_linha'),
    'arcano': ('corrente', 'mao_rito', 'mana_curta'), 'fé': ('corrente', 'mao_rito', 'mana_curta'), 'verde': ('corrente', 'mao_rito', 'mana_curta'), 'pacto': ('corrente', 'mao_rito', 'mana_curta'),
}
MOLDE_COMUM = ('haste', 'peso', 'tiro', 'alquimia', 'arcano', 'verde', 'pacto')      # as 7 Comuns que saem do molde: a primeira da lista e as duas passivas do caminho
MOLDE_FEITO = {'haste': V('vencida', 5), 'peso': V('vencida', 5), 'tiro': V('vencida', 5), 'alquimia': V('leva', 10), 'arcano': V('rito', 10), 'verde': V('rito', 10), 'pacto': V('rito', 10)}
FRAQUEZAS = {      # a fraqueza da mãe mais forte (a gerada só a diz; o Mestre aplica em cena)
    'fio': 'o guarda e o senhor do lugar começam com −1 de opinião', 'haste': 'colado, −2 no acerto com a haste', 'peso': 'errou o golpe pesado: −1 na Defesa até o próximo turno',
    'tiro': 'colado, perde a primeira ação do turno', 'forja': 'longe de lugar de povo, o conserto rende a metade', 'couro': '−1 na fala com nobre (o curtume fede)',
    'caça': 'entre muros, −2 em notar e no rastro', 'coleta': '−2 na coragem', 'comércio': 'com carga na estrada, o perigo sobe um',
    'cura': 'o pedido de cura recusado custa −3 de opinião', 'alquimia': '−1 na opinião de sacerdote (o enxofre)', 'encanto': 'o encanto falho tira 5 de durabilidade a mais',
    'manha': 'quem o pega lembra −3, não −2', 'arcano': 'de placa, nenhum feitiço', 'fé': 'não cobra a bênção', 'verde': 'o ermo caçado o enfraquece',
    'pacto': 'a mancha que o povo vê: −2 na fala com quem viu o rito',
}
FORTE_ORDEM = ('mao', 'oficio', 'tradicao')     # a mãe mais forte: a mão de arma, depois o ofício, depois a tradição; no empate, a primeira
FARDOS = (
    'quem ele venceu conta a história torta: −1 de opinião no lugar do vencido',
    'o povo vem pedir: uma vez por estação, um pedido de graça na caixa (recusar, −2 de opinião)',
    'o nome corre na frente: o rival da medida sabe onde ele está',
    'a guilda o quer: a loja do lugar dele paga 5 pontos a menos até ele servir uma semana',
    'o mestre antigo cobra: uma vez por ano, um favor na caixa',
    'a marca fica no corpo: quem o vê sabe de onde vem (−2 em andar escondido)',
    'o sono é curto: a primeira noite depois de uma luta não tira cansaço',
    'o bicho sente: no ermo, o encontro vem um passo mais perto',
    'o sacerdote desconfia: −1 de opinião de quem serve um santuário',
    'a dívida segue: quem o ajudou pede de volta (a caixa)',
)


# as LIGAS (a própria de cada cruzada, pelo tipo do par; a semente escolhe A ou B; o trio usa a liga do primeiro par). Só a frase: o Mestre aplica em cena (motor False)
def tipo_par(a, b):
    ga, gb = sorted((GRUPO[a], GRUPO[b]), key=FORTE_ORDEM.index)
    return f'{ga}_{gb}'


def _liga(nome, frase, campo, por=None): return dict(nome=nome, frase=frase, campo=campo, por=dict(por or {}), motor=False, luta=None, oficio=None)


LIGAS = {
    'mao_mao': (_liga('a Mão Dupla', 'a mão mais baixa das duas luta como a mais alta (acerto e Defesa), com a arma dela', 'batalhar'),
                _liga('a Troca Ligeira', 'trocar entre as duas armas não gasta ação, e o primeiro golpe depois da troca tem +2', 'batalhar')),
    'mao_oficio': (_liga('o Ofício na Luta', 'o ofício ajuda na luta', 'batalhar', dict(
                       forja='+5% de dano com arma da própria mão', couro='+1 na Defesa com couro da própria mão', caça='+5% de dano contra bicho',
                       coleta='uma ação a mais na primeira rodada no ermo', comércio='o rendido paga resgate (1d6 × 5 de prata)', cura='a atadura sem ação, uma vez por luta',
                       alquimia='o óleo de lâmina dura a luta inteira', encanto='o encanto da arma solta duas vezes', manha='o golpe pelas costas com um dado a mais')),
                   _liga('a Luta no Ofício', 'no dia de uma luta vencida, o ofício rende um passo a mais (na bancada +1 de prumo; na coleta, 1 a mais; na loja, +5 pontos; no tratamento, +½ dia)', 'trabalhar')),
    'mao_tradicao': (_liga('o Golpe de Rito', 'depois de ver o acerto, 2 de Mana', 'batalhar', dict(
                         fé='+20% de dano (o dobro contra maldito)', arcano='o alvo exposto até o fim da rodada', verde='o alvo preso por 1 turno (calejo de pernas)',
                         pacto='um filete de 1/4 por 3 rodadas, pago com 2% do PV')),
                     _liga('a Arma de Foco', 'a arma vale foco um degrau abaixo, e lançar com ela na mão não pede a mão livre', 'lançar')),
    'oficio_oficio': (_liga('a Obra Cruzada', 'o que um ofício produz, usado no outro, rende um passo a mais (na bancada +1 de prumo; na botica +1 poção; na loja +5 pontos; no tratamento +½ dia)', 'trabalhar'),
                      _liga('o Atalho', 'a obra de um dos dois leva um bloco a menos (mínimo 1) com a mão de Treinado no outro', 'trabalhar')),
    'oficio_tradicao': (_liga('o Rito do Ofício', 'a tradição entra no ofício', 'trabalhar', dict(
                            fé='a obra nasce benta (conta inteira contra o que não tem corpo por 7 dias)', arcano='a obra guarda um truque', verde='a matéria do ermo do laço dá +1 de prumo',
                            pacto='o sangue na têmpera (5% do PV por +1 de prumo, até 2)')),
                        _liga('a Mana na Mão', '1 de Mana por bloco tira 1 de cansaço do bloco pesado', 'lançar')),
}
for _t, _vs in LIGAS.items():
    for _i, _v in enumerate(_vs): PASSIVAS[f'liga_{_t}_{"ab"[_i]}'] = _v


def liga_frase(chave_liga, maes):
    """a frase da liga para estas mães (o Ofício na Luta da forja, o Golpe de Rito da fé...)"""
    L = PASSIVAS[chave_liga]; por = [L['por'][m] for m in maes if m in L['por']]
    return f"{L['nome']}: {L['frase']}" + (f" ({por[0]})" if por else '')


# os MOLDES de Lendária (na ordem de historia.FEITOS): a palavra do feito (a de tabelas_dons.LENDA_FEITO), o golpe perdido (teto apelão), a família que resiste (+4), a H do campo do
# feito, o epíteto do nome, e a mãe de reserva (quando a peça da lenda não é arma)
MOLDES_LENDA = (
    ('matou o', 'golpe_coracao', 'animo', 'faro_trilha', 'Mata-{fera}', 'caça'),
    ('ponte', 'ninguem_passa', 'pernas', 'vigilia', 'da Ponte', 'haste'),
    ('desceu', 'fio_volta', 'animo', 'passo_manso', 'que Voltou da Ruína', 'manha'),
    ('fenda', 'selo_fenda', 'mana', 'benzimento', 'Fecha-Fenda', 'fé'),
    ('serra no inverno', 'marcha_inverno', 'animo', 'marcha_longa', 'da Marcha do Inverno', 'coleta'),
    ('torneio', 'terceira_vez', 'cabeca', 'riposta', 'Tricampeão', 'fio'),
    ('cerco', 'romper_cerco', 'pernas', 'romper_linha', 'Quebra-Cerco', 'peso'),
    ('orcs', 'caca_ultimo', 'animo', 'brado', 'Caça-Orcs', 'fio'),
    ('veio de ferro', 'olho_veio', 'coragem', 'ler_peca', 'do Veio', 'forja'),
    ('peste', 'mao_peste', 'veneno', 'esquenta', 'da Peste', 'cura'),
)
VERBOS_LENDA = ('matou', 'segurou', 'desceu', 'fechou', 'levou', 'venceu', 'quebrou', 'expulsou', 'achou', 'curou')
FERAS_PALAVRA = ('dragão', 'verme', 'grifo', 'basilisco', 'orc', 'necromante', 'lobisomem', 'gigante', 'hidra')
PECA_CAMINHO = {'Lâmina': 'fio', 'Espada': 'fio', 'Gume': 'fio', 'Machado': 'fio', 'Acha': 'fio', 'Montante': 'fio', 'Grande': 'fio', 'Lança': 'haste', 'Haste': 'haste',
                'Arco': 'tiro', 'Maça': 'peso', 'Malho': 'peso', 'Martelo': 'peso'}
LINHAGEM_RODA = dict(peso='aturde', fio='sangra', haste='derruba', tiro='prende')      # a linhagem da Roda do Legatário pela família da peça do mestre
TEMA_GOLPE = {'do Silêncio': 'ata', 'do Lobo': 'sangra', 'da Serra': 'expõe', 'das Cinzas': 'queima'}       # o Golpe do Mestre pelo tema da peça
PROPRIAS.update({
    'golpe_coracao': _p('o Golpe no Coração', 'batalhar', 'passiva', 'arma', 'apelão', 'contra bicho ou criatura grande, a proteção conta pela metade e o crítico abre no 18', ('lenda',)),
    'ninguem_passa': _p('Ninguém Passa', 'batalhar', 'reacao', 'arma', 'apelão', 'na ordem segurar, quem passa leva golpe livre, e a Defesa sobe +2 por inimigo colado (até +6)', ('lenda',)),
    'fio_volta': _p('o Fio da Volta', 'mover', 'passiva', 'arma', 'apelão', 'na masmorra, a saída se abre no mapa, e o primeiro golpe de cada luta lá dentro é de surpresa', ('lenda',)),
    'selo_fenda': _p('o Selo da Fenda', 'batalhar', 'passiva', 'arma', 'apelão', 'contra morto e espírito, carga de cabeça 6 por golpe, e o golpe conta inteiro', ('lenda',)),
    'marcha_inverno': _p('a Marcha do Inverno', 'mover', 'passiva', 'arma', 'apelão', 'a comitiva anda 3 dias sem cansaço nem fome; na luta, os seus não fraquejam no primeiro susto', ('lenda',)),
    'terceira_vez': _p('a Terceira Vez', 'batalhar', 'passiva', 'arma', 'apelão', 'no um contra um, cada rodada soma +1 no acerto (até +4), e a Riposta não gasta reação', ('lenda',)),
    'romper_cerco': _p('Romper o Cerco', 'mover', 'ativa', 'arma', 'apelão', 'atravessa a linha inimiga (o Romper a Linha no topo), e os seus que o seguem também', ('lenda',)),
    'caca_ultimo': _p('a Caça ao Último', 'batalhar', 'passiva', 'arma', 'apelão', 'quem foge dele leva o golpe livre com +4 e o dano inteiro; o povo que ele venceu testa a coragem contra 26 ao vê-lo', ('lenda',)),
    'olho_veio': _p('o Olho do Veio', 'trabalhar', 'passiva', 'forja', 'apelão', 'a matéria que ele colhe dá +2 de prumo na obra', ('lenda',), ritmo='dia'),
    'mao_peste': _p('a Mão da Peste', 'curar', 'passiva', 'cura', 'apelão', 'trata 5 por dia e a doença não o pega; na luta, a atadura fecha todos os filetes dos seus colados', ('lenda',)),
    'peca_e_mao': _p('a Peça e a Mão', 'batalhar', 'passiva', 'arma', 'forte', 'com a peça da lenda na mão, o poder de lenda dela não dobra o lugar na sintonia e vale sempre; sem ela, o dito vale '
                     'uma vez por dia', ('lenda',)),
})

# as ÚNICAS das medidas (8.8) e os três feitos únicos. nucleo: a do núcleo (não se gera). motor: a oferta que o script monta nesta fase (o ranking e a caça; as outras, dado)
MEDIDAS_UNICAS = {
    'malhos': dict(nome_unica='o Rei dos Malhos', caminho='forja', motor=False, nucleo='rei_malhos', assin=None),
    'ranking': dict(nome_unica='a Lâmina-Mor', caminho='arma', motor=True, nucleo='lamina_mor', assin=None),
    'caca': dict(nome_unica='o Caçador-Mor', caminho='caça', motor=True, nucleo=None, assin=('faro_trilha', 'picada', 'trofeu', 'rastro_frio')),
    'bolsa': dict(nome_unica='o Senhor da Balança', caminho='comércio', motor=False, nucleo=None, assin=('lingua', 'avaliador', 'balanca_certa', 'credito')),
    'cura': dict(nome_unica='o Sarador-Mor', caminho='cura', motor=False, nucleo=None, assin=('estanca', 'trato', 'febre_quebrada', 'leito_cheio')),
    'masmorra': dict(nome_unica='o Desbravador', caminho='manha', motor=False, nucleo=None, assin=('passo_manso', 'romper_linha', 'mapa_cabeca', 'porta_certa')),
    'medo': dict(nome_unica='o Escudo do Reino', caminho='arma', motor=False, nucleo=None, assin=('bigorna', 'brado', 'muralha_viva', 'barreira')),
    'encanto': dict(nome_unica='o Runeiro-Mor', caminho='encanto', motor=False, nucleo=None, assin=('traco_fiel', 'ler_peca', 'runa_mor', 'gravacao_firme')),
}
FEITOS_UNICOS = ('cacador_unico', 'gravador_nome', 'mata_serpe')
FEITO_UNICO = {
    'cacador_unico': dict(nome_unica='o Caçador do Único', caminho='caça', nucleo='cacador_unico', assin=None, como='sobreviver a um ser único da história e ficar com uma parte dele'),
    'gravador_nome': dict(nome_unica='o Gravador do Nome', caminho='encanto', nucleo='gravador_nome', assin=None, como='o escrito da Marca-Mãe'),
    'mata_serpe': dict(nome_unica='o Mata-Serpe', caminho='arma', nucleo=None, assin=('teima', 'golpe_quebra', 'escama_aberta', 'fogo_nao_pega'), como='o primeiro a matar um dragão no mundo'),
}
_U = lambda nome, campo, caminho, faz, k: _p(nome, campo, 'passiva', caminho, 'forte', faz, (k,), ritmo='dia')
PROPRIAS.update({
    'trofeu': _U('o Troféu', 'trabalhar', 'caça', 'a matéria do bicho que ele mata vale um passo a mais na loja', 'unica:caca'),
    'rastro_frio': _U('o Rastro Frio', 'trabalhar', 'caça', 'segue o rastro de um bicho até 3 dias velho', 'unica:caca'),
    'balanca_certa': _U('a Balança Certa', 'convencer', 'comércio', 'nenhuma loja o engana no peso nem no preço', 'unica:bolsa'),
    'credito': _U('o Crédito', 'convencer', 'comércio', 'compra fiado na loja do lugar até 50 de prata, a pagar em 14 dias', 'unica:bolsa'),
    'febre_quebrada': _U('a Febre Quebrada', 'curar', 'cura', 'a doença de quem ele trata não piora naquele dia', 'unica:cura'),
    'leito_cheio': _U('o Leito Cheio', 'curar', 'cura', 'trata 2 a mais por dia', 'unica:cura'),
    'mapa_cabeca': _U('o Mapa de Cabeça', 'mover', 'manha', 'na masmorra, sabe o caminho de volta sem mapa', 'unica:masmorra'),
    'porta_certa': _U('a Porta Certa', 'mover', 'manha', 'a primeira fechadura de cada masmorra abre sem teste', 'unica:masmorra'),
    'muralha_viva': _U('a Muralha Viva', 'batalhar', 'arma', 'na luta contra uma frente, os seus a 3 casas não fogem no primeiro susto', 'unica:medo'),
    'barreira': _U('a Barreira', 'batalhar', 'arma', '+1 na Defesa dos seus colados a ele', 'unica:medo'),
    'runa_mor': _U('a Runa-Mor', 'trabalhar', 'encanto', 'a gravação dele pega com +2', 'unica:encanto'),
    'gravacao_firme': _U('a Gravação Firme', 'trabalhar', 'encanto', 'o encanto que ele grava não se apaga por magia abaixo do grau 3', 'unica:encanto'),
    'escama_aberta': _U('a Escama Aberta', 'batalhar', 'arma', 'contra dragão, a proteção conta pela metade', 'feito_unico:mata_serpe'),
    'fogo_nao_pega': _U('o Fogo Não Pega', 'batalhar', 'arma', 'o fogo de dragão nele vale a metade', 'feito_unico:mata_serpe'),
})


# o BANCO DOS FEITOS TORTOS (≥ 32; a semente tira 12 por mundo). nucleo: a secreta do núcleo que o feito dá (uma chave só); sem nucleo: 'torto:T:CAMINHO', pelo caminho de quem fez.
# raiz: o fim do nome (o agente do caminho + a raiz do feito). extra: as assinaturas que somam à da lista do caminho (a própria do feito primeiro)
def _t(como, raridade, nucleo=None, raiz=None, extra=(), fardo=None):
    return dict(como=como, raridade=raridade, nucleo=nucleo, raiz=raiz, assin_extra=tuple(extra), fardo=fardo)


TORTOS = {
    # os do D5 (2.12); a Cinza-de-Voto não é torto: abre quando o voto do Fiel quebra
    'vinte_golpes': _t('apanhar 20 golpes numa luta sem golpear, e viver', 'Rara', 'bigorna_viva'),
    'tres_feras': _t('forjar com a matéria de três bichos de espécies diferentes que ele mesmo matou', 'Rara', 'osseiro'),
    'tres_noites': _t('três dias sem dormir na forja, e uma obra Rara no fim', 'Rara', 'insone_forja'),
    'sete_dias_masmorra': _t('sete dias seguidos numa masmorra sem sair', 'Rara', raiz='do Fundo', extra=('olho_escuro', 'passo_manso'), fardo='a masmorra o chama de volta'),
    'peca_de_morto': _t('usar num feito a peça de um morto, sem a família dele saber', 'Rara', raiz='do Morto', extra=('divida_morto', 'teima'), fardo='o morto cobra: a família dele, se souber, vira inimiga'),
    'tres_tecnicas': _t('sobreviver a três técnicas diferentes que o derrubaram', 'Épica', 'eco_ferida'),
    'pacto_encruzilhada': _t('um pacto feito em cena numa encruzilhada, sendo ferreiro', 'Épica', 'soldador'),
    'mata_mestre': _t('matar quem é o seu mestre (o laço)', 'Épica', raiz='sem Mestre', extra=('sem_laco', 'olho_luta', 'teima'), fardo='ninguém mais o ensina'),
    'ultimo_de_pe': _t('vencer sozinho contra três ou mais, com todos os seus caídos', 'Épica', raiz='que Ficou de Pé', extra=('ultimo_folego', 'teima', 'brado'), fardo='os mortos daquela luta pesam: −1 na coragem no aniversário dela'),
    'tres_quedas': _t('cair e rolar a morte em três lutas, ficar estável nas três sem amparo, e viver', 'Lendária', 'voltado_cova'),
    'coracao_serpe': _t('comer o coração do dragão que matou', 'Lendária', raiz='da Serpe', extra=('sangue_serpe', 'teima', 'olho_luta', 'brado'), fardo='a cria do dragão o sente'),
    # os outros do banco, no mesmo jeito
    'sete_noites_cova': _t('passar sete noites seguidas no cemitério de um lugar, sozinho', 'Rara', raiz='das Lápides', extra=('ouvido_cova', 'vigilia'), fardo='os mortos o procuram de noite'),
    'fome_de_sete': _t('sete dias sem comer, trabalhando o ofício todo dia', 'Rara', raiz='da Fome', extra=('barriga_pedra', 'marcha_longa'), fardo='a fome volta: come o dobro na estalagem'),
    'rio_no_inverno': _t('atravessar um rio a nado no inverno, carregando alguém', 'Rara', raiz='do Rio Frio', extra=('peito_rio', 'vigilia'), fardo='quem ele salvou lhe deve, e a família do outro lado também'),
    'lobo_de_mao': _t('matar um bicho de matilha só com as mãos', 'Rara', raiz='de Mão Nua', extra=('mao_nua', 'teima'), fardo='a matilha lembra: no ermo dela, vêm dois a mais'),
    'olhos_vendados': _t('vencer uma luta de verdade de olhos vendados', 'Rara', raiz='do Escuro', extra=('luta_cega', 'riposta'), fardo='a luz forte o cega: −1 no acerto ao meio-dia'),
    'tres_juras': _t('cumprir três juras de vida seguidas sem quebrar nenhuma', 'Épica', raiz='da Palavra', extra=('palavra_ferro', 'penhor', 'palavra_firme'), fardo='a palavra pesa: quebrar uma jura custa o dobro'),
    'perdoar_inimigo': _t('poupar quem matou alguém do seu sangue, tendo-o rendido', 'Épica', raiz='do Perdão', extra=('mao_poupa', 'penhor', 'vigilia'), fardo='a família não perdoa ele: −2 de opinião do seu sangue'),
    'vender_tudo': _t('vender tudo o que tem num dia, e começar de novo', 'Rara', raiz='do Nada', extra=('comeco_novo', 'lingua'), fardo='a bolsa não para cheia: guarda no máximo 200 de prata sem gastar'),
    'forja_na_chuva': _t('rematar uma obra Rara debaixo de chuva, sem teto', 'Rara', raiz='da Chuva', extra=('fogo_chuva', 'malho_quente'), fardo='o tempo seco o cansa: +1 de cansaço na bancada no verão'),
    'dormir_com_fera': _t('dormir uma noite inteira na toca de uma fera viva', 'Rara', raiz='da Toca', extra=('cheiro_toca', 'picada'), fardo='o cheiro fica: o cão do lugar late para ele'),
    'estacao_no_ermo': _t('viver uma estação inteira no ermo, sem entrar em lugar de povo', 'Épica', raiz='do Ermo Fundo', extra=('casa_ermo', 'faro_trilha', 'marcha_longa'), fardo='entre muros, dorme mal: a noite tira metade do cansaço'),
    'cura_inimigo': _t('tratar e salvar quem tentou matá-lo', 'Rara', raiz='da Mão Aberta', extra=('mao_aberta', 'esquenta'), fardo='os seus desconfiam: −1 de opinião de quem lutou ao lado dele'),
    'enterrar_mortos': _t('enterrar com as próprias mãos os mortos de uma batalha, dez ou mais', 'Rara', raiz='das Covas', extra=('enterrados', 'benzimento'), fardo='a terra pesa: +1 de cansaço no dia de luta grande'),
    'sangue_alto': _t('ferir em luta alguém de casa nobre e sair vivo do lugar', 'Épica', raiz='do Sangue Alto', extra=('sangue_nobre', 'ameaca_surda', 'teima'), fardo='a casa ferida o procura'),
    'peca_partida': _t('quebrar a própria peça Rara ou melhor por vontade, diante de testemunhas', 'Épica', raiz='da Peça Partida', extra=('peca_partida', 'ler_peca', 'brio'), fardo='a loja desconfia da peça dele: paga 5 pontos a menos'),
    'ano_sem_mentira': _t('um ano inteiro sem mentir (o Mestre conta)', 'Rara', raiz='da Verdade', extra=('voz_limpa', 'palavra_firme'), fardo='não sabe mentir: a mentira dele falha sempre'),
    'ferida_aberta': _t('andar três estradas com ferida grave aberta, sem tratar', 'Rara', raiz='da Ferida Aberta', extra=('couro_estrada', 'teima'), fardo='a cicatriz dói no frio: −1 na coragem no inverno'),
    'ultimo_da_casa': _t('ser o último vivo de uma casa (família ou nobre) que caiu', 'Épica', raiz='da Casa Caída', extra=('nome_casa', 'penhor', 'teima'), fardo='os inimigos da casa são dele'),
    'diante_do_dragao': _t('ficar de pé diante de um dragão acordado, sem fugir nem lutar', 'Épica', raiz='da Asa', extra=('olho_serpe', 'teima', 'brado'), fardo='o dragão lembra o rosto dele'),
    'tesouro_devolvido': _t('devolver à masmorra um tesouro Raro ou melhor que tirou de lá', 'Rara', raiz='do Tesouro Devolvido', extra=('mao_limpa', 'passo_manso'), fardo='o tesouro de masmorra lhe pesa: −1 no acerto com peça tirada dela'),
    'promessa_de_morto': _t('cumprir a promessa de um morto a quem não devia nada', 'Épica', raiz='da Promessa', extra=('promessa_cumprida', 'penhor', 'vigilia'), fardo='outro morto pede: uma vez por ano, a caixa'),
}
assert len(TORTOS) >= 32, len(TORTOS)
_T = lambda nome, campo, caminho, faz, t: _p(nome, campo, 'passiva', caminho, 'normal', faz, (f'torto:{t}',), ritmo='dia')
PROPRIAS.update({
    'olho_escuro': _T('o Olho do Escuro', 'mover', 'manha', 'no escuro da masmorra vê como de dia; a primeira armadilha de cada sala ele sente antes', 'sete_dias_masmorra'),
    'divida_morto': _T('a Dívida do Morto', 'batalhar', 'arma', 'com a peça de um morto na mão, +2 na coragem', 'peca_de_morto'),
    'sem_laco': _T('o Sem Laço', 'copiar', 'arma', 'nenhuma técnica que o mestre ensinou se perde; ninguém mais o ensina (só livro e estalo)', 'mata_mestre'),
    'ultimo_folego': _T('o Último Fôlego', 'batalhar', 'arma', 'com todos os seus caídos, +2 no acerto e na coragem até o fim da luta', 'ultimo_de_pe'),
    'sangue_serpe': _T('o Sangue de Serpe', 'batalhar', 'arma', 'o sangue do dragão nele: +4 contra veneno, e o povo o teme (−2 na fala de quem o vê pela primeira vez)', 'coracao_serpe'),
    'ouvido_cova': _T('o Ouvido de Cova', 'trabalhar', 'fé', 'sabe, sem rito, se um morto anda perto', 'sete_noites_cova'),
    'barriga_pedra': _T('a Barriga de Pedra', 'mover', 'coleta', 'aguenta três dias sem comer sem a pena da fome', 'fome_de_sete'),
    'peito_rio': _T('o Peito de Rio', 'mover', 'coleta', 'o frio da água e da neve não lhe dá cansaço', 'rio_no_inverno'),
    'mao_nua': _T('a Mão Nua', 'batalhar', 'arma', 'sem arma, o soco dele vale como maça Comum', 'lobo_de_mao'),
    'luta_cega': _T('a Luta Cega', 'batalhar', 'arma', 'no escuro ou cego, não perde acerto contra quem está colado', 'olhos_vendados'),
    'palavra_ferro': _T('a Palavra de Ferro', 'convencer', 'comércio', 'quem ouve a jura dele acredita: +2 no pedido em que ele jura', 'tres_juras'),
    'mao_poupa': _T('a Mão que Poupa', 'convencer', 'fé', 'quem ele rende e poupa não volta a lutar contra ele', 'perdoar_inimigo'),
    'comeco_novo': _T('o Começo de Novo', 'convencer', 'comércio', 'com a bolsa vazia, a loja lhe paga 5 pontos a mais no primeiro negócio do dia', 'vender_tudo'),
    'fogo_chuva': _T('o Fogo de Chuva', 'trabalhar', 'forja', 'a chuva e o vento não apagam a forja dele nem tiram prumo', 'forja_na_chuva'),
    'cheiro_toca': _T('o Cheiro de Toca', 'mover', 'caça', 'o bicho do ermo não o ataca primeiro, se ele não ataca', 'dormir_com_fera'),
    'casa_ermo': _T('a Casa no Ermo', 'mover', 'caça', 'no ermo, dorme e come como em casa: a noite tira o cansaço inteiro', 'estacao_no_ermo'),
    'mao_aberta': _T('a Mão Aberta', 'curar', 'cura', 'quem ele tratou não o ataca naquele dia', 'cura_inimigo'),
    'enterrados': _T('os Enterrados', 'batalhar', 'fé', 'os mortos que ele enterrou não se levantam; +2 na coragem contra morto', 'enterrar_mortos'),
    'sangue_nobre': _T('o Sangue Alto', 'batalhar', 'arma', 'o guarda de nobre hesita: −1 no acerto do primeiro golpe contra ele', 'sangue_alto'),
    'peca_partida': _T('a Peça Partida', 'trabalhar', 'forja', 'sabe à vista o defeito de uma peça (por onde ela quebra)', 'peca_partida'),
    'voz_limpa': _T('a Voz Limpa', 'convencer', 'comércio', 'quem o conhece sabe que não mente: +2 no pedido manso', 'ano_sem_mentira'),
    'couro_estrada': _T('o Couro de Estrada', 'mover', 'arma', 'a ferida grave aberta não lhe tira passo na estrada', 'ferida_aberta'),
    'nome_casa': _T('o Nome da Casa', 'convencer', 'comércio', 'quem serviu a casa caída o reconhece e o ouve (+2 de opinião)', 'ultimo_da_casa'),
    'olho_serpe': _T('o Olho de Serpe', 'batalhar', 'arma', 'o pavor de dragão nele para no abalado', 'diante_do_dragao'),
    'mao_limpa': _T('a Mão Limpa', 'mover', 'manha', 'a masmorra que ele limpou não guarda armadilha nova para ele', 'tesouro_devolvido'),
    'promessa_cumprida': _T('a Promessa Cumprida', 'convencer', 'fé', 'uma vez por estação, a família de um morto lhe deve um favor', 'promessa_de_morto'),
})

# os NOMES (Nomes.classe): três agentes e três raízes por caminho, à mão (o D5 deu a forja, o encanto e a caça); os títulos das de três mães
RAIZES = {
    'fio': dict(agentes=('Gumeiro', 'Talhante', 'Espadeiro'), raizes=('do Gume', 'do Talho', 'da Lâmina')),
    'haste': dict(agentes=('Lanceiro', 'Hasteiro', 'Piqueiro'), raizes=('da Lança', 'da Haste', 'da Ponta')),
    'peso': dict(agentes=('Maceiro', 'Marreteiro', 'Pesador'), raizes=('do Malho', 'da Maça', 'do Peso')),
    'tiro': dict(agentes=('Seteiro', 'Arqueiro', 'Balestreiro'), raizes=('da Seta', 'do Arco', 'da Corda')),
    'forja': dict(agentes=('Foleiro', 'Brasador', 'Bigorneiro'), raizes=('da Bigorna', 'do Fole', 'da Brasa')),
    'couro': dict(agentes=('Correeiro', 'Seleiro', 'Surrador'), raizes=('do Couro', 'da Correia', 'da Sela')),
    'caça': dict(agentes=('Batedor', 'Rastreiro', 'Farejador'), raizes=('do Faro', 'da Trilha', 'do Rastro')),
    'coleta': dict(agentes=('Colhedor', 'Apanhador', 'Raizeiro'), raizes=('da Erva', 'da Raiz', 'do Cesto')),
    'comércio': dict(agentes=('Mercador', 'Feirante', 'Cambista'), raizes=('da Feira', 'da Moeda', 'do Ouro')),
    'cura': dict(agentes=('Sarador', 'Atador', 'Mezinheiro'), raizes=('da Atadura', 'do Unguento', 'da Mezinha')),
    'alquimia': dict(agentes=('Destilador', 'Alambiqueiro', 'Fervedor'), raizes=('do Alambique', 'do Enxofre', 'da Retorta')),
    'encanto': dict(agentes=('Traçador', 'Sinaleiro', 'Entalhador'), raizes=('da Runa', 'do Traço', 'do Sinal')),
    'manha': dict(agentes=('Gatuno', 'Furtivo', 'Sombreiro'), raizes=('da Sombra', 'da Gazua', 'do Beco')),
    'arcano': dict(agentes=('Sabedor', 'Conjurador', 'Arcanista'), raizes=('do Rito', 'da Centelha', 'do Círculo')),
    'fé': dict(agentes=('Devoto', 'Romeiro', 'Ermitão'), raizes=('do Voto', 'do Santuário', 'da Prece')),
    'verde': dict(agentes=('Silvano', 'Musgueiro', 'Ramalheiro'), raizes=('do Bosque', 'da Seiva', 'do Laço')),
    'pacto': dict(agentes=('Pactário', 'Devedor', 'Penhorado'), raizes=('do Pacto', 'da Encruzilhada', 'da Dívida')),
}
TITULOS = ('Arauto', 'Guardião', 'Andante', 'Portador', 'Vigia', 'Patrono', 'Senhor', 'Juiz')


# ---------- as funções puras ----------
def sem_artigo(nome):
    p = (nome or '').split(' ', 1)
    return p[1] if len(p) == 2 and p[0] in ('o', 'a', 'os', 'as') else (nome or '')


def tortos_vale(semente):
    """os 12 feitos tortos que valem neste mundo (a semente os tira do banco)"""
    return tuple(sorted(random.Random(f'tortos|{semente}').sample(sorted(TORTOS), 12)))


def linha_cronica(x):
    """uma linha da crônica na forma curta (texto, tags, onde): aceita o dict do mundo.cronica, a tupla, ou só o texto"""
    if isinstance(x, dict): return (str(x.get('texto') or ''), tuple(x.get('tags') or ()), x.get('onde'))
    if isinstance(x, (list, tuple)): return (str(x[0]), tuple(x[1]) if len(x) > 1 and x[1] else (), x[2] if len(x) > 2 else None)
    return (str(x), (), None)


def cronica_de(lista):
    """(o classe.cronica usa) as linhas da crônica marcadas 'lenda' ou 'peça', na ordem do arquivo, na forma curta"""
    out = []
    for x in lista or ():
        t = linha_cronica(x)
        if 'lenda' in t[1] or 'peça' in t[1]: out.append(t)
    return tuple(out)


def _molde_do_feito(feito):
    for i, m in enumerate(MOLDES_LENDA):
        if m[0] in feito: return i
    return None


def lendas(cronica):
    """as Lendárias da crônica: uma por lenda morta (o feito, a morte) e uma por mestre de peça Única ou Lendária; na ordem do arquivo, sem repetir.
    → [dict(de, feito_i (o molde; None no mestre), tipo 'lenda'|'mestre', lugar, peca, mae)]"""
    L = [linha_cronica(x) for x in cronica or ()]
    mortos = {t.split(' morre')[0].strip() for t, tg, _ in L if 'lenda' in tg and 'morte' in tg and ' morre' in t}
    pecas = {}
    for t, tg, _ in L:
        if 'peça' in tg and ' faz forjar ' in t: pecas.setdefault(t.split(' faz forjar ')[0].strip(), t.split(' faz forjar ')[1].split(' (')[0])
    out = []; vistos = set()
    for t, tg, onde in L:
        if 'lenda' in tg and 'morte' not in tg and 'viva' not in tg:
            pos = [t.find(f' {v} ') for v in VERBOS_LENDA if t.find(f' {v} ') > 0]
            if not pos: continue
            nome = t[:min(pos)].split(',')[0].strip(); feito = t[min(pos):]; i = _molde_do_feito(feito)
            if i is None or nome in vistos or nome not in mortos: continue
            vistos.add(nome); pc = pecas.get(nome); mae = PECA_CAMINHO.get((pc or '').split(' ')[1] if pc and ' ' in pc else '', MOLDES_LENDA[i][5])
            fera = next((f for f in FERAS_PALAVRA if f in feito), 'fera')
            out.append(dict(de=nome, feito_i=i, tipo='lenda', lugar=onde, peca=pc, mae=mae, fera=fera))
        elif 'peça' in tg and t.startswith('O mestre ') and (t.rstrip('.').endswith('(Única)') or t.rstrip('.').endswith('(Lendária)')) and ' forja ' in t:
            nome = t[len('O mestre '):].split(' forja ')[0].strip()
            if ('m', nome) in vistos: continue
            vistos.add(('m', nome)); pc = t.split(' forja ', 1)[1].rsplit(' (', 1)[0]
            out.append(dict(de=nome, feito_i=None, tipo='mestre', lugar=onde, peca=pc, mae=PECA_CAMINHO.get(pc.split(' ')[1] if ' ' in pc else '', 'peso')))
    return out


def _campo(k):
    if k in PROPRIAS: return PROPRIAS[k]['campo']
    if k in PASSIVAS: return PASSIVAS[k].get('campo')
    import tabelas_habilidades as H        # (dentro da função: o H importa esta página)
    return H.HABILIDADES[k]['campo'] if k in H.HABILIDADES else None


def _campos(assin, passivas=()):
    out = []
    for k in tuple(assin) + tuple(passivas):
        c = _campo(k)
        if c and c not in out: out.append(c)
    return tuple(out)


def _forte(maes):
    return min(maes, key=lambda c: (FORTE_ORDEM.index(GRUPO[c]), maes.index(c)))


def _gen(chave, nome, rar, maes, chaves, assin, passivas, fraqueza, tipo, partes, fardo=None, secreta=False, dano_fixo=0, **mais):
    r = dict(chave=chave, nome=nome, raridade=rar, maes=tuple(maes), chaves=chaves, assin=tuple(assin), passivas=tuple(passivas), fraqueza=fraqueza, voto=None, voto_fixo=(),
             fardo=fardo, secreta=secreta, familias=ESCADA[rar]['familias'], campos=_campos(assin, passivas), dano_fixo=dano_fixo, medido='(d)', motor=False, pista='', frase='',
             regua=None, tipo=tipo, partes=partes, de=mais.pop('de', None), molde=mais.pop('molde', None))
    r.update(mais); return r


def pares():
    """os 130 pares de mães (no máximo uma tradição), na ordem dos caminhos"""
    C = TT.CAMINHOS
    return [(a, b) for i, a in enumerate(C) for b in C[i + 1:] if not (GRUPO[a] == GRUPO[b] == 'tradicao')]


def trios():
    """os 598 trios de mães (no máximo uma tradição), na ordem dos caminhos"""
    C = TT.CAMINHOS
    return [(a, b, c) for i, a in enumerate(C) for j, b in enumerate(C[i + 1:], i + 1) for c in C[j + 1:] if sum(GRUPO[x] == 'tradicao' for x in (a, b, c)) <= 1]


def _escolhe(r, lista, fora=()):
    ok = [x for x in lista if x not in fora]
    return r.choice(ok) if ok else None


def _nucleo_nomes(): return [r['nome'] for r in CLASSES.values()]


@functools.lru_cache(maxsize=16)
def _todas(semente, cron):
    import nomes as NM
    N = NM.Nomes(random.Random(f'nomes_classes|{semente}'), usados=_nucleo_nomes())
    R = lambda k: random.Random(f'classes|{semente}|{k}')
    out = {}
    for c in MOLDE_COMUM:          # o molde de Comum
        k = f'molde:{c}'; h = LISTAS[c][0]; ps = PASSIVAS_CAMINHO[c]
        out[k] = _gen(k, N.classe('molde', maes=(c,)), 'Comum', (c,), dict(numero=(M2(c),), feito=(MOLDE_FEITO[c],), segredo=False), (h,), ps,
                      _f(FRAQUEZAS[c]), 'molde', dict(h=h))
    mao = {tuple(sorted(p, key=TT.CAMINHOS.index)) for p in CRUZ_MAO.values()}
    for a, b in pares():           # as cruzadas de duas mães (Rara)
        if (a, b) in mao: continue
        k = f'cruz:{a}:{b}'; r = R(k); ha = _escolhe(r, LISTAS[a]); hb = _escolhe(r, LISTAS[b], (ha,)); tp = tipo_par(a, b); v = r.randrange(2)
        lg = f'liga_{tp}_{"ab"[v]}'; fd = r.choice(FARDOS); fo = _forte((a, b))
        out[k] = _gen(k, N.classe('cruzada', maes=(a, b)), 'Rara', (a, b), dict(numero=(M4(a), M4(b)), feito=(('prova',),), segredo=False), (ha, hb), (lg,),
                      _f(FRAQUEZAS[fo]), 'cruzada', dict(h=(ha, hb), liga=lg, variante='AB'[v], forte=fo), fardo=fd, liga=lg, liga_frase=liga_frase(lg, (a, b)))
    for a, b, c in trios():        # as de três mães (Épica): a mais forte no Mestre, as outras no Treinado
        k = f'trio:{a}:{b}:{c}'; r = R(k); hs = []
        for m in (a, b, c): hs.append(_escolhe(r, LISTAS[m], hs))
        hs = [h for h in hs if h]; tp = tipo_par(a, b); v = r.randrange(2); lg = f'liga_{tp}_{"ab"[v]}'; fd = r.choice(FARDOS); fo = _forte((a, b, c))
        num = tuple(('mao', m, 6 if m == fo else 4) for m in (a, b, c))
        out[k] = _gen(k, N.classe('trio', maes=(a, b, c)), 'Épica', (a, b, c), dict(numero=num, feito=(('noticia',),), segredo=True), tuple(hs), (lg,),
                      _f(FRAQUEZAS[fo]), 'trio', dict(h=tuple(hs), liga=lg, variante='AB'[v], forte=fo), fardo=fd, liga=lg, liga_frase=liga_frase(lg, (a, b)))
    for i, L in enumerate(lendas(cron)):      # as Lendárias da crônica
        k = f'lenda:{i}'
        if L['tipo'] == 'mestre':
            base = CLASSES['legatario']; pc = L['peca'] or ''; tema = next((v for t, v in TEMA_GOLPE.items() if pc.endswith(t)), None)
            out[k] = _gen(k, N.classe('lenda', de=L['de']), 'Lendária', base['maes'], base['chaves'], base['assin'], base['passivas'], base['fraqueza'], 'lenda',
                          dict(linhagem=LINHAGEM_RODA.get(L['mae']), tema=tema, peca=L['peca']), dano_fixo=10, de=L['de'], molde='legatario', lugar=L['lugar'], cadeia=True)
            continue
        kw, golpe, fam, h, ep, _r = MOLDES_LENDA[L['feito_i']]; mae = L['mae']; ep = ep.format(fera=L['fera'][:1].upper() + L['fera'][1:])
        ps = (f'resiste_{fam}', 'dano_10')
        out[k] = _gen(k, N.classe('lenda', de=L['de'], feito=ep), 'Lendária', (mae,), dict(numero=(('mao', mae, CADEIA_MAO),), feito=(('legado',),), segredo=False),
                      (golpe, 'peca_e_mao', h), ps, _f('o preço de entrada: a mão de arma volta um grau (e volta em metade dos blocos)', mao=PRECO_LENDARIA), 'lenda',
                      dict(feito_i=L['feito_i'], epiteto=ep, peca=L['peca']), dano_fixo=10, de=L['de'], molde=L['feito_i'], lugar=L['lugar'], cadeia=True)
    for m, d in MEDIDAS_UNICAS.items():      # as Únicas das medidas que não estão no núcleo
        if d['nucleo']: continue
        k = f'unica:{m}'; c = d['caminho']; num = (('mao_arma', 1, 6),) if c == 'arma' else (M6(c),)
        out[k] = _gen(k, N.classe('unica', medida=m), 'Única', ARMAS if c == 'arma' else (c,), dict(numero=num, feito=(('medida', m),), segredo=False), d['assin'], (),
                      _f('quem vem atrás na medida sabe dele, e o desafio chega'), 'unica', {}, medida=m)
    for f in FEITOS_UNICOS:
        d = FEITO_UNICO[f]
        if d['nucleo']: continue
        k = f'feito_unico:{f}'; c = d['caminho']
        out[k] = _gen(k, N.classe('unica', medida=f), 'Única', ARMAS if c == 'arma' else (c,), dict(numero=(('mao_arma', 1, 6),) if c == 'arma' else (M6(c),), feito=(('medida', f),), segredo=False),
                      d['assin'], (), _f('a cria do dragão o sente'), 'feito_unico', {}, medida=f)
    for t in tortos_vale(semente):            # as secretas por feito torto: os sem núcleo, uma por caminho de quem fez
        T = TORTOS[t]
        if T['nucleo']: continue
        for c in TT.CAMINHOS:
            k = f'torto:{t}:{c}'; r = R(k); h = _escolhe(r, LISTAS[c], T['assin_extra'])
            out[k] = _gen(k, N.classe('torto', maes=(c,), feito=T['raiz']), T['raridade'], (c,), dict(numero=(), feito=(('torto', t),), segredo=False),
                          ((h,) if h else ()) + T['assin_extra'], (), _f(FRAQUEZAS[c]), 'torto', dict(h=h), fardo=T['fardo'], secreta=True, molde=t)
    return out


def todas(semente, cronica=()):
    """as classes geradas deste mundo (chave → ficha), na ordem canônica: molde, cruz, trio, lenda, unica, feito_unico, torto. Função pura da semente e da crônica, guardada na
    memória do processo (não se mexe no que volta)"""
    return _todas(semente, tuple(linha_cronica(x) for x in cronica or ()))


def gera(semente, chave, cronica=()):
    """a ficha da classe: a do núcleo (CLASSES) ou a gerada; None se não existe"""
    if chave in CLASSES: return CLASSES[chave]
    if not isinstance(chave, str) or ':' not in chave: return None
    return todas(semente, cronica).get(chave)


def existe(semente, chave, cronica=()): return gera(semente, chave, cronica) is not None


def unica_de(medida):
    """a chave da Única de uma medida (ou de um feito único): a do núcleo, ou a gerada"""
    d = MEDIDAS_UNICAS.get(medida) or FEITO_UNICO.get(medida)
    if not d: return None
    return d['nucleo'] or (f'unica:{medida}' if medida in MEDIDAS_UNICAS else f'feito_unico:{medida}')


def nome_unica(medida):
    d = MEDIDAS_UNICAS.get(medida) or FEITO_UNICO.get(medida)
    return d['nome_unica'] if d else None


def grau_degrau(classe, hab_k, n, segunda=False):
    """o grau que o degrau n pede da assinatura hab_k (Firmada: Adepto; Plena: Mestre, ou o teto da classe se é menor; a segunda classe, no Mestre)"""
    return FIRMADA['grau'] if n == 1 else min(PLENA['grau'], teto_assin(classe, hab_k, segunda=segunda))


def propria_solta(hab):
    """(o Mestre decidiu, Dia 122) a própria cujo uso o motor não conta (hab: o registro do catálogo e a chave): não segura o degrau, sobe com ele"""
    k, h = hab
    return bool(h.get('propria')) and k not in PROPRIAS_CONTADAS


def raridade_de(chave):
    """a raridade pela chave (sem a semente): a do núcleo, ou a do tipo da gerada"""
    if chave in CLASSES: return CLASSES[chave]['raridade']
    tp = str(chave).split(':')
    return dict(molde='Comum', cruz='Rara', trio='Épica', lenda='Lendária', unica='Única', feito_unico='Única').get(tp[0]) or (
        TORTOS[tp[1]]['raridade'] if tp[0] == 'torto' and len(tp) > 1 and tp[1] in TORTOS else None)


def maes_de(chave):
    """(o conserto da fase 4) as mães da classe pela chave, sem a semente: a do núcleo; a do molde, da cruzada e da de três pelas partes da chave; a Única pela medida (a de arma,
    as quatro mães de arma); a secreta torta pelo caminho de quem fez (torto:T:C). None quando a chave não diz: a Lendária da crônica (lenda:N, as mães vêm da crônica) e a
    chave sem caminho"""
    if chave in CLASSES: return tuple(CLASSES[chave]['maes'])
    tp = str(chave).split(':')
    if tp[0] in ('molde', 'cruz', 'trio') and len(tp) > 1 and all(c in TT.CAMINHOS for c in tp[1:]): return tuple(tp[1:])
    if tp[0] in ('unica', 'feito_unico') and len(tp) == 2:
        d = (MEDIDAS_UNICAS if tp[0] == 'unica' else FEITO_UNICO).get(tp[1])
        if d: return ARMAS if d['caminho'] == 'arma' else (d['caminho'],)
    if tp[0] == 'torto' and len(tp) == 3 and tp[2] in TT.CAMINHOS: return (tp[2],)
    return None


def teto_assin(classe, hab_k, segunda=False):
    """o teto do grau da assinatura hab_k nesta classe (Comum Perito, Incomum Mestre, Rara para cima Grão-Mestre; o Brado do Alferes no Mestre; a segunda classe no Mestre)"""
    k = classe.get('chave') if isinstance(classe, dict) else classe
    rar = classe.get('raridade') if isinstance(classe, dict) else raridade_de(classe)
    t = TETO_EXCECAO.get((k, hab_k), (ESCADA.get(rar) or {}).get('teto') or 5)
    return min(t, TETO_SEGUNDA) if segunda else t


def entra_grau(rec):
    """o grau em que a assinatura nova entra (a Lendária no Iniciante, +1 por obra da cadeia; a Mítica e a Primordial, por evento: 0 se o Mestre não disser)"""
    rar = rec.get('raridade') if isinstance(rec, dict) else raridade_de(rec)
    e = (ESCADA.get(rar) or {}).get('entra')
    return e if e is not None else 0


def ficha_de(rec, graus=None, degrau=0, voto=None, segunda=False, apagada=None):
    """a classe na ficha (o que o classe.da_ficha devolve): os números das passivas de luta e de ofício, a fraqueza, os graus das próprias, a Chama, o Pendão e o Formar. A classe apagada
    não dá nada (as assinaturas dormem, a passiva some)"""
    if not rec: return None
    graus = dict(graus or {}); ent = entra_grau(rec)
    pg = {} if apagada else {k: int(graus.get(k, ent)) for k in rec['assin'] if k in PROPRIAS}
    luta = dict(coragem=0, primeiro=0, dano_pct=0.0, defesa=0, robusta=0, robusta_fam={}, so_propria=False)
    of = dict(conserto_bloco=None, prumo=0, prumo_cond=None, blocos_menos_g1=0, sinete_pct=0.0, runa_na_brasa=False)
    fontes = [] if apagada else [PASSIVAS[x] for x in rec['passivas'] if x in PASSIVAS] + [PROPRIAS[x] for x in pg]
    for s in fontes:
        lt = s.get('luta') or {}; ot = s.get('oficio') or {}
        for x in ('coragem', 'primeiro', 'defesa'): luta[x] += lt.get(x, 0)
        luta['dano_pct'] = round(luta['dano_pct'] + lt.get('dano_pct', 0), 4)
        if lt.get('so_propria'): luta['so_propria'] = True
        if lt.get('robusta'):
            if lt.get('familia'): luta['robusta_fam'][lt['familia']] = luta['robusta_fam'].get(lt['familia'], 0) + lt['robusta']
            else: luta['robusta'] += lt['robusta']
        if ot.get('conserto_bloco'): of['conserto_bloco'] = max(of['conserto_bloco'] or 0, ot['conserto_bloco'])
        if ot.get('prumo'): of['prumo'] += ot['prumo']; of['prumo_cond'] = ot.get('cond')
        of['blocos_menos_g1'] += ot.get('blocos_menos_g1', 0); of['sinete_pct'] += ot.get('sinete_pct', 0)
        if ot.get('runa_na_brasa'): of['runa_na_brasa'] = True
    chama = None
    for ck in ('chama_reino', 'chama_voto'):
        if ck in pg:
            g = PROPRIAS[ck]['g']; i = pg[ck]
            chama = dict(escudo=g['escudo'][i], lamina=g['lamina'][i], firme=g['firme'][i], casas=g['casas'][i], lado=ck == 'chama_reino'); break
    pendao = PROPRIAS['pendao']['g']['coragem'][pg['pendao']] if 'pendao' in pg else None
    vs = tuple(rec.get('voto') or ()); qual = voto if voto in vs else (vs[0] if vs else None)
    votos = tuple(rec.get('voto_fixo') or ()) + ((qual,) if qual else ())
    return dict(chave=rec['chave'], raridade=rec['raridade'], nome=rec['nome'], degrau=int(degrau or 0), apagada=bool(apagada), voto=qual, votos=votos, passivas=luta, oficio=of,
                fraqueza=rec['fraqueza'], propria_graus=pg, segunda=bool(segunda), chama=chama, pendao=pendao, formar='formar' in pg, motor=rec.get('motor', False))


def ficha_teste(chave, graus=None, degrau=0, voto=None):
    """a classe do núcleo na ficha, para os bancos (o mesmo molde do classe.da_ficha)"""
    return ficha_de(chave if isinstance(chave, dict) else CLASSES.get(chave), graus, degrau, voto)


def impressao(semente, cronica=()):
    """a impressão digital das classes geradas (mesma semente e mesma crônica, mesma impressão: a CL8)"""
    T = todas(semente, cronica)
    s = repr([(k, r['nome'], r['assin'], r['passivas'], r.get('fardo')) for k, r in T.items()])
    return hashlib.sha1(s.encode('utf-8')).hexdigest()[:16]


def conta(semente, cronica=()):
    """quantas geradas de cada tipo (o banco e a conferência)"""
    out = {}
    for r in todas(semente, cronica).values(): out[r['tipo']] = out.get(r['tipo'], 0) + 1
    return out


# ---------- a conferência da página (o provas_classes a chama; `python3 tabelas_classes.py` também) ----------
def confere(sementes=(1, 2, 3)):
    """a página fecha? → lista de problemas (vazia: fecha)"""
    import tabelas_habilidades as H, tabelas_mundo as MU, tabelas_oficio as O, tabelas_efeitos as TE
    P = []; HK = set(k for k, h in H.HABILIDADES.items() if not h.get('propria'))      # (o H junta as próprias ao catálogo: aqui, só as do H)
    cont = {}
    for k, r in CLASSES.items(): cont[r['raridade']] = cont.get(r['raridade'], 0) + 1
    if cont != {'Comum': 10, 'Incomum': 8, 'Rara': 11, 'Épica': 8, 'Única': 4, 'Lendária': 3, 'Mítica': 1, 'Primordial': 1}: P.append(f'o núcleo por raridade: {cont}')
    sec = sorted(k for k, r in CLASSES.items() if r['secreta'])
    if sec != sorted(['bigorna_viva', 'osseiro', 'insone_forja', 'cinza_voto', 'eco_ferida', 'soldador', 'voltado_cova']): P.append(f'as secretas: {sec}')
    if set(PROPRIAS) & HK: P.append(f'própria com chave do catálogo: {sorted(set(PROPRIAS) & HK)}')
    for k, p in PROPRIAS.items():
        if p['teto'] not in TE.FORCAS: P.append(f'{k}: teto {p["teto"]}')
        if any(len(v) != 6 for v in p['g'].values()): P.append(f'{k}: g sem os 6 graus')
        if p['campo'] not in H.CAMPOS: P.append(f'{k}: campo {p["campo"]}')
        if '.' in k or ':' in k: P.append(f'{k}: chave com ponto ou dois-pontos')
    for k, r in CLASSES.items():
        if '.' in k: P.append(f'{k}: chave com ponto')
        for h in r['assin']:
            if h not in HK and h not in PROPRIAS: P.append(f'{k}: a assinatura {h} não existe')
        for s in r['passivas']:
            if s not in PASSIVAS: P.append(f'{k}: a passiva {s} não existe')
        for v in tuple(r['voto'] or ()) + r['voto_fixo']:
            if v not in VOTOS: P.append(f'{k}: o voto {v} não existe')
        if any(m not in TT.CAMINHOS for m in r['maes']): P.append(f'{k}: mãe fora dos caminhos')
        cs = _campos(r['assin'])
        if set(cs) != set(r['campos']): P.append(f'{k}: os campos escritos {r["campos"]} e os das assinaturas {cs}')
        E_ = ESCADA[r['raridade']]
        if r['raridade'] in ('Comum', 'Incomum') and (len(r['assin']), len(r['passivas'])) != (E_['assin'], E_['passivas']): P.append(f'{k}: as assinaturas da {r["raridade"]}')
        if r['raridade'] not in ('Comum', 'Incomum', 'Primordial') and len(r['assin']) + len(r['passivas']) < E_['assin']: P.append(f'{k}: {len(r["assin"])} assinaturas ({r["raridade"]})')
        ch = r['chaves']
        for grupo in (ch['numero'] + ch['feito']) if ch else ():
            if grupo[0] not in COND: P.append(f'{k}: condição {grupo}')
        if r['dano_fixo'] > (ESCADA[r['raridade']]['dano_fixo'] or 0): P.append(f'{k}: dano fixo acima do teto')
    for k in PROVAS:
        if CLASSES.get(k, {}).get('raridade') != 'Rara': P.append(f'a prova de {k} não é de Rara')
    for k in EXAMES:
        if CLASSES.get(k, {}).get('raridade') != 'Incomum': P.append(f'o exame de {k} não é de Incomum')
    for c, L in LISTAS.items():
        for h in L:
            if h not in HK: P.append(f'a lista de {c}: {h}')
    if set(LISTAS) != set(TT.CAMINHOS) or set(RAIZES) != set(TT.CAMINHOS) or set(FRAQUEZAS) != set(TT.CAMINHOS) or set(PASSIVAS_CAMINHO) != set(TT.CAMINHOS): P.append('uma tabela sem os 17 caminhos')
    for c, (a, b) in PASSIVAS_CAMINHO.items():
        if a not in PASSIVAS or b not in PASSIVAS: P.append(f'as passivas do caminho {c}')
    for t, T in TORTOS.items():
        for h in T['assin_extra']:
            if h not in HK and h not in PROPRIAS: P.append(f'o torto {t}: {h}')
        if T['nucleo'] and T['nucleo'] not in CLASSES: P.append(f'o torto {t}: núcleo {T["nucleo"]}')
        if not T['nucleo'] and 1 + len(T['assin_extra']) != ESCADA[T['raridade']]['assin']: P.append(f'o torto {t}: assinaturas para a {T["raridade"]}')
        if T['raiz'] and any(T['raiz'] in R_['raizes'] for R_ in RAIZES.values()): P.append(f'o torto {t}: a raiz é de um caminho')
    for m, d in list(MEDIDAS_UNICAS.items()) + list(FEITO_UNICO.items()):
        for h in d['assin'] or ():
            if h not in HK and h not in PROPRIAS: P.append(f'a Única {m}: {h}')
    if len(pares()) != 130 or len(trios()) != 598: P.append(f'pares {len(pares())}, trios {len(trios())}')
    tipos = {}
    for a, b in pares(): tipos[tipo_par(a, b)] = tipos.get(tipo_par(a, b), 0) + 1
    if tipos != dict(mao_mao=6, mao_oficio=36, mao_tradicao=16, oficio_oficio=36, oficio_tradicao=36): P.append(f'os tipos de par: {tipos}')
    if {g: O.JORNAL_GRAU.get(g) and MU.SALARIO[O.JORNAL_GRAU[g]] for g in (2, 4, 6)} != {g: SALARIO_EXAME[g] for g in (2, 4, 6)}: P.append('o salário do exame não é o da tabela')
    import tabelas_dons as TD
    if [m[0] for m in MOLDES_LENDA] != [x[0] for x in TD.LENDA_FEITO]: P.append('os moldes de Lendária fora da ordem do LENDA_FEITO')
    for s in sementes:
        T = todas(s); n = conta(s); tv = tortos_vale(s); sem_n = sum(1 for t in tv if not TORTOS[t]['nucleo'])
        esp = dict(molde=7, cruzada=122, trio=598, unica=6, feito_unico=1, torto=17 * sem_n)
        if {k: n.get(k, 0) for k in esp} != esp: P.append(f'semente {s}: {n} (esperado {esp})')
        nomes = [r['nome'] for r in T.values()] + _nucleo_nomes()
        if len(set(nomes)) != len(nomes): P.append(f'semente {s}: nome repetido')
        for k, r in T.items():
            if len(set(r['assin'])) != len(r['assin']): P.append(f'{k}: assinatura repetida')
            for h in r['assin']:
                if h not in HK and h not in PROPRIAS: P.append(f'{k}: {h}')
        if impressao(s) != impressao(s) or todas(s) is not todas(s): P.append('a memória do processo')
    return P


if __name__ == '__main__':
    import sys
    a = sys.argv[1:]
    if a[:1] == ['conta']:
        for s in (a[1:] or ['1']): print(s, conta(s), impressao(s))
    elif a[:1] == ['ver'] and len(a) >= 3:
        r = gera(a[1], a[2])
        print(r if r else 'não existe')
    else:
        P = confere()
        print('a página das classes fecha' if not P else 'PROBLEMAS:\n' + '\n'.join(P))
        sys.exit(1 if P else 0)
