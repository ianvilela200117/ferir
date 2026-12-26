"""tabelas_habilidades.py — MOTOR 10, A PARTE 2, FASE 2: AS HABILIDADES E O TESTE DE FALA (o contrato: projeto/etapa_efeitos/DESENHO.md, seção 6; o capítulo 29 e o 30).

Nenhum número de habilidade mora fora desta página. Uma HABILIDADE é um jeito de fazer, com nome, que muda um número ou uma regra quando a pessoa age (6.1):
  campo (batalhar · curar · convencer · trabalhar · copiar · mover · lançar) · tipo (ativa, passiva, reação, postura, acesa, declarada, de cargas) · ritmo (de mão, de luta,
  de dia, de cena) · custo · caminho (um dos 17, que segura o grau: as de arma usam a maior mão de arma da família dela) · teto (a força no Grão-Mestre) · origem (até que grau sobe).
O GRAU (Iniciante, Aprendiz, Adepto, Perito, Mestre, Grão-Mestre: I·Ap·Ad·P·M·GM) sobe pelo uso, para sempre (6.2), contado em MARCAS de cena, com sete freios; e a PILHA
cresce dentro da cena (6.3). O grau é o teto da pilha. A força que cada grau deixa é a régua de 3.1: I até o fraco (5 pontos), Ap e Ad até o normal (10), P e M até o forte (20),
GM até o teto dela. "+6,2" quer dizer que quem tem a habilidade vence 56,2% do duelo de iguais (nível 50, mão de Mestre, tudo Raro, começando perto).
O TESTE DE FALA (6.6) só rola no pedido que o jogador declara (`fala.py pede`), com o degrau e a chance mostrados antes; a conversa comum segue pela opinião.
"""
import tabelas_efeitos as TE

GRAUS = ('Iniciante', 'Aprendiz', 'Adepto', 'Perito', 'Mestre', 'Grão-Mestre')
CURTO = ('I', 'Ap', 'Ad', 'P', 'M', 'GM')
GM = 5
MARCAS = (0, 10, 30, 80, 200, 500)          # as marcas que cada grau pede (a escada do Ferir, em marcas de cena), vezes o talento do caminho
DESCONTO = (0, 0, 1, 1, 2, 2)               # o desconto da marca pelo próprio grau (o Mestre aprende menos de cada cena)
MAO_DO_GRAU = (0, 0, 0, 2, 4, 6)            # a mão no caminho que segura o grau: Perito pede Iniciante, Mestre Treinado, Grão-Mestre Mestre
FEITO_DO_GRAU = {4: 'vencer com ela uma cena de dureza 5', 5: 'um segundo feito, diante de alguém com nome, que vira notícia'}
FEITO_DUREZA = 5
FORCA_DO_GRAU = ('fraco', 'normal', 'normal', 'forte', 'forte', None)     # a força que o grau deixa (None: o teto da habilidade)
MARCA_MAX = 6               # uma marca por cena, de 0 a 6: dureza + 1 (usada 3 vezes ou mais, ou a de luta ou de dia venceu a cena) − o desconto do grau
USOS_MAIS = 3               # usada tantas vezes na cena: +1 na marca
DUREZA_1_ATE = 2            # a dureza 1 dá marca até o Adepto; do Adepto em diante, não (quem só bate em fraco para no Adepto)
DUREZA = (0.10, 0.30, 0.55, 0.80)           # a chance de dar errado: menos de 10% dureza 1 · 10 a 29% 2 · 30 a 54% 3 · 55 a 79% 4 · 80% ou mais 5
DUREZA_FOGE = dict(coragem=-6, solta=2.3, cercada=1.2)      # (o jogador de guerra) a presa que foge ao primeiro sangue (a corça) vale menos luta do que a conta rápida diz: quanto se soma, em logit, à chance de quem a caça.
# Medido em lutas de verdade: contra 2 corças a conta dava 64% e a luta 95%; com a fuga cortada (o cerco), 82%
DUREZA_TRATAR = dict(leve=2, grave=3, caido=4)  # sem chance a medir, a coisa diz: no tratamento, a ferida leve 2, a grave 3, quem caiu 4
DUREZA_OBRA_SEM_RISCO = 1   # o conserto e o ajuste não falham: dureza 1 (dão marca até o Adepto)
VAGAS = 6                   # o teto de ANTES da árvore, que só o validador ainda lê (o save velho pode guardar 6): as vagas de hoje são as do nível, 4 no nível 5 (habilidade.vagas)
TETO_TALENTO = {-2: 2, -1: 4}               # o talento tranca: o Negado para no Adepto, o Lerdo no Mestre (os outros, no Grão-Mestre)
UM_GRAU_POR_DIA = True
GRAU_MAIS = 1               # cada grau acima do Iniciante dá +1 em todo teste que a própria habilidade rola (quando a tabela dela não diz outro número)


def dureza(chance_errar):
    """a dureza (1 a 5) pela chance de dar errado, que o script já sabe antes do dado"""
    return 1 + sum(1 for x in DUREZA if chance_errar >= x)


def forca_do_grau(k, g):
    """a força que o grau g deixa nesta habilidade (nunca acima do teto dela)"""
    f = FORCA_DO_GRAU[g] or HABILIDADES[k]['teto']; t = HABILIDADES[k]['teto']
    return f if TE.FORCAS.index(f) <= TE.FORCAS.index(t) else t


def pontos_do_grau(k, g): return TE.FORCA_PONTOS[forca_do_grau(k, g)]


# ---------- AS ORIGENS (6.5): de onde veio diz até que grau sobe ----------
ORIGENS = ('classe', 'mestre', 'licao', 'estalo', 'livro', 'legado')
ORIGEM_DIZ = dict(classe='da classe', mestre='de um mestre', licao='da lição (a cena)', estalo='do estalo', livro='do livro', legado='do legado de um mestre morto', copia='da cópia (colher o jeito)', arvore='da árvore (a build)')
ORIGEM_TETO = dict(classe=5, mestre=4, licao=3, estalo=3, livro=4, legado=5, copia=4, arvore=5)      # (a build, turno 42) a árvore: até o Grão-Mestre      # a classe: Comum Perito, Incomum Mestre, Rara para cima Grão-Mestre (fase 4: até lá, a do Mestre)
ORIGEM_CURTA = dict(C='classe', Me='mestre', Li='licao', E='estalo', Lv='livro', Lg='legado')
ORIGEM_DIZ['criada'] = 'da mão de quem a criou'; ORIGEM_TETO['criada'] = 3; ORIGEM_CURTA['Cr'] = 'criada'      # (variedade) a que o jogador inventa (a área 8, ativas.py): `origens=('Cr',)` no registro dela; nenhuma de hoje a tem
APELAO_SO_DE = ('legado', 'classe', 'arvore')      # (a build) o degrau IV do ramo da Roda: nasce Iniciante         # o apelão de habilidade só nasce de legado ou de classe Lendária, sem exceção
ENSINA_DESDE = 1            # (a etapa do Dia 310; era 3, o Perito) quem ensina tem a habilidade um grau acima do que ensina: ela nasce no Iniciante, e quem a tem no Aprendiz já a ensina
ENSINA_OPINIAO = dict(fraco=0, normal=1, forte=3)    # (era 3/3/6) a estima que o mestre pede para ensinar de graça; sem ela, cobra o salário dele por bloco (tabelas_mundo.SALARIO). Ninguém vivo ensina um apelão
ENSINA_NUNCA = -3           # a quem ele quer mal (a opinião −3 ou menos), nem por prata
ENSINA_BLOCOS = dict(fraco=6, normal=10, forte=20)   # (era 10/20/40) os blocos de treino juntos
ENSINA_MESA = dict(quem=3, quantas=2)                # a linha da MESA ("Ensinam aqui"): até 3 pessoas, com até 2 técnicas cada
LIVRO_BLOCOS = dict(fraco=10, normal=10, forte=30)   # o estudo do escrito (teto normal: 10 blocos; forte: 30)
LEGADO_LUTAS = 5            # o legado: 5 lutas de verdade com a peça do mestre morto, ou 30 blocos no caderno dele
LEGADO_BLOCOS = 30
ESTALO = {3: 0.08, 2: 0.04}  # o estalo: em luta de verdade com a arma, rolagem oculta: 8% com dureza 3 ou mais, 4% com 2 (nada com 1); no máximo um por semana
ESTALO_SEMANA = 7
ESTALO_LISTA = {             # a lista curta do estalo, por família de arma (6.5)
    'martelo': ('tranco', 'golpe_quebra'), 'maça': ('tranco', 'golpe_quebra'), 'malho': ('tranco', 'golpe_quebra', 'varrida'),
    'espada': ('riposta', 'corte_fundo'), 'montante': ('riposta', 'corte_fundo', 'varrida'),
    'adaga': ('corte_fundo',), 'machado': ('corte_fundo', 'varrida'),
    'lança': ('rasteira', 'manter'), 'alabarda': ('rasteira', 'manter'),
    'arco': ('mira_firme',), 'besta': ('mira_firme',),
}
COPIA = dict(base=0.40, acima=0.10, abaixo=0.15, colher=0.05, min=0.05, max=0.90, tentativas=3, teto=4, ver=3)      # 6.5: colher o jeito
COPIA_PEDE = dict(fraco=2, normal=4, forte=6)        # a mão que a técnica pede para copiar: fraco Iniciante, normal Treinado, forte Mestre (apelão e assinatura não se copiam)
ECO_MAX = 3                 # o Eco de Golpe copia no máximo 3 técnicas assim

# ---------- AS PILHAS DA CENA (6.3): a pilha cresce dentro da cena; o grau é o teto dela ----------
RODA_BATIDA = 0.05          # cada batida: +5% de dano (TÉCNICA)
RODA_ACERTO_A_CADA = 2      # a cada 2 batidas, +1 no acerto (P3)
RODA_FECHO_DESDE = 3        # o fecho pede 3 batidas ou mais; sem a ordem, sai sozinho aos 4 (ou no teto, se o teto é menor)
RODA_FECHO_SOZINHO = 4
RODA_FECHO_FUNDO = 2        # o fecho fundo: os dados da arma rolam 1 vez a mais a cada 2 batidas (o maior entre isso, o crítico e o Golpe do Fim: P2)
RODA_FECHO_TRANCO = 3       # o fecho tranco: carga de cabeça 3 por batida
RODA_ABRIR = -2             # o ABRIR (Perito): a primeira batida que acerta em cada turno tira 2 da Defesa do alvo até o fim do turno (não soma com o aberto: P3)
RODA_ENTRA = (0, 0, 0, 0, 1, 2)             # o Mestre entra quente (a primeira batida da luta já conta 1); o Grão-Mestre entra com 2
SANHA_PONTO = 0.05          # cada ponto da Sanha: +5% de dano (TÉCNICA); a cada 2, +1 no acerto
SANHA_ACERTO_A_CADA = 2
SANHA_DEFESA = -1           # o preço: −1 na Defesa enquanto dura
SANHA_CORAGEM = 4           # +4 na coragem (P3)
SANHA_CABECA = 3            # com 3 pontos, a ferida leve na cabeça não atordoa
SANHA_CANSA_A_CADA = 2      # no fim, +1 de cansaço a cada 2 pontos (o maior que ela teve)
ESTANCA_CURA = (0.04, 0.03)  # a Mão que Estanca: a atadura cura 4% do PV máximo, +3% por ponto da pilha (no teto do dia, P7)
ESTANCA_LEVANTA = 0.10       # a Mão que Estanca do Grão-Mestre: o caído colado levanta com 10% do PV (no teto do dia), uma vez por luta; do Mestre, o caído colado fica firme
ESQUENTA_DIAS = 0.5          # a Mão que Esquenta: +½ dia de repouso no próximo, por ponto da pilha (os pacientes tratados no dia)
ESQUENTA_CANSA_A_CADA = 2
FIO_MAIS = 2                 # o Fio da Conversa: +2 no próximo pedido por fio; com 3 fios, o pedido sobe um degrau sem subir a CD
FIO_DEGRAU = 3
MALHO_PRUMO = 2              # o Malho Quente: a obra que fecha quente ganha prumo igual a metade do calor
MALHO_CANSA_A_CADA = 2
CORRENTE_CONJ = 1            # A Corrente: cada feitiço seguido dá +1 na Conjuração (no teto de +8) e +5% de dano de feitiço
CORRENTE_DANO = 0.05
TRUNFO_CONDICOES = ('carga', 'pernas', 'abalado', 'metade')      # a condição do trunfo: carga>=N (a barra de cabeça do alvo), pernas>=N, abalado, metade (abaixo de metade do PV)
TRUNFO_USOS = ('dano', 'rasteira', 'corte', 'tranco', 'ameaca', 'nao')
TRUNFO_DESDE = dict(dano=0, rasteira=0, corte=2, tranco=3, ameaca=4, nao=0)    # os efeitos abrem com o grau: I a rasteira; Ad o corte; P o tranco; M a ameaça
TRUNFO_CORTE = (0.20, 3)     # o trunfo de corte: filete de 1/5 por 3
TRUNFO_AMEACA = 18           # a ameaça: coragem contra 18 + o dado
BRADO_CASAS = 3
MIRA_FRESTA = -5            # a Mira Firme do Perito: mirar a fresta, no tiro, pede −5 (e não os −8 de tabelas.MIRA_ACERTO; o contrato dizia −4: DESENHO 12.4)
FERRO_CANSA = 1             # o Ferro em Brasa dói: +1 de cansaço em quem o leva
FERRO_LEVE_DIAS = 1         # fora da luta (1 bloco), a ferida leve sara com 1 dia de repouso; no Grão-Mestre, a grave com 3
FERRO_GRAVE_DIAS = 3

# ---------- O CATÁLOGO (52, e as 24 Artes) ----------
# chave: nome (à mesa), campo, tipo, ritmo, custo, caminho, teto, origens (as letras do contrato), armas (as famílias em que vale; None: todas), ordem (a palavra do `fazer`),
# g (os números por grau, I·Ap·Ad·P·M·GM), medido (os pontos de vitória do contrato por grau, ou None), mede ('m' medido, 'c' conta, 'd' desenho; 'remede': a HB1 remede pelas regras
# de P2 e P3), cena (onde o banco a mede), licao (o gatilho da lição), faz (a frase).
PESO = ('maça', 'martelo', 'malho')
FIO = ('adaga', 'espada', 'machado', 'montante')
HASTE = ('lança', 'alabarda')
TIRO = ('arco', 'besta')
IMPACTO = ('maça', 'martelo', 'malho', 'punho')
APARA = ('espada', 'montante')              # quem apara: a espada, o montante e o escudo (a Riposta)

HABILIDADES = {
    # ---- BATALHAR ----
    'roda': dict(nome='a Roda do Malho', campo='batalhar', tipo='acesa', ritmo='mao', custo='o fôlego do martelo', caminho='peso', teto='apelão', origens=('Lg', 'C'), armas=PESO, ordem='roda',
                 g=dict(batidas=(2, 3, 3, 4, 5, 6)), medido=(4.2, 5.4, 9.2, 15.9, 17.8, 25.1), mede='m', cena='duelo de martelo',
                 faz='a dança do martelo no compasso da bigorna: cada golpe da Roda, acerte ou não, é uma batida (+5% de dano; a cada 2, +1 no acerto); do Adepto, o FECHO (fundo ou tranco); do Perito, o ABRIR; o Mestre entra quente; o Grão-Mestre entra com 2 e o golpe que o fere não tira batida'),
    'sanha': dict(nome='a Sanha', campo='batalhar', tipo='acesa', ritmo='luta', custo='−1 na Defesa; não recua, não guarda, não lança; no fim, +1 de cansaço a cada 2 pontos', caminho='arma', teto='forte',
                  origens=('C', 'Me'), armas=None, ordem='sanha', g=dict(pontos=(2, 3, 4, 5, 6, 8), usos=(1, 1, 1, 1, 2, 2)), medido=(4.3, 5.6, 9.0, 10.9, 13.9, 15.8), mede='m', cena='duelo de espada',
                  faz='a fúria: acende sem ação no primeiro golpe que tira PV de alguém ao alcance; +1 ponto no começo de cada turno e por golpe que tira PV, dado ou levado (+5% de dano; a cada 2, +1 no acerto); +4 na coragem; com 3 pontos a ferida leve na cabeça não atordoa; a rodada sem sangue perde metade; sem fôlego, apaga'),
    'trunfos': dict(nome='os Trunfos', campo='batalhar', tipo='cargas', ritmo='luta', custo='os dados por luta (voltam com um bloco de descanso)', caminho='arma', teto='forte', origens=('C', 'Me'), armas=None, ordem='trunfo',
                    g=dict(dados=((1, 4), (1, 6), (2, 4), (2, 6), (2, 8), (3, 6))), medido=(5.3, 7.1, 9.8, 13.3, 17.9, 18.2), mede='m', cena='duelo de espada',
                    faz='cada trunfo gasta um dado: um por turno, no primeiro golpe que acerta e cumpre a condição, no dano (o dado soma uma vez, sem dobrar no crítico) ou no efeito: rasteira (I), corte (Ad), tranco (P), ameaça (M)'),
    'tranco': dict(nome='o Tranco de Luta', campo='batalhar', tipo='declarada', ritmo='luta', custo='os usos por luta', caminho='peso', teto='forte', origens=('E', 'Me'), armas=IMPACTO, ordem='tranco',
                   g=dict(usos=(1, 1, 1, 2, 2, 3), acerto=(-2, -1, 0, 0, 0, 0)), medido=(3.5, 3.5, 4.6, 7.6, 7.6, 9.0), mede='m', cena='duelo de martelo',
                   faz='o golpe declarado que acerta tira o turno seguinte do alvo e lhe dá o calejo de cabeça (nunca na cabeça firme; ninguém perde mais de 1 turno em cada 3); do Mestre, esse calejo não sobe a resistência'),
    'corte_fundo': dict(nome='o Corte Fundo', campo='batalhar', tipo='declarada', ritmo='mao', custo='−2 no acerto do golpe declarado', caminho='fio', teto='normal', origens=('E', 'C', 'Me'), armas=FIO, ordem='corte',
                        g=dict(filete=((0.20, 3), (0.25, 3), (1 / 3, 3), (1 / 3, 4), (0.50, 3), (0.50, 4)), acerto=(-2,) * 6), medido=(1.9, 3.1, 4.1, 5.3, 7.4, 7.4), mede='m', cena='duelo de espada',
                        faz='o primeiro golpe do turno (−2 no acerto) abre um filete de sangue'),
    'rasteira': dict(nome='a Rasteira', campo='batalhar', tipo='declarada', ritmo='mao', custo='−2 no acerto do golpe declarado', caminho='haste', teto='normal', origens=('E', 'Me'), armas=HASTE + PESO, ordem='rasteira',
                     g=dict(carga=(3, 4, 5, 6, 7, 8), acerto=(-2,) * 6), medido=None, mede='d', cena='duelo de lança',
                     faz='o primeiro golpe do turno (−2 no acerto) soma carga de pernas: cheia, ao chão'),
    'riposta': dict(nome='a Riposta', campo='batalhar', tipo='reacao', ritmo='mao', custo='a reação', caminho='fio', teto='normal', origens=('E', 'Me', 'C'), armas=APARA, ordem=None,
                    g=dict(margem=(2, 3, 4, 5, 6, 8), acerto=(-2, -2, -1, -1, 0, 0)), medido=(3.4, 4.0, 5.7, 5.8, 8.6, 10.5), mede='m', cena='duelo de espada',
                    faz='o golpe que erra você por pouco (e que você apara) devolve um golpe livre'),
    'golpe_quebra': dict(nome='o Golpe de Quebra', campo='batalhar', tipo='passiva', ritmo='mao', custo='+1 de fôlego no golpe em que vale', caminho='peso', teto='normal', origens=('E', 'C', 'Me'), armas=IMPACTO, ordem=None,
                         g=dict(prot=(0.8, 0.75, 0.67, 0.6, 0.57, 0.55)), medido=(1.3, 1.3, 4.4, 7.7, 9.1, 9.8), mede='m', cena='contra a armadura uma acima',      # (DESENHO 12.4: o Mestre e o GM, ×0,57 e ×0,55; o contrato, ×0,55 e ×0,5, mediu +9,6 e +12,7)
                         faz='contra armadura de categoria maior que a arma, a proteção conta menos (o mesmo efeito da Perfura e da mira na fresta: vale o maior)'),
    'bigorna': dict(nome='a Guarda de Bigorna', campo='batalhar', tipo='postura', ritmo='mao', custo='o acerto a menos', caminho='arma', teto='forte', origens=('C', 'Me'), armas=None, ordem='bigorna',
                    g=dict(defesa=(1, 2, 2, 3, 3, 4), acerto=(-1, -1, -1, -1, 0, 0)), medido=(0.0, 3.0, 3.0, 6.7, 9.4, 13.1), mede='m', cena='duelo de espada',
                    faz='a postura `bigorna`: Defesa a mais, acerto a menos; do Adepto, firme (a perna ferida não derruba)'),
    'brado': dict(nome='o Brado de Guerra', campo='batalhar', tipo='ativa', ritmo='luta', custo='1 ação, uma vez por luta', caminho='arma', teto='forte', origens=('C', 'Li', 'Me'), armas=None, ordem='brado',
                  g=dict(cd=(20, 21, 22, 24, 26, 29)), medido=(1.1, 2.3, 2.8, 4.0, 7.8, 12.5), mede='m', cena='duelo de espada', licao='vencer com metade dos seus no chão',
                  faz='quem está a 3 casas testa a coragem (a escada do medo; testa junto das outras fontes novas, no fim da rodada)'),
    'teima': dict(nome='a Teima', campo='batalhar', tipo='passiva', ritmo='mao', custo='—', caminho='arma', teto='normal', origens=('Li', 'C', 'Me'), armas=None, ordem=None,
                  g=dict(acerto=(1, 1, 2, 2, 3, 4)), medido=(1.0, 1.8, 2.3, 3.2, 3.9, 6.1), mede='m', cena='duelo de espada', licao='vencer abaixo de 1/4 do PV',
                  faz='abaixo de metade do PV, acerto a mais'),
    'varrida': dict(nome='a Varrida', campo='batalhar', tipo='ativa', ritmo='luta', custo='os usos por luta', caminho='arma', teto='normal', origens=('E', 'C', 'Me'), armas=('montante', 'machado', 'malho', 'alabarda'), ordem='varrida',
                    g=dict(usos=(1, 1, 2, 2, 3, 3), inteiro=(False, False, False, False, False, True)), medido=None, mede='c', cena='um contra três',
                    faz='o golpe que acerta pega também um outro inimigo colado, com metade do dano (no Grão-Mestre, o dano inteiro)'),
    'manter': dict(nome='o Manter à Distância', campo='batalhar', tipo='reacao', ritmo='mao', custo='a reação', caminho='haste', teto='normal', origens=('E', 'Me'), armas=HASTE, ordem=None,
                   g=dict(acerto=(1, 1, 2, 2, 3, 4), segura=(False, False, False, True, True, True)), medido=None, mede='d', cena='lança contra espada, de longe',
                   faz='o golpe livre em quem entra no seu alcance, com acerto a mais; do Perito, se fere, ele não entra'),
    'mira_firme': dict(nome='a Mira Firme', campo='batalhar', tipo='ativa', ritmo='mao', custo='1 ação mirando', caminho='tiro', teto='normal', origens=('C', 'Me', 'E'), armas=TIRO, ordem='mira',      # o E: a lista curta do estalo de 6.5 (arco e besta; DESENHO 12.4)
                       g=dict(acerto=(2, 3, 3, 4, 4, 5), fresta=(False, False, False, True, True, True)), medido=None, mede='d', cena='duelo de arqueiros',
                       faz='1 ação mirando: o próximo tiro tem acerto a mais; do Perito, mirar a fresta pede −5, não −8'),
    'golpe_voto': dict(nome='o Golpe de Voto', campo='batalhar', tipo='ativa', ritmo='mao', custo='2 de Mana (fé), um por rodada', caminho='fé', teto='normal', origens=('C',), armas=None, ordem=None,
                       g=dict(dano=(0.10, 0.15, 0.20, 0.20, 0.25, 0.30), mana=(2,) * 6, dobro=(False,) * 3 + (True,) * 3), medido=None, mede='c', cena='o clérigo de maça contra o igual (e contra o maldito)',
                       faz='depois do acerto, dano a mais; do Perito em diante, o dobro contra o maldito'),
    'rito_veia': dict(nome='o Rito de Veia', campo='batalhar', tipo='acesa', ritmo='luta', custo='1 ação e 1d6 de PV que nada reduz (no Grão-Mestre, 1d4); a cura de magia na cena vale metade', caminho='pacto', teto='forte',
                      origens=('C',), armas=None, ordem='rito', g=dict(dado=(4, 4, 6, 6, 8, 8), turnos=(1, 2, 2, 3, 3, 3), custo=(6, 6, 6, 6, 6, 4)), medido=(0.2, 6.1, 10.1, 15.7, 20.2, 21.3), mede='m', cena='duelo de espada',
                      faz='por N turnos (o de abrir é o primeiro), +1 dado em cada golpe e feitiço (o dado somado: não dobra no crítico)'),      # (DESENHO 12.4: o turno de abrir conta; contar os N depois dele mediu +6,7 · +11,7 · +16,4 · +18,3 · +23,7 · +24,2, fora da faixa em cinco graus)
    # ---- CURAR ----
    'estanca': dict(nome='a Mão que Estanca', campo='curar', tipo='ativa', ritmo='mao', custo='1 ação, em si ou num aliado colado', caminho='cura', teto='forte', origens=('C', 'Me'), armas=None, ordem='atar',
                    g=dict(filetes=(1, 1, 2, 2, 3, 99), pilha=(1, 1, 2, 2, 3, 4), firma=(False, False, False, False, True, True), levanta=(False,) * 5 + (True,)), medido=None, mede='d', cena='três contra três',
                    faz='atar corta filetes e cura 4% do PV máximo, +3% por ponto da pilha (cada atadura seguida na luta; no teto do dia); do Mestre, firma o caído; no Grão-Mestre, o caído levanta com 10% do PV, uma vez por luta'),
    'esquenta': dict(nome='a Mão que Esquenta', campo='curar', tipo='passiva', ritmo='cena', custo='+1 de cansaço a cada 2 tratados', caminho='cura', teto='normal', origens=('C', 'Me'), armas=None, ordem=None,
                     g=dict(pilha=(1, 1, 2, 2, 3, 4)), medido=None, mede='c', cena='o tratar',
                     faz='cada paciente tratado no dia dá +½ dia de repouso no próximo (até +½·+½·+1·+1·+1½·+2); um bloco sem tratar quebra a pilha'),
    'trato': dict(nome='o Trato de Campo', campo='curar', tipo='passiva', ritmo='mao', custo='—', caminho='cura', teto='normal', origens=('C', 'Lv'), armas=None, ordem=None,
                  g=dict(dias=(0.5, 0.5, 1, 1, 1.5, 2), dois=(False,) * 3 + (True,) * 3, grave_treinado=(False,) * 4 + (True, True)), medido=None, mede='c', cena='o tratar',
                  faz='o tratar soma repouso; do Perito, trata 2 por bloco (`tratar PACIENTE e=OUTRO`); do Mestre, a ferida grave pede só a mão de Treinado'),
    'ferro_brasa': dict(nome='o Ferro em Brasa', campo='curar', tipo='ativa', ritmo='mao', custo='dói: +1 de cansaço; na luta, perde 1 ação (do Mestre, não)', caminho='forja', teto='normal', origens=('Li', 'Me'), armas=None, ordem='ferro',
                        g=dict(luta=(False, False, True, True, True, True), sem_acao=(False,) * 4 + (True, True), grave=(False,) * 5 + (True,)), medido=None, mede='d', cena='três contra três', licao='estancar alguém com o ferro da forja',
                        faz='o ferro quente estanca todos os filetes (1 ação na luta, do Adepto; 1 bloco fora, `habilidade.py ferro PACIENTE`: a ferida leve sara com 1 dia de repouso; no Grão-Mestre, a grave com 3)'),
    'sopro_volta': dict(nome='o Sopro de Volta', campo='curar', tipo='ativa', ritmo='dia', custo='1 ação, colado; 2 de cansaço a quem ergue', caminho='cura', teto='forte', origens=('C',), armas=None, ordem='sopro',
                        g=dict(pv=(0.05, 0.05, 0.10, 0.10, 0.15, 0.20)), medido=None, mede='d', cena='três contra três',
                        faz='quem caiu nesta luta levanta com parte do PV (no teto do dia)'),
    'vigilia': dict(nome='a Vigília', campo='curar', tipo='reacao', ritmo='mao', custo='a reação', caminho='cura', teto='normal', origens=('Li', 'Me', 'C'), armas=None, ordem=None,
                    g=dict(qualquer=(False, False, True, True, True, True), casas=(1, 1, 1, 1, 1, 2)), medido=None, mede='d', cena='três contra três', licao='ficar de pé sobre um caído até o fim da luta',
                    faz='um aliado a 1 casa cai: você gasta a reação e o firma (I·Ap só se não golpeou na rodada; no GM, a 2 casas)'),
    'benzimento': dict(nome='o Benzimento', campo='curar', tipo='ativa', ritmo='dia', custo='—', caminho='fé', teto='normal', origens=('C',), armas=None, ordem=None,
                       g=dict(mais=(1, 1, 2, 2, 3, 4), pessoas=(1, 2, 3, 4, 6, 99)), medido=None, mede='d', cena='contra maldição',
                       faz='coragem e Firmeza contra maldição por um dia, em quem se benze (no GM, a casa inteira)'),
    # ---- CONVENCER ----
    'fio_conversa': dict(nome='o Fio da Conversa', campo='convencer', tipo='passiva', ritmo='cena', custo='no 3º fio, −1 na opinião de quem ouve, ganhe ou perca', caminho='comércio', teto='forte', origens=('C', 'Me'), armas=None, ordem=None,
                         g=dict(fios=(1, 1, 2, 2, 3, 3)), medido=None, mede='c', cena='a fala',
                         faz='cada pedido ganho no mesmo lugar no dia dá +2 no próximo; com 3 fios, o pedido sobe um degrau sem subir a CD; falhou, o fio rompe e quem ouviu lembra (−1)'),
    'lingua': dict(nome='a Língua de Feira', campo='convencer', tipo='ativa', ritmo='dia', custo='uma vez por loja por dia', caminho='comércio', teto='normal', origens=('C', 'Me'), armas=None, ordem=None,
                   g=dict(mais=(2, 2, 3, 3, 4, 5), prateleira=(False, False, False, True, True, True)), medido=None, mede='c', cena='o regateio',
                   faz='soma no teste de preço (o regateio); do Perito, regateia também a compra da prateleira'),
    'palavra_firme': dict(nome='a Palavra Firme', campo='convencer', tipo='passiva', ritmo='mao', custo='—', caminho='comércio', teto='normal', origens=('C', 'Me'), armas=None, ordem=None,
                          g=dict(duro=(3, 2, 2, 1, 1, 0), nao_ofende=(False,) * 4 + (True, True)), medido=None, mede='c', cena='a fala',
                          faz='o jeito duro fica mais barato (a CD do duro sobe menos); do Mestre, o duro que falha por menos de 5 não ofende'),
    'voz_praca': dict(nome='a Voz da Praça', campo='convencer', tipo='ativa', ritmo='dia', custo='—', caminho='comércio', teto='forte', origens=('C', 'Li'), armas=None, ordem=None,
                      g=dict(ouvem=(3, 5, 8, 12, 20, 999)), medido=None, mede='d', cena='a fala', licao='vencer um leilão falando',
                      faz='um teste vale para todos os que ouvem (o pregão, o leilão, a tropa), e a notícia anda uma estrada a mais'),
    'avaliador': dict(nome='o Olho de Avaliador', campo='convencer', tipo='passiva', ritmo='mao', custo='—', caminho='comércio', teto='fraco', origens=('C', 'Lv'), armas=None, ordem=None,
                      g=dict(ve=('o degrau certo', 'o degrau certo', 'a opinião exata', 'a CD', 'o querer da semana', 'o fato de maior peso que ele guarda')), medido=None, mede='d', cena='a fala',
                      faz='antes do teste, a mesa mostra o que ele sabe do outro'),
    'ameaca_surda': dict(nome='a Ameaça Surda', campo='convencer', tipo='ativa', ritmo='mao', custo='o jeito duro com Força', caminho='manha', teto='normal', origens=('Li', 'Me', 'C'), armas=None, ordem=None,
                         g=dict(mais=(0, 1, 1, 2, 2, 3)), medido=None, mede='c', cena='a fala', licao='ganhar uma briga sem tirar a arma',
                         faz='soma na ameaça (o duro com Força); passou, ele não age contra você no dia'),
    'penhor': dict(nome='o Penhor', campo='convencer', tipo='ativa', ritmo='cena', custo='a promessa empenhada', caminho='fé', teto='normal', origens=('C',), armas=None, ordem=None,
                   g=dict(cumprida=(2, 2, 3, 3, 4, 5), quebrada=(-4, -4, -5, -5, -6, -6)), medido=None, mede='d', cena='a memória',
                   faz='a promessa empenhada pesa na memória: cumprida, ele lembra mais; quebrada, menos'),
    # ---- TRABALHAR (nunca no total: a chance da categoria não muda) ----
    'malho_quente': dict(nome='o Malho Quente', campo='trabalhar', tipo='passiva', ritmo='cena', custo='+1 de cansaço a cada 2 de calor', caminho='forja', teto='forte', origens=('C', 'Li'), armas=None, ordem=None,
                         g=dict(calor=(2, 2, 3, 4, 5, 6)), medido=None, mede='c', cena='a régua de feitio', licao='fechar no dia uma obra de 9 blocos esquentada',
                         faz='cada bloco seguido na mesma obra, no dia, esquenta 1; a obra que fecha quente ganha prumo igual a metade do calor (outro ato no meio, ou a noite, esfria)'),
    'paciencia': dict(nome='a Paciência', campo='trabalhar', tipo='ativa', ritmo='dia', custo='um dia sem pressa', caminho='forja', teto='normal', origens=('C', 'Me'), armas=None, ordem=None,
                      g=dict(prumo=(0, 0, 1, 1, 1, 2), passiva=(False,) * 4 + (True, True)), medido=None, mede='c', cena='a régua de feitio',
                      faz='um dia sem pressa: −1 de cansaço por bloco pesado; do Adepto, prumo nas obras do dia; do Mestre, vale sempre'),
    'tempera_certa': dict(nome='a Têmpera Certa', campo='trabalhar', tipo='ativa', ritmo='dia', custo='uma obra por dia', caminho='forja', teto='forte', origens=('C', 'Me'), armas=None, ordem=None,
                          g=dict(cheios=(1, 1, 1, 1, 2, 3), so_teto=(True, True, True, False, False, False)), medido=None, mede='c', cena='a régua de feitio',
                          faz='uma obra do dia nasce com efeitos de número cheios (I, Ap e Ad só no teto: DESENHO 12.4); vale o maior com a têmpera da ferramenta'),
    'brio': dict(nome='o Brio de Oficina', campo='trabalhar', tipo='passiva', ritmo='mao', custo='—', caminho='forja', teto='forte', origens=('Li', 'C'), armas=None, ordem=None,
                 g=dict(prumo=(1, 1, 2, 2, 2, 3)), medido=None, mede='c', cena='a régua de feitio', licao='uma humilhação pública na forja',
                 faz='com um rival ou um mestre de forja com nome olhando, prumo a mais'),
    'reparo': dict(nome='a Mão de Reparo', campo='trabalhar', tipo='passiva', ritmo='mao', custo='—', caminho='forja', teto='fraco', origens=('C', 'Me'), armas=None, ordem=None,
                   g=dict(bloco=(6, 7, 8, 8, 9, 10)), medido=None, mede='d', cena='o conserto',
                   faz='o conserto devolve mais por bloco (vale o maior entre as fontes)'),
    'ajuste_fino': dict(nome='o Ajuste Fino', campo='trabalhar', tipo='passiva', ritmo='mao', custo='—', caminho='forja', teto='fraco', origens=('C', 'Me'), armas=None, ordem=None,
                        g=dict(blocos=(0, 1, 1, 2, 2, 3), teste=(1, 1, 2, 2, 3, 3)), medido=None, mede='d', cena='o ajuste',
                        faz='o ajuste sob medida pede menos blocos (no mínimo 1) e soma no teste'),
    'ler_peca': dict(nome='o Ler a Peça', campo='trabalhar', tipo='passiva', ritmo='mao', custo='—', caminho='forja', teto='normal', origens=('C',), armas=None, ordem=None,
                     g=dict(le=('a categoria', 'e a durabilidade', 'os efeitos', 'o cheio e o sinete', 'a maldição e o encanto', 'o poder de lenda')), medido=None, mede='d', cena='a janela',
                     faz='lê à vista, sem teste, o que a peça é'),
    'faro_trilha': dict(nome='o Faro de Trilha', campo='trabalhar', tipo='passiva', ritmo='mao', custo='—', caminho='caça', teto='normal', origens=('C',), armas=None, ordem=None,
                        g=dict(mais=(1, 1, 2, 2, 3, 4)), medido=None, mede='c', cena='a caça', faz='soma no rastro da caça'),
    'traco_fiel': dict(nome='o Traço Fiel', campo='trabalhar', tipo='passiva', ritmo='mao', custo='—', caminho='encanto', teto='normal', origens=('C',), armas=None, ordem=None,
                       g=dict(erra=(1, 1, 2, 2, 3, 4)), medido=None, mede='d', cena='a gravação', faz='na gravação, errar por pouco grava inteiro'),
    'medida_certa': dict(nome='a Medida Certa', campo='trabalhar', tipo='passiva', ritmo='mao', custo='—', caminho='alquimia', teto='normal', origens=('C',), armas=None, ordem=None,
                         g=dict(pocoes=(0, 0, 1, 1, 1, 2)), medido=None, mede='d', cena='a leva', faz='a leva de poção rende mais'),
    # ---- COPIAR ----
    'colher_jeito': dict(nome='o Colher o Jeito', campo='copiar', tipo='ativa', ritmo='cena', custo='um dia de treino por tentativa', caminho='arma', teto='forte', origens=('Lv', 'Me', 'C'), armas=None, ordem=None,
                         g=dict(chance=(0.05, 0.10, 0.15, 0.20, 0.25, 0.30)), medido=None, mede='d', cena='a cópia', faz='a cópia de uma técnica vista (+5% por grau na chance)'),
    'olho_luta': dict(nome='o Olho de Luta', campo='copiar', tipo='passiva', ritmo='mao', custo='—', caminho='arma', teto='normal', origens=('E', 'C'), armas=None, ordem=None,
                      g=dict(estalo=(0.01, 0.01, 0.02, 0.02, 0.03, 0.04)), medido=None, mede='d', cena='o estalo', faz='o estalo com chance a mais, e escolhe entre duas técnicas da família'),
    'risco_talho': dict(nome='o Risco do Talho', campo='copiar', tipo='ativa', ritmo='cena', custo='1 dia por categoria da peça', caminho='forja', teto='forte', origens=('C', 'Lv'), armas=None, ordem=None,
                        g=dict(mais=(0, 1, 2, 3, 4, 5)), medido=None, mede='d', cena='a cópia de peça',
                        faz='estuda uma peça Rara ou melhor: 2d20 + mão de forja + o grau contra 28 + 6 por categoria; passou, o efeito de regra dela entra no livro de talhos (três tentativas por peça)'),
    'eco_golpe': dict(nome='o Eco de Golpe', campo='copiar', tipo='passiva', ritmo='mao', custo='—', caminho='arma', teto='normal', origens=('Li', 'C'), armas=None, ordem=None,
                      g=dict(chance=(0.05, 0.06, 0.07, 0.08, 0.10, 0.12)), medido=None, mede='d', cena='a cópia', licao='sobreviver a três técnicas que o derrubaram',
                      faz='a técnica que o feriu nesta luta: rolagem oculta para copiá-la; no máximo 3 copiadas assim'),
    # ---- MOVER ----
    'pe_lebre': dict(nome='o Pé de Lebre', campo='mover', tipo='passiva', ritmo='mao', custo='—', caminho='arma', teto='forte', origens=('Li', 'C'), armas=None, ordem=None,
                     g=dict(casas=(3, 3, 3, 3, 4, 4), todo=(False, True, True, True, True, True), livre=(0, 0, -4, -4, -4, -4), sai=(8, 8, 8, 6, 6, 4)), medido=None, mede='m', cena='a fuga', licao='fugir de uma luta de dureza 4 ou 5 e viver',
                     faz='no recuo, mais casas (I: só o primeiro recuo da luta); do Adepto, o golpe livre de quem fica pega −4; do Perito, sai da luta a 6 casas; no GM, a 4'),
    'picada': dict(nome='a Picada', campo='mover', tipo='passiva', ritmo='mao', custo='—', caminho='caça', teto='normal', origens=('C', 'Li'), armas=None, ordem=None,
                   g=dict(mata=((4, 3), (4, 3), (3, 2), (3, 2), (3, 2), (2, 1))), medido=None, mede='d', cena='o ermo', faz='abre trilha no mato com a ferramenta que fez'),
    'passo_manso': dict(nome='o Passo Manso', campo='mover', tipo='passiva', ritmo='mao', custo='—', caminho='manha', teto='normal', origens=('C',), armas=None, ordem=None,
                        g=dict(mais=(1, 1, 2, 2, 3, 4)), medido=None, mede='c', cena='a manha', faz='soma no andar escondido e no escutar; do Mestre, a emboscada que arma é surpresa na 1ª rodada'),
    'romper_linha': dict(nome='o Romper a Linha', campo='mover', tipo='ativa', ritmo='luta', custo='o golpe livre de quem segura', caminho='arma', teto='normal', origens=('E', 'Li'), armas=None, ordem=None,
                         g=dict(usos=(1, 1, 1, 2, 2, 2)), medido=None, mede='d', cena='o corredor', faz='atravessa a casa de um inimigo seguro só por um dos seus, levando o golpe livre dele'),
    'marcha_longa': dict(nome='a Marcha Longa', campo='mover', tipo='passiva', ritmo='mao', custo='—', caminho='coleta', teto='fraco', origens=('Li', 'Lv'), armas=None, ordem=None,
                         g=dict(cansaco=(1,) * 6), medido=None, mede='d', cena='a estrada', faz='a estrada pesa menos: −1 de cansaço por dia de estrada'),
    # ---- LANÇAR ----
    'corrente': dict(nome='a Corrente', campo='lançar', tipo='passiva', ritmo='cena', custo='golpear, andar ou ser atordoado zera', caminho='magia', teto='forte', origens=('C', 'Me', 'Lv'), armas=None, ordem=None,
                     g=dict(pilha=(1, 3, 3, 4, 5, 6)), medido=None, mede='d', cena='mago contra mago',      # (fase 5b) o grau 0 de 2 para 1: com o escudo do robô no duelo (R4), media +8,6 (teto 5)
                     faz='cada feitiço seguido dá +1 na Conjuração (no teto de +8) e +5% de dano de feitiço'),
    'mao_rito': dict(nome='a Mão no Rito', campo='lançar', tipo='passiva', ritmo='mao', custo='—', caminho='magia', teto='normal', origens=('C', 'Me'), armas=None, ordem=None,
                     g=dict(devolve=(True, True, False, False, True, True), cedo=(0, 0, 1, 1, 1, 1)), medido=None, mede='d', cena='mago contra mago',
                     faz='I·Ap: o feitiço longo que se perde devolve metade da Mana; Ad·P: o longo sai uma rodada mais cedo, uma vez por luta; M·GM: as duas coisas (o "sempre" do contrato media +25: DESENHO 12.4)'),
    'mana_curta': dict(nome='a Mana Curta', campo='lançar', tipo='passiva', ritmo='luta', custo='—', caminho='magia', teto='normal', origens=('C', 'Lv'), armas=None, ordem=None,
                       g=dict(menos=(1, 1, 1, 1, 2, 2)), medido=None, mede='d', cena='mago contra mago', faz='o primeiro feitiço de cada luta custa menos Mana'),
}

# ---------- AS ARTES (a etapa 310, a parte 8; as respostas 6c e 8b do jogador): A MAGIA DO GUERREIRO ----------
# Cada Arte é UMA LINHA desta tabela, lida por um executor só (habilidade.arte_faz). Uma PEQUENA (degrau II da árvore, paga fôlego) e uma GRANDE (degrau IV, paga Mana) em cada ramo
# das quatro árvores de arma. A arma na mão é o foco: a Arte só sai com a arma da família dela.
#   arvore, ramo (0 a 2, na ordem do tabelas_arvore) · porte · alvo: um · colados · volta (todos a `alc` casas) · linha (do lado do alvo, até `alc` casas) · casa (a casa dita, amigo e
#   inimigo) · si (em si, até o próximo turno) · alc: None (o da arma), '+N' (o da arma e mais N) ou as casas · folego (além do que a arma cobra) ou mana (não volta na luta)
#   acoes: 0 (sem ação) · 1 · 2 (o turno) · 'resto' (o que sobra do turno; e quem a faz espera, com a Defesa de quem se resguarda)
#   contra (só na grande): defesa (inteira) · area (sem escudo nem arma) · firmeza
#   g, por grau (I·Ap·Ad·P·M·GM): acerto · dano (× o golpe da arma; acima de 1 entra na TÉCNICA, até +40%) · dado (a grande: a conta do feitiço, com a arma no lugar do foco) ·
#   golpes · alvos (o máximo) · queima e sangra ((a fração do dano, as rodadas)) · pernas e cabeca (a carga) · puxa, afasta, recua, anda (casas) · defesa · derruba · tonteia (ações
#   perdidas) · turno (tira o turno inteiro, com os freios) · prende (turnos) · segura (quem entra e leva o golpe fica fora)
ARTE_GRANDE_RESERVA = 0     # a Mana que o robô guarda ao soltar a Arte grande
ARTE_ROBO_FOLEGO = 2        # o fôlego que o robô guarda ao soltar a Arte pequena
_G6 = lambda x: (x,) * 6
ARTES = {
    # ---- o FIO ----
    'corte_brasa': dict(nome='o Corte de Brasa', arvore='fio', ramo=0, porte='pequena', alvo='um', alc=None, folego=1, acoes=1, cena='o duelo de espada',
                        g=dict(acerto=(4, 4, 5, 5, 5, 5), dano=_G6(1.1), queima=((.30, 3), (.32, 3), (.35, 3), (.40, 3), (.45, 3), (.50, 3))),
                        faz='o golpe que fere deixa um filete de fogo: queima por 3 rodadas (ata-se como um corte; a água o apaga)'),
    'lamina_vento': dict(nome='a Lâmina de Vento', arvore='fio', ramo=0, porte='grande', alvo='um', alc=3, mana=4, acoes=2, contra='defesa', voa=True, cena='o duelo de espada',
                         g=dict(acerto=(0, 0, 0, 0, 0, 1), dado=('1d8', '1d10', '1d12', '2d6', '2d8', '2d10')),
                         faz='o corte que voa: fere um inimigo a até 3 casas, e só o amuleto (ou parte da armadura) guarda dele'),
    'passo_fantasma': dict(nome='o Passo Fantasma', arvore='fio', ramo=1, porte='pequena', alvo='um', alc=None, folego=1, acoes=1, cena='o duelo de espada',
                           g=dict(acerto=(4, 4, 5, 5, 5, 5), dano=(1.25, 1.28, 1.30, 1.33, 1.36, 1.40), recua=(3, 3, 3, 3, 3, 4)),
                           faz='golpeia e recua sem dar abertura: ninguém o golpeia no recuo, e quem o quer tem de andar'),
    'danca_laminas': dict(nome='a Dança das Lâminas', arvore='fio', ramo=1, porte='grande', alvo='um', alc=None, mana=4, acoes=2, contra='defesa', cena='o duelo de espada',
                          g=dict(acerto=(0, 0, 0, 0, 1, 1), dado=('1d4', '1d6', '1d6', '1d8', '1d8', '1d8'), golpes=(2, 2, 2, 2, 2, 3)),
                          faz='dois golpes de luz no turno (três no Grão-Mestre); se o primeiro derruba, o outro vai no próximo ao alcance'),
    'arco_aco': dict(nome='o Arco de Aço', arvore='fio', ramo=2, porte='pequena', alvo='colados', alc=1, folego=1, acoes=1, cena='um contra quatro mais fracos',
                     g=dict(acerto=(0, 0, 1, 1, 1, 1), dano=(.65, .70, .70, .70, .75, .80), alvos=(3, 3, 3, 4, 4, 5)),
                     faz='um golpe só em todos os inimigos colados'),
    'ciclone': dict(nome='o Ciclone', arvore='fio', ramo=2, porte='grande', alvo='colados', alc=1, mana=5, acoes=2, contra='area', cena='um contra quatro mais fracos',
                    g=dict(acerto=_G6(0), dado=('1d4', '1d6', '1d6', '1d6', '1d8', '1d10'), alvos=(3, 3, 3, 4, 4, 6), sangra=((.10, 3), (.10, 3), (.12, 3), (.15, 3), (.20, 3), (.25, 3))),
                    faz='gira e corta todos os colados (o escudo não apara), e cada um que ferir sangra por 3 rodadas'),
    # ---- a HASTE ----
    'estocada_longa': dict(nome='a Estocada Longa', arvore='haste', ramo=0, porte='pequena', alvo='um', alc='+1', folego=1, acoes=1, cena='a lança contra a espada',
                           g=dict(acerto=(5, 5, 6, 6, 7, 8), dano=(1.33, 1.36, 1.38, 1.40, 1.40, 1.40)),
                           faz='a haste vai uma casa além do alcance dela neste golpe'),
    'lanca_luz': dict(nome='a Lança de Luz', arvore='haste', ramo=0, porte='grande', alvo='linha', alc=4, mana=4, acoes=2, contra='defesa', voa=True, cena='o duelo de lança',
                      g=dict(acerto=(1, 1, 1, 1, 1, 2), dado=('1d10', '1d12', '1d12', '2d6', '2d8', '2d10'), alvos=_G6(4)),
                      faz='perfura em linha: todos os inimigos do lado do alvo, até 4 casas (quem está na frente não cobre quem está atrás)'),
    'gancho': dict(nome='o Gancho', arvore='haste', ramo=1, porte='pequena', alvo='um', alc=None, folego=1, acoes=1, cena='o duelo de lança',
                   g=dict(acerto=_G6(5), dano=(1.15, 1.15, 1.20, 1.20, 1.20, 1.25), pernas=(9, 10, 10, 11, 12, 14), puxa=_G6(1)),
                   faz='puxa e derruba: quem está longe vem para junto, e o golpe que fere põe carga de pernas (a barra cheia o põe no chão)'),
    'varrer_terra': dict(nome='o Varrer da Terra', arvore='haste', ramo=1, porte='grande', alvo='volta', alc=2, mana=4, acoes=2, contra='firmeza', cena='um contra quatro mais fracos',
                         g=dict(dado=_G6('1d4'), acerto=(-2, -1, 0, 1, 2, 4), alvos=_G6(8), derruba=_G6(True)),
                         faz='varre o chão: todo inimigo a até 2 casas que a Firmeza não segura leva a pancada e vai ao chão'),
    'guarda_ponta': dict(nome='a Guarda de Ponta', arvore='haste', ramo=2, porte='pequena', alvo='si', alc=None, folego=1, acoes='resto', cena='um contra quatro que vêm de longe',
                         g=dict(acerto=(1, 1, 2, 2, 3, 4), dano=(1.0, 1.0, 1.0, 1.1, 1.2, 1.3), ponta=_G6(True)),
                         faz='até o próximo turno, cada inimigo que entrar no alcance leva o golpe (sem gastar a reação, seja qual for a arma dele)'),
    'muro_pontas': dict(nome='o Muro de Pontas', arvore='haste', ramo=2, porte='grande', alvo='si', alc=None, mana=3, acoes='resto', contra='defesa', cena='um contra quatro que vêm de longe',
                        g=dict(acerto=(0, 0, 1, 1, 2, 3), dado=('1d6', '1d6', '1d8', '1d8', '1d10', '1d12'), ponta=_G6(True), segura=_G6(True)),
                        faz='até o próximo turno, cada inimigo que entrar no alcance leva a ponta de luz e, se ela o pega, fica do lado de fora'),
    # ---- o PESO ----
    'giro_malho': dict(nome='o Giro do Malho', arvore='peso', ramo=0, porte='pequena', alvo='colados', alc=1, folego=1, acoes=1, cena='um contra quatro mais fracos',
                       g=dict(acerto=(0, 0, 1, 1, 1, 1), dano=(.65, .67, .68, .71, .72, .78), alvos=(3, 3, 3, 3, 4, 5), afasta=_G6(1)),
                       faz='o malho gira e abre a roda: bate em todos os colados, e quem ele fere recua 1 casa'),
    'martelo_volta': dict(nome='o Martelo que Volta', arvore='peso', ramo=0, porte='grande', alvo='um', alc=5, mana=4, acoes=2, contra='defesa', voa=True, cena='o duelo de martelo',
                          g=dict(acerto=(0, 0, 0, 0, 0, 1), dado=('1d8', '1d10', '1d10', '1d12', '2d8', '2d10'), cabeca=(3, 3, 4, 4, 5, 6)),
                          faz='arremessa a arma a até 5 casas, e ela volta à mão: fere e enche a carga de cabeça'),
    'empurrao': dict(nome='o Empurrão', arvore='peso', ramo=1, porte='pequena', alvo='um', alc=None, folego=1, acoes=1, cena='o duelo de martelo',
                     g=dict(acerto=_G6(6), dano=(1.25, 1.27, 1.30, 1.32, 1.35, 1.40), afasta=_G6(2)),
                     faz='o golpe que fere joga o alvo 2 casas para trás (não quem é maior, nem quem está firme)'),
    'trovao_malho': dict(nome='o Trovão do Malho', arvore='peso', ramo=1, porte='grande', alvo='colados', alc=1, mana=4, acoes=2, contra='firmeza', cena='um contra quatro mais fracos',
                         g=dict(dado=_G6('1d4'), acerto=(-1, 0, 1, 2, 2, 3), alvos=_G6(6), tonteia=(1, 1, 1, 1, 1, 1), turno=(False, False, False, False, True, True)),
                         faz='o malho no chão troveja: cada colado que a Firmeza não segura leva a pancada e perde 1 ação (do Mestre em diante, o turno inteiro)'),
    'pele_ferro': dict(nome='a Pele de Ferro', arvore='peso', ramo=2, porte='pequena', alvo='si', alc=None, folego=1, acoes=0, cena='um contra quatro mais fracos',
                       g=dict(defesa=(2, 3, 4, 5, 6, 7)),
                       faz='a Defesa sobe até o próximo turno (sem gastar ação; no teto de +8 com a Guarda)'),
    'golpe_terra': dict(nome='o Golpe da Terra', arvore='peso', ramo=2, porte='grande', alvo='linha', alc=2, mana=4, acoes=2, contra='firmeza', cena='um contra quatro mais fracos',
                        g=dict(acerto=(-1, 0, 1, 2, 3, 4), dado=('1d4', '1d4', '1d4', '1d4', '1d6', '1d6'), alvos=_G6(6), derruba=_G6(True)),
                        faz='a onda corre 2 casas para um lado: quem a Firmeza não segura leva a pancada e vai ao chão'),
    # ---- o TIRO ----
    'tiro_firme': dict(nome='o Tiro Firme', arvore='tiro', ramo=0, porte='pequena', alvo='um', alc=None, folego=1, acoes=1, cena='o duelo de arco',
                       g=dict(acerto=(6, 7, 8, 8, 8, 8), dano=(1.10, 1.10, 1.20, 1.22, 1.25, 1.30), planta=_G6(True)),
                       faz='o acerto sobe; gasta o movimento (só quem ainda não andou no turno; e, depois do tiro, não anda mais nele)'),
    'tiro_certo': dict(nome='o Tiro que Não Erra', arvore='tiro', ramo=0, porte='grande', alvo='um', alc=None, mana=4, acoes=2, contra='firmeza', voa=True, cena='o duelo de arco',
                       g=dict(acerto=(1, 2, 3, 4, 5, 6), dado=('2d6', '2d6', '2d6', '2d8', '2d8', '2d10')),
                       faz='vai contra a Firmeza, não contra a Defesa: nem o escudo, nem a cobertura, nem quem está no caminho o param'),
    'tiro_andando': dict(nome='o Tiro Andando', arvore='tiro', ramo=1, porte='pequena', alvo='um', alc=None, folego=1, acoes=1, cena='o arco contra a espada que chega',
                         g=dict(acerto=(-3, -2, -2, -1, 0, 2), dano=(.85, .85, .9, .95, 1.0, 1.1), anda=_G6(2)),
                         faz='recua e atira na mesma ação, sem o golpe livre de quem estava colado e sem a pena de quem atira fugindo'),
    'chuva_setas': dict(nome='a Chuva de Setas', arvore='tiro', ramo=1, porte='grande', alvo='casa', alc=None, mana=4, acoes=2, contra='area', voa=True, cena='o arqueiro no grupo',
                        g=dict(acerto=(0, 0, 0, 0, 0, 2), dado=('1d4', '1d4', '1d6', '1d6', '1d8', '1d8'), alvos=(3, 3, 3, 4, 4, 4)),
                        faz='as setas caem numa casa e ferem quem estiver nela, amigo ou inimigo (o escudo não apara)'),
    'flecha_brasa': dict(nome='a Flecha de Brasa', arvore='tiro', ramo=2, porte='pequena', alvo='um', alc=None, folego=1, acoes=1, cena='o duelo de arco',
                         g=dict(acerto=_G6(2), dano=_G6(1.1), queima=((.10, 4), (.12, 4), (.15, 4), (.20, 4), (.24, 4), (.28, 4))),
                         faz='a flecha acesa: o tiro que fere queima por 4 rodadas'),
    'flecha_prende': dict(nome='a Flecha que Prende', arvore='tiro', ramo=2, porte='grande', alvo='um', alc=6, mana=3, acoes=2, contra='firmeza', voa=True, cena='o arco contra a espada que chega',
                          g=dict(acerto=(-6, -3, 0, 2, 4, 6), prende=_G6(2)),      # (a junção) presa por 1 turno ela não valia nada nos dois primeiros graus (−1,0 e −0,9): prende 2 sempre, e quem começa erra mais
                          faz='a raiz de luz: quem a Firmeza não segura fica PRESO e não anda, como no feitiço de prender'),
}
# a medida de cada Arte na cena dela (os pontos de vitória a mais, I·Ap·Ad·P·M·GM; o guerreiro de nível 50, mão de Mestre, tudo Raro; 1.500 lutas por casa, ±1,3 no duelo e ±1,8 nas outras cenas): para a conta
# rápida e para a mesa (`habilidade.py ver`); a prova é a HB14
# (a equipe, novas) as nove pequenas que subiram (o Corte de Brasa, o Passo Fantasma, o Arco, a Estocada, o Gancho, o Giro, o Empurrão, o Tiro Firme, a Flecha de Brasa) foram medidas de novo: 1.500 lutas por
# casa do Iniciante ao Perito, 600 no Mestre e no Grão-Mestre (o Arco e o Giro, 1.500 em todas)
ARTE_MEDIDO = dict(
    corte_brasa=(7.7, 9.6, 10.1, 13.0, 14.7, 15.8), lamina_vento=(4.8, 8.2, 12.5, 12.8, 18.3, 23.9), passo_fantasma=(5.7, 7.4, 8.2, 8.3, 7.7, 13.5),
    danca_laminas=(4.7, 6.9, 9.9, 15.5, 17.6, 25.4), arco_aco=(2.9, 7.1, 11.4, 12.7, 13.6, 17.5), ciclone=(10.3, 16.7, 16.9, 20.0, 25.8, 27.5),
    estocada_longa=(5.0, 8.0, 6.9, 4.8, 10.7, 11.2), lanca_luz=(5.1, 10.0, 8.5, 9.6, 15.2, 19.9), gancho=(7.0, 7.7, 10.5, 8.3, 6.2, 12.7), varrer_terra=(21.7, 17.9, 21.5, 23.0, 25.3, 22.1),
    guarda_ponta=(8.3, 12.5, 8.5, 9.4, 14.7, 13.3), muro_pontas=(15.9, 14.5, 17.9, 17.1, 18.5, 16.5), giro_malho=(7.6, 10.4, 11.7, 12.3, 13.0, 19.1),
    martelo_volta=(4.1, 5.8, 7.9, 11.1, 15.5, 23.2), empurrao=(4.5, 8.0, 6.8, 9.7, 5.5, 11.2), trovao_malho=(16.5, 16.8, 17.7, 20.8, 23.9, 23.7), pele_ferro=(1.7, 7.6, 9.8, 8.9, 13.0, 15.5),
    golpe_terra=(17.3, 20.3, 16.2, 21.3, 24.7, 27.1), tiro_firme=(2.2, 5.9, 6.8, 8.8, 7.5, 11.3), tiro_certo=(3.0, 2.7, 3.9, 15.2, 14.3, 19.9),
    tiro_andando=(11.3, 13.9, 14.0, 11.5, 15.4, 22.3), chuva_setas=(5.2, 8.9, 19.8, 15.0, 25.7, 28.1), flecha_brasa=(6.3, 7.7, 5.9, 8.1, 13.0, 12.3),
    flecha_prende=(4.3, 11.0, 15.3, 21.5, 21.9, 24.6))
ARTE_ARMAS = dict(fio=FIO, haste=HASTE, peso=PESO, tiro=TIRO)


def arte_custo_diz(h): return TN.custo_diz(h) if h.get('mao_livre') or h.get('pv') else (f"{h['folego']} de fôlego" + (' (além do da arma)' if h['alvo'] != 'si' else '') if h['porte'] == 'pequena' else f"{h['mana']} de Mana (não volta na luta)") + {0: ', sem ação', 1: ', 1 ação', 2: ', 2 ações', 'resto': ', o resto do turno'}[h['acoes']]


for _k, _h in ARTES.items():    # a Arte é uma habilidade do catálogo como as outras (o grau, as marcas, a vaga, o mestre, a cópia), com `arte=True`
    HABILIDADES[_k] = dict(nome=_h['nome'], campo='batalhar', tipo='arte', ritmo='mao', custo=arte_custo_diz(_h), caminho=_h['arvore'], teto='normal' if _h['porte'] == 'pequena' else 'forte',
                           origens=('Me', 'Li', 'Lv', 'Lg') if _h['porte'] == 'pequena' else ('Me', 'Lv', 'Lg'), armas=ARTE_ARMAS[_h['arvore']], ordem=_h['nome'].split(' ', 1)[1].lower(),
                           g=_h['g'], medido=ARTE_MEDIDO.get(_k), mede='m', cena=_h['cena'], arte=True, porte=_h['porte'], faz=_h['faz'])
# ---------- (a equipe, novas) AS 19 TÉCNICAS NOVAS E OS GESTOS DA ARMA: as linhas moram no tabelas_novas.py, e aqui entram no catálogo e no executor das Artes. O GESTO (`gesto=True`) é de quem tem a arma na
# mão: não se aprende, não ocupa vaga, não conta entre as que se sorteiam nem entre as que se copiam; quem percorre ARTES para dar, sortear ou contar o pula ----------
import tabelas_novas as TN
ARTES_DE_ANTES = tuple(k for k, h in ARTES.items() if h.get('arvore') in ('fio', 'haste', 'peso', 'tiro'))                              # as das quatro árvores de arma: é destas que a maré sorteia a do rival
ARTES.update(TN.ARTES_NOVAS); ARTES.update(TN.GESTOS)
for _k, _h in list(TN.ARTES_NOVAS.items()) + list(TN.GESTOS.items()):
    ARTE_ARMAS.setdefault(_h.get('arvore'), ())            # sem arma própria: vale com qualquer uma na mão (armas=None na linha dela)
    HABILIDADES[_k] = dict(nome=_h['nome'], campo='batalhar', tipo='arte', ritmo='mao', custo=TN.custo_diz(_h), caminho=TN.CAMINHO.get(_k) or _h.get('arvore') or 'arma', teto='normal',
                           origens=() if _h.get('gesto') else ('E', 'Me', 'Li') if _k in TN.MAOS_NUAS else ('Me', 'Li', 'Lv', 'Lg'), armas=_h['armas'] if 'armas' in _h else ARTE_ARMAS[_h['arvore']] or None,
                           ordem=_h['nome'].split(' ', 1)[1].lower(), g=_h['g'], medido=TN.MEDIDO.get(_k), mede='m', cena=_h['cena'], arte=True, porte=_h['porte'], faz=_h['faz'], **({'gesto': True} if _h.get('gesto') else {}))

APELIDOS = {'roda': 'roda', 'roda do malho': 'roda', 'sanha': 'sanha', 'trunfo': 'trunfos', 'trunfos': 'trunfos', 'tranco': 'tranco', 'corte': 'corte_fundo', 'corte fundo': 'corte_fundo',
            'rasteira': 'rasteira', 'riposta': 'riposta', 'quebra': 'golpe_quebra', 'golpe de quebra': 'golpe_quebra', 'bigorna': 'bigorna', 'guarda de bigorna': 'bigorna', 'brado': 'brado',
            'teima': 'teima', 'varrida': 'varrida', 'manter': 'manter', 'mira': 'mira_firme', 'mira firme': 'mira_firme', 'voto': 'golpe_voto', 'golpe de voto': 'golpe_voto', 'rito': 'rito_veia',
            'rito de veia': 'rito_veia', 'estanca': 'estanca', 'esquenta': 'esquenta', 'trato': 'trato', 'ferro': 'ferro_brasa', 'ferro em brasa': 'ferro_brasa', 'sopro': 'sopro_volta',
            'vigilia': 'vigilia', 'vigília': 'vigilia', 'benzimento': 'benzimento', 'fio': 'fio_conversa', 'fio da conversa': 'fio_conversa', 'lingua': 'lingua', 'língua': 'lingua',
            'língua de feira': 'lingua', 'malho': 'malho_quente', 'malho quente': 'malho_quente', 'paciência': 'paciencia', 'têmpera': 'tempera_certa', 'tempera': 'tempera_certa',
            'corrente': 'corrente', 'mana curta': 'mana_curta', 'mão no rito': 'mao_rito', 'pé de lebre': 'pe_lebre', 'lebre': 'pe_lebre'}
for _k, _h in ARTES.items():                               # o nome inteiro sem acento e sem o artigo ("lamina de vento", "corte de brasa"), e a palavra curta que só uma Arte tem
    APELIDOS.setdefault(''.join(c for c in __import__('unicodedata').normalize('NFD', _h['nome'].split(' ', 1)[1].lower()) if __import__('unicodedata').category(c) != 'Mn'), _k)
APELIDOS.update({'passo fantasma': 'passo_fantasma', 'estocada': 'estocada_longa', 'muro': 'muro_pontas', 'giro': 'giro_malho', 'trovão': 'trovao_malho', 'trovao': 'trovao_malho', 'pele': 'pele_ferro',
                 'chuva': 'chuva_setas', 'arco': 'arco_aco', 'lança de luz': 'lanca_luz', 'dança': 'danca_laminas', 'danca': 'danca_laminas'})
CAMPOS = ('batalhar', 'curar', 'convencer', 'trabalhar', 'copiar', 'mover', 'lançar')
ACESAS = tuple(k for k, h in HABILIDADES.items() if h['tipo'] == 'acesa')          # a Roda, a Sanha, o Rito de Veia: uma acesa por vez
DECLARADAS = tuple(k for k, h in HABILIDADES.items() if h['tipo'] == 'declarada')  # o Tranco, o Corte Fundo, a Rasteira: o primeiro golpe do turno
LUTA = tuple(k for k, h in HABILIDADES.items() if h['campo'] == 'batalhar') + ('estanca', 'ferro_brasa', 'sopro_volta', 'vigilia', 'pe_lebre', 'romper_linha', 'corrente', 'mao_rito', 'mana_curta', 'eco_golpe')
DE_LUTA = tuple(k for k, h in HABILIDADES.items() if h['ritmo'] in ('luta', 'dia'))   # a de luta ou de dia que venceu a cena dá +1 na marca
FALA = ('fio_conversa', 'lingua', 'palavra_firme', 'voz_praca', 'avaliador', 'ameaca_surda', 'penhor')
TRABALHO = ('malho_quente', 'paciencia', 'tempera_certa', 'brio', 'reparo', 'ajuste_fino')


def medida(v):
    """(o conferente do catálogo) a medida dos seis graus como a tela a diz. Nenhuma técnica piora de um grau ao outro, e a medida (1.500 lutas por grau, mais ou menos 1,5) caía por acaso: o Gancho dizia
    +10,5 no Adepto e +6,2 no Mestre, e lia-se que piorava. Os vizinhos que descem viram a média deles (com 1.000 lutas de mesma semente, o Gancho deu +8,7 nos três)"""
    g = []
    for x in v:
        g.append([x, 1])
        while len(g) > 1 and g[-2][0] > g[-1][0]: (a, n), (b, m) = g[-2:]; g[-2:] = [[(a * n + b * m) / (n + m), n + m]]
    return [x for x, n in g for _ in range(n)]


def medida_diz(h):
    """a linha da medida no `habilidade.py ver`, ou nada (a que não se mede em luta)"""
    return [f"  a medida ({h['cena']}; a vitória a mais, em pontos, mais ou menos 1,5): " + ' · '.join(f"{CURTO[i]} {x:+.1f}".replace('.', ',').replace('-', '−') for i, x in enumerate(medida(h['medido'])))] if h.get('medido') else []


def _liso(s): U = __import__('unicodedata'); return ''.join(c for c in U.normalize('NFD', s.lower()) if U.category(c) != 'Mn')
def chave(k):
    """a chave do catálogo pelo nome ou apelido (sem acento, com espaço), ou None"""
    if not isinstance(k, str): return None
    k0 = k.strip().lower()
    if k0 in HABILIDADES: return k0
    r = APELIDOS.get(k0) or next((x for x, h in HABILIDADES.items() if h['nome'].lower().split(' ', 1)[-1] == k0 or h['nome'].lower() == k0), None)
    if r: return r
    k1 = _liso(k0); return next((x for x, h in HABILIDADES.items() if k1 in (_liso(h['nome']), _liso(h['nome'].split(' ', 1)[-1]))), None)      # (o conferente do catálogo) o nome inteiro sem acento, com o artigo ou sem ele ("a tempera certa", "mao que estanca"): era "desconhecida"


def num(k, campo, g):
    """o número de um campo da habilidade no grau g (0 a 5)"""
    return HABILIDADES[k]['g'][campo][max(0, min(GM, g))]


def letras_origem(k): return tuple(ORIGEM_CURTA[x] for x in HABILIDADES[k]['origens'])
def apelao(k): return HABILIDADES[k]['teto'] == 'apelão'


# ---------- O TESTE DE FALA (6.6) ----------
FALA_DEGRAUS = dict(pequeno=22, medio=28, grande=34, absurdo=40)      # a CD de cada degrau (+ metade da Vontade de quem ouve, tabelas.passivo); 22 + 6 por degrau; com o peso novo, +3 (tabelas.cd)
FALA_ORDEM = ('pequeno', 'medio', 'grande', 'absurdo')
FALA_DIZ = dict(pequeno='pequeno', medio='médio', grande='grande', absurdo='absurdo')
FALA_EXEMPLO = dict(pequeno='o que não custa a ele: uma informação comum, 1 passo de preço, um dia a mais de prazo, deixar passar',
                    medio='o que custa algo: 2 passos de preço, um adiantamento, emprestar uma ferramenta, ir junto por metade da diária',
                    grande='o que custa caro: 3 passos de preço, arriscar a pele, vender o que não queria, a paga da missão +50%',
                    absurdo='o que vai contra ele: dar de graça o que vale muito, trair o senhor, abrir a porta')
FALA_JEITOS = dict(manso=-4, firme=0, duro=4)        # o jeito, dito antes: manso CD −4 (nunca ofende); firme; duro CD +4 (na ameaça, Força no lugar da Vontade)
FALA_BEM = 6                # passou por 6 ou mais: ganha, e leva mais um passo
FALA_OFENDE = 10            # falhou por 10 ou mais: não ganha, e ofende (no manso, é só "não"; no duro, falhar ofende sempre)
FALA_PALAVRA_FIRME = 5      # a Palavra Firme do Mestre: o duro que falha por menos de 5 não ofende (é só "não", com o −1 do duro)
FALA_SURDO = -6             # com a opinião −6 ou menos, ele não ouve pedido nenhum
FALA_HAB_TETO = TE.FIXO_TETO                  # as habilidades de fala somam até +8 (P3)
FALA_MEMORIA = dict(manso=1, nao_grande=-1, duro=-1, ofende=-3)        # o que ele lembra (uma linha por conversa): +1 do manso (uma vez por semana por pessoa); −1; −1 do duro; −3 da ofensa
FALA_MANSO_SEMANA = 7
FALA_CAMINHO = dict(negocio='comércio', oficio=None, sermao='fé', mentira='manha')   # a mão do caminho: comércio no negócio; a do ofício quando se fala dele; fé no sermão; manha na mentira
PASSO_PRECO = 0.05          # um passo é 5 pontos no que a loja paga ou cobra; uma vez por loja por dia
REGATEIO_SEGURA = 2         # o preço do regateio que passa por pouco (0 a 5): dos pontos ganhos, o mercador segura estes (1 passo rende 3 pontos, e não 5)
TETO_BENS = 0.80            # nunca acima dos tetos de hoje: 80% pelos bens, 60% pelas peças (na compra, nunca abaixo da base)
TETO_PECAS = 0.60
PASSOS_COMPRA = 2           # na compra, o regateio tira até a margem da loja (os 10% de cima: dois passos); a peça da prateleira (do Perito da Língua de Feira), o mesmo
PRECO_RECUSA = dict(pequeno=-1, medio=-2, grande=-2, absurdo=-3)       # o preço de recusar a fala da gente que passou (a opinião dele)
CAIXA_PRAZO = 2             # o pedido da caixa negociado: mais prazo (pequeno) dá tantos dias
CAIXA_PAGA = dict(medio=0.25, grande=0.50)    # mais paga: médio +25%, grande +50%
MISSAO_PAGA = 0.50          # a paga da missão +50% (grande)


# ---------- O CATÁLOGO QUE SE SENTE (a equipe, catálogo): os números das quatorze que ninguém lia, os dos degraus mudos, o Romper a Linha e as frases ----------
import tabelas_catalogo as TC; TC.entra(globals())      # (a equipe, catálogo) por cima, sem mexer em linha velha: tabelas_catalogo.py
