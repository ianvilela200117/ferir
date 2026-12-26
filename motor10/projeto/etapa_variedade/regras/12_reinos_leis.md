# 12 · AS TERRAS DE FORA: as leis, o tom, o cordão, a letra, as moedas, Grundar e as Marés (reinos_leis.py)
*(Os números moram em `tabelas_reinos_leis.py`. As provas: `provas_reinos_leis.py`, e `provas_reinos_conserto.py` para o que os juízes acharam. Sem argumento, as curtas; os dois anos e os 1000 anos, em segundo plano: `provas_reinos_longas.py`.)*

## A regra
### Como a lei pega
1. **O marco avisa antes.** Quem chega ouve, de graça, até três leis: primeiro as que tocam o que ele leva, depois as da terra. O caderno guarda. As outras se aprendem pagando 5 de prata a um guia (`leis paga`), errando, ou por quem as sofreu.
2. **O primeiro erro sem aviso** é aviso e meia pena. Depois, pena inteira. Duas não perdoam ignorância e por isso são ditas no marco, sempre: o metal que cala a magia (Orvália) e calar o sino (Marés). Partir para lá com a coisa na carga pede a mesma ordem duas vezes; a primeira só avisa.
3. **O preço de cada pena é o ato riscado naquele reino**, a multa, a peça, os dias ou o nome na lista (aviso, cartaz, prêmio). O que já não pode aparece na ficha dele.
4. **A audiência** (`audiencia PENA`): um pedido grande a quem manda, uma por estação em cada reino. Ganhou, cai uma pena. As duas do item 2 não caem.
5. **Quem aplica.** O motor vê sozinho: a chegada, a partida, a luta, o balcão, a oficina, a conversa, o furto pego (`sombra.py`), a encomenda que ele não entregou, o anel no dedo, quem ele esconde e os prazos. O Mestre só aplica, com `reinos.py crime LEI`, o que a cena mostrou e o motor não viu: o furto contado sem dado, um brasão pintado na carroça, a pergunta de origem feita sem a chance de fala, a bolsa em Belogar.
   - **As que esperam.** As marcadas "(espera)" dependem de outra parte do motor: o ofício sem registro, quem não tem porta e a mão vendida (área 10), a letra falsa (7), o Terceiro Sino (13), o náufrago e a dívida de fora (15), o selo falso de Belogar (16). Enquanto ela não chega, a lei não aparece na tela, o guia não a vende e a Mesa dos Doze não a oferece. Se a cena a quebrou mesmo assim, `crime LEI` a aplica, e dali em diante ela aparece.
   - **Os dias.** Nenhuma tela diz "grau": diz o que ele sofre. Três dias detido, 14, ou 28 com um ano de expulsão; solto, o **aviso** (30 de prata por chegada), o **cartaz** (na ponte e no cais), ou o **prêmio pela cabeça**.
6. **Detido e expulso não embarcam.** A guarda do cais pergunta o mesmo que a da ponte.
7. **A peça empenhada, e a que está num pedido em aberto, não sai da mão dele** por porta nenhuma: venda, presente, oferta, serviço, jura, pedra, feira, refundição.
8. **O que ele responde na caixa se cumpre na virada, com o mundo como estiver**: se a peça já é de outro, não se tira de quem a tem.

**Belogar**

| Lei | O que é crime | Pena | Saída |
|---|---|---|---|
| a bolsa alheia | a mão na bolsa de alguém | multa de três vezes, ou 3 dias de cepo | não ser pego (`manha.py`) |
| a lâmina envenenada | lutar com veneno na lâmina dentro de povoado, e ser visto (1 em 4) | a lâmina quebrada, e 30 de prata | limpar antes de entrar |
| o rendido | matar quem se rendeu, em povoado, com testemunha viva; ou ter um preso em casa mais de 14 dias | 14 dias detido, e a família cobra | o preço de sangue: 28 diárias da mão do morto, e 40 por filho, à família; a pena baixa uma |
| o rol das peças grandes | peça Épica ou melhor que não se mostrou ao selo da capital em 28 dias | tomada em penhor até pagar 5% do valor | mostrar: `reinos.py rol ITEM`, na capital |
| os dois lados | armar os dois lados de uma guerra, e alguém comparar as marcas | os contratos dos dois caem, e 14 dias detido | dizer a verdade aos dois antes |
| o selo falso (espera) | falsificar selo de casa, de oficina ou de reino | ferro na mão: 14 dias sem forjar | desfazer o selo na praça antes de alguém o acusar |
| o teto | esconder procurado | a pena dele, uma abaixo | levá-lo à ponte |

**Orvália**

| Lei | O que é crime | Pena | Saída |
|---|---|---|---|
| a ordem do tom | pedir duro, ou com ameaça, a quem tem mais tom, havendo gente na cena | mordaça: 3 dias sem pedido de degrau médio ou maior no reino | falar por um fiador de tom igual (5 de prata), ou subir o tom |
| o metal que cala a magia | levar peça, matéria ou núcleo de vazio, ou apagar a magia dos outros diante de alguém | preso, e a corda em 7 dias; quem foge é caçado com prêmio | entregar e dizer de quem veio; um regente que responda por ele; ou fugir |
| a guia do silêncio | peça de silêncio sem guia, vista no portão; ou calar alguém numa luta, com testemunha | sem guia, a peça fica no portão até a saída; com testemunha, a Mana vale metade por 28 dias | a guia (30 de prata, 90 dias); ou provar que se defendia: com tom de fala, a palavra basta |
| o selo da obra | vender peça sem o selo de alguém de tom de fala | 20 em 100 por venda: perde a peça e paga o preço dela | pagar um selador, selar ele mesmo, ou a porta de trás de Barra Branca |
| a oferta do núcleo | ter núcleo solto e não o declarar no portão | o núcleo fica com a Torre, sem paga | declarar: a Torre paga 1,2 vez a tabela; ou a guia de passagem (40 de prata, 30 dias) |
| o dízimo | cruzar o portão de uma cidade, ou ficar 7 dias, sem dar um décimo da Mana (mudo: 6 de prata) | não entra; quem já está dentro dorme fora do muro | sete curas dadas isentam por 90 dias |
| a mão aberta | mostrou cura no portão, e negou a segunda em 28 dias, ou cobrou | o tom desce um por 28 dias, e a multa é o dobro do cobrado | não mostrar a cura no portão |
| o ofício sem registro (espera) | fazer com testemunha o que nenhum registro de lá permite (folha rasgada, raspa, propria conta, conta alheia) | riscam-lhe o nome: o ato é recusado no reino, e insistir dá três dias detido | uma audiência com quem manda |

**Quitânia**

| Lei | O que é crime | Pena | Saída |
|---|---|---|---|
| o dia é o dia | passar 28 dias do prazo de um nó | soma-se um quinto de custas e executa-se o penhor, e o que faltar fica no cordão; sem penhor, trabalha para o credor até pagar; por um ano mesa nenhuma lhe empresta | pagar metade adia 28 dias, uma vez; ou passar o nó a quem aceite |
| a mão leve deve | furto (não há cela nem cepo) | o triplo vira nó a favor da vítima, com 28 dias | pagar: ninguém fala mais nisso |
| quem mata, herda | matar pessoa com cordão, com testemunha ou corpo achado | os nós do morto, e mais 40 de prata por filho | render, derrubar sem matar, ou só matar quem cortou o cordão |
| o nome em penhor | com o nome empenhado, vender obra sem o selo da casa | por 90 dias a casa põe o nome dele em obra dos outros, e a dele vale um quinto a menos no reino | pagar o nó; ou assinar com outro sinal |
| a caução do salto | usar peça, foco ou feitiço de passagem dentro de cidade sem caução | todos os nós dele no reino vencem hoje | a caução no portão: 100 de prata por nível da essência, devolvida na saída |
| a letra é sagrada (espera) | falsificar letra, ou apagar selo com vazio | a mão penhorada: 28 dias sem abrir obra no reino; toda letra dele vence | o vazio entra lacrado: 10 de prata |
| o nó passa ao filho | não é crime: na morte, o herdeiro recebe os nós e as letras | None | None |
| quem não tem porta (espera) | fazer com testemunha o que só faz quem não tem telhado | riscam-lhe o nome: o ato é recusado no reino, e insistir dá três dias detido | uma audiência, ou uma casa no nome dele |

**Grundar**

| Lei | O que é crime | Pena | Saída |
|---|---|---|---|
| o núcleo não entra | entrar com núcleo, solto ou em peça, ou forjar com ele | escondido e achado: retido um ano, e três dias detido; forjado: o nome raspado, e 14 dias detido | mostrar: caixa de chumbo, devolvido na saída. O porquê da lei: ? |
| peça sem autor | vender peça que ninguém assina, ou de sinal raspado | fica no monte de sucata do Batente | a Escória, que compra pela metade |
| a peça mentida | vender gasta por inteira, e ser pego | paga o dobro, e um ano sem Toque | dizer: 20% a menos no preço |
| a mão falsa | não honrar o próprio prego | prego dele não vale mais | pagar em dobro |
| a Porta fechada | abrir ou furar a Porta em dia fechado | 28 dias detido, e expulso por um ano; ou caçado com prêmio | esperar a portinhola |
| o Terceiro Sino (espera) | descer além do Terceiro Sino (o que há abaixo: ?) | 14 dias na bomba d'água | licença de dois da Bancada |
| a mão vendida (espera) | ensinar a gente de fora uma liga da casa | o nome raspado, e um mestre vem buscar o aprendiz | trazer o aprendiz para jurar |

**As Sete Marés**

| Lei | O que é crime | Pena | Saída |
|---|---|---|---|
| perguntar | perguntar de onde veio coisa ou gente (olhar com os próprios olhos pode) | paga 2 furadas de aguardente, e a conversa acaba | olhar; ou esperar a maré do nome |
| fogo no cais | chama, feitiço de fogo ou arma de fogo à vista | 14 dias de remo, ou 30 furadas | o pano molhado: `reinos.py pano` |
| calar o sino | abafar um sino, ou trazer ao cais coisa de silêncio | 28 dias detido, ou caçado com prêmio em todos os portos; não se paga. O porquê de tanto: ? | deixar na Barra da Maré Seca |
| a mão molhada | quebrar trato fechado de mão (a encomenda de gente dali que venceu) | uma maré atado à estaca: ferida leve, e perde as furadas que tem | pagar antes do sino a quem esperou, em três dias: 10 furadas, ou 100 de prata (`reinos.py trato paga`) |
| nenhum rei | chegar com o anel de senhor à mostra, usar título ou brasão, ou cobrar imposto | 10 furadas e uma gargalhada; repetindo, 14 dias detido | guardar o anel: `reinos.py anel guarda` |
| o náufrago (espera) | negar água, corda ou fogo a quem veio do mar | nenhum barco o leva por um ano | voltar atrás na mesma cena; ou a maré do perdão |
| dívida de fora (espera) | cobrar no porto dívida feita fora | o cobrador é que vai ao remo, 14 dias | cobrar do lado de cá da Barra |

**A essência na fronteira.** O Proibido fica, e o nome entra na lista, com aviso; o Taxado paga guia (10% do valor, no mínimo 5; 90 dias) ou fica no portão até a saída; o Sagrado a coroa compra a 1,2 vez, uma vez por estação (`sagrado ID`).

**Lá pode, e aqui não.** Grundar: xingar a obra do rei; quebrar a peça ruim na frente de quem a fez; usar metal que cala magia. As Sete Marés: veneno na lâmina, núcleo, carga sem dono, mudar de nome. Quitânia: não há cela, cepo nem forca. Orvália: entrar em casa alheia para curar.

### A mão leve, em cada terra
| Onde foi pego | O que responde |
|---|---|
| Belogar, Orvália, Grundar | como sempre: a multa de três vezes, ou 3 dias de cepo |
| Quitânia | não há cela nem cepo: solta na hora, e o triplo vira nó a favor da vítima, 28 dias (metade, na primeira vez) |
| as Sete Marés | o cais cobra na hora o triplo, da bolsa e depois das furadas; se falta, três dias detido |

A conta de lá aparece antes do furto, na mesma tela da chance; em Quitânia, enquanto ele não ouviu a lei, "?".

### A corda, e o regente que responde por ele
- Pego com o que cala a magia, ele tem 7 dias: entrega e diz de quem veio; pede um **regente** que responda por ele; ou cala.
- Regente é alguém vivo, de tom de canto, que se alcance dali. Não há nenhum: a carta diz "?", e a saída não existe.
- **Por direito**, com tom 2 ou mais à mostra. Sem isso, uma fala: 30, mais 5 por ponto de Carisma e 10 por tom, de 10 a 80, uma vez (`regente pede`).
- **O favor se cobra.** Entre 28 e 60 dias depois, ele manda buscar: uma obra Incomum ou melhor da mão dele em 28 dias (`regente entrega ITEM`), ou 150 de prata. Negar, calar por 14 dias, ou prometer e não entregar: quem respondeu retira a palavra (−4), e ele fica caçado em Orvália.

### O anel, o trato, a pergunta, o teto
- **O anel** (`anel guarda`, `anel mostra`). Quem é senhor de terra ou nobre o leva no dedo. Na primeira chegada às Marés alguém olha a mão dele e avisa; na seguinte, com o anel à vista, é a lei do rei. Guardado, não vale crime, e também não conta como nobre para ninguém.
- **O trato quebrado.** Encomenda aceita ali e não entregue é mão molhada: 3 dias até o sino. `trato` diz a conta; `trato paga` são 10 furadas ou 100 de prata.
- **A pergunta.** Pedir a alguém, numa fala, de onde veio coisa ou gente quebra a lei. Na maré do nome, não: e nessa maré ninguém na chegada diz que é crime.
- **O teto.** Quem fez cair uma troca de procurados escondendo alguém fica com a pessoa sob o teto: por semana, 1 em 4 de a guarda bater. Acaba quando a pessoa sai dali ou deixa de ser procurada.
- **O ofício riscado** recusa a obra daquele tipo no reino. **A marca na mão da casa**: enquanto dura, a obra dele vale 0,8 em Quitânia.

### A lei da vez (as Marés)
A cada lua a Mesa escolhe uma de seis, nunca a mesma duas vezes seguidas; em dois anos, todas passam. O sino a diz na chegada. Nos três primeiros dias a maré é grande.

| Maré | O que faz | Pena |
|---|---|---|
| a maré do ferro: "ferro que entra não sai" | metal e arma se vendem 30% mais caro; na saída, o metal além do que ele trouxe fica no porto | 30 furadas |
| a maré do sal: "o sal fica em casa" | furada não sai: na partida, troca-se por prata a 7 | perde todas |
| a maré do nome: "hoje cada um diz quem é" | pergunta-se a origem de tudo. Procurado de qualquer terra: ao descer, 1 em 2 de alguém dizer o nome dele alto. E a peça roubada na carga é reconhecida ali | 5 furadas, e o nome vendido |
| a maré do prato vazio: "hoje se espera por quem não voltou" | loja fechada do entardecer em diante; ninguém embarca; comida a 0,7; fala mansa +3 | 5 furadas |
| a maré do perdão: "quem rema sai limpo" | sete dias de remo apagam qualquer pena dos portos, menos calar o sino | nenhuma |
| a maré da espada: "conta se acerta em pé" | dívida entre dois presentes pode ir a duelo (`duelo.py`, até render), também a de fora; quem recusa paga metade | nenhuma |

Ficar no porto depois do aviso é aceitar a maré. `vez larga` solta o metal, `vez esconde` arrisca a pena, `vez rema` trabalha o perdão.

### Orvália: o tom, o selo, a cura
- **O tom** (`tom FEITIÇO`): um feitiço dele, na vela da ponte ou no portão, com a Mana dele, sem dado. Grau 0, sopro; 1 e 2, fala; 3 em diante, canto. Quem não mostra é mudo: fita cinza. Refaz-se a cada 28 dias.
- **Na conversa**, 2 por tom de diferença com quem ouve, até 6 somado ao que o reino diz. O mudo que não mostrou nada perde 2.
- **O que cobra**: canto chama dever e põe o nome dele na mão dos Ouvidores; cura mostrada no portão é cura que se dá, 35 em 100 por dia de cidade. A segunda recusa em 28 dias derruba o tom.
- **O dízimo**: um décimo da Mana no portão e a cada 7 dias (mudo: 6 de prata). Sete curas dadas isentam por 90 dias.
- **O selo** (`selo ITEM`), para vender obra: um selador leva 15% e a fama da venda; quem tem fala sela a sua, com o tom do criador à vista ou com 20% a menos calado; por fora, 1,15 vez, e 20 em 100 de perder a peça e pagar o preço dela.

### Quitânia: o cordão e a letra
- **O nó** (`no pede N penhor=P`): 84 dias, 10% a cada 28, e o primeiro mês se paga mesmo que ele acerte antes (enquanto é assim, o `no` diz "para acertar hoje", com esse mês na conta). A casa tira do cofre do reino, que nunca desce de 500. Sem palavra a mais, a tela diz tudo; `assina` faz.

| Penhor | Até onde, e o que acontece no calote |
|---|---|
| peça | até metade do valor de uma peça sua: continua com você, e não se vende. Levam-na pelo que uma loja paga (40% do valor), e o que faltar fica no cordão |
| a marca | até 300: sua obra sai com o selo da casa. São 90 dias com o seu nome na obra dos outros, e isso só abate um mês de juro; o resto fica no cordão |
| o braço | até 28 diárias da sua mão: trabalha até pagar; 28 dias sem aparecer, e é procurado, com cartaz. Aparece quem abate no mês ao menos o juro dele, em trabalho, em prata ou nos dois somados: um bloco só, não basta. A tela diz quanto falta e até que dia; o que falta não passa de um mês para o outro |
| a oficina | até 400: no calote, 15 de prata por semana da sua bolsa, até pagar |
| a palavra | até 600, sem garantia: UMA obra sua, em 28 dias, que valha a dívida pelo que uma loja paga; o que faltar fica no cordão. Calou, a dívida volta inteira, com o braço, e é procurado, com cartaz |

- **Pagar metade** adia 28 dias, uma vez, e só enquanto o nó não se executou: o que já se executou abate-se, não se adia. O nó passa adiante a quem aceite, e a quem herda.
- **O calote.** Executa-se 28 dias depois do prazo; ou na mesma hora, na segunda vez que ele recusa (ou cala) o serviço que a casa pediu. A tela diz isso antes de assinar, e depois diz por qual dos dois foi.
  - Somam-se 20% de custas, e só então o penhor se executa. **O que o penhor não cobre fica no cordão**, sem penhor, por 28 dias; vencido, é o braço. Dívida executada não passa a outro.
  - **Não prescreve.** Enquanto sobrar dívida executada, nem o ano limpo nem o serviço ao capitão lhe limpam o nome em Quitânia; e, se o cartaz sair por outra porta (uma audiência, uma pena cumprida), volta no mês em que ele não aparecer. Paga-se em Ermida Verde, sem passar a ponte.
  - **Não o protege.** O que se executou, e a palavra por cumprir, somam na dívida que a tela mostra, mas não contam para o bando nem para ser cidadão; e quem só deve disso também não é "quite".
  - A tela diz sempre o dia que ainda vem (o prazo, a execução, ou aquele em que será procurado), nunca um que passou; vale também para o serviço pedido, a palavra e a letra que voltou. Vencido enquanto ele estava nas Marés, diz lá que espera do lado de cá, e, no dia em que ele volta, que é hoje, na virada: é a última hora de pagar.
  - **A mesa se fecha ao nome dele**: por um ano, e enquanto sobrar dívida ou palavra por cumprir, nem nó nem letra de obra. A letra que ele não honra fecha o nó também, por um ano.
  - Não pagar nunca rende mais do que pagar: a prova mede cada penhor, no pequeno e no teto, em dois ciclos.
- **O cordão à vista**: até 99, leve; de 100, seguro; de 1000, patrimônio. O bando do leste deixa passar metade de quem é seguro e três em quatro de quem é patrimônio; de quem não deve nada, em 3 de 10 vem um homem a mais. O credor, em troca, chama para serviço: 1 em 4 a cada lua, ou metade. Chamou, abre mão do juro daquele mês; a obra Comum entregue (`no serve ID ITEM`) abate o dobro do juro, até o que ela vale na tabela. Dívida executada não tem chamado, e o que estava aberto acaba na execução.
- **Quem mata, herda** os nós do morto, e mais 40 de prata por filho. Na luta contra gente do leste a linha do inimigo os mostra.
- **A letra que voltou**, a palavra empenhada e o cartaz de procurado estão no RETOMAR, com o dia (se ainda vem) e o preço de recomprar.
- **A peça que sai pela palavra, pelo dever de cidadão ou pelo dever da terra** leva na história que ele a entregou ou deu: não é peça tirada dele.
- **A Queima**: no primeiro dia do ano, cada cidade queima um cordão na praça. Quem está numa cidade de Quitânia nesse dia, com nó, entra no sorteio: 1 em 30, e a maior dívida some.
- **O refúgio**: nas Marés ninguém cobra. O juro corre; o serviço pedido, a execução, o cartaz, a palavra e a letra esperam do lado de cá, e vencem na virada do dia em que ele volta.
- **A letra de obra** (`letra escreve FORMA CATEGORIA`): uma peça que não existe, vendida hoje por 60% da tabela; nominal, por 45%, e se sabe de quem é. Até Rara, uma aberta por vez, até três depois de honrar. Volta entre 40 e 160 dias, na mão de quem a comprou: soldado, nobre, mercador, quem precisa, quem o odeia. Honra-se com a peça em 42 dias; recompra-se por 1,1 vez, se for possível; pede-se prazo de 28 dias uma vez. Recusar ou calar fecha a letra para ele, para sempre, e o empréstimo por um ano.

### As moedas
| Moeda | Entra | Sai | O que tem de ruim |
|---|---|---|---|
| claro (Orvália) | 10 de prata (12, nas luas em que os fornos apagam), 20 por semana | compra por 10; em prata, 6 (7, quando está a 12) | vale inteiro 40 dias, metade até 80, depois é vidro |
| letra de casa (Quitânia) | 10 vezes o crédito da casa, 50 por semana | o crédito do dia, e 1% por semana, até 50% | fora do leste, 0,8 ou menos; casa com crédito abaixo de 0,60 tem fila e paga metade por vez |
| prego (Grundar) | bate-se: 1 de metal Comum faz 20; até 5 por grau de mão na rua | 6 de prata por prego de mão Treinada, mais por mão melhor; resgata-se pelo dobro | cada um é um bloco de forja prometido, e o portador cobra |
| furada (Marés) | 10 de prata; ou 4 de sal na prensa, 12 por semana | compra por 9; em prata, 8 | uma em dez por dia de chuva |

- Com a moeda da terra a compra sai sem os 10% que Orvália e Grundar põem em quem paga em prata.
- Nenhum giro no mesmo dia dá lucro. Prego, claro, furada e nó são promessa, e não contam na prata do mundo; a prata anda entre a bolsa, o caixa do lugar e o cofre.

### Grundar
- **O prego cobrado** pede até 5 blocos de forja em 30 dias, sem salário. O monte parado há 60 dias vai para Quitânia, que cobra tudo junto. Passou o prazo: mão falsa, e prego dele não vale até pagar em dobro.
- **O Toque** (`toque ITEM`): uma vez na vida da peça. 60, mais 6 por grau de forja, menos 8 por categoria, mais 5 se o caderno conhece a matéria; de 10 a 92. Passou: vale 1,25 vez em Grundar e em Belogar. Falhou por até 20: trinca, metade da durabilidade, e uma aula. Por mais: racha, na praça. Um prego; de graça no dia 183, em qualquer cidade de lá.
- **O nome na pedra** (`pedra`): três Toques, um em Rara ou melhor, e um mestre que fale por ele. Depois, uma Rara ou melhor por ano para a parede. Dois anos faltados: raspado, e a fala perde 5.
- **A Porta** fecha do dia 274 ao 364, nos dois sentidos; avisa no 260. A portinhola abre a cada 14 dias, para quem tem o nome na pedra ou um pedido aceito. Quem fica dentro ganha um quarto a mais por diária.
- **A forja mestra** pede vez para obra Épica ou melhor: 1 prego por bloco.
- **A peça gasta ou sem autor** para no balcão: `disse ITEM diz` (20% a menos), `cala` (uma fala, e o risco) ou `insiste`.

### As Marés
- **O barco** (`barco DESTINO`) sai na alvorada e ao entardecer; 1 furada a cada 2 blocos, ou o braço no remo (`puxa`). Vento forte e a maré do prato vazio o seguram.
- **O sino rachado** (`sino refaz`): 4 de metal Incomum e 9 blocos de bancada, por 20 furadas.
- **A Feira sem Lanterna**, na noite da maré grande: um saquinho (4) e um caixote (40) por pessoa. Um sentido só antes de comprar: a mão, o nariz ou a unha. Em média, o que vem vale menos do que custou. Quem vende ali recebe 60% e não sabe a quem.

## O defeito, a resposta, quem mais quer
| Escolha | Quando é ruim | O que anula | Quem mais quer |
|---|---|---|---|
| o tom | canto e cura chamam dever, e os Ouvidores | não mostrar | rival de tradição, que vende melhor ao sul |
| o selo | a fama é de quem selou | selar você mesmo | o selador, que fica conhecido pela sua obra |
| o nó | o credor pede serviço na pior hora | pagar, passar adiante, ou o mar | as três casas, e quem compra papel perto de você |
| o claro | apaga | gastar logo | o mercador que troca no escuro |
| a letra de casa | quebra com a casa | sacar antes da fila | o mercador que troca no escuro |
| o prego | trinta pregos no enterro | não bater; resgatar | Quitânia, que os junta |
| o Toque | racha na praça | não levar peça gasta | o rival, no mesmo dia 183 |
| ficar atrás da Porta | 91 dias longe de tudo | sair até o dia 273 | quem quer mão nova no inverno |
| a Feira | pode armar quem você não sabe | quem reconhece a mão devolve a história | quem vende ali a peça velha |
| a letra de obra | vende sem escolher o freguês | a letra nominal: paga 45%, e diz antes quem é | o ferreiro sem prata, que também escreve |

## O mundo também usa
Os nós da gente do leste, com credor e filhos; o portador da letra, que é gente viva; o rival que leva peça ao Toque no dia 183; o ferreiro sem prata que escreve letra; o monte de pregos que muda de mão; o preço das Marés, que a lei da vez sobe e desce para todos.

## Como narrar
- A lei é dita por alguém, com a mão ocupada. Nunca uma lista: o que toca o que ele leva, e uma a mais.
- Antes da escolha, os quatro: o que dá, o que cobra, o que anula, quem mais quer. A tela já traz.
- O tom não se explica: mostra-se quem fica de pé, quem fala primeiro, quem olha a fita no braço.
- O nó é coisa de fio, no pulso, à vista de todos. Quem se orgulha dele deve muito.
- O portador da letra entra pelo rosto, e depois pelo papel. Se é quem o odeia, isso se vê antes do pedido.
- O Toque é som: três batidas, e o silêncio entre a segunda e a terceira.
- O "?" de uma lei fica "?". Quem pergunta por quê recebe um olhar, e segue sem saber.
