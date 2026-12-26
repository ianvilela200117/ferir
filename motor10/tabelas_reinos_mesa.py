"""tabelas_reinos_mesa.py — MOTOR 10, A ETAPA DA VARIEDADE: A MESA DOS CINCO REINOS, A SEMANA, BELOGAR NO MEIO E A GUERRA (área 12, seções 10 a 12; o código: reinos_mesa.py).

As cinco perguntas. O que faz de diferente: o humor entre dois reinos muda preço, fronteira, quem entrega quem, e uma peça na mão certa muda uma guerra. Quando é ruim: a peça tomada volta contra
quem a pediu; armar os dois lados se descobre; quem apaga um motivo é lembrado pelo outro lado. Quem mais quer: as quatro casas, os cinco reinos, Simão e Tomé. Combina e briga: a essência da peça
do capitão, que a oposta do outro lado cala. Que história conta: a do ferreiro que podia parar uma guerra.
Aqui só o que se pode ler na mesa; o que se esconde está em tabelas_segredo.REINOS."""
import tabelas as T

# ---------- os pares ----------
PARES = {      # (h de partida, motivos acesos, o que se conta em voz alta)
 'r_mares|r_orvalia': (1, [], 'os barcos levam sal e voltam com lanterna'), 'r_grundar|r_orvalia': (-2, ['materia'], 'o ferro que cala a magia sai da pedra dos anões, e em Orvália dá corda'), 'r_orvalia|r_quitania': (0, [], 'mago não assina, banqueiro não se ajoelha'),
 'r_mares|r_quitania': (-3, ['letra'], 'os portos deviam, e o cobrador é que foi ao remo'), 'r_grundar|r_quitania': (-1, [], 'a Casa junta prego de anão; o anão conta quantos'), 'r_grundar|r_mares': (1, [], 'âncora por peixe, sem papel'),
 'r_hoje|r_orvalia': (-1, [], 'mandam livro, e pedem criança com dom'), 'r_hoje|r_quitania': (0, [], 'emprestam a quem tem fome'), 'r_grundar|r_hoje': (0, [], 'há anão em toda vila, e ninguém pergunta de onde veio'),
 'r_hoje|r_mares': (-1, [], 'Penha das Rosas lembra a peste; os portos lembram o imposto'),
}
ESTADO = ((3, 'aliados'), (1, 'trato'), (-2, 'frio'), (-99, 'fecho'))      # o estado se LÊ do humor (h, de −5 a 5): o primeiro limiar que h alcança
ESTADO_DIZ = {'aliados': 'são aliados', 'trato': 'têm trato', 'frio': 'andam frios', 'fecho': 'fecharam a porta um ao outro', 'guerra': 'estão em guerra'}
VIZINHO = {('r_grundar', 'r_quitania'), ('r_orvalia', 'r_quitania'), ('r_mares', 'r_orvalia'), ('r_grundar', 'r_mares')}      # os de fora com fronteira comum (Belogar tem com os quatro)
DO = {'r_hoje': 'de Belogar', 'r_orvalia': 'de Orvália', 'r_quitania': 'de Quitânia', 'r_grundar': 'de Grundar', 'r_mares': 'das Sete Marés'}
O = {'r_hoje': 'Belogar', 'r_orvalia': 'Orvália', 'r_quitania': 'Quitânia', 'r_grundar': 'Grundar', 'r_mares': 'as Sete Marés'}
NO = {'r_hoje': 'em Belogar', 'r_orvalia': 'em Orvália', 'r_quitania': 'em Quitânia', 'r_grundar': 'em Grundar', 'r_mares': 'nas Sete Marés'}
H = dict(max=5, deriva=56, motivo=180, mot_max=3)           # a cada 8 semanas sem lance, h anda 1 para o de partida; o motivo que ninguém alimenta apaga em 180 dias; no máximo 3 acesos
FECHO_PRECO = 1.4; GUERRA_METAL = 1.25; GRUNDAR_METAL = 1.5; GUERRA_PERTO = 2      # os fatores de preço (o produto de tudo, reinos.py segura entre 0,6 e 1,8)

# ---------- os motivos: (nome na tela, como nasce, como ele acende, como ele apaga). '' = não se faz à mão
MOTIVOS = {
 'materia': ('matéria proibida', 'matéria proibida de um aparece à venda no outro', 'vender a proibida na ponte, ou perto dela', 'entregar o lote que traz (ou dizer de quem comprou), na ponte ou na vila da borda'),
 'letra':   ('dívida vencida', 'dívida entre reinos, casa ou vila vencida há 28 dias', 'dar calote em Quitânia', 'pagar, ou provar a conta errada ao lado de um escriba (2 blocos, sem prata)'),
 'teto':    ('abrigo de procurado', 'um lado abriga procurado do outro', 'esconder alguém que o outro procura', 'levá-lo à ponte (ele tem de estar com você na vila da borda)'),
 'sangue':  ('sangue de nobre', 'nobre ou capitão morto por arma ou mão do outro', '', 'dizer a quem vendeu a arma, diante do capitão: o comprador vira inimigo'),
 'leito':   ('casamento quebrado', 'casamento recusado, viúva sem dote, herdeiro disputado', 'estragar a festa', 'dar a peça do dote que faltou (Rara ou melhor)'),
 'olho':    ('espião preso', 'espião pego', 'denunciar o errado', 'convencer o capitão a soltá-lo inteiro'),
 'marco':   ('pedra da divisa mudada', 'escaramuça moveu a pedra da divisa', '', 'achar a pedra velha no mato ao lado da ponte (2 blocos) e mostrá-la'),
 'refem':   ('refém não devolvido', 'capitão rendido e não devolvido em 28 dias', '', 'pagar o resgate com UMA peça, e não com prata'),
}

# ---------- os lances ----------
SEMANA = 4                                                  # roda em dia % 7 == isto
ABRE = dict(chance=.45, curso=2, belogar=3, contra=9, peso=3)      # belogar: quanto pesa a mais o par que toca Belogar; com menos de 2 em curso, 45% de abrir; 2d10 + peso (até ±3) contra 9
VOTA = ('casamento', 'entrega', 'fecho', 'perdao')          # as casas votam (e ceder a um ultimato, que tem conta própria)
VOTO_PESO = 2                                               # o conselho que diz sim empurra o lance 2; o que diz não, 2 para o outro lado
# k: dias até cair, sorte (quanto pesa na escolha), pede (quem abre e o que exige, em palavras), sinal, bem (caiu), mal (morreu), longe
LANCES = {
 'caravana':   dict(dias=14, sorte=2, pede='trato ou frio, e a estrada aberta', sinal='mercadores {da} compram cama para vinte', bem='a caravana {da} passou, vendeu e deixou saudade', mal='a caravana {da} voltou do meio do caminho', longe='anda gente de fora com carroça cheia'),
 'casamento':  dict(dias=28, sorte=2, pede='o par sem mágoa, e quem case', sinal='procuram quem faça uma peça de dote, e pagam bem: {alvo} vai casar com gente {da}', bem='{alvo} casou com gente {da}, e as duas casas dançaram até de manhã', mal='o casamento de {alvo} com gente {da} se desfez, e ninguém devolve o vinho', longe='vai haver casamento de duas coroas'),
 'emprestimo': dict(dias=21, sorte=3, pede='Quitânia, e um povoado de Belogar com menos de 10 dias de comida', sinal='carroças de trigo com o selo da Casa param {em_alvo}', bem='assinaram {em_alvo}: há pão para quarenta dias, e um nó no cordão da vila inteira', mal='as carroças de trigo do leste foram embora {de_alvo} cheias', longe='o leste comprou uma vila por pão'),
 'entrega':    dict(dias=14, sorte=2, pede='trato, e procurado dos dois lados', sinal='dois capitães, um {da} e um {db}, leem a mesma lista na mesma mesa', bem='as duas listas viraram uma: quem está na de {oa}, agora está na de {ob}', mal='os dois capitães levantaram da mesa, cada um com a sua lista', longe='estão trocando preso na fronteira'),
 'fecho':      dict(dias=14, sorte=2, pede='o par que já anda frio', sinal='na fronteira {da} com {ob} já pesam a carga duas vezes', bem='a porta {da} fechou para as coisas {db}, e as coisas {da} sumiram das lojas de lá', mal='a balança da fronteira {da} com {ob} voltou para a parede', longe='fecharam uma ponte'),
 'espia':      dict(dias=21, sorte=2, pede='o par sem amizade', sinal='alguém pergunta demais, e paga em dia', bem='', mal='o homem que perguntava demais pagou a conta e sumiu', pego='pegaram um espião {da}, com o bolso cheio de moeda {db}', longe='há espião em toda taverna'),
 'aliciar':    dict(dias=21, sorte=1, pede='Quitânia, Marés ou Grundar, e um ferreiro de nome', sinal='um freguês sem pressa pergunta quanto vale {alvo} por ano', bem='{alvo} fechou a oficina e foi bater ferro para gente {da}', mal='o freguês sem pressa foi embora sem {alvo}', longe='estão comprando ferreiro'),
 'refugiados': dict(dias=14, sorte=3, pede='guerra ou fome', sinal='dorme gente nova no palheiro da fronteira {da}', bem='chegou gente {da} com o que cabia nos braços', mal='o palheiro da fronteira {da} amanheceu vazio', longe='vem gente fugida, com fome'),
 'marcos':     dict(dias=14, sorte=2, pede='o par que mal se fala, e fronteira comum', sinal='a pedra da divisa {da} com {ob} amanheceu dez passos para cá', bem='brigaram pela pedra da divisa, {oa} e {ob}, e ela ficou onde a puseram', mal='puseram de volta a pedra da divisa {da} com {ob}', longe='estão mudando o mundo de lugar, uma pedra por vez'),
 'ultimato':   dict(dias=21, sorte=6, pede='porta fechada e dois motivos acesos', sinal='o arauto {da} lê em voz alta o que o reino dele quer {db}, e o prazo', bem='{oa} e {ob} estão em guerra', mal='o arauto {da} dobrou o papel e foi embora', cede='{ob} cedeu ao que se queria {da}, e pagou para não ter guerra', longe='vai haver guerra'),
 'tregua':     dict(dias=14, sorte=9, pede='guerra parada há 4 semanas, ou armas iguais dos dois lados', sinal='os cozinheiros dos dois lados, {da} e {db}, trocam sal', bem='trégua entre {oa} e {ob}: noventa dias', mal='os cozinheiros voltaram cada um para a sua panela, e a guerra segue', longe='dizem que a guerra acabou'),
 'perdao':     dict(dias=28, sorte=2, pede='o par frio, uma vez por ano', sinal='veio gente {da} pedir de volta um morto antigo que está {em_b}, e trouxe bom vinho', bem='devolveram o morto antigo, e {oa} e {ob} beberam na mesma mesa', mal='o morto antigo continua onde estava, entre {oa} e {ob}', longe='trocaram osso por vinho'),
}
COMIDA_EMPRESTA = 40; COMIDA_POUCA = 10; EMPENHO = dict(dias=84, por_pessoa=1, cada=28)      # o empréstimo: comida para 40 dias; um nó de 1 de prata por pessoa, 84 dias
FECHO_DIAS = 42; LISTA_DIAS = 90; TREGUA_DIAS = 90; PERDAO_CADA = 364; SOUBE_DIAS = 14; CONTRATO = dict(dias=84, prata=200); MULTA = 40      # a multa do casamento desfeito em Quitânia
CARAVANA = dict(comum=(10, 30), rara=(1, 3), remedio=10, paga=.6, caixa=.5, longe=40)      # longe: entre dois de fora, a prata que passa de cofre a cofre
NOME_FUGIDO = ('guarda', 'curandeiro', 'escriba', 'caçador', 'taverneiro')      # o ofício de quem chega com nome entre os refugiados
QUER_FUGIDO = ('que ninguém escreva o nome dele', 'dormir sem ouvir a porta', 'mandar buscar o irmão', 'trabalho de mão, e pouca pergunta')
FALA = dict(degrau='grande', peso=2); DA = {2: 1, 3: 2}     # quanto o lance anda quando ele ganha a fala; e quando dá a peça: Rara 1, Épica ou melhor 2
OLHA = dict(contra=26, blocos=1)                            # perguntar em volta de um lance: o teste de Percepção

MOVES = {   # a vida da semana sem lance. h: muda o par (r, outro); preco: fator em 'borda' (ponte e vila da borda) por `dura` semanas; diz: perto; longe: a mesma notícia, torta, a mais de 4 saltos
 'o_ouvidores': dict(r='r_orvalia', se='h com r_hoje <= 0', h={'r_hoje':-1}, mot='teto', dura=4, pede='uma pessoa viva com truque: esconder, deixar ir, ir junto', diz='dois Ouvidores convidam {alvo} para o Pomar', longe='o sul rouba criança'),
 'o_parada':    dict(r='r_orvalia', se='1 em 6', preco={'claro':1.2}, dura=2, pede='ferramenta para os mudos, ou grade para a guarda', diz='os vidreiros apagaram os fornos', longe='Orvália ficou sem luz'),
 'o_torre':     dict(r='r_orvalia', se='verão', h={'r_mares':1}, preco={'sal':1.2}, dura=2, pede='levar sal, ou segurar o preço', diz='uma Torre pediu sal em dobro', longe='os magos comem sal'),
 'o_corda':     dict(r='r_orvalia', se='há peça de vazio com dono vivo', dura=4, pede='mostrar a oficina, ou recusar e virar suspeito', diz='acharam uma lâmina que cala; Severo Luzarte quer o nome de quem a fez', longe='enforcaram um ferreiro no sul'),
 'q_corrida':   dict(r='r_quitania', se='crédito de alguma casa < 0.75', credito=-.15, dura=2, pede='sacar, comprar papel barato, emprestar', diz='há fila na porta da {casa}', longe='o leste quebrou'),
 'q_cobranca':  dict(r='r_quitania', se='alguém de Belogar deve a leste', dura=2, pede='pagar por ele (favor), comprar o nó, calar', diz='Gualter Mealheiro atravessou a ponte e perguntou por {alvo}', longe='levaram um homem embrulhado em papel'),
 'g_lenha':     dict(r='r_grundar', se='outono ou inverno', preco={'madeira':1.3,'carvão':1.5}, dura=4, pede='vender; ou ouvir a gente do mato', diz='anões compram a lenha toda de Pinhal do Ferro', longe='vão queimar a mata'),
 'g_poco':      dict(r='r_grundar', se='1 em 6', preco={'metal':1.2}, dura=3, pede='perguntar a quem voltou de lá', diz='pararam de cavar no Poço do Eco', longe='acharam ouro'),
 'g_saco':      dict(r='r_grundar', se='h com r_quitania <= -2', h={'r_quitania':-1}, mot='letra', dura=2, pede='resgatar os pregos dele antes', diz='um banqueiro chegou ao Batente com um saco de pregos', longe='compraram o rei'),
 'm_greve':     dict(r='r_mares', se='primeiras 8 semanas; depois 1 em 6', h={'r_orvalia':-1}, preco={'sal':1.8}, dura=3, pede='levar óculos de osso; ou vender o sal de Castro do Sal', diz='as raspadoras de Sal Branco pararam', longe='o mar secou'),
 'm_dois_lados':dict(r='r_mares', se='guerra em qualquer par', preco={'metal':1.4}, dura=3, pede='armar quem não se sabe: encomenda Incomum, em furadas', diz='os portos compram ferro dos dois lados', longe='os portos vão à guerra'),
 'm_remo':      dict(r='r_mares', se='h com r_quitania <= -2', h={'r_quitania':-1}, mot='teto', dura=2, pede='esconder, ou entregar', diz='um cobrador de Quitânia foi ao remo', longe='nos portos ninguém paga nada'),
}
MOVE_CADA = 84                                              # a mesma linha não volta antes de 12 semanas

# ---------- Belogar no meio ----------
# a casa: o que quer, para onde puxa, e o nome como a rua diz
CASAS_PUXAM = {
 'c_orirena': dict(quer='segurar a coroa sem dever a ninguém', puxa={'r_orvalia': 1, 'r_quitania': -2}),
 'c_astolan': dict(quer='a coroa, e pão para a vila dela', puxa={'r_quitania': 2, 'r_orvalia': -1}),
 'c_astasal': dict(quer='que só o sal da terra dela valha', puxa={'r_orvalia': 1, 'r_mares': -2}),
 'c_terigar': dict(quer='que ninguém passe na terra dela armado', puxa={'r_grundar': 2, 'r_quitania': -1}),
}
VOTO = dict(apoio=2, amigo=1, arma=1, afeto=40, sim=1)      # +2 com apoio do reino, +1 se o senhor é amigo e ele falou, +1 se recebeu dele arma em uso. Sim com 1 ou mais; dois a dois, não
CEDE = dict(prata=300, motivo=1)                            # quem cede a um ultimato paga e apaga um motivo
RESGATA = dict(prata=100, cat=2, dias=28)                   # o papel do selo que perdeu: uma peça Rara, ou 100 de prata, em 28 dias
REGENCIA = dict(senhores=3, dias=364)                       # três dos quatro; o mais velho manda um ano

# ---------- a guerra ----------
FRENTE_FORA = {'fronteira': ('ameaça', 'a guerra {dono}', 'ficar com o que está deste lado da pedra',
  ['a feira da borda acaba antes do meio-dia', 'a estrada da ponte fecha', 'pedem dois homens por rua', 'o capitão conta as lanças, e manda pedir mais', 'cercam: quem está dentro come pouco', 'a bandeira muda: o lugar é deles'],
  [[], [('rota', 'fecha')], [('povo', -0.02)], [('armas',), ('estoque', 'metal:0', -0.3)], [('estoque', 'comida', -0.4), ('bando', 2)], [('reina',)]], 'matar', 'dono')}
FORCA = {'r_orvalia': 4, 'r_quitania': 6, 'r_mares': 5}     # Grundar não avança
GUERRA = dict(belogar=1, mundo=2, entrada=90, espera=14, batalha=14, vence=5, vitorias=3, tomada=3, ferido=.35, morto=10, marca=4, sem_marca=10, refem=6, ganha=.2, apaga=1)
PARA = {      # o que para cada reino, como se diz
 'r_orvalia': 'matéria que cala a magia; a Noite Muda; os vidreiros de braço cruzado', 'r_quitania': 'cofre vazio: soldado alugado vai para casa',
 'r_grundar': 'nunca avança: fecha a Porta e chama os seus. Passa com o inverno', 'r_mares': 'quem pagar mais leva o contrato (`guerra cobre N`); e a maré que vira',
}
QUITANIA = dict(passo=200, credito=.60); MARES = dict(cobre=300, casas=150); GRUNDAR = dict(cada=28, minimo=60)
# os pontos da arma na guerra: soma os Comuns do mesmo dia de três em três e os Incomuns de dois em dois; a soma vira 1, 2 ou 3 (o teto)
PONTOS_ARMA = {2: 1, 3: 2, 4: 3, 5: 4}                      # Rara, Épica, Única, Lendária
COMUNS = 3; INCOMUNS = 2; DEGRAU = ((9, 3), (5, 2), (2, 1)); TETO = 3; TETO_ESS = 5
PAGA_METADE = .5; GRACA = 3                                 # do caixa do lado, até metade; de graça, o que o senhor lembra
PEDE = dict(a=(0, 6, 14), b=(2, 1, 28))                      # a encomenda pela caixa: (categoria, quantas, dias): seis Comuns em 14 dias, ou uma Rara para o capitão em 28
MUNDO_FORJA = dict(cada=28, n=3, metal=3)                   # os ferreiros de Belogar: três Comuns a cada 28 dias de guerra
CAMPEAO = dict(nivel=22, recua=2, cat=2)

ESS_GUERRA = {   # essência: (o que faz, o que cobra)
 'fogo':     ('+2, e a batalha acaba num dia', 'queima 20% da comida do lugar: quem vence herda a fome'),  'gelo':     ('a frente para 14 dias: ninguém avança nem recua', 'também não chega comida nem socorro'), 'raio':     ('+3 se chove ou troveja no céu daquele lugar', '-1 em céu limpo, e o dono atrai a primeira flecha (ferida)'),  'terra':    ('+2 na defesa', '-2 no ataque; quem a leva não se retira: 1 em 4 fica preso no cerco'),
 'vento':    ('a batalha vem 7 dias antes de o outro lado estar pronto: +1', 'os seus também chegam sem as últimas armas (as entregues na semana não contam)'),  'peso':     ('destrói a melhor peça Comum a Rara do outro lado', 'cansa a tropa: -1 na semana seguinte'), 'água':     ('abre a estrada fechada por uma semana: comida e gente passam', 'passam nos dois sentidos'),  'sal':      ('nenhum ferido piora, nenhum morto se ergue do campo', 'a terra dá 10% menos comida por 90 dias'),
 'luz':      ('mostra o próximo lance do outro reino, e o motivo escondido', 'mostra também de quem são as armas do seu lado'),  'sombra':   ('vence sem autor: h não cai e nenhum motivo se acende', 'a fama não é de ninguém, e os dois lados culpam um terceiro (h-1 com ele)'), 'som':      ('o outro lado debanda: -2 nele por duas semanas', '20 refugiados na vila vizinha, com fome e com arma'),  'silêncio': ('a notícia da batalha só sai 14 dias depois', 'nem o pedido de socorro sai'),
 'vida':     ('ninguém com nome morre nesta batalha, de lado nenhum', 'os vencidos voltam: a guerra dura mais um passo'),  'podridão': ('-2 no outro lado por três semanas (a febre do arraial)', '1 em 3: a peste nasce também no seu lugar (a frente que já existe)'), 'tempo':    ('a batalha perdida se luta de novo, uma vez', 'quem caiu na primeira cai de novo se for sorteado de novo: todos se lembram das duas'),  'sorte':    ('1d6: 1 e 2, -3; 3 e 4, nada; 5 e 6, +3', 'o soldado passa a adorar a peça, e não luta sem ela (-1 se ela sai)'),
 'passagem': ('a frente anda ou recua um passo a mais', 'um punhado dos seus sai do outro lado da serra, e alguém tem de ir buscar (missão)'),  'espinho':  ('o lugar não cai enquanto ela estiver dentro (para no passo 5)', 'e ninguém sai: a estrada fica fechada até a paz'), 'vazio':    ('mago nenhum luta: -3 no lado que depende de magia (Orvália)', 'os seus curandeiros também calam: ferido grave morre 1 em 5'),  'elo':      ('um reino aliado (h>=3) entra: +2', 'e entra com os motivos dele: um se acende em Belogar'),
 'veneno':   ('-1 no outro por semana, somando até -3', 'acende `sangue`: ninguém perdoa poço envenenado'),  'sangue':   ('+1 por batalha já perdida, até +3', 'enquanto ela luta, trégua não cai'), 'fome':     ('20% da comida do outro vem para o seu celeiro', 'o soldado come o dobro: o que veio acaba em 28 dias'),  'mente':    ('1 em 4: o capitão do outro lado abre o portão sem luta', 'acende `refem`, e os dele o chamam de traidor até o fim'),
}
# o mesmo em código. n: quanto pesa a favor do lado dela na semana · atq: no lugar de n, quando é de quem ataca · se: a condição do n · dura: semanas · para: dias em que ninguém anda · faz, cobra: verbos de reinos_mesa._VERBOS
ESS_CONTA = {
 'fogo': dict(n=2, cobra=(('comida', -.2),)), 'gelo': dict(para=14, cobra=(('estrada', 14),)), 'raio': dict(n=3, se='chuva', senao=-1, cobra=(('fere_se_limpo',),)), 'terra': dict(n=2, atq=-2, cobra=(('preso', .25),)),
 'vento': dict(n=1, cobra=(('novas',),)), 'peso': dict(faz=(('quebra',),), cobra=(('depois', -1),)), 'água': dict(faz=(('abre',),), cobra=(('dois_sentidos',),)), 'sal': dict(faz=(('poupa',),), cobra=(('produz', .9, 90),)),
 'luz': dict(faz=(('mostra',),), cobra=(('compara',),)), 'sombra': dict(faz=(('sem_autor',),), n=1, cobra=(('terceiro',),)), 'som': dict(n=2, dura=2, cobra=(('foge', 20),)), 'silêncio': dict(faz=(('cala', 14),), n=1, cobra=(('sem_socorro',),)),
 'vida': dict(faz=(('poupa_todos',),), cobra=(('volta',),)), 'podridão': dict(n=2, dura=3, cobra=(('peste', 3),)), 'tempo': dict(faz=(('de_novo',),), cobra=(('mesmo',),)), 'sorte': dict(dado=True, cobra=(('adora',),)),
 'passagem': dict(faz=(('mais_um',),), cobra=(('buscar',),)), 'espinho': dict(faz=(('segura',),), cobra=(('estrada', 0),)), 'vazio': dict(n=3, se='orvalia', senao=0, cobra=(('ferido_morre', 5),)), 'elo': dict(n=2, se='aliado', senao=0, cobra=(('motivo_dele',),)),
 'veneno': dict(cresce=(1, 2, 3), cobra=(('mot', 'sangue'),)), 'sangue': dict(n='perdidas', cobra=(('sem_tregua',),)), 'fome': dict(faz=(('leva_comida', .2),), cobra=(('come', 28),)), 'mente': dict(faz=(('portao', .25),), cobra=(('mot', 'refem'),)),
}

MAO = ('arma', 'escudo', 'armadura')                        # o que conta numa guerra
EPICA = T.CATS.index('Épico'); LENDARIA = T.CATS.index('Lendário'); MITICA = T.CATS.index('Mítico'); RARA = T.CATS.index('Raro')
