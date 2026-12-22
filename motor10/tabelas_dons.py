"""tabelas_dons.py — MOTOR 10, A PARTE 2, FASE 3: TODOS os números dos dons e do nível (o contrato: projeto/etapa_efeitos/DESENHO.md, seção 7; o capítulo 31).

O NÍVEL, na VARIANTE A (a resposta 3a do jogador): sobe com a experiência dos feitos. Todo feito tem um nível; a régua dá 40, 20, 10 ou nada pelo nível do feito contra o de quem fez;
  100 = 1 nível, no máximo 100 por evento e 100 por dia. Cada nível dá 1 ponto de atributo (com o Sangue Largo, 2) e o quarto de PV de sempre. O ponto vai ao PAR do caminho do feito
  que fechou o nível, pela ordem que vale sempre (`nivel.py par CAMINHO=ATRIBUTO`); nenhum atributo leva mais da metade dos pontos de subida (os dois primeiros são livres); a subida
  para em 100. A LEI DO VALOR VÊ A SUBIDA (o Dia 310): a obra da forja e do couro lê os atributos de agora (marca.postos guarda os pontos de subida à parte, para a conta da metade).
  A VARIANTE B (a outra opção, sem código): o nível fica parado; cada grau novo de maestria e cada degrau de classe dá 2 pontos (4 com o Sangue Largo), pelo mesmo par.
OS DONS RAROS (14, um por pessoa): nascem com a pessoa (o d1000 pela semente: até 20, 2%; os rivais e o personagem rolam dois e vale o melhor) ou DESPERTAM por um feito dela
  (uma vez na vida, só em quem não tem dom raro). Os três pedidos leem o "toda vez que" (7.5): o Sangue Largo, o Peso da Mão, o Pé que Cresce.
OS DONS DE FEITO PRIMEIRO (11 no banco; a semente escolhe 7 que valem neste mundo, e a crônica fecha 1 ou 2): o primeiro do mundo a fazer ganha, e ninguém mais; até dois por pessoa.
AS JURAS (6): uma regra trocada por um preço absoluto; a luta PARA e pergunta antes da ordem que quebraria a jura (nunca a recusa).
AS ALCUNHAS (até 3) andam com a notícia. OS VÍCIOS DE OFÍCIO (17, um por caminho no Treinado; três vagas, +1 no primeiro Mestre). AS MEDIDAS do mundo: o sinal das feridas e das estradas.
Mudar os dons e o nível é mudar esta página e rodar `provas_dons.py` (o `provas_mundo.py` também o roda).
"""
import random

# ---------- O NÍVEL (a variante A: 7.3) ----------
XP_NIVEL = 100              # 100 de experiência = 1 nível (todo nível pede os mesmos 100)
XP_EVENTO = 100             # no máximo tanto por evento...
XP_DIA = 100                # ... e tanto por dia: nunca mais de um nível de uma vez
XP_REGUA = ((2.0, 40), (1.0, 20), (2 / 3, 10))      # o feito com nível de pelo menos (vezes o seu) dá tanto; "acima do seu" é estritamente acima; abaixo de 2/3, nada


def xp(feito, nivel):
    """A RÉGUA (7.3): o dobro do seu nível ou mais dá 40; acima do seu (até o dobro), 20; de 2/3 do seu até o seu, 10; abaixo de 2/3, nada"""
    nivel = max(1, nivel)
    if feito >= 2 * nivel: return 40
    if feito > nivel: return 20
    if feito * 3 >= nivel * 2: return 10
    return 0


NIVEL_OBRA = (5, 10, 20, 40, 80, 160, 320, 640)    # a obra (forja, couro, encanto, alquimia), pela categoria que SAIU (a Mítica e a Primordial, o dobro de cada uma)
PRIMEIRA_DESDE = 2          # a primeira obra de cada categoria, da Rara para cima, conta o dobro
NIVEL_GRAU = {2: 10, 4: 25, 6: 50, 8: 150}         # o grau novo em qualquer dos 17 caminhos: Iniciante, Treinado, Mestre, Lendário (o aprendiz que firma um grau com o seu ensino: o mesmo)
NIVEL_MISSAO = 10           # a missão cumprida: 10, dobrado a cada categoria do alvo
CANONE = dict(pequeno=10, lugar=25, regiao=50, reino=100, lenda=200)       # o feito do cânone (o Mestre o escreve num evento)
CANONE_DIZ = dict(pequeno='pequeno', lugar='do lugar', regiao='da região', reino='do reino', lenda='de lenda')
FEITO_PRIMEIRO = 'regiao'   # o feito primeiro do mundo dá a experiência de um feito do cânone da região (a leitura da construção: 12.5)
LUGAR_NOVO = 10             # a primeira chegada a um lugar de povo; a primeira descida a uma masmorra: 10 fixos, fora da régua
MASMORRA_NOVA = 10
TETO_NIVEL = 500            # o nível da ficha não passa disto (o jogador, turno 48: "nível máximo 500"; a gente gerada vai até perto de 225; os avanços de classe no 100, 200, 300, 400 e 500)

# OS PARES (7.4): o ponto vai a um dos dois atributos do caminho do feito que fechou o nível. A luta: o par da arma usada (sem arma, Força·Vigor). A missão e o feito do cânone: qualquer um.
PARES = {'fio': ('Agilidade', 'Força'), 'haste': ('Força', 'Vigor'), 'peso': ('Força', 'Vigor'), 'tiro': ('Agilidade', 'Percepção'), 'forja': ('Força', 'Vigor'),
         'couro': ('Agilidade', 'Vigor'), 'caça': ('Percepção', 'Agilidade'), 'coleta': ('Percepção', 'Vigor'), 'comércio': ('Vontade', 'Percepção'),
         'cura': ('Afinidade', 'Vontade'), 'encanto': ('Afinidade', 'Vontade'), 'arcano': ('Afinidade', 'Vontade'), 'alquimia': ('Afinidade', 'Percepção'),
         'manha': ('Agilidade', 'Percepção'), 'fé': ('Vontade', 'Vigor'), 'verde': ('Vigor', 'Percepção'), 'pacto': ('Vontade', 'Afinidade'),
         'estrada': ('Vigor', 'Percepção'), 'luta': ('Força', 'Vigor')}
QUALQUER = ('missao', 'canone')         # os caminhos sem par: o ponto vai a qualquer atributo
CAMINHO_DIZ = dict(missao='a missão', canone='o feito do cânone', estrada='a estrada', luta='a luta sem arma')
LIVRES = 2                  # A METADE: os dois primeiros pontos de subida são livres; daí, nenhum atributo leva mais da metade (arredondada para cima) dos já postos
TETO_ATRIBUTO = 100         # a subida não leva atributo acima disto (o ponto que não cabe vai ao outro do par)
PONTOS_NIVEL = 1            # cada nível (variante A); na variante B seriam 2 por subida (a outra opção, sem código)
PV_NIVEL = 0.25             # o quarto de PV por nível (1.2: o PV é Vigor × 2 + nível ÷ 4)


def metade_ok(postos, at, n=1):
    """A METADE (7.4): pôr n pontos de subida em `at` cabe? (os dois primeiros são livres; daí, nenhum atributo com mais da metade, arredondada para cima, dos já postos)"""
    tot = sum(postos.values()) + n; meu = postos.get(at, 0) + n
    return tot <= LIVRES or meu <= (tot + 1) // 2


# ---------- OS DONS RAROS (7.5 e 7.6): o d1000 pela semente ----------
RARO_ATE = 20               # o d1000 da pessoa: até 20, um dom raro (2%)
RARO_DADOS = dict(povo=1, rival=2, jogador=2)      # os rivais e o personagem rolam dois dados e vale o melhor (perto de 4%)
RARO_PESO = 3               # o dom sai com este peso no que combina com a pessoa (os de luta para quem vive da luta; os de ofício para quem tem forja ou couro)
VIVE_DA_LUTA = ('guarda', 'capitão', 'senhor', 'aventureiro', 'caçador', 'nobre')
SANGUE_TETO = 20            # o Sangue Largo para em +20 a mais na vida
PESO = dict(por=0.20, max=3, decai=1, roda='fecho')   # o Peso da Mão: +20% em todo golpe por peso, até 3 (o grupo DOM da pilha, até +60%). O CONSERTO DA FASE 3 (DESENHO 12.5): o turno em que
                            # ele golpeia sem acertar técnica de dano tira `decai` pesos (o turno inteiro sem golpe segue tirando todos); da Roda, só o FECHO põe peso (a batida
                            # não). Medido (DN1): com a batida da Roda a pôr peso e sem o decai, a Roda 1 dava +18,6 no nível 150 (o Grande Dom +11,6), e os Trunfos 2, +13,0 (+10,1).
                            # Para voltar: decai=0 e roda='batida'. Os Trunfos 5 (três dados) no nível 150 seguem acima (o ABERTO de 12.5; com por=0.15 caberiam)
PE = ((0, 1, 2, 0, False), (3, 1, 4, -4, False), (10, 2, 6, -4, False), (25, 2, 8, -4, True))      # o Pé que Cresce: (fugas desde, casas a mais, teste de fuga, golpe livre contra ele, estrada)
PE_CORAGEM = -2             # o fardo do pé: −2 na coragem
PE_ALCUNHA = 3              # da terceira fuga vista, a alcunha ruim "o Pé-de-Vento"
COURO = 1.10                # o Couro de Bigorna: a armadura protege um décimo a mais; a pele conta como couro Comum onde não há peça
PEITO = 4                   # o Peito de Carvalho: +4 na coragem
SONO_CAMA = 2               # o fardo do Sono de Lebre: a cama tira 2 de sono por bloco, não 3
FOLEGO_MULA = 2             # o Fôlego de Mula: +2 de fôlego máximo; o fardo: a fome sobe 1 a mais por dia
MULA_FOME = 1
SANGUE_DADO = {'1d4': '1d6', '1d6': '1d8', '1d8': '2d8', '2d6': '2d8', '2d8': '2d12', '2d10': '3d10', '2d12': '3d12'}      # o Sangue no Feitiço: o dado do feitiço um degrau acima na escada dos dados (DESENHO 12.5: +1 dado do mesmo mediu +6,7; o dado do grau de cima, −1,2)
SANGUE_QUENTE = 3           # abaixo de metade do PV, +3 no acerto (abaixo de 1/4, recuar ou guardar o apaga até o fim da luta e dá +1 de cansaço)
VOZ = dict(casas=3, coragem=2)                      # a Voz de Comando: os aliados a 3 casas, +2 na coragem
LIGA = 0.025                # o fardo do Olho de Liga: a loja paga 2,5 pontos a menos e cobra 2,5 a mais
OURIVES = 2                 # a Mão de Ourives: prumo +2 na forja e no couro (só nos efeitos)
FOME_PRUMO = 2              # a Fome de Crescer na forja e no couro: +2 de prumo enquanto o desejo durar (nos outros caminhos, um degrau de talento acima, nunca além do Prodígio)

RAROS = {
    'sangue_largo': dict(nome='o Sangue Largo', faz='cada subida dá o dobro de pontos (2 por nível), até +20 a mais na vida, pelo par e pela metade', fardo='a fome sobe 1 a cada bloco, não a cada 2',
                         mostra='age', diz_mostra='na primeira subida: o corpo cresce mais que o dos outros (para em +20)', combina='luta', medido='+4,2 a +8,0',
                         desperta=dict(conta='nivel_dobro', n=5, desde=40, como='cinco níveis fechados, do nível 40 em diante, por feitos de nível pelo menos o dobro do seu'),
                         pista='dizem que quem já é alguém e cresce de uma vez, em feitos maiores que si, cinco vezes, cresce largo'),      # (o conserto da fase 3, DESENHO 12.5: com n=1 e sem o
                                                     # `desde`, todo novato despertava na primeira subida, o Ferord no 6; com n=3 e desde=20 (a proposta dos revisores), ainda 81% dos ferreiros e 100% dos que
                                                     # caçam no primeiro ano (as carreiras do NV1); com n=5 e desde=40, 0% e 2,7% (DN6). Para voltar: n=1, desde=0)
    'peso_mao': dict(nome='o Peso da Mão', faz='cada técnica de dano que acerta põe 1 peso, até 3 (da Roda, o fecho); cada peso dá +20% em todo golpe (o grupo DOM); o turno em que golpeia sem acertar técnica de dano tira 1 peso, e um turno inteiro sem golpear tira todos',
                     fardo='no fim da luta, +1 de cansaço por peso', mostra='age', diz_mostra='no primeiro peso ("a mão pesa: 1")', combina='luta', medido='+9,1',
                     desperta=dict(conta='tecnica', n=30, dureza=3, como='30 técnicas de dano que acertam, em lutas de dureza 3 ou mais'), pista='dizem que a mão que bate de técnica em luta brava acaba pesando'),
    'pe_ligeiro': dict(nome='o Pé que Cresce', faz='as fugas que contam fazem o pé: de 0 a 2, +1 casa no recuo e +2 no teste de fuga; de 3 a 9, e o golpe livre contra ele −4, +4; de 10 a 24, +2 casas, +6; 25 ou mais, +8, e na estrada salteador a pé não o alcança (o pé vale só no turno em que não golpeia nem atira)',
                       fardo='−2 na coragem; da terceira fuga vista, a alcunha ruim "o Pé-de-Vento"', mostra='age', diz_mostra='no primeiro recuo', combina='luta', medido='a queda de 40,9% para 24,3%',
                       desperta=dict(conta='fuga', n=3, dureza=4, como='3 fugas que contam, de lutas de dureza 4 ou mais'), pista='dizem que quem foge três vezes de luta brava acorda com o pé mais leve'),
    'couro_bigorna': dict(nome='o Couro de Bigorna', faz='a armadura protege um décimo a mais; a pele conta como couro Comum onde não há peça', fardo='o ponto de subida em Força ou em Agilidade custa dois pontos',
                          mostra='decide', diz_mostra='o golpe que, sem ele, abria ferida; ou o ponto de subida que o fardo muda (o conserto E: nivel._mostra)', combina='luta', medido='+5,4',
                          desperta=dict(conta='levou', n=40, dureza=3, como='levar 40 golpes que tiram PV em lutas de dureza 3 ou mais, e viver'), pista='dizem que o couro de quem apanha muito endurece'),
    'osso_duro': dict(nome='o Osso Duro', faz='a primeira ferida grave de cada dia vira leve', fardo='a ferida sara com um dia de repouso a mais', mostra='decide', diz_mostra='a primeira grave que vira leve',
                      combina='luta', medido='+1,5', desperta=dict(conta='grave', n=5, como='viver a 5 feridas graves'), pista='dizem que o osso que quebra cinco vezes volta mais duro'),
    'peito_carvalho': dict(nome='o Peito de Carvalho', faz='+4 na coragem', fardo='quebra fugindo, não se rendendo (quem o jogador comanda pode render-se, e paga a alcunha ruim e −2 na opinião de quem viu)',
                           mostra='decide', diz_mostra='o teste de coragem que só passou por ele', combina='luta', medido='+1,1 no duelo',
                           desperta=dict(conta='firme', n=5, dureza=4, como='ficar até o fim, de pé, em 5 lutas de dureza 4 ou mais'), pista='dizem que quem fica de pé até o fim nas lutas bravas ganha um peito de árvore'),
    'sono_lebre': dict(nome='o Sono de Lebre', faz='nunca é surpreendido (a luta, a estrada, o bicho que viu primeiro)', fardo='a cama tira 2 de sono por bloco, não 3', mostra='decide',
                       diz_mostra='a primeira surpresa que não pegou', combina='luta', medido='a surpresa vale 3,5', desperta=dict(conta='surpresa', n=3, como='ser surpreendido em 3 lutas e viver'),
                       pista='dizem que quem é pego dormindo três vezes nunca mais dorme fundo'),
    'olho_gato': dict(nome='o Olho de Gato', faz='no escuro, o golpe perde só a metade; o tiro, inteiro', fardo='no calor, −1 no tiro', mostra='decide', diz_mostra='o golpe no escuro que só acertou por ele',
                      combina='luta', medido='o do povo que vê no escuro', desperta=dict(conta='escuro', n=8, como='vencer 8 lutas no escuro'), pista='dizem que quem vence de noite acaba vendo no escuro'),
    'folego_mula': dict(nome='o Fôlego de Mula', faz='+2 de fôlego máximo', fardo='a fome sobe 1 a mais por dia', mostra='decide', diz_mostra='o fôlego acima do de sempre gasto', combina='luta', medido='+2,8',
                        desperta=dict(conta='longa', n=8, como='vencer 8 lutas de 6 rodadas ou mais'), pista='dizem que quem vence as lutas longas ganha fôlego de bicho de carga'),
    'sangue_quente': dict(nome='o Sangue Quente', faz='abaixo de metade do PV, +3 no acerto', fardo='abaixo de 1/4, recuar ou guardar apaga o +3 até o fim da luta e dá +1 de cansaço (o NPC não recua nem guarda)',
                          mostra='decide', diz_mostra='o golpe que só acertou por ele', combina='luta', medido='+4,5',
                          desperta=dict(conta='quase', n=3, como='vencer 3 lutas abaixo de 1/4 do PV'), pista='dizem que quem vence por um fio três vezes fica com o sangue quente'),
    'voz_comando': dict(nome='a Voz de Comando', faz='os aliados a 3 casas: +2 na coragem', fardo='quem pode escolher alvo escolhe ele primeiro', mostra='decide', diz_mostra='o teste de um aliado que só passou por ela',
                        combina='luta', medido='(d; o 3 contra 3)', desperta=dict(conta='tropa', n=5, como='vencer 5 lutas com 3 ou mais do seu lado, sem perder nenhum'),
                        pista='dizem que quem traz os seus de volta cinco vezes ganha uma voz que os outros seguem'),
    'olho_liga': dict(nome='o Olho de Liga', faz='lê a categoria, os efeitos e o dono de uma peça só de olhar', fardo='a cara o entrega: a loja paga 2,5 pontos a menos e cobra 2,5 a mais pelas peças',
                      mostra='age', diz_mostra='o primeiro olhar', combina='oficio', medido='(d)', desperta=dict(conta='pecas', n=30, como='negociar 30 peças em loja (comprar ou vender)'),
                      pista='dizem que quem passa as peças pela mão a vida inteira acaba lendo a peça de longe'),
    'mao_ourives': dict(nome='a Mão de Ourives', faz='prumo +2 na forja e no couro (só nos efeitos)', fardo='o conserto e o jornal contam metade dos blocos para a maestria', mostra='decide',
                        diz_mostra='a obra que, sem ele, saía com menos efeitos', combina='oficio', medido='+0,27 efeito por obra',
                        desperta=dict(conta='obra3', n=10, como='10 peças de 3 efeitos ou mais, da própria forja'), pista='dizem que quem faz dez peças cheias de feitio fica com a mão de ourives'),
    'fome_crescer': dict(nome='a Fome de Crescer', faz='enquanto persegue um desejo declarado (uma frase e um caminho), os blocos daquele caminho rendem um degrau de talento acima, nunca além do Prodígio; na forja e no couro, não: lá dá +2 de prumo enquanto o desejo durar',
                         fardo='cumprido ou trocado o desejo, apaga para sempre', mostra='decide', diz_mostra='o grau que firma antes do tempo', combina='oficio', medido='(c)',
                         desperta=dict(conta='graus', n=3, como='firmar 3 graus de maestria'), pista='dizem que quem sobe três graus sem parar fica com fome de subir'),
}
LUTA_RAROS = ('sangue_largo', 'peso_mao', 'pe_ligeiro', 'couro_bigorna', 'osso_duro', 'peito_carvalho', 'sono_lebre', 'olho_gato', 'folego_mula', 'sangue_quente', 'voz_comando')
VISIVEIS = ('sangue_largo', 'peso_mao', 'pe_ligeiro', 'olho_liga')      # os que mudam o que se vê: se mostram na primeira vez que agem (os outros, quando decidem)


def pe_degrau(fugas):
    """o degrau do Pé que Cresce pelas fugas que contam: (casas a mais, teste de fuga, golpe livre contra ele, estrada)"""
    d = PE[0]
    for x in PE:
        if fugas >= x[0]: d = x
    return d[1:]


# ---------- OS DONS DE FEITO PRIMEIRO (7.7; o banco inteiro: a semente escolhe 7 por mundo, e a crônica fecha 1 ou 2) ----------
FEITOS_VALE = 7             # quantos valem num mundo
FEITOS_CRONICA = (1, 2)     # quantos a crônica fecha (o morto que o fez primeiro)
FEITOS_POR_PESSOA = 2       # o terceiro feito dá a experiência e a alcunha, não o dom
FEITOS = {
    'mao_que_fez': dict(o_que='matar sozinho um bicho de grau C ou maior com uma arma que ele mesmo forjou', dom='A Mão que Fez', faz='+2 no acerto com as armas da própria forja',
                        usos=None, medido='+7,8', alcunha='Mão-que-Fez'),
    'ferro_nao_matou': dict(o_que='sobreviver a uma luta contra quem tinha o conjunto duas categorias acima', dom='O que o Ferro Não Matou',
                            faz='o golpe que o derrubaria o deixa com 1 PV (o salvamento de 1 PV é um só por dia, venha de onde vier)', usos=('dia', 1), medido='+5,6', alcunha='o que o Ferro Não Matou'),
    'voz_dobra': dict(o_que='fazer render um bando inteiro (3 ou mais) sem matar nenhum', dom='A Voz que Dobra', faz='com 1 ação, todo inimigo a 3 casas testa a coragem contra 24',
                      usos=('luta', 1, 2), medido='+9,0 (o banco, DN2; o desenho: +7,4)', alcunha='Voz-que-Dobra', cd=24, casas=3),
    'maos_puxam': dict(o_que='firmar três que rolavam a morte, no mesmo dia', dom='As Mãos que Puxam', faz='com 1 ação, quem caiu colado fica estável e para de sangrar', usos=('dia', 1),
                       medido='(d)', alcunha='Mãos-que-Puxam'),
    'pe_estrada': dict(o_que='andar todas as estradas do mapa', dom='O Pé de Estrada', faz='cada trecho de estrada leva 1 bloco a menos (no mínimo 1); o bando da estrada não o surpreende',
                       usos=None, medido='(d)', alcunha='Pé-de-Estrada'),
    'punho_malho': dict(o_que='vencer de mãos nuas quem empunhava arma Rara ou melhor', dom='O Punho de Malho', faz='as mãos batem como maça da categoria da melhor peça que veste, até Rara',
                        usos=None, medido='(d; é a maça)', alcunha='Punho-de-Malho'),
    'nome_praca': dict(o_que='vender numa loja, por 1.000 de prata ou mais, uma peça que ele forjou', dom='O Nome de Praça', faz='a loja paga 5 pontos a mais pelas peças dele (até 53,3%)',
                       usos=None, medido='(c)', alcunha='o Nome da Praça', paga=0.05),
    'laco_nucleo': dict(o_que='forjar uma peça com o núcleo de um bicho que ele mesmo matou', dom='O Laço de Núcleo', faz='a peça com núcleo da própria caça nasce com +1 efeito (no teto; a sobra enche)',
                        usos=None, medido='(c)', alcunha='o do Núcleo'),
    'fogo_guardado': dict(o_que='forjar uma peça com 4 efeitos ou mais', dom='O Fogo Guardado', faz='numa obra por dia, prumo +5', usos=('dia', 1), medido='+0,68 efeito naquela obra',
                          alcunha='o do Fogo Guardado', prumo=5),
    'voltou_fundo': dict(o_que='descer ao último nível de uma masmorra e voltar sozinho', dom='O que Voltou do Fundo', faz='na masmorra, o escuro não pesa no golpe (no tiro, metade); +4 para achar armadilha',
                         usos=None, medido='(d)', alcunha='o que Voltou do Fundo'),
    'lambido_fogo': dict(o_que='ferir um dragão e viver', dom='O Lambido do Fogo', faz='o fogo (o sopro, a brasa, o feitiço de fogo) tira dele um terço a menos', usos=None, medido='(d)',
                         alcunha='Lambido-do-Fogo'),
}
LUTA_FEITOS = ('mao_que_fez', 'ferro_nao_matou', 'voz_dobra', 'maos_puxam', 'punho_malho', 'voltou_fundo', 'lambido_fogo')
MAO_QUE_FEZ = 2             # +2 no acerto com as armas da própria forja (no teto de +8 dos fixos novos: P3)
LAMBIDO = 2 / 3             # o fogo tira dele um terço a menos
VOLTOU_ARMADILHA = 4
NOME_PRACA = 1000           # o feito do Nome de Praça: a peça da própria forja vendida numa loja por 1.000 de prata ou mais
PUNHO_ATE = 2               # o Punho de Malho: a maça da categoria da melhor peça que veste, até Rara


def feitos_vale(semente):
    """os 7 feitos primeiros que valem neste mundo: FUNÇÃO PURA da semente (nada se grava: o SÓ O MESTRE os mostra)"""
    return sorted(random.Random(f'feitos|{semente}').sample(sorted(FEITOS), FEITOS_VALE))


def feitos_cronica(semente):
    """os 1 ou 2 dos 7 que a crônica fecha (o morto que o fez primeiro): função pura da semente (a entrada e o gerador os gravam em mundo.feitos, com cronica: True)"""
    r = random.Random(f'feitos_cronica|{semente}'); v = feitos_vale(semente)
    return sorted(r.sample(v, r.randint(*FEITOS_CRONICA)))


# ---------- AS JURAS (7.8) ----------
JURA_VIU = -2               # quebrar: quem viu lembra −2 (e aquela jura não se faz de novo)
JURA_GENTE = 0.01           # na gente do mundo: em 1 de cada 100 dos que lutam
JURAS = {
    'mao_certa': dict(nome='a Jura da Mão Certa', da='o golpe e o tiro que erram por 1 a 5 acertam', preco='na luta, o dado dele nunca explode nem dá crítico', janela=5, quebra=(), medido='+6,0'),
    'corpo_pedra': dict(nome='a Jura do Corpo de Pedra', da='não sangra, não se envenena, a perna ferida não o derruba, a ferida do tronco não lhe tira fôlego', preco='nunca recua, nunca foge, nunca se rende',
                        quebra=('recuar', 'render'), medido='+4,6'),      # (a conferência do Dia 59) a ordem de render-se também o quebra: "nunca se rende"
    'sangue_feitico': dict(nome='a Jura do Sangue no Feitiço', da='o feitiço custa uma ferida leve no braço em vez da Mana e sai um grau acima no efeito (nunca acima do grau 4; no grau 5 o braço paga só os 10 de Mana, nunca o preço, e o efeito não sobe)',
                           preco='a Mana dele não volta sozinha (só a poção e o rito)', quebra=(), medido='(d)'),
    'nome_calado': dict(nome='a Jura do Nome Calado', da='nenhum feito dele vira notícia, nenhuma peça leva o sinete, a cobiça pela peça alta não o acha', preco='nunca tem alcunha nem fama; a loja paga a ele como a um estranho',
                        quebra=(), medido='(d)'),
    'ferro_dado': dict(nome='a Jura do Ferro Dado', da='prumo +4 na forja e no couro (só nos efeitos)', preco='nunca vende nem troca o que forja: dá, ou guarda', quebra=('vender',), prumo=4, medido='+0,54 efeito por obra'),
    'ultima_guarda': dict(nome='a Jura da Última Guarda', da='com um aliado caído na luta, +2 no acerto e não testa a coragem', preco='não recua nem foge enquanto houver um caído vivo do seu lado',
                          quebra=('recuar',), acerto=2, medido='(d; o 3 contra 3)'),
}
JURA_DESFAZ = 'um ano de vida ou um núcleo Épico ou melhor'


# ---------- OS VÍCIOS DE OFÍCIO (7.9): um por caminho no Treinado ----------
VICIO_VAGAS = 3             # três vagas...
VICIO_MESTRE = 1            # ... e mais uma no primeiro Mestre
VICIO_DESDE = 4             # o caminho deixa o vício no Treinado
VICIO_LUTA_MAX = 5          # os de luta, três juntos, até +5 (o banco confere)
VICIOS = {
    'fio': dict(chave='corte_limpo', nome='o corte limpo', faz='a ferida que ele abre sangra 1 rodada a mais'),
    'haste': dict(chave='cabo_comprido', nome='o cabo comprido', faz='+2 no golpe livre do alcance'),
    'peso': dict(chave='pe_plantado', nome='o pé plantado', faz='+2 contra ir ao chão (na resistência à carga de pernas)'),
    'tiro': dict(chave='olho_vento', nome='o olho que mede o vento', faz='a chuva e o vento tiram 1 a menos no tiro'),
    'forja': dict(chave='olho_fogo', nome='o olho do fogo', faz='lê a categoria e a durabilidade de toda peça de metal à vista; o conserto rende 2 a mais por bloco'),
    'couro': dict(chave='costura_dupla', nome='a costura dupla', faz='a armadura de couro que ele veste perde 1 de durabilidade a menos por luta'),
    'caça': dict(chave='rastro_fresco', nome='o rastro fresco', faz='+1 no rastro'),
    'coleta': dict(chave='mao_acha', nome='a mão que acha', faz='+1 na coleta'),
    'comércio': dict(chave='primeira_venda', nome='a primeira venda', faz='+1 ponto no que a loja paga, na primeira venda do dia'),
    'cura': dict(chave='atadura_firme', nome='a atadura firme', faz='a atadura corta 1 filete a mais'),
    'alquimia': dict(chave='dose_certa', nome='a dose certa', faz='a poção que ele faz cura +1 por dose'),
    'encanto': dict(chave='runa_paciente', nome='a runa paciente', faz='o encanto que falha tira 5 de durabilidade a menos'),
    'manha': dict(chave='pe_gato', nome='o pé de gato', faz='+1 para andar escondido'),
    'arcano': dict(chave='reserva', nome='a reserva', faz='+1 de Mana máxima'),
    'fé': dict(chave='reza_curta', nome='a reza curta', faz='o primeiro feitiço da fé de cada luta custa 1 de Mana a menos'),
    'verde': dict(chave='cheiro_mato', nome='o cheiro do mato', faz='no ermo do laço, o bicho não o surpreende'),
    'pacto': dict(chave='praga_comprida', nome='a praga comprida', faz='o mau-olhado dele dura 1 rodada a mais'),
}
VICIO_DE = {v['chave']: c for c, v in VICIOS.items()}       # a chave do vício → o caminho
CABO_COMPRIDO = 2
PE_PLANTADO = 2
CONSERTO_FOGO = 2
PRIMEIRA_VENDA = 0.01
DOSE_CERTA = 1              # a dose certa: +1 de PV por dose de cura que ele dá (ou bebe)
RASTRO_FRESCO = 1
MAO_ACHA = 1
RUNA_PACIENTE = 5
PE_GATO = 1
RESERVA = 1


# ---------- AS ALCUNHAS (7.9): andam com a notícia ----------
ALCUNHA_MAX = 3             # no máximo 3 (a quarta boa tira a boa mais velha; a ruim só sai com um feito bom no mesmo lugar ou depois de um ano)
ALCUNHA_ANO = 364
ALCUNHA_MEMORIA = dict(boa=(2, 1), ruim=(-2, -1))  # quem tem nome, onde a notícia chegou, lembra "ouviu falar" (direto, boato)
ALCUNHA_LOJA = 0.025        # a alcunha de ofício: a loja daquele lugar paga 2,5 pontos a mais pelas peças dele
ALCUNHA_LENDA = (1, 2)      # as Lendas nascem com 1 ou 2 alcunhas, da crônica
ALCUNHA_VETERANO = 0.5      # os veteranos, com uma, metade das vezes
ALCUNHAS = {                # os moldes de frase (o script tira o nome do feito; o jogador recusa a boa, a ruim não)
    'obra': ('boa', 'o {agente} da {cat}'), 'masmorra': ('boa', 'o que limpou {lugar}'), 'frente': ('boa', 'Mata-{alvo}'), 'torneio': ('boa', 'o Campeão do Rei'),
    'dragao': ('boa', 'Mata-Serpe'), 'chefe': ('boa', 'Mata-{alvo}'), 'feito': ('boa', '{alcunha}'),
    'fio': ('boa', 'o Sangue {de}'),         # (a etapa do peso) a quarta camada do fio: o nome do antepassado volta a andar com o personagem
    'furto': ('ruim', 'Mão-Leve'), 'fuga': ('ruim', 'o Pé-de-Vento'), 'guarda': ('ruim', 'o Matador da Guarda'), 'jura': ('ruim', 'o Perjuro'), 'rendeu': ('ruim', 'o que se Rendeu'),
}
AGENTE = {'forja': 'Ferreiro', 'couro': 'Coureiro', 'encanto': 'Runeiro', 'alquimia': 'Boticário'}
VETERANOS = ('o Lobo', 'o Corvo', 'Mão-de-Ferro', 'o Calado', 'Olho-de-Falcão', 'o Rubro', 'Cabeça-de-Cinza', 'Meio-Dente', 'o Torto', 'Lâmina-Fria', 'Ombro-de-Boi', 'o Teimoso')
LENDA_FEITO = (('matou o', 'Mata-{fera}'), ('ponte', 'o da Ponte'), ('desceu', 'o que Voltou da Ruína'), ('fenda', 'o Fecha-Fenda'), ('serra no inverno', 'o da Marcha do Inverno'),
               ('torneio', 'o Tricampeão'), ('cerco', 'o Quebra-Cerco'), ('orcs', 'o Caça-Orcs'), ('veio de ferro', 'o do Veio'), ('peste', 'a Mão da Peste'))


# ---------- AS MEDIDAS DO MUNDO (8.8; a fase 3 conta as feridas e as estradas) ----------
MEDIDAS = {
    'feridas': dict(nome='as feridas graves vividas', sinal='O Couro Mais Cortado', faz='a primeira ferida grave de cada luta vira leve'),
    'estradas': dict(nome='as estradas andadas', sinal='O Pé Mais Andado', faz='nunca é surpreendido na estrada'),
}
MEDIDA_ESTRADAS_RIVAIS = True       # (a conferência do Dia 59; LEITURA DO MESTRE) os rivais andam estradas: o plano que leva o grupo a um lugar (a masmorra, o chefe, o dragão, a missão,
                            # a forja na capital) põe em marca.andou de cada um o caminho mais curto da casa até lá (rivais.estradas_do_plano), no evento que fecha o plano; só a conta
                            # das estradas (sem experiência, sem primeira chegada). Sem isto, só o personagem enchia a medida, e o sinal saía de graça para ele com as 2 estradas
                            # de antes da regra. Para voltar: False

# ---------- a conta rápida (conta.py): os pontos de vitória do dom de luta no duelo de iguais, por cima da curva ----------
# (o conserto da fase 3) são os números do DESENHO (7.5 e 7.6), não os do banco: o DN1 mede cada um no cenário dele (o Peso, depois do conserto, de +2 a +10 conforme a técnica;
# o Sangue Largo, de +0 a +6). A conta rápida segue com estes até o Mestre mandar copiar os do banco (a mudança mexe na luta de longe dos rivais e no ano)
DOM_PONTOS = dict(peso_mao=9.1, couro_bigorna=5.4, sangue_quente=4.5, folego_mula=2.8, osso_duro=1.5, peito_carvalho=1.1, sangue_largo=6.0)
PESO_TECNICAS = ('roda', 'sanha', 'trunfos', 'tranco', 'corte_fundo', 'rasteira', 'golpe_voto', 'rito_veia')      # na conta: o Peso da Mão vale para quem tem uma técnica de dano
DOM_PONTOS_FEITO = dict(mao_que_fez=7.8, ferro_nao_matou=5.6)      # os dons de feito de luta medidos no duelo (a Mão que Fez, só com a arma da própria forja)
DOM_PONTOS_JURA = dict(mao_certa=6.0, corpo_pedra=4.6)             # as juras de luta medidas no duelo
