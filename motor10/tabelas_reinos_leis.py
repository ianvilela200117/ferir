"""tabelas_reinos_leis.py — MOTOR 10, A ETAPA DA VARIEDADE, OS REINOS (área 12, a parte das LEIS): as 37 leis e as seis da vez, o tom, o cordão, a letra de obra, as quatro moedas, Grundar e as Marés.
O desenho: projeto/etapa_variedade/areas/12_reinos.md, seções 6 a 9. A regra em texto: projeto/etapa_variedade/regras/12_reinos_leis.md. A conta: reinos_leis.py. Aqui não há segredo: "?" é "?" na tela.

AS CINCO PERGUNTAS (o DESENHO, §0):
  1. O que o jogador faz de diferente? Escolhe o feitiço que mostra no portão, a quem dever, em que moeda guardar o que ganhou, que peça levar à praça do Toque e onde passar o inverno.
  2. Quando é ruim? Cura mostrada vira dever; o credor que o protege o chama na pior hora; o claro apaga, a furada derrete, o prego volta todo junto; a letra cai na mão de quem não devia.
  3. Quem mais quer? O selador, que fica com a fama da obra dele; os bancos, que compram papel; o rival, que também leva peça ao Toque; o ferreiro sem prata, que também escreve letra.
  4. Combina e briga: com as essências vazio, silêncio, passagem e fogo (que ali são crime), com o núcleo, com a chuva, com a oficina que tem fogo, com a mão de quem forja e com quem o odeia.
  5. Que história conta? A do ferreiro que assinou um papel a leste, e o papel voltou na mão do homem errado."""

# ---------- as leis. crime: o ato, e quem percebe · pena e saida: o que a tela diz · f: o que o programa cobra · aviso=False: não tem o primeiro erro barato
# f: veto=(o que, dias ou None: até limpar) · grau=1..3 · multa=prata · furadas=n · toma='peca' (com iid) ou 'carga' · tom=dias (um grau a menos) · no='triplo' · nos=1 (vencem hoje) · expoe=1 (perde as furadas)
# espera: a área que traz o ato (magia 7, gente 10, estrada 13, tramas 15, oficina 16). Enquanto ela não chega, a lei não está nas telas nem se vende (`leis`, `leis paga`, a Mesa dos Doze); o Mestre ainda a aplica, se a cena a mostrar. A área que trouxer o gatilho tira o `espera` daqui
GRAU_DIZ = {1: 'três dias detido; ou, solto, 30 de prata a cada chegada', 2: '14 dias detido; ou, solto, o cartaz na ponte', 3: '28 dias detido, e expulso por um ano; ou caçado com prêmio'}      # os dias são os de tabelas_reinos_vida.DETIDO (a prova confere)
def _l(nome, crime, pena, saida, f=None, aviso=True, espera=None): return dict(nome=nome, crime=crime, pena=pena, saida=saida, f=f or {}, aviso=aviso, espera=espera)


LEI = {
 'r_orvalia': {
  'ordem': _l('a ordem do tom', 'pedir duro, ou com ameaça, a quem tem mais tom, havendo gente na cena', 'mordaça: 3 dias sem pedido de degrau médio ou maior no reino', 'falar por um fiador de tom igual (5 de prata), ou subir o tom', dict(veto=('pedido', 3))),
  'corda': _l('o metal que cala a magia', 'levar peça, matéria ou núcleo de vazio, ou apagar a magia dos outros diante de alguém', 'preso, e a corda em 7 dias; quem foge é caçado com prêmio', 'entregar e dizer de quem veio; um regente que responda por ele; ou fugir', dict(grau=3), aviso=False),
  'guia': _l('a guia do silêncio', 'peça de silêncio sem guia, vista no portão; ou calar alguém numa luta, com testemunha', 'sem guia, a peça fica no portão até a saída; com testemunha, a Mana vale metade por 28 dias', 'a guia (30 de prata, 90 dias); ou provar que se defendia: com tom de fala, a palavra basta', dict(veto=('mana', 28))),
  'selo': _l('o selo da obra', 'vender peça sem o selo de alguém de tom de fala', '20 em 100 por venda: perde a peça e paga o preço dela', 'pagar um selador, selar ele mesmo, ou a porta de trás de Barra Branca', dict(toma='peca', multa='preço')),
  'oferta': _l('a oferta do núcleo', 'ter núcleo solto e não o declarar no portão', 'o núcleo fica com a Torre, sem paga', 'declarar: a Torre paga 1,2 vez a tabela; ou a guia de passagem (40 de prata, 30 dias)', dict(toma='peca')),
  'dizimo': _l('o dízimo', 'cruzar o portão de uma cidade, ou ficar 7 dias, sem dar um décimo da Mana (mudo: 6 de prata)', 'não entra; quem já está dentro dorme fora do muro', 'sete curas dadas isentam por 90 dias', dict(veto=('muro', 7))),
  'mao_aberta': _l('a mão aberta', 'mostrou cura no portão, e negou a segunda em 28 dias, ou cobrou', 'o tom desce um por 28 dias, e a multa é o dobro do cobrado', 'não mostrar a cura no portão', dict(tom=28)),
  'sem_registro': _l('o ofício sem registro', 'fazer com testemunha o que nenhum registro de lá permite (folha rasgada, raspa, propria conta, conta alheia)', 'riscam-lhe o nome: o ato é recusado no reino, e insistir dá três dias detido', 'uma audiência com quem manda', dict(veto=('ramo', None), grau_se='ramo'), espera=10),
 },
 'r_quitania': {
  'calote': _l('o dia é o dia', 'passar 28 dias do prazo de um nó', 'soma-se um quinto de custas e executa-se o penhor, e o que faltar fica no cordão; sem penhor, trabalha para o credor até pagar; por um ano mesa nenhuma lhe empresta', 'pagar metade adia 28 dias, uma vez; ou passar o nó a quem aceite', dict(no='penhor')),
  'mao_leve': _l('a mão leve deve', 'furto (não há cela nem cepo)', 'o triplo vira nó a favor da vítima, com 28 dias', 'pagar: ninguém fala mais nisso', dict(no='triplo')),
  'sangue': _l('quem mata, herda', 'matar pessoa com cordão, com testemunha ou corpo achado', 'os nós do morto, e mais 40 de prata por filho', 'render, derrubar sem matar, ou só matar quem cortou o cordão', dict(no='sangue')),
  'nome': _l('o nome em penhor', 'com o nome empenhado, vender obra sem o selo da casa', 'por 90 dias a casa põe o nome dele em obra dos outros, e a dele vale um quinto a menos no reino', 'pagar o nó; ou assinar com outro sinal', dict(veto=('marca', 90))),
  'salto': _l('a caução do salto', 'usar peça, foco ou feitiço de passagem dentro de cidade sem caução', 'todos os nós dele no reino vencem hoje', 'a caução no portão: 100 de prata por nível da essência, devolvida na saída', dict(nos=1)),
  'selo_falso': _l('a letra é sagrada', 'falsificar letra, ou apagar selo com vazio', 'a mão penhorada: 28 dias sem abrir obra no reino; toda letra dele vence', 'o vazio entra lacrado: 10 de prata', dict(veto=('obra', 28), letras=1), espera=7),
  'herda': _l('o nó passa ao filho', 'não é crime: na morte, o herdeiro recebe os nós e as letras', None, None),
  'sem_porta': _l('quem não tem porta', 'fazer com testemunha o que só faz quem não tem telhado', 'riscam-lhe o nome: o ato é recusado no reino, e insistir dá três dias detido', 'uma audiência, ou uma casa no nome dele', dict(veto=('ramo', None), grau_se='ramo'), espera=10),
 },
 'r_grundar': {
  'nucleo': _l('o núcleo não entra', 'entrar com núcleo, solto ou em peça, ou forjar com ele', 'escondido e achado: retido um ano, e três dias detido; forjado: o nome raspado, e 14 dias detido', 'mostrar: caixa de chumbo, devolvido na saída. O porquê da lei: ?', dict(toma='ano', grau=1)),
  'sem_nome': _l('peça sem autor', 'vender peça que ninguém assina, ou de sinal raspado', 'fica no monte de sucata do Batente', 'a Escória, que compra pela metade', dict(toma='peca')),
  'mentida': _l('a peça mentida', 'vender gasta por inteira, e ser pego', 'paga o dobro, e um ano sem Toque', 'dizer: 20% a menos no preço', dict(multa='dobro', veto=('toque', 364))),
  'prego_falso': _l('a mão falsa', 'não honrar o próprio prego', 'prego dele não vale mais', 'pagar em dobro', dict(falso=1)),
  'porta': _l('a Porta fechada', 'abrir ou furar a Porta em dia fechado', GRAU_DIZ[3], 'esperar a portinhola', dict(grau=3)),
  'terceiro_sino': _l('o Terceiro Sino', 'descer além do Terceiro Sino (o que há abaixo: ?)', '14 dias na bomba d\'água', 'licença de dois da Bancada', dict(grau=2), espera=13),
  'mao_vendida': _l('a mão vendida', 'ensinar a gente de fora uma liga da casa', 'o nome raspado, e um mestre vem buscar o aprendiz', 'trazer o aprendiz para jurar', dict(veto=('nome', None)), espera=10),
 },
 'r_mares': {
  'perguntar': _l('perguntar', 'perguntar de onde veio coisa ou gente (olhar com os próprios olhos pode)', 'paga 2 furadas de aguardente, e a conversa acaba', 'olhar; ou esperar a maré do nome', dict(furadas=2)),
  'fogo_no_cais': _l('fogo no cais', 'chama, feitiço de fogo ou arma de fogo à vista', '14 dias de remo, ou 30 furadas', 'o pano molhado: `reinos.py pano`', dict(furadas=30, grau=2)),
  'calar_sino': _l('calar o sino', 'abafar um sino, ou trazer ao cais coisa de silêncio', '28 dias detido, ou caçado com prêmio em todos os portos; não se paga. O porquê de tanto: ?', 'deixar na Barra da Maré Seca', dict(grau=3), aviso=False),
  'mao_molhada': _l('a mão molhada', 'quebrar trato fechado de mão (a encomenda de gente dali que venceu)', 'uma maré atado à estaca: ferida leve, e perde as furadas que tem', 'pagar antes do sino a quem esperou, em três dias: 10 furadas, ou 100 de prata (`reinos.py trato paga`)', dict(ferida=1, expoe=1)),
  'rei': _l('nenhum rei', 'chegar com o anel de senhor à mostra, usar título ou brasão, ou cobrar imposto', '10 furadas e uma gargalhada; repetindo, 14 dias detido', 'guardar o anel: `reinos.py anel guarda`', dict(furadas=10, grau_se='rei')),
  'naufrago': _l('o náufrago', 'negar água, corda ou fogo a quem veio do mar', 'nenhum barco o leva por um ano', 'voltar atrás na mesma cena; ou a maré do perdão', dict(veto=('barco', 364)), espera=15),
  'divida_de_fora': _l('dívida de fora', 'cobrar no porto dívida feita fora', 'o cobrador é que vai ao remo, 14 dias', 'cobrar do lado de cá da Barra', dict(grau=2), espera=15),
 },
 'r_hoje': {
  'bolsa': _l('a bolsa alheia', 'a mão na bolsa de alguém', 'multa de três vezes, ou 3 dias de cepo', 'não ser pego (`manha.py`)', dict(fora=1)),
  'veneno': _l('a lâmina envenenada', 'lutar com veneno na lâmina dentro de povoado, e ser visto (1 em 4)', 'a lâmina quebrada, e 30 de prata', 'limpar antes de entrar', dict(quebra=1, multa=30)),
  'rendido': _l('o rendido', 'matar quem se rendeu, em povoado, com testemunha viva; ou ter um preso em casa mais de 14 dias', '14 dias detido, e a família cobra', 'o preço de sangue: 28 diárias da mão do morto, e 40 por filho, à família; a pena baixa uma', dict(grau=2)),
  'rol': _l('o rol das peças grandes', 'peça Épica ou melhor que não se mostrou ao selo da capital em 28 dias', 'tomada em penhor até pagar 5% do valor', 'mostrar: `reinos.py rol ITEM`, na capital', dict(rol=1)),
  'dois_lados': _l('os dois lados', 'armar os dois lados de uma guerra, e alguém comparar as marcas', 'os contratos dos dois caem, e 14 dias detido', 'dizer a verdade aos dois antes', dict(grau=2)),
  'selo_falso': _l('o selo falso', 'falsificar selo de casa, de oficina ou de reino', 'ferro na mão: 14 dias sem forjar', 'desfazer o selo na praça antes de alguém o acusar', dict(veto=('obra', 14)), espera=16),
  'teto': _l('o teto', 'esconder procurado', 'a pena dele, uma abaixo', 'levá-lo à ponte', dict(grau=1)),
 },
}
LEI_ESSENCIA = {'r_orvalia': {'vazio': 'proibido', 'silêncio': 'taxado', 'elo': 'sagrado'}, 'r_quitania': {'passagem': 'taxado', 'vazio': 'taxado', 'tempo': 'sagrado'}, 'r_grundar': {'som': 'taxado'}, 'r_mares': {'silêncio': 'proibido', 'fogo': 'taxado'}}
DO_VAZIO = {('r_orvalia', 'vazio'): 'corda', ('r_mares', 'silêncio'): 'calar_sino'}      # o proibido que tem crime próprio; sem ele, perde o lote e leva grau 1
GUIA = dict(parte=.10, piso=5, dias=90, silencio=(30, 90), nucleo=(40, 30), caucao=100, lacre=10, conta=5)      # conta: o que o guia da terra cobra para dizer todas as leis
SAGRADO = 1.2                                               # a coroa compra do forasteiro, uma vez por estação
OFERTA = 1.2                                                # o que a Torre paga pelo núcleo declarado, em vezes a tabela
PODE_LA = {'r_grundar': 'xingar a obra do rei; quebrar a peça ruim na frente de quem a fez; usar metal que cala magia', 'r_mares': 'veneno na lâmina, núcleo, carga sem dono, mudar de nome', 'r_quitania': 'não há cela, cepo nem forca', 'r_orvalia': 'entrar em casa alheia para curar'}
DE_GRACA = {'r_orvalia': ('dizimo', 'selo', 'mao_aberta', 'ordem'), 'r_quitania': ('calote', 'sangue', 'nome'), 'r_grundar': ('nucleo', 'porta', 'prego_falso'), 'r_mares': ('calar_sino', 'fogo_no_cais', 'perguntar')}      # o que a chegada conta, se nada do que ele leva toca lei nenhuma
TRATO = dict(dias=3, furadas=10, prata=100)                     # a mão molhada: os dias até o sino, e o que paga antes dele
MARCA_VALE = .8                                             # a obra dele em Quitânia, enquanto a casa põe o nome dele em obra dos outros
TETO = .25                                                  # por semana, com o procurado que ele esconde ainda ali: a guarda bate
VEZ_NOME = dict(sorte=.5, furadas=5)                        # a maré do nome: a chance de o procurado ser reconhecido ao descer, e o que o porto cobra dele
AUDIENCIA_NAO = ('corda', 'calar_sino')
# o regente que responde por ele diante da corda. tom: o de quem responde · direito: o tom de quem é ouvido sem dado · base, bonus (por ponto do Carisma), por_tom, piso, teto: a chance da fala, em 100 · volta: em quantos dias cobra · cat ou prata: o favor · prazo e entrega: dias · magoa: o que fica de quem foi negado
REGENTE = dict(tom=3, direito=2, base=30, bonus=5, por_tom=10, piso=10, teto=80, volta=(28, 60), cat=1, prata=150, prazo=14, entrega=28, magoa=-4)

# ---------- a lei da vez (Marés): (nome, o que o sino diz, o que faz, a pena)
VEZ = {
 'ferro': ('a maré do ferro', 'ferro que entra não sai', 'metal e arma se vendem 30% mais caro; na saída, o metal além do que ele trouxe fica no porto', '30 furadas'),
 'sal': ('a maré do sal', 'o sal fica em casa', 'furada não sai: na partida, troca-se por prata a 7', 'perde todas'),
 'nome': ('a maré do nome', 'hoje cada um diz quem é', 'perguntar de onde veio coisa ou gente não é crime. Quem outro reino procura e desce num cais é reconhecido, 1 vez em 2: paga 5 furadas ao porto, e quem caça prêmio sabe onde ele está. Peça de dono sumido também se reconhece mais cedo. Nome falso é crime', '14 dias de remo'),
 'luto': ('a maré do prato vazio', 'hoje se espera por quem não voltou', 'loja fechada do entardecer em diante; ninguém embarca; comida a 0,7; fala mansa +3', '5 furadas'),
 'perdao': ('a maré do perdão', 'quem rema sai limpo', 'sete dias de remo apagam qualquer pena dos portos, menos calar o sino', None),
 'espada': ('a maré da espada', 'conta se acerta em pé', 'dívida entre dois presentes pode ir a duelo (`duelo.py`, até render), também a de fora; quem recusa paga metade', None),
}
VEZ_NUM = dict(metal=1.30, comida=.70, sal=7, manso=3, remo=7)

# ---------- Orvália: o tom, o selo, a cura
TOM = {0: 'mudo', 1: 'sopro', 2: 'fala', 3: 'canto', 4: 'regente'}
TOM_DO_GRAU = {0: 1, 1: 2, 2: 2}                            # grau do feitiço mostrado → tom; de 3 para cima, canto. Regente, só com cadeira na Mesa
TOM_DIZ = {0: 'mudo: fita cinza no braço; não fala primeiro com ninguém, e o dízimo é em prata', 1: 'sopro: ouvem, de pé', 2: 'fala: sela obra e entra na fila da Mesa', 3: 'canto: a Mesa o ouve, e os Ouvidores passam a saber o nome dele'}
TOM_PASSO = 2; TOM_MAX = 6; TOM_REFAZ = 28
SELO = dict(parte=.15, calada=.80, por_fora=1.15, risco=.20)
CURA = dict(pede=.35, isenta=7, dias=90, janela=28, feiticos=('cura', 'cura-em-roda', 'seiva', 'benzedura', 'amparo'))
DIZIMO = dict(parte=.10, mudo=6, cada=7)

# ---------- Quitânia: o cordão e a letra
FAIXA = [(0, 'quite'), (1, 'leve'), (100, 'seguro'), (1000, 'patrimônio')]
PENHOR = {'peca': 'até metade do valor de uma peça sua: continua com você, e não se vende; no calote, levam-na pelo que uma loja pagaria, e o que faltar fica no cordão', 'marca': 'até 300: sua obra sai com o selo da casa; no calote, 90 dias com o seu nome na obra dos outros, e isso só abate um mês de juro', 'braco': 'até 28 diárias da sua mão', 'oficina': 'até 400: no calote, 15 de prata por semana da sua bolsa, até pagar',
          'palavra': 'até 600, sem garantia: no calote, UMA obra sua que valha a dívida, contada pelo que uma loja pagaria; o que faltar fica no cordão'}
PENHOR_ATE = dict(marca=300, braco=28, oficina=400, palavra=600, peca=.5)
NO = dict(prazo=84, juro=.10, cada=28, calote=28, ponte=100, reserva=500, oficina=15, servico=14, recusa=.10, chama={'seguro': .25, 'patrimônio': .5}, maximo=6, custas=.20, leilao=.40, selo=.10, fechada=364, queima=30)      # reserva: o que o cofre nunca empresta. O calote (não pagar nunca rende mais do que pagar): custas: o que a execução soma à dívida · leilao: por quanto se conta a peça levada ou entregue (o que uma loja paga) · selo: o que os 90 dias da marca abatem, em parte do valor · fechada: por quantos dias mesa nenhuma empresta a quem deu calote · queima: no primeiro dia do ano, 1 em quantas de o cordão sorteado na praça ser o dele
SEGURO = {'seguro': .5, 'patrimônio': .75}                  # quantos bandos olham o cordão e deixam passar
QUITE = .30                                                 # o bando prefere quem não deve: em 3 de 10, um homem a mais
CASA = {'casa_mae': 'a Casa-Mãe', 'trigal': 'a casa Trigal', 'mealheiro': 'a casa Mealheiro'}
GENTE_NOS = dict(vezes=(10, 60), filhos=(0, 3), quite=30, cortou=.75, filho=40)
LETRA = dict(paga=.60, nominal=.45, ate_cat=2, abertas=1, teto=3, volta=(40, 160), entrega=42, resgate=1.10, prazo=7, mais=28, ferreiro=.25)
PORTADOR = [('soldado', 35), ('nobre', 20), ('mercador', 20), ('quem_precisa', 10), ('quem_o_odeia', 15)]
PORTADOR_DIZ = {'soldado': 'um soldado, de papel dobrado em quatro', 'nobre': 'alguém de casa, com criado atrás', 'mercador': 'um mercador que comprou o papel mais barato', 'quem_precisa': 'gente de lugar que não vai bem', 'quem_o_odeia': 'um rosto conhecido'}

# ---------- as moedas
MOEDA = {
 'claro': dict(r='r_orvalia', nome='claro', nomes='claros', custa=10, vale=10, volta=6, semana=20, diz='conta de vidro com luz dentro: inteiro por 40 dias, metade até 80, depois só vidro'),
 'papel': dict(r='r_quitania', nome='letra de casa', nomes='letras de casa', custa=10, vale=10, semana=50, diz='papel com três nós de fio: vale o crédito de quem o assinou, e cresce 1% por semana'),
 'prego': dict(r='r_grundar', nome='prego', nomes='pregos', diz='aço com o seu sinete: um bloco do seu trabalho, prometido'),
 'furada': dict(r='r_mares', nome='furada', nomes='furadas', custa=10, vale=9, volta=8, diz='disco de sal prensado: derrete na chuva'),
 'corvo': dict(nome='prata', nomes='de prata', diz='a prata de Belogar'),
}
CLARO = dict(inteiro=40, metade=80)
CREDITO = dict(casa_mae=1.00, trigal=.95, mealheiro=.90); CREDITO_FAIXA = (.40, 1.10); CREDITO_PASSO = .05; CREDITO_FILA = .60
PAPEL = dict(semana=.01, teto=50, fora=.80, cambio={'aliados': 1.0, 'trato': 1.0, 'frio': .90, 'fecho': .75, 'guerra': .60})
DEZ_POR_CENTO = 1.10                                        # o que a loja de Orvália e a de Grundar põem no preço de quem paga em prata

# ---------- Grundar
PREGO = dict(mao=2, metal='metal:0', por_metal=20, rua=5, cobra=.25, ate=5, prazo=30, velho=60, junta=1 / 6, resgate=2, um_em=3, ajudante=2, fala=5, nome=2)      # rua: quantas vezes a mão
TOQUE = dict(base=60, mao=6, cat=8, caderno=5, piso=10, teto=92, onde=('bigorna_velha', 'porta_da_neve'), dia=183, trinca=20, treino=10, vezes=1.25, rei=('hurdum', 8, 4))
PORTA = dict(fecha=274, abre=364, avisa=260, cada=14, diaria=1.25, cidade='porta_da_neve', guarda='hargia')
MESTRA = dict(onde='bigorna_velha', cat=3)                  # a forja mestra pede vez: 1 prego por bloco de obra Épica ou melhor
PEDRA = dict(toques=3, raras=1, vezes=2, cada=364, faltas=2, cat=2)
RASPADO = -5; TOQUE_FALA = 3; MAO_FALSA = -4

# ---------- as Marés
FURADA = dict(sal=3, prensa=4, semana=12, derrete=.10)
ROTAS = [('foz_da_penha', 'barra_grande', 4), ('barra_grande', 'sal_branco', 2), ('barra_grande', 'cordame', 3), ('barra_grande', 'lanterna', 5), ('cordame', 'porto_manco', 2), ('porto_manco', 'lanterna', 4), ('foz_da_penha', 'barra_branca', 6)]
BARCO = dict(blocos=(1, 4), por=2)                # 1 furada a cada 2 blocos; ou 1 bloco pesado por dia de mar
FEIRA = dict(onde=('lanterna', 'foz_da_penha'), blocos=(4, 5), saquinho=4, caixote=40, parte=.60, minha=.20, reconhece=60,
             saco=[('incomum', 45), ('rara', 10), ('areia', 30), ('encrenca', 15)], caixa=[('peca', 25), ('epica', 10), ('rara', 25), ('areia', 25), ('encrenca', 15)], n=dict(incomum=2, rara=1, rara_caixa=2, epica=1))
SENTIDO = ('pesar', 'cheirar', 'bater')
SENTIDO_DIZ = {'pesar': 'na mão', 'cheirar': 'no nariz', 'bater': 'na unha'}
SINO = dict(metal=('metal:1', 4), blocos=9, oficina=2, furadas=20)
REFUGIO = dict(dias=28, furadas=1)

# ---------- o defeito, a resposta, quem mais quer (§9.6): a tela diz os três antes da escolha
CONTRA = {
 'tom': ('canto e cura chamam dever, e os Ouvidores', 'não mostrar', 'rival de tradição, que vende melhor ao sul'), 'selo': ('a fama é de quem selou', 'selar você mesmo', 'o selador, que fica conhecido pela sua obra'),
 'no': ('o credor pede serviço na pior hora', 'pagar, passar adiante, ou o mar', 'as três casas, e quem compra papel perto de você'), 'claro': ('apaga', 'gastar logo', 'o mercador que troca no escuro'), 'papel': ('quebra com a casa', 'sacar antes da fila', 'o mercador que troca no escuro'),
 'prego': ('trinta pregos no enterro', 'não bater; resgatar', 'Quitânia, que os junta'), 'toque': ('racha na praça', 'não levar peça gasta', 'o rival, no mesmo dia 183'), 'porta': ('91 dias longe de tudo', 'sair até o dia 273', 'quem quer mão nova no inverno'),
 'feira': ('pode armar quem você não sabe', 'quem reconhece a mão devolve a história', 'quem vende ali a peça velha'), 'letra': ('vende sem escolher o freguês', 'a letra nominal: paga 45%, e diz antes quem é', 'o ferreiro sem prata, que também escreve'),
}


def confere():
    """a tabela inteira: 37 leis, 36 com pena e saída, e as seis da vez"""
    import tabelas_essencias as TE; P = []; n = sum(len(v) for v in LEI.values())
    if n != 37: P.append(f'{n} leis (são 37)')
    P += [f'{r}/{k} sem pena ou sem saída' for r, d in LEI.items() for k, x in d.items() if k != 'herda' and not (x['pena'] and x['saida'] and x['f'])]
    if len(VEZ) != 6: P.append('a lei da vez são seis')
    P += [f'essência desconhecida: {e}' for d in LEI_ESSENCIA.values() for e in d if e not in TE.E]
    P += [f'lei de graça que não há: {r}/{k}' for r, L in DE_GRACA.items() for k in L if k not in LEI[r]]
    for nome, L in (('PORTADOR', PORTADOR), ('saco', FEIRA['saco']), ('caixa', FEIRA['caixa'])):
        if sum(q for _, q in L) != 100: P.append(f'{nome} não soma 100')
    return P
