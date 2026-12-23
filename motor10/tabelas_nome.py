"""tabelas_nome.py — MOTOR 10, O NOME NA LÂMINA (a equipe, nome): os números e os textos da frente (a regra mora no nome_lamina.py).
Três coisas: a peça que sai da mão do personagem ganha dono, faz feito e leva o nome dele; o boato de glória e a alcunha que vale na luta ou no ofício (UMA por vez); o orgulho da obra
(a primeira peça de cada categoria muda quem a fez).
A régua da casa: 5 pontos é fraco, 10 é normal, 20 é forte, 40 é apelão. Nada daqui passa de +5 na luta, e tudo tem a fraqueza escrita ao lado."""

# ==================== A COMPRA ====================
COMPRA_CHANCE = 1 / 3           # por semana, em cada povoado com peça dele na prateleira
COMPRA_SEMANA = 2               # por semana, no mundo inteiro: a prateleira que esvazia deixa ele vender mais, e este é o teto disso
ALCANCE = 2                     # quem compra mora ali, ou a até tantas estradas
QUEM_LUTA = ('guarda', 'capitão', 'caçador', 'senhor', 'nobre', 'mestre de guilda', 'ladino')      # além de todo aventureiro (o `rival` do motor)
GANHO = 0.05                    # a peça tem de subir a chance dele em pelo menos isto (na fera em que mais muda), senão ele não a quer (a pesada na mão fraca piora)
SENHOR_PAGA = ('guarda', 'capitão')      # quem não tem dinheiro para arma: paga o senhor do lugar
SENHOR_DIAS = 28                # uma vez por mês
SENHOR_GUARDA = 100             # o senhor não desce disto na bolsa
FERAS = (('lobo', 1), ('urso', 1), ('lobo', 3), ('urso', 3))      # a escada em que a mesa mede a mudança: vale a que mais mudou
FERA_DIZ = {('lobo', 1): 'um lobo', ('urso', 1): 'um urso', ('lobo', 3): 'três lobos', ('urso', 3): 'três ursos'}
# a chance em palavras: (até, o que se diz)
FRACAO = ((0.015, 'quase nunca'), (0.035, '1 em 40'), (0.07, '1 em 20'), (0.13, '1 em 10'), (0.18, '1 em 6'), (0.225, '1 em 5'), (0.29, '1 em 4'), (0.365, '1 em 3'), (0.44, '2 em 5'),
          (0.49, 'quase metade'), (0.55, 'metade das vezes'), (0.635, '3 em 5'), (0.71, '2 em 3'), (0.775, '3 em 4'), (0.85, '4 em 5'), (0.95, '9 em 10'), (1.01, 'quase sempre'))

# ==================== O USO, O FEITO, A NOTÍCIA ====================
FERA_CADA = 28                  # a FERA SOZINHA: de quantos em quantos dias o dono que vive da caça enfrenta uma, sozinho
FERA_NIVEL = 10                 # fera é bicho deste nível para cima (o lobo, o urso, o javali), de carne: nem povo, nem morto, nem chefe
FERA_MORRE = 0.10               # perdeu: um em dez morre (e a peça fica onde ele caiu); os outros voltam feridos
FERA_DANO = (0.3, 0.7)          # ... e perdem esta parte do PV
FEITO_FAMA = 1                  # a cada feito com notícia, o ferreiro vivo ganha isto de fama
FEITO_XP = 5                    # ... e isto de experiência
FEITO_DIAS = 7                  # ... no máximo uma vez a cada tantos dias
FEITO_RECENTE = 28              # por quantos dias a mesa ainda conta o feito
COMPRA_RECENTE = 14             # ... e a compra
PATRULHA_CADA = 28              # a ronda que limpa a estrada entra na história da peça no máximo uma vez a cada tantos dias
GUARDA_FEITOS = 5               # os feitos que o livro guarda por peça (os mais novos); a conta total fica
MESA_LINHAS = 3                 # as linhas do bloco SUAS PEÇAS NO MUNDO

# ==================== A CARTA ====================
CARTA_CADA = 28                 # uma carta a cada tantos dias, no máximo
CARTA_DE_NOVO = 168             # a mesma pessoa só escreve de novo depois de tantos dias: a vez é dos outros que ouviram
CARTA_PAGA = 0.9                # do valor de tabela (a loja paga de 0,4 a 0,6)
CARTA_PRAZO = 42                # os dias para entregar
CARTA_LONGE = 4                 # quem escreve mora a até tantas estradas de onde ele está
CARTA_FALHA = -2                # aceitou e não entregou: o que quem pediu lembra
CARTA_CAT = 3                   # até o Épico

# ==================== O NÚCLEO QUE BATE À PORTA ====================
NUCLEO_LONGE = 6                # o aventureiro com um núcleo procura o melhor ferreiro a até tantas estradas
NUCLEO_PRAZO = 63               # os dias para entregar a peça
NUCLEO_FALHA = -3               # não entregou, e devolveu o núcleo inteiro
NUCLEO_FURTO = (-5, -10)        # não entregou, e o núcleo não está mais com ele: o que o dono lembra, e a fama que cai (e a alcunha ruim de quem fica com o que é dos outros)

# ==================== A MÃO RUIM, O LADRÃO ====================
MAO_RUIM = 1 / 6                # uma compra em seis não é compra: a peça some da prateleira e aparece com o bando de uma estrada dali
CRIME_CHANCE = 1 / 4            # por semana, com a peça na mão do bando
CRIME_CADA = 28                 # no máximo um crime falado a cada tantos dias
CRIME_LEMBRAM = 3               # quantos do lugar lembram
CRIME_PESO = -2
BUSCA_DIAS = 28                 # ele ajudou a achar: por tantos dias, a ronda daquele lugar sabe o que procura
BUSCA_RONDA = 3                 # ... e soma isto na conta da ronda
NEGA_CRE = 0.5                  # ele negou: a chance de o guarda acreditar (com o sinete dele na peça, nunca)
NEGA_PESO = -2                  # ... e o que o guarda lembra se não acredita
LADRAO_PECAS = 3                # quem leva tantas peças dele, todas com feito, chama ladrão
LADRAO_CHANCE = 1 / 8           # por semana

# ==================== O PRESENTE DE UMA PEÇA ====================
DAR = ((5, 1), (20, 2), (300, 3), (2000, 4), (10 ** 9, 5))      # (o valor da peça até, o peso do fato bom na memória de quem recebe); um presente por semana conta, como na prata

# ==================== O TÍTULO QUE VALE ====================
TITULO_TROCA = 7                # troca-se uma vez a cada tantos dias, num povoado
TITULO_RECONHECE = -2           # em se esconder e em fugir, onde o nome já chegou
TITULO_TECNICA = 1              # a alcunha de obra: na parte Técnica das obras do ofício dela
TITULO_DANO = 0.07              # a Mata-X: no dano contra o que X é (na luta de meio a meio, 4.000 lutas de cada lado com o mesmo dado: de +3 a +4 contra um bicho só, perto de +2 contra dois ou três, quase nada contra quatro)
TITULO_ARMADILHA = 2            # a da masmorra: para achar armadilha
TITULO_CORAGEM = 2              # a do torneio, a de quem matou gente de nome, a do sangue: na coragem
# onde ela soma, pelo ofício da obra que deu o nome (o encanto e a alquimia têm um dado só: soma no teste deles); a do feito primeiro, na forja e no couro
TITULO_OFICIO = {'forja': 'na Técnica das obras da forja', 'couro': 'na Técnica das obras do couro', 'encanto': 'no teste do encanto (a gravação, o amuleto, o foco, a pedra)', 'alquimia': 'no teste das levas da alquimia',
                 None: 'na Técnica das obras da forja e do couro'}
# o que cada alcunha boa faz, pelo tipo dela (tabelas_dons.ALCUNHAS); 'mata' vira 'coragem' quando o X é o nome de uma pessoa
TITULOS = {'obra': 'tecnica', 'masmorra': 'armadilha', 'frente': 'mata', 'chefe': 'mata', 'dragao': 'mata', 'torneio': 'coragem', 'fio': 'coragem'}
# a alcunha do feito primeiro, pela chave do feito (tabelas_dons.FEITOS)
TITULO_FEITO = {'mao_que_fez': 'tecnica', 'nome_praca': 'tecnica', 'laco_nucleo': 'tecnica', 'fogo_guardado': 'tecnica', 'voltou_fundo': 'armadilha', 'pe_estrada': 'armadilha',
                'ferro_nao_matou': 'coragem', 'voz_dobra': 'coragem', 'maos_puxam': 'coragem', 'punho_malho': 'coragem', 'lambido_fogo': 'coragem'}
# o X da Mata-X que não é o nome de uma espécie: o chefe e o dragão -> (as chaves do corpo que contam: a espécie, o povo ou 'dragão'), e como se diz
TITULO_X = {'Serpe': (('dragão',), 'dragões'), 'Guardião': (('cavaleiro-da-cova', 'esqueleto'), 'os mortos da cripta'), 'Xamã': (('goblin',), 'goblins'), 'Senhor-da-Guerra': (('orc',), 'orcs'),
            'Necromante': (('esqueleto', 'cavaleiro-da-cova', 'corpo-seco', 'carniçal'), 'mortos que andam'), 'Bruxa': (('corpo-seco', 'trasgo', 'fogo-fátuo'), 'as crias do brejo'),
            'Vampiro': (('vampiro', 'carniçal'), 'vampiros e carniçais')}

# ==================== O BOATO DE GLÓRIA ====================
BOATO_CADA = 28                 # um por mês
BOATO_PRIMEIRO = 7              # o primeiro, depois que a regra entra (ou que ele nasce)
BOATO_DE_NOVO = 112             # o mesmo boato só se conta de novo depois de tantos dias
BOATO_MESA = 7                  # por quantos dias ele fica na mesa (depois, só no `dons.py ver`)
BOATO_CORRE = 1 / 3             # às vezes um rival também ouviu, e corre
BOATO_CORRE_DIAS = (21, 35)     # ... e tem tantos dias para tentar
BOATO_CONSEGUE = 1 / 4          # ... e consegue uma vez em quatro (o feito é um só: fechou, fechou)
# cada feito primeiro que ainda está aberto no mundo, dito por alguém: a pista com a fonte. Nunca o nome do dom, nunca a alcunha, nunca a lista
BOATOS = {
    'mao_que_fez': ('Um ferreiro velho, de passagem', 'nunca viu quem forjasse a arma e fosse sozinho, com ela na mão, buscar um bicho dos grandes. Quem fizesse, a mão nunca mais esquecia o cabo.'),
    'ferro_nao_matou': ('Um guarda sem dois dedos', 'viu muito homem morrer para aço melhor que o seu. Nunca viu um que apanhasse de aço duas vezes melhor e saísse andando. Desse, ele diz, a morte desistia.'),
    'voz_dobra': ('Uma mulher que vende pão na feira', 'conta que o pai dela viu um bando inteiro largar as armas sem um morto. Era história de velho, ninguém acredita. Quem fizesse isso hoje, a voz corria na frente dele.'),
    'maos_puxam': ('A parteira daqui', 'segurou um homem do lado de cá uma vez, e ficou três dias na cama. Quem segurasse três no mesmo dia, ela diz, tinha mão de outra coisa.'),
    'pe_estrada': ('Um carreteiro de barba branca', 'conhece quase todas as estradas do mapa, e jura que ninguém vivo andou todas. Quem andasse, a estrada passava a conhecer.'),
    'punho_malho': ('Um bêbado da porta da taverna', 'apostou a casa que ninguém derruba, só com as mãos, quem empunha aço Raro. Perdeu a casa por outra coisa. A aposta continua de pé.'),
    'nome_praca': ('Um mercador que fecha cedo', 'diz que loja nenhuma pagou mil de prata por peça feita por gente desta terra. No dia em que pagar, ele diz, todo balcão do reino aprende o nome.'),
    'laco_nucleo': ('Um caçador manco', 'diz que ferreiro compra núcleo e caçador vende núcleo, e que nunca foi a mesma pessoa. Quem matasse o bicho e pusesse o coração dele no próprio ferro, ele queria ver.'),
    'fogo_guardado': ('O aprendiz de uma forja da capital', 'jura que o mestre dele passou a vida atrás de uma peça com quatro coisas dentro, e morreu com três. Quem tirasse uma dessas da bigorna, a brasa dele não apagava mais.'),
    'voltou_fundo': ('Um carreteiro', 'jura que ninguém no reino voltou sozinho do fundo de uma cova. Entrar, entram. Quem voltasse seria lembrado.'),
    'lambido_fogo': ('Uma velha da serra', 'tem uma telha derretida pendurada na porta. Diz que quem tirasse sangue de um dragão e vivesse para contar não precisava mais ter medo de fogão.'),
}
BOATO_RIVAL = 'Quem conta diz mais: {nome} também ouviu, e já fala em ir atrás.'
BOATO_FECHOU = 'O boato deixou de ser boato: {nome} fez primeiro.'

# ==================== O ORGULHO DA OBRA ====================
ORGULHO = {2: 1, 3: 2, 4: 4, 5: 8, 6: 12}      # a PRIMEIRA peça da vida em cada categoria: tantos pontos no atributo da parte que saiu melhor no dado
ORGULHO_PRIMA = 1               # cada obra-prima (dois dados abrindo em 20)
ORGULHO_PRIMAS = 5              # ... até tantas na vida
ORGULHO_TETO = 20               # na vida, contando os que foram embora com a peça vendida
