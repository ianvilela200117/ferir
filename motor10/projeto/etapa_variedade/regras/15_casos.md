# 15c. OS CASOS, A MARCA DO MESTRE, QUEM PAGA (`casos.py`, `tabelas_casos.py`, chamados por `tramas.py`; prova: `provas_casos.py`)

**Em uma linha:** o mundo tem mistérios que andam com ou sem você; dá para esperar a verdade ou apostar nela; e alguns dos seus inimigos têm alguém atrás que lhes paga.

## Os casos
1. **Um caso chega como uma linha na rua**, junto com o que todo mundo conclui, e que pode estar errado. A partir daí há quatro pistas, de quatro fontes diferentes (bicho, matéria, gente, lugar, peça, papel, rua). **Três bastam.** Perder uma, porque quem sabia morreu, não tranca nada.
2. **O ritmo.** Até 2 casos acordados. O primeiro, duas semanas depois da entrada; os quatro seguintes, 40, 60, 90 e 182 dias depois do anterior; daí em diante, um a cada 182. Uma pista por semana, contadas todas (a que não coube fica feita, e chega na semana seguinte), e uma virada a cada 28 dias.
3. **Como a pista chega.** `viu` (ele esteve lá, olhou, tem a peça), `soube` (alguém contou, ou leu) ou `dizem` (a rua trouxe). Com `dizem` ela conta para a virada, mas **não serve para dizer nem para juntar** até ele a conferir: ir ao lugar dela, ou falar com quem sabe.
4. **28 dias sem pista nova**, com ele a duas estradas ou menos do lugar: a rua traz a próxima, como `dizem`. Só uma por conferir de cada vez, em cada caso; a pista que já não tem como chegar (morto, bicho que não existe, estação que ainda demora) a rua traz de qualquer jeito.

| Comando (`python3 tramas.py ...`) | O que custa | O que faz |
|---|---|---|
| `ver [CASO]` | nada | o que ele sabe, o que falta ("?") e onde talvez se saiba |
| `olha` | 1 bloco, leve | Percepção contra 24, com a Inteligência por cima, no lugar onde ele está. Falhou por até 4: acha, mas como `dizem`. Uma vez por dia e lugar |
| `mostra CASO N PESSOA` | nada; uma pessoa por dia | se é ela que sabe, abre a pista. Se não é, diz quem procuraria. E **fica sabendo** |
| `diz CASO [LETRA a=PESSOA]` | uma vez por caso | com 2 pistas conferidas: três suspeitas (gente, bicho, coisa), e ele aposta numa. Letra sem `a=` é recusada, e a tela diz quem está ali |
| `junta CASO N CASO N` | 1 bloco | duas pistas de histórias diferentes, lado a lado. Se o detalhe é o mesmo, abre alguma coisa. Se não é, a cabeça só volta a isso em 7 dias. A tela nunca diz se há o que juntar |
| `decide CASO LETRA [peca=ID]` | o que o rumo cobra | na conta: 2 ou 3 rumos, com o preço e quem perde na tela. O que vem depois é "?" |

5. **Dizer certo:** a verdade sai já, e o rumo cobra a metade (prata, dívida, matéria, comida, trabalho, dias fora, preço, semanas de um peso, mágoa). A tela escreve o que se paga de verdade, com o que seria ao lado ("80 de prata (seriam 160)"), só nos rumos em que alguma dessas coisas existe; nos outros, o ganho é o tempo e o que a linha diz. Quem ouviu passa a apostar nele. **Dizer errado:** se era gente, a pessoa acusada fica sabendo em até 7 dias, e guarda a vergonha; se era bicho ou coisa, a rua vai atrás do alvo errado e o caso anda sozinho um passo. Nos dois, 14 dias sem pista nova. O "seriam" vem na mesma unidade do que se paga ("4 blocos (seriam 9)"). Onde um comando pede PESSOA, serve o nome que a tela mostra ou o id.
6. **A quem se diz importa.** Capitão ou guarda vigia o suspeito por 14 dias, certo ou errado. Rival a quem se disse certo corre na frente em 14 dias (1 em 3 de fechar). Quem o ama guarda. Escriba escreve, e o que está escrito não se desdiz.
7. **A conta:** 28 dias para decidir. A dívida que um rumo deixa sai escrita na tela (quanto, a quem, até quando): é dívida de Belogar, sem juro, 182 dias, e paga-se como as outras (`tramas.py paga`). **O que a linha "Cobra" diz, o rumo tira:** a obra que ele leva é uma peça feita por você, na sua mão, da categoria pedida, e não volta (a mais barata que serve, e a tela diz qual; `peca=ID` escolhe outra; a que está de penhor não vale; para um lugar, arma, armadura e escudo não servem); numa troca, os dois no mesmo lugar, e a outra peça vem na hora; a matéria sai da carga. Sem a coisa, o rumo não se cumpre. Um rumo pode pedir coisa que ainda falta (a tela diz o quê) ou dar só para uma vez: a coisa gasta num caso fecha o rumo igual do outro por 364 dias, e quem ficou sem ela lembra (−2).
   **O que um rumo deixa correndo tem dia para cair e dia para acabar.** O peso que se paga por semana sai da carga (sem o que ele pede, aceita sal; sem os dois, morde 5 da durabilidade da arma na mão). A noite prometida por mês vale se o dia virar com você no lugar, em qualquer noite daqueles 28 dias; a tela lembra na última semana, e a noite que faltou custa 2 de sono. O silêncio tem quem pergunte: duas semanas depois chega à caixa alguém do lugar, com 7 dias para responder. Calar (é o padrão) desgosta quem pergunta; contar o agrada, e quem confiou em você fica com a mágoa do segredo solto.
   Se o que falta é o fim de um bicho, a tela dá o nome do bicho que você já viu e avisa se cada caminho pede um fim diferente; qual, nunca.
8. **Sem você.** Com uma pista só, o caso dorme e pode voltar em 91 dias. Com duas, conta o prazo dele desde a última pista (de 91 a 273 dias): na metade, uma notícia com nome; no fim, 1 em 3 de um rival de nível maior, a até duas estradas, o fechar no nome dele. Senão, acontece o que ia acontecer.

## A marca do mestre
- **Só existe** para quem tem o fio do mestre com o aprendiz que traiu e a camada 3 aberta. O fio não muda: ele diz *quem*; a marca pergunta *o resto*. Corre por fora do limite de dois casos.
- **Sete viradas**, em ordem, com 42 dias ou mais entre uma e outra. Cada uma pede três pistas **e um feito dele** (a porta). Sem o feito, a tela diz só "falta coragem de alguma coisa: ?".
- **Como começa.** A primeira marca aparece onde o mundo a mostrar, e só conta para quem está lá; se nada a mostrar em 182 dias, a rua a traz.
- As duas primeiras se cumprem sozinhas: a 1 ensina a reconhecer aquela mão em qualquer peça e cobra **14 dias de dúvida** (antes de vender obra sua, uma fala bem ouvida na praça, no mesmo dia); a 2 diz onde bater que não seja nele, e cobra que alguém fique sabendo. Da 3 em diante, a tela mostra o preço **antes**, e só se passa com `decide marca passa`.
- **`ouve PESSOA`** (1 bloco, no mesmo lugar, em paz): ouvir o lado dele, sem pergunta que acuse. Não vale depois que correu sangue entre os dois, a não ser com trégua.
- **Três fins**, e cada um fecha os outros dois, para ele e para quem vier depois. Nenhum dá nível, atributo nem prata.
- **Se ele morrer,** a marca passa com as viradas feitas a quem é do sangue ou da bancada; de outra mão, começa do zero.

## Quem paga
1. **Nem todo mal tem dono:** 45 em 100 das frentes de gente (bando, cartel, guilda, trono, guerra, culto) têm alguém atrás. O resto é só ambição. Bicho não tem patrão. A paga sai de verdade da bolsa de quem paga, no sexto dia da semana, e ninguém se arruína por isso: no máximo um vinte avos da bolsa por semana, e nada abaixo de 60 de prata; o resto fica a dever.
2. **Como se sabe:** `olha`, no dia da paga, no lugar de quem recebe; ou a pessoa vencida **e viva**, que conta. Cada vez é uma prova; três bastam para expor. `ver` diz quantas ele tem.
3. **`derruba PESSOA`**, sempre cara a cara (a pessoa no mesmo lugar que ele), e o que vem de cima muda com o jeito:

| Jeito | O que custa | O que quem paga faz |
|---|---|---|
| matar (na luta) | a luta | em 14 dias contrata outro, de nível maior e com pressa: a frente nova já nasce com um passo dado; e fica sabendo um pouco dele |
| `comprar` | 2 vezes a paga, por semana, até 91 dias | espera; no dia em que faltar, a pessoa volta. Enquanto dura, a frente para |
| `expor` | 3 provas, em público, diante de senhor ou capitão | corta a corda: a frente perde 2 passos. Mas agora sabe o nome dele. (Quem prometeu calar por essa pessoa, e a expõe, volta a dever o que o silêncio pagou.) Com prova a menos, a exposição é **dele** |
| `virar` | saber o que pesa à pessoa, e ter feito algo por isso | não percebe. Um aviso no dia, e outro a cada 28 dias, do que vem; **na semana de cada aviso a frente dela não anda**. 1 em 12 por mês de a descobrirem |
| `quitar` | 8 semanas de paga, de uma vez | tem de vir em pessoa, 28 dias depois, para conversar |

4. **O que sabem de você:** nada · um ferreiro · o nome (as lojas do lugar de quem paga cobram 10% a mais, só dele) · **quem você ama**. Neste último, antes de qualquer coisa chega à caixa uma pergunta educada, com 14 dias. Dar a palavra acalma; não dar é o começo da briga, e quem ele ama passa um mês longe, com medo. **Daqui ninguém dele morre.**
5. **A encomenda honesta.** De ano em ano pode chegar uma encomenda boa demais: paga adiantada, prazo largo, nada de ilegal. `mostra oferta 1 PESSOA` pede a alguém que leia o contrato; `decide oferta entrega` leva a peça; `decide oferta rompe` devolve a paga inteira. O que a peça fez, sabe-se depois.

## O mundo usa também
O rival fecha casos no nome dele. Quem paga contrata gente que já vive no mundo. Quando quem paga morre, o cargo herda a paga (senhor, capitão, mestre de guilda) ou a corda fica solta e as frentes dele perdem 2 passos, seja quem for que matou. Um caso acordado põe a pista dele numa missão do quadro do lugar (cumprir a missão dá a pista), e entra na pauta do diretor à frente de uma frente do mesmo peso.

**Onde fica:** `mundo.oculto['tramas/caso/K']`, `tramas/marca/PID`, `tramas/atras/PID`, `tramas/caiu`, `tramas/sabem`, `tramas/oferta`. O que ele leu está no caderno, capítulo OS CASOS.
