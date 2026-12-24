# A BANCADA INTEIRA (a etapa do Dia 310, a frente BANCADA)

> O pedido do jogador: habilidade e consequência de verdade para quem vive do ofício, e nada que prometa o que não faz.
> Os números: `tabelas_bancada.py`, `tabelas_encomendas.py`, `tabelas_cozinha.py`. O motor: `bancada.py`, `encomendas.py`, `cozinha.py`, e os ganchos marcados `(a bancada inteira)` nos outros módulos.
> O banco: `provas_bancada.py` (BA1 a BA14).
> As três partes: o capítulo do `REGRAS.md` (A), o texto do `GUIA_MUNDO.md` (B), as linhas do `MUDANCAS.md` (C).

---

## A. O capítulo novo do `REGRAS.md` (com o número que couber; aqui, N)

**N. A bancada inteira.** O que os quatro ofícios (a forja, o couro, a alquimia, o encanto) e a panela ganham em cima do que já havia. Quem não usa nada disto não sente nada: a mesma luta, com a mesma semente, sai igual golpe por golpe.

N.1 **A botica nova.** Dez receitas a mais, do Comum ao Raro. A leva é a de sempre (12.2): 1, 3 e 9 blocos pesados, 2 doses (ou 2 frascos), a matéria na categoria da leva, a queda por pouco para a categoria de baixo. A dose Comum vale 6 de prata, vezes 6 por categoria. Do Épico para cima só a de beber existe, como elixir.

| Receita | Leva | O que faz (Comum · Incomum · Rara) |
| --- | --- | --- |
| poção de fôlego | 3 de erva, 2 de osso | devolve 6 · 9 · 12 de fôlego. Só na luta |
| poção de cinza | 4 de madeira, 1 de carvão | o fogo fere 25% · 35% · 50% menos |
| poção de sapo | 2 de peçonha, 2 de erva | o veneno pesa 25% · 35% · 50% menos |
| poção de coruja | 4 de osso, 2 de erva | o escuro não pesa na luta |
| óleo de brasa | 3 de madeira, 2 de osso, 1 de carvão | na arma: os primeiros 3 · 4 · 5 golpes que ferem pegam fogo (15% do golpe por rodada, 3 rodadas) |
| óleo de fera | 2 de couro, 4 de osso | na arma: os primeiros 3 · 4 · 5 golpes em bicho ferem 20% · 25% · 30% a mais |
| frasco de fogo | 4 de madeira, 1 de carvão | 1d6 em todos da casa, e queima |
| frasco de ácido | 3 de peçonha, 2 de osso | 1d4 em todos da casa, gasta 1 · 2 · 3 da armadura do tronco, e deixa exposto (+50% no dano que leva) até o fim da rodada |
| frasco de visgo | 2 de madeira, 4 de osso | prende todos da casa por 2 turnos (1, o grande e o chefe dos bichos) |
| frasco de fumo | 2 de erva, 2 de madeira | cega todos da casa por 1 · 2 · 2 turnos: erram mais, não acertam em cheio, e não dão golpe livre em quem sai |

- **A cinza, o sapo e a coruja** valem até o fim da luta. Bebidas antes dela (`alquimia.py beber cinza`), valem 2 blocos; a mais fraca por cima da mais forte se recusa. As quatro gastam a dose do dia, como as outras poções (12.4).
- **A cinza vale contra todo fogo:** o feitiço, o sopro do dragão, o corpo que arde e a queimadura dele, o frasco, o óleo de brasa, a arma acesa. O bafo da serpe e o do verme do brejo não são fogo nem veneno: nenhuma das duas os segura. **O sapo, contra todo veneno:** a presa, a lâmina, o espinho, o enxame. A mesa da luta só as oferece depois que o fogo ou o veneno do outro lado se mostrou: o feitiço que o mago inimigo sabe e ainda não lançou é SÓ O MESTRE.
- **O óleo** passa-se antes da luta: `alquimia.py oleo brasa|fera [na ARMA] [CATEGORIA]`. A arma leva UM banho só: o óleo tira o veneno, e o veneno tira o óleo. Seca em um dia, ou com os golpes que rende, ou no fim da luta em que se usou. Na arma de categoria acima da dose, rende um terço por degrau. O óleo não é crime; o veneno de lâmina segue sendo (12.5).
- **O frasco** é a ordem `atirar fogo em NOME` ou `atirar fogo casa N`: 1 ação, um por turno, a até 4 casas. **Pega todos da casa, amigo ou inimigo, até 4** (com mais gente ali, o alvo dito e mais três, à sorte). O dado: 2d20 + a melhor mão de quem atira (a de arma ou a de alquimia) + metade do bônus de Agilidade + o bônus da categoria do frasco, contra a Defesa sem escudo e sem arma. O fumo não erra. Ninguém atira aos próprios pés, nem numa casa longe de toda a gente (a ordem é recusada antes do dado). Quem o jogador não comanda também atira o que leva, e o frasco gasto sai da carga dele.

N.2 **A pedra de feitiço** (`encanto.py pedra FEITIÇO CATEGORIA [conta] [com=QUEM_SABE] [blocos=N]`). O feitiço solto numa pedra, que qualquer um usa uma vez: na luta, `usar pedra de seta em NOME`. Ela solta o feitiço e se parte.

| Feitiço | A menor categoria | Quantas saem | Preço de cada (na menor) |
| --- | --- | --- | --- |
| seta, escudo, prender, medo, bênção | Comum | 2 | 6 |
| lança-de-fogo, bola-de-fogo, guarda | Incomum | 1 | 72 |
| raio | Rara | 1 | 432 |

- Pede mesa de runas, o feitiço sabido (ou `com=` quem o sabe, ali ao lado), 4 de osso e 2 de erva da categoria, e os blocos da obra (1, 3, 9). O teste é o da gravação (12.7). Por pouco, sai uma categoria abaixo; se o feitiço não cabe nela, racha e se perde. Vai do Comum ao Raro. A cura não se guarda em pedra.
- **Na luta, só duas estão à mão** (as melhores, uma de cada antes de repetir); as outras ficam no fundo da bolsa. A mão da pedra é a dela: conta como grau 1, 2 ou 3 de quem gravou, pela categoria.

N.3 **O fogo brando ou alto** (`fogo=brando`, `fogo=alto`, ao abrir a leva ou a pedra). Brando: metade a mais dos blocos, +4 no teste. Alto: um terço a menos, −4. Nunca muda quantas doses saem. Com 1 bloco só, o alto não existe. A conta mostra os dois antes de abrir. Dito numa obra que não o tem (a forja, o foco, a gravação), a ordem se recusa.

N.4 **O elixir de sangue** (só do Épico para cima: 4 de osso, 2 de erva e um núcleo; rende UM). É treino engolido: 480, 1.440 ou 4.320 (Épico, Único, Lendário) num atributo à escolha: `alquimia.py beber ID atributo=Força`. **Um de cada categoria na vida**, e nunca acima de 100, que é o teto do treino. O corpo rola o Vigor contra 24, 30 ou 36: se recusa, entra a metade, e vêm 8 de cansaço e a perda de 30% do PV. Sem dizer o atributo, a ordem mostra a chance e não gasta nada. Quem já teve as doses do dia (12.4) é recusado, e o elixir fica para amanhã. A leva Épica que falha por pouco coalha: não há elixir de sangue Raro.

N.5 **A peça que cresce com o dono (o laço).** A arma, o escudo, a armadura ou o foco usado em luta de verdade ganha pontos pela dureza dela: 0, 1, 2, 3, 4 (a dureza 1, menos de 10% de perder, não dá nada). A arma e o foco contam se foram usados; o que se veste, se esteve na luta; a peça que quebrou nela não ganha. Quem fugiu, se rendeu ou morreu não ganha. **Cada pessoa tem laço com duas peças**, as primeiras que lutam com ela (a arma, o foco, a armadura, o escudo, nesta ordem). `bancada.py larga ITEM` abre a vaga, e os pontos se perdem: a vaga é da próxima que lutar com ela e que ela ainda não largou (a largada só volta se não houver outra). A MESA avisa quando uma peça fora de uso segura a vaga. O laço é da pessoa com a peça: outro dono recomeça do zero.

| Grau | Pontos | E ainda | O que muda |
| --- | --- | --- | --- |
| 1, conhece a mão | 5 | | assenta em quem a usa como se fosse sob medida: pede 10 a menos do atributo, e a arma acerta 1 a mais, o escudo guarda 1 a mais, a armadura protege um décimo a mais, o foco lança com 1 a mais. E a peça aceita um nome (`oficio.py batiza ITEM "Nome"`) |
| 2, tem vontade própria | 15 | uma vitória de dureza 3 com ela | um efeito por escolher, uma casa acima do teto dela (`oficio.py efeito ITEM`) |
| 3, cresce com o dono | 40 | uma vitória de dureza 4 com ela | aceita o REFORÇO |

- **O reforço** (`oficio.py forjar PEÇA CATEGORIA reforca=ITEM`; o foco, também `encanto.py fazer foco FORMA CATEGORIA reforca=ITEM`): a matéria, os blocos e o dado são os da obra nova da mesma peça. Sai acima dela: a peça sobe, volta para onde estava em uso e guarda o nome, a história, os efeitos, os encantos, o sob medida e o efeito que faltava escolher. Sai igual ou abaixo: a velha fica como estava, e a matéria se gasta. **A categoria nunca sobe de graça.** A família, o material e o que ela cobre têm de ser os mesmos (o capuz não vira cota).
- A peça reforçada volta ao grau 2, com 15 pontos: para subir outra vez, é preciso lutar outra vez. A que chega a Épica ocupa lugar na sintonia (2.9), como toda outra.
- **O assento é da pessoa, e não da peça:** na mão de outro, e na loja, ela serve e vale o mesmo que antes (a que a oficina cortou, 2.8, é que rende e vale uma categoria a menos). Sobre a que já foi cortada para ele, soma um grau, até o quarto. Quem larga o laço perde o assento; o nome e o efeito ficam na peça, e o laço refeito com ela não dá o efeito outra vez.

N.6 **A receita própria** (`oficio.py batiza ITEM|BEM "Nome"`). A obra que saiu da mão dele e ganha nome vira receita: as próximas iguais (a mesma família, o mesmo material, a mesma forma de foco, o amuleto, a mesma poção, a mesma pedra) saem melhores. Com 1, 3 e 8 obras feitas: +1, +2 e +3 de prumo na forja e no couro (só mexe nos efeitos, 7.14), ou no teste da leva, da pedra, do foco e do amuleto. A conta e o dado levam a mesma parcela ("a sua receita").
- As vagas, pela maior mão de ofício: Iniciante 1, Treinado 2, Mestre 3, Lendário 4. `batiza esquece "Nome"` abre a vaga, e a conta das obras se perde.
- **Na 5ª obra a receita corre o mundo:** a notícia sai com o nome dela, e pode chegar encomenda por ela (N.7, "A peça com o seu nome"), mesmo sem fama. Do foco, do veneno de lâmina e do elixir de sangue a fama corre, mas ninguém os encomenda. As quatro primeiras receitas que correm dão +2 de fama cada; as outras, só a notícia. Uma vez na vida por obra: esquecer e batizar de novo não paga outra vez.

N.7 **A encomenda com história.** Alguém com nome pede a mão do personagem por um motivo que o mundo já guarda. Chega pela caixa a quem tem mão de Iniciante num dos quatro ofícios: a primeira, 3 a 7 dias depois do nascimento (ou da entrada), ou assim que a mão chega a Iniciante; as outras, 9 a 18 dias depois do desfecho da anterior (dá uma a cada 3 ou 4 semanas). Uma aberta por vez. A quem está na estrada, no ermo ou na descida o pedido não chega: espera a volta. Quem pede mora onde ele está, ou a até três estradas (vale o motivo mais perto), e a entrega é na mão de quem pediu, onde a pessoa mora. Quem guarda mágoa dele não pede; e o doente, o filho ou o aprendiz por quem se pede vivem no mesmo lugar que quem pede.
- **A resposta** (5 dias; calar é não): aceita pela prata · faz de graça, e a pessoa fica devendo · diz não. Quem não pode pagar nem a metade só pede de graça. A criança também pede, pelo doente de casa, dos 7 anos para cima (na conta dos humanos): sempre de graça, e o pedido diz que é uma criança.
- **O que se pede** cabe na mão de quem ouve: o ofício de maior maestria; a arma na família de quem vai usar; a pedra de um feitiço que ele sabe (ou um amuleto). A categoria é a maior em que a mão dele, descansada, acerta pelo menos metade das vezes (até a metade da maestria, e no máximo Rara), se a bolsa de quem pede a paga. Já no pedido, a MESA escreve a ordem que faz a obra, com a chance de hoje e a matéria que falta.
- **A paga** sai da bolsa de quem pede, e nunca passa de 60% dela: 70% do valor pela peça (a loja paga de 40% a 60%), 90% pela poção, pelo frasco e pela pedra (a loja, de 60% a 80%). Se a bolsa encolheu até a entrega, paga o que tem, e a frase diz.
- **A entrega** (`oficio.py entrega [ITEM|BEM]`; sem dizer qual, vai a que ele tem e serve): obra nova, da mão dele, da categoria pedida ou melhor. O prazo: 14 dias depois do último dia da resposta (o remédio, 5). Dá +1 de fama, e a pessoa lembra (+1 se pagou, +3 se foi de graça). Aceitar e não entregar: −2 na memória dela, e a história acontece sem a obra.
- **O desfecho** cai dias depois, com o dado do mundo, e corre como notícia: chega à MESA um dia depois por estrada de distância. Cada categoria acima da pedida soma 15 pontos à chance (menos na vingança, em que quem decide é a conta da luta). O desfecho bom dá +1 de fama a quem fez a obra; na do luto e na do nome, +2; na da chave, nada.

| A história | Quem pede, e por quê | Bom com a obra | Sem ela | O que fica no mundo |
| --- | --- | --- | --- | --- |
| A lâmina da conta velha | quem guarda uma ofensa funda de alguém vivo | a conta da luta dos dois, com a arma na mão (a obra que não é arma soma 10 pontos) | a mesma, sem a obra | um dos dois morre. Quem vence com a obra lembra (+3); a casa do morto sabe de quem é a peça (−3). Se perde, a peça anda na mão do outro, que também lembra (−3) |
| A guarda sem escudo | a capitania de um lugar com ameaça de pé | 55% | 25% | a ameaça recua um passo |
| O filho que vai | quem tem filho ou aprendiz de 14 a 30 anos, na conta dos humanos (o elfo de 80 conta 16) | 90% | 70% | bom: com a obra, os dois lhe devem a vida (+4). Mau: quem foi morre na estrada |
| A febre de casa (só a alquimia) | quem tem um dos seus de cama | 95% | 55% | bom: com o remédio, os dois lhe devem a vida (+4). Mau: o doente morre |
| O nome do morto | quem perdeu alguém | 65% | | bom: a peça à vista de quem entra, e a memória (+3). Mau: ela volta com metade da durabilidade |
| A chave perdida (a forja e a alquimia) | um ladino, que mente | 70% | | a casa de alguém é aberta: 25% da bolsa, até 150. Em 35% das vezes a guarda acha a peça e conhece a mão: −2 de fama, e a memória da capitania e da vítima |
| A peça com o seu nome | um aventureiro; pede 10 de fama, ou uma receita que já corre o mundo | 60% | | bom: a fama corre, e a memória (+2). Mau: a peça vai a uma mesa de dados |

- Quem disse não e viu a pessoa morrer fica com a memória da recusa (−3); quem aceitou e faltou, com a da obra que não chegou.
- **A mentira da chave:** quem tem 60 de Empatia ou de Percepção a lê no pedido, antes de aceitar. Os outros, não; o SÓ O MESTRE sabe sempre.
- Se quem pediu morre antes da entrega, a encomenda acaba, e a obra fica com ele. O desfecho espera quem está na estrada com o personagem: ninguém morre em casa andando ao lado dele.
- Se o personagem morre, o pedido sai da caixa (o herdeiro não responde por ele), o que ele aceitou e não entregou não chega, e a obra entregue segue o caminho dela: a notícia corre do mesmo jeito.

N.8 **O prato do dia** (`ato.py comer PRATO`; um por pessoa e por dia, com a matéria da bolsa; no ermo, +1 de lenha). É uma refeição (fome −3) que ainda ajuda até o fim da alvorada seguinte. Não se guarda e não se vende.

| Prato | Leva | O que faz |
| --- | --- | --- |
| caldo | 1 de comida, 1 de osso | −2 de cansaço, na hora |
| chá (não mata a fome) | 2 de erva | −2 de sono, na hora |
| assado | 2 de comida, 1 de lenha, 1 de sal | +2 de fôlego em toda luta do dia |
| ensopado | 1 de comida, 1 de erva | a noite de sono cura uma vez e meia |
| pão | 2 de comida, 1 de sal | a fome não sobe por 12 blocos |
| bucho | 1 de comida, 1 de peçonha | o veneno fere 25% menos na luta |
| azul | 1 de comida, 1 de erva, 1 de osso | +10% da Mana, na hora |
| mesa | 5 de comida, 1 de sal, 2 de lenha | chama até 5 pessoas do lugar: cada uma lembra (+1), uma vez a cada 10 dias |

- O prato que hoje não faria nada (o caldo sem cansaço, o azul com a Mana cheia) é recusado antes de gastar, e não aparece na MESA. A palavra que não é prato também: `ato.py comer`, sem mais nada, segue sendo a refeição do lugar.

N.9 **A MESA.** "O que é seu" traz, uma linha de cada e só quando há: as peças que crescem, com o que falta a cada uma; as receitas próprias (no ermo, não); e **a bancada de agora**: o que a matéria que ele leva já dá na bancada daquele lugar, na maior categoria em que a mão acerta pelo menos metade das vezes, com a chance (a mesma do dado) e a ordem pronta. As que não couberam, uma por linha: `python3 bancada.py agora` (toda leva, toda pedra que ele sabe gravar, o amuleto, o foco, a arma da mão dele, o escudo, o elmo e o gibão; as outras peças seguem no `oficio.py pede`). O `oficio.py pede` fecha com **a prata**: quanto custa comprar ali o que falta e quanto a loja paga pela peça hoje; o `mercado.py preco ITEM` diz o mesmo de uma peça já feita. A encomenda aberta, o que se espera dela e o que ela fez vêm em "Encomendas".

N.10 **A loja.** As boticas vendem as novas até a categoria que fazem para o povo (a de vila a Comum, a de cidade a Incomum, o laboratório a Rara; no mundo novo do `gera.py`, a prateleira nasce também com uma de cada da categoria de cima, como a das poções velhas); a pedra se compra na vila e na cidade até a Incomum, na capital até a Rara, no posto a Comum, e na aldeia nenhuma. O povo gasta um pouco de cada, e a prateleira volta a encher. A venda segue a regra dos bens (8.2). Na MESA do mercado, todas elas vêm numa linha só, por categoria: quantas há, o preço de uma e o que a loja paga; das que a bolsa de hoje não paga, só quantas são, e de quanto a quanto.

N.11 **Não é mina** (o banco `BA14`, e 30 dias jogados por um robô que só vive de obra nova e de encomenda, em três mundos).
- A encomenda, com a mão no topo, paga além da matéria, por dia: a forja 0,8 (até 1,8 no melhor lugar), o couro 1,0 (até 1,7), a alquimia 0,2 (até 0,5), o encanto 0,4 (até 0,7). O jornal do aprendiz paga 6 por dia.
- O robô, do quinto dia em diante, por dia (encomenda mais venda, menos a matéria; 36 partidas, a média e os extremos): a forja 0,6 (de −1,2 a 3,0), o couro 1,1 (de 0,0 a 2,7), a alquimia −0,1 (de −1,6 a 0,5), o encanto 0,4 (de −1,0 a 1,3). Com a receita própria já no topo, o mesmo: 0,7, −0,2 e −1,1 na forja, na alquimia e no encanto. Nos cinco primeiros dias, a mão de Iniciante faz até 2,4, a de Treinado até 18,4 e a de Mestre até 31,6, na forja: é o balcão novo de sempre (8.8). A meta da casa é 12 e 4 por dia para o Iniciante, 27 para o Treinado e 36 para o Mestre.
- **A poção e a pedra encomendadas** só se pagam, na média, a quem acerta três em quatro: com a mão mais curta, elas rendem fama, amigo e história, e não prata. A chance e a matéria vão no pedido, antes da resposta.
- Comprada na loja e vendida à loja, nenhuma leva nova paga a matéria: 8 de base entram, 12 saem, e a loja paga de 60% a 80%.

N.12 **Na luta** (pontos de vitória a mais num duelo de iguais, nível 5 com a Comum e nível 50 com a Rara; 1.500 lutas cada; a do ácido é da conferência, já com o conserto dele, e as outras são de quem propôs): pedra de seta +3,8 e +6,7 · de escudo +2,8 e +6,5 · de medo +3,9 e +7,5 · de lança-de-fogo +11,5 (a Rara) · de raio +8,2 (a Rara) · frasco de fogo +4,2 e +5,9 · de ácido +2,0 e +6,7 · óleo de brasa +7,1 e +7,5 · fôlego +5,8 e +4,5 · o assado +4,6 e +1,1. Tudo junto (cura, 2 frascos, 2 pedras, brasa e assado, contra quem não leva nada): +24,6 e +27,8. A régua: 5 é fraco, 10 normal, 20 forte, 40 apelão. O freio, se um dia pesar, é um número: `PEDRA_LUTA`, de 2 para 1.

N.13 **A entrada** (SÓ O MESTRE, uma vez): vem dentro do `python3 etapa310.py entrada`, ou sozinha com `python3 bancada.py entrada`. Põe as novas nas lojas e o marco `entrada/bancada`; a prata do mundo não muda; a segunda vez recusa. O mundo do `gera.py` já nasce com ela. No save sem o marco, a encomenda não chega e a loja não tem as novas; o resto vale.

**As linhas velhas a trocar no `REGRAS.md`** (achar por grep):
- 7.14b, depois de "O REFORÇO: `forjar ferramenta FORMA CAT reforca=ITEM`: ... a matéria se gasta.": juntar " A peça de luta só aceita o reforço quando já cresce com o dono (N.5)."
- "- Na luta se bebem: cura, antídoto": juntar no fim " Da bancada inteira (N.1): fôlego, cinza, sapo e coruja."
- "12.3 **As nove receitas.**": juntar no fim " As dez da bancada inteira: N.1."
- "12.5 **O veneno de lâmina**": juntar no fim " Um banho por arma: o óleo (N.1) o tira."
- "- **Quem carrega comida come da própria carga,**": juntar no fim " O prato do dia: N.8."
- "Os comandos": juntar o bloco:
```
python3 bancada.py agora | larga ITEM | entrada                  o que a bolsa já paga aqui · desfaz um laço · a entrada no save (SÓ O MESTRE)
python3 alquimia.py oleo brasa|fera [na ARMA] [CATEGORIA]  ·  fazer RECEITA CATEGORIA fogo=brando|alto  ·  beber ID atributo=Força
python3 encanto.py pedra FEITIÇO CATEGORIA [conta] [com=QUEM_SABE] [blocos=N] [fogo=brando|alto]
python3 oficio.py batiza ITEM|BEM "Nome" | batiza esquece "Nome"  ·  entrega [ITEM|BEM]  ·  forjar PEÇA CATEGORIA reforca=ITEM
python3 ato.py comer PRATO                                       caldo, chá, assado, ensopado, pão, bucho, azul, mesa
python3 provas_bancada.py [N]                                    BA1 a BA14
```

---

## B. O texto para o `GUIA_MUNDO.md` (até 450 bytes)

- **A BANCADA (REGRAS N):** a MESA diz o que a bolsa já paga, com a chance e a ordem: tire daí uma pergunta na vila. A **encomenda** vem na caixa: narre quem bate e por quê; `oficio.py entrega`; o desfecho chega dias depois, como notícia. Quem mente: SÓ O MESTRE. Na luta, `atirar fogo em NOME` (pega os seus na casa) e `usar pedra de seta em NOME`. Fora: `alquimia.py oleo brasa`, `ato.py comer assado`, `oficio.py batiza ITEM "Nome"`.

---

## C. As duas linhas do `MUDANCAS.md`

- **A bancada inteira** (a etapa do Dia 310, a equipe). **Por quê:** o jogador pediu habilidade e consequência para quem vive do ofício. **O que entrou:** dez receitas (quatro de beber, dois óleos, quatro frascos), a pedra de feitiço, o fogo brando ou alto, o elixir de sangue, a peça que cresce com o dono, a receita própria, a encomenda com história e o prato do dia (`bancada.py`, `encomendas.py`, `cozinha.py`, com ganchos em 16 arquivos). O anel ficou de fora.
- **A conferência de fora** achou e consertou mais de setenta defeitos (a encomenda que não se entregava pela linha de comando nem chegava a 10 dos 16 povoados, o reforço do foco que fazia outra peça, a receita do foco e do amuleto que não fazia nada, a poção de cinza que não segurava o sopro do dragão, o frasco de ácido que não expunha, a arma que perdia cinco sextos do preço por conhecer a mão do dono, dois moinhos de fama, o elixir que rolava antes de conferir), cada um com a prova. **Medido:** a luta de quem não usa nada sai igual em 400 de 400 (gente) e em 384 de 384 (bichos, criaturas e dragões); a encomenda paga de 0,2 a 1,0 de prata por dia além da matéria; a prata do mundo não muda.
