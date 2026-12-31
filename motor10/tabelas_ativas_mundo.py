"""tabelas_ativas_mundo.py — A ETAPA DA VARIEDADE, ÁREA 8 (parte 2): as habilidades de fora da luta (forjar, coletar, viajar, falar), as deixas e o mundo que as usa.   (variedade)

AS CINCO PERGUNTAS (DESENHO 0), para esta metade:
 1. Diferente: ele bate na pedra e escuta, corta o montante em adaga no meio da obra, mente o rumo, cala para o outro falar primeiro; o que se arma fica no chão ou na cabeça, e qualquer um cobra.
 2. Ruim: preparar gasta blocos e matéria; a falha feia tem rosto; o `defeito` de cada linha cai sobre gente, lugar, peça ou nome.
 3. Quem quer: o campo `quer`; e o mundo tapa veio, ceva o mato, quebra a sua obra (`ativas_mundo.vira`).
 4. Combina e briga: as deixas (DEIXAS) e os sete encadeamentos.
 5. História: "cortei o montante com o dado na mão", "esperei na curva quem eu mesmo mandei errado".

Os textos vêm do desenho 08 (seções 4, 5 e 6), letra por letra; a regra que o motor não consegue cumprir está dita no livro (projeto/etapa_variedade/regras/08_ativas_mundo.md)."""

FORJAR = {
# ---- TRIO · A MÃO DO OUTRO : quebrar -> saber onde quebra (na luta) OU forjar a resposta (na bancada)
'quebra_ler': dict(nome='Quebrar para Ler', lado='P', par=('sei_onde','forja_contra'), ess='mente', teto='normal', uso='IID mão|coisa', atr='Percepção', contra='28 + 4 por categoria acima da sua mão', blocos=2, vezes='1 a cada 7 dias',
   g=(0,1,2,4,6,8),
   faz='uma peça inteira, SUA, feita por outro, Incomum ou melhor, some na bancada; volta metade da matéria. Escolhe ANTES do dado: `mão` abre a página de como aquele ferreiro fecha uma peça; `coisa` abre a de UM efeito ou essência dela, à sua escolha. g soma no teste',
   feia='a peça estoura: ferida leve nos braços, e nada da matéria volta', defeito='falhou: a peça se foi, e a página não veio. É uma peça boa a menos no mundo; e, dê certo ou não, 1 em 3 de quem a fez ficar sabendo (−2 com ele)',
   resposta='ele muda o jeito: 182 dias depois de saber, a página da mão dele fica velha. Peça com núcleo se recusa a quebrar: arranque-o antes (3)', quer='todo ferreiro que perdeu freguês para você', se_ve='alguém compra a sua melhor espada, e ela nunca aparece na cinta de ninguém',
   porta=dict(mestre='ferreiro de mão 5', feito='ter na bancada uma peça melhor que qualquer sua', livro='um caderno de talhos')),
'sei_onde': dict(nome='Eu Sei Onde Quebra', lado='C', par='quebra_ler', ess='espinho', teto='forte', fora=False, ordem='rebite em NOME', acoes=1, folego=2, vezes=1,
   g=dict(acerto=(0,1,2,2,3,4)),
   faz='na luta, contra peça de uma mão que você leu: golpe com +acerto naquela peça, pela metade do dano. Armadura ou escudo: `racha` 2 rodadas. Arma: o dado dela desce um degrau até o fim da luta. (A costura da 16 é das SUAS peças; esta é para as dos outros.) Uma peça, uma martelada por luta: a que ACERTA fecha Malhar (5) e a costura (16) nela, e elas fecham esta (`S[\'martelada\'][IID] = \'onde\'`, anotado em `peca/IID.usou`)',
   defeito='metade do dano naquele golpe; a peça sai com −25% de durabilidade, e era boa; não serve contra garra, casca nem peça sem autor',
   resposta='peça de mão que você nunca abriu; peça consertada depois por outro ferreiro (a mão de cima esconde a de baixo)', quer='o senhor que vai à guerra: paga pela página, e página vendida serve contra gente que você conhece', se_ve='ele não bate na couraça: bate num rebite',
   porta=dict(feito='ver uma obra sua abrir na luta', mestre='ferreiro que foi soldado')),
'forja_contra': dict(nome='Forjar Contra', lado='C', par='quebra_ler', ess='sal', teto='normal', uso='OBRA EFEITO|ESSÊNCIA', atr=None, blocos=1, vezes='1 obra por página',
   g=(1,1,1,2,2,2),
   faz='na obra aberta (arma, armadura ou escudo, Incomum ou melhor), antes do último martelo: a peça nasce sabendo de UMA coisa, a que você leu. Por luta, as primeiras g vezes que aquilo agiria contra quem a leva, não age. Gasta a página: para outra, quebra-se outra',
   feia='-', defeito='toma o lugar de um efeito, e a peça não pode ser crua também. Contra quem não tem aquilo, é uma peça pior. O dono da coisa morre, e a peça vira pergunta de museu',
   resposta='bater com outra coisa primeiro; nome de Única, lei de Lendária e núcleo não se calam', quer='o rival, para a SUA espada mais famosa', se_ve='o golpe dele, que nunca falhou, falha uma vez',
   porta=dict(sofrer='perder duas vezes para a mesma peça', mestre='ferreiro de mão 5')),
# ---- PAR 6 · O OUVIDO
'ouve_ferro': dict(nome='Ouvir o Ferro', lado='P', par='muda_forma', ess='som', teto='normal', uso='OBRA processo|técnica', atr=None, blocos=1, vezes='1 por obra',
   g=(1,1,1,1,2,2),
   faz='com os blocos feitos e antes do último martelo: rola AGORA o dado de uma parte (do Mestre em diante, das duas), escrito no turno e com o valor de verdade. Na hora da obra, aquele dado já caiu. O da Matéria só a única mostra; o do Acaso ninguém ouve',
   feia='-', defeito='o que se ouviu não se desouve: aquele dado não se troca, não se cobre de cinza, não se vira. E o ferro parado esfria: −2 na outra parte das duas',
   resposta='oficina barulhenta (praça, sino, fole de burro) dá "?" e gasta a vez; ferro cego e chumbo mudo (1) não falam', quer='o mestre velho, que ouve a sua obra da rua e sabe a nota dela', se_ve='ele para o martelo no ar e encosta o ouvido',
   porta=dict(feito='três obras do mesmo metal, seguidas', mestre='ferreiro que mande todos calarem')),
'muda_forma': dict(nome='Mudar de Ideia', lado='C', par='ouve_ferro', ess='passagem', teto='forte', uso='OBRA corta PEÇA | OBRA cresce', atr=None, blocos=2, vezes='1 por obra',
   g=dict(sobra=(2,2,3,3,4,4), max=(5,5,6,7,7,7)),      # o teto da sobra em 7: com 8, a Épica de quem não a alcança sozinho passava de 45 em 100 (medido com o +8 da 9)
   faz='só com um dado ouvido, antes de rolar o resto. CORTA: vira peça da mesma família que pede menos matéria (montante em espada, espada em adaga, couraça em elmo); cada unidade que sobra vira +sobra na Matéria, até g.max, porque só se usa o ferro bom; o resto é escória. CRESCE: só com o dado ouvido em 15 ou mais: põe 1 de matéria uma categoria acima e +3 blocos, e o teto da obra sobe um (até a Épica, e nunca acima da mão); se a soma não chegar ao novo degrau, nasce DUAS abaixo',
   feia='-', defeito='quem encomendou espada não quer adaga: o prazo corre, e a encomenda é outra conversa. Crescer é aposta: perde-se matéria cara',
   resposta='obra com núcleo não corta (o núcleo não divide), nem a que já respondeu a um apuro (4)', quer='o freguês que sai com mais do que pagou, e conta', se_ve='o montante que virou a melhor adaga da cidade',
   porta=dict(feito='terminar uma obra que saiu duas abaixo do que tentava', mestre='ferreiro de adaga')),
# ---- PAR 7 · A PEÇA CRUA
'nasce_cru': dict(nome='Deixar Cru', lado='P', par=('tempera_luta','leva_brasa'), cobra='vivo', ess='fome', teto='normal', uso='OBRA', atr=None, blocos=0, vezes='uma crua por vez',
   g=(21,28,28,35,42,56),
   faz='arma, armadura ou escudo, Incomum ou melhor: nasce inteira, menos UM efeito, que fica por dar. Espera até g dias pela têmpera, e a essência que ela beber puxa o sorteio dele. Se a obra saiu sem efeito nenhum por dar, não há o que esperar: nasce comum, e a tela diz. **Com matéria que tem a deixa `vivo`** (tirada de bicho que continua vivo) ela já nasce bebida, com a essência dele, sem luta',
   feia='-', defeito='enquanto crua, bate ou protege 10% menos, e só vende como peça de um efeito a menos. Venceu: o efeito sai no sorteio liso. A que bebeu de bicho vivo guarda de quem: se aquela espécie acabar naquele ermo, o efeito dorme até ela voltar',
   resposta='quem a vê sem cor sabe o que falta: derruba quem a leva antes que beba, ou compra barato', quer='quem compra crua e sabe onde temperar', se_ve='uma lâmina sem cor, que parece esperar',
   porta=dict(mestre='capitão que prefere espada sem batismo, e o ferreiro dele', feito='uma obra que saiu com efeito que ninguém queria')),
'tempera_luta': dict(nome='Temperar na Luta', lado='C', par='nasce_cru', ess='sangue', teto='forte', ordem='têmpera em NOME', acoes=2, folego=1, vezes=1,
   g=(3,3,4,4,5,6),
   faz='com a crua na mão ou no corpo, mete-a no que há de forte ali: inimigo que arde, congela, sangra ou envenena; feitiço que acaba de cair em você; bicho de essência; chefe. Terminada a luta, o efeito sai na hora (`oficio.sorteia`): os daquela essência pesam g, os da oposta, zero. De chefe, +1, e a peça guarda o nome dele',
   defeito='são as 2 ações de peito aberto (`aberto` até o seu turno), no pior lugar da luta. Não se escolhe duas vezes: quem tem pressa bebe sangue de ladrão',
   resposta='derrubar quem se expôs; morrer o alvo antes', quer='o rival, que manda um homem com a crua dele para a MESMA caçada que a sua', se_ve='o fio muda de cor e não volta',
   porta=dict(feito='uma arma nova sua na primeira morte de bicho de essência')),
# ---- A BRASA : prepara para a crua, para qualquer obra e para o balde
'leva_brasa': dict(nome='Fogo na Panela', lado='P', par=('nasce_cru','choque_tempera'), ess='fogo', teto='normal', uso='colhe | acende OBRA | tempera IID', atr=None, blocos=1, vezes='uma brasa por vez',
   g=(3,3,4,5,6,7),
   faz='colhe fogo numa panela de barro: da sua oficina, da de um mestre que deixe, de árvore de raio, de casa que ardeu, de bicho de fogo morto há 1 bloco. Come 1 de carvão por dia e dura g dias sem voltar à forja. UM uso: ACENDE uma obra fora de casa (ali é forja; se a brasa é da sua, vale metade da sua oficina) · TEMPERA uma crua sem luta, com a essência do fogo de onde veio (peso 3) · na luta, `chamar panela em NOME` (1 ação): fogo a 2 casas, sem dado',
   feia='-', defeito='leva uma mão e um cuidado: chuva sem teto, rio e `encharcado` a apagam. Brasa de incêndio traz lembrança: quem perdeu a casa reconhece a peça (farpa `tomou`)',
   resposta='água', quer='ferreiro que perdeu a forja; quem acha que fogo de raio cura', se_ve='uma panela que ninguém pode carregar por ele',
   porta=dict(feito='uma noite na estrada com obra aberta em casa', mestre='ferreiro de caravana, ou fogueiro velho (16)')),
}

COLETAR = {
'bate_escuta': dict(nome='Bater e Escutar', ess='som', arma='escuta', cobra='rumo', cam='coleta', atr='Percepção', contra=27, g=(1,1,1,2,2,3), custa='1 bloco num ermo de pedra ou gruta, com ferro na mão',
  faz='a pedra responde: até g veios que HÁ ali e ele não viu (o nome, se conhece o material; senão o sinal), e quantas unidades. Não havendo, "oco": poupa dias. Arma escuta no escolhido, 3 dias. Com rumo: +6',
  feia='o que mora ali ouviu: encontro certo neste bloco, e os dois se veem', defeito='a pancada anda: a chance de encontro do bloco dobra (com rumo, não), e quem coleta ali sabe que alguém procura',
  resposta='veio tapado responde "oco"; chuva forte e vento: contra +4', quer='mineiro; rói-ferro; quem perdeu gente em desabamento', se_ve='encosta a orelha na parede e para de respirar', porta=dict(mestre='mineiro ou anão da serra', feito='achar 3 veios')),
'arranca_uma': dict(nome='Arrancar de Uma Vez', ess='peso', arma=None, cobra='escuta!', cam='coleta', atr='Força', contra='o do material', g=(6,5,4,3,2,1), custa='os blocos de UMA unidade; o veio com 2 ou mais',
  faz='tira DUAS num teste só, com o contra +g', feia='a boca fecha 20 dias para todos, e ferida leve nos braços', defeito='falhou, perde as duas; e veio aberto assim não volta para `deixa_um` (9)',
  resposta='cada escora (1) tira 1 do g, e com 2 a boca não fecha. Planta e matéria viva não: morrem, e contam em `marca.arrancou`', quer='dono de mina com pressa; ladrão de veio', se_ve='sai correndo antes da poeira', porta=dict(feito='tirar 2 unidades no mesmo dia com bicho ou gente a caminho', mestre='mineiro')),
'tapa_boca': dict(nome='Tapar a Boca', ess='silêncio', arma='tapado (chão)', cobra='escuta!', cam='coleta', atr='Agilidade', contra=27, g=(10,15,20,30,45,60), custa='1 bloco, e 2 de madeira:0 ou pedra do lugar',
  faz='por g dias o veio some da notícia, da cobiça, da escolha do rival e da do coletor mandado; e responde "oco" a quem bate', feia='alguém viu: a notícia nasce hoje, com o lugar certo',
  defeito='tampa diz que ali vale: a cada 7 dias, 1 em 10 de ser achada (1 em 5 com coletor de mão 4 no ermo); quem acha tira primeiro, e conta de quem era a mão', resposta='olhar o musgo: quem entra no ermo acha tampa ALHEIA 1 vez em 3, e sempre depois de ter sofrido uma. Abri-la é tirar o que é de outro (farpa `tomou`, se ele souber)',
  quer='rival; contrabandista; a viúva que esconde uma cova', se_ve='o musgo de cabeça para baixo', porta=dict(sofrer='bater em pedra que mente e descobrir depois', mestre='ladino')),
'le_agua': dict(nome='Ler a Água', ess='água', arma='rumo', cobra=None, cam='coleta', atr='Percepção', contra=29, g=(1,1,2,2,3,3), custa='1 bloco à beira d\'água (brejo, serra, gruta, ou povoado vizinho de um deles); 1 por lugar por estação',
  faz='o que a corrente traz aponta UM ermo, a até g passos de estrada ou de vizinhança, onde há veio Raro ou melhor: a família da essência e o lado, nunca o nome. Arma rumo, 15 dias',
  feia='o rumo sai errado, e a tela diz o mesmo "a água parece dizer" (oculto)', defeito='na seca e no gelo não fala; com mina rio acima, quem prova passa mal: −2 no corpo até dormir', resposta='gente lavando minério rio acima: contra +6', quer='druida; tintureiro; quem procura quem envenenou o poço', se_ve='bebe, cospe e olha para o morro', porta=dict(mestre='druida ou barqueiro', livro='o livro de um poceiro')),
'segue_cava': dict(nome='Seguir Quem Cava', ess='sombra', arma='escuta', cobra=None, cam='manha', atr='Agilidade', contra='27 + metade do bônus de Percepção dele', g=(0,1,2,3,4,6), custa='o dia (4 blocos)',
  faz='atrás de quem tem mão 2+ em coleta ou caça e sai hoje, ou de um rói-ferro (3): mostra o veio de onde ele tira, quanto resta, e UMA coisa que ele faz lá e não conta (`pistas`, 14). g soma. Arma escuta naquele veio', feia='ele o leva a um lugar que não é o dele, e espera lá',
  defeito='visto, ele muda de veio e sabe; cavar ali em 30 dias dá farpa `tomou`', resposta='quem anda com cão; quem troca o rastro: segue-se quem não é ele', quer='guarda; cobrador; mulher de mineiro', se_ve='chega depois de você, e já sabe de onde você veio', porta=dict(sofrer='ter um veio seu tirado por outro', mestre='ladino ou caçador')),
'ceva': dict(nome='A Ceva', ess='fome', arma='ceva (chão)', cobra=None, cam='caça', atr='Percepção', contra=27, g=(3,4,4,5,6,7), custa='1 bloco e 3 de comida (ou 1 de sal) num ermo',
  faz='escolhe a espécie que vive ali. Do 2º dia ao dia g, quem voltar a encontra sem rastrear e a vê primeiro', feia='veio outra coisa: a maior espécie do ermo, e ela o esperava',
  defeito='comida no mato é de quem acha: se o povoado vizinho está com a comida cara, quem come é gente (pegada de criança). A terceira no mesmo ermo em 30 dias: a espécie desce à vila', resposta='bicho que pensa (corvo, raposa, o que tem nome) não come duas vezes; chefe nunca come', quer='caçador; quem tem fome; quem quer um bicho perto da casa de outro', se_ve='sal no chão, limpo demais, ao lado de pegada', porta=dict(mestre='caçador', feito='três caças da mesma espécie', quase='passar fome no ermo')),
'tira_vivo': dict(nome='Tirar sem Matar', ess='vida', arma='vivo', cobra='ceva!', cam='caça', atr='Agilidade', contra='27 + 4 por categoria do bicho', g=(0,1,2,3,4,6), custa='1 bloco, de mãos vazias: a arma fica no chão',
  faz='da espécie cevada tira 1 unidade de UMA parte que ela já dá e que cresce de novo (pelo, sangue, presa caída, peçonha, pena), sem luta; e ela continua na conta do ermo. Cada cabeça dali dá uma vez em 28 dias (`mundo.oculto[\'ativas/tosa\'][\'LID@ESPÉCIE\']` = os dias): acabaram as cabeças, a ordem é recusada. Arma vivo naquela matéria, 7 dias. g soma', feia='o bicho o pega: ferida, e a luta abre colado',
  defeito='falhou, a luta abre colado e a arma está a 1 ação; aquela espécie não aceita mão dele ali por 30 dias', resposta='bando: contra +4 por cabeça além da primeira', quer='druida (é a única que ele aprova); alquimista', se_ve='volta do mato com a mão cheia de pelo e sem arma', porta=dict(mestre='druida', feito='poupar um bicho que estava na mão')),
'paga_mato': dict(nome='A Paga do Mato', ess='elo', arma=None, cobra=None, cam='coleta', atr='Vontade', contra=27, g=(1,1,1,2,2,3), custa='uma peça que ELE forjou, Incomum ou melhor, deixada na raiz ou na pedra; 1 bloco; 1 por ermo por estação',
  faz='volta em 7 a 15 dias. O mato leva a peça e (a) desfaz até g estragos dele ali: boca fechada, espécie que desceu, planta arrancada (o teto volta a 1), ou (b) deixa matéria que SAI do veio ou da coleta do ermo, até a categoria da peça e metade do valor dela', feia='a peça ficou, enferrujada até a raiz: −1 de categoria',
  defeito='1 em 6: quem levou foi gente. A peça volta na mão de um salteador, com o seu sinal', resposta='ermo sem veio nem coleta não tem com que pagar; peça roubada, ou de outra mão, ele recusa', quer='druida; viúva de lenhador; goblin', se_ve='uma ferradura na raiz, sem ninguém explicar', porta=dict(mestre='velho de povoado de mata', heranca='de quem vivia do mato')),
}
VIAJAR = {
'diz_errado': dict(nome='Dizer Aonde Não Vai', ess='sorte', arma='boato', cobra=None, cam='comércio', atr='Astúcia', contra=27, g=(0,1,2,3,4,6), custa='1 bloco, na taverna ou a uma pessoa com nome, antes de sair',
  faz='planta um destino (g soma). Quem o espera (desafeto pronto, ladrão de cobiça, cobrador, rival) vai para a estrada errada: não aparece nesta viagem. Arma boato naquela estrada, até o fim dela. Não havendo ninguém, a tela NÃO diz', feia='acreditaram no contrário: quem espera está na estrada certa, avisado',
  defeito='quem ouviu e descobre: farpa `mentira`. E a primeira pessoa com nome que passar pela estrada falsa em 7 dias leva o encontro que era seu', resposta='quem gosta de você (opinião 4+) percebe, e pergunta; estrada com os seus marcos', quer='contrabandista; noiva em fuga; capitão', se_ve='despede-se de três pessoas com três destinos', porta=dict(mestre='bardo ou ladino', feito='escapar de quem o esperava', sofrer='esperar em vão por alguém')),
'espera_curva': dict(nome='Esperar na Curva', ess='espinho', arma='silêncio (se escolhe falar)', cobra='boato! ou isca! ou ceva!', cam='caça', atr='Agilidade', contra=29, g=(0,1,2,3,4,6), custa='2 blocos parado (com isca, nenhum); com boato, é na estrada FALSA que se espera',
  faz='g soma. Quem foi atrás de você (ou o bicho que veio comer) chega, e você o vê primeiro. Escolha: ATACAR (perde o primeiro turno), FALAR (arma silêncio com ele: ele diz quem o mandou ou responde uma pergunta, e só depois põe a mão na arma), ou DEIXAR PASSAR e seguir até quem o mandou', feia='ele esperava na curva antes',
  defeito='não vindo ninguém, foram-se os blocos e a deixa. Atacar quem ainda não fez nada é emboscada: crime onde há guarda, e a vila conta assim', resposta='cão, gralha ou batedor na frente: contra +6', quer='guarda; desafeto (ele faz com você)', se_ve='senta de costas para a estrada, e ouve', porta=dict(sofrer='uma emboscada, e viver', mestre='caçador', quase='cair numa')),
'dois_fogos': dict(nome='Dois Fogos', ess='fogo', arma='isca', cobra=None, cam='caça', atr=None, contra=None, g=(1.5,1.4,1.3,1.2,1.1,1.0), custa='2 de madeira:0 ao acampar',
  faz='sem dado. Acende um fogo longe e dorme sem nenhum. O encontro da noite vai ao fogo falso: você o vê primeiro, e pode sair sem teste, falar, ou cobrar na curva. Arma isca, só esta noite', feia='-',
  defeito='o fogo se vê de longe: a chance de encontro da noite × g. Dormiu frio: a noite não tira cansaço; na neve não se faz. E quem vinha pedir abrigo também acha o fogo vazio', resposta='o que caça pelo cheiro e o morto que anda não olham fogo: vêm a você', quer='mercador só; tropa; a mulher que viaja com criança', se_ve='um fogo longe da estrada, e ninguém junto dele', porta=dict(quase='assaltado dormindo', mestre='mercador de estrada ou soldado')),
'troca_rastro': dict(nome='Trocar o Rastro', ess='vento', arma=None, cobra='ceva (melhor), ou nada', cam='caça', atr='Astúcia', contra=27, g=(2,2,3,3,4,5), custa='1 bloco na estrada; só com alguém atrás (fugiu, desafeto, carga de cobiça)',
  faz='por g blocos, quem vem atrás segue outro, e você escolhe QUEM: a sua ceva naquele ermo (eles acham o bicho comendo, e a perseguição acaba), um bicho qualquer (3 de comida), ou o próximo que vier (de graça)', feia='seguem os dois',
  defeito='o próximo que vier tem nome: em 3 dias alguém que faz aquela estrada perde metade da bolsa para o bando, ou se fere; se souberem, farpa `outro_lado`', resposta='faro (cão, lobo, goblin): só água ou neve caindo corta', quer='fugido; caçador furtivo', se_ve='atravessa o rebanho dos outros sem precisar', porta=dict(feito='fugir duas vezes na mesma viagem', mestre='caçador')),
'paga_noticia': dict(nome='Pagar com Notícia', ess='veneno', arma='conhecido (chão)', cobra='tapado (vale 2 pedágios)', cam='comércio', atr='Carisma', contra=25, g=(50,60,70,80,90,100), custa='uma coisa VERDADEIRA que você sabe, dita ao bando',
  faz='abate g% do pedágio. O que você disse acontece em 7 dias: a caravana é assaltada, a casa sem guarda é roubada, o veio dito é cavado. Arma conhecido naquela estrada, 60 dias: o bando fala antes, e você pode cobrar UMA coisa (escolta de um trecho, um nome, uma peça de volta). Com tapado, arma também boato naquele ermo, 7 dias: você sabe onde eles vão estar', feia='já sabiam: pedágio inteiro e mais metade',
  defeito='você virou quem conta. Se a guarda pega um deles, o seu nome sai 1 vez em 4 (crime; farpa em quem perdeu). Mentir passa hoje: na mesma estrada, em 60 dias, taxa × 3 e sem conversa', resposta='bando sem prata não quer notícia, quer pão; desafeto não negocia', quer='o bando; a guarda; o mercador de quem você sabe a carga', se_ve='o bando já sabe o que vai na carga', porta=dict(sofrer='ser a notícia de outro', feito='pagar 3 pedágios', mestre='mercador ou taverneiro')),
'crava_marco': dict(nome='Cravar os Marcos', ess='terra', arma=None, cobra=None, cam='coleta', atr=None, contra=None, g=(1,1,2,2,3,3), custa='1 de metal:0 por bloco da estrada, e a viagem leva 1 bloco a mais, uma vez',
  faz='sem dado, e fica (`marcos={de,dia}` na estrada). Ferro com o seu sinal nas encruzilhadas: neblina, neve e noite não somam mais bloco ali para NINGUÉM; você foge ali com +g; e a cada 30 dias uma notícia daquela ponta chega a você no dia certo', feia='-',
  defeito='o seu sinal diz por onde você anda: `diz_errado` e `troca_rastro` não valem nessa estrada, e o desafeto o acha nela. Mais gente passa: em 60 dias, o bando ganha 1', resposta='quem quer a estrada morta arranca: 2 blocos, e 1 em 3 de ser visto', quer='mercador; rei com exército; salteador', se_ve='conta em voz baixa, na estrada, e falta um', porta=dict(feito='10 viagens na mesma estrada', mestre='anão ou pedreiro', livro='um roteiro de tropeiro')),
}
FALAR = {
'cala_espera': dict(nome='Deixar o Silêncio Trabalhar', ess='silêncio', arma='silêncio', cobra=None, cam='comércio', atr='Vontade', contra='25 + metade do bônus de Vontade dele', g=(0,1,2,3,4,6), custa='1 bloco à frente da pessoa, sem pedir nada',
  faz='g soma. Ele fala primeiro: diz o que quer de você, ou o preço que cobraria pelo que você ainda não pediu (a tela mostra o do "ganha com um preço" antes do pedido). Arma silêncio com ele, até o fim do bloco seguinte', feia='ele se ofende e fecha a conversa do dia',
  defeito='falhou, quem fala primeiro é você: o pedido de hoje leva −2. Entre anões e na guarda, calar é resposta: conta como "não"', resposta='Vontade igual ou maior que a sua; criança; quem está de luto', quer='mercador; confessor; juiz', se_ve='olha a peça e não diz nada', porta=dict(sofrer='perder dinheiro para um calado', mestre='mercador de mão 4')),
'verdade_troca': dict(nome='Uma Verdade por Outra', ess='luz', arma=None, cobra='silêncio (sem ela, há dado)', cam='comércio', atr='Empatia', contra=31, g=(1,1,2,2,3,3), custa='uma coisa verdadeira SUA, que ele não sabia; cada uma serve uma vez por pessoa',
  faz='ele responde uma pergunta com verdade. g diz até onde: 1, de outra gente ou lugar; 2, dele mesmo; 3, o que ele esconde (com o preço de tocar no que esconde, 14). Pode dizer "isso não" uma vez, e você troca a pergunta', feia='ele conta a sua a quem não devia, hoje',
  defeito='a sua verdade fica com ele (`dito`): vira boato, vira prova contra você (1 em 6 por mês), ou vira carinho, se ele gosta de você', resposta='quem mente por ofício dá meia verdade, e a tela diz "respondeu depressa demais"', quer='bardo; espião; quem está só', se_ve='conta uma culpa pequena, e espera', porta=dict(feito='contar uma verdade que lhe custou', mestre='bardo ou sacerdote')),
'poe_obra': dict(nome='Pôr a Obra na Mesa', ess='peso', arma=None, cobra='silêncio (dobra)', cam='forja', atr=None, contra=None, g=(2,3,4,5,6,6), custa='uma peça que ELE forjou, sobre a mesa, à vista de quem estiver',
  faz='no próximo pedido deste bloco a obra fala por ele: +2 por categoria dela acima da melhor peça que a pessoa tem (+4 com silêncio), até g. É a fala de quem não sabe falar', feia='(a do pedido) a peça tem um defeito, e quem o acha é ele: −4 de opinião, e a mesa inteira ouviu',
  defeito='no "ganha com um preço", o preço que ele pede é A PEÇA. Cada peça serve uma vez por pessoa. Se é Rara ou melhor, cobiça +1', resposta='outro ferreiro na sala aponta a falha: −4 (o que gosta de você, cala)', quer='nobre; ladrão; o rival que mede', se_ve='põe a peça na mesa e olha para o chão', porta=dict(feito='vender uma peça a quem não queria comprar', mestre='ferreiro de mão 6')),
'testemunha': dict(nome='Chamar Testemunha', ess='elo', arma=None, cobra='um "sim" ou promessa de hoje!', cam='comércio', atr=None, contra=None, g=(1,2,3,5,8,99), custa='1 bloco; um terceiro com papel (sacerdote, escriba, guarda, taverneiro, ancião) presente, e um favor devido a ele (14)',
  faz='sem dado. O combinado passa a ter olhos: enquanto a testemunha viver ali, o outro não falta com a palavra, e g pessoas do lugar sabem', feia='-',
  defeito='prende os dois: faltando VOCÊ, a farpa `palavra` nasce com peso 5 e as g pessoas perdem 2 de opinião. E o combinado deixou de ser segredo', resposta='a testemunha morre, muda ou se vende; negócio proibido no reino, ela denuncia', quer='quem empresta; pai de noiva; quem já foi enganado', se_ve='molha a pena antes de perguntarem', porta=dict(sofrer='ser enganado num combinado', mestre='escriba ou sacerdote', livro='um formulário de cartório')),
'pede_muito': dict(nome='Pedir para Ouvir Não', ess='vazio', arma='não', cobra=None, cam='comércio', atr='Carisma', contra='o do pedido grande', g=(2,3,4,5,6,6), custa='o pedido de hoje, dois degraus acima do que você quer',
  faz='rola o pedido grande, de verdade. "Não": arma não com ele, 2 dias, e o pedido menor leva +g, mesmo hoje. "Sim": é seu, e agora você deve um favor DO MESMO TAMANHO, com prazo de 30 dias', feia='ofendeu: nada se pede ali por 7 dias',
  defeito='1 vez por pessoa a cada 30 dias; na segunda ele já ri. Quem ouviu passa a achá-lo ganancioso: −1 em um presente', resposta='mão 4 em comércio percebe: o pedido menor leva −4', quer='filho de nobre; emissário', se_ve='pede a taverna inteira para ganhar uma cadeira', porta=dict(sofrer='ceder o pequeno depois de negar o grande', mestre='taverneiro ou mercador', feito='ouvir 5 nãos')),
'levanta_vai': dict(nome='Levantar e Ir Embora', ess='gelo', arma=None, cobra='não! ou um "ganha com um preço" de agora!', cam='comércio', atr=None, contra=None, g=(35,45,55,62,70,75), custa='larga o que estava na mão',
  faz='não aceita o preço. Em 1 a 3 dias, com g% (rolado na hora, guardado ao Mestre), ele vem atrás e aceita por metade; se não, a porta fecha 30 dias', feia='-',
  defeito='o que você quis fica à venda esses dias, e outro pode levar; se era urgente para alguém, farpa `esperou`', resposta='há outro do mesmo papel no lugar, ou você tem prazo correndo e ele sabe: g pela metade', quer='mestre de guilda; herdeiro', se_ve='ele agradece, e já está na porta', porta=dict(feito='recusar dinheiro de que precisava', mestre='mercador')),
}

# Pedir para Ouvir Não, a dívida por tamanho do favor: (cansaço, sono e fome do dia de braço; a lembrança de quem não foi pago)
DEVO = dict(grande=(6, 3, 3, -2), absurdo=(8, 4, 4, -3))      # (variedade)

DEIXAS = {   # deixa: (onde mora, quanto dura em blocos ou None = a viagem / g dias, quem arma, quem cobra)
 'escuta': ('cabeça', 12, ('bate_escuta', 'segue_cava'), ('arranca_uma', 'tapa_boca')),
 'rumo': ('cabeça', 60, ('le_agua',), ('bate_escuta',)),
 'boato': ('cabeça', 28, ('diz_errado', 'paga_noticia'), ('espera_curva',)),
 'isca': ('cabeça', 4, ('dois_fogos',), ('espera_curva',)),
 'vivo': ('cabeça', 28, ('tira_vivo',), ('nasce_cru',)),
 'silêncio': ('cabeça', 1, ('cala_espera', 'espera_curva'), ('verdade_troca', 'poe_obra')),
 'não': ('cabeça', 8, ('pede_muito',), ('pede_muito', 'levanta_vai')),
 'ceva': ('chão', None, ('ceva',), ('tira_vivo', 'espera_curva', 'troca_rastro')),
 'tapado': ('chão', None, ('tapa_boca',), ('paga_noticia',)),
 'conhecido': ('chão', 240, ('paga_noticia',), ('viagem.encontro',)),
}
# Mudar de Ideia (CORTA): a arma e as armas da mesma família que pedem MENOS matéria (conferida contra tabelas_oficio.MATERIA_ARMA na prova)
CORTA = {'montante': ('espada', 'adaga'), 'espada': ('adaga',), 'alabarda': ('machado', 'lança'), 'machado': ('adaga',), 'lança': ('adaga',), 'malho': ('martelo', 'maça'), 'martelo': ('adaga',), 'maça': ('adaga',)}
CORTA_VERBO = 'corta'
# Tirar sem Matar: a parte que cresce de novo, por espécie (lista fechada: pelo vira couro comum)
CRESCE = {'surucucu': 'leite-de-surucucu', 'aranha': 'seda-surda', 'grifo': 'cálamo-de-grifo', 'lobo': 'couro:0', 'urso': 'couro:0', 'javali': 'couro:0', 'cervo': 'couro:0', 'pantera': 'couro:0', 'harpia': 'couro:0'}
AGUA_HABITAT = ('brejo', 'serra', 'gruta', 'caverna', 'rio', 'lago', 'mar', 'costa')
TESTEMUNHAS = ('sacerdote', 'sacerdotisa', 'escriba', 'guarda', 'taverneiro', 'taverneira', 'ancião', 'anciã')
QUEBRA_A_CADA = 91
# o que uma peça sabe calar (Quebrar para Ler, Forjar Contra): só o que age do golpe que entrou para a frente. Antes do dado (Crítico, Certeira, Perfura) ou na peça de quem se defende, não há golpe a calar
CALA_GOLPE = ('gume', 'cacadora', 'vampira', 'sangria', 'aturdir', 'medo', 'derruba', 'expoe', 'escancara', 'amolece', 'brasa', 'atar', 'golpe_do_fim')
CALA_DEPOIS = ('segundo_golpe', 'ceifadora', 'varredura', 'tempestade')      # os golpes que o golpe puxa
TETO_PEDIDO = 6          # o que a área 8 inteira soma (ou tira) num pedido

# ---------- A TELA : (o que faz, o que cobra, o que responde), só o que o motor cumpre. Os textos de `faz`/`defeito`/`resposta` acima são do desenho e não vão à tela ----------
TELA = {
 'quebra_ler': ('Quebra na bancada uma peça sua, feita por outro, Incomum ou melhor: volta metade da matéria. Antes do dado, escolhe aprender a mão de quem a fez, ou como calar uma coisa dela. Uma vez a cada 7 dias.',
                'A peça some, dê certo ou não; quem a fez pode ficar sabendo e levar a mal. Falha feia: ferida, e nada volta.', 'Peça com núcleo não se quebra. Quem fica sabendo muda o jeito, e o que se leu da mão dele envelhece.'),
 'sei_onde': ('Na luta, contra peça de uma mão que você leu: o golpe mira o ponto fraco. Armadura racha, escudo protege menos, arma bate menos. Uma vez por luta.',
              'O golpe faz metade do dano, e a peça dele se gasta.', 'Peça de mão que você nunca leu.'),
 'forja_contra': ('Numa obra aberta (arma, armadura ou escudo, Incomum ou melhor): a peça nasce sabendo calar, nas primeiras vezes de cada luta, uma coisa que você leu.',
                  'Gasta a página lida e um efeito da peça; e ela não pode ser crua também.', 'Bater com outra coisa.'),
 'ouve_ferro': ('Faltando o último bloco da obra, rola agora o dado de uma parte e o deixa escrito.',
                'O que se ouviu não se troca; ouvindo uma parte só, a outra esfria (-2).', 'Há metal que não fala.'),
 'muda_forma': ('Com um dado já ouvido: cortar (vira peça que pede menos matéria, e a sobra melhora a Matéria) ou, com dado de 15 ou mais, crescer (mais matéria e mais blocos, e o teto sobe um).',
                'Custa 2 blocos. Quem encomendou quer a peça que pediu. Crescendo sem alcançar, a peça nasce bem abaixo.', 'Obra com núcleo não se corta.'),
 'nasce_cru': ('A peça nasce com um efeito a menos, por dar, e espera a têmpera; o que ela beber puxa o sorteio. Com matéria de bicho que segue vivo, já nasce bebida.',
               'Crua, bate e protege 10% menos. Vencido o prazo, o efeito sai no sorteio comum.', 'Derrubar quem a leva antes que ela beba.'),
 'tempera_luta': ('Na luta, com a peça crua, colado a algo forte (fogo, gelo, sangue, peçonha, bicho de essência, chefe): ela bebe, e o efeito sai quando a luta acaba. Uma vez por luta.',
                  'Duas ações, e você fica aberto.', 'Derrubar quem se expôs.'),
 'leva_brasa': ('Leva fogo de uma forja numa panela. Um uso só: acender uma obra fora de casa, temperar uma peça crua, ou atirá-lo na luta.',
                'Come 1 de carvão por dia e tem prazo.', 'Fogo se apaga com o tempo; na luta é um tiro só.'),
 'bate_escuta': ('Bate na pedra e ouve os veios que há ali e ainda não se viram. Não havendo, ela soa oca.',
                 'A pancada anda: o que mora perto pode ouvir. Falha feia traz o bicho.', 'Veio tapado soa oco.'),
 'arranca_uma': ('Num veio que ele escutou: tira duas unidades num teste só, mais difícil. Escora de madeira alivia.',
                 'Falhando, as duas se perdem; falha feia sem duas escoras fecha a boca e fere.', 'Planta e matéria viva não se arrancam.'),
 'tapa_boca': ('Num veio que ele escutou: esconde-o por um tempo; ninguém mais o colhe, e soa oco.',
               'Gasta madeira ou pedra. Falha feia vira notícia com o lugar certo.', 'Quem olha o musgo nota a tampa e a abre; a cada 7 dias alguém pode achá-la e tirar primeiro.'),
 'le_agua': ('Perto de água corrente: ela aponta um ermo vizinho onde há veio. Uma vez por estação em cada água.',
             'Falhando, aponta o lugar errado, e a tela não diz. No inverno não fala.', 'Gente que mexe no ermo de onde ela vem, e a turva.'),
 'segue_cava': ('Passa o dia atrás de alguém daqui e vê de onde ele tira e quanto resta.',
                'Custa o dia. Quem percebe leva você ao lugar errado, e a tela não diz.', 'Quem não cava não mostra nada.'),
 'ceva': ('Deixa comida ou sal no ermo para uma espécie: de depois de amanhã em diante, quem voltar a encontra sem rastrear e a vê primeiro.',
          'Gasta a comida ou o sal. Falha feia traz outra coisa.', 'Bicho que não vive ali não vem.'),
 'tira_vivo': ('De um bicho cevado, tira sem luta uma parte que cresce de novo.',
               'Falhando, o bicho vem para cima, e ali não aceita a sua mão por 30 dias.', 'Bando é mais difícil.'),
 'paga_mato': ('Deixa no ermo uma peça que você forjou; dias depois o mato se refaz um pouco; se nada ali pede conserto, deixa matéria à espera da sua próxima ida.',
               'A peça não volta. Falha feia a devolve enferrujada.', 'Ermo sem veio nem coleta não tem com que pagar.'),
 'diz_errado': ('Antes de sair, diz na praça um destino: indo por outra estrada, quem o persegue não o acha.',
                'Falha feia: quem persegue o vê primeiro. A tela não diz se havia alguém.', 'Quem não o persegue não se importa.'),
 'espera_curva': ('Com um motivo para alguém chegar (um boato seu, um fogo falso ou uma ceva), espera escondido e tenta ver primeiro.',
                  'Não vindo ninguém, foram-se os blocos.', 'Falhando no teste, é ele quem vê primeiro.'),
 'dois_fogos': ('Acende um fogo longe e dorme sem nenhum: o encontro da noite vai ao fogo falso, e você o vê primeiro.',
                'Gasta madeira; a noite não tira cansaço, e o fogo pode chamar mais gente.', 'Morto que anda não olha fogo.'),
 'troca_rastro': ('Por alguns blocos, quem vem atrás de você nesta estrada segue outro.',
                  'Escolhendo o próximo que passar, ele paga por você. Falha feia: ficam dois rastros.', 'Nos seus próprios marcos não vale.'),
 'paga_noticia': ('A um bando que pede pedágio, paga parte com notícia de um veio que você conhece; por 60 dias o mesmo desconto vale naquela estrada.',
                  'O veio dito é cavado em 7 dias. Falha feia encarece o pedágio.', 'Desafeto não negocia.'),
 'crava_marco': ('Crava ferro com o seu sinal na estrada: ali você foge melhor, enquanto ninguém o arrancar.',
                 'Gasta 1 de metal por bloco da estrada, e ali não se troca o rastro.', 'Quem arrancar os marcos.'),
 'cala_espera': ('Cala diante de alguém até ele falar primeiro, e dizer o que quer.',
                 'Falhando, o seu pedido de hoje fica mais difícil; falha feia encerra a conversa.', 'Criança e gente de luto.'),
 'verdade_troca': ('Conta uma verdade sua e recebe uma resposta verdadeira.',
                   'A sua verdade fica com ele, e pode virar boato.', 'Ele pode negar uma pergunta.'),
 'poe_obra': ('Põe na mesa uma obra sua, melhor que o que a pessoa tem: o próximo pedido fica mais fácil.',
              'Se ele aceitar com um preço, o preço é a peça. Cada peça só impressiona a pessoa uma vez.', 'Quem tem coisa igual ou melhor.'),
 'testemunha': ('Depois de um sim de hoje, chama alguém de ofício respeitado para ouvir o combinado: enquanto viver ali, o outro cumpre.',
                'Prende os dois, e o combinado deixa de ser segredo.', 'A testemunha que morre.'),
 'pede_muito': ('Pede muito mais do que quer; levando o não, o pedido menor fica mais fácil.',
                'Se vier um sim, você fica devendo um favor do mesmo tamanho. Uma vez a cada 30 dias por pessoa.', 'Quem se ofende.'),
 'levanta_vai': ('Depois de um não, ou de um preço que não aceita, agradece e sai: em alguns dias ele pode vir atrás e aceitar por metade.',
                 'Se não vier, aquela porta fica fechada por um mês.', 'Havendo outro do mesmo ofício ali, a chance cai pela metade.'),
}

NUM = dict(
 quebra_ler=lambda g, n: f"+{n[g]} no teste", sei_onde=lambda g, n: f"+{n['acerto'][g]} no acerto", forja_contra=lambda g, n: f"cala {n[g]} vez(es) por luta",
 ouve_ferro=lambda g, n: 'ouve as duas partes' if n[g] >= 2 else 'ouve uma parte', muda_forma=lambda g, n: f"+{n['sobra'][g]} por unidade que sobra, até +{n['max'][g]}",
 nasce_cru=lambda g, n: f"espera até {n[g]} dias", tempera_luta=lambda g, n: f"força da têmpera {n[g]}", leva_brasa=lambda g, n: f"dura {n[g]} dias",
 bate_escuta=lambda g, n: f"até {n[g]} veio(s) de cada vez", arranca_uma=lambda g, n: f"+{n[g]} no número", tapa_boca=lambda g, n: f"tapado por {n[g]} dias", le_agua=lambda g, n: f"até {n[g]} passo(s)",
 segue_cava=lambda g, n: f"+{n[g]} no teste", ceva=lambda g, n: f"até o {n[g]}º dia", tira_vivo=lambda g, n: f"+{n[g]} no teste", paga_mato=lambda g, n: f"desfaz até {n[g]} estrago(s), ou deixa até {n[g]} de matéria",
 diz_errado=lambda g, n: f"+{n[g]} no teste", espera_curva=lambda g, n: f"+{n[g]} no teste", dois_fogos=lambda g, n: f"chance de encontro da noite x{n[g]}", troca_rastro=lambda g, n: f"por {n[g]} blocos",
 paga_noticia=lambda g, n: f"abate {n[g]}% do pedágio", crava_marco=lambda g, n: f"+{n[g]} na fuga", cala_espera=lambda g, n: f"+{n[g]} no teste",
 verdade_troca=lambda g, n: {1: 'responde sobre outros', 2: 'responde até sobre ele', 3: 'responde até o que esconde'}[n[g]], poe_obra=lambda g, n: f"até +{n[g]} no pedido",
 testemunha=lambda g, n: f"{n[g]} pessoa(s) ficam sabendo" if n[g] < 99 else 'o lugar inteiro fica sabendo', pede_muito=lambda g, n: f"o pedido menor leva +{n[g]}", levanta_vai=lambda g, n: f"{n[g]} em 100 de ele vir atrás")
