# 16 · A MARCA (marca_viva.py, tabelas_marca_viva.py)

Vale só no mundo com a etapa da variedade. Os comandos são de `oficina_viva.py`; o `responde XID LETRA` das portas também.

## O sinal
- Toda obra sai com o sinal do martelo, ou sem nada. Na bancada, com a peça na mão: `sinal ITEM poe` (1 bloco), `tira` (1; a loja paga 5% a menos), `costura` (1; só antes de a peça sair da mão dele pela primeira vez), `fecha` (2; fecha a costura), `segundo "NOME"` (8 na primeira vez, 1 depois), `muda` (8; a obra velha dele perde 10% do preço e toda cópia fica conhecida), `mansa` (2; arma Rara ou melhor de vida, elo, silêncio ou tempo, depois do primeiro dilema de não matar).
- Gesto de 8 blocos (`segundo` na primeira vez, `muda`) e `refaz` dizem o custo e só começam com `sim` no fim.
- Gesto longo que o corpo interrompe guarda os blocos feitos; o mesmo comando segue.
- Trabalho de vários blocos (gesto, `refaz`, volta, encomenda): a matéria da volta e da encomenda separa-se no primeiro bloco e volta à carga se o trabalho não acaba; tudo o mais faz-se no último, com o mundo daquela hora. O que a noite do meio cobrou, levou ou mudou fica feito. Se então já não cabe (quem pediu se foi, a peça mudou de mão, a bolsa encurtou), a tela diz por quê e nada se entrega.
- A Jura do Nome Calado proíbe `poe` e `segundo`. `confessa` diz na praça que o segundo sinal é dele. De 28 em 28 dias, com duas peças de cada sinal na mesma loja, 1 em 12 de alguém ligar os dois (`duvidosa` +2).
- Quem sabe que uma peça é dele: a peça assinada diz a todos; raspada, a ninguém.

## Olhar (`olha ITEM`, 1 bloco)
25% + 15% por mão de forja, até 95%; a própria costura dá certeza. A chance sai antes do dado. Uma vez por peça (duas com aprendiz presente). No erro, a tela é a mesma para peça dele e peça falsa.

## O que se diz
Sete dizeres, força 0 a 5 por lugar; com 2 ou mais, manda o mais forte (empate, o mais novo). Nascem do que as obras viveram, chegam aos vizinhos no mês, e perdem 1 a cada 56 dias sem fato novo. Mexem em 5% no que a loja paga por obra assinada dele e em 6 pontos na chance de conversa (dita na tela).

## A falsa
Um falsário por vez. Nasce com três obras dele de Incomum para baixo em outras mãos e nome feito (dizer 3 ou fama 10), 91 dias depois do fim do anterior. A cada 14 dias forja pelo caminho normal: matéria do estoque e prata da bolsa dele. Peça falsa pode abrir no primeiro uso (rola uma vez). Provas: `olha` em duas cópias, `imitador caminho` (1 bloco), `imitador ferro` (1), `imitador medida ITEM` (1: a obra sua que serviu de molde, com quem a tem, contra uma cópia já reconhecida), `imitador olho PESSOA`, depois `... sim` (1: um pedido pequeno, com a chance na tela; só quem vive na cidade certa viu); duas dão o nome. A errada só diz que não serviu. Respostas: `imitador denuncia|banco|parte|praca|cala`, e `sinal ITEM muda`. A denúncia tira de verdade o ofício do falsário pelos dias que a tela disser, e tudo o mais que a tela disser dela acontece no mundo. A cópia sai com a mesma matéria, trato e liga do molde, e só `olha` a distingue. 91 dias sem resposta, depois de ele saber: vender obra assinada na cidade do falsário chama a guarda (crime `selo_falso`).

## O quebrador
Só com a farpa da mão armada de pé. Compra a obra dele mais barata ao alcance, com a própria prata, e a quebra na praça, uma a cada 28 dias; sem prata, o lugar enche um pote (2% da prata da loja por semana). Cada quebra soma `mata`. Acaba quando a farpa sai. Nunca no mesmo ano do rival que quebra (`oficina/quebra_ano`).

## As voltas
Uma aberta por vez; a mesma não volta em 182 dias. Prazo 14 dias, letras a, b, c; calado vale `z`. Quem bate e quem a letra usa têm de estar ali (a regra inteira na parte 1, "Quem está presente"). Precisa de quem traga (vivo, a até 3 estradas, que saiba de quem é a obra). Todo custo da letra está na linha dela. Forjar outra igual (em `salvou` e `dois filhos`) custa a obra inteira: a matéria da peça, os blocos pesados da categoria (1, 3 ou 9) e a mão que ela pede; a letra não aparece se a peça é Épica ou melhor, tem matéria com nome ou efeito, ou pede mais mão do que a dele. A peça no prego: resgatada para guardar, em 28 dias o dono paga e leva, com os dois juntos (se um falta, espera-se mais 28), ou ela volta à loja (e a prata do resgate não volta); a que ele guarda na própria arca está guardada: sai dela e segue o mesmo caminho; quem deu fim a ela perde a confiança do dono, e a praça ouve. Gatilhos: salvou (armadura ou escudo dele, o dono saiu com 1/4 da vida ou menos), inocente, dois filhos, quebrada, no prego, sem sono, do mestre, altar, assinada, juízo, à venda e bandeira (só a peça que alguém TOMOU: a dada, a comprada, a herdada são de quem as tem), basta. `contra` não é porta: é o +2 de defesa na luta.

## As encomendas com dilema
Só sem outra encomenda aberta. Porta de 7 dias: `a`/`b` aceitam (ou `b` só pergunta, e a porta volta com `a` e `c`), `c` recusa, calado vai a outro. As duas pesam igual: quem pediu leva a mal, e a porta o diz nas duas letras. Recusar ou calar a quem tem menos de 25 de prata faz também a praça dizer que você cobra caro (e a porta avisa); nunca no trabalho sujo (`SUJO`: ferros, nome alheio, terceiro golpe, cadafalso, santo). Aceita, entrega-se em `entrega [ITEM [ITEM]] como=PALAVRA`, no lugar de quem pediu, com essa pessoa ali e livre (no `os_dois`, as duas). `como=recusa` vale por recado, de outro povoado. Morto quem pediu, ou ausente no fim do prazo, a encomenda acaba sem pena; morta a segunda pessoa, é uma arma só. O prazo corre também com ele na estrada ou preso, e o aceite di-lo. O aceite e o `marca` dizem a mesma coisa: quantas peças, de que tipo e categoria (ou a matéria e os blocos), o comando com o número certo de ITEM, e as palavras; `como=recusa` desdiz. Prazo vencido pesa; o serviço começado no prazo não vence na bigorna, mesmo que a noite caia no meio dos blocos, e os blocos feitos ficam guardados se a entrega não couber no fim.
- As palavras da bigorna são as da letra aceita. Com o seu nome (`nome_alheio` b): `assinada` (só o seu sinal) ou `memoria` (o seu sinal, e por dentro o nome do mestre morto); as duas cumprem. Com a Jura do Nome Calado essa letra não existe. Uma arma só no `os_dois`: `uma_costura` é ela levar o ponto fraco.
- O que a entrega leva (metal e blocos, em `ferros`, `santo` a, `pagina` a, `prego` a e c) está escrito na porta, em "[na entrega, leva ...]".
- `santo`: a relíquia sozinha não dá as doze pontas; `a` derrete e completa com 1 de metal seu (`lasca`: as pontas saem mais finas, e ele não gasta metal). `b` forja as doze só com metal dele.
- `pagina`: só vem se há no caderno uma página que quem pede não sabe, e a porta diz qual; com a página certa, ela passa para o caderno de quem pediu. `dote` só se entrega como tratado ou se recusa: a letra de ouvir a noiva saiu, porque nada cumpria.
- `os_dois` e `terceiro_golpe` só vêm se há a outra pessoa.
- `prego` b (vender ao tropeiro) custa o mesmo metal e os mesmos blocos da ordem do reino, e paga até 12 de prata, do que houver no lugar, dito na porta. Sem o metal, ou sem prata no lugar, a letra não aparece.
- O que se fez chega depois, por gente e por notícia.

## Na luta
- +2 de defesa contra arma que ele mesmo fez.
- `chamar costura em NOME` (1 ação, colado): meio dano; acertou, a peça dele cala os efeitos, o dado desce um degrau e a proteção cai à metade. Uma martelada por peça por luta (`S['martelada']`, anotada em `peca/IID.usou`). O inimigo que achou a costura faz igual.
- A peça que não mata derruba e deixa vivo, e não abre corte que sangre; `meia` falha 1 vez em 4; não vale contra o que não tem vida.

## Medida (luta.duelos, homem contra homem do mesmo degrau, 300 lutas e de novo em 200, semente fixa)
Obra própria na mão do outro: +1 a +8 pontos de vitória (200 e 300 lutas). Com a costura, total de +3 a +7. Arma sem efeito: o ganho da costura sobre o +2 fica dentro do ruído.

## Acertos (valem por cima do de cima)
- A peça falsa mostra-se como a dele em toda tela até `olha` acertar.
- Fatos sem cena: todo mês, cada peça dele em mão alheia apara um golpe (26%; gasta 2), parte-se (3% Comum, 1,8% Incomum, 0,8% Rara para cima) ou é tomada (1,2%). No mundo todo, até 3 partidas e 2 tomadas por ano, e nunca uma partida nova enquanto a última espera a porta. A primeira volta boa da entrada é certa.
- Cada perda se diz: no dia, com o dono no lugar dele (quanto de durabilidade foi, e o que fazer); de longe, por notícia que anda na estrada. `marca` lista as partidas de que ele já sabe.
- A gente cuida do seu ferro: peça dele com metade ou menos da durabilidade é consertada na oficina do lugar, à custa do dono (até meia bolsa, pelo preço de `oficio.py consertar ... pago`), se a oficina alcança a categoria. A partida espera 56 dias a vez de vir à porta antes disso.
- Conserto que a área faz (refazer, a gente que cuida do seu ferro, as voltas que consertam) pergunta antes à área dos materiais (`obra.recusa`, o defeito, a matéria proibida) e avisa depois (`conserto`). Recusado, nada se gasta.
- A mesma volta não se repete com a mesma peça; a mesma encomenda não volta pela mesma pessoa.
- Encomenda: a lista do que cumpre o pedido e do que se cala está escrita à mão em `marca_viva.py` (`CUMPRE`, `CALA`).
- `refaz ITEM` (3 blocos e 1 da matéria principal da peça: madeira no arco, couro na armadura de couro), com o dono presente: refaz sem cobrar a peça partida que leva o sinal da casa. A praça ouve que ele responde. Vale igual para a cópia, com a mesma tela.
- O que mais alimenta os dizeres: dar uma obra (`da_gente`), recusar ou pôr a preço caro o ferro a quem tem menos de 25 de prata (`caro`), refazer (`responde`).
- A arma que não mata e o dote são obras Raras: a bolsa de quem pede dá até 60%, e o cofre do lugar completa com até 20% do que guarda. A porta diz quanto é de cada um.
- O que cada letra tira (quem leva a mal, o que a praça passa a dizer, agora ou depois, o prazo do aceite) sai de uma conta só, `_tira`, e é acrescentado à letra e à palavra da bigorna; a tabela é `TIRA`, em `tabelas_marca_viva.py`. A mesma pessoa que leva a mal por duas razões diz-se numa frase só (`LEVA_A_MAL`): hoje, ou com a entrega, e outra vez se ele não entregar. Letra nova que tire algo entra ali; `provas_casa_letras.py` P7 mede o save e derruba a que calar.
- A prata e a matéria de cada letra saem escritas na porta, e é esse o preço cobrado. Toda chance escondida é dita antes (mentira no juízo, falha que alguém conta, nome alheio, prego).
- Dilema: só pede quem paga ao menos a metade da conta da tabela; bolsa curta diz-se na porta; na entrega, sem prata, nada sai da mão (`entrega ... como=X assim`, esperar, ou `como=recusa` sem pena). A prata não se reserva no aceite.
- O `b` que só pergunta custa o que diz e a porta volta sem ele.
- `sinal nova`: as praças deixam de dizer o que diziam; `sinal herda`: seguem dizendo, e fica a punção.
