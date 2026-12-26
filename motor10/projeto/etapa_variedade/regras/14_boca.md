# 14c. A NOTÍCIA QUE MUDA DE BOCA (`boca.py`, `tabelas_boca.py`; prova: `provas_boca.py`)

**Em uma linha:** a mesma notícia chega diferente conforme quem a conta e quantas estradas andou; antes de agir por causa dela, pergunte quem contou.

## A regra
1. **O texto gravado não muda.** O que muda é o que se ouve num lugar. Quem conta é uma pessoa viva dali, e a MESA diz quem: "**Tisso, da taverna:** ...". A mesma notícia, no mesmo lugar, sai sempre igual. Nada rola dado.
2. **Quem fala primeiro** é quem tem laço ou mágoa com alguém da notícia: o amigo põe nele o mérito; o magoado, a culpa. Se não há ninguém assim, fala uma das bocas do lugar.
3. **Quanto muda.** Onde nasceu: só o tom, os fatos certos. A uma ou duas estradas: a 1ª troca da boca. A três ou mais: também a 2ª, e a frase começa por "dizem". A janela do mundo sai sempre certa.
4. **Quem morreu** é dito com o nome certo a uma ou duas estradas. A três ou mais, pode virar um parente. Se é laço do personagem, de longe não vem nome nenhum, nem outro nome: "morreu alguém da casa de X".

| Quem conta | 1ª troca | 2ª troca | O que acerta sempre |
|---|---|---|---|
| taverneiro, bardo | o número dobra e o bicho cresce | uma testemunha que não havia | quem ganhou |
| mercador, barqueiro | some com o nome | o porquê vira dinheiro | a estrada, o preço, o dia |
| guarda, capitão | a culpa é de gente de fora | tira a falha da guarda | o lugar |
| sacerdote, benzedeira, druida | o motivo vira castigo ou graça | o vencido vira pecador | quem ficou para trás |
| ancião, escriba | troca a pessoa pelo pai ou pelo avô | junta com caso antigo | a casa e a peça |
| lavrador, pescador, lenhador, mineiro, caçador, curandeiro | esquece o nome | o dia escorrega uma semana | o bicho e o ermo |
| criança, aprendiz | cala o que é grave | troca quem começou | um detalhe que ninguém mais conta |
| senhor, nobre, mestre de guilda | o mérito é da gente dele | o povo vira multidão | quem mandou |
| ferreiro, coureiro, alquimista, encantador, mago | só fala da peça | a categoria sobe uma | quem forjou |
| ladino, bruxa, aventureiro | põe mais gente do que havia | inventa a paga | o culpado |

## Duas bocas
`python3 alma.py bocas` (sem gastar bloco): as notícias daqui em que cabe outra boca, com o número, e o que ele já sabe de cada boca do lugar. O que não sabe é "?".
`python3 alma.py bocas NÚMERO` (1 bloco): ele ouve mais duas bocas, de tipos diferentes. **O que duas dizem igual fica certo**, e dali em diante a notícia sai certa nesses campos. A boca que ele pegou errando vai para o caderno. Pode repetir enquanto houver boca de outro tipo. Se alguém pôs nele uma culpa falsa, ela cai ali, e ele sabe quem a pôs.
**Quando vale o bloco:** a estrada fechada, quem armou a mão, quem morreu, de quem é a culpa. Para um javali, não vale.

## A sua versão
`python3 alma.py versao NÚMERO JEITO`, até 3 dias depois do fato; uma por notícia; não gasta bloco; com `conta` no fim, só mostra o que rende e a chance de cair. Só muda os lugares aonde a notícia ainda não chegou.
- `maior`: a história cresce. +1 de fama em cada um dos 3 próximos lugares. É mentira, e só cabe uma a cada 28 dias.
- `outro=PESSOA`: o mérito é dela. +1 de fama a ela nos 3 próximos lugares; tira a farpa de quem se sentiu roubado.
- `culpa=PESSOA`: uma pessoa em cada um dos 3 próximos lugares passa a pensar pior dela (−1). É mentira.
- `calo`: a notícia para onde está. Quem já ouviu continua sabendo.

As duas mentiras podem cair: **10% em cada lugar** aonde cheguem, e **25%** onde esteja alguém que viu, um laço de quem viu ou um laço de quem foi citado. Vale por todos os lugares da estrada, não só pelos 3 que rendem: a história aumentada dá fama logo e, na maior parte das vezes, cobra uma parte depois. Caiu: fama −2, quem foi citado guarda a farpa da mentira, e a queda vira notícia. Se um bardo amigo leva a versão, ela não cai nos 4 primeiros lugares, e é ele quem conta.

## O mundo faz igual
O boato do inimigo é uma culpa pendurada na próxima notícia que cita o personagem (a de até 3 dias, ou a que nascer nos 28 seguintes). Casa e reino também põem na notícia a versão que lhes serve. Quem conta uma história antiga não repete nenhuma das 60 últimas do mundo, e prefere a da própria casa ou do lugar. Três bichos mortos no mesmo ermo em 28 dias viram uma linha só, com os nomes (e o de quem forjou, se o ferro era todo da mesma mão). A MESA mostra até cinco notícias, e não seis; e tudo o que esta área soma a ela (as bocas e a linha dos laços) cabe em 250 bytes por dia: quando passa, a frase perde primeiro a segunda troca ou o fecho, depois o resto do enfeite, depois o ofício de quem conta. O fato não muda, e a frase inteira está no `noticias.py ver` e no `alma.py bocas`.

## Como narrar
- Diga quem contou, e com que cara. O erro é da boca, e o Mestre não avisa que é erro: a tabela acima é o que o jogador aprende com o tempo.
- Não ofereça `bocas` a cada notícia. Ofereça como letra quando o errado custa caro.
- Se ele agir pela versão torta, o mundo responde ao que houve de verdade. O texto certo está em `noticias.py todas` (só o Mestre).
- A boca fala como a pessoa que é: a frase da MESA é o miolo; o resto da fala é da cena.

## O que as outras áreas chamam
`fato(n, E)` os campos da notícia · `confirma_ef(E, nid)` a notícia fica certa · `versao_ef(E, nid, jeito, de, quem=, bardo=)` · `planta_ef(E, nid, de, frase, boca=)` a frase de casa ou reino · `cala_ef(E, boca, dias)` uma boca sem assunto · `boato_ef(E, de, sobre)` · `noticias.nova(..., f=dict(m=, quem=, com=, de=, peca=, mandou=))`, opcional: quem faz nascer a notícia diz os campos, e a boca não precisa adivinhar pelo texto (`m='segredo'` só existe assim).
