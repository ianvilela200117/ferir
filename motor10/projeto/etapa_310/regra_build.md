# A BUILD DO NASCIMENTO E AS ORDENS DE AGORA (a etapa do Dia 310, a parte 7): o texto da regra, para a junção

O jogador, Dia 310: "a habilidade devem ser de acordo com a build montada no nascimento" · "só há o ataque básico" · "Já viu um RPG sem habilidade?".
O código está feito e provado (`tabelas_build.py`, `agora.py`, `cria.py`, `habilidade.py`, `provas_build.py`). Aqui: os textos novos do REGRAS (27.1, 27.2, 3.17, 29.6), as linhas velhas a trocar, as linhas do guia e a do diário.

---

## 1. OS TEXTOS NOVOS DO `REGRAS.md`

### 27.1 A build do nascimento (entra no fim do capítulo 27)

Quem nasce escolhe também **a build**: três por berço (a, b, c), 33 ao todo. A build diz a arma (ou o foco), **duas técnicas de luta** que servem a ela, os feitiços, se é mágica, e **uma classe Comum** (Recebida), com a habilidade única da classe.

- **É presente, e tem conta.** As duas técnicas nascem no Aprendiz e não gastam ponto da árvore (`marca.nascenca = {build, nos, tec}`; `arvore.pontos` não conta esses nós). A que vem de um nó de degrau I deixa o nó comprado, e o degrau II do ramo já abre. As duas **ocupam vaga**: no nível 5, 2 das 4. A habilidade que a classe dá não ocupa, como sempre.
- **O que a build não muda:** os atributos do berço, o lugar, a família, a tradição. A mão soma o que a do berço somava (4 pontos de Iniciante em dois caminhos, ou 2 num só), e o que se leva vale o que o berço dava, com no máximo uma peça Comum a mais (até 25 de prata de diferença): quem pede arma ou escudo a mais sai com menos prata.
- **A prata do berço (a revisão da etapa):** sai primeiro da bolsa de quem cria o personagem (o chefe do berço) e, o que faltar, do caixa do lugar; nada cria prata (`cria.prata_do_berco`). A oferta (a inteira, a curta, a de um berço) e a pergunta do berço dizem a prata que ele VAI levar hoje, pela mesma conta do nascimento; se é menos do que o berço daria, dizem "(a casa está apertada: daria N)". A linha de cada build diz o que ela muda no que o berço leva: as peças, a prata, a carga, os feitiços.
- **A primeira build de cada berço** é a do berço de sempre (a mão, as peças, os feitiços); só a da botica troca a mão na coleta pela da adaga, para nascer sabendo usar a arma. Quem não diz a build NÃO nasce com ela calado: o `cria.py nasce` recusa e diz o que falta (27.2).
- **A desvantagem é dita:** cada build traz na oferta o ponto fraco dela e a fraqueza da classe; o berço diz como começa na luta (forte, no meio, abaixo do meio, fraco), pela medida. Duas são **de ofício** (a Erva Ruim e a Faca e Frasco): na luta, a mais fraca das três do berço.

Medido (1000 lutas por linha, o humano de nível 5, o robô dos dois lados), contra o mesmo berço como nascia antes (a arma dele, sem técnica nem classe) e contra o guarda de antes:

| Berço | Build | A arma | As duas técnicas | A classe | contra o berço de antes | contra o guarda de antes |
| --- | --- | --- | --- | --- | --- | --- |
| forja | a) **Quebra-Escudo** | martelo | Golpe de Quebra · Empurrão | Maceiro | 49% | 14% |
|  | b) **Muralha** | martelo e escudo | Tranco de Luta (nó) · Pele de Ferro | Guarda-Linha | 60% | 36% |
|  | c) **Ferreiro de Batalha** | malho, de duas mãos | Tranco de Luta (nó) · Giro do Malho | Malhador | 63% | 25% |
| caça | a) **Tocaia** | arco, com uma adaga de reserva | Mira Firme (nó) · Pé de Lebre | Mateiro | 54% | 39% |
|  | b) **Seta Ligeira** | arco, com uma adaga de reserva | Tiro Andando · Flecha de Brasa | Seteiro | 56% | 40% |
|  | c) **Espera de Javali** | lança e escudo | Guarda de Ponta · Gancho | Curtidor | 51% | 44% |
| guarda | a) **Muro de Espada** | espada e escudo, em malha | Corte Fundo (nó) · Riposta | Guarda-Linha | 56% | 59% |
|  | b) **Alabarda da Ronda** | alabarda, de duas mãos, em malha e elmo | Guarda de Ponta · Estocada Longa | Piqueiro | 59% | 59% |
|  | c) **Maça da Ronda** | maça e escudo, em malha | Guarda de Bigorna (nó) · Golpe de Quebra | Maceiro | 54% | 60% |
| mercador | a) **Faca de Balcão** | adaga | Passo Fantasma · Guarda de Bigorna | Tropeiro | 62% | 13% |
|  | b) **Espada de Escolta** | espada | Corte Fundo (nó) · Arco de Aço | Pelejador | 48% | 11% |
|  | c) **Cobrador** | maça | Golpe de Quebra · Empurrão | Maceiro | 59% | 14% |
| templo | a) **Mão que Fecha** | maça | Mão que Estanca (nó) · Guarda de Bigorna (nó) | Erveiro | 57% | 18% |
|  | b) **Martelo do Altar** | maça e símbolo da fé | Golpe de Voto (nó) · Empurrão | Benzedor | 52% | 15% |
|  | c) **Porta do Santuário** | lança e escudo | Manter à Distância (nó) · Guarda de Ponta | Guarda-Linha | 59% | 25% |
| nobre | a) **Duelista da Casa** | espada Incomum (a da família) e escudo, em malha | Corte Fundo (nó) · Passo Fantasma | Pelejador | 50% | 88% |
|  | b) **Montante da Casa** | montante Incomum (o da família), de duas mãos, em malha e elmo | Riposta · Passo Fantasma | Esgrimeiro | 56% | 91% |
|  | c) **Lança de Torneio** | lança Incomum (a da família) e escudo, em malha | Manter à Distância (nó) · Estocada Longa | Lanceiro | 66% | 92% |
| torre | a) **Voz da Torre** | cajado e magia | Mana Curta (nó) · Pé de Lebre | Conjurador | 57% | 54% |
|  | b) **Riscador da Torre** | cajado e magia | Corrente (nó) · Pé de Lebre | Riscador | 55% | 49% |
|  | c) **Lâmina e Faísca** | adaga e varinha | Corrente (nó) · Passo Fantasma | Guarda-Linha | 53% | 45% |
| bruxa | a) **Sangue Pago** | talismã, magia e adaga | Rito de Veia (nó) · Mana Curta (nó) | Selador | 62% | 44% |
|  | b) **Erva Ruim** (de ofício) | talismã, magia e adaga | Mana Curta (nó) · Pé de Lebre | Erveiro | 50% | 33% |
|  | c) **Faca da Encruzilhada** | adaga e talismã | Rito de Veia (nó) · Passo Fantasma | Gumeiro | 53% | 40% |
| druida | a) **Casca e Espinho** | cajado e magia | Guarda de Bigorna · Pé de Lebre | Silvano | 63% | 62% |
|  | b) **Flecha do Ermo** | arco | Tiro Firme · Pé de Lebre | Seteiro | 56% | 33% |
|  | c) **Mão de Folha** | cajado e magia | Mão que Estanca (nó) · Corrente | Erveiro | 56% | 52% |
| botica | a) **Faca e Frasco** (de ofício) | adaga | Corte Fundo (nó) · Pé de Lebre | Destilador | 54% | 6% |
|  | b) **Flecha de Botica** | arco, com uma adaga de reserva | Flecha de Brasa · Tiro Firme | Seteiro | 58% | 24% |
|  | c) **Foice Curta** | adaga | Passo Fantasma · Pé de Lebre | Erveiro | 55% | 10% |
| rua | a) **Faca de Beco** | adaga | Corte Fundo (nó) · Passo Fantasma | Esgueiro | 60% | 16% |
|  | b) **Flecha do Telhado** | arco, com uma adaga de reserva | Tiro Andando · Tiro Firme | Seteiro | 56% | 31% |
|  | c) **Duelista de Taverna** | espada | Teima · Passo Fantasma | Pelejador | 48% | 17% |

As faixas, escritas antes de medir: contra o berço de antes, a de luta de 50 a 72%, a de ofício de 30 a 72%; contra o guarda de antes, até 75%. A última não servia para a casa nobre, que com a arma Incomum da família já vencia o guarda de antes em 86 a 90%: para ela a conta é "no máximo 7 pontos acima do que já fazia". O item segue decidindo: a build dá de 0 a 14 pontos no berço dela; a arma da família dá 40.

No piso da faixa, e dito sem enfeite (a medida da junção, com as únicas já na luta; 600 lutas por linha, ±4 de ruído): o Quebra-Escudo, a Espada de Escolta, o Duelista da Casa, o Montante da Casa, o Duelista de Taverna e a Erva Ruim (esta, de ofício) ficam perto do empate com o berço de antes (de 46 a 56%, conforme a rodada). As duas técnicas delas trocam o jeito de lutar, não a conta do duelo: o Montante e a Espada de Escolta pagam o escudo, o Quebra-Escudo só rende contra quem veste ferro, e quem gasta vaga no Pé de Lebre ou no Passo Fantasma compra a saída com vida, que o duelo de robô não mede. A tabela acima é a dessa medida. A palavra do berço sobre a força na luta (forte, no meio, abaixo do meio, fraco) também é a dela: o druida, que com as únicas mede de 45 a 47% contra o guarda, passou a "no meio".

**O berço do druida (a revisão da etapa):** nascia com Afinidade 55 e levava um cajado que pede 60 (−1 na Conjuração desde o berço; com o dado do nascimento, até −3). Passou a Afinidade 60 e Vontade 50 (eram 55 e 55): a soma segue 340 e a Mana é a mesma. As três linhas dele na tabela são da medida nova (2400 lutas por linha, ±2): a Casca e Espinho foi de 55 a 62% contra o guarda de antes, a Flecha do Ermo de 35 a 33%, a Mão de Folha de 50 a 52%; todas dentro das faixas. O dado do nascimento ainda troca 5 pontos entre dois pares de atributos: um druida humano em quatro nasce com a Afinidade abaixo de 60 (−1 no cajado, raro −2; antes eram três em quatro, e até −3), e a MESA o diz ("falta atributo").

### 27.2 As perguntas e a criação reaberta (entra depois da 27.1)

- **As perguntas, hoje:** 1 o povo · 2 o berço · 3 a inclinação · 4 a build · 5 a segunda inclinação (só o humano). O nome vai por extenso. Cada código se lê **pela pergunta daquele número**, e não pela posição: "4b.3c.1b.2a" vale, e o caderno de antes da build (em que a 4 era a segunda inclinação) também se lê certo.
- **O nascimento não completa calado (a revisão da etapa):** sem o povo, o berço, a inclinação ou a build, o `cria.py nasce` recusa e diz o que falta. O humano diz também a 5: um caminho que não seja o da 3, ou "5r" (nenhuma); se repete o caminho, a recusa diz a saída. Quem não é humano e respondeu a 5 nasce, e a saída diz que ela ficou de lado. A resposta livre (`turno.py livre 1 "anão"`) vale, e o que se diz por extenso no próprio nasce (`povo=`, `berco=`, `inclinacao=`, `build=`, `inclinacao2=`) vale por cima do caderno; o que o nasce trocou, ou deixou de lado, a MESA e o RETOMAR dizem como nasceu ("peso (antes: forja)"). **O nome é de um só entre os vivos:** o de quem já vive é recusado (na luta cada um tem um nome só dele), como é o que a ordem da luta não lê (os dois-pontos, a palavra "grupo"); a recusa sugere o segundo nome.
- **Os códigos num turno, o nome no outro:** enquanto ninguém nasceu, o `turno.py fecha` devolve as perguntas da criação às abertas, na frente, de 1 a 5, e o SÓ O MESTRE do RETOMAR diz o que o jogador já respondeu e como repetir (`turno.py responde "1a.2c.3e.4b"` e `cria.py nasce nome=NOME`). As respostas são de quem nasceu: se ele morre no mesmo turno, não passam ao próximo (é o `cria.py herda`, ou o `cria.py reabre`).
- **A letra é conferida:** os berços saem do acaso do dia. Se a pergunta do berço que o jogador leu já não é a de hoje (o relógio andou, ou a etapa entrou no meio), o nascimento recusa e manda ao `cria.py reabre`; a MESA da criação avisa no SÓ O MESTRE. A build respondida de outro berço também é recusada.
- **O voto, o laço e a dívida do berço:** a saída do nascimento e o "Você" da MESA dizem qual é, o que proíbe e o que custa quebrar (`magia_mundo.compromisso_diz`). O voto do Martelo do Altar sai no dado do nascimento: o da lâmina ou o do socorro (a oferta diz os dois).
- **De uma vez ou em duas:** a oferta (`cria.py ofertas`) já traz as três builds embaixo de cada berço, para responder tudo numa mensagem só. A MESA da criação traz a oferta ENXUTA (menos de 12 KB: os povos inteiros, cada berço e cada build numa linha; dito o berço, as três builds dele por inteiro); a inteira fica no `cria.py ofertas`, a curta no `cria.py ofertas curto`. Se o jogador diz primeiro o berço, a pergunta 4 passa a mostrar, no caderno, só as três dele (`cria.py ofertas berco=LETRA` dá as mesmas três).
- **`cria.py reabre`** (o mundo em curso em que o personagem morreu): ele deixa a cadeira do jogador, as perguntas da criação que estavam abertas saem, as de hoje se abrem de 1 a 5 e as outras perguntas do turno vêm depois, sem se perder. Nada rola, o relógio não anda. Com personagem vivo, recusa. O próximo nasce com o número seguinte (`eu_3`, no save do jogador). O comando imprime a oferta curta e as perguntas. No save que ainda não recebeu a etapa (sem o marco `entrada/310`), `cria.py perguntas`, `reabre` e `nasce` recusam e mandam ao `python3 etapa310.py entrada`; o mundo do `gera.py` já nasce com o marco.

### 3.17 As ordens de agora (entra no fim do capítulo 3)

A cada parada da luta, **depois do PAROU PORQUE**, o quadro mostra a quem o jogador comanda o que ele pode mandar fazer agora: uma linha por coisa (cada técnica, Arte, feitiço, poção, encanto e a única da classe), com **a ordem exata a escrever**, o que ela faz, o preço e o que resta. A que não pode sai como "não agora", com o porquê; as que não têm ordem (a Riposta, a Teima, o Pé de Lebre...) saem numa linha só, "valem sozinhas".

- Só entra o que serve à arma na mão e à cena: a Mão que Estanca aparece quando há ferido ao alcance, o antídoto quando há veneno, a luz quando está escuro. Quem não traz nada disso, e quem o jogador não comanda, não ganha linha nenhuma.
- **A ordem mostrada é sempre aceita:** cada uma é conferida pelo próprio `luta.ordem` numa cópia da luta. Ler o quadro não rola dado nem muda nada.
- A Arte e o feitiço de alvo longe saem com "(longe: ele chega e faz)": a ordem fica de pé enquanto ele anda.
- `fazer bigorna` e `fazer pé de lebre` (que não são ordens) respondem com a ordem certa: `atacar ALVO bigorna`, `recuar`.
- O robô deixou de gastar a Arte pequena de área (o Giro do Malho, o Arco de Aço) num inimigo só: ela pede dois ao alcance, como o texto dela dizia (no duelo, valia 14 pontos a menos para quem a tinha).

### 29.6, a linha "o mestre" da tabela (troca a `REGRAS.md:2938`)

| o mestre | quem tem a habilidade no **Aprendiz** ou mais a ensina; ela nasce no Iniciante. **De graça**, a quem ele estima: a opinião 0 basta para a fraca, 1 para a normal, 3 para a forte (ou a quem lhe pediu pela fala e ganhou: a marca `ensino_aceito`, como antes). **Ou por prata:** sem essa estima, ele cobra o salário do dia dele por bloco, e só ensina dentro da jornada dele (2 blocos no dia); a prata só muda de mão. A quem ele quer mal (−3 ou menos), nem por prata. Os blocos de treino juntos: **6, 10 e 20** (a fraca, a normal, a forte): `habilidade.py ensina PID CHAVE [blocos=N]`, os dois no mesmo lugar, uma jornada de 2 blocos por vez, a conta em `marca.ensino`; ninguém vivo ensina um apelão | Mestre |

E, na lista logo abaixo da tabela, uma linha nova:

- **As que ninguém ensinava** (o Corte Fundo, o Golpe de Quebra, a Varrida, a Teima, o Brado) e as Artes pequenas têm agora a origem "mestre". A MESA diz numa linha, em "Você", quem ensina o quê no lugar ("Ensinam aqui: Ilane [ilane] o Corte Fundo (corte_fundo), de graça"): até 3 pessoas, 2 técnicas cada, só o que o personagem não tem e lhe serve.

---

## 2. AS LINHAS VELHAS A TROCAR

- `REGRAS.md:2619`: "(`cria.py ofertas`)" passa a "(`cria.py reabre` abre as perguntas de novo; `cria.py ofertas`)".
- `REGRAS.md:2643`: "os 6 povos, os 6 BERÇOS" passa a "os 6 povos, os BERÇOS (até 11), cada um com as três BUILDS dele (27.1),".
- `REGRAS.md:2645` e `2646`: "3 a inclinação, 4 a segunda (só do humano)" passa a "3 a inclinação, 4 a build, 5 a segunda inclinação (só do humano)"; `cria.py nasce "1a.2c.3e.4r"` passa a `cria.py nasce "1a.2c.3e.4b.5h"` (o humano diz a 5: um caminho, ou "5r", nenhuma).
- `REGRAS.md:2647` e `2648` (a revisão da etapa): "a prata (que sai da casa: nada nasce)" passa a "a prata (que sai da bolsa de quem cria o personagem e, o que faltar, do caixa do lugar: nada nasce; a oferta e a pergunta do berço dizem a de hoje)".
- `REGRAS.md:2649` (a revisão da etapa): "A MESA da criação mostra tudo isso antes de o personagem existir." passa a "A MESA da criação mostra a oferta enxuta (27.2) antes de o personagem existir; a inteira é o `cria.py ofertas`."
- `REGRAS.md:2849` (29.2, as vagas): "até **6** habilidades por pessoa (as de classe, na fase 4, não ocupam vaga); a sétima pede esquecer uma" passa a "**as do nível** (4 no começo, e as da faixa: 37.2; as de classe não ocupam vaga); a que passa delas pede esquecer uma". (Desde a build do turno 42 o gravador já contava assim; as portas do mestre, da lição, do estalo e da saída da classe conferiam 6 fixo e deixavam a pessoa treinar para nada.)
- `REGRAS.md:2938`: a linha acima (29.6).

- `REGRAS.md:2957` (29.8): "a Guarda de Bigorna, a Teima)" ganha no fim: " As que passaram a se ensinar (29.6) não mudam o que a gente do mundo traz da vida."
- `REGRAS.md:2966`: "as 6 vagas" passa a "as vagas do nível".
- `REGRAS.md:2969`: "(3 de 6 vagas)" passa a "(3 de 4 vagas)".
- `REGRAS.md:3279`: "fora das 6 vagas" passa a "fora das vagas".
- `REGRAS.md:3785` (37.2, os pontos): juntar no fim " Os nós de nascença (27.1) não gastam ponto."
- `REGRAS.md:3815` (Os comandos): "o mestre ensina (juntos, no mesmo lugar)" ganha ", de graça a quem estima ou pelo salário dele".
- `REGRAS.md:3914`: a linha do `cria.py` passa a `python3 cria.py ofertas [berco=LETRA] | perguntas | nasce "1a.2c.3e.4b.5h" nome=NOME | reabre | herdeiro PID | herda`, e juntar em cima dela `python3 provas_build.py [N] [medir | bn1 ... bn13]`.
- `LEIA.md:58`: "os seis berços (famílias do mundo)" passa a "os berços (famílias do mundo), com as três builds de cada um,".
- `LEIA.md:59`: "1a.2c.3e.4r" passa a "1a.2c.3e.4b.5h" (povo, berço, inclinação, build; a 5, só o humano, que a diz sempre: um caminho, ou "5r").
- O arquivo de abertura da raiz do repositório (o que o Mestre lê no começo de cada sessão; "Abrir o mundo novo", item 5): "O `turno.py fecha` escreve o RETOMAR, a MESA e a HISTÓRIA sozinho" não é verdade para a HISTÓRIA: quem escreve a `HISTORIA.md` é o `python3 historia_publica.py` (o Mestre o roda depois do nascimento: ela ainda conta o personagem de antes).

## 3. AS LINHAS DO `GUIA_MUNDO.md`

- **Linhas 13 a 16 (a criação), no lugar das de hoje:**
  - `python3 cria.py ofertas` (os povos; os berços, cada um com as três builds dele; os caminhos) · `cria.py ofertas berco=c` (só as três de um) · `python3 cria.py perguntas` (já abertas no mundo novo).
  - O jogador responde "1a.2c.3e.4b" (povo, berço, inclinação, build; e a 5, a segunda inclinação, se é humano: um caminho, ou "5r", nenhuma) e diz o nome. Nada se completa sozinho: o que faltar, o `cria.py nasce` recusa e diz. Se ele diz só o berço, a pergunta 4 e a MESA passam a mostrar as três builds dele por inteiro.
  - `python3 turno.py responde "1a.2c.3e.4b"` e `python3 cria.py nasce nome=NOME` (lê as respostas guardadas; ou `nasce "1a.2c.3e.4b" nome=NOME`); depois `turno.py abre`. O texto do nascimento diz a build inteira (a arma, as duas técnicas, a classe e a única), a prata e de onde saiu, e o voto, o laço ou a dívida do berço. Contar isso ao jogador. Se o jogador deu os códigos num turno e o nome no outro: o SÓ O MESTRE do RETOMAR diz o que ele já respondeu; repetir o `responde` com esses códigos e nascer. Depois do nascimento, `python3 historia_publica.py` refaz a HISTORIA.md.
  - Em vida: `cria.py herdeiro PID`. Morto o personagem: `cria.py herda`; sem herdeiro, `cria.py reabre` (as perguntas de hoje na frente, as outras guardadas; imprime a oferta curta). Se a MESA da criação avisar que a pergunta do berço já não é a de hoje, `cria.py reabre` antes de o jogador responder.
- **Linha 28 (as habilidades), o pedaço do `ensina`:** "`ensina PID CHAVE` (quem tem o Aprendiz ensina: de graça com a opinião 0, 1 ou 3, pela força da técnica; senão, pelo salário dele por bloco, dentro da jornada dele; 6, 10 ou 20 blocos; a MESA diz quem ensina o quê no lugar)".
- **Linha nova, na luta (depois da 29):** "As ORDENS DE AGORA (no quadro, depois do PAROU PORQUE): contar ao jogador as que podem, com a palavra dele, em vez de perguntar só 'ataca?'. A ordem vai exatamente como está escrita ali."

## 4. A LINHA DO `MUDANCAS.md`

## Dia 310 do mundo novo (fora do jogo): a build do nascimento e as ordens de agora
- **Por quê:** "só há o ataque básico"; "a habilidade devem ser de acordo com a build montada no nascimento".
- **Novos:** `tabelas_build.py` (as 33 builds), `agora.py` (as ordens de agora), `provas_build.py` (BN1 a BN13). **Mexidos:** `cria.py` (a build, os códigos pela chave da pergunta, `reabre`), `habilidade.py` e `classe.py` (as vagas do nível em toda porta; o mestre que ensina do Aprendiz, por estima ou por prata; o robô e a Arte de área), `arvore.py` (os nós de nascença não gastam ponto), `luta.py` (o quadro), `atributos.py` (o papel do berço se lê pelo começo do `sobre`, como no `fio.berco`: a build troca o fim da frase, e sem isto 20 das 33 perdiam os +10 em dois atributos novos), `turno.py` (a mesa da criação).
- **A revisão da etapa (o nascimento, a entrada e o turno):** a prata do berço sai da bolsa de quem cria e depois do caixa, e a oferta diz a de hoje; a linha da build diz o que ela muda; o nascimento não completa calado; os códigos num turno e o nome no outro; a letra do berço conferida; a MESA da criação enxuta; o marco `entrada/310` (o mundo novo nasce com ele; sem ele, a criação recusa); o voto, o laço e a dívida ditos; a guarda da Maré vale para os personagens mortos; o segredo da entrada fora dos fatos do RETOMAR; o druida com Afinidade 60. As provas: BN9 a BN13 (`provas_build.py`), MM10 e MM11 (`provas_mare.py`).
- **As decisões do construtor, para confirmar:** o mestre só faz a técnica nascer (no Iniciante), não a sobe; a quem ele quer mal, nem por prata; o Romper a Linha e o Eco de Golpe não entram na oferta nem no quadro, porque a luta ainda não os lê; a faixa contra o guarda, para a casa nobre, é relativa ao que o berço já fazia.
