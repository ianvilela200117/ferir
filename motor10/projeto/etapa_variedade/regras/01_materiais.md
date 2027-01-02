# As matérias de nome: o que são, o jeito, o defeito, o caderno

Texto de regra da área 1, parte 1 (`tabelas_materiais.py`, `materiais.py`, `materiais_defeito.py`). Achar, tirar, casar, fundir e comprar: `01_materiais_mundo.md`. O segundo poder de cada uma é segredo do Mestre (`01_SO_O_MESTRE.md`).

## 1. A matéria de nome
- São 54, além das ligas. Cada uma tem uma categoria só, uma essência (um poder que muda o jogo, nunca um número solto), um defeito, um jeito de trabalhar com dois lados, e gente que a quer.
- Na carga ela conta como `NOME:CAT`. A obra nunca a gasta sozinha: só entra quando se diz. A matéria sem nome continua como sempre foi.
- Uma por peça, da categoria da obra. O metal toma o lugar do metal da receita. Madeira, couro e osso tomam o do comum quando a receita leva o comum; senão somam (1 na peça pequena, 2 na de uma mão, 3 na de duas mãos e na armadura; da Única para cima, 1). Erva e peçonha são banho, e somam.
- Na obra: `oficio.py pede|forjar PEÇA CATEGORIA materia=NOME trato=a|b [com=PID] [tom=] [promessa=]`. `trato=` aceita a, b, ou palavras inteiras que só um dos lados tenha. O que é do jeito (`trato`, `liga`, `com`, `ligado`, `tom`, `jeito`, `promessa`, `gasta`), dito sem `materia=` ou a um jeito que não o usa, é recusado antes de abrir.
- O nome que se digita é o que a tela mostra hoje. Três caras se repetem (chumbo estranho, metal de duas cores, osso tisnado): quando ele já conhece uma delas e tem, vê ou viu outra que não conhece, a cara é da que não conhece, e a conhecida só atende pelo nome dela. A matéria que ele não leva, não vê e não tem no caderno responde como um nome que não existe, pela chave também.
- O ferro-mãe e o cerne verde não se forjam até a saga da forja Mítica.

## 2. O trato
- Toda matéria tem dois jeitos de bancada, `a` e `b`. Os dois servem. Um pede hora, céu, lugar, gente ou silêncio, e dá mais no Processo da obra; o outro custa matéria, corpo ou um defeito maior. Nenhum rende mais de 1,3 vez o outro.
- O que o jeito pede trava a obra na hora em que falta, e a tela diz o que falta. O bloco que não conta não gasta.
- O jeito decide a **dose** do defeito com que a peça nasce: nenhum, metade, inteiro ou dobrado. Nada aumenta a dose depois.
- O que o jeito cobra diz-se antes, em número: o PV que sai (e quanto ele tem), as peças pelo nome e pelo ID, o encanto que se apaga. `oficio.py pede`, a prova do fogo e quem ensina dizem assim, e a abertura da obra repete o que foi cobrado. O jeito que come peças Raras não abre sem ele dizer quais: `gasta=ID,ID,ID`.
- O jeito que apaga um encanto, em quem não tem nenhum, leva a Mana por 30 dias: a máxima fica em 0 até lá.
- Quem não conhece o jeito pode trabalhar às cegas (sem `trato=`), depois de riscar a matéria: a peça sai muda, sem poder e sem defeito, e ele aprende um dos lados. Custa a matéria.
- O Processo (trato, apuros e passivas) soma de -8 a +12, e só ali.

## 3. O defeito e a resposta
- Todo defeito age: na luta, na estrada, na fala, no sono, na carga ou no dia. Ele vale com a peça em uso (a arma, só quando é ela que está na mão); alguns valem também com ela guardada, e a regra o diz.
- Sofrer o defeito uma vez o ensina: ele vai ao caderno, com a frase dele.
- Nenhum defeito cobra calado. O que uma peça tira dele (PV, prata, Mana, durabilidade, comida ou outra coisa da carga, sono, cansaço, cura perdida, ou a própria peça que sumiu de onde estava) se diz com o nome da peça e o número, na tela do ato em que aconteceu ("Malho Guloso levou 9 de prata"). Na luta, a cada vez. Muitos dias num ato só viram uma linha por peça, com a soma e quantos dias.
- A mesma linha fica na MESA até o turno seguinte fechar, e inteira no RETOMAR. Se não cabe na MESA, a que ficou de fora espera a vez, e só sai depois de mostrada. O que ele não vê (a perda de outra pessoa) não se diz. A ordem: a peça que sumiu, depois o que se perdeu, depois a novidade.
- Para quem escreve matéria nova: tudo o que um defeito tira passa por `materiais_defeito.cobrou` (no dia e no bloco, por `_reparte`; na luta, por `sofreu` ou `tirou`), e a matéria entra numa das listas da prova MA8, que mede a perda por fora e compara.
- Cada defeito tem o que o cala. `materiais.py cuida ITEM` faz o que ela pede: um pano, uma erva, sal, uma bainha, um bloco de conversa. Uns cuidados calam só o que ela cobra; outros calam junto o que ela dá, e a tela diz qual. `cuida ITEM solta` desfaz. O cuidado que pede sangue diz quanto PV tirou. Com o céu a chover, cuidar do carvalho do raio não o ergue sozinho: a tela diz o risco, e `cuida ITEM da=raio` é que o faz. Só cuida quem já sabe o que ela cobra. `cuida`, `peca` e `face` aceitam o ID ou o nome da peça, quando só uma peça dele usa o nome.
- O poder também tem resposta, uma por essência, que qualquer inimigo pode usar: a água contra o fogo, a neblina contra a luz, a terra contra o raio.
- O defeito cobra só até onde há: duas peças que comem no mesmo dia comem o que há na despensa, e nenhuma mata nem quebra sozinha (o PV e a durabilidade param em 1).
- A peça casada com outra matéria tem dois a cobrar: o corpo e a alma, cada um o que é seu (`01_materiais_mundo.md`, seção 4). `cuida ITEM` cala o do corpo; `cuida ITEM~`, o da alma.
- O escorrer do estanho de corrente leva o óleo, o veneno e o encanto aceso no primeiro golpe, tenha ele ferido ou não; a dose foi gasta.
- A gente do mundo e os inimigos com peça de matéria de nome pagam o mesmo defeito, na mesma conta.

## 4. O que não se sabe
Quem não tem a página da matéria vê o que o olho vê ("chumbo estranho") e "?" no resto. A tela não diz nome, categoria nem essência. Coisas diferentes podem parecer iguais: na carga, na loja e na MESA, os montes de mesma cara são um só, somados, até o risco ou o nome os separar.
- Isso vale para toda tela e para toda recusa, de qualquer comando: a matéria desconhecida só se diz pela cara, mesmo quando quem joga escreveu a chave dela.
- O nome vale com espaço, com hífen, com ou sem acento. Quando a tela não reconhece o que foi dito, lista o que ele leva, cada coisa pelo nome que se digita.
- O preço também diria a categoria. A quem não a sabe, a loja e a feira não dizem preço nenhum ("?"), não compram nem vendem aquilo, e o cadinho e a obra não a aceitam: primeiro o risco, ou alguém que a conheça. Basta saber a categoria; o nome não é preciso.
- Se a categoria que lhe disseram era mentira, o preço da praça não casa com ela: é o primeiro sinal.

| Prova | Gasta | Revela | Arrisca |
|---|---|---|---|
| `olha BEM` | nada | a base e o sinal | nada |
| `risca BEM` | 1 bloco leve, uma vez por dia; se a matéria já é conhecida, recusa sem gastar; se só já foi riscada, avisa, e `risca BEM outra vez` repete | a categoria e a família da essência (sobram 4). 2d20 com Percepção e a mão no ofício, contra 24 e mais 4 por categoria. Separa os montes que pareciam um | por 10 ou mais abaixo, anota a família errada, com a mesma certeza |
| `prova BEM` | 1 unidade e 1 bloco de forja | os dois lados do jeito e o defeito, sem dado | um acidente: 35%, ou 10% se a família certa já é conhecida |
| `confronta BEM CONHECIDO` | 1 de cada | a relação exata: igual, vizinha, distante ou oposta. A segunda tem de ser conhecida | só a matéria |
| `pergunta PID BEM` | nada | se a pessoa conhece, e quanto pede | nada |
| `pergunta PID BEM paga` (ou `favor`) | o preço de uma unidade (do Épico para cima, metade), nunca mais de 120 de prata; de quem não sabe a categoria, 120 sempre. Ou um favor devido | tudo o que a pessoa sabe | mais gente sabe o que ele tem; quem quer a coisa para si mente a categoria, a quem ainda não a leu no risco |
| `estuda BEM USO` | 1 unidade e blocos leves | a regra exata naquele uso (arma, veste, foco, ferramenta, coleta) antes de forjar | o tempo |

- A liga já passou pelo fogo: não tem jeito de bancada, e a prova do fogo a recusa sem gastar. O que ela cobra, sabe quem a fez, ou quem perguntou a quem a conhece.
- Fechada a conta, a tela diz o nome. Contas que brigam apagam o risco errado do caderno.
- Sem nenhuma matéria conhecida a contra-prova não responde. As primeiras páginas vêm dos primeiros contatos na vila (quatro matérias, uma por vez), de perguntar, de usar às cegas, ou de estudar. Com as três primeiras que a gente ensina, o risco e até três contra-provas fecham 18% das matérias; com as quatro, 29%. Com oito páginas quaisquer, o risco e até três contra-provas fecham metade das matérias; com dezesseis, quase nove em dez.
- Alguma matéria pergunta um nome de morto: `pergunta PID nome BEM`, a quem não lhe quer mal, em 1 bloco.

## 5. Os vivos
A pele de trasgo, a boca-do-brejo, o vespeiro azul, a roseira da penha e o avô da mata continuam vivos na peça.
- Cada um pede uma coisa de tantos em tantos dias (o prazo é mais longo ou mais curto conforme a dose). Passado o prazo, **queixa-se** e cobra; passado o dobro, **murcha** e não dá nada; passado o quádruplo, **dorme**, e acordá-lo custa mais.
- Cada um recusa um tipo de dono, e a tela diz por quê.
- Cuidado por 40 dias seguidos, e com um feito cumprido junto do dono (derrubar alguém à altura da peça), toma gosto por ele e dá uma coisa que só ele dá.

## 6. Duas vozes
Algumas peças guardam outra essência. Quem estudou três usos da matéria ouve uma dica. Cumprido o feito que ela espera, a peça acorda: `materiais.py face ITEM ESSÊNCIA` escolhe qual das duas fala, antes da luta ou do trabalho. Nunca falam as duas. A troca se vê.

## 7. A matéria crua
`materiais.py usa BEM [ALVO]`, só com o que ele já conhece. A barrilheira riscada na soleira guarda uma noite de acampamento dos mortos. O chá de erva-andeja leva quem dorme a um povoado vizinho, sorteado. O chapéu-de-coveiro aduba: devolve hoje a planta podada, e é o único jeito de desfazer um arranca. O lírio-cego apaga uma maldição, ou os encantos de uma peça, para sempre. O avô da mata comido diz onde e quando um morto morreu, e leva uma página do caderno.

## 8. A queimada
`materiais.py queimada ERMO`: floresta, campo ou serra, sem chuva, em 1 bloco. Madeira e erva vão a zero, o que cabe ali cai à metade por um ano, dois terços dos bichos fogem para o ermo vizinho (os que couberem lá; os outros somem dali). Uma vez em duas alguém vê, e não esquece. Do dia 60 ao fim do ano há pinho da queimada.

## 9. O que se mediu
A força de cada defeito que age na luta, em 1500 lutas iguais dos dois lados, cada um na cena em que ele cobra, nos níveis 13 e 40 (pontos de vitória a menos; o erro da conta é de uns 2 pontos). `python3 provas_materiais.py forca=1500` refaz a conta (uns 11 minutos).

| Matéria | Nível 13, simples e dobrado | Nível 40, simples e dobrado |
|---|---|---|
| ferro do vento | 4 e 4 | 0 e 0 |
| leite de surucucu | 2 e 3 | 3 e 2 |
| ferro-sineiro | 2 e 2 | 5 e 5 |
| cobre de brasa | 2 e 2 | 3 e 3 |
| carvalho do raio | 2 e 2 | 5 e 5 |
| estanho de corrente | 1 e 1 | 5 e 5 |
| ferro-ouriço | 1 e 2 | 2 e -1 |
| fio de trovão | 1 e 1 | 1 e 1 |
| ferro de estrela, candeia de cova | 2 e 2 | dentro do erro |
| prata de salina, lírio-cego, ferro cego | dentro do erro | dentro do erro |
| ouro de tolo, aço da geada, pele do lobisomem, pinho da queimada | nada no duelo | nada no duelo |

Os da última linha cobram, e a prova o mostra um a um, mas não mudam quem vence um duelo: gastam a peça, tiram a fuga e a rendição, ou pedem um crítico ou um fogo que um duelo quase não traz. Dobrar a dose quase não muda o duelo quando o defeito já cobra o que tem para cobrar na primeira vez. A essência ainda não soma força na luta nesta cópia (as leis dela são das áreas 5 e 6): a força da matéria com o seu poder tem de ser medida de novo quando elas chegarem.

Obrigação das áreas 5 e 6: quem acender a lei de uma essência na luta mede, antes de juntar, a essência somada ao defeito de cada matéria dela, nos níveis 13 e 40, contra o teto da categoria, e escreve o resultado nesta tabela. A prova de todo dia olha só três matérias, com 100 lutas e folga de 15 pontos: pega o estouro grosseiro, e não substitui a medida longa, que é do integrador (`python3 provas_materiais.py forca=1500`).

## 10. Como narrar
- Fale da matéria pelo sentido, antes do nome: o peso que não fecha com o tamanho, a neve que não assenta. O nome só na boca de quem sabe.
- O defeito aparece na cena antes de aparecer na regra: a comida que azeda, o sono que falta, o bicho que se vira para ele.
- Quem ensina o jeito ensina com a própria bancada, e pede algo por isso.
- Nunca diga que há segundo poder. No máximo, a peça "parece esperar".
