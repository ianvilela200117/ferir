#!/usr/bin/env python3
"""tabelas_forja_alta.py — MOTOR 10, A ETAPA DA VARIEDADE, ÁREA 4 (parte 1): A OBRA QUE PERGUNTA. Só os dados; a conta é forja_alta.py.

AS CINCO PERGUNTAS (DESENHO §0):
  1. Faz de diferente? A obra alta para no meio e pergunta, com dias já gastos; a matéria de nome abre a porta que só o núcleo abria; o núcleo se assenta de três jeitos; a obra perdida às vezes deixa uma coisa; a peça de nome muda de rumo.
  2. Quando é ruim? Toda saída custa tempo, corpo, prata, matéria ou opinião, ou marca a peça; negar o bicho o enfurece.
  3. Quem mais quer? O freguês à porta, o ferreiro que olha da rua, quem caça o bicho fugido, o ferreiro do mundo que também falha.
  4. Combina e briga? Com trato e casamento (área 1), vontade do núcleo (área 3), teto comum do Processo (áreas 9 e 4), laço e reforço.
  5. Que história conta? "O ferro trincou na terceira semana; ele fechou por cima e calou. Três anos depois a espada voltou com o comprador."
"""

MARCOS = {2: (.5,), 3: (.34, .67), 4: (.34, .67), 5: (.25, .5, .75)}      # sobre o['pede'], para cima, nunca o fim; Comum e Incomum não param
VALOR_NOME = {3: 60, 4: 80, 5: 100}      # a parcela MATÉRIA da obra pela porta da matéria de nome: a mesma soma da porta do bicho (40 + 20/40/60)
PRESSA = -3
VIRAM = -.15                             # o preço da peça que a rua viu nascer
NINGUEM = .15                            # o preço da peça que ninguém viu nascer
DUAS_MAOS = -.10                         # o preço da peça que leva o nome de dois ferreiros
TRINCA = .25                             # a trinca calada: a fração da durabilidade que ela leva quando abre
DEGRAU = 20                              # `ja_e_boa`: a matéria passa à do degrau de baixo
FORA = ('o telhado da oficina caiu',)    # parcelas do Processo que o teto comum não corta

# a: (nome, custo, ganho); b: idem. O custo e o ganho são dicts lidos por forja_alta._paga / _ganha.
#   sem_pressa: a pergunta tem uma saída que não custa nada na bancada e rende mais do que seguir sem olhar: a pressa nunca valeria, e não se oferece (F3b)
#   nega: seguir sem olhar também é dizer não (o ganho da `b`, sem o custo dela, e mais a pressa)
#   custo: jornada (prata a quem ajuda: o que o grau dele ganha por dia, x categoria − 2) · blocos (fração do pede, mínimo 1) · comum (matéria comum da mesma base, n) · carvao_cat (x categoria) · ferida ('braços') · opiniao (-n) · cansaco · parado (blocos com a obra parada) · espera (dias) · alma (n da alma) · pv (fração)
#   ganho: soma (Processo) · dur (fração) · marca (fato na peça) · dorme / alma_dorme (dias) · forro · sinal (fração do preço) · prazo · abre · fecha_ja · escolhe
APUROS = {
    'trinca': dict(p=2, cabe=dict(fam='fundo'), diz='Uma trinca no miolo, do tamanho de uma unha.',
                   a=('abrir e bater de novo', dict(blocos=.08, comum=3), dict(soma=5, dur=.10)), b=('fechar por cima e calar', {}, dict(soma=5, marca='trinca'))),
    'passou_da_cor': dict(p=2, cabe=dict(fam='brasa'), diz='Você piscou, e o ferro passou da cor.',
                          a=('voltar ao carvão', dict(carvao_cat=1, blocos=.01), dict(soma=7)), b=('bater assim mesmo', dict(ferida='braços'), dict(soma=7))),
    'tempo_virou': dict(p=2, sem_pressa=True, cabe=dict(fam='céu'), diz='O tempo virou lá fora, e o metal virou junto.',
                        a=('abrir a porta', dict(noticia=True), dict(soma=4, marca='viram')), b=('trancar tudo e trabalhar no escuro', dict(blocos=.03, cansaco=2), dict(soma=4, marca='ninguem'))),
    'suor': dict(p=2, cabe=dict(fam='brejo'), diz='A peça sua. A bancada cheira a poço.',
                 a=('deixar suar', dict(espera=4), dict(soma=4)), b=('raspar até secar', dict(cansaco=4), dict(soma=4, dorme=30, forro=True))),
    'faltou_ferro': dict(p=2, cabe=dict(fam='véu'), diz='Ontem havia mais ferro aqui.',
                         a=('montar guarda junto da bancada, sem bater', dict(cansaco=2, parado=2), dict(soma=5)), b=('completar com ferro comum', dict(comum=2), dict(soma=5, dur=-.07))),
    'pancada_de_amanha': dict(p=2, sem_pressa=True, cabe=dict(fam='fado'), diz='Há uma marca de martelo onde você ainda não bateu.',
                              a=('bater em cima dela (a marca acerta 6 em 10)', {}, dict(escolhe=((.6, 6), (.4, -6)))), b=('virar a peça', {}, dict(soma=1))),
    'fregues': dict(p=1, cabe=dict(gente='fregues'), diz='{nome} para à porta e oferece dinheiro pela peça, como ela sair.',
                    a=('aceitar o sinal', {}, dict(sinal=.2, prazo=14)), b=('dizer que não', dict(opiniao=-1), {})),
    'quatro_maos': dict(p=1, cabe=dict(gente='ferreiro'), diz='{nome} olha da rua há dois dias, e não aguenta mais.',
                        a=('dar-lhe o outro martelo, e pagar o dia', dict(jornada=True), dict(soma=8, marca='duas_maos', dur=.05)), b=('fechar a porta e bater sozinho, com raiva', dict(opiniao=-1, blocos=.005, cansaco=1), dict(soma=8, dur=.05))),
    'nao_pegaram': dict(p=3, cabe=dict(liga=('igual', 'vizinha', 'distante')), diz='As duas estão juntas, e não se falam.',
                        a=('dar mais da alma', dict(alma=1), dict(soma=7, dur=.20)), b=('dar mais tempo ao fogo', {}, dict(soma=7, alma_dorme=14))),
    'ja_e_boa': dict(p=2, sem_pressa=True, cabe=dict(ultimo=True, cat=(3, 4, 5)), diz='Ela já podia ser boa hoje. Um degrau menos, e pronta.',
                     a=('tirar do fogo', {}, dict(fecha_ja=True)), b=('seguir', {}, dict(soma=0))),
    'ele_pede': dict(p=9, nega=True, cabe=dict(nucleo=True), diz='O que está dentro do ferro se mexe. Ele quer: {quer}.',
                     a=('dar-lhe o que pede', dict(quer=True), dict(humor='desperto', primeiro=True)), b=('não dar, e segurar o ferro até ele desistir', dict(cansaco=2), dict(humor='em fúria'))),
}

MESMA_PORTA = 28                         # dias até a mesma pergunta de gente (o freguês, o ferreiro da rua) voltar às obras de alguém
MESMO_ROSTO = 84                         # dias até a mesma pessoa voltar a bater à porta

# o que custa na bancada dar ao bicho o que ele quer (ele_pede a): o contador da área 3 -> custo. O que se busca fora da vila custa dias de obra parada.
QUER_CUSTA = {
    'prata': dict(prata_cat=40), 'comida': dict(comida=6), 'sangue': dict(pv=.2), 'corte': dict(ferida='braços'), 'lenha': dict(lenha=2), 'oferta': dict(prata_cat=30),
    'encanto': dict(pocoes=2), 'espera': dict(parado=1), 'sossego': dict(parado=2), 'boca fechada': dict(parado=6), 'doente': dict(parado=1), 'vigília': dict(parado=1), 'ordem': dict(parado=6),
    'novidade': dict(parado=2), 'morto': dict(parado=4), 'palavra': dict(parado=4), 'medo': dict(parado=4), 'caça': dict(parado=6), 'pedra': dict(parado=4), 'altura': dict(parado=6), 'mato': dict(parado=6), 'fundo': dict(parado=6)}
CEDE = {'dragão-da-serra': dict(enterra={3: 100, 4: 300, 5: 900}), 'dragão-das-grutas': dict(parado=2), 'grifo': dict(parado=1)}
CEDE_DIZ = {'dragão-da-serra': 'prata enterrada sob a bigorna até o fim da obra (depois se desenterra)', 'dragão-das-grutas': 'dois blocos de obra debaixo da terra', 'grifo': 'um bloco batido numa serra, com a peça levada até lá'}

MAO_IDADE = 14                               # com menos que isto a pessoa é criança, e não segura o núcleo
# os três jeitos de assentar o núcleo (`ficha`: o que fica escrito na peça)
ASSENTA = {
    'frio': dict(nome='a frio', regra='a peça nasce primeiro, e o núcleo entra na costura fria: se ela se perder ou sair abaixo da Épica (no reforço, se ele não pegar), ele volta inteiro à sua mão', defeito='preso por fora: prazo da vontade dois terços, e ao levar um crítico 1 em 4 de ele se soltar até o fim da luta', ficha='preso por fora: prazo da vontade dois terços, e ao levar um crítico 1 em 4 de ele se soltar até o fim da luta'),
    'no-fogo': dict(nome='no fogo', regra='ele se funde com a matéria', defeito='o destino da obra é o dele', ficha='fundido na matéria, preso de vez, e o prazo da vontade é o de sempre'),
    'na-mao': dict(nome='na mão', regra='quem você escolheu (com=) segura o núcleo no último terço; a peça continua sua, e o prazo da vontade vale em dobro', defeito='se a peça se perder ou sair abaixo da Épica (no reforço, se ele não pegar), ferida grave nos braços de quem segurava, e o núcleo volta em fúria', ficha='o prazo da vontade vale em dobro'),
}

# o que o bicho faz na oficina enquanto a obra com o núcleo dele está aberta. Só estes mexem em número (o resto é a frase da tela)
NA_BANCADA = {
    'vampiro': 'ao meio-dia o ferro não esquenta: esse bloco não anda', 'espectro': 'a obra às vezes não está onde ficou: 1 dia em 6 sem trabalho', 'hidra': 'cada dia inteiro sem trabalhar desfaz 1 bloco (até 3)',
    'boi-de-cerro': 'o ferro pesa: cada bloco cansa 1 a mais'}
NA_BANCADA_CENA = {
    'serpe': 'rato e barata somem; quem dorme na oficina acorda com a boca amarga', 'necromante': 'comida fresca murcha depressa ali dentro', 'múmia': 'nada enferruja ali dentro', 'lobisomem': 'os cães da rua uivam: a vizinhança sabe que há bicho',
    'elemental-do-fogo': 'a forja fica quente de um dia para o outro', 'harpia': 'repete na rua o que se disse na oficina', 'bolor': 'o pão mofa em desenho', 'fiandeira': 'o martelo não faz eco'}

# as falhas: em ordem; a primeira cuja causa bate e passa no dado de sorte fixa. fim: o que a obra deu. mora: 'peca' = vive na peça que nasceu (o reforço que não pega não faz peça, e não a deixa)
FALHAS = [
    ('fugiu', dict(nome='o que saiu pela janela', fim='perdeu', causa='nucleo', p=1.0, sinal='a janela da oficina está quebrada de dentro para fora', regra='por 28 dias um bicho da espécie anda no ermo mais perto, e quem o matar recebe de volta aquele núcleo')),
    ('fria', dict(nome='a fria', fim='abaixo', mora='peca', causa='morto', p=1.0, sinal='a peça está fria mesmo ao sol', regra='o bicho morreu dentro: cala, no começo de cada luta, o poder dos núcleos seus e de quem está colado em você')),
    ('torrao', dict(nome='o torrão', fim='perdeu', causa='comedor', p=.8, sinal='um torrão no canto, e o carvão diminuindo', regra='come 1 de carvão por dia; alimentado 30 dias seguidos, abre e devolve 1 unidade da matéria')),
    ('clarao', dict(nome='a noite do clarão', fim='perdeu', causa='clara', p=.6, sinal='o telhado foi', regra='o fogo da oficina desce uma categoria até se consertar (4 blocos e 6 de madeira)')),
    ('bigorna', dict(nome='a bigorna que lembra', fim='perdeu', causa='processo1', p=.7, sinal='a bigorna soa diferente', regra='por 91 dias, peça feita ali puxa a essência daquela matéria, e a oposta não sai')),
    ('tardia', dict(nome='a que ainda não é', fim='abaixo', mora='peca', causa='fado', p=.5, sinal='parece que falta um dia nela', regra='faltou por pouco: num dia que ninguém diz, sobe à categoria que a obra tentava, se nunca foi vendida, consertada nem reforçada')),
    ('marca_velha', dict(nome='a que já foi de alguém', fim='abaixo', mora='peca', causa='acaso1', p=.6, sinal='no polimento aparece o sinal de outro ferreiro', regra='em 28 dias aparece quem a conhece: dar (opinião +4) ou raspar e ficar')),
    ('caco', dict(nome='o caco na gaveta', fim='perdeu', causa='qualquer', p=.75, sinal='um caco que cabe na mão', regra='mostrado uma vez a um ferreiro de mão maior que a sua, ele diz o que faltou (1 bloco)')),
]
FALHAS_VIVAS = 3
TORRAO_DIAS = 30            # dias seguidos de carvão até o torrão abrir
FALHAS_TETO = 60

# as peças altas
VIRADA = {3: 3, 4: 5, 5: 8}          # atos para ficar madura
VIDAS = {3: 1, 4: 2, 5: 3}           # quantas vezes na vida ela muda de rumo
ENTRE = 91                           # dias entre uma e outra
RUMOS = {
    'aprende': dict(nome='Aprender com o Morto', faz='troca um efeito dela por um de três que ele vê', defeito='o que saiu não volta', resposta='quem treinou com a peça antiga', tela='cresce IID aprende', mostra='mostra os três e diz como escolher; não muda nada'),
    'reforja': dict(nome='Voltar ao Fogo', faz='quebra-se e bate-se de novo noutra forma (espada em machado, elmo em escudo): o nome, a história e a essência ficam', defeito='perde um efeito, à sua escolha, e não o repõe; o laço vai a zero, e a bainha e o forro se perdem; pede a mão da categoria, sua ou paga', resposta='o dono antigo não a reconhece', tela='cresce IID reforja', mostra='mostra as formas, os blocos, a matéria e a mão; não muda nada'),
    'herda': dict(nome='Passar de Mão', faz='o herdeiro escolhe: guardar (28 dias sem usar: o laço de quem morreu passa inteiro) ou tomar (usa já: o laço zera)', defeito='quem guarda não a usa', resposta='disputar a herança', tela='cresce IID herda guardar|tomar'),
    'ultimo': dict(nome='O Último Serviço', faz='no golpe que mataria o dono ou alguém colado nele, a peça se parte e a pessoa fica caída, viva', defeito='a peça se perde para sempre; uma vez na vida', resposta='bater de novo: caído é caído', tela='cresce IID ultimo sim|nao'),
}
