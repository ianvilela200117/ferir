# A regra das habilidades únicas: entre a gente (a etapa 310, a parte 10)

Escrito pela parte ÚNICAS-GENTE para quem junta. O pedido do jogador: "Cada classe também deve ter habilidades especiais, habilidades únicas, entendeu?". Os domínios: a fala, o preço, a cura, a manha, o estudo e a magia fora da luta, com o sono, a doença e a maldição, e as passivas deles. O motor: `unica_gente.py`; as portas são chamadas curtas nos outros módulos. O banco: `provas_unicas.py`, CU10 a CU15.

## 1. O capítulo (33.12, depois do texto do núcleo): "Entre a gente"

### 33.12.3 As únicas entre a gente: a ordem, o preço, a cobrança
- **A ordem é a do ofício.** Quem fala, fala pelo `fala.py`; quem vende, pelo `mercado.py`; quem cura, pelo `cura.py` ou pelo `magia_mundo.py tratar`; o ladino, pelo `manha.py` e pelo `masmorra.py`; a runa, pelo `encanto.py`. A ficha (`python3 unica.py ver`) diz a ordem inteira. A recusa vem **antes do dado**, diz o que falta, e não gasta nada. Cada uso é um evento só: o preço, o limite e o que ela fez entram juntos.
- **A que responde a uma falha** (o Casaco Vazio) para o ato e pergunta, só a quem a tem: `manha.py casaco larga=PEÇA|prata` ou `manha.py casaco nao`. Sem resposta, na virada a falha vale como sempre valeu.
- **O tempo dela é tempo.** O bloco de praça, a pá da cova, a noite de vela passam no relógio, com a fome e o sono. Se algo acontece no meio, o ato para, e diz por quê.

**A dívida e a palavra.** O que se promete tem dia e tem quem se lembre, e **cobra sozinho na virada**, sem o Mestre:

| A palavra | O que acontece quando vence |
| --- | --- |
| o Fiado | aquela loja não atende mais, quem vendeu lembra (−3), e a notícia corre como a do ladrão; `mercado.py pagar` fecha a conta e abre a porta. Não se ganha prata com ele: paga-se 20 / 15 / 10% a mais |
| o Nome no Caderno (e a Letra Miúda) | o Mestre diz se o outro cumpriu ou quebrou (`fala.py caderno QUEM cumpriu|quebrou`); 7 dias depois do prazo, sem resposta, o caderno conta como quebrada: os que souberam lembram |
| Assinado em Sangue | no dia, o outro paga; ou não paga, e acorda com a praga |
| Vendido no Mato, a Encomenda do Rei | passou o dia, quem encomendou lembra, e a encomenda se perde |
| o Papel que Vale Prata | vence, e é papel |
| Um pelo Outro | dias depois, o dono dá pela falta; sem saber de quem |

**A MESA diz tudo o que se deve e até quando** ("O que deve", "A palavra dada e o que lhe devem", "No caderno"), e o que está pronto para usar ("Tem pronto": a runa na pele, a armadilha no bolso, a chave de um dente, a cara de hoje).

**As verdades.** A única que arranca uma verdade (a Jura que Prende, os Mortos Falam, Vai e Conta, o Pecado Contado, Pelo Telhado) não inventa a resposta. O motor escreve em SÓ O MESTRE quem tem direito a quantas perguntas, a quem, e que **a resposta é verdadeira** (ou "não sei", se quem responde não sabe). O jogador pergunta; o Mestre responde. O oculto nunca vai à mesa por conta do motor.

**O preço das coisas.** Na loja vale o maior dos motivos da venda, não a soma, e nenhum passa do teto dela (80% pelos bens, 60% pelas peças); as peças seguem no preço que o jogador decidiu. O leilão, a medida do freguês, a caça prometida e o porta a porta vendem à gente, e rendem até onde a bolsa dela vai. A prata sempre sai da bolsa de alguém: nenhuma nasce.

**A cura.** Nenhuma única tira a ferida: ela adianta o repouso, ou faz a ferida pesar menos na luta. Somadas, com o tratamento de todo dia, a ferida grave ainda leva pelo menos metade dos dias dela.

**A fala.** As únicas entram na conta do pedido como parcela com nome. **Nenhuma compra o sim:** o que levaria a chance acima de 95% não entra (a conta diz "−N: a única não compra o sim").

**O que se leva à luta.** O giz, a runa na pele, a palavra na boca, a faixa, o caldo, o santo, a tala, o ponto, a pedra de tropeço, a armadilha no bolso, o pano e a cova se preparam fora e agem quando a luta abre. A mesa os conta na abertura ("Tino traz: o giz de brasa na espada; as juntas atadas"). O que se gastou, gastou-se.

**As da gente que também se usam na luta:** `fazer mal em ALIADO` (o Mal em Mim: puxa o pior mal do outro e fica com a parte dele) · `fazer costura em ALVO` (a ferida para de cobrar até o fim da luta) · `fazer atras em ALVO`, dito antes da primeira rodada e com um dos seus na frente (Já Estava Atrás: a primeira rodada sem ser achado e sem agir; quando a segunda abre, bate pelas costas antes de todos) · `fazer sangue em ALIADO` ou `si` (Bebe do Meu) · `fazer tripa em ALIADO` (a Linha de Tripa) · `fazer vai em ALVO` (Vai e Conta) · `fazer bolsa em ALVO` (Quanto Te Pagam) · `fazer passa em ALVO` (Já Tive Isso) · e Hoje Não, que dispara sozinha quando um dos seus cai.

**As passivas** entram no ponto da conta, valem sempre e para todos (a gente do mundo também), e a conta as diz pelo nome: "(com a Mão no Bolso +3)", "(o Chá de Cama +0,5)", "(a Boca de Praça +7 pontos, até o teto da casa)", "(a Mão de Casa: −1 de Mana)".

**O remate do trio, fora da luta** (a cruzada de três mães): com a única feita, a terceira mão dá o seu: parte da matéria volta (o fio), uma peça do grupo recobra durabilidade (a forja), meio dia de repouso (a cura), uma dose a cada tantas (a alquimia), o preço (o comércio), a Mana (o arcano), o sangue que paga o que faltava (o pacto), e os outros que a ficha diz.

**A gente do mundo usa as suas, sem ordem:** o curandeiro com única adianta 0,5 / 1 / 1,5 dia de repouso a mais (além da passiva de cura, se a tem) e deixa a febre pegar 10 / 15 / 20% menos; o mercador puxa 1 / 1,5 / 2 pontos nos bens, e só contra o personagem; o ladrão escapa da guarda 25 / 50 / 75% das vezes em que seria pego; o mercador que lucra leva 1 / 2 / 3 de prata a mais **do lugar**. Quem o personagem conhece, a mesa diz pelo nome da única; quem não conhece, só o que se vê; a Secreta, nunca.

**Medido** (`python3 provas_unicas.py 300 so=CU10,CU11,CU12,CU13,CU14,CU15`):

@@MEDIDAS@@

## 2. As linhas velhas a trocar (os números são os do ramo `e310-ugente`; conferir por grep)

- `REGRAS.md:917` (8.7, a mão de comércio): juntar no fim " As únicas de preço e o mercador com classe entram na mesma parte, o maior dos motivos, dentro do teto (33.12.3)."
- `REGRAS.md`, 14.6 (tratar a ferida, linha 1606): juntar " As únicas de cura entram pela mesma ordem: `tratar PACIENTE tala|pele|ponto|pedra|reino|peste|sangue|sem_cobrar` (33.12.3)."
- `REGRAS.md`, 30.2 (a conta da fala): juntar um item: "- **As únicas** (33.12.3) entram com o nome delas, fora do teto de +8, e nunca levam a chance acima de 95%."
- `REGRAS.md`, 18 (o ladino; a falha): juntar " A quem tem o Casaco Vazio, a falha pergunta antes de valer (33.12.3)."
- `REGRAS.md:2557` (22.2): depois de "o ladino furta" juntar " (e, com única, escapa mais)".
- `REGRAS.md`, "Os comandos", nas linhas de cada script:
  - `mercado.py`: `comprar COISA N fiado | pagar ID | recebe | vender COISA N papel=LUGAR|prova|orvalho|sangue com=QUEM|peso=dois | leilao PEÇA | porta COISA N | quente ITEM | medida ITEM para=QUEM | palavra BICHO com=QUEM | palavra entrega | esmola`
  - `fala.py`: `caderno QUEM "a promessa" [dias=N] | caderno QUEM cumpriu|quebrou | feira | adro | le QUEM | confissao QUEM [espalha] | jura QUEM "pergunta" | verdade NOME "pergunta" | compra QUEM | pede ... cara=NOME|miuda|favor`
  - `cura.py` (novo: a porta curta da cura): `emplastro PACIENTE | costura PACIENTE | doente PACIENTE`
  - `magia_mundo.py`: `tratar PACIENTE MODO | mal PACIENTE | guarda FEITIÇO | truque FEITIÇO | vela QUEM | reparte ALVO com=QUEM | ouvir [MORTO]`
  - `habilidade.py`: `faixa [ID,ID] | caldo [ID,ID] | cadeira ID [ID]`
  - `manha.py`: `casaco larga=PEÇA|prata | telhado LUGAR | troca COISA em PESSOA | atras | luva | chave | esquece | cega | sombra | copo ALVO | sola | moita [bate] | pano ALVO`
  - `encanto.py`: `giz PEÇA brasa|pedra|luz | gemea para=ID | santo [para=ID] | decalque ITEM | tropeco FEITIÇO | pele PESSOA FEITIÇO | mae ITEM "NOME" | nomeia ITEM [solta]`
  - `masmorra.py`: `abrir SALA marreta|dente | escutar SALA pedra | descansar N vela` · `viagem.py acampa N vela|musgo=QUEM|pedra|cova` · `ato.py dormir N pedra` · `caca.py banha` · `alquimia.py beber POÇÃO com=ALVO meia | centelha | beber centelha` · `oficio.py bolso ARMADURA guarda=COISA | sela ITEM | entrega ITEM` · `itens.py escuta ITEM|bancada` · `classe.py desafio NOME` · `caixa.py brecha XID LETRA` · `missoes.py brecha MID`

## 3. As linhas para o `GUIA_MUNDO.md`

- **A ÚNICA ENTRE A GENTE (REGRAS 33.12.3):** a MESA diz a ordem da única do jogador e, embaixo, o que ele deve, a palavra dada e o que tem pronto. O Mestre a oferece quando ela cabe (o fiado na loja, a costura no ferido, o casaco na falha), e não promete o que a ficha não diz.
- **A PALAVRA ESCRITA:** quando uma linha do caderno passa do dia, o SÓ O MESTRE pergunta se o outro cumpriu. Decidir pelo que a cena mostrou, e fechar: `fala.py caderno QUEM cumpriu|quebrou`. Depois de 7 dias, quebra sozinha.
- **A VERDADE ARRANCADA:** quando o SÓ O MESTRE diz que alguém deve uma verdade, a resposta dada na cena é verdadeira (ou "não sei"). Não se escapa com meia palavra: é o que o jogador pagou.
- **O curandeiro, o mercador e o ladrão de classe** já fazem a deles sozinhos: narrar o que a linha disser, com o nome só de quem o personagem conhece.

## 4. A linha para o `MUDANCAS.md`

## A etapa 310 (fora do jogo): as habilidades únicas, entre a gente
- **Por quê:** o jogador: "Habilidades únicas são muito importantes"; e antes: "só há o ataque básico". **O que entrou:** `unica_gente.py`, com 104 únicas da fala, do preço, da cura, da manha, do estudo e da magia (as ativas, as reações e as passivas), nove delas também na luta, os doze preparos que se levam a ela, os remates do trio fora da luta, a dívida que cobra sozinha, as verdades do Mestre e o uso simples da gente do mundo; `cura.py` (a porta curta da cura); e CU10 a CU15 no `provas_unicas.py`. A lista do que falta (`provas_unicas.falta`) dá zero nestes domínios depois da junção com a luta. **Consertos no caminho:** o herói que morria na armadilha quebrava o treino do atributo no mesmo evento (`atributos.py`).

## 5. O que se trocou nos dados (a ideia e o nome ficam; o número ou o texto mudou porque o motor não tinha o efeito, ou porque a medida pediu)

- **Partidas em dois** (o uso da luta e o de fora tinham os números juntos, e um não lia o do outro): o Mal em Mim, a Costura em Pé, Já Estava Atrás, a Palavra na Boca, o Emplastro Mascado, Bebe do Meu, Já Tive Isso, Quanto Te Pagam, o Desafio, a Mão da Peste.
- **Mudaram de domínio** (só existem na luta): a Linha de Tripa, Hoje Não e Vai e Conta são agora de "luta", e quem as faz é o `unica_gente.py`.
- **Trocaram de efeito:** a Faixa de Véspera (dava "resistência às cargas de sangue", que o motor não tem: agora os filetes que vêm depois correm 10 / 20 / 30% menos) · o Santo de Pau (contra o feitiço que não tira PV, segura-o inteiro com a chance dele) · o Nome que Fica (o "resiste a apagar" não acontecia: agora a peça nomeada recobra durabilidade) · o remate do tiro fora da luta (agora achar e notar melhor no resto do dia).
- **Mudaram de número ou de lugar pela medida:** de Porta em Porta na Recebida (servia só na "aldeia sem loja", que nenhum mundo tem: agora, aldeia e posto) · o Gole de Prova (8 / 12 / 15 → 12 / 15 / 18 pontos: a dose dada custava mais do que a venda rendia) · a Cova de Lobo (a CD 20 / 22 / 24 → 26 / 28 / 30: com os dados do atributo, caía 1 em 5; agora, 2 em 5 a 3 em 5) · Vendido no Mato (a caça prometida se paga pelo preço do dia, acima da casa: pagava menos que a loja) · a Marca-Mãe (o teto do grau 5 desceu a 4: o grau 5 não se grava em peça).
- **Acertaram o texto:** o Fiado, Olha a Freguesia, a Porta Abaixo, a Fala no Adro, Vai e Conta, a Ferida Repartida, Quem Dá Mais, e mais uma dúzia de limites escritos em número.

## 6. Para quem junta (ensaiado num clone, com `e310-uluta` em 3fc23dc e `e310-uoficio` em e242980: compila, a CU2 a CU5 e a CU10 a CU15 passam, e os textos mortos caem a dois, os dois do ofício: `pv_dias` no Forro de Carne e no Nome Penhorado)

- **Os dados** (`dados/unicas/*.json`): cada linha é uma habilidade; juntar campo a campo. **E o vocabulário do fim do arquivo também:** no `cruzadas.json`, o ofício troca `tres_por_uma_acima` por `cinco_por_uma_acima` (sem isso a CU2 falha), e este ramo muda a linha do remate do `tiro`. Os campos em que os dois lados escreveram e vale o DESTE ramo: a Palavra na Boca (`preco`), a Porta Abaixo, a Faixa de Véspera, o Santo de Pau, a Fala no Adro, de Porta em Porta (`faz`, e `onde` na Recebida). Os outros são da luta (Quem Tocar Nele, o Refrão) ou do ofício (a Correia na Cintura, o Trecho na Frente).
- **`luta.py`, `ato.py`, `magia.py`, `masmorra.py`, `corpo.py`:** são ganchos lado a lado: ficam os dois. No veneno (o golpe em `luta.py` e a dose na lâmina em `magia.py`), a linha da luta (`classe.aguenta`, `menos_mal`) com o `unica_oficio.morde` por dentro; no fogo, o `aguenta` primeiro e o `morde` depois; na Firmeza, o `resist_fam` antes e a `firmeza_fria` dentro do teto.
- **`provas_unicas.py`:** as três seções ficam, e o `BANCO` leva CU1 a CU5, CU7 a CU9, CU10 a CU15, LU1 a LU3 e, por último, a CL-TEXTO.
- **`caca.py`, `viagem.py`** (o acaso do encontro): um por dentro do outro, `unica_gente.acaso(E, pid, unica_oficio.acaso(...))`; em `caca.py`, o rastro soma os dois (`unica_oficio.rastro(...) + unica_gente.rastro(...)`).
- **`viagem.py`** virou `main()` no ramo do ofício: a linha `if __import__('unica_gente').comando('viagem'): sys.exit()` vai no `__main__`, antes do `main()`.
- **`oficio.py`** (o fecho da forja): `unica_oficio.dados(...)` com `__import__('unica_gente').ouvidos(o, c['partes'])` no lugar de `c['partes']`; e na abertura, a linha do `unica_gente.ouvido` depois do `ef` do ofício. **`teste.py`:** o dado posto (`fixo`) antes do que já caiu (`caiu`). **`encanto.py`:** a Pedra que Lembra depois do teste do ofício; o registro da obra leva `un` e `decalque`; o `mais` soma o decalque antes do `rola_teste`.
- **As nove que se usam na luta:** o `unica_luta` só põe o executor de dados onde ninguém pôs a mão: as daqui valem, seja qual for a ordem do import.
