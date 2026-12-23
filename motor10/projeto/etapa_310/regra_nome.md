# O NOME NA LÂMINA (a equipe, a frente NOME): o texto da regra, para a junção

Três coisas que a pesquisa trouxe (as propostas 1, 7 e 8): a peça que ele fez continua a viver depois da venda; o boato de glória e a alcunha que vale; o orgulho da obra.
O código: `nome_lamina.py` (a regra), `tabelas_nome.py` (os números e os textos), `provas_nome.py` (NO1 a NO16). Os ganchos nos outros arquivos levam o comentário `# (a equipe, nome)`.
O marco: `entrada/nome` (só o marco: nada nasce, nada muda de mão, a prata não se mexe). Sem ele, nada disto acontece e ninguém sente.

---

## A. O texto do capítulo (entra no `REGRAS.md` como capítulo novo; NN é o número que a junção der)

## NN. O nome na lâmina, o boato de glória e o orgulho da obra (a equipe, Dia 310)

### NN.1 A peça que ele fez continua no mundo
**Vale para as peças de todo personagem do jogador, vivo ou morto.** As do ferreiro morto ainda estão nas lojas: elas ganham dono, e quem nasce depois as encontra na estrada.

- **A compra.** Uma vez por semana, cada povoado com **arma** dele na prateleira rola **1 em 3**, e o mundo inteiro não faz mais de **2 compras por semana**. Compra quem luta com arma (o aventureiro, o guarda, o capitão, o caçador, o senhor, o nobre, o mestre de guilda, o ladino; quem usa foco, não), mora ali ou a até **2 estradas**, tem arma de categoria menor, tem na bolsa a **prata do preço cheio**, e só se a peça **sobe a chance dele em 5 pontos ou mais**. Vem primeiro quem já usa a família da peça. A prata sai da bolsa dele e entra no caixa da loja: nenhuma prata nasce. Pelo guarda e pelo capitão sem dinheiro paga **o senhor do lugar**, uma vez por mês, e o senhor não desce de 100 de prata.
- **O afilhado.** `python3 gente.py dar PID ITEM`: ele dá arma, armadura, escudo, foco ou amuleto a quem está junto. Se é melhor para a pessoa do que a que ela tem, **entra em uso na hora**; se não é, ela guarda, e a mesa diz por quê. O fato bom pesa de 1 a 5, pelo valor da peça, e conta um presente por semana. Quem tem na mão uma arma maldita que não larga guarda a nova. O motor recusa: a peça em uso, a quebrada, a maldita, a que está num ajuste aberto, a que essa pessoa encomendou (essa se entrega, e ela paga), a que não cabe no corpo, o escudo para quem luta com as duas mãos, a criança, e quem não está junto. É o caminho da Rara, que novato nenhum paga: um novato com uma Rara da família dele passa, em média, de 4% para 34% contra três lobos, acima dos 25% que ele ousa.
- **O uso.** A peça em uso entra na conta do motor (a chance da missão, da masmorra, da estrada). **A ronda do guarda soma a categoria da arma**, se ela saiu da mão de um personagem do jogador.
- **O feito.** Contam a missão, a masmorra, o chefe, a ronda que limpa a estrada (uma vez por mês em cada peça), feitos por conta de quem usa a peça (na luta ao lado do personagem, o feito é do personagem), e **a fera sozinha**: a cada **28 dias**, o dono que vive da caça vai atrás da maior fera do ermo vizinho que a ousadia dele aceita, com a chance da conta. **Venceu:** uma fera a menos no ermo, a caça vendida em casa, +1 de fama para ele, e a notícia com o nome de quem forjou. **Perdeu:** volta ferido; **1 em 10 morre**, e a peça fica onde ele caiu. Nessa semana não rola a morte da caça comum. Todo feito entra na história da peça (`itens.py janela ITEM` mostra as últimas linhas) e, **uma vez por semana no máximo**, dá ao ferreiro vivo **+1 de fama e 5 de experiência** (longe dali, a mesa diz só a fama: quem foi e onde, a notícia traz). Quem jurou o Nome Calado não ganha nem a fama nem a notícia.

### NN.2 O que volta para ele
- **A carta.** No máximo uma a cada **28 dias**, e só se não há encomenda aberta. Escreve quem mora a até **4 estradas**, tem a prata e soube de um feito dos últimos 28 dias. Quem fez o feito pede o que lhe falta da mesma mão: a armadura do tronco, o escudo, ou a arma de uma categoria acima. Quem só ouviu pede uma da família que ele usa. Paga **0,9 do valor** (a loja paga de 0,4 a 0,6), em **42 dias**, até o Épico; entrega-se lá, com `oficio.py entrega ITEM`. Aceitou e não entregou: −2 na memória de quem pediu. A mesma pessoa só escreve de novo depois de **168 dias**.
- **O núcleo que bate à porta.** O aventureiro que ganhou um núcleo e ia à capital forjar procura antes o personagem, se: a mão dele na forja é Treinado ou mais e não é menor que a do melhor ferreiro da capital; o nome dele já chegou aonde o aventureiro mora; ele está a até **6 estradas**; e não há encomenda aberta. A carta oferece o núcleo e a obra: **63 dias**, a peça da categoria do núcleo, e a paga que o ferreiro da capital teria (8% do valor da peça: perto de 520 de prata na Épica). O que fecha a conta é a **entrega** (`oficio.py entrega ITEM`), com a Épica daquele núcleo ou com outra que ele já tenha; a arma dada de presente não conta. **Não entregou, e o núcleo está inteiro:** o dono o busca, e lembra (−3). **Não entregou, e o núcleo sumiu:** −5, 10 de fama a menos e uma alcunha ruim; e, aonde ela chegou, ninguém deixa outro núcleo com ele. Se quem escreveu morre, ou leva o núcleo a leilão, antes da resposta, a carta já não vale; se morre depois do sim, o núcleo fica com o personagem.

### NN.3 O preço de ter o nome na lâmina
- **A mão ruim.** Uma compra em seis não é compra: a peça **some da prateleira** e vai para o bando de uma estrada dali (onde não há bando, a compra é compra). A mesa diz que sumiu; quem a tem é segredo do Mestre, também na janela da peça, até ele saber: a notícia do crime chega, o guarda pergunta, ou ele a vê na mão de um deles na estrada. Enquanto está com o bando, rola **1 em 4 por semana** um crime falado (no máximo um a cada 28 dias no mundo): a notícia sai com o nome de quem forjou, e até **3 pessoas** do lugar lembram (**−2** cada uma). Se há guarda, ele vem perguntar, por carta: **(a)** conta como é a peça: por 28 dias a ronda dali soma **+3**, e, se a ronda a traz de volta, o lugar esquece o mal; **(b)** nega: acreditam **metade das vezes** (com o sinete dele na peça, nunca), e aí o lugar esquece o mal; o guarda que não acredita lembra (−2).
- **A volta.** A ronda que vence o bando traz a peça com a chance de quantos caíram sobre quantos eram. Se o bando acaba, ela aparece na loja do lugar. E o encontro da estrada avisa: "um deles traz a sua espada". Ele luta com ela: **vencida a luta, com ele no chão, a peça é do personagem**; se ele fugiu, ela foi junto.
- **O ladrão.** Quem anda com **3 peças** dele, todas com feito, corre **1 em 8 por semana** de perder uma à noite, para o bando de uma estrada dali. Se era a da mão, volta à que tinha guardada.

### NN.4 O título que vale
As alcunhas boas já corriam de boca em boca. Agora **uma por vez vale**: `python3 dons.py titulo NOME` (`nenhum` larga). Troca-se **uma vez a cada 7 dias, num povoado**.

| A alcunha | O que dá |
| --- | --- |
| de obra | +1 na Técnica das obras do ofício que a deu (no encanto e na alquimia, +1 no teste) |
| Mata-X, X um bicho, um povo ou um chefe | +7% de dano contra o que X é |
| da masmorra | +2 para achar armadilha |
| do torneio, do sangue, de quem matou gente de nome | +2 de coragem na luta |
| de feito primeiro | uma das de cima, conforme o feito: +1 na Técnica da forja e do couro, +2 para achar armadilha ou +2 de coragem |

**O preço:** quem leva título é reconhecido. **−2 em se esconder e em fugir**, onde a notícia do nome já chegou; e, na luta, **a espécie da Mata-X vai primeiro nele**. Na luta de meio a meio, medida (4.000 lutas de cada lado, com o mesmo dado), a Mata-X vale de +3 a +4 pontos contra um bicho só, perto de +2 contra dois ou três, e quase nada contra um bando: os outros vão nele. A coragem vale perto de +1.

### NN.5 O boato de glória
**Uma vez por mês**, num povoado, alguém conta uma história sobre **um** dos feitos primeiros que ainda estão abertos no mundo. O primeiro vem uma semana depois de a regra entrar, ou de o personagem nascer. O boato dá a pista e a fonte; **nunca o nome do dom, nem a alcunha, nem a lista**. Fica 7 dias na mesa e depois no `dons.py ver`; o mesmo só se conta de novo depois de 112 dias. **Uma vez em três**, um aventureiro das redondezas também ouviu e corre: tem de 21 a 35 dias, e consegue **uma vez em quatro**. Se consegue, o feito é dele, a porta fecha, e a mesa diz quem fez primeiro, quando a notícia chega. (Os feitos de obra ninguém corre: aventureiro não forja.)

### NN.6 O orgulho da obra
A **primeira** peça da vida em cada categoria muda quem a fez: **Rara +1, Épica +2, Única +4, Lendária +8, Mítica +12**, no atributo da parte da obra que **saiu melhor no dado** (dos dois da parte, o menor; no amuleto e no foco, que têm um dado só, o atributo do dado). A mesa diz qual foi: "O melhor dado foi o da TÉCNICA: Agilidade +1, para sempre". Cada **obra-prima** (dois dados abrindo em 20) dá **+1, até 5 na vida**. O teto é de **20 na vida**. A mesa mostra "ORGULHO: +3 de 20" em "Você" e, no povoado, a peça que o leva embora se a loja a comprar. A runa que racha na brasa baixa a peça antes desta conta.
**A fraqueza:** é a peça que o fez. **Vendida na loja ou arrematada em leilão, o ponto vai com ela**, e não volta se ele a comprar de novo. Em uso, guardada, dada, ou entregue a quem a encomendou ou a provou no corpo (a Medida do Freguês, o contrato de sangue), o ponto fica; no reforço, passa à peça nova. O personagem que já tinha uma peça daquela categoria antes da regra não ganha a primeira dela outra vez.

### NN.7 A mesa
O bloco **SUAS PEÇAS NO MUNDO** tem até 3 linhas: o que houve de novo (a compra por 14 dias, o feito por 28) e a linha de quem as leva, com quem está no lugar primeiro. Só entra o que a **notícia** já trouxe até onde ele está (uma estrada por dia, pelas abertas). `python3 nome_lamina.py` é o livro inteiro; `python3 nome_lamina.py mestre`, SÓ O MESTRE, diz o que ainda não se sabe.

### NN.8 As provas (`provas_nome.py`, NO1 a NO16)
Vinte e seis semanas numa cópia do save, com 24 peças nas lojas, em quatro sementes: de 13 a 15 compras, de 2 a 3,5 notícias por mês com o nome dele, a prata do mundo igual nas quatro, e a morte dos aventureiros na mesma faixa (3, 5, 3 e 5 com a regra; 3, 6, 3 e 5 sem ela). O ferreiro que atende toda carta ganha de 2 a 3 de prata por dia a mais (o jornal do oficial é 12). A luta de quem não tem título é a mesma de antes, golpe por golpe (600 lutas comparadas com o motor anterior), e o mundo sem personagem anda 120 dias igual, evento por evento.

---

## B. A cola do Mestre (entra no `GUIA_MUNDO.md`; até 450 bytes)

- **O NOME NA LÂMINA** (REGRAS NN): o bloco SUAS PEÇAS NO MUNDO é notícia que chegou: vira cena, por quem conta. Dar peça a quem está junto: `gente.py dar PID ITEM`. Uma alcunha por vez vale: `dons.py titulo NOME`. O boato do mês é dito por alguém; o nome do dom, nunca. Peça com o bando é SÓ O MESTRE (`nome_lamina.py mestre`).

---

## C. As duas linhas do `MUDANCAS.md`

- **O nome na lâmina:** a peça que ele fez ganha dono, faz feito e volta em notícia, carta ou encrenca (as do ferreiro morto também); dar uma peça a um companheiro é comando (`gente.py dar`).
- **O título e o orgulho:** uma alcunha por vez vale na luta ou no ofício (`dons.py titulo`), um boato por mês dá a pista de um feito primeiro, e a primeira peça de cada categoria muda um atributo de quem a fez (até 20 na vida).
