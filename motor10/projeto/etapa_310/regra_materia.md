# A MATÉRIA RARA E O COLETOR CONTRATADO (a etapa do Dia 310) — rascunho do capítulo

> O desenho: `projeto/etapa_310/DESENHO.md`, seção 5 (a resposta 3c do jogador: a matéria Rara à venda, pouca e cara, e o coletor contratado).
> Os números: `tabelas_mercado.py` (o fim do arquivo: `FEIRA_RARA_*`, `CONTRATO_*`, `COLETORES`, `COLETOR_MAO`). Nenhum número mora fora dali.
> O motor: `mercado.py` (`efeitos_rara`, `funda_rara`, a linha da feira na MESA), `contrato.py` (novo), `caca.py` (`tira=`, `contrata`), `masmorra.py` (uma linha no `descer`), `gera.py` (a feira e os coletores de nascença).
> O banco: `provas_mercado.py` (A FEIRA RARA, A FEIRA RARA NÃO É MINA) e `provas_caca.py` (as cinco provas do contrato; só elas: `python3 provas_caca.py contrato 300`).
> O número do capítulo é o Mestre quem põe, na junção (aqui: N).

---

## N. A matéria Rara e a gente a soldo (a etapa do Dia 310)

Dois personagens do jogador morreram no ermo atrás de matéria, sozinhos. Desde o Dia 310 a matéria Rara tem três caminhos, e cada um cobra uma coisa diferente:

| O caminho | O que cobra | O que dá |
| --- | --- | --- |
| **a feira rara** (N.1) | prata: ~200 por unidade de metal | na hora, sem risco; poucas unidades, e a seguinte mais cara |
| **a gente a soldo** (N.2 a N.4) | 36 de prata por dia por cabeça, um dia de estrada, e um risco que se reparte | perto de 1 unidade por ida, enquanto o veio durar |
| **a própria mão** (9.12, 9.14) | 160 blocos de coleta até o Treinado | tudo o que o veio der, sem pagar a ninguém |

N.1 **A FEIRA RARA** (`mercado.py rara`; no mundo gerado e no save depois da entrada, já aberta). Só a **capital** e as **cidades** têm matéria Rara à venda: metal, couro, osso, madeira e erva.
As caravanas trazem **55% do que o povo de lá gasta** dela; por isso o estoque se assenta em perto de 30% do alvo e o preço em perto de 1,8 vez a base:

| Lugar | metal Raro que há | a unidade, comprando | três (uma espada) |
| --- | --- | --- | --- |
| capital (4.000 de povo) | 8 a 12 | ~220 | ~710 |
| cidade (1.500 de povo) | 3 a 5 | ~210 a 260 | ~810 a 840 |

- **Cada unidade comprada encarece a seguinte** (8.2). Quem leva 8 da capital paga mais de 350 pela nona, e a feira demora perto de dois meses para voltar a 6.
- **Não é mina.** Três de metal custam mais do que a loja paga pela espada Rara (432 ao Leigo em comércio, 648 ao Lendário). A peça que paga a matéria (o talismã, a varinha, o cajado) paga uma vez: a prateleira farta come o ganho (8.8).
- Na MESA, a feira é **uma linha só**, com o que há, o preço e o que a loja paga. Os comandos são os de sempre: `mercado.py comprar metal:2 3`.
- Não se abre duas vezes, nem em vila, nem em lugar sem mercado. A prata não mexe.

N.2 **QUEM SE CONTRATA.** Quem mora no lugar onde o personagem está e tem mão de Iniciante ou mais em **coleta**, em **caça** ou em **arma**. A MESA diz, numa linha, os três primeiros (`contrato.py ver` diz todos): o nome, o nível, **o que sabe** (e até que categoria tira) e **quanto pede por dia**.
De quem tira a Rara, diz também a **chance dele por bloco**, com o corpo em dia, no ermo mais perto que a tem (a mesma conta do dado: atributo mediano dá uns 10%, bom dá uns 30%). Se ninguém ali tira a Rara, ela diz quem é o coletor Treinado mais perto que a tira em 15% dos blocos ou mais (`COLETOR_SERVE`; não havendo, o mais perto), a chance dele, e a quantos dias de estrada. No `oficio.py pede` de uma obra Rara, a matéria diz de onde vem: a feira rara mais perto e o coletor mais em conta, com a estrada, a diária e a chance. Não vai a soldo: quem manda (o senhor, o capitão, o nobre, o mestre de guilda), a criança, o ancião, o aventureiro do ranking, quem está ferido, quem já tem contrato com outro.
O mundo tem **quatro coletores de mão Treinada** ao nascer: dois mineiros, um lenhador e um ervateiro, dos que moram mais perto do ermo que dá a Rara do ofício deles. São gente: morrem, e aí faltam.

N.3 **O CONTRATO** (`caca.py contrata ID dias=N`; o mesmo que `contrato.py contrata`).
- **A diária** é o salário oficial do grau da mão dele (Iniciante: aprendiz, 3 por bloco; Treinado: oficial, 6; Mestre: 10; ou o do grau de ofício, se for maior), vezes a jornada de 2 blocos, vezes **o risco do ermo vizinho** de onde ele mora (a borda 2, o interior 3, o coração 4).
  O coletor Treinado de Castro Branco pede 36 por dia; a caçadora Treinada, também.
- **Paga-se adiantado**, por 1 a 7 dias. A prata sai de quem paga e entra na mão de quem vai: a do mundo fecha. Contratar de novo quem já está a soldo soma os dias.
- **A opinião decide se ele vai, e por quanto:**

| A opinião dele sobre você | A diária |
| --- | --- |
| −6 ou menos | não vai por prata nenhuma, enquanto a opinião for essa (o presente, o favor e o tempo a mudam) |
| −5 a −1 | o dobro |
| 0 a 3 | a cheia |
| 4 a 6 | quatro quintos |
| 7 ou mais | vai de graça |

- **A fala baixa o preço** (capítulo 30, os dois passos): `caca.py contrata ID dias=N jeito=manso|firme|duro conta` mostra a chance e os preços; sem o `conta`, rola. Passou bem: a diária desce um degrau da tabela. Passou por pouco: meio degrau. Não passou: nada se assina, e ele segue indo pelo preço de antes.
  Ofendeu-se: não há conversa até amanhã. Não há recusa eterna.
- **O contrato acaba na hora marcada,** ou com a morte de quem pagou. A saída que não cabe no tempo que falta é recusada antes de sair. Quem ficou longe de casa quando o prazo acabou volta pela estrada, nos dias que o caminho pede.
- **Quem morre a seu serviço fica onde caiu,** e a família dele lembra quem o levou (−3).
- SÓ O MESTRE: `contrato.py favor ID dias=N "por quê"`: a cena decidiu que ele vai sem soldo.

N.4 **ESTRANHO NÃO VAI DE GRAÇA.** No mundo novo, quem o personagem leva ao ermo (`caca.py ... com=`) ou à masmorra (`masmorra.py descer com=`) está **a soldo**, ou é dos seus: a família, o cônjuge, o companheiro, o da mesma guilda, quem faria tudo por ele (opinião 7 ou mais).
O comando recusa antes de sair, e diz o preço. **Na estrada (`viagem.py`) nada muda:** a caravana e a escolta de missão seguem como eram. Na vila de teste, que não tem opinião nem laço, a regra não vale.
- O contratado **luta junto**, passa os mesmos blocos e tem parte no despojo do que ajudou a matar (9.10). A diária compra o risco dele, não a parte dele.

N.5 **QUEM TIRA PODE SER OUTRO** (`caca.py coletar BEM ERMO blocos=4 tira=ID com=ID`). O `tira=` é o coletor: **a trava da mão, o atributo, o dado, o achado da sorte e o treino são dele; a carga é de quem comanda.** Vai junto sem precisar do `com=`; no `com=` vai a escolta. Saiu a última unidade com blocos por fazer: a saída para e pergunta (`segue` ou `volta`).
Serve também para os seus (o irmão que tem mão tira por você, sem soldo). Se o coletor morre lá fora, quem comanda segue tirando, se tem mão; se não tem, volta-se.

N.6 **O risco, medido.** Na cópia do save, o recém-nascido que sai de Castro Branco para as Grutas do Vento por um dia inteiro (1 bloco de ida, 4 de coleta, 1 de volta), em 200 idas:

| Quem vai com ele | Morre | Volta com metal Raro | Por ida |
| --- | --- | --- | --- |
| Inês (tira) e Noémia (escolta), 72 de prata | em 1,5 a 3,5% | em 71 a 81% | 1,2 |
| só Inês, 36 de prata | em 3 a 6% | em 70 a 85% | 1,1 |

O bicho aparece em perto de uma ida em nove. Nem o acaso do ermo nem o preço precisaram ceder. **Não é mina:** o veio das Grutas tem 6 de metal Raro e volta 0,4% por dia. O robô que contrata sempre que a conta paga, sem nenhum bicho no caminho e sem errar a forja,
ganha em média 17 a 20 de prata por dia nos 30 primeiros dias só com o coletor, e 5 por dia em 120 (o jornal do oficial são 12); com a escolta, 5 a 8 por dia nos 30 primeiros, e perto de nada em 120. O contrato é para quem precisa da matéria, não para quem quer vendê-la: cada metal Raro sai por perto de 60 de prata a dois, contra mais de 200 na feira.

N.7 **A entrada no save** (`contrato.efeitos_entrada_materia`, chamada pelo `etapa310.py entrada`): por eventos do Mestre, abre a feira rara na capital e nas cidades e põe a mão de Treinado em coleta em dois mineiros, um lenhador e um ervateiro que já vivem no mundo. No save do Dia 310:
Vale do Corvo, Várzea da Névoa e Ribeira da Névoa; Inês (Castro Branco), Olímpia (Ribeira do Lobo), Ferorada (Coval do Vento) e Baltasar (Ribeira da Névoa). Nenhuma prata, gente ou peça nasce; o que nasce é a matéria da feira.

### O que esta etapa não resolve (fica dito)
- **O coletor não sai sozinho por conta de quem paga:** quem quer a matéria vai junto. Mandar buscar e esperar em casa daria a Rara sem risco nenhum.
- **O contratado não foge nem cobra mais no meio do caminho:** a luta tem a moral dela (capítulo 3), e o preço é o combinado.
- **Na masmorra, o contrato cobre a ida, um dia lá embaixo e a volta.** A descida que passa disso não perde a escolta no meio: o prazo só se confere na saída, e o contrato acaba quando se volta.
- **Os coletores que morrem não se repõem:** a mão de Treinado no mundo sobe pelos 160 blocos, como a de todos.

---

## As linhas velhas do REGRAS.md a trocar (arquivo:linha no commit fd37914)

1. **REGRAS.md:904** — sai: `O povo de um lugar tira matéria até o Incomum. **A Rara ninguém produz:** só existe no mercado a que alguém trouxe do ermo ou da masmorra, e o povo a consome devagar.`
   Entra: `O povo de um lugar tira matéria até o Incomum. **A Rara só se acha à venda na feira rara** da capital e das cidades, pouca e cara (N.1); nos outros lugares, só a que alguém trouxe do ermo ou da masmorra, e o povo a consome devagar.`
2. **REGRAS.md:982** (8.12) — no fim do parágrafo (linha 984), acrescentar: `Na capital e nas cidades abre-se à parte a feira rara (`mercado.py rara`, N.1).`
3. **REGRAS.md:1034** (9.2) — sai: `**Quem vai junto tem parte no despojo** (9.10): não é mão de graça.`
   Entra: `**Quem vai junto tem parte no despojo** (9.10). No mundo novo, o estranho não vai de graça: contrata-se (N.3), ou é dos seus (N.4).`
4. **REGRAS.md:1131** (9.12, `A matéria pede mão`) — acrescentar no fim do item: `Quem não tem a mão pode levar quem tem: tira o coletor contratado (`tira=ID`, N.5).`
5. **REGRAS.md:1246** — sai o item `**Quem vai junto não pede paga.** ... decide o jogador.`
   Entra: `- **Quem vai junto pede paga** (a decisão do jogador, no Dia 310: N.2 a N.4), menos a família, o companheiro, o da mesma guilda e quem faria tudo por ele. A parte do despojo continua sendo dele.`
6. **REGRAS.md:1826** — acrescentar depois de `(decisão da etapa 2)`: `; isto é da vila de teste: no mundo novo, o estranho se contrata (N.4)`.
7. **REGRAS.md:1922** (17.5) — depois de `viva e sem saída nem descida aberta`, acrescentar: ` (no mundo novo, a soldo ou dos seus: N.4)`.
8. **REGRAS.md:3843** (os comandos) — sai a linha do `caca.py ver | sair ...`. Entram:
   `python3 caca.py ver | sair [ERMO] [alvo=ESPECIE] [blocos=N] [com=ID,ID] | coletar BEM [ERMO] [blocos=N] [tira=ID] [com=ID,ID]      (procura: N de 1 a 6; coleta: N de 1 a 4; tira=: quem tira por você, N.5)`
   `python3 caca.py contrata ID [dias=N] [jeito=manso|firme|duro [conta]]  ·  contrato.py ver      (o coletor e a escolta a soldo: N.3)  ·  contrato.py favor ID [dias=N] "por quê"      (só o Mestre)`
9. **REGRAS.md:3833** (os comandos do mercado) — acrescentar depois dela: `python3 mercado.py rara ["como foi"]      (só o Mestre: abre a feira rara onde a pessoa está; só capital e cidade: N.1)`
10. **REGRAS.md:986** (8.13) — `17 de 17` passa a `19 de 19: as 17 de antes e as duas da feira rara (N.1)`.
11. **REGRAS.md:1189** (9.17) — `32 de 32: as 30 de antes e as duas de quem vai junto, 9.2` passa a `37 de 37: as 30 de antes, as duas de quem vai junto (9.2) e as cinco da gente a soldo (N.6)`. (As contagens são as desta parte; a parte do peso também mexe neste banco.)

## As linhas do GUIA_MUNDO.md (na seção "A cada turno", depois da linha de "Viajar")

- **A matéria Rara** (REGRAS N; o jogador, Dia 310): compra-se na feira rara da capital e das cidades (`mercado.py comprar metal:2 N`; pouca, ~200 cada, e a seguinte mais cara), ou vai-se buscar com gente a soldo.
  A MESA diz **quem se contrata aqui**, o que sabe e por quanto: `caca.py contrata ID dias=N` (por menos, com a fala: `jeito=firme conta`, depois sem o `conta`: os dois passos de sempre, com a ordem do jogador).
  Depois, `caca.py coletar metal:2 ERMO blocos=4 tira=COLETOR com=ESCOLTA`: quem tira é ele, a carga é do personagem.
- **Estranho não vai de graça** ao ermo nem à masmorra: ou a soldo, ou dos seus (família, companheiro, guilda, opinião 7). Se a cena decide que alguém vai por outra razão, SÓ O MESTRE: `contrato.py favor ID dias=N "por quê"`.
- O contratado é gente: tem nome, casa e quem o espere. Quem o leva e não o traz de volta fica na memória da família dele. Narrar isso.

## A linha do MUDANCAS.md

## Dia 310 do mundo novo (fora do jogo): a matéria Rara e a gente a soldo (a etapa do Dia 310, parte MATÉRIA)
- **Por quê:** dois personagens do jogador morreram sozinhos no ermo atrás de matéria; a resposta 3c dele: a Rara à venda, pouca e cara, e o coletor que se contrata.
- **Novos:** `contrato.py` (a diária, a opinião, a fala, o prazo, a volta para casa, o luto; os coletores Treinados; os efeitos da entrada), sete provas (duas no `provas_mercado.py`, cinco no `provas_caca.py`). **Mexidos:** `mercado.py` (a feira rara), `caca.py` (`tira=`, `contrata`),
  `gera.py` (a feira e os quatro coletores de nascença), `masmorra.py` (uma linha), `tabelas_mercado.py`, `tabelas_mundo.py` (o módulo na lista).
- **A lei que mudou:** "quem vai junto não pede paga" (a etapa 2) e "a Rara ninguém produz". Nenhuma prova antiga precisou de meta nova: as da vila de teste seguem como eram, e o mundo gerado ganhou as suas.
- **O que se mediu:** N.6.
