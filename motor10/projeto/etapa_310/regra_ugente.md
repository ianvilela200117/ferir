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
| o Fiado | aquela loja não atende mais, quem vendeu lembra (−3), e a notícia corre como a do ladrão; `mercado.py pagar` fecha a conta e abre a porta. Não se ganha prata com ele: paga-se 20 / 15 / 10% a mais sobre o preço à vista (o dos bens, com os 10% que a loja põe neles; o da peça, sem eles: a adaga de 10 de prata deve 12, não 14) |
| o Nome no Caderno (e a Letra Miúda) | o Mestre diz se o outro cumpriu ou quebrou (`fala.py caderno QUEM cumpriu|quebrou`); 7 dias depois do prazo, sem resposta, o caderno conta como quebrada: os que souberam lembram |
| Assinado em Sangue | no dia, o outro paga; ou não paga, e acorda com a praga |
| Vendido no Mato, a Encomenda do Rei | passou o dia, quem encomendou lembra, e a encomenda se perde |
| o Papel que Vale Prata | vence, e é papel |
| Um pelo Outro | dias depois, o dono dá pela falta; sem saber de quem |

**A MESA diz tudo o que se deve e até quando** ("O que deve", "A palavra dada e o que lhe devem", "No caderno"), e o que está pronto para usar ("Tem pronto": a runa na pele, a armadilha no bolso, a chave de um dente, a cara de hoje).

**As verdades.** A única que arranca uma verdade (a Jura que Prende, os Mortos Falam, Vai e Conta, o Pecado Contado, Pelo Telhado) não inventa a resposta. O motor escreve em SÓ O MESTRE quem tem direito a quantas perguntas, a quem, e que **a resposta é verdadeira** (ou "não sei", se quem responde não sabe). O jogador pergunta; o Mestre responde. O oculto nunca vai à mesa por conta do motor.

**O preço das coisas.** Na loja vale o maior dos motivos da venda, não a soma, e nenhum passa do teto dela (80% pelos bens, 60% pelas peças); as peças seguem no preço que o jogador decidiu. O leilão, a medida do freguês, a caça prometida e o porta a porta vendem à gente, e rendem até onde a bolsa dela vai; na medida do freguês e no contrato de sangue, até um terço dela (`unica_gente.BOLSA_FREGUES`). **A Medida do Freguês vende a quem vai USAR a peça:** o freguês tem mão naquela arma, ou veste aquele material, ou usa escudo, e não tem coisa tão boa (em uso ou guardada); a peça entra em uso nele, no lugar da pior; e cada freguês leva uma peça de cada tipo por estação. **O contrato de sangue** paga a mais sobre o que a LOJA pagaria hoje (o preço do dia, unidade a unidade, com a fartura; onde não há loja, a parte dele no preço de tabela), e só pelo que uma casa de cinco usa numa estação (`unica_gente.sangue_cabe`: 455 de comida, 114 de lenha, 5 de pano, 1 poção). **A encomenda** (a do Vendido Ainda Quente, a do Sinete, a do Rei) paga pelo valor da peça PEDIDA, com o tamanho dela (a adaga, um terço da espada; a armadura diz o que cobre), pede peça nova (a que já passou por uma prateleira não serve, e a história da peça o diz) e, entregue à loja, ocupa o balcão como qualquer venda. **O Gole de Prova** não vale para a dose comprada naquela loja no mesmo dia, e o preço que ele segura fica dentro da folga da loja. **A FOLGA DA LOJA** (`tabelas_mercado.FOLGA`, 5 pontos): pelos bens, a loja nunca paga a alguém mais do que o menor preço que cobraria DELE (com a Astúcia, os nós e o regateio dele), menos a folga; comprar e vender de volta perde com qualquer ficha, na hora. A prata sempre sai da bolsa de alguém: nenhuma nasce.

**A cura.** Nenhuma única tira a ferida: ela adianta o repouso, ou faz a ferida pesar menos na luta. Somadas, com o tratamento de todo dia, a ferida grave ainda leva pelo menos metade dos dias dela.

**A fala.** As únicas entram na conta do pedido como parcela com nome. **Nenhuma compra o sim:** o que levaria a chance acima de 95% não entra (a conta diz "−N: a única não compra o sim").

**O que se leva à luta.** O giz, a runa na pele, a palavra na boca, a faixa, o caldo, o santo, a tala, o ponto, a pedra de tropeço, a armadilha no bolso, o pano e a cova se preparam fora e agem quando a luta abre. A mesa os conta na abertura ("Tino traz: o giz de brasa na espada; as juntas atadas"). O que se gastou, gastou-se.

**As da gente que também se usam na luta:** `fazer mal em ALIADO` (o Mal em Mim: puxa o pior mal do outro e fica com a parte dele) · `fazer costura em ALVO` (a ferida para de cobrar até o fim da luta) · `fazer atras em ALVO`, dito antes da primeira rodada e com um dos seus na frente (Já Estava Atrás: a primeira rodada sem ser achado e sem agir; quando a segunda abre, bate pelas costas antes de todos) · `fazer sangue em ALIADO` ou `si` (Bebe do Meu) · `fazer tripa em ALIADO` (a Linha de Tripa, junto com o golpe que feriu ou no turno seguinte) · `fazer vai em ALVO` (Vai e Conta) · `fazer bolsa em ALVO` (Quanto Te Pagam) · `fazer passa em ALVO` (Já Tive Isso) · e Hoje Não, que dispara sozinha quando um dos seus cai.

**As passivas** entram no ponto da conta, valem sempre e para todos (a gente do mundo também), e a conta as diz pelo nome: "(com a Mão no Bolso +3)", "(o Chá de Cama +0,5)", "(a Boca de Praça +7 pontos, até o teto da casa)", "(a Mão de Casa: −1 de Mana)".

**O remate do trio, fora da luta** (a cruzada de três mães): com a única feita, a terceira mão dá o seu: parte da matéria volta (o fio), uma peça do grupo recobra durabilidade (a forja), meio dia de repouso (a cura), uma dose a cada tantas (a alquimia), o preço (o comércio), a Mana (o arcano), o sangue que paga o que faltava (o pacto), e os outros que a ficha diz.

**A gente do mundo usa as suas, sem ordem:** o curandeiro com única adianta 0,5 / 1 / 1,5 dia de repouso a mais (além da passiva de cura, se a tem) e deixa a febre pegar 10 / 15 / 20% menos; o mercador puxa 1 / 1,5 / 2 pontos nos bens, e só contra o personagem; o ladrão escapa da guarda 25 / 50 / 75% das vezes em que seria pego; o mercador que lucra leva 1 / 2 / 3 de prata a mais **do lugar**. Quem o personagem conhece, a mesa diz pelo nome da única; quem não conhece, só o que se vê; a Secreta, nunca.

**Medido** (`python3 provas_unicas.py 300 so=CU10,CU11,CU12,CU13,CU14,CU15`):

- **CU10, as ordens:** 77 de 77 funcionam pela ordem delas nos três degraus, com o preço cobrado uma vez só; 77 recusas limpas a quem não as tem.
- **CU11, a prata de uma estação (91 dias), a mais do que vender o mesmo à loja** (Recebida / Firmada / Plena; o teto é a paga de quem trabalha esse tempo: 546 / 1.092 / 1.820): Quem Dá Mais 222 / 303 / 600 · o Papel vira Prata 396 / 422 / 448 · a Medida do Freguês 441 / 489 / 426 · de Porta em Porta 147 / 404 / 404 · a Encomenda do Rei 138 / 156 / 348 · o Sinete de Mestre 45 / 66 / 130 · Assinado em Sangue 65 / 36 / 88 · Vendido Quente 42 / 59 / 80 · Ler o Bolso 35 / 53 / 74 · Dois Pesos 67 / 67 / 67 · a Boca de Praça 21 / 35 / 49 · Ainda com Orvalho 3 / 34 / 42 · Vendido no Mato 19 / 30 / 39 · o Gole de Prova 2 / 12 / 18 · a Moeda de Esmola −65 (é da fala: a prata é o preço dela). Nenhuma é mina. O teto se julga sempre; o prejuízo, só na estação inteira (N = 300): em 28 dias o Assinado em Sangue já saiu a −16, porque um freguês em quatro não pagou, e esse é o risco escrito nele.
- **CU12, a dívida cobra:** 8 de 8 (o fiado, o caderno, o contrato em sangue, a encomenda, a caça prometida, o papel, o favor).
- **CU13, a cura:** a ferida grave, tratada todo dia, leva 4 dias; com a única usada sempre que pode, 4 na maioria, 3 com o Emplastro (Plena) e a Cadeira da Cama, 2 com a Mão Firme do parceiro, a Costura em Pé (da Firmada) e a Ferida Repartida. Nenhuma sara no mesmo dia. **A fala:** o pedido médio / grande a quem tem Vontade 50 passa 50% / 28% sem única; a melhor (a Letra Miúda, na Plena), 75% / 50%; nenhuma passa de 95%.
- **CU14, o que se leva à luta, e as nove da gente na luta:** 56 de 56 casos.
- **CU15, a gente do mundo:** 22 de 22 casos.
- **Na luta, com o robô da `e310-uluta` (o ensaio da junção; três contra três, 1.600 lutas por casa):** Vai e Conta +4,1 na entrada e +7,1 na Plena, em pontos de vitória (a faixa da Rara: 5 a 10, com 1,5 de folga). A Linha de Tripa (−0,8 / +2,9) e Hoje Não (+0,6 / −1,3) **não movem a vitória: movem a vida dos seus.** Nas lutas em que saíram, os mortos do lado dele caem de 154 a 138 e de 225 a 174 com a Linha de Tripa (entrada, Plena), e de 192 a 160 e a 154 com Hoje Não.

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
- **Mudaram de domínio** (só existem na luta): a Linha de Tripa, Hoje Não e Vai e Conta são agora de "luta", e quem as faz é o `unica_gente.py`. Pela medida, a Linha de Tripa deixou de gastar a ação (vai junto com o golpe), chega a 2 / 2 / 3 casas e cura até 12 / 16 / 20% do PV; e a coragem que Vai e Conta pede do homem foi de 19 / 21 / 23 a 25 / 28 / 31.
- **Trocaram de efeito:** a Faixa de Véspera (dava "resistência às cargas de sangue", que o motor não tem: agora os filetes que vêm depois correm 10 / 20 / 30% menos) · o Santo de Pau (contra o feitiço que não tira PV, segura-o inteiro com a chance dele) · o Nome que Fica (o "resiste a apagar" não acontecia: agora a peça nomeada recobra durabilidade) · o remate do tiro fora da luta (agora achar e notar melhor no resto do dia).
- **Mudaram de número ou de lugar pela medida:** de Porta em Porta na Recebida (servia só na "aldeia sem loja", que nenhum mundo tem: agora, aldeia e posto) · o Gole de Prova (8 / 12 / 15 → 12 / 15 / 18 pontos: a dose dada custava mais do que a venda rendia) · a Cova de Lobo (a CD 20 / 22 / 24 → 26 / 28 / 30: com os dados do atributo, caía 1 em 5; agora, 2 em 5 a 3 em 5) · Vendido no Mato (a caça prometida se paga pelo preço do dia, acima da casa: pagava menos que a loja) · a Marca-Mãe (o teto do grau 5 desceu a 4: o grau 5 não se grava em peça).
- **Acertaram o texto:** o Fiado, Olha a Freguesia, a Porta Abaixo, a Fala no Adro, Vai e Conta, a Ferida Repartida, Quem Dá Mais, e mais uma dúzia de limites escritos em número.
- **O conserto da prata** (a revisão da etapa achou prata que nascia; cada uma tem o robô que TENTA o laço, no `provas_unicas.py so=CU11` e no `provas_mercado.py`): o Gole de Prova (comprar a prateleira de poção e vendê-la de volta com a prova dava 139 de prata por dia: a prova não vale mais para a dose comprada ali no dia, e o preço seguro não passa do que a loja cobraria dele, menos a folga) · a Medida do Freguês (vendia a quem não ia usar, e ao mesmo morador todo dia: 63 de prata por dia; agora a peça entra em uso no freguês, que tem de ter mão nela ou vestir aquele material, compra uma de cada tipo por estação e paga até um terço da bolsa) · a encomenda (pagava a espada por qualquer peça, e aceitava a mesma peça comprada de volta da prateleira: agora o valor da peça pedida, peça nova, e o balcão ocupado) · Assinado em Sangue (os 18% a mais eram sobre o preço de tabela, 54% acima da loja em dia de fartura, e um morador assinava 1.500 de comida contra o salário que ainda ia ganhar: agora sobre o que a loja pagaria hoje, o que uma casa usa, e até um terço da bolsa) · o Fiado (a peça levava os 10% dos bens antes do juro) · a folga da loja (a ficha de fim de jogo vendia a 98% e comprava a 93% do preço do dia: a ida e a volta dava +456 de prata em três voltas) · e as ordens dadas sem a peça (`oficio.py entrega`, `oficio.py sela`, `mercado.py quente`, `mercado.py medida`) dizem o uso em vez de procurar o item "None".

## 6. Para quem junta (ensaiado num clone, com `e310-uluta` em 3fc23dc e `e310-uoficio` em e242980: compila, a CU2 a CU5 e a CU10 a CU15 passam, e os textos mortos caem a dois, os dois do ofício: `pv_dias` no Forro de Carne e no Nome Penhorado)

- **Os dados** (`dados/unicas/*.json`): cada linha é uma habilidade; juntar campo a campo. **E o vocabulário do fim do arquivo também:** no `cruzadas.json`, o ofício troca `tres_por_uma_acima` por `cinco_por_uma_acima` (sem isso a CU2 falha), e este ramo muda a linha do remate do `tiro`. Os campos em que os dois lados escreveram e vale o DESTE ramo: a Palavra na Boca (`preco`), a Porta Abaixo, a Faixa de Véspera, o Santo de Pau, a Fala no Adro, de Porta em Porta (`faz`, e `onde` na Recebida). Os outros são da luta (Quem Tocar Nele, o Refrão) ou do ofício (a Correia na Cintura, o Trecho na Frente).
- **`luta.py`, `ato.py`, `magia.py`, `masmorra.py`, `corpo.py`:** são ganchos lado a lado: ficam os dois. No veneno (o golpe em `luta.py` e a dose na lâmina em `magia.py`), a linha da luta (`classe.aguenta`, `menos_mal`) com o `unica_oficio.morde` por dentro; no fogo, o `aguenta` primeiro e o `morde` depois; na Firmeza, o `resist_fam` antes e a `firmeza_fria` dentro do teto.
- **`provas_unicas.py`:** as três seções ficam, e o `BANCO` leva CU1 a CU5, CU7 a CU9, CU10 a CU15, LU1 a LU3 e, por último, a CL-TEXTO.
- **`caca.py`, `viagem.py`** (o acaso do encontro): um por dentro do outro, `unica_gente.acaso(E, pid, unica_oficio.acaso(...))`; em `caca.py`, o rastro soma os dois (`unica_oficio.rastro(...) + unica_gente.rastro(...)`).
- **`viagem.py`** virou `main()` no ramo do ofício: a linha `if __import__('unica_gente').comando('viagem'): sys.exit()` vai no `__main__`, antes do `main()`.
- **`oficio.py`** (o fecho da forja): `unica_oficio.dados(...)` com `__import__('unica_gente').ouvidos(o, c['partes'])` no lugar de `c['partes']`; e na abertura, a linha do `unica_gente.ouvido` depois do `ef` do ofício. **`teste.py`:** o dado posto (`fixo`) antes do que já caiu (`caiu`). **`encanto.py`:** a Pedra que Lembra depois do teste do ofício; o registro da obra leva `un` e `decalque`; o `mais` soma o decalque antes do `rola_teste`.
- **O robô e as três da gente que são da luta** (sem isto a LU1 as dá por mortas, e o robô nunca as usa). Ensaiado: a LU1 as acha nos três degraus, e a LU3 passa. Em `unica_luta.py`, antes de "O REGISTRO":

```python
FEITIO.update(linha_tripa=('soali', 'casas', 'arma', ()), vai_conta=('ini', '8', 'arma', ('gente',)), hoje_nao=('-', '0', 'reage', ()))
PEDE['linha_tripa'] = lambda S, f, n, als, casa, como: 'a lâmina está seca (só no turno em que feriu, ou no seguinte)' if (f.get('uni_fresco') or [-9])[0] < f['turnos_n'] - 1 else None
JUIZO['linha_tripa'] = lambda S, f, n, es, al, ali, p: next((([g], None, None) for g in sorted((g for g in S['L'] if g['lado'] == f['lado'] and g is not f and L.dist(f, g) <= n['casas']), key=lambda g: g['pv'] / g['pvmax']) if g['estado'] == 'caido' and n['levanta'] and max(g['morte']) < 3 or g['estado'] == 'pe' and (g['pv'] < g['pvmax'] * 0.7 or g['sangra'])), None)
JUIZO['vai_conta'] = lambda S, f, n, es, al, ali, p: next((([e], None, None) for e in sorted(es, key=lambda e: -e['pv']) if _gente(e) and e.get('moral') != 'firme' and e['pv'] <= e['pvmax'] * n['pv_abaixo'] and e['pv'] > e['pvmax'] * 0.15 and not e['preso'] and S['lugar'].get('sem_saida') != e['lado']), None)
```

  Em `provas_unicas_luta.py`, na `CENA`: `'linha_tripa': TRES, 'hoje_nao': TRES, 'vai_conta': TRES`. E na LU2 (as faixas) a Linha de Tripa e Hoje Não saem da conta da vitória: a medida delas é a dos mortos, acima. As outras seis da gente que têm uso pequeno na luta (o Mal em Mim, a Costura em Pé, Já Estava Atrás, Quanto Te Pagam, Já Tive Isso, Bebe do Meu) o robô ainda não escolhe: saem pela ordem do jogador.
- **As nove que se usam na luta:** o `unica_luta` só põe o executor de dados onde ninguém pôs a mão: as daqui valem, seja qual for a ordem do import.
