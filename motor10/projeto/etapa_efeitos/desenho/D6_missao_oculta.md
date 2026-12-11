proposta: espera a palavra do jogador (DESENHO 12.7, a resposta 3a: "o desenho dela vem antes da construção"); o DESENHO.md manda; nada disto está no motor

# D6 — A MISSÃO OCULTA (Motor 10, parte 2, fase 4)

Desenho da missão oculta: o pedido de confiança de cada pessoa com nome e o segredo de alguns lugares, tirados da semente e selados antes de achados.
Ela entra na fase 4 junto com as classes, porque é por ela que chega a chave SEGREDO (DESENHO 8.2). **Nada disto está no motor.** Os números são de partida;
quem decide é o banco. Nas tabelas: **(c)** conta · **(d)** desenho, a medir no banco. Os preços são os de hoje: a peça vale 30 na Comum, vezes 6 por categoria
(`tabelas_mercado.preco_peca`: 30 · 180 · 1.080 · 6.480); a missão do quadro paga pelo `tabelas_regiao.MISSAO_PAGA`.

---

## 1. O que o jogador pediu e o que esta parte entrega

> **Dia 59, resposta 3a:** a MISSÃO OCULTA: "o pedido de confiança de cada pessoa com nome e o segredo de alguns lugares, tirados da semente e selados antes de achados;
> abrem quando a confiança (a opinião, 22.1) e o feito batem; a janela diz o quê, o prazo, a paga e o custo da falha; o prêmio segue a tabela de valor".

**O que entrega:**
1. **O pedido de pessoa** (2.3): cada nomeado vivo tem um, selado. A maioria é pequena; poucos são grandes.
2. **O segredo de lugar** (2.7): o túmulo de cada lenda morta, a oficina velha de cada mestre morto da crônica, e alguns esconderijos, ermos e ruínas.
3. **O selo** (2.2): o conteúdo é função pura da semente; um hash na entrada prende o conteúdo e o código. Nem o Mestre muda o que está selado.
4. **A porta** (2.4): a confiança (a opinião) e o feito, numa tabela por grau. **A janela** (2.5): o quê, o prazo, a paga, o custo da falha; nada entra sem o "aceito".
5. **O prêmio pela tabela de valor** (2.6): a prata, a peça (pelo valor dela e, se forjada, pela Lei do Valor), a lição, o escrito, a pista, o lugar.
6. **A chave SEGREDO** (2.8): quem ensina, o escrito, o lugar; e a pista das Secretas, só pela forma.
7. **O que se vê e o que fica com o Mestre** (2.9), os dados e os verbos (3 e 4), os módulos (5), o banco MO1 a MO12 (6) e quatro perguntas (7).

---

## 2. As regras, para a mesa

### 2.1 O que é
- **A missão oculta não está no quadro.** Ninguém a anuncia. Ela nasce selada com a pessoa (ou com o lugar) e dorme até a porta abrir.
- **O pedido de pessoa** é o que ela só pede a quem confia: a peça do pai perdida na ruína, o irmão que sumiu na estrada, a carga que não pode passar pela guarda,
  o túmulo do avô, o escrito que o mestre dela escondeu. Pede-se em pessoa, no lugar dela.
- **O segredo de lugar** é o que o lugar guarda: o esconderijo, o túmulo, a oficina velha, o altar torto. Não há confiança: abre com a pista e a procura.
- **Um por vida.** Cada pessoa tem um pedido só. Cumprido, falhado ou fechado, não há outro (pergunta 1).

### 2.2 O selo
- **O conteúdo é função pura da semente:** `ocultas.gera(semente, OID)`, com o acaso de `estado.sorte_fixa` (só a semente e a chave). OID é `p:PID` (pessoa) ou `l:LID` (lugar).
  As âncoras do conteúdo saem só do que não muda: o papel e o lugar da pessoa, os laços dela no dia do selo, os lugares do mapa, a crônica (as lendas, os mestres, as ruínas).
- **Cada pedido traz duas formas.** Se, no dia de abrir, a primeira não cabe mais (o bicho já morreu, a ruína já foi limpa), vale a segunda, também selada. Nenhuma é escrita na hora.
- **O hash.** O evento de entrada da fase 4 (e o `gera.py` no Dia 1 de um mundo novo) grava `mundo.oculto['selo/ocultas']`: o sha256 do conteúdo de todas, o dia e quantas.
  Quem nasce depois (o herdeiro, a gente nova) é selado ao nascer, com a linha própria `selo/ocultas/PID`. **O selo prende também o código:** mudar a tabela que muda
  um conteúdo já selado faz o banco acusar (MO1); só um evento "mestre", com o porquê, refaz o selo, e o jogador é avisado.
- **No mundo de Ferord**, a entrada 4 sela os 190 nomeados vivos e os lugares. Quem já tem a confiança e o feito abre no fim do ato seguinte, **um por ato** (não chove tudo num turno).

### 2.3 Quem tem o quê (o pedido de pessoa)
O grau diz o tamanho: o que pede, a porta, o prazo e o prêmio. A semente tira o grau pelo papel. Esperado (d): grau 1 em 50%, 2 em 30%, 3 em 15%, 4 em 5%.

| Papel | O pedido (a semente escolhe a âncora) | Tipo de missão | Grau mais comum |
| --- | --- | --- | --- |
| ferreiro, coureiro, mineiro | a peça do pai na ruína; a matéria que ninguém vende; uma obra do caminho feita pela sua mão | achar · entrega · obra | 2 a 3 |
| caçador, lenhador | o bicho que matou alguém da família; a trilha de um ermo vizinho | caça · achar | 1 a 3 |
| guarda, capitão | o colega que desertou; o bando que o senhor manda ignorar | escolta · matar · investigar | 2 a 3 |
| taverneiro, mercador | a dívida de um rival; a carga que não pode passar pela guarda | entrega · investigar | 1 a 2 |
| curandeiro, sacerdote, mago | a erva de um ermo; o escrito que o mestre escondeu; o morto que não descansa | entrega · achar · limpar | 2 a 4 |
| ancião, escriba, bardo | o túmulo da crônica; a história verdadeira de uma casa | achar · investigar | 2 a 4 |
| senhor, nobre, mestre de guilda | o filho escondido; a carta que não passa pela corte; a frente que ele esconde | escolta · entrega · matar | 3 a 4 |
| aventureiro, ladino, aprendiz, lavrador, criança | o pequeno: o irmão na estrada, a ferramenta roubada, o recado | escolta · entrega · caça | 1 |

Os tipos são os seis de hoje (`missoes.py`) e dois novos: **ACHAR** (ir ao lugar e procurar: 2.7) e **OBRA** (trazer uma peça do caminho, da categoria pedida, feita pela própria mão).

### 2.4 Quando abre: a confiança e o feito
A porta é conferida no fim de cada ato (`ocultas.reconhece`, logo depois do `classe.reconhece`), para quem está no mesmo lugar que o personagem.
**As duas têm de bater.** A opinião sozinha não abre: presente e conversa não compram o feito.

| Grau | A confiança (opinião, 22.1) | O feito (visto ou ouvido: a notícia com o nome chegou ao lugar dele) |
| --- | --- | --- |
| 1 | +3 | um ato por ele, já na memória dele com peso 2 ou mais (a missão cumprida, o conserto, a cura, a venda justa) |
| 2 | +3 | a mão de Iniciante no caminho que o pedido pede, ou o trabalho visto da Comum desse caminho |
| 3 | +5 | um feito de dureza 3 (8.4), ou a classe Incomum desse caminho |
| 4 | +7 | um feito de dureza 4 que virou notícia, ou a classe Rara ou maior; ou o laço (amigo, mestre, aprendiz, jurado) e +5 |

- **O sinal** (pergunta 2): quando falta um só ponto de confiança, ou falta só o feito, a pessoa hesita. Uma linha, uma vez, no 🌍 O MUNDO ("Simão abre a boca, e fecha").
- **No máximo 3 ocultas abertas ou tomadas** ao mesmo tempo (d). A quarta espera; não se perde.

### 2.5 A janela
Aberta, a missão chega como pedido na caixa (22.4, `caixa.nova` com o tipo "oculta") e numa pergunta do turno. A janela diz quatro coisas, com os números do script:
**o quê** (o texto da missão), **o prazo** (o dia), **a paga** (2.6) e **o custo da falha**. Opções: (a) aceito · (b) agora não. Quem cala vale "agora não".
"Agora não" deixa a pessoa lembrar −1 ("não quis ouvir") e a janela volta **uma vez**, em 28 dias. A segunda recusa fecha o pedido para sempre.

| Grau | Dureza do que pede | Prazo | Custo da falha (o prazo vence, ou ele larga) |
| --- | --- | --- | --- |
| 1 | 1 a 2 | 7 a 14 dias | ele lembra −3; o pedido fecha |
| 2 | 2 a 3 | 10 a 21 | −3; fecha; e a peça ou a carga dele, se estava com você, ele cobra pelo valor |
| 3 | 3 a 4 | 14 a 28 | −5; fecha; quem estava no segredo (os laços dele) lembra −2 |
| 4 | 4 a 5 | 21 a 42 | −5; fecha; os laços −2; e a consequência escrita do pedido (o filho preso, a carta lida na corte) |

A falha não tira fama: ninguém sabia. O perigo da missão é o de sempre (a luta, a armadilha, o bicho), pela regra de cada um.

> **Um exemplo de mesa** (inventado; não é o que a semente selou para ninguém): 🔒 **UM PEDIDO DE CONFIANÇA.** Simão fecha a porta da oficina.
> "Meu pai deixou o martelo dele na ruína ao norte, quando o teto caiu. Ninguém foi buscar." **O quê:** achar o martelo do pai de Simão na ruína e trazê-lo.
> **Prazo:** Dia 95. **Paga:** 40 de prata e a lição da Mão de Reparo (10 blocos juntos, com ele). **Se falhar:** Simão lembra (−3) e não pede de novo.
> **Pergunta 2.** (a) aceito · (b) agora não (a janela volta uma vez, em 28 dias)

### 2.6 O prêmio, pela tabela de valor
O prêmio é dito na janela e sai **do que quem pede tem**. O valor de tudo junto fica na banda do grau (da metade ao teto), medido em prata de tabela.

| Grau | Banda do prêmio (prata de tabela) | A peça, até | O que mais pode ir |
| --- | --- | --- | --- |
| 1 | 20 a 40 | Comum (30) | a memória: ele lembra +3 |
| 2 | 100 a 200 | Incomum (180) | a lição de uma habilidade do catálogo; uma pista de lugar |
| 3 | 600 a 1.200 | Rara (1.080) | o escrito de uma Épica (30 de estudo); o mestre que ensina; o lugar; o laço "amigo" |
| 4 | 3.500 a 7.000 | Épica (6.480), só a que já existe | o caderno do mestre; a pista de um feito torto (2.8); o túmulo de uma lenda |

- **A prata** sai da bolsa dele, nunca acima de 60% dela (a regra do quadro, 23). Quem é pobre paga com o que sabe e o que tem.
- **A peça que ele tem** vale pelo `mercado.valor` (a categoria, o desgaste, o tamanho). **A peça que ele forja** (o ferreiro, o coureiro) sai da mão dele pela **Lei do Valor**,
  na forja do mundo, com a semente, no dia em que paga: a chance de cada categoria é a de sempre (B2, diferença 0). Sai o que sair; a janela diz "uma obra da mão dele".
- **A lição** vale os 10 blocos no salário de quem ensina (14.7), e abre o ensino sem a estima, como o pedido de ensino ganho (29.6). **O escrito** vale o preço de tabela dele.
  **A pista e o lugar** não têm preço, e só vão do grau 2 para cima.
- **Nunca uma classe.** O prêmio dá a chave; a classe segue pedindo as outras chaves e o "aceito" (8.2).
- **A experiência:** a oculta cumprida é feito, como a missão (`nivel.nivel_missao`, pela dureza: 10, 20, 40, 80). **Sem fama e sem notícia:** é segredo.

### 2.7 Os lugares
| O segredo | Onde (a semente sela) | O que pede, achado | O que dá |
| --- | --- | --- | --- |
| o túmulo | onde cada lenda morta da crônica morreu (9 a 18) | um feito do tema da lenda (dureza 4) | a chave do legado da Lendária e o primeiro passo da cadeia (8.6) |
| a oficina velha | a de cada mestre ferreiro morto da crônica | reacender a forja: blocos de trabalho ali | o caderno (o escrito do Mestre de Molde, do Armador de Hoste, ou de uma Épica gerada da forja) |
| o esconderijo | 1 em 3 das masmorras, ermos e ruínas (d) | nada, ou o guardião (a luta de sempre) | prata e peça, pela banda do grau 2 a 4 |
| o altar torto | 1 a 3 por mundo | nada | a pista de um feito torto deste mundo |

- **Achar:** estar no lugar e procurar (`ocultas.py procura`: 1 bloco leve, `teste.rola` Percepção, com a manha). Com a pista, a CD do grau (15, 20, 25, 30); sem ela, +10.
  **A procura é rolagem oculta, sempre:** à mesa só "achou" ou "não achou nada", porque a CD diria se há algo ali. Onde não há nada, a mesa é igual.
- **A pista** vem do pedido de outra pessoa (o prêmio), da crônica contada pelo velho (22.2), da notícia, do escrito. Achado uma vez, o segredo é de quem achou.
- **A corrida** (pergunta 3): o rival que limpa a masmorra pode levar o esconderijo dela (a conta rápida, com chance); o túmulo e a oficina, não.

### 2.8 A chave SEGREDO e as Secretas
- **Quem ensina** (10 blocos de lição juntos): a oculta diz quem tem a classe ou a mão de Mestre e põe a confiança onde ela precisa estar (opinião +3 ou mais, 8.2).
  O prêmio "o mestre que ensina" é ele aceitar ensinar, sem a estima, como o `ensino_aceito` de hoje.
- **O escrito** (30 de estudo): o item `escrito` com `classe: CHAVE` (9.2). Vem do prêmio de grau 3 ou 4, da oficina velha, do esconderijo.
- **O lugar** (o túmulo, a oficina velha): o achado fica em `mundo.ocultas` e o `classe.reconhece` o lê como a chave.
- **O selo garante a pista:** toda Épica do núcleo tem pelo menos uma fonte de SEGREDO alcançável no mundo gerado (um mestre vivo com pedido, um escrito selado, um lugar). MO2 confere.
- **As Secretas:** o feito torto nunca é listado. A oculta só dá **a forma** de um feito torto deste mundo, contada como história ("contam de um homem que apanhou
  vinte golpes sem revidar, e viveu"): nunca o nome da classe, nunca a lista, uma por pista.

### 2.9 O que o jogador vê e o que fica com o Mestre
- **Antes de abrir:** nada. Nem quem tem pedido, nem o grau. Só o sinal, uma vez (2.4), e o que a gente lembra dele (a MESA de hoje).
- **Aberta:** a janela inteira, na caixa, na pergunta e no 📢 A VOZ. **Tomada:** "As suas missões" (`missoes.py ver`), com a marca "(de confiança)"; e `ocultas.py ver`.
- **O lugar:** só depois de achado. Antes, nem que há algo ali.
- **SÓ O MESTRE** (`ocultas.py mestre`): o selo (o hash, o dia, quantas); as ocultas **perto de abrir** (a confiança a 2 ou menos do limiar, de quem está no lugar
  ou anda com o personagem), com a porta e o que falta; os segredos dos lugares que o personagem conhece; a segunda forma, quando a primeira caiu. Nunca a lista inteira.

### 2.10 Cumprir, falhar, morrer
- **Cumprir** (`missoes.py entrega MID`, o de hoje): o confere do tipo; o prêmio num evento só; ele lembra +3 (grau 1 e 2) ou +5 (3 e 4); no grau 3 ou mais, o laço "amigo".
- **Falhar:** o prazo vence (a `virada`) ou ele larga: o custo da janela; o pedido fecha. **Nada fechado volta a abrir.**
- **Quem pede morre:** a oculta morre com ele, sem custo (a tomada para, sem custo). O pedido não passa ao herdeiro. O segredo do lugar não morre.

---

## 3. Os dados

| Onde | Campo | Forma | O que é |
| --- | --- | --- | --- |
| `mundo.json` | `ocultas` | `{OID: {estado, dia, forma, sinal, recusas, xid, mid, achou}}` | só o que mudou; o conteúdo é `ocultas.gera(semente, OID)`, calculado na hora |
| `mundo.json` | `oculto['selo/ocultas']` · `oculto['selo/ocultas/PID']` | `{hash, dia, n}` | o selo da entrada e o de quem nasceu depois |
| `mundo.json` | `missoes[MID]` (de hoje) | e `oculta: OID`, `premio: {prata, peca, licao, escrito, pista, lugar}`, `falha: {opiniao, lacos, mais}` | a oculta tomada mora no registro das missões, fora do quadro |
| o item | `escrito.classe` (9.2) · `historia` (de hoje) | CHAVE · a linha "prêmio de OID" | o escrito da Épica; de onde veio a peça |
| a pessoa | nada novo | a memória, os laços e o `marca.ensino_aceito` de hoje | |

`estado` da oculta: `selada` (ausente do mapa) → `aberta` → `tomada` → `cumprida` ou `falhou`; `aberta` → `espera` (a primeira recusa) → `aberta` ou `fechada`;
qualquer uma → `morta`. Só anda para a frente.

---

## 4. Os verbos e os eventos

| Efeito | Novo? | O que faz | Em que evento |
| --- | --- | --- | --- |
| `['mundo', 'ocultas', OID, 'estado', 'poe', X]` | novo | recusa OID que o `gera` não conhece, o passo para trás, e qualquer coisa depois de `cumprida`, `falhou`, `fechada` ou `morta` | oculta, missao, mestre |
| `['mundo', 'ocultas', OID, 'sinal'\|'recusas'\|'xid'\|'mid'\|'forma'\|'achou', 'poe', v]` | novo | o sinal só uma vez; a forma só 1 ou 2, e a 2 só se a 1 não cabe | oculta, mestre |
| `['mundo', 'oculto', 'selo/ocultas', 'poe', {...}]` | o verbo de hoje | o selo: só na entrada 4 e no gera; depois, só no "mestre" | entrada, gera, mestre |
| `['mundo', 'missoes', MID, 'poe', reg]` com `oculta` | o de hoje, validação nova | o quê, o prazo, a paga, o prêmio e a falha têm de ser os da janela calculada (`ocultas.janela`): nada se escreve à mão | oculta |
| `caixa.nova` (tipo "oculta") · memória · laços · `marca.ensino_aceito` · o item novo · a prata | os de hoje | a janela; a confiança; o prêmio | oculta, missao |

- **Tipo de evento novo:** "oculta" (o sinal, a abertura, a recusa, a procura, o achado, o prêmio, a falha). A entrada da fase 4 sela.
- **A validação** confere, além do de cada verbo: um pedido por pessoa; o prêmio dentro da banda do grau (a peça forjada, pela Lei do Valor, fora da conta do teto);
  a prata até 60% da bolsa; a oculta tomada só depois do "aceito"; nenhuma classe no prêmio; o selo que não bate é avisado na MESA do Mestre.

---

## 5. Onde entra no motor

| Arquivo | N/M | O que |
| --- | --- | --- |
| `tabelas_ocultas.py` | N | os pedidos por papel (o quê, o tipo, a âncora, as duas formas), os segredos de lugar, a porta por grau, a banda do prêmio, os prazos, os custos, as proporções de grau, a CD da procura. Nenhum número da oculta fora dela |
| `ocultas.py` | N | `gera(semente, oid)` (a função pura) · `sela(E)` e `confere_selo(E)` · `reconhece(E)` (o fim do ato) · `janela(E, oid)` · `abre`, `aceita`, `recusa` (pela caixa) · `procura(E, pid)` (o lugar, `teste.rola` oculto) · `premio` · `falha` · `morte` · `virada` · `mesa`, `voz`, `so_mestre`; a linha de comando `ver`, `procura`, `mestre` |
| `missoes.py` | M | os tipos ACHAR e OBRA no `texto` e no `confere`; a oculta fora do quadro e fora do plano dos rivais; o `cumpre` paga o prêmio da oculta, sem fama nem notícia; a `virada` cobra o custo dela |
| `caixa.py` · `ato.py` · `turno.py` | M | o pedido "oculta" com a janela inteira; o `reconhece` no fim do ato; a MESA, o 📢 A VOZ e o SÓ O MESTRE |
| `classe.py` (o do Motor 10) | M | a chave SEGREDO lê a lição do mestre, o escrito estudado e o lugar achado |
| `estado.py` · `gera.py` · `cria.py` · `gente.py` | M | os verbos e o evento "oculta"; a entrada 4 sela; o Dia 1 sela; quem nasce é selado; quem morre leva a sua |
| `rivais.py` · `conta.py` | M | (se a pergunta 3 for a) o rival que limpa a masmorra leva o esconderijo, com chance |
| `provas_ocultas.py` | N | o banco MO (seção 6); o `provas_classes.py` e o `provas_mundo.py` o rodam |
| `REGRAS.md` · `MUDANCAS.md` · `GUIA_MUNDO.md` | M | o cap. 33 (a missão oculta); a seção "A VOZ" do GUIA, que hoje a anuncia para a fase 4 |

Tamanho (d): perto de 700 linhas, dentro das 2.400 da fase 4 ou somadas a elas.

---

## 6. O banco (`provas_ocultas.py`; as metas)

| Meta | O que se mede | A faixa aceita |
| --- | --- | --- |
| MO1 O SELO | 20 sementes; um ano do `provas_ano.py`; eventos forjados à mão | mesma semente, mesmas ocultas; o hash da entrada bate no fim do ano; o evento que escreve conteúdo fora do `gera` é recusado; a tabela mudada acusa o selo |
| MO2 QUEM TEM | 20 sementes | um pedido por nomeado vivo; grau 1 de 45 a 55%, 2 de 25 a 35%, 3 de 12 a 18%, 4 de 3 a 7%; todo túmulo de lenda e toda oficina de mestre morto com segredo; esconderijos em 1 de 3 (±10 pontos); cada Épica do núcleo com uma fonte de SEGREDO alcançável |
| MO3 A PORTA | 1.000 personagens simulados | nunca abre sem a confiança **e** o feito; abre no fim do ato em que batem (um por ato); nada sem o "aceito"; no máximo 3 abertas ou tomadas; a recusa volta uma vez em 28 dias, a segunda fecha |
| MO4 A JANELA | toda janela aberta no MO3 | diz o quê, o prazo, a paga e o custo; o 📢 A VOZ a leva; os números são os do script; o registro da missão é igual à janela |
| MO5 O PRÊMIO NA TABELA | 10.000 prêmios | o valor (prata, valor da peça, lição, escrito) da metade ao teto da banda (a peça forjada: a média na banda); a prata até 60% da bolsa; a peça forjada com a chance de cada categoria do `oficio.dist_valor` (B2, diferença 0); nunca uma classe |
| MO6 A FALHA CUSTA | prazos vencidos e larga, nos quatro graus | a opinião e os laços pela tabela; o pedido fecha; a fama não muda; o lugar fica |
| MO7 O OCULTO SEGUE OCULTO | 200 turnos de mesa, com e sem pedidos e segredos | nenhuma palavra do conteúdo selado na MESA, na VOZ e no MUNDO antes de abrir; a procura sem segredo e a procura que falha dão a mesma mesa; o SÓ O MESTRE só com as perto de abrir; a pista do feito torto sem o nome da classe e sem lista |
| MO8 O RITMO E A MINA | 300 carreiras de Ferord; o robô que só agrada | de 2 a 6 abertas nos primeiros 100 dias (d); o robô que só agrada não abre grau 2 ou mais; a prata das ocultas até 25% da prata do quadro no ano; o NV1 passa |
| MO9 A CHAVE SEGREDO | as Épicas do núcleo pela via da oculta | a lição só com 10 blocos juntos e a opinião +3 (ou o prêmio); o escrito, 30; o lugar achado vale; o `reconhece` só com as três chaves; o CL5 passa |
| MO10 OS LUGARES | 2.000 procuras | fora do lugar, recusa; a CD com e sem a pista; a chance bate com a exata (`teste.rola`); achado uma vez só; (3a) o rival leva de 0 a 2 esconderijos por ano |
| MO11 A MORTE | quem pede morre, aberta e tomada | morta, sem custo; nada passa ao herdeiro; o selo de quem nasce depois entra e bate |
| MO12 O ANO | o `provas_ano.py` com as ocultas | o B1 passa; nenhuma oculta reabre; o selo bate no fim |

---

## 7. Para depois, os riscos e as perguntas

**Para depois.** A gente do mundo pedindo aos rivais (hoje, só ao personagem). O segundo pedido, depois de um ano, a quem cumpriu o primeiro. A missão de lugar que
muda com o tempo (a ruína que desaba). O texto de cada pedido em mais de duas formas.

**Os riscos.**
1. **A âncora que caiu:** a segunda forma cobre quase tudo; a que não cabe nas duas morre sem custo, e o banco conta quantas (MO2, d: até 5%).
2. **A mina de confiança:** o feito segura. A memória guarda 12 fatos e o peso para em 5; o robô que só agrada para no grau 1 (MO8).
3. **Quem lê este desenho** sabe os tipos e as bandas, mas não o que foi selado para quem: o conteúdo é da semente, e o SÓ O MESTRE filtra.
4. **A caixa cheia:** a janela oculta ocupa uma das 7 vagas. Por isso uma por ato e três de uma vez.
5. **O selo e o conserto do código:** todo conserto que mexa em `tabelas_ocultas` depois da entrada precisa de evento "mestre" e de aviso ao jogador (MO1).

**As perguntas ao jogador** (o código responde: "1a.2a.3a.4a"; a primeira letra é a recomendação).
1. **Quem tem pedido.** (a) Cada nomeado tem um, na vida, a maioria pequeno (grau 1 em metade). (b) Só 1 em 3 tem, e todos maiores. (c) Cada um tem um por ano,
   renovado depois de cumprido. **Recomendo (a):** é o que a sua resposta 3a disse, "cada pessoa com nome"; e um por vida faz cada confiança valer.
2. **O que se vê antes de abrir.** (a) Nada, só o sinal: uma linha, uma vez, quando falta pouco. (b) Nada mesmo. (c) A mesa marca quem tem pedido.
   **Recomendo (a):** o sinal diz que vale insistir com aquela pessoa, sem dizer o quê; (c) mata o segredo.
3. **A corrida nos lugares.** (a) O rival que limpa a masmorra pode levar o esconderijo dela; o túmulo, a oficina e os pedidos de pessoa são só seus. (b) Ninguém mais
   acha nada. (c) Os rivais também recebem pedidos de confiança. **Recomendo (a):** o mundo corre sem tirar de você o que só a confiança abre.
4. **O pedido que esconde.** (a) 1 em 8 pedidos esconde uma coisa, selada também (o irmão não morreu, fugiu; a carga é contrabando), que se revela ao cumprir ou ao
   investigar e muda o prêmio ou abre um segundo pedido. (b) Nenhum esconde. **Recomendo (a):** mundo duro tem gente que mente; e a verdade também está selada.
