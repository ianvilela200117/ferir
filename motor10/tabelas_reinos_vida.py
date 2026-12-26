"""tabelas_reinos_vida.py — MOTOR 10, A ETAPA DA VARIEDADE, OS REINOS (área 12, a parte da VIDA): o que se pode virar, as quatro pontes, a cidade que acorda e dorme, passar o proibido, a matéria própria.
O desenho: projeto/etapa_variedade/areas/12_reinos.md, seções 13, 14, 15 e 19. A regra em texto: projeto/etapa_variedade/regras/12_reinos_vida.md. Aqui só há números e frases públicas; o segredo mora em tabelas_segredo.

AS CINCO PERGUNTAS (o DESENHO, §0):
  1. O que o jogador faz de diferente? Escolhe por onde sai do reino e com quê na mochila; jura ou não jura; aceita uma terra e passa a dever um homem armado e duas sentenças.
  2. Quando é ruim? Todo papel cobra: o dever de 90 dias, o prêmio pela cabeça, a culpa da fome, os dois juramentos. Mostrar deixa a peça na ponte; esconder pode acabar em crime; pagar deixa alguém que sabe.
  3. Quem mais a quer? O rival caça o prêmio (e o de fora também é caçado); a casa tira a terra de quem falta; a cidade acesa vende o que é dela, e só pouco por semana.
  4. Com o que combina ou briga? Com as leis (reinos_leis), os pares e a guerra (reinos_mesa), a manha, a forja (a bigorna da porta, o homem armado), o duelo, a comida do lugar, a essência da peça.
  5. Que história conta? A do ferreiro que ficou devendo a quem respondeu por ele; a do senhor que deu a água a um e fez um inimigo; a da vela que alguém acendeu."""

# ---------- as quatro pontes ----------
# gente: (id, nome, papel, povo, idade, nível, frase). Nascem com a ponte; a prata delas sai do caixa da ponte, e o da ponte, do caixa da vila da borda
PONTES = {
 'portela': dict(reino='r_orvalia', nome='a Portela das Velas', em='na Portela das Velas', longe=3, perigo=2, pop=80, guarda=10, resiste=4, oficina=1, povos={'elfo': .1, 'gnomo': .08},
   passa='acende-se a vela com um feitiço. Quem não acende leva fita cinza no braço, e não fala primeiro com ninguém', chega='Na Portela das Velas o vento não apaga nada: a fileira de velas espera, e a capitã espera ao lado.',
   gente=(('leocadia', 'Leocádia', 'capitão', 'humano', 46, 33, 'capitã da Portela das Velas; apaga vela alheia com os dedos'), ('querubim', 'Querubim', 'mago', 'elfo', 70, 28, 'mago da Portela; mede truque de criança'),
          ('custodia', 'Custódia', 'taverneiro', 'humano', 51, 12, 'taverneira da Portela; serve primeiro quem tem fita'), ('zeferino', 'Zeferino', 'guarda', 'humano', 54, 17, 'guarda da Portela; de fita cinza há trinta anos'))),
 'fiado': dict(reino='r_quitania', nome='a Ponte do Fiado', em='na Ponte do Fiado', longe=2, perigo=2, pop=110, guarda=8, resiste=4, oficina=1, povos={'pequenino': .1, 'meio-orc': .05},
   passa='entrar é de graça; SAIR custa 2 de prata, mais 1 por dia lá dentro. Sem prata, é um nó no cordão', chega='Na Ponte do Fiado há um banco comprido, um livro aberto e uma capitã que conta passos.',
   gente=(('berenice', 'Berenice', 'capitão', 'humano', 43, 31, 'capitã da Ponte do Fiado; conta passos'), ('ximeno', 'Ximeno', 'mercador', 'humano', 38, 14, 'mercador da Ponte do Fiado; empresta sorrindo'),
          ('firmina', 'Firmina', 'escriba', 'pequenino', 49, 9, 'escriba da Ponte do Fiado; nunca mentiu por escrito'), ('tadeu', 'Tadeu', 'criança', 'humano', 10, 2, 'menino deixado em penhor na Ponte do Fiado; gosta dali'))),
 'batente': dict(reino='r_grundar', nome='o Batente da Serra', em='no Batente da Serra', longe=4, perigo=3, pop=70, guarda=12, resiste=6, oficina=2, povos={'anão': .75, 'gnomo': .07},
   passa='bate-se na bigorna da porta. Mão de forja (Treinado em diante) passa na hora; menos do que isso espera um dia. Obra vergonhosa fica no monte de sucata', chega='O Batente da Serra é uma bigorna no meio do caminho, uma porta atrás dela, e gente baixa olhando a sua mão.',
   gente=(('hroda', 'Hroda', 'capitão', 'anão', 61, 34, 'capitã do Batente da Serra; só acredita em peso'), ('torvik', 'Torvik', 'ferreiro', 'anão', 58, 30, 'ferreiro do Batente; quebra obra ruim e pede desculpa'),
          ('brunda', 'Brunda', 'mercador', 'anão', 66, 15, 'mercadora do Batente; só fala preço'), ('durva', 'Durva', 'ancião', 'anão', 118, 22, 'anciã do Batente; pergunta de quem você é filho'))),
 'barra': dict(reino='r_mares', nome='a Barra da Maré Seca', em='na Barra da Maré Seca', longe=3, perigo=2, pop=90, guarda=4, resiste=3, oficina=1, povos={'pequenino': .14, 'meio-orc': .1, 'elfo': .07},
   passa='só na maré baixa: na alvorada e ao entardecer. Ninguém pergunta o seu nome, e ele é vendido no mesmo dia', chega='A Barra da Maré Seca é lama, corda e uma barca torta. Ninguém pergunta o seu nome.',
   gente=(('orsina', 'Orsina', 'capitão', 'humano', 40, 30, 'capitã da Barra da Maré Seca; põe tudo em votação, até o jantar'), ('olavo', 'Olavo', 'pescador', 'humano', 57, 12, 'barqueiro da Barra; conhece o fundo'),
          ('mirela', 'Mirela', 'ladino', 'pequenino', 36, 24, 'vende nomes na Barra, e avisa quem lhe paga'), ('ambrosio', 'Ambrósio', 'mercador', 'humano', 45, 13, 'mercador da Barra; compra sem ver a marca'))),
}
MARE_BAIXA = (1, 4)                                          # os blocos em que se passa da Barra para dentro
FIADO = dict(sai=2, dia=1, juro=.10, vence=28)               # sair de Quitânia: a prata, e o nó de quem não a tem
FORJA_PASSA = 3                                             # a mão de forja que o Batente deixa passar na hora
LANCE_ABRE = dict(depois=45, cada=28)                       # por lance: só depois do 45º dia da entrada, e uma ponte por 28 dias
CAIXA_PONTE = .25                                           # a parte do caixa da vila da borda que vai com a ponte

# ---------- acender e pôr para dormir ----------
TETO = dict(ponte=2, cidade=2)                              # quantas ficam acesas
DORME = dict(dias=56, longe=3)                              # 56 dias com ele a mais de 3 estradas, e a que ele deixou dorme
LONGE_DA_PONTE = 5                                          # os blocos da ponte à primeira cidade
POR_ORA = 'por ora'                                         # o porquê da estrada fechada de quem dorme
ACENDER = .5                                                # do cofre, no máximo metade vai com a cidade

# ---------- passar o proibido ----------
PASSA = dict(base=40, manha=10, sombra=10, unidade=5, livres=3, piso=5, teto=90, essencias=('sombra', 'silêncio', 'passagem'), paga=.2, paga_em=('fiado', 'barra'), so_nao=('corda',))

# ---------- os papéis ----------
CIDADAO = dict(cada=90, avisa=30, prata=60, muro=9, peca=1, faltas=2, escolhe=14, noites=28, deve=100, tom=2, servicos=3, opiniao=3, guerra=28)      # muro em blocos (3 dias de 3); peca: a categoria menor que serve
PROCURADO = dict(multa=30, premio=(100, 600), caca=28, sorte=.25, visto=.5, longe=3, limpa=364, servico=90, blocos=9, fala=-2, patrulha=.05, contrabando=.2, folga=56)
DETIDO = dict(dias={1: 3, 2: 14, 3: 28}, fuga=dict(cd=16, guarda=5, grau=2, mais=7), fiador=3, favor=90)      # fuga: a dureza é cd + guarda do lugar // `guarda` + grau × `grau`; perdeu, `mais` dias
EXPULSO_DIAS = 364; EXPULSO_SAI = 7; EXPULSO_CADA = 28      # sai: os dias que o expulso tem para deixar o reino; passados, e ainda lá, fica procurado com aviso (e outra vez a cada 28 dias, se limpar o nome e ficar)
CAIS = ('barra_branca', 'foz_da_penha')      # os cais de onde o barco liga dois reinos: o portão deles lê o cartaz como a ponte

# ---------- a terra ----------
TENENCIA = {
 'courela':  dict(nome='a courela', n=15, diz='15 de comida por semana, do celeiro do lugar'),
 'pedreira': dict(nome='a pedreira', n=1, diz='1 de matéria Incomum do lugar por semana; quer picareta sua'),
 'portagem': dict(nome='a portagem', n=.05, diz='5% do que o lugar recebe de fora, por semana; com estrada fechada, não rende'),
}
SENHOR = dict(cada=90, avisa=30, faltas=2, fome=10, culpa=28, resgate=28, juizo=28, guarda=8, perde=-3, ganha=2, prazo=14, armas=3)      # guarda: quantas semanas a tenência espera por ele no celeiro
# as seis causas: a pergunta é real, e os dois têm razão. {a} e {b} são gente do lugar. custo: o que a terceira letra tira do bolso de quem julga (vai ao caixa do lugar)
CAUSAS = {
 'poço':     dict(t='{a} é dono do fundo do poço; a água nasce na terra de {b}. Secou o verão, e só há para um', a='o poço é de {a}', b='a água é de {b}', c='manda abrir outro poço, por sua conta', custo=40),
 'machado':  dict(t='{a} matou o ladrão que entrou de noite. O ladrão tinha 14 anos, e era sobrinho de {b}', a='{a} defendeu a casa: está limpo', b='{a} deve a {b} o preço de sangue', c='paga você o preço de sangue, e os dois se calam', custo=60),
 'promessa': dict(t='{a} casou com outra pessoa; {b} já tinha o enxoval costurado, e a palavra dita diante de todos', a='palavra não é papel: {a} não deve nada', b='{a} paga o enxoval e pede perdão na praça', c='paga você o enxoval, e a festa de {b} fica para outro dia', custo=30),
 'semente':  dict(t='a família de {a} comeu a semente que {b} emprestou. As crianças estão vivas, e o campo de {b} está vazio', a='comer não é roubo: {a} devolve quando colher', b='{a} trabalha o campo de {b} até a colheita', c='paga você a semente aos dois', custo=35),
 'peça':     dict(t='{peca}, obra sua, feriu {b} na mão de {a}. De quem é a culpa: do dono, da mão ou do ferreiro?', a='a lâmina não escolhe: {a} não responde por acidente', b='a mão responde: {a} paga a cura de {b}', c='o ferreiro responde: paga você a cura', custo=40),
 'estranho': dict(t='{a} chegou de fora, trabalha melhor e cobra menos. {b} perdeu os fregueses, e tem três filhos', a='quem trabalha fica: {a} segue como está', b='{a} cobra o preço da terra, ou vai embora', c='dá você serviço aos dois por um mês', custo=45),
}

# ---------- a matéria própria (o fecho a corta) ----------
PROPRIA = {'r_orvalia': ('flor-da-geada', 'cobre-irmão'), 'r_quitania': ('linho-de-jura', 'ferro-de-amanhã'), 'r_grundar': ('ferro-sineiro', 'barba-do-fundo', 'ferro-cego'),
           'r_mares': ('barrilheira', 'prata-de-salina', 'amieiro-afogado'), 'r_hoje': ('metal:0', 'madeira:0')}
REPOE = {1: 3, 2: 1}                                        # por semana, numa cidade acordada: até 3 da Incomum e 1 da Rara; da Épica para cima, só por troca
