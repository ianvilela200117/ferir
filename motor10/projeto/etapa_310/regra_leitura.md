# A regra da leitura da luta (a etapa 310, a equipe: a parte LEITURA)

Escrito pela frente LEITURA para quem junta. O jogador: "só há o ataque básico". A medida de antes (`habilidades.md`): em 56% das paradas uma escolha só pesava diferente, e só 9% tinham três. O contrato: `DESENHO_EQUIPE.md`, seção 7. O motor: `leitura.py`. Os números e as frases: `tabelas_leitura.py`. O banco: `provas_leitura.py` (LE1 a LE16).

## 1. O texto novo: 3.18 a 3.20 (entra no `REGRAS.md` depois do 3.17; se outra parte já tomou o número, renumerar)

3.18 **A leitura da luta.** A cada parada, depois do PAROU PORQUE, a mesa diz **o que o outro lado vai fazer, tudo o que se pode mandar, e quanto cada ordem tira e leva**.

- **Ler não muda a luta.** Tudo se ensaia numa cópia, com outro dado: a mesma semente dá a mesma luta, com e sem a leitura. Nada rola, nada se gasta.
- **O que o inimigo esconde não sai.** A cópia esquece o que ele ainda não mostrou: a técnica e a única que não usou, o feitiço que não lançou, a poção na bolsa, a mudança do chefe, o sopro, a classe, o dom. (E o dom escondido do próprio personagem, enquanto ele mesmo não o viu.) A tela é a mesma, letra por letra, quer ele esconda alguma coisa, quer não. Por isso a conta às vezes erra: é assim que se descobre que havia algo ali. O que ele já mostrou entra na conta.
- **O QUE ELES VÃO FAZER,** numa linha, antes das ordens: o próximo turno de cada inimigo de pé, **se nada mudar**, ou seja, se cada um dos seus seguir com a ordem que tem. A ordem nova pode mudar a linha: é para isso que ela serve.
  - É o ato que mais saiu em 48 ensaios (na luta de mais de 8, menos, até 24). Diz em quem, se é na mesma pessoa em 7 de cada 10 das vezes em que ele pega alguém; senão, "em um de vocês". Quem faz a mesma coisa vem junto, e do sexto grupo em diante é "e mais N".
  - Lê-se quem está a até 4 casas; de mais longe, só quem tem Percepção 60 ou mais. No escuro (de quem não vê nele) e na névoa do feitiço, só quem está colado. Na neblina do céu, que é mais rala, até 4 casas, e de mais longe ninguém.
  - De quem tem Mana e ainda não lançou nada, a mesa diz que ele guarda um feitiço, e não qual, e que a conta não o soma: espere levar mais. O mesmo de quem luta de longe, com o cajado na mão, e só mostrou o que não fere (o escudo, a praga).
- **A conta na ordem:** "tira uns 30, leva uns 20". É a média de **uma rodada** (a vez dele e a dos outros, até ser a vez dele de novo), ensaiada pelo próprio motor e arredondada de 5 em 5; se a luta corre várias rodadas até a próxima parada, é uma por uma. Com aliado de pé: "os seus levam uns 15"; e o que cada inimigo perde conta para quem o feriu por último, na vez de quem for (o corte que sangra da mão de um aliado não é seu). Quando vale dizer: "um a menos: 3 em 10" (um deles cai, morre, foge ou se rende), "deixa um aberto: 2 em 10" (no chão, tonto, preso ou sem fôlego), "você cai: 3 em 10, morre: 2 em 10" (morre quem leva o golpe que mata de uma vez, e quem cai, perde o campo e não resiste). O que não é dano (o escudo, a postura, o preço) vai escrito ao lado.
  - O que devolve vida diz quanto: "devolve uns 25, leva uns 35" (aí, o que ele leva é o que os golpes tiram, sem descontar a cura).
  - O feitiço longo só sai no começo da vez que vem. A conta dele vai até ali, com o risco de o perder no caminho, e a linha avisa: "tira uns 40 (sai na próxima vez)".
  - Cada ordem da tela se ensaia até 100 vezes. Na luta de muita gente, menos (nunca menos de 16), e a conta erra mais: a parada custa o mesmo na luta de dois e na de dezesseis. Quem tem o Olho de Luta vê duas rodadas.
  - **No duelo a primeiro sangue,** que acaba na metade do PV com os dois de pé, a conta diz o duelo: "vence o duelo: 4 em 10; perde o duelo: 3 em 10". Ali ninguém morre: largar é `render` (baixa a arma, sem dado), as saídas não tomam a frente, e a tela não oferece `fugir` (escrita, a ordem vale). E o duelo para a meio caminho de se perder (com 75% do PV, em quem perde na metade): as paradas da metade e de um quarto do PV nunca chegavam.
  - **A técnica que só espera** (o gesto de perto, em quem segue de seta com `sempre`, segura ou recua: 3.17) e que nesta rodada quase nunca sai vai para o "não agora", com o porquê, em vez de levar a conta da outra ordem. E o tiro mandado de longe que espera porque o inimigo colou antes (a arma de perto está na mão) para a luta e diz isso, uma vez.
  - **Quando nenhum deles chega a agir** (o sangue ou o veneno derruba um dos seus antes), a linha O QUE ELES VÃO FAZER diz isso: "nada antes de você cair: o sangue tira 20 de PV no fim desta rodada".
- **Sempre pode.** O que toda pessoa sempre pôde mandar, e a mesa não mostrava: `atacar ALVO` · `atacar ALVO agressiva` · `atacar` o mais ferido ao alcance · `segurar` (com o inimigo ainda longe) · `folego` (abaixo da metade) · `guardar NOME` (o ferido colado) · `recuar` · `fugir` · e, para quem está noutra postura, `firme`. A `defensiva` só aparece quando falta o que escolher: medida, é mau negócio.
  - Quem sangra a sério (3% da vida ou mais por rodada) vê o `atar`, com quanto o sangue tira e por quantas rodadas; vê também o `atar NOME` do colado que mais sangra e o `NOME: atar VOCÊ`, em que o aliado gasta a vez dele. O sangue das duas rodadas seguintes, que a conta de uma rodada não vê, entra na ordem em que a linha aparece.
  - Quem tem o dom ou a peça vê a ordem deles quando ela serve: `puxar NOME` (as Mãos que Puxam), `dobrar` (a Voz que Dobra), `animar` (o Escudo que Conta), `sede` (a Sede).
- **No aperto, as saídas vêm primeiro,** a mais segura na frente: fugir, recuar, a poção e o que mais devolver ou poupar a vida dele, o aliado que cobre (`Ana: guardar Bento`), render-se (não contra bicho). Aperto é ter menos de 40% do PV, ou ir ao chão em 4 de cada 10 ensaios até na melhor ordem de luta.
- **A tela do celular.** Até dez linhas de ordem, nunca menos de três. As três que mais rendem vêm primeiro, e são escolha de verdade: pesam diferente entre si, e nenhuma perde em tudo para outra. O que não coube vai numa linha só, "também: ...", com a ordem exata. A parada inteira (o registro, o quadro e as ordens) cabe em 2.500 bytes. Para caber, encolhe o texto, depois descem para o "também" as linhas de menor conta, depois saem os avisos de lado ("não agora", "valem sozinhas"), e só no fim o que cada técnica faz, e o preço. Só passa disso a luta de muita gente, em que o registro já enche a tela sozinho; e, passado de 700 bytes, ele junta numa linha os erros seguidos do mesmo golpe, com todos os dados ("goblin 4 atira em você e erra as 3: 19,5 · 23,5 · 8,5 contra 29,5").
  - O cabeçalho diz o que acontece sem ordem nova: "ataca", "segue `ORDEM`" ou "vale a de antes". O feitiço e a Arte saem uma vez, e com `sempre` no fim seguem.
  - A quem já agiu, a mesa diz que a ordem vale na próxima rodada, e quem ainda age antes dela.
  - A única, na tela, diz o efeito numa frase curta (`tabelas_leitura.CURTO`): o texto do catálogo começa pela cena, e o corte deixava só a cena. Quem escrever uma única nova escreve também a frase dela. Quem nasceu com um veio lê a frase e os números dele ("o primeiro que o golpear leva um golpe de volta · FUNDO: golpe livre de 120% do golpe"), e o preço maior da FUNDA, ficar exposto depois, não sai no corte.
  - Tudo, sem corte: `python3 leitura.py LUTA.json [Nome]`. Só lê.
- **A leitura não conhece ordem pelo nome.** A técnica nova, o gesto, o feitiço cheio, o improviso: o que estiver no `agora.opcoes` entra na conta e na tela sozinho.
- **A ABERTA.** A luta para também na hora boa: um inimigo a até 2 casas de quem o jogador comanda (ou no alcance da arma dele) foi ao chão, ficou tonto, preso ou sem fôlego. No máximo uma vez por rodada, nunca na rodada que já parou por outra coisa, e nunca se ele se refaz antes de alguém dos seus agir.

3.19 **Fugir.** `Nome: fugir` · `Nome: fugir largando a carga` · `Nome: fugir largando a arma`. Vale já: resolve-se quando a luta volta a andar, antes de qualquer um agir. **A chance está na linha da ordem, e é a mesma que o dado enfrenta.**

- **O teste** é de Agilidade (2d20, os dados e o bônus dela, a pena do corpo, o povo, o Pé que Cresce que ele já viu, a Sola Virada), **contra 16 + a Agilidade do mais ligeiro que pode ir atrás, que não rola (37.1)**: o número da caçada (9.8). E mais:

| O que pesa | No número |
| --- | --- |
| um inimigo colado | +4 |
| cada colado a mais, até quatro (os que cabem em volta de um corpo) | +3 |
| fugir do chão | +4 |
| largar a carga ou a arma | −6 |

| Agilidade | do guarda (60), longe | 1 colado | 2 colados | 2 colados, largando | do lobo (75), longe | 1 colado |
| --- | --- | --- | --- | --- | --- | --- |
| 40 | 44% | 29% | 20% | 40% | 29% | 18% |
| **50** | **68%** | **50%** | **38%** | **64%** | **50%** | **34%** |
| 60 | 86% | 73% | 61% | 83% | 73% | 57% |
| 70 | 96% | 89% | 81% | 94% | 89% | 78% |

- Quem está no chão, tonto ou preso não vai atrás. Se ninguém pode ir, é certo.
- **Passou:** ele sai da luta, e com ele os seus de pé que ninguém comanda um a um. Quem o jogador também comanda foge pela ordem dele; os caídos ficam. O campo e o despojo são do outro lado.
- **Falhou:** um golpe livre, e a vez gasta: a desta rodada ou, se já tinha agido, a da próxima. Uma tentativa por rodada.
- **O que se larga fica, mesmo se falhar.** A carga se perde. A arma fica solta no chão do lugar, de quem achar, com a história dela.
- **O improviso preparado para a fuga** (REGRAS, o improviso) é da estrada e do bicho: na luta não entra, nem se gasta. A sola virada entra.
- **Não corre:** quem foi pego de surpresa (na primeira rodada), quem está preso ou agarrado, quem não tem saída atrás. Quem jurou não recuar, ou tem esse voto: a luta para e pergunta (`Nome: fugir quebra`).

3.20 **O morto não larga a porta.** Na masmorra, o morto não passa de 4 casas da porta por onde se entrou: quem recua dele sai mesmo da luta, a 8 casas (3.15). O vivo vai atrás como sempre.

**Para quem roda a bateria:** cada tela de luta custa uns 0,5 s de processador (os ensaios). Os bancos que jogam muitas lutas parada a parada (`provas_luta_cli.py`, `provas_masmorra.py`, `provas_build.py`) ficam mais lentos; com `MOTOR10_SEM_LEITURA=1` na frente do comando, andam como antes. A luta é a mesma (LE1); só não para na hora da ABERTA, e a tela é a tabela seca (`agora.linhas`). O jogo nunca usa isso.

**A ação que a única dá também lança** (a conferência do motor junto). A Hora Emprestada é da classe que lança, e a ação dela só servia para golpear: quem estava de feitiço pagava o PV e lançava as mesmas duas vezes; e as Gotas, que prometem "sem gastar a ação", perdiam o turno do rito de duas ações. Agora ela vale para o que ele mandar.

**O mago não anda sozinho, também com a Arte** (entra no 40.8; a conferência do motor junto). Valia para o feitiço, e não para a Arte: solto o Dardo de Mana, ele ia ao inimigo bater de cajado com o resto da vez. Agora, sem outra ordem, quem luta de longe solta a Arte, segura onde está, e a luta pergunta. Se o alvo estava longe demais, ele anda só até a Arte alcançar. **E o alvo do feitiço que segue:** quando ele cai, a ordem `lancar ... sempre` acaba com ele, e a luta para na hora (antes, a vez seguinte ia inteira só para perguntar). O golpe, como sempre, passa ao inimigo mais perto.

**A única que não gasta ação, de quem lança** (entra no 3.18; a mesma conferência). Mandada sozinha por quem está sem ordem, ela saía e o resto da vez virava golpe de adaga. Agora ele segura e a luta pergunta, e a linha já a escreve com o feitiço que vai junto: `fazer hora` e `lancar sangria em Rui sempre`. São as duas ordens de um comando só, e a conta é a das duas; quem já tem um feitiço que segue lê a única sozinha.

## 2. As linhas velhas a trocar (achar pelo texto; o número da linha anda)

- **3.14, o último parágrafo:** "a escolha é do jogador: seguir, recuar, ou render-se" passa a "a escolha é do jogador: seguir, recuar, fugir (3.19) ou render-se".
- **3.15, "Sair da luta":** depois de "ou se o outro lado não vier atrás.", juntar "Ou pela ordem `fugir`, com a chance dita antes (3.19). O morto da masmorra não vai longe da porta dele (3.20)."
- **3.16, a lista do que para a luta:** juntar a linha "- (a leitura) um inimigo ao alcance se abre: foi ao chão, ficou tonto, preso ou sem fôlego (A ABERTA, 3.18);".
- **3.16, as ordens:** depois da frase do `render`, juntar "· (a leitura) `fugir`, `fugir largando a carga`, `fugir largando a arma` (3.19)".
- **3.17, "Quem não traz nada disso, e quem o jogador não comanda, não ganha linha nenhuma.":** passa a "Quem o jogador não comanda não ganha linha nenhuma; quem ele comanda tem sempre o que toda pessoa pode (SEMPRE PODE, 3.18).".
- **3.17, no começo:** "o quadro mostra a quem o jogador comanda o que ele pode mandar fazer agora: uma linha por coisa" ganha no fim "(a ordem das linhas, a conta de cada uma e o que cabe na tela: 3.18)".
- **17, "Recuar" na masmorra** ("o morto lento não sai da sala dele"): juntar "e, na luta, não passa de 4 casas da porta (3.20)".
- **O veio, "O que passava da faixa perdeu o que passou":** juntar no fim "O Traço entre Dois (o Decalque, na luta) liga dois em todo veio: nem o FUNDO pede três, nem o LEVE um." (com três pedidos ele nunca saía).
- **"Os comandos":** juntar `python3 leitura.py LUTA.json [Nome]   a tabela inteira das ordens, com a conta (só lê)` e `python3 provas_leitura.py [N] [le1 le9 ...]   o banco da leitura`.

## 3. A linha para o `GUIA_MUNDO.md` (até 450 bytes)

```guia
- **A LEITURA** (REGRAS 3.18): na parada, o Mestre conta em prosa O QUE ELES VÃO FAZER e oferece as três primeiras ordens com a conta ("tira uns 30, leva uns 20"); as outras, se ele pedir. No aperto, as saídas primeiro. `Nome: fugir`: a chance já está na linha; falhou, um golpe livre; perde o campo. A conta não sabe o que o inimigo esconde: o Mestre não avisa. Tudo: `python3 leitura.py LUTA.json`.
```

## 4. As duas linhas para o `MUDANCAS.md`

```mudancas
## A etapa 310 (fora do jogo): a leitura da luta
- **Por quê:** o jogador: "só há o ataque básico"; em 56% das paradas uma escolha só pesava diferente. **O que entrou:** `leitura.py` e `tabelas_leitura.py`: o que eles vão fazer, a conta em cada ordem, o que sempre pode, a hora em que o outro se abre, a ordem `fugir` com a chance dita antes, o morto que não larga a porta, a tela que cabe em 2.500 bytes. **Mexidos, uma linha por gancho:** `luta.py` (nove), `ato.py` (duas), `magia.py` e `povos.py` (uma em cada). **A luta é a mesma, dado por dado, com e sem a leitura (LE1).** Prova velha mudada de propósito: a BN3 (quem é comandado sempre vê ordens). **Banco:** `provas_leitura.py`, LE1 a LE16.
```
