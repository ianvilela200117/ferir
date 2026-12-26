"""tabelas_casos.py — MOTOR 10, A ETAPA DA VARIEDADE, área 15, parte 3: OS CASOS, A MARCA DO MESTRE, QUEM PAGA (o público; o que é do Mestre está em tabelas_segredo.TRAMAS).      (variedade)

As cinco perguntas:
1. Que dor resolve? As ameaças do mundo andavam cada uma no seu canto: não havia nada para DESCOBRIR, só para matar. Aqui há dez histórias com quatro pistas cada, e gente que paga a quem bate.
2. Que escolha põe na mesa? Dizer cedo o que acha (com duas pistas) ou esperar a terceira; e, no fim, dois ou três rumos, cada um com quem perde. Nenhum rumo é de graça.
3. Quem mais usa, e o mundo usa? O rival da estrada fecha o caso no lugar dele; o que ninguém fecha, o mundo fecha mal. Quem paga compra gente com a própria bolsa, e o patrão troca o homem que caiu.
4. O que é "?"? O que um rumo faz depois, os degraus acima do segundo, as viradas 3 a 7 da marca, e que há o que juntar (a tela nunca avisa).
5. O que não faz: não dá nível, atributo nem força de luta; não cria prata; não mata gente de quem ele gosta.

A mão de quem escreve um caso novo: uma linha em CASOS (o gatilho da primeira pista e o que a rua conclui, sempre ao contrário) e, no arquivo do Mestre, GATILHOS, TEXTOS e RUMOS com a mesma chave."""

# ---------- os números ----------
OLHA = dict(contra=24, perto=4)      # o bloco de olhar: o mesmo teste do `fio.py investigar`; errar por até 4 traz a pista pela metade ("dizem")
RITMO = dict(acesos=2, acorda=(14, 40, 60, 90, 182), pista=7, virada=28, rua=28, conta=28, marca=42, volta=91, trava=14, acusa=7, sozinho=28, junta=7, so_um=364, perto=2)      # em dias; `acesos` = casos acordados ao mesmo tempo; `acorda` = dias até o primeiro caso, e entre um caso e o seguinte (o último número vale para os demais); `perto` = até quantas estradas a rua leva
RIVAL_FECHA = (1, 3)                 # sem ele, com rival de nível a duas estradas: a chance de o rival fechar o caso
CORRE = 14                           # o rival a quem ele disse certo: em quantos dias corre na frente
VIGIA = 14                           # o capitão a quem ele disse: quantos dias o suspeito fica vigiado (fora de cena)
LIMITE = dict(gente=12, feitico=6)   # `opina`: até quantas pessoas do lugar; `torto`: um em quantos feitiços não sai
ATRAS = dict(chance=45, tipos=('bando', 'cartel', 'guilda', 'trono', 'guerra', 'culto', 'fio'), longe=3, paga=(6, 20), minimo=60, folha=20, semana=6)      # quem tem patrão: 45 em 100; o patrão tem 60 de prata ou mais e mora a até 3 estradas; paga no dia 6 da semana
DERRUBA = dict(comprar=2, comprar_dias=91, provas=3, quitar=8, descobre=12, aviso=28, freio=60)      # comprar: 2 vezes a paga, por semana; expor: 3 provas; quitar: 8 semanas de paga, de uma vez; virar: 1 em 12 por mês de o descobrirem
SABE = dict(caro=1.10, prazo=14, desce=364)      # quem o conhece pelo nome cobra 10% a mais; a pergunta educada tem 14 dias
OFERTA_R = dict(cada=364, prazo=119, fim=60)      # a encomenda: uma por ano; 119 dias de prazo; o que a peça fez se sabe 60 dias depois
NO_DIAS = 182      # a dívida que um rumo deixa: meio ano, sem juro
MARCA_R = dict(espera=182, fio=4, viradas=7, dobro=28, ferreiro=3, comprar=400, fama=3)

# ---------- os dez casos (o público) ----------
CASOS = {
 'ferro_que_falta': dict(nome='O ferro que falta', ess='fome', onde='vale_do_corvo', nivel=35, acende='chefe:come-ferro', p1='noticia:f19|chefe:come-ferro', fontes=('rua', 'bicho', 'matéria', 'gente'), sem=119, conta=('nome', 'prata', 'oficina'), ouve='sumiram as relhas, e depois as dobradiças do estábulo', dizem='é o homem que anda comprando metal'),
 'portas_no_papel': dict(nome='As portas no papel', ess='sangue', onde='vale_do_corvo', nivel=45, acende='pagina:reino/r_quitania|dia:540', p1='olha:vale_do_corvo', fontes=('lugar', 'gente', 'papel', 'peça'), sem=182, conta=('prata', 'voto', 'casa'), ouve='um marco de pedra enterrado de novo, dois palmos para dentro', dizem='briga de vizinho'),
 'setimo_sino': dict(nome='O sétimo sino', ess='som', onde='penha_das_rosas', nivel=55, acende='chefe:sineiro|pagina:reino/r_mares', p1='chefe:sineiro|lugar:penha_das_rosas', fontes=('rua', 'gente', 'matéria', 'peça'), sem=182, conta=('obra', 'bicho', 'silêncio'), ouve='o sino tocou duas vezes, e a terceira foi um uivo', dizem='lobisomem'),
 'agua_de_ribeira': dict(nome='A água de Ribeira', ess='água', onde='ribeira_da_nevoa', nivel=80, acende='chefe:mae-do-brejo|pagina:lugar/brejo_do_ferro', p1='chefe:mae-do-brejo|papel:curandeiro@ribeira_da_nevoa', fontes=('rua', 'lugar', 'matéria', 'gente'), sem=119, conta=('obra', 'trabalho', 'bicho'), ouve='a coisa do brejo não morde de manhã; e há febre na rua de baixo', dizem='a coisa é que traz a febre'),
 'os_que_subiram': dict(nome='Os que subiram', ess='mente', onde='charneca_dos_sinos', nivel=60, acende='caso:setimo_sino|frente:f13>1|dia:560', p1='papel:ancião@castro_real|papel:ancião@coval_do_vento|papel:ancião@varzea_brava|papel:ancião@ponte_da_cruz', fontes=('rua', 'gente', 'lugar', 'papel'), sem=273, conta=('gente', 'obra', 'sono'), ouve='dois "mais velhos do lugar" que não têm quarenta anos', dizem='a peste levou os velhos'),
 'linha_dos_lirios': dict(nome='A linha dos lírios', ess='vazio', onde='varzea_da_nevoa', nivel=70, acende='frente:f03>3&dia:480|pagina:mat/lírio-cego', p1='pagina:mat/lírio-cego|papel:curandeiro@varzea_da_nevoa', fontes=('matéria', 'lugar', 'gente', 'bicho'), sem=182, conta=('gente', 'magia', 'guerra'), ouve='flor opaca num campo onde nem vaga-lume acende', dizem='terra de cemitério'),
 'guerra_de_barriga': dict(nome='A guerra de barriga vazia', ess='fome', onde='pedra_verde', nivel=40, acende='noticia:f15', p1='noticia:f15', fontes=('rua', 'lugar', 'gente', 'papel'), sem=91, conta=('prata', 'honra', 'paz'), ouve='o senhor que marcha é o da vila que não tem pão', dizem='ela quer o pão dos outros'),
 'mesma_noite': dict(nome='A mesma noite', ess='tempo', onde='ruinas_da_garca', nivel=85, acende='chefe:mestre-ontem|lugar:ruinas_da_garca', p1='chefe:mestre-ontem|olha:ruinas_da_garca', fontes=('lugar', 'bicho', 'peça', 'papel'), sem=273, conta=('sono', 'peça', 'gente'), ouve='"ontem à noite foi igual a anteontem", disse um saqueador, e riu, e parou de rir', dizem='bebida'),
 'grito': dict(nome='O grito sem resposta', ess='vento', onde='penhascos_das_aguas', nivel=105, acende='chefe:viuva', p1='chefe:viuva', fontes=('rua', 'bicho', 'gente', 'peça'), sem=182, conta=('peça', 'verdade', 'bicho'), ouve='grita ao pôr do sol e fica ouvindo', dizem='caça, ou fome'),
 'primeira_neve': dict(nome='A primeira neve', ess='fogo', onde='pinhal_do_ferro', nivel=120, acende='chefe:rescaldo|estacao:inverno&pagina:reino/r_grundar', p1='chefe:rescaldo', fontes=('rua', 'bicho', 'gente', 'matéria'), sem=119, conta=('lenha', 'oficina', 'silêncio'), ouve='nenhum ferreiro da serra quer apagar a forja', dizem='frio'),}
COBRA = {   # o que o rumo cobra, em coisas do jogo; o número de cada um está em RUMOS
 'nome':'a sua fama ou a sua marca fica presa a uma coisa que não foi só sua', 'prata':'sai da sua bolsa ou da de alguém com nome', 'oficina':'dias de bancada fechada', 'voto':'um senhor passa a contar com você, e outro a contar contra',
 'casa':'alguém perde o teto', 'obra':'uma peça só, e mais de um que a pede', 'bicho':'um bicho que não tinha culpa', 'silêncio':'saber e não poder contar: segredo guardado, com alguém que pergunta', 'trabalho':'gente do lugar perde o sustento',
 'gente':'alguém com nome vai, e não volta', 'sono':'noites (sono e um atributo menos 1 por 28 dias)', 'magia':'feitiço falha mais numa região', 'guerra':'um reino ganha motivo', 'honra':'você falta com a palavra a alguém',
 'paz':'a frente para ali e anda noutro lugar', 'verdade':'dizer a alguém o que essa pessoa fez', 'peça':'uma peça boa se perde ou se cala', 'lenha':'o inverno de um lugar'}

# ---------- quem paga (o público) ----------
DEGRAUS = [   # quem é · quer · no que tem razão · o que faz a cada 28 dias · como se chega nele
 dict(k='mao',   nome='a mão',  quer='prata, e já',             razao='ninguém mais lhe deu serviço',                  faz=('quebra','segue','queima carga'),                 chega='quem apanhou dela a descreve'),
 dict(k='voz',   nome='a voz',  quer='que o respeitem',         razao='cumpre o que promete, e o senhor não',          faz=('compra o metal','leva um aprendiz','recruta'),   chega='a mão conta, vencida e viva; ou a paga seguida até a porta'),
 dict(k='mesa',  nome='a mesa', quer='mandar no lugar',         razao='a terra estava pior antes dela',                faz=('fecha o mercado a ele','compra a guarda','oferece obra'), chega='um papel, ou duas pistas juntas (4.6)'),
 dict(k='livro', nome='o livro',quer='que nada fique por pagar',razao='nunca mentiu numa conta',                       faz=('compra a dívida de um amigo','manda alguém gentil'),      chega='só juntando o mesmo detalhe em dois casos'),
 dict(k='?',     nome='?',      quer='?',                       razao='?',                                             faz=('?',),                                             chega='?'),]
CAI = {   # como o de baixo caiu → o que o de cima faz
 'matou':   dict(diz='quem pagava enterra, e contrata melhor, com pressa', volta=14, nivel=+6, passo=1, sabe=+1, sobra='nada: morto não fala; mas a bolsa dele tem uma moeda que não é daqui'),
 'comprou': dict(diz='quem pagava espera. Quem se vende uma vez tem preço', volta=91, nivel=0, sabe=0, sobra='a mão trabalha para você por semana paga; no dia em que faltar, volta'),
 'expôs':   dict(diz='quem pagava manda dizer que nunca ouviu esse nome', volta=119, nivel=0, sabe=+2, sobra='a frente dele perde dois passos; e o de cima agora sabe o seu nome'),
 'virou':   dict(diz='quem pagava não percebe', volta=None, nivel=0, sabe=0, sobra='um aviso agora e outro a cada 28 dias, e na semana de cada aviso a frente dele não anda; 1 em 12 por mês de o descobrirem, e aí ele morre, ou foge para a sua porta'),
 'quitou':  dict(diz='agora, quem pagava vai ter de vir em pessoa', volta=28, nivel=0, sabe=+1, sobra='o papel passa a você: o de baixo está livre, e o de cima o procura para conversar, não para bater'),}

# ---------- as palavras da tela ----------
COMO = {'viu': 'viu', 'soube': 'soube', 'dizem': 'dizem'}
QUEM_SABE = {'ferreiro': 'de quem trabalha ferro', 'escriba': 'de quem lê papel o dia inteiro', 'curandeiro': 'de quem cuida de doente', 'benzedeira': 'de quem benze', 'sacerdote': 'de quem reza pelos mortos', 'ancião': 'de gente velha',
             'senhor': 'de quem manda numa vila', 'capitão': 'de quem comanda guarda', 'guarda': 'de quem fica acordado de noite', 'mercador': 'de quem compra e vende', 'taverneiro': 'de quem escuta a noite inteira', 'mago': 'de quem sabe magia',
             'aventureiro': 'de quem vive de luta', 'caçador': 'de quem anda no mato', 'lavrador': 'de quem trabalha a terra', 'barqueiro': 'de quem vive na água', 'criança': 'de quem ninguém repara'}
QUEM_VE = {'bicho': 'quem anda no mato', 'matéria': 'quem trabalha com as mãos', 'gente': 'quem conhece a gente do lugar', 'lugar': 'os próprios olhos', 'peça': 'quem entende de peça', 'papel': 'quem lê papel', 'rua': 'a rua'}
FALTA = dict(lugar='ir {em}', olha='gastar um bloco olhando, {em}', fala='falar com {gente}', mostra='mostrar uma pista a {gente}', papel='falar com quem é {papel}, {em}', chefe='ver o bicho', fim='{bicho} ter tido um fim{jeito}', pagina='saber uma coisa que não está no caderno',
             item='ter a peça com você', obra='fechar uma obra {cat} ou melhor', essencia='levar ali uma peça da essência certa', ouve='ouvir {gente} até o fim', caso='outro caso ter acabado', dia='esperar', estacao='esperar {estacao}')
CAT = ('Comum', 'Incomum', 'Rara', 'Épica', 'Única', 'Lendária', 'Mítica')
INDAGA = ('{quem} pergunta o que houve, afinal: "{caso}"', 'contar, com o nome de {de}', 'ficar calado')      # o silêncio que um rumo cobra (COBRA['silêncio']): alguém pergunta, e qualquer resposta desgosta um lado
NOITE = dict(sono=2)      # a noite do mês que ele não foi dar
INDAGA_R = dict(prazo=7, conta=2, cala=-2, sua=-1)      # dias para responder; quem ouve a verdade, quem ouve o silêncio, e quem ouve que a culpa era da forja de quem conta
COMO_CAI = {'comprar': 'comprou', 'expor': 'expôs', 'virar': 'virou', 'quitar': 'quitou'}
AVISA = ('na semana que vem, {x}', 'ele diz que já o mandaram: {x}', 'guarde a porta: {x}')
AVISA_FIM = '. Avisado a tempo: até o Dia {d}, isso não anda'
PERGUNTA = ('{quem} manda perguntar pela saúde de {gente}, com o nome certo e o dia certo. Quer uma coisa só: que você não se meta mais com quem trabalha para ele', 'dar a palavra: por meio ano, não tocar em quem trabalha para ele', 'agradecer, e não prometer nada')
CONVERSA = ('{quem} vem em pessoa, senta sem que lhe ofereçam, e pergunta quanto você quer para não fazer aquilo outra vez', 'dizer que não faz outra vez (ele esquece um pouco do que sabe de você)', 'dizer que depende')
OFERTA_T = ('um homem honesto, com carta assinada e a paga na mão, encomenda {obra}: {paga} de prata adiantada, {prazo} dias, e nenhuma pressa', 'aceitar', 'recusar')
ESCOLHA = ('a chave sem dente está na mão do outro. O que fazer?', {'a': 'tomar', 'b': 'comprar (400 de prata)', 'c': 'trocar pelo nome dele na obra', 'd': 'deixar com ele'})
PAGA_T = 'recebe toda semana, e não é do serviço que se vê'
