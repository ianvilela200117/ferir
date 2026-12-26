# As matérias de nome no mundo: achar, tirar, casar, fundir, comprar

Texto de regra da área 1, parte 2 (`materiais_mundo.py`, `tabelas_materiais_mundo.py`). O que é segredo (receitas, onde há o quê) está só no arquivo do Mestre. As matérias em si, o trato e o caderno: `01_materiais.md`.

## 1. Achar
- Uma matéria de nome mora num veio: um ermo, uma sala ou um povoado, com tantas unidades. O que tem janela (estação, hora, céu) só se vê e só se tira nela.
- A cada bloco de caça ou de coleta naquele ermo, seja o que for que se busque, e a cada sala nova, rola UM dado, para uma só das matérias dali ainda não vistas: Incomum 1 em 5, Rara 1 em 28, Épica 1 em 50, Única 1 em 90. Da Lendária para cima, só por pista. Quem já conhece a matéria dobra a chance; o anão dobra no metal; nunca passa de 2 em 5.
- O visto vai ao caderno, na página do lugar, pela aparência. A MESA diz até três coisas das vistas ali, o que está aberto primeiro. `materiais.py aqui` mostra todas.
- De casa também se vê: `materiais.py aqui` lista ainda cada ermo vizinho com o que ele já viu lá, `materiais.py aqui ERMO` abre a conta de um, e `caca.py ver` e a linha do ermo na MESA dizem o visto. `materiais.py olha NOME` aceita o que ele só viu no chão, e diz onde. Sempre pelo nome que se digita.
- O metal Incomum e o Raro voltam um a cada 60 e 120 dias, em média. O Épico para cima não volta. A planta volta no prazo dela.
- Os primeiros contatos: na vila, um por vez, alguém traz uma coisa e ensina. Quatro deles ensinam uma matéria pelo nome (chumbo manso, carvalho do raio, ferro do brejo, barrilheira), para a contra-prova ter com que comparar desde cedo. Se quem contaria um deles não está ali, conta-se o seguinte, e aquele fica para outra vila.
- A novidade não se perde: o que a gente traz ou ensina, e o que aconteceu longe dele (a cova que outro achou, a caravana roubada, a peça que descascou ou enferrujou, o que apodreceu ou sumiu da carga), sai na tela do primeiro ato gravado depois, seja qual for o dia, e fica na MESA até o turno seguinte fechar.
- Os vizinhos também tiram: por semana, 12% em cada veio Incomum e 6% em cada Raro, e o que tiram aparece no estoque da vila. Quem poda deixa sempre a última. Em lugar com fome, um em quatro arranca.

## 2. Tirar
`caca.py coletar NOME [ERMO] [escora=N] [arranca] [conta]`. O `conta` mostra a chance e o preparo sem gastar nada; a quem não riscou a matéria, em faixa.
- O que se cavou sem chegar ao teste, e a escora já posta, continuam valendo na mesma saída (no povoado e na sala, enquanto ele não sair dali): três vezes `blocos=1` são um trabalho de três blocos. Na volta, o que ficou em meio se perde. A quem sabe a categoria, os blocos que não chegam a um teste se dizem antes; de casa, a ida que não daria teste nenhum é recusada, e na saída também, quando o que resta não chega.
- Quem está diante do veio de uma matéria que não riscou vê faixas: a chance entre tanto e tanto, os blocos entre tantos e tantos, conforme o que aquilo for. O dado rola escondido, e nenhuma recusa diz quantos blocos faltam: o trabalho anda, e a tela diz que ainda não sai. A quem sabe a categoria, os números vêm inteiros.
- Um teste por unidade: metal e madeira por Força, o resto por Percepção. Contra 40, 45, 52, 62, 71 e 79, da Incomum à Mítica. Blocos por unidade: 1, 1, 2, 3, 4, 4.
- A mão de coleta pedida é 2, 4, 4, 6, 8, 8. Ela não tranca: cada 2 de mão que faltam somam 6 ao número. Mas quem falha com a mão curta estraga uma unidade.
- Preparo: o metal se escora, até três blocos com 1 de madeira cada; a planta tem até três preparos escritos nela. Cada um tira 4 do número. Falhar por 10 ou mais numa planta de perigo faz o perigo acontecer.
- Tirar com a saída já aberta gasta os blocos dela. Com um bicho à frente, primeiro o bicho. Cada bloco sorteia o acaso como na coleta comum, quem foi junto cansa e come da merenda, e só ajuda quem está na saída. Se os blocos que restam não chegam, a quem sabe a categoria a tela diz quantos faltam, e nada se gasta. Acabado o trabalho, a caçada continua como era, com o que sobrou. Numa sala ou num povoado, só passam os blocos do trabalho.
- Podar leva 1, e ela volta. Arrancar leva tudo e mais 1, e ali nunca mais. Druida e benzedeira sentem.
- Do bicho: com a condição da parte cumprida e a mão de caça pedida, sai a matéria além do despojo de sempre. Condição certa e mão curta: a faca rasga, e a tela diz que havia ali um pedaço diferente.
- Tirar uma Épica ou melhor pode virar notícia (1 em 4 por unidade), e a notícia traz gente.

## 3. A ferramenta que fala
Picareta, serrote ou foice feitos de matéria de nome respondem na coleta, pela essência e pelo nível (sussurro, voz, lei). `materiais.py colhe` mostra o que a sua faz. O que é de uma vez por saída ou de uma vez a cada 28 dias se pede: `materiais.py colhe ESSÊNCIA [NOME]`. Nada nasce daí: o que sai desconta do que há no lugar. A tabela é o que o jogo faz hoje, e a tela a diz também antes da forja (`materiais.py olha` e `estuda BEM coleta`). Onde está "espera", a ferramenta desse nível fala como a do nível de baixo, e a tela não promete nada além disso.

| Essência | Sussurro | Voz | Lei |
|---|---|---|---|
| fogo | no ermo, à noite, metade da chance de aparecer bicho | o metal que se tira no inverno sai em qualquer estação | espera |
| gelo | planta e peçonha cruas duram o dobro na carga | uma vez por saída: a parte rara do bicho sai inteira, mesmo com a mão curta | espera |
| raio | dobra a chance de ver sinal de metal (até 2 em 5) | uma vez por saída: um bicho até Incomum à sua frente cai atordoado, e não há luta | metal: 1 bloco a menos por unidade (mínimo 1) |
| terra | conta quantas unidades há em cada veio que você já viu | falhar com a mão curta não estraga unidade nenhuma | uma vez a cada 28 dias: um metal que volta devolve 1 na hora |
| vento | sabe o céu dali por três dias | na serra, tira-se com a Agilidade, se ela for a maior | espera |
| peso | o bloco de metal que falha rende 1 de metal Comum, se há ali | uma vez por saída: tira 2 num bloco, e um bicho dali vem ver o barulho | espera |
| água | o trato que pede água corrente se faz em qualquer lugar | no brejo, o perigo de tirar não acontece | espera |
| sal | nada se estraga na sua carga: nem comida, nem planta crua | espera | espera |
| luz | +4 para achar rastro | uma vez por saída: mostra a armadilha do chão da sala antes de alguém pisar | a hora e a noite da janela não trancam matéria nenhuma |
| sombra | metade dos bichos que apareceriam de surpresa não vê você chegar | uma vez por saída: passa por um guardião que dorme sem o acordar | o que você tira não vira notícia nem cobiça |
| som | uma vez por saída: chama um bicho que mora ali, e ele vem no bloco seguinte de procura | espera | uma vez a cada 28 dias: tira até 3 de um veio de metal num bloco, e a notícia corre, certa |
| silêncio | trabalhar no ermo não chama bicho | uma vez por saída: o perigo de tirar uma planta não acontece | o perigo de tirar não acontece, nem a você nem aos seus |
| vida | a planta que você já viu volta na metade do prazo | espera | uma vez a cada 28 dias: leva tudo de uma planta sem a matar, e ela volta de uma em uma |
| podridão | sabe quem morreu no lugar, e há quantos dias | a planta que você já viu volta em um terço do prazo | espera |
| tempo | sabe o dia em que cada coisa dali volta ou abre | uma vez por saída: tira 1 até 7 dias antes da janela | uma vez a cada 28 dias: tudo o que volta ali, e você já viu, devolve 1 na hora |
| sorte | bloco de metal que falha: 1 em 4 de sair 1 de metal Comum, se há ali | uma vez por saída: a armadilha que ia pegar você emperra | uma vez a cada 28 dias: diga uma matéria do caderno; se há ali, vê-se; se não, sabe o ermo vizinho que a tem |
| passagem | 1 bloco a menos na ida a um ermo (mínimo 1) | desce à masmorra direto para a sala vazia mais funda que você já pisou | espera |
| espinho | em floresta e brejo ninguém pega você de surpresa | uma vez por saída: a luta com um bicho até Raro abre com ele preso por duas rodadas | ladrão nenhum mexe na sua carga sem acordar você |
| vazio | a runa de masmorra não pega você | uma vez por saída: a runa que ia disparar se apaga, e não pega ninguém | runa de masmorra não pega nem você nem os seus |
| elo | cada pessoa que vai junto soma 1 para tirar (até 2) | cada pessoa que vai junto soma 2 para tirar (até 4) | espera |
| veneno | erva e peçonha não o ferem ao tirar | espera | espera |
| sangue | +5 para seguir o sangue do bicho ferido | espera | espera |
| fome | de cada duas refeições suas tiradas da carga, uma não gasta comida | espera | comer da carga não gasta comida, nem a sua nem a de quem vai junto |
| mente | lê o bicho que viu você: se vai investir, e se corre atrás | procurar rastro no escuro não custa nada a mais | uma vez a cada 28 dias: o bicho à sua frente, se não é chefe, ouve um pedido e vai embora |

## 4. O casamento
`oficio.py forjar ... liga=NOME:CAT`. O corpo manda na categoria e no trato. A alma é a segunda matéria, até uma categoria abaixo; da mesma base, toma um terço da matéria. Não se casam três, nem vivo com vivo, nem liga que já tem nome, nem a matéria com a sua outra metade, nem a que ninguém vivo sabe trabalhar. A obra diz não na porta, com o porquê, antes de gastar.
| O par | O que dá | O que cobra |
|---|---|---|
| igual (mão 2) | a alma pode ser até metade da matéria, e no coro a peça conta por duas | o defeito do corpo |
| vizinha (mão 4) | duas vozes, a da alma um nível abaixo; na Incomum e na Rara, onde não há nível abaixo, na luta a alma só fala na rodada par, e vale metade | um efeito a menos, e os dois defeitos, cada um inteiro no que é seu |
| distante (mão 4) | só o corpo fala | quem cobra é a alma |
| oposta (mão 6) | o corpo fala na rodada ímpar e de dia; a alma, na par e no escuro | o defeito de quem fala; crítico dado ou levado gasta 1 a mais |

Vizinha, distante e oposta não aceitam núcleo; e, como do Épico para cima toda obra pede núcleo, esses três casamentos param na Rara. O casamento de iguais vai até onde a obra for.
- O defeito da alma é o dela mesma, com a frase dela, e não um defeito geral. O trato só abranda o do corpo. A alma que cobra se cuida à parte: `materiais.py cuida ITEM~`.
- Antes de pagar, `oficio.py pede ... materia= liga=` diz o casamento a quem conhece as duas, ou já fez a contra-prova do par: a relação, a regra, o preço, o que a alma cobra e a mão pedida. O que ele não sabe leva "?". Na peça pronta também: `materiais.py peca` diz "O que a alma cobra: ?" enquanto ele não souber, e de peça alheia nem o par.
- Quem não conhece o corpo trabalha às cegas, com alma ou sem ela: a peça sai muda dos dois lados, e a alma se gasta. Antes, risca-se cada uma (`materiais.py risca`): sem saber a categoria, a obra não abre, e não gasta nada. A pergunta (`oficio.py pede`) não diz se a categoria serve: manda riscar. Assim ninguém descobre a categoria de graça, perguntando.
- A vizinha custa um lugar de efeito. O teto da categoria não muda.

## 5. O cadinho
`materiais.py cadinho CORPO ALMA GESTO [pares=1..3] [com=PID]`: um bloco de oficina; por par, 1 de cada. Dois pares dão três unidades de uma matéria nova.
- O gesto é um por tentativa: carvão, sal, água benta, sangue, noite, céu, sozinho, a dois.
- Ele sempre responde. Par sem receita: a tela diz a relação das duas, que vai ao caderno, e metade volta. Par certo e gesto errado: a escória abre em flor e diz de que grupo é o gesto que faltou.
- As duas têm de estar riscadas (ou conhecidas): antes disso o cadinho não acende, e não diz nem que mão pedem.
- A mão de forja pedida é 2, 4, 6, 6, 8, da Incomum à Lendária, pela matéria mais alta das duas. A recusa é a mesma para o par que dá liga e para o que não dá.
- O dado: a conta da oficina contra 28 e mais 6 por categoria. Falhar por até 4 perde um par; por mais, perde tudo, e há acidente. A receita certa se aprende mesmo que o dado falhe.
- `materiais.py ensina PID LIGA [PREÇO]` passa a receita. Receita que muita gente sabe chega à feira.

## 6. As 14 ligas
Cada uma tem uma virtude, um defeito e um jeito de se responder a ela; a tela da peça os diz quando se conhecem. Na luta, a ordem de quem joga:
- latão de pregoeiro: `pregoar` (1 ação, uma vez por luta);
- aço de trégua: `fincar` (o turno todo) e `arrancar`;
- amieiro de parteira: `partejar NOME`;
- fisgado por aço anzol: `cortar a linha` (1 ação; nesta luta a linha não pega mais em quem a cortou).

O bronze tardio devolve 40% do dano na casa do alvo, no começo da rodada seguinte, em quem estiver nela. O osso de fogueira queima o que você carrega em vez de Mana. O couro de defunto faz os mortos passarem por você até você ferir. O aço de neblina solta névoa.
A trégua: quem a fincou, ou um dos seus, e fere primeiro, perde a obediência daquela arma para sempre. Se foi o outro lado que quebrou, a arma continua dele.
O bronze tardio, medido em 4000 lutas por conta e três sementes, vale de 3 a 4 pontos no nível 13 e de 2 a 5 no nível 40: cabe no teto 5, e os 40% ficam.
O barulho do latão batido dobra a chance de aparecer bicho naquele ermo, no bloco em que se bate e no seguinte.
O aço de neblina precisa da névoa, que é da área 2: até ela chegar, a liga se funde e a arma corta, mas a névoa não sai, e a tela o diz no cadinho, no caderno, ao olhar e na peça.
O martelo de ferro de penhor fia o metal que falta. A tela diz a dívida antes de abrir e na abertura. O prazo é de 30 dias depois de a peça ficar pronta, e não da abertura. Até pagar, a peça não se vende, não se leiloa nem se dá. Sem pagar, ela enferruja. Se a obra se perdeu, a dívida fica, e o martelo não fia mais até receber. Uma dívida por vez, e ela é da obra que a fez: outra obra que feche não a cobra. Paga antes da peça pronta, acabou. Obra largada sem bloco nenhum desfaz a dívida; largada com o fogo já aceso, a dívida corre 30 dias, como a da obra perdida.
O martelo do dado guardado: `dado guarda` rola o dado e o prende no martelo; a próxima obra que se abre, Incomum ou acima e com o quarto dado no acaso, leva 1 no lugar dele. Quando essa obra fecha, o guardado passa a servir em outra, até uma categoria acima da que levou o 1 (`dado usa`). Antes de ela fechar, não sai. Largada com bloco andado, ele se perde. Guardado mais de 91 dias, sai sozinho na primeira obra em que cabe, e uma vez só.
Fora da luta: `fia` e `paga` (ferro de penhor), `dado guarda` e `dado usa`, `planta BEM` (ferro-semente), `morto PID quem|pesa|esconde`.
O osso de responso só diz o nome de quem matou quando o mundo o sabe; senão o morto responde que não sabe. A cada três perguntas, um morto pede uma coisa: um recado a um dos seus, ou uma reza. Tem 14 dias; depois, o sono descansa menos até pagar. `morto cumpre` paga (1 bloco), diante de quem devia ouvir, ou onde há sacerdote, com água benta ou esmola.

## 7. Obter sem cavar
- `banca`: na praça de feira, de 14 em 14 dias, dois ou três lotes. Um lote em seis é outra coisa, pintada. A quem não sabe a categoria do lote, o preço é "?" e não se vende. `banca risca N` (1 bloco) lê o lote como o risco na pedra, categoria e família, e descobre a tinta: aí o preço passa a ser o do que a coisa é, e nunca mais do que ele pedia. `banca compra N [QUANTOS]`. O número do lote é dele até a banca fechar: o que acabou some da tela, e os outros não mudam de número. Quem compra um lote pintado sem o riscar descobre em casa: a tela diz o que era e o que é.
- `encomenda BEM N`: só a matéria cujo nome ele sabe. Diz o preço, o sinal e o prazo; `encomenda BEM N paga` fecha: 40% adiantado, vinte dias por categoria. Chega 55%; atrasa 25%; o dinheiro volta 13%; o resto se perde na estrada. O que chega saiu de algum lugar do mundo. Se só há parte do pedido, vem a parte, a tela diz quantos vieram de quantos, e paga-se só por eles: o sinal que sobra volta. Se a loja não tem prata para devolver, entrega a matéria assim mesmo e fica devendo; `encomenda`, ali, cobra.
- `mercado.py ver` diz, numa linha, o que a loja tem de nome: pela cara, quanto há e o preço de uma, ou "?" a quem não sabe a categoria. Montes de mesma cara são um só; na MESA, que não diz o sinal, também os que só o sinal separava.
- `troca DONO BEM N MOEDA`: quem tem não quer prata. As moedas: peça, favor, página, passagem, segredo, palavra. A moeda errada ofende. Quem não é de ofício nem de casa nenhuma aceita peça, página ou segredo, e a palavra o ofende.
  A peça tem de ser da categoria do que se pede. A quem sabe a categoria, a regra o diz antes, de graça; a quem não a riscou, quem recusa é o dono ("Não acha que valha"), depois do dado, e a tentativa se gasta (dez dias).
  O segredo é uma página do caderno sobre outra pessoa, inteira ou uma parte (`gente/PID@parte`): quem compra passa a saber, e por isso não paga duas vezes pelo mesmo. Ninguém compra um segredo sobre si mesmo.
  A palavra: vender aquilo na praça de outra casa nobre, ou dar a peça feita dela, quebra o que se jurou, e a casa inteira guarda rancor (a um santuário, jura-se não dar a ninguém). A passagem: por um ano, metade do que ele tirar daquela matéria, e de qualquer outra à porta de quem a deu, vai para o dono. O favor só vale quando houver quem o cobre. `troca`, sozinho, lista o que está prometido. A mesma promessa não paga duas vezes.
- Roubar, trocar, ensinar e fundir a dois pedem a pessoa viva, ali, e outra que não ele.
- `rouba banca N` (o número do lote, ou o nome), `rouba cofre BEM`, `rouba PID BEM`: diz a chance e o que acontece se falhar, sem gastar nada; com `faz` no fim, é o teste do ladino. A quem não sabe a categoria, a chance sai como faixa (uma só, quando as pontas são iguais; e, sem chance nenhuma, a tela diz isso e não convida) e o dado rola escondido: o número diria o que a coisa é (na `troca` também). Por um ano, matéria e peça roubadas podem ser reconhecidas.
- `manda PID BEM LUGAR`: mandar alguém buscar, quando houver quem aceite.
- Carregar matéria Rara ou melhor junta cobiça: primeiro oferta, depois ladrão. A carta diz a prata só a quem sabe a categoria do que leva; aos outros, que paga bem, e quanto foi se vê depois do negócio. Quem pede dizendo que não pede duas vezes não pede aquela matéria de novo por um ano: outro pede no lugar, e sem outro a cobiça sobe um degrau. A carta de quem a quer vale 7 dias (a de quem reclama o sagrado, 14). Entrega-se em mão: se a carga mudou, se quem pede saiu dali ou já não tem a prata, a resposta diz o que falta, nada muda, e a carta continua de pé. Ela cai 1 a cada 30 dias sem a matéria na carga. E cada reino tem a sua lei: taxada, proibida, sagrada.

## 8. O que o mundo faz com ela
- O lugar usa o que junta no estoque. Com 4 de ferro de soleira, gasta-os numa soleira, e resiste 1 a mais por um ano. Com 6 de ferro-sineiro, funde um sino, e resiste 1 a mais enquanto houver sino. Com 3 de ferro do vento, a notícia que sai dali anda o dobro. O cobre de brasa barateia o carvão; o aço da geada, a comida no verão; o chumbo manso faz a balança mentir contra todos.
- O ferro de ceifa foi de um morto. Quem chega a um povoado com ele em uso topa, uma vez em três, com um parente que o reconhece (uma vez por peça em cada lugar): `materiais.py parente devolve|paga|nega`, em 14 dias. Pagar é o dobro do preço da matéria; calar é negar, e quem ficou sem ele não esquece. A roseira da penha com o nome gravado faz o contrário: em cada povoado, um parente trata quem a usa por amigo.
- A prata de salina vale metade a mais onde mora mago ou encantador.
- O inimigo também a tem: o homem-lagarto do brejo, metade das vezes, e o goblin de lá, uma em seis, trazem ferro do brejo, e o metal que vestem já vem comido; o capitão de bando pode trazer ferro de ceifa; quem lança entre goblins e orcs traz o fio de trovão que nasceu perto e ninguém foi buscar. A tela da luta diz o que se vê na mão dele. O defeito cobra dele também.

## 9. O que muda do desenho, por medida
- Contra o veio: 40, 45, 52, 62, 71, 79 (era 32, 46, 56, 62, 68, 74), para dar 55% com a mão, a ferramenta e um preparo em toda categoria.
- O sinal: 1/5, 1/28, 1/50, 1/90 (era 1/6, 1/10, 1/16, 1/30), com ao menos duas Incomuns e duas Raras em cada ermo que as cria, para o ritmo do desenho: um sinal a cada 4 a 6 saídas; por mês, 2 a 4 Incomuns, até 1 Rara e quase nenhuma Épica. Medido em 160 robôs de 90 dias, em dez mundos: um sinal a cada 5,0 saídas; por mês, 3,7 Incomuns, 0,6 Rara e 0,01 Épica. Mundo a mundo, de 4,7 a 5,5 saídas, 2,5 a 4,9 Incomuns e 0,3 a 1,0 Rara. `python3 provas_materiais_mundo.py forca` refaz a conta.
- A poda dos vizinhos: 12% e 6% (era 25% e 10%), e nunca a última: com os números antigos, em meio ano não sobrava Incomum no chão.
- A linha do anzol, cortada, não pega de novo na mesma luta: sem isso passava do teto contra arqueiro.

## 10. O que ficou de fora
- O rival de grau alto com Épica de matéria de nome, e o ferreiro rival que forja sempre pelo lado `b`: a arma deles é peça de verdade, que se toma e se vende, e a matéria tem de sair de algum veio. Entram com a área dos rivais e dos ofícios do mundo.
- O favor como moeda de troca espera a área das tramas, que é quem o cobra. Até lá, ninguém o aceita, e nada se gasta.
- A névoa do aço de neblina (o que ela faz na luta é da área 2). A linha do barulho no ermo já está feita aqui (`materiais_mundo`, no ponto `ermo.acaso`): a área 2 não a repete.
- A moeda de quem guarda um lugar e a de um morto, na troca: hoje só gente viva troca. Quem não tem ofício troca como gente comum.
- O chumbo doce não adoece quem bebe nele: a cor do texto ficou, a promessa saiu. Volta com a área dos venenos.
- Da ferramenta que fala, o que espera outra parte do jogo:
  - fogo, lei: calor, fumaça e lava de lugar não lhe tiram vida. Falta: os lugares que ferem.
  - gelo, lei: rio e lago não atrasam a companhia. Falta: os rios no caminho.
  - vento, lei: queda não lhe tira vida. Falta: a queda nos ermos.
  - peso, lei: carga nenhuma atrasa a viagem. Falta: o peso da carga na estrada.
  - água, lei: entre dois lugares de rio, metade dos blocos. Falta: os rios no caminho.
  - sal, voz: sem vida não entra no acampamento. Falta: os sem vida na estrada.
  - sal, lei: abre uma sala selada e ninguém ali acorda. Falta: as salas seladas.
  - som, voz: na porta, sabe se a sala ao lado está vazia. Falta: a escuta da masmorra.
  - vida, voz: um bicho manso vigia a noite. Falta: os bichos mansos.
  - podridão, lei: um corpo enterrado no veio faz a planta voltar hoje. Falta: o que se faz com os corpos.
  - passagem, lei: tira de uma sala vizinha sem entrar nela. Falta: as paredes da masmorra.
  - elo, lei: um dos seus larga o que faz e vem. Falta: as companhias.
  - veneno, voz: a isca mata uma toca até Incomum. Falta: as tocas por fora da luta.
  - veneno, lei: a peçonha tirada com ela cura o próprio veneno. Falta: os venenos.
  - sangue, voz: o maior predador dali vem até você. Falta: os hábitos dos bichos.
  - sangue, lei: uma gota diz a direção de um parente de quem sangrou. Falta: os parentes no mapa.
  - fome, voz: bicho faminto o segue sem atacar, por 1 de comida. Falta: os bichos mansos.

## 11. Aviso às áreas 5 e 6 (a força das essências na luta)
- Antes de somar a força de uma voz na luta, pergunte `materiais.peso_da_voz(item, essência, rodada)`: dá 1, metade ou 0. É o que segura a vizinha e a oposta.
- Por quê: o casamento tira um efeito ao acaso, e o dado pode tirar um que não vale nada. Com as duas vozes cheias, a vizinha Rara ficava 6 a 7 pontos acima da lisa. Com a alma só na rodada par, e pela metade, em seis pares saídos da obra, 2500 lutas por medida: +4,8 no nível 13 e +3,2 no nível 40, com 0,8 de erro; na média, +4,0. O corpo sozinho dá +3,7 e +1,8. (Lisa contra lisa é 50 por simetria: medir contra o 50, e não contra outra medida, tirou um terço do erro. A conta anterior dava +5,2 e +3,7, com 1,2.) O teto da Rara é 5: não há folga para uma segunda voz mais forte do que essa.
- A medida usou uma voz de referência que sozinha dá de 2 a 4 pontos. Se o sussurro das áreas 5 e 6 for mais forte do que isso, o teto estoura mesmo sem casamento.
- A Rara vizinha está encostada no teto: no nível 13, +4,8 com 0,8 de erro contra 5, e um dos seis pares deu +6. Por isso a área que acender a voz na luta (5 ou 6) mede de novo os seis pares com o sussurro de verdade, antes de ligá-lo (`python3 provas_materiais_mundo.py forca`). Se a média do nível 13 passar de 5, a alma da vizinha Rara cai de metade para um terço em `peso_da_voz`.
- Na Incomum, a mesma voz deu 4 a 6 pontos sozinha, e o teto é 3: o sussurro da Incomum tem de valer cerca de metade do da Rara.

## 12. Aviso ao integrador e às outras áreas
- Ponto novo no quadro: `obra.largada` (junta; entra `E, pid, o`, com `o['volta']`, o que voltou à carga). Quem prende alguma coisa a uma obra em `obra.abre` a solta ali, ou diz o que se perde. A obra largada não passa por `obra.fechou`.
- A tela: todo comando que pode falar de matéria passa a saída inteira, a recusa também, por `ganchos.limpa` (o enfeite `na_tela` no `main`, ou `tela_inteira()` na primeira linha de quem é chamado na linha de comando). Módulo novo com `main` próprio põe um dos dois. É a rede de baixo: a frase continua a usar `estado.nome_bem`.
- Quem diz o preço de um bem pergunta antes `mercado._sem_preco(E, pid, bem)`: devolve a recusa, se for matéria que o jogador ainda não leu, ou None.
- Os verbos do mundo moram num lugar só, `materiais_mundo.COMANDOS`, e a prova os confere contra `tabelas_palavras.py`.
