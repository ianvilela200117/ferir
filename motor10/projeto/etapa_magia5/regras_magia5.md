# 36. O GRAU 5 DA MAGIA E A RÉGUA DOS 24 (a parte 2, fase 5b) — rascunho do capítulo

> O desenho: `projeto/etapa_magia5/DESENHO.md` (as respostas do jogador, seção 10: **1a · 2a · 3a**). As metas: a seção 7 do desenho (MU6 a MU12) e a MU13 (a entrada).
> Os números: `tabelas.py` (os cinco no `FEITICOS`, `GRAU_MAX`), `tabelas_magia.py` (a régua, os cinco na luta, `GRAU5`, `RAIO`, `ROBO`) e `tabelas_magia_mundo.py`
> (`ESTUDO`, `DIVIDA_GRAU`, `GRAU5`, `ESCRITOS5`, `NOMES5`, `MARCO5`). Nenhum número da fase mora fora deles.
> O motor: `magia.py` (a régua, o robô, os cinco, o preço na luta, o retrochoque), `luta.py` (o turno a mais da Hora Parada), `magia_mundo.py` (o estudo, o preço no mundo, a virada),
> `magia5.py` (novo: a entrada), `estado.py` (a `mana_funda`, as moedas do preço no `lutador`, os anos no evento da luta), `pessoas.py` (as moedas vão à ficha), `ato.py`
> (a luta que volta ao estado chama o `magia_mundo.volta5`), `encanto.py` (o grau 5 não se grava), `estresse.py` (o acaso dele só sorteia do grau 1 ao 4).
> O banco: `provas.py [N] magia5` (MU6, MU7, MU9 a MU12, na luta) e `provas_magia5.py` (MU8, MU10 no mundo, MU13; roda também dentro do `provas_mundo.py`).
> Onde este rascunho e o DESENHO divergem, vale o DESENHO; as leituras da construção vão marcadas (LEITURA).

## 36.1 O que é
A magia tinha 24 feitiços numa régua de cabeça para baixo (os mais fortes eram de grau 1) e o quinto degrau vazio. A fase 5b faz duas coisas:
- **A régua dos 24** (36.3): os fracos sobem até o piso do grau deles, o único acima do teto (o medo) desce um ponto, e o robô (quem o jogador não comanda) para de errar
  em cinco feitiços. A faixa: grau 1, de 5 a 20 pontos; graus 2 e 3, de 10 a 20; a cura, a arma de quem lança, os ritos e o truque ficam fora da régua (mostrados).
- **O grau 5** (36.4 a 36.8): cinco feitiços, um por tradição (o arcano tem dois), que valem um apelão (de 20 a 40 pontos), saem uma vez por luta e cobram **um preço que fica no mundo**:
  um núcleo Lendário, um décimo da vida do povo, ou a Mana máxima à metade por uma lua. Ninguém vivo os sabe nem os ensina; os cinco escritos estão nos tesouros do mundo.

**A luta sem magia é a de hoje, dado por dado** (o `provas.py 600` e as linhas sem magia do `estresse.py 1500` saem iguais). A luta com magia muda onde o desenho manda (36.3, 36.4).

## 36.2 A entrada
A magia de grau 5 entra num save **só pelo evento de entrada**: `python3 magia5.py entrada` (o Mestre, uma vez; a segunda recusa: "já rodou neste save"). Num evento só (`entrada`):
1. o marco `mundo.oculto['entrada/magia5']` (o dia);
2. os **cinco escritos de grau 5** nascem nas salas do mundo, sem dono, **pela semente** (a mesma semente, o mesmo plano; `estado.sorte_fixa`).

**Os lugares**, na ordem do desenho (8): o **covil da calamidade** (a sala do dragão que não é jovem nem filhote), o **fundo da masmorra mais funda** (os níveis, depois a categoria),
o **tesouro do dragão jovem**, os **túmulos da crônica** (as criptas) e, se ainda faltar lugar, **os outros fundos** (da mais funda para a mais rasa). Um escrito por masmorra;
a semente escolhe qual escrito vai a qual lugar. O fundo de uma masmorra é a sala do dragão; senão, a do chefe mais fundo; senão, a sala mais funda e mais forte.
(LEITURA) "Os túmulos da crônica" são as masmorras de molde `cripta`; "o tesouro" é a sala, e o escrito fica solto nela (como o tesouro que já jaz): quem limpa a sala o acha.
(LEITURA) O escrito de grau 5 é **Único** (a categoria do escrito é o grau menos 1: `itens.cat_escrito`), um feitiço por escrito, com o nome de `ESCRITOS5`.

A saída inteira vai a `mundo/saidas/entrada_magia5.txt` (SÓ O MESTRE): cada escrito, a sala, a masmorra e o porquê. **Nenhuma pessoa viva ganha um grau 5.**
O jogador sabe que a magia de grau 5 existe e que ninguém vivo a ensina; onde estão os escritos, descobre por boato, pelo `ler` ou achando. A MESA não muda.
Para olhar: `python3 magia5.py ver` (SÓ O MESTRE: os escritos e onde estão, ou onde a semente os poria antes da entrada; quem sabe um grau 5).
**No mesmo commit da fase**, o gravador já aceita o grau 5 e o campo `mana_funda`: o save de hoje carrega sem erro antes da entrada (o `estado.py valida` diz "inteiro").

## 36.3 A régua dos 24
### 36.3.1 As subidas (`tabelas_magia.py`)
| Feitiço | O que muda |
| --- | --- |
| escudo | o guardado dá **+6** na Defesa (era +4) |
| bênção | **em área**: todos os aliados de pé a até 4 casas (o alcance dela) |
| medo | o teste de coragem **26 → 25** (`MEDO`) |
| lança de fogo | **2d8 → 2d10** (a pergunta 3a) |
| guarda | dura **até o fim da luta**; quem ela guarda soma a **Guarda Mágica da categoria do foco** de quem lança (vale a maior: a da peça ou a do feitiço) |
| nó | o nó que **pega pela primeira vez** seca **metade da Mana** que o alvo tem (`NO_SECA`); cada feitiço do enodado custa **2 a mais** (`NO_CUSTO`, era 1) |
| raio | **o raio que tira PV tira o turno inteiro** (a família cabeça, com os freios dela: 36.8) e deixa o alvo **exposto** até o fim da rodada seguinte (`RAIO`); o dado fica 2d10 |
| chamar | o bicho vem com **um terço do PV** (vem de longe, ferido da caça) |
| seiva | **em área**: o alvo e os aliados a até 2 casas dele |
| sangria | a **6 casas** (era 4), como os outros do pacto |

### 36.3.2 O robô (`magia.escolhe`, `magia._alvo_robo`, `magia.ORDEM_ROBO`)
- **R1** o prender e as raízes **nunca em quem lança** (o preso lança igual).
- **R2** a seiva vem **antes do dano**.
- **R3** a névoa entra na ordem: a **lama** contra quem vem a pé, de 2 casas para lá, sem arma de tiro e sem feitiço, se o campo ainda não a tem.
- **R4** o escudo em si quando algum inimigo **o alcança no turno dele** (o que lança, o que atira, ou o que está a 4 casas).
- **R5 · R6** o chamar quando o lado **não tem mais gente** que o outro, **antes do dano**.
- A guarda sai com **um** aliado desguardado na casa; a bênção, quando **dois** ou mais ao alcance estão sem ela (`ROBO`).
O robô do jogador não existe: quem o jogador comanda lança o que ele manda.

## 36.4 O grau 5 na luta
| Feitiço | Tradição | O que faz |
| --- | --- | --- |
| **A HORA PARADA** | arcano | os outros, de pé, **perdem o próximo turno** (a família cabeça: 36.8); os **inimigos** ficam **expostos** até o fim da rodada seguinte; quem lançou **age de novo** logo depois deste turno: um turno inteiro **com uma ação a mais** (3) |
| **A CHUVA DE BRASA** | arcano | **3d8** em todo **inimigo** de três casas seguidas (a do alvo e as duas do lado: o fogo escolhe), contra a Defesa sem escudo e sem arma, como a área; a ferida **queima** |
| **O CHAMADO DE VOLTA** | fé | quem caiu nesta luta do lado de quem lança, **mesmo morto nela**, volta de pé com o **PV inteiro e sem as feridas da luta** (uma vez na vida de cada um: `marca.voltou`); quem está de pé recobra **três quartos** do PV máximo (fora do teto do dia) |
| **O ERMO EM ARMAS** | verde | **três bichos** do ermo onde se luta, até **uma categoria abaixo** do foco, vêm lutar ao lado, **inteiros**; o ermo paga no mundo (36.6) |
| **A DÍVIDA PASSADA** | pacto | contra a **Firmeza**: pegou, o alvo perde **12% do PV máximo por ponto da dívida** de quem lança (no mínimo 4: 48%), fica com o **mau-olhado** (até o fim da luta), o calejo e **exposto** até o fim da rodada seguinte; não pegou, metade do dano. A dívida **passa ao alvo** (zera em quem lança) e vira nele **a Conta**, a maldição da dívida, da categoria do foco |

**As regras do quinto degrau** (`tabelas_magia.GRAU5`, `magia.pode5`):
- **Sai na hora**, com as **duas ações** do turno (`ACOES[5]`) e **10 de Mana** (`tabelas.FEITICOS`). Não é longo: não se perde pelo golpe.
- **Nunca forçado:** pede a mão de **Lendário** na tradição (`MAO[5]`). Abaixo dela, a ordem recusa antes do dado.
- **Um por luta**, por pessoa (`por_luta`). O segundo é recusado antes do dado.
- **O Domínio não o solta** (o preço não se dispensa); **a peça encantada não o leva** (o grau 5 não se grava: o `encanto.py gravar` recusa, e o gravador recusa um encanto de grau 5);
  **a poção de Mana** paga os 10 de Mana, nunca o preço.
- **O retrochoque:** **um 1 no primeiro dado** (1 em 20; o de hoje pede dois 1). O de sempre (ao chão, uma ação perdida, o foco gasta 1) e o feitiço pega quem lançou:
  a Chuva, nele e nos vizinhos; a Hora, só ele perde o turno; a Dívida, a dívida dele **dobra**. **O preço já foi.**
- **A ordem de quem o jogador comanda:** `Nome: lancar FEITICO [em ALVO] preco=nucleo|anos|mana`. Sem o `preco=`, a luta não anda: a ordem diz as moedas que a pessoa pode pagar
  agora (e se os anos passam do máximo do povo: "morre no fim da luta"). O `preco=` num feitiço que não é de grau 5 é recusado.
- **O robô** (`magia._robo5`) lança o grau 5 antes de tudo, quando cabe (as duas ações, os 10 de Mana, uma moeda): a Hora, a Chuva e a Dívida no inimigo mais perto ao alcance;
  o Chamado quando alguém do lado caiu, ou quando os de pé já perderam mais que 40% do PV do lado inteiro (`ROBO['volta']`); o Ermo, numa luta no ermo. Paga com a primeira
  moeda que tem, na ordem: o núcleo, **os anos que não o matam**, a Mana funda; **o robô nunca paga com a vida** (se só tem os anos que matam, não lança).
(LEITURA) "Os outros perdem o próximo turno": os aliados também (a hora para para todos); só os inimigos ficam expostos.
(LEITURA) A luta do banco (sem mundo) não tem moedas: o preço conta como pago (`moeda: banco`), e nada volta ao estado.

## 36.5 O preço (a pergunta 1a)
O preço é pago **ao lançar, fora da Mana da luta**, numa de três moedas, à escolha de quem lança. A luta só anota (`g5_pagos`); **o mundo cobra quando a luta volta ao estado**
(`ato.luta_fecha` → `magia_mundo.volta5`, no mesmo evento "luta"):

| A moeda | O que pode pagar (o `estado.lutador` a põe na ficha: `g5_moedas`) | O que a luta deixa no mundo |
| --- | --- | --- |
| **O NÚCLEO** | um núcleo da pessoa, **Lendário ou maior** (`GRAU5['nucleo']`), que não está numa obra aberta (o menor que paga) | o núcleo **some** (`['item', id, 'some']`) |
| **OS ANOS** | quem tem a idade escrita: **um décimo do máximo da vida do povo** (humano 9, anão 30, elfo 80, meio-orc 7, pequenino 13, gnomo 40) | a idade **soma** os anos; quem passa do máximo do povo **morre no fim da luta** (a idade fica no máximo) |
| **A MANA FUNDA** | quem não está pagando uma Mana funda | `mana_funda` = o dia + 28: a **Mana máxima à metade** até lá (a de agora cabe na nova); o segundo grau 5 no prazo não paga com ela |

- A idade só se grava em evento "gera" ou "mestre" (o 4b); **a exceção** é a dos anos do grau 5, no evento "luta", de quem sabe um feitiço de grau 5, no valor exato (`estado._anos_do_grau5`).
- **Sem moeda nenhuma**, o grau 5 não sai (`pode5`: "não há com que pagar o preço").
- **A virada** tira a Mana funda vencida (a máxima volta inteira).
(LEITURA) Quem morre pelos anos morre como quem morre na luta: o mesmo evento, PV 0, o estado "morto".

## 36.6 A marca no mundo
No mesmo evento da luta, de quem pagou o preço (`magia_mundo.volta5`):
- **O lugar onde se lançou** (`estado.onde`: a sala, o ermo da saída, a vila) **fica maldito por uma estação** (91 dias), da categoria do foco: o molde "o rastro da Hora Parada"
  (tipo azar, quebra ficando longe), com `ate` e `grau5`. **A virada o tira** quando a estação passa. (LEITURA) Se o lugar já é maldito, o grau 5 não o sobrescreve.
- **A notícia corre** a todo povoado (`janela`), de peso 3: "Fulano lançou a Hora Parada na sala do senhor: o lugar ficou maldito". O rei e as guildas ficam sabendo quem foi.
  (A Jura do Nome Calado a segura, como a toda notícia de feito dele.)
- **A marca** `marca.grau5` = {dia, feitiço, moeda}.
- **O Ermo em Armas:** o ermo onde se lutou perde **a fartura de uma estação** (um quarto do teto de cada espécie, `GRAU5['fartura']`), e os bichos chamados que morreram saem da contagem.
- **O Chamado de Volta:** quem voltou fica com `marca.voltou` (o dia): não volta de novo, em luta nenhuma.

## 36.7 Quem chega ao grau 5
- **A porta:** a mão de **Lendário** na tradição e **um feito de tradição** (o feito que vira notícia, com a tradição, diante de alguém com nome). O feito, **o Mestre o registra**:
  `marca.feito5_TRADICAO` (evento "mestre"). Sem os dois, o `estudar` recusa e diz o que falta. (LEITURA: o motor não reconhece o feito sozinho.)
- **As fontes:** só **o escrito achado** (`escrito=ITEM`, que a pessoa leva) ou **o túmulo de um mestre morto** que o sabia (`tumulo=PESSOA`, estudando no lugar onde ele jaz).
  **Ninguém vivo ensina:** com quem vive (`com=`), no santuário e no ermo do laço, o grau 5 é recusado.
- **O estudo:** **486 blocos** (a escada × 3: `ESTUDO` 3 · 6 · 18 · 54 · 162 · 486), vezes o talento, encurtados pela Inteligência como os outros.
- **O pacto** soma **+4** de dívida ao lançar um grau 5 (`DIVIDA_GRAU[5]`); a Dívida Passada a passa adiante.
- **Ninguém vivo sabe** um grau 5 no começo (a entrada não dá a ninguém).
(LEITURA) O rival que acha um escrito ainda não estuda sozinho (o desenho, 4.3: "o rival que acha um pode aprender"): fica para o ano dos rivais (36.11).

## 36.8 O calejo e o sangue
- **A Hora Parada e o raio são da família CABEÇA** (`magia.tira_turno`): quem perde o turno fica aberto e ganha o **calejo de cabeça** (+4); **ninguém perde mais de 1 turno em cada 3**;
  **a cabeça firme** de dois turnos vale; **o chefe e o bicho grande não perdem o turno: ficam só expostos**. O turno da Hora e o do raio são o mesmo freio.
- **A Dívida Passada** vai contra a Firmeza e dá o calejo de hoje (+4), como o mau-olhado: sem família.
- **A Chuva, o Chamado e o Ermo** não são controle: sem calejo.
- **O nó** seca a Mana uma vez por pega; o calejo de mana segura o segundo.
- **O sangue (a pergunta 2a):** o "um grau acima" do Modo Rubro e da Jura do Sangue no Feitiço **para no grau 4, para sempre**. Num feitiço de grau 5, **o sangue paga só os 10 de Mana**
  (a Jura: a ferida leve no braço; o Rubro: a vida a 80%), **nunca o preço**, e **o efeito não sobe** (não há grau 6). Os textos do `tabelas_dons.py` e do `tabelas_classes.py` dizem isso.

## 36.9 O que não muda
- **A Lei do Valor:** o núcleo que paga o grau 5 é um item do mundo, gasto como bem; a forja não o vê.
- **"O item decide":** o lançador Raro com o grau 5 contra o igual de foco, couro e amuleto **Épicos**, sem ele: o Épico vence 60% ou mais (MU7).
- **A luta de quem não usa magia:** o `luta.py` só chama a magia numa luta com magia; o turno a mais da Hora é o único toque no `luta._turno`, e só acende com ela.
- **O estresse:** o acaso do `estresse.py` sorteia os feitiços do grau 1 ao 4 (o grau 5 não entra no sorteio), e as linhas sem magia saem iguais. As duas linhas da magia mudam
  com a régua nova (as lutas de magia do estresse são as mesmas, e os feitiços nelas valem outra coisa).

## 36.10 Os comandos
- `python3 magia5.py entrada` (o Mestre, uma vez) · `python3 magia5.py ver` (SÓ O MESTRE).
- `python3 magia_mundo.py estudar FEITICO escrito=ITEM|tumulo=MORTO [blocos=N]` (o grau 5).
- Na luta: `Nome: lancar FEITICO [em ALVO] preco=nucleo|anos|mana`.
- `python3 magia_mundo.py ver [ID]` mostra a Mana funda ("a máxima à metade até o Dia N").

## 36.11 O banco
- `python3 provas.py [N] magia5` (N lutas por linha, 4.000 no mínimo): **MU6** a régua dos 24 · **MU7** o grau 5 (de 20 a 40 cada, no cenário do desenho) e o item que decide ·
  **MU9** o calejo da cabeça · **MU10** os freios na luta (o forçado, o segundo, o encanto, o Domínio, a moeda, o retrochoque de 4 a 6%) · **MU11** o robô · **MU12** o sangue no grau 5.
- `python3 provas_magia5.py` (dentro do `provas_mundo.py`): **MU8** o preço no mundo (1.000 lances por moeda) · **MU10** os freios no mundo (a porta do estudo) · **MU13** a entrada
  (seis mundos gerados e a cópia do `mundo/`: a MESA não cresce mais de 0,6 KB).
- `python3 provas.py 600 magia`: as de hoje (M1 a M21, P1 a P9, E1 a E3, as fases, a ordem, a luta que volta ao estado), com **a M2 aberta para 30–55% · 12–30% · 4–20%** (a pergunta 3a).
- Fica para depois (LEITURA): o rival que estuda um escrito de grau 5 no ano (a B1 com os escritos no mundo).

## 36.12 As leituras da construção, juntas
1. **Os botões do desenho (6.2), postos pelo banco:** a Hora Parada com **uma ação a mais** no turno a mais (só os expostos de uma rodada a mais não chegavam: +16,5);
   o Chamado de Volta com **três quartos** do PV aos de pé, e o robô o solta quando os de pé perderam **40%** do PV do lado (era 60% no protótipo); a Dívida Passada com
   **o mau-olhado e o exposto**; o raio com **o turno e o exposto**.
2. O escudo (+6) mede **+4,2** no cenário dele: fica na folga do grau 1 (5 − 1); o desenho mediu +6,1 com o kit de antes. O Chamado de Volta fica em **+19,0**, na folga do grau 5 (20 − 1).
3. O retrochoque do grau 5 (um 1 no primeiro dado) também vale para o robô; o protótipo não o tinha.
4. A Dívida Passada passa a dívida ao alvo de verdade (ela soma na dívida dele, no mundo), e a Conta dele quebra quando ele a paga (`magia_mundo.py divida N pv`).
5. A Hora para os aliados também; só os inimigos ficam expostos.
6. O lugar maldito pelo grau 5 não sobrescreve um lugar que já é maldito.
7. O feito de tradição é uma marca que o Mestre põe (`marca.feito5_TRADICAO`).
8. O túmulo: o morto que sabia o feitiço, estudando no lugar onde ele está no registro.
9. Os escritos ficam soltos na sala do fundo (o covil: a câmara do tesouro do dragão); cada masmorra recebe um só.
10. O rival ainda não estuda o grau 5 sozinho.
11. O robô nunca paga o preço com a vida; os anos que matam, só por ordem do jogador.
12. **A B0** (nos bancos `provas.py`, `provas_dons.py` e `provas_habilidades.py`) sorteia também lançadores, e a régua nova muda a luta com magia: ela confere dado por dado só
    a luta **sem** magia (as com magia são contadas, não julgadas), como diz 36.9. O grau 5 fica fora do sorteio dela.
13. **As três metas de antes que a régua tirou da faixa voltam pelo número do efeito** (a decisão do Mestre: a faixa é a de hoje; a régua dos 24 e o grau 5 não se mexem):
    - **a Refletora** do escudo (forte, 10 a 20): o feitiço devolvido volta com **um quarto do dano** (`tabelas_efeitos.REFLETORA_DANO = 0.25`; era o dano inteiro).
      Media +26,8; agora **+17,4** (20.000 lutas; com 0,35, +18,4; com 0, +15,9).
    - **o Domínio** do foco (forte): o feitiço que ele solta ganha **+3 na Conjuração** (`tabelas_efeitos.DOMINIO_CONJ = 3`; era 0), contra o escudo que os dois magos erguem no duelo (R4).
      Media +7,1; agora **+13,3** (com +2, +11,7; com +4, +17,2).
    - **a Corrente** (HB13): o grau 0 empilha **1** feitiço seguido, não 2 (`tabelas_habilidades`, corrente, `pilha = (1, 3, 3, 4, 5, 6)`; era `(2, 3, 3, 4, 5, 6)`).
      O grau 0 media +8,6 (o teto é 5 + 1,5); agora **+5,1**. Os graus de cima ficam na escada de antes (+9,8 · +10,9 · +13,8 · +13,9 · +13,1, todos no teto).
