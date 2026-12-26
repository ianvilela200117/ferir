# 14b. OS LAÇOS QUE DURAM (`lacos_var.py`, `tabelas_lacos_var.py`; prova: `provas_lacos_var.py`)

**Em uma linha:** o que você faz com alguém fica: a mágoa tem nome e não se paga com prata, o amigo faz favor e um dia pede troco, e ninguém trai do nada.

**O ritmo.** Por semana, no máximo UM ato vindo dos laços toca o personagem, nesta ordem: traição, troco (ou quem vem pagar uma dívida), farpa, prova do amor, rival, mestre. Com 5 pedidos abertos na caixa, nenhum. A letra respondida se cumpre na virada, com o vínculo daquele dia: responder tarde não apaga o que nasceu no meio.

## A farpa
1. **Nasce na virada do dia**, de uma ofensa grave (memória de −3 ou pior): a mão que você armou, a espera em vão, a palavra que faltou, a vergonha em público, a mentira achada, o segredo solto, o serviço ao outro lado, o abandono no perigo, a ausência (56 dias sem ver amigo do peito, cônjuge ou mestre), a coisa tomada, o que era dela e foi para você, o sangue. Força de 2 a 5; até 3 por pessoa.
2. **Enquanto dura**, o rancor não desce de 8 vezes a força dela (presente e conversa não furam esse piso), e todo pedido a essa pessoa leva −4. A mentira que venceu o prazo leva mais −2.
3. **`python3 alma.py repara PESSOA`** mostra três jeitos com o preço de cada um, fora de ordem. Um é o certo: tira a farpa num ato. Um alivia 1 ponto, uma vez. Um piora (−1), fecha 28 dias e ensina o que a pessoa queria. **Três erros fecham a porta:** só uma trégua abre. `repara PESSOA N` faz; o que se faz em cena leva `feito` no fim. O sangue não tem jeito certo.
4. **`descobre PESSOA de=QUEM`** (1 bloco): quem a conhece de perto diz o que ela quer. Sem `de=`, é preciso Empatia 70.
5. **Ninguém tirou:** a cada 28 dias ela aparece (nas três primeiras vezes, na MESA, cada vez com outra frase; a de quem esperou em vão, uma vez só; várias pessoas com a mesma farpa, numa linha só); no prazo dela (de 28 a 182 dias), uma vez, vem a consequência. Tirada, a segunda do mesmo tipo já nasce com 5.

## O amigo e o favor
- **Amigo** (afeto 40): um favor a cada 91 dias. **Do peito** (70): a cada 56. Com farpa, ou devendo troco, nada. `favor PESSOA` diz o que ela pode e o risco que corre.

| Quem | O favor |
|---|---|
| guarda, capitão | patrulha a estrada que você escolher (1 a 3 salteadores a menos); 1 em 8 volta ferido |
| taverneiro | quem perguntou por você, e se um gesto que você viu quer dizer alguma coisa |
| mercador | separa até 4 de um bem por 14 dias, ao preço de hoje (`busca`) |
| ancião, escriba | confirma uma notícia |
| bardo | leva a sua versão de um feito seu, sem cair, por 4 lugares |
| curandeiro, benzedeira | trata sem prata (2 dias de repouso), e por 7 dias quem lhe quer mal não o acha |
| sacerdote | chama alguém ao santuário e faz a sua pergunta (metade das vezes a pessoa se cala; há quem ali nunca se cale); `inocente`, se o Mestre viu que era |
| caçador, lenhador, druida, mineiro | os bichos e o que há para tirar num ermo, hoje |
| ferreiro, coureiro, alquimista | o preparo do ajudante numa obra, sem paga |
| mago, encantador | abre um "?" de uma peça sua |
| ladino | busca uma peça que era sua e saiu da sua mão sem você querer (roubada, tomada, perdida). A que você vendeu, deu (também para tirar uma farpa, ou forjada já para outro), entregou (de encomenda, por dever ou por palavra) ou só guardava para outro, não: a história da peça diz como ela saiu (a que o Mestre passa a outro com `itens.py dono` conta como dada, salvo se ele escreve a perda: a palavra logo depois dos dois pontos, `"roubada na estrada"` (roubada, tomada, furtada, levada, perdida), ou o verbo, `"os salteadores levaram"`, `"perdeu na aposta"`; `"devolveu a peça roubada"` conta como dada); e ter ajustado, gravado ou dado nome a uma peça não a faz sua: 7 dias e mais 2 por estrada; 50%, mais 5% por mão de manha, até 85%. Quem a perde sabe de quem ela era, e desconfia de você (−2) |
| senhor, nobre, mestre de guilda | uma carta: +6 num pedido, uma vez, em 28 dias |
| aventureiro | até 4 dias com você, de graça (precisa saber de arma, caça ou coleta) |
| lavrador, pescador | esconde uma peça por 28 dias; 1 em 10 acham o esconderijo: a peça volta a você, e fica a farpa; se ele morre antes, você a busca, ou a MESA diz onde ficou |
| criança, aprendiz | segue alguém por 3 dias |
| bruxa | o que tiraria uma farpa, de qualquer pessoa |

- **O troco:** de 28 a 91 dias depois, pela caixa: um conserto, companhia, calar uma coisa, ficar do lado dela, um empréstimo (até 20 de prata, 28 dias; 1 em 5 atrasa), receber alguém, a erva. Negar: farpa. De vez em quando um amigo faz um favor que ninguém pediu; negar o troco desse só custa −1.
- **Quem lhe deve** (a vida, 3; uma ajuda sem prata, 2; um favor, 1): `cobra PESSOA` (o favor dela, em qualquer degrau, sem troco, e a dívida acaba), `perdoa PESSOA` (+2), ou deixar que ela venha pagar, aos 91 dias. Cobrar duas vezes a mesma dívida é farpa. Aos 182 dias a dívida da vida azeda: ela o evita, até você lhe pedir alguma coisa.
- **O amigo do peito que morre** deixa um pedido inacabado, a peça que você fez para ele, ou uma dívida com o credor à porta.

## O irmão de escolha
`irmao PESSOA`: afeto 85, nenhuma farpa, e um feito (um salvou o outro, ou guardou um segredo com prejuízo). Até dois. **Na luta, um entra na frente do outro:** se um golpe de arma derrubaria um, e o outro está de pé, solto e a até 2 casas, quem ia cair fica com 1 de vida e o outro leva o golpe inteiro. Uma vez por luta. É uma queda a menos do seu lado, e não uma luta mais fácil de vencer: ninguém bate mais nem defende mais por isso, e a tela não promete outra coisa. Sopro, veneno e feitiço não contam. **A resposta:** prender, derrubar ou afastar o irmão antes. **Cobra:** quem briga com ele pesa −2 nos seus pedidos, e uma vez na vida ele pede o que não se nega (negar: farpa 5, e deixa de ser irmão). Ele não se vende nem trai.

## O amor
**A lei dos vinte:** ninguém com menos de 20 anos, ou sem idade escrita, entra em linha de amor nenhuma. `CORTE_IDADE` é 20 no jogo inteiro.
- Quem vira amigo do peito e é livre como você às vezes passa a querer outra coisa, e não diz: há um gesto. `ama PESSOA sim` abre a corte sem dado; `nao` custa afeto e passa; calar também é resposta: em 91 dias a pessoa vai embora.
- **A mesa posta** (`posta sinal | farpa PESSOA | pedido ID`): em casa, uma vez a cada 28 dias, o cônjuge responde uma coisa.
- **As provas:** no máximo uma por estação, pela caixa. O sim custa, o não custa; o prazo vencido vale "não". **O sim é promessa, e o mundo confere:** ficar em casa são 3 dias seguidos juntos, nos próximos 10; ir morar longe são 14 dias seguidos os dois noutra terra, em até 182; contar o que há entre você e outra pessoa obriga a acertar com ela em 56 dias. Cumprida, ele lembra; faltada, farpa. A arma para o parente nasce ali mesmo, com o seu nome (5 de prata e 3 de metal do lugar), e um dia alguém sai ferido dela; tirá-la da mão dele a tempo evita. Cortejar dois faz um dos dois perguntar.

## O mestre
`mestre PESSOA` (pedido grande; afeto 20; ela sabe mais do que você; um por vez). Cinco degraus: à porta, no banco, na mão, no segredo, passou; 28 dias entre eles, e só se sobe pagando o que ele **cobra**, que nunca é prata (`mestre PESSOA paga`). Banco: 6 blocos de treino no ofício, agora e por estação. Mão: uma obra por mês com ele ao lado (`mao`). Segredo: a chave do ofício. Negar não expulsa: a porta fecha 91 dias. Na primeira obra maior do que a maior dele, perguntam quem ensinou você. Calar é farpa.

## O rival e a trégua
- **O rival:** um só. Aparece do 28º dia em diante e cresce com você (metade da experiência que você ganha, nunca acima de você). Cinco atos, 28 dias entre eles; o que você responde decide se acaba sócio, inimigo, ou uma disputa por ano. Dois dos atos mexem no mundo: ele põe à venda, na sua praça, uma peça do feitio da sua, 20% mais barata, até você responder (qualquer um pode comprá-la); e oferece-se a quem tem um pedido aberto com você. Disputar esse pedido é 50%, dito na opção; perder ou deixar leva o pedido e a paga. Sem peça sua ou sem pedido aberto, o ato espera, e depois de 112 dias fica para trás. (O rival que aprende o seu jeito de lutar ainda NÃO existe: fica para a área 11, a Luta. Nem a tela nem o Mestre o prometem.)
- **`tregua PESSOA`:** com inimigo, ou com quem não ouve mais. Precisa de uma porta: poupá-lo podendo matar; um perigo que quer os dois; alguém dele salvo por você; a ofensa que era mentira de outro; ou ele cansar (três derrotas, ou 60 anos). A tela diz quem vai se magoar, com nome. Dura de 7 a 28 dias; ele pode falhar (5% a 40%, e a tela diz quanto antes de você aceitar), e se vai falhar dá sinal antes. No fim: perdão, jura (só em duas das portas, e nunca com sangue no meio), ou cada um na sua.

## A traição
Trai quem está perto, com um motivo de pé. **Nunca antes de dois sinais que o personagem viu**: um sinal só conta depois que a MESA de um turno o mostrou, por mais dias que o turno tenha. O sinal é uma linha seca, passa na frente das outras linhas dos laços, e gente inocente também tem gestos assim. Leva no máximo uma coisa (metade da prata, um pouco de fama, um passo de frente ou uma peça guardada), nunca mata, nunca tira da mão. Uma por meio ano, no máximo.
- **`sonda PESSOA pergunta`** (1 bloco): quem confia em você conta; os outros, só com um pedido médio ganho (`ganhou` / `perdeu`). Se era inocente, fere (−1). **`segue por=AMIGO`** gasta o favor de criança, aprendiz ou ladino. **`isca`**: uma mentira só para ela; se em 14 dias volta por outra boca, é ela.
- Todo motivo tem uma saída que se faz em cena (o Mestre: `alma.py cumpre PESSOA saida "como foi"`). De 14 a 56 dias depois do ato vem o porquê, e a caixa pergunta: perdoa, entrega ou deixa ir.

## O mundo faz igual
O jurado entra na frente do senhor; em cada lugar com capitão, um guarda anda a um passo dele. Uma vez por estação alguém trai no mundo (capitão e senhor, ou dentro de uma guilda), com dois sinais na rua antes. Uma vez por mês um casal (os dois de 20 anos para cima) se acerta, briga ou se separa. Duas pessoas por semana andam atrás do que querem. De 4 a 6 vezes por ano, um segredo pesado, que alguém já sabe, sai sozinho; o que você prometeu calar, só depois que o calar já rendeu.

## COMO NARRAR
- **A farpa não se anuncia.** Mostre o gesto: ela responde curto, conta as coisas quando você sai. O nome da farpa só na tela de `repara`.
- **Os três jeitos** são ditos como coisas que se podem fazer, com o preço, e nunca com "o certo". Se ele errou, a pessoa diz, na raiva, o que queria.
- **O sinal é uma linha, e a linha não se comenta.** Nem "estranho", nem "você nota que". O jogador que pergunte.
- **O favor tem rosto:** quem faz arrisca. Diga o risco antes.
- **O troco é pequeno e pessoal.** Quem pede está sem graça.
- **A traição tem motivo:** quando o depois chega, a pessoa fala por si, sem pedir desculpa bonita.
- **O irmão na frente:** uma frase para o corpo que entra, uma para o silêncio depois.
