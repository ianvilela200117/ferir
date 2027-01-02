# 15a. AS MISSÕES COM MOTIVO E O PEDIDO DE CONFIANÇA (`tramas.py`, `tabelas_tramas.py`; prova: `provas_tramas.py`)

**Em uma linha:** quem pede tem um porquê, saber custa, a mesma missão acaba de vários jeitos, e todo jeito cobra alguma coisa.

Este é o módulo principal da área 15. As quedas (cela, cativeiro, dívida, degredo) estão em `15_quedas.md`; os casos, a marca e quem paga, em `15_casos.md`. Tudo se chama por `python3 tramas.py ...`. Sem o marco da etapa, nada disso existe.

## A missão com motivo
1. **Nem toda missão tem.** De 25% a 40% das missões de gente trazem um motivo, dos 20 que há; ele sai da alma de quem pede (o que quer, teme, nunca faz, deve ou esconde); se nenhum dos dela cabe hoje, é a história da casa ou do lugar: um dos outros que caibam no papel e na gente em volta. Os três motivos que só cabem com uma pessoa no alvo, ou a levar, entram sempre na escolha desses papéis. Na escolta com história, quem viaja é alguém da casa de quem pediu. As outras são só o que o papel diz; 1 em 8 dessas traz uma complicação. Papel sem motivo também responde à pergunta: não achar nada não prova que não há.
   **O motivo combina com a coisa.** O que se diz, o que se vê e o que se descobre falam do que o papel pede: história de anel, só com o anel; de pelo gasto na nuca, só com bicho de pelo; de carne, só com bicho que se come. O motivo que serve a uma coisa só entra na escolha sempre que ela aparece, e o que serve a vários papéis tem a fala própria de cada um. O que fala da paga em prata (a que não é de quem paga, a do último gosto) não entra em papel que paga em cama, em matéria ou em ensino; o que fala de rastro e de sangue, no `matar`, só entra se o alvo é bicho ou gente, nunca uma casa inteira.
2. **O freio.** Das 20 últimas missões de gente, com 7 que já têm motivo, a que nasce é só o que diz. Um motivo não volta enquanto estiver entre os 9 últimos que saíram no mundo, nem antes de 42 dias, se nasceu onde o personagem podia ver. A até 2 estradas do personagem, no máximo 4 abertas ao mesmo tempo, e uma nova a cada 2 dias (com 3 e 5 dias, só 18% dos papéis perto dele tinham motivo). Se ele acaba de cair (cela, oficina, degredo), perto dele só nascem as leves.
3. **As três pistas.** Duas bastam para saber:

| Pista | Comando | Custa |
|---|---|---|
| a boca | `pergunta MID` | nada, uma vez por missão: Percepção contra 24, mais 2 por fundo do motivo. Falhou: a frase vem igual, sem aviso de que há algo nela |
| a rua | `rua MID` | 1 bloco, o mesmo teste. Fala quem tem laço ou mágoa com quem pede; sem isso, o taverneiro, o ancião, o sacerdote, o mercador ou a guarda |
| a mão | chegar ao lugar, ou receber a coisa | o caminho |

   Quando o motivo tem duas leituras, `pergunta MID cara` (ou `cara conta`) pergunta na cara qual delas é.
4. **A cláusula**, uma por missão, antes de tomar: `clausula MID vivo | abrir | parar | dizer | testemunha`. Aceita, a paga cai a 80% e o fim combinado não tem castigo de quem pediu. Recusada, a paga cai a 90%. Só vale onde diz alguma coisa: `vivo`, com bicho ou gente no alvo (caça, matar, escolta, ou uma ameaça que tem dono); `abrir`, com coisa a levar (não na caça, no matar nem na escolta). Fora disso o comando recusa, diz quais cabem, e nada muda. A `testemunha` vale também na missão sem história: o que a bolsa de quem pede já não tem, o lugar adianta.
5. **Os fins.** `ver MID` mostra os que se conhecem, com o preço. `python3 missoes.py fim MID LETRA` fecha; `missoes.py entrega MID` é o fim do papel.

| Fim | Precisa | Dá | Cobra |
|---|---|---|---|
| como foi pedido | o que o papel pede | a paga | o que estava escondido passou pela sua mão |
| entregar e dizer que sabe | 2 pistas | a paga e um favor | 1 bloco de conversa; quem deve por medo se livra na segunda vez |
| contar a quem sofre com isso | 2 pistas | a memória da pessoa do meio | 1 bloco; sem paga; farpa de quem pediu |
| dar outra coisa no lugar | 1 pista, Forja 2, 1 de metal | a paga | 60% de verem, menos 10% por grau de forja (nunca abaixo de 10%) |
| ficar com a coisa | nada | a coisa | farpa, e alguém procura |
| devolver a quem é de direito | 2 pistas | a gratidão | sem paga |
| deixar ir | estar lá | a pessoa do meio lembra | sem paga; quem volta nem sempre volta bem |
| dizer o preço da verdade | 2 pistas | a paga sobe a 1,5, até o que quem a paga tem na bolsa (em missão de levar, quem recebe), por um pedido médio, uma vez; se não sobe (também na paga em troca), a tela diz e o fim não se dá | falhou, a paga fica e fica a mágoa (a tela diz antes). Não fecha a missão |
| pôr do seu | 1 pista | os dois lembram bem | a prata sai da sua bolsa |
| resolver na bigorna | 1 pista, Forja 2, 2 de metal | a paga e a memória | 2 blocos; a obra que falha leva a matéria |
| chamar quem manda | 2 pistas | a rua | sem paga; a lei leva também quem precisava |
| levar com você | estar lá | a maior memória | 1 de comida por dia, 28 dias; alguém procura |

   Cada motivo oferece o do papel e mais dois a quatro destes, às vezes com preço próprio (a tela diz): quem devolve a moeda a mais volta e conta na frente de quem a pôs, 2 blocos; quem vai buscar o corpo gasta 2 blocos; quem poupa o alvo que não era para matar recebe só metade. Nenhum fim é melhor que todos os outros na paga, na memória, no tempo e na conta que volta, e nenhum perde de outro nas quatro.
6. **A complicação** (16 delas) aparece ao tomar, no caminho, no lugar ou na entrega, com três saídas: `passo MID LETRA`. Metade das missões com motivo traz uma. Várias se evitam com a cláusula ou a pergunta certa. A que acaba com a missão, a que volta e a que é contra a lei daqui dizem isso.
   **A letra diz tudo antes.** O que ela custa na hora (blocos, prata, comida, matéria, cansaço) sai escrito, tirado do próprio efeito, e em quanto a paga fica. A que rola um dado diz a quem se pede e de que tamanho é o pedido, ou o atributo e o número, a chance em %, o que sai se passar e o que custa se falhar; depois do dado, a tela diz qual dos dois saiu. O número é o que entra: se a bolsa de quem paga não alcança, a letra diz o que ela alcança, e "a paga sobe um quarto" só se diz quando sobe.
   **A prata que alguém oferece é a que ele tem.** O segundo que lê o papel cobre a paga até metade da bolsa dele (é quem mais chega perto; com menos de um terço da paga, ninguém se mete); na mesa com os dois, cada um paga metade do que disse, e a missão acaba. O dobro na estrada só se oferece onde o lugar tem o dobro. A aposta é de 10, ou do que o rival tem, e se acerta uma vez: na sua volta, ou no dia em que ele voltar antes, tenha a missão acabado como for. A paga dita diante de alguém conta o que o lugar adianta. O fim que rende prata a mais (a sobra) diz quanto, e o ganho sai do que sobra na bolsa de quem pediu depois da paga. O fim sem paga diz quem fica grato e quem guarda mágoa, a quem já sabe o porquê; a quem não sabe, "quem fica grato: ?". O `ver` mostra a aposta pendente.
   **Na estrada, a viagem para** no bloco em que a complicação aparece: escolhe-se a letra, e `viagem.py segue` continua.
   A **revista** segue a lei do lugar: levar coisa que o reino proíbe, ou ser procurado ali, é achado na certa; no reino que tem lei escrita e não proíbe o que você leva, não dá em nada; só em Belogar, que não a tem, é 1 em 6.
7. **A conta volta.** De 5 a 60 dias depois, pela caixa ou pela rua: alguém protege o que você sabe, devolve o que perdeu, vira a peça falsa na mão, vem perguntar pelo que você levou, bate à porta ferido, volta, ou deixa uma coisa sem bilhete. A tela da missão diz só que "isso pode voltar". Até 6 contas ao mesmo tempo, e uma por semana.

## O mundo usa também
- **O rival** que toma a missão escolhe o fim pela alma dele: o primeiro que bate com o que ele quer, teme ou nunca faz; senão, o do papel. Quem poupa o alvo não o mata antes.
- **O papel que ninguém pega acontece.** Vencido o prazo, a coisa se cumpre sem ele, e a notícia corre. Se ela mexe num preço, a praça mostra: o multiplicador ao lado do preço do dia é o preço sobre a base, com a loja, o reino e o boato juntos.

## O pedido de confiança
1. **Não se repete.** Os seis tipos (visita, entrega, recado, caça, segredo, vingança) têm 22 versões ao todo. Quem pede não repete a versão que outro tem aberta, nem uma fechada há menos de 182 dias; se a versão falta, muda o tipo.
2. **O segredo se guarda, e vence.** Passado o prazo do pedido, calar está feito, e a tela diz. Volte em 14 dias a quem pediu, e cumpre como sempre (`classe.py`). Não voltou: a falta.
3. **A tentação.** Uma vez por pedido, por volta de 60% do prazo, alguém pergunta ou paga pelo que lhe confiaram: calar, contar, ou usar (a tela diz quanto dá). Sem resposta em 2 dias, calou.
   - **Calou:** quem pediu lembra 2 a mais.
   - **Contou:** a cada semana, 1 em 3 de que quem pediu saiba. **Usou:** em 14 dias, sabe. `passo PESSOA a` conta antes, e dói menos.
4. **A caixa não repete:** o mesmo pedido, da mesma pessoa, com a letra ainda aberta, não entra duas vezes.

## As quatro cenas
O homem que veio do mar (ao chegar a um povoado das Marés: 1 em 4, nunca duas em 182 dias), o ladrão que a vila escolheu, o osso de todos, o nome que não se conhece. Duas ou três saídas, com o que custam escrito; `passo NOME_DA_CENA LETRA`. Todas abrem sozinhas: o ladrão, ao chegar a um povoado (1 em 20, uma vez por ano; a área 3, quando chegar, a chama no lugar da chance); o osso, ao chegar com ele a um lugar de santuário (uma vez em 91 dias; a matéria vem com a área das essências); o nome, numa noite de lua cheia (1 em 4, uma vez por ano, e pede a vez da fila). Sem resposta em 7 dias a cena passa; a do ladrão, em 14, e aí vale o silêncio: a vila decide.

## O peso
A MESA leva no máximo 250 bytes desta área inteira (as três partes juntas). Uma trama por vez em cena.
