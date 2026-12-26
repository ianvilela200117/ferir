# 12 · AS TERRAS DE FORA: os registros, as cidades, o descobrir (reinos.py, reinos_cidades.py)
*(As leis, o tom, o cordão, a letra e as moedas; a mesa dos cinco e a guerra; as pontes, a cidadania e a terra: cada parte tem o texto dela nesta pasta.)*

## A regra
1. **Quatro reinos em volta de Belogar**: Orvália (sul), Quitânia (leste), Grundar (norte), as Sete Marés (oeste). Cada um tem uma lei que Belogar não tem, uma moeda que não é prata, uma coisa que falta e outra que sobra. No começo nada deles existe no mapa: só quatro registros, cada um com um cofre de 2500 de prata, que não conta na prata de Belogar. A prata de fora entra e sai pelo cofre; nenhuma nasce.
2. **O nome chega antes da terra.** Um sinal por vez, na notícia: um prego com sinete, uma conta de vidro que brilha, o sal com lacre, um mercador que compra dívida. Quando a notícia alcança o lugar onde ele está, o caderno abre a página daquele reino, e só o nome. Quem manda, o que creem e o que compram só se sabe indo, ou por quem veio de lá.
3. **O ritmo.** O sinal sai no dia da semana dele, pela fila de todas as áreas. Se a vez não vem em 5 semanas, ele sai assim mesmo, como conversa comum, sem ocupar a vez de ninguém: os quatro primeiros em cerca de meio ano, no pior caso. Sessenta dias depois do último sinal, se ele não foi atrás, alguém de fora bate à porta dele, uma vez.
4. **A mesma notícia muda com a estrada**: longe, chega torta ("dizem que..."); em cada fronteira, é contada do lado de quem conta. Comparar duas mentiras é um jeito de achar a verdade.
5. **26 cidades**; uma não se visita. Dormem até alguém chegar perto: aí nascem com nome, gente, cheiro e um problema, e o caixa sai do cofre do reino. O mapa, a tabela dos lugares da história pública, a capital e o feito das estradas contam só Belogar.
6. **Cada cidade tem uma coisa que só ela faz** (`reinos.py servico`). Sem palavra, diz o preço e o que dá errado; com ela, faz. Cidade sem serviço pronto mostra a cara e não oferece nada.

| Cidade | Só ali | O que custa ou dá errado |
|---|---|---|
| Altafonte | pedir à Mesa que uma lei durma para ele por 90 dias | só quem tem tom de canto (ou de fala, com sete curas); a chance é dita antes; uma vez por estação |
| Vau do Eco | na luta, feitiço de grau 0 ou 1 rola 1d6: no 6 fere em dobro, ou devolve a Mana | no 1 não sai (a Mana fica, a ação foi); vale para os dois lados |
| Lume de Baixo | acender claro apagado, 2 de prata cada, até 20 por semana | apaga de novo em 40 dias |
| Pomar dos Sete | aprender feitiço de grau 1 ou 2 da tradição dele em dois terços do tempo, sem prata | paga com uma lembrança: a pessoa dada vira estranha por 90 dias, e o bem que ela lhe quer não o ajuda |
| Barra Branca | a carga passa sem guia nem selo por 3 dias, 60 de prata | 15 em 100: o fiscal espera na praia, e ele fica procurado, com aviso |
| Mealha | ler no Muro a quem alguém deve, 10 de prata | quem pergunta fica anotado |
| Penhor da Ribeira | peça de prazo vencido, três por semana, a 70% | 1 em 4 de o dono vir pedi-la de volta |
| Trigais | 180 de comida em 60 dias, entregue num povoado, por 100 de prata | 1 em 4 de vir metade; estrada fechada, também |
| Juramento | a jura de linho entre dois | quem quebra perde um quarto do fôlego por 14 dias, e a notícia corre |
| Porta da Neve | saber se alguém passou pela Porta, 1 prego | o livro só conta quem cruzou |
| Fornalha do Meio | levar o fogo de 611: posto numa oficina, fogo de mestre por 28 dias, para todos | come 1 de carvão por dia; morre na chuva da estrada |
| Candeia | a sopa: 7 dias em que o primeiro bloco pesado do dia não cansa | no sétimo sonha com quem mais magoou, e acorda com 2 de cansaço; uma vez por lua |
| Poço do Eco | ouvir o que a peça esconde, 3 pregos | quem estiver perto também ouve |
| Livro de Pedra | quem fez, com quem aprendeu, a melhor obra, 1 prego | nome raspado não responde |
| Escória | refundir: a matéria toda da peça volta | a peça e a história acabam; núcleo, efeito e encanto não voltam |
| Foz da Penha | o barco sobe a Penha das Rosas ou a Várzea da Névoa | só se choveu nos últimos três dias; até 60 de carga |
| Cordame | prego de navio: 10 de metal Comum e 4 blocos por 9 furadas, uma vez por semana | a furada derrete e só vale nos portos |
| Porto Manco | ferida grave vira leve em 3 dias | deve-se uma mão de aço, e sem ela não há segunda vez |
| Dois Fiadores, Bigorna Velha, Sal Branco, Lanterna, Barra Grande | vivem nos comandos das leis (letra, toque, troca, feira, a lei da vez) | ditos lá |

7. **As duas matérias daqui**, na loja da terra delas: o **linho-de-jura** (Quitânia, Rara), que é o que a Jura de linho gasta, e numa peça bebe 2% do fôlego máximo de quem bate, no primeiro golpe certo de cada luta (cala-se lavando em água corrente); a **barba-do-fundo** (Grundar, Incomum), que faz a sopa de três dias em Candeia, e numa peça em uso faz a mágoa mais velha subir 1 a cada 28 dias (cala-se com um bloco ao sol). Entram com a tabela das matérias (área 1); sem ela, não existem.
8. **A mesa** tem 200 bytes para os reinos. O que prende vem primeiro (detido, a escolha dos dois juramentos, a expulsão, o dever); a linha que não cabe não apaga as outras: a mesa diz quantas ficaram, e `reinos.py ver` as mostra inteiras. A linha sozinha que passa do tamanho se corta por partes, com a mesma conta.
9. **Runal e Vila Quite** ainda não oferecem nada: dizem a cara que têm.
10. **`reinos.py quebrou N PESSOA`** é do Mestre: quando a cena mostra que uma jura de linho foi quebrada, ele o declara, e o resto é conta.

## Como narrar
- Uma cidade em três frases: o cheiro, o orgulho dito por alguém, e o que falta. A página do registro traz os três; o problema não se anuncia, aparece.
- O "?" fica. Todo comando que toca uma terra, uma moeda ou uma cidade de que ele não ouviu falar responde "? (disso ele ainda não ouviu falar)", e nada muda. Quando ele pergunta por um nome que não ouviu, a resposta é a mesma de um nome que não existe.
- O sinal é coisa na mão de alguém, nunca aviso: o padeiro com a conta de vidro que não quer gastar.
- A lei se mostra antes de se cobrar. Quem chega ouve a pergunta; o castigo só vem para quem ouviu e fez.
- No Vau do Eco, dizer o dado de cada truque: o jogador tem de poder decidir se arrisca.
- O dono do penhor não é vilão: era do pai, e ele traz a prata.

## Um exemplo
Castro Branco, semana de feira. O padeiro mostra na palma uma conta de vidro que não apaga: um homem de roupa clara pagou o pão com aquilo e foi embora para o sul. "Gastar eu não gasto. Guardar, minha mulher não quer." O caderno abre: *Orvália*. Nada mais se sabe.

## Os números que o Mestre pode dizer
Cofre 2500 por reino · sinal a cada semana no mais depressa, 5 semanas no mais devagar · sopa 7 dias · brasa 28 · claro 40 · estranheza 90 · colheita 60 · penhor 70%.
