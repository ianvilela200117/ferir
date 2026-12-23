# A regra do CÉU DO DIA e da MAGIA DE IMPROVISO (a equipe do Dia 310, frente CÉU): o texto para o Mestre juntar

O contrato: `projeto/etapa_310/DESENHO_EQUIPE.md`, seção 12. Os números: `tabelas_ceu.py` e `tabelas_improviso.py`. O código: `ceu.py` e `improviso.py`. As provas: `provas_ceu.py`
(CE1 a CE9, o céu; IM1 a IM7, o improviso).

# (a) O capítulo do REGRAS.md (o número é o que o Mestre der; aqui, NN)

## NN. O céu do dia e a magia de improviso (a equipe do Dia 310)

NN.1 **O céu do dia.** Chove, venta, a neblina desce, e isso pesa na luta a céu aberto, dos dois lados. A primeira linha da MESA diz o céu de agora e o que vem ("céu: chuva, para à tarde e
deixa lama"). A linha de baixo diz o que ele muda para o PERSONAGEM, com os números dele, e só aparece se muda alguma coisa: quem só bate de perto, ou só trabalha na forja, quase nunca a lê.
A última linha de cada comando e a chegada de uma viagem também dizem o céu.
**A promessa não mente:** o céu sai da semente do mundo, da terra, do dia e da estação, e é o mesmo para quem espera e para quem vai. Na estrada entre duas terras, a linha diz as duas coisas: o que
vem para quem para ali, e o que vem "seguindo viagem". Ir agora ou esperar é escolha dele: quando o céu é contra ele, a linha traz o comando inteiro (`ato.py esperar 2`), e só se o bloco de lá é
mesmo melhor do que este. O escuro entra nessa conta (−8 no tiro, mais do que qualquer céu): a chuva que só para de noite manda "esperar passar e clarear".
Com um improviso de pé que muda a próxima luta (NN.6), a linha diz a luta que ele vai abrir, e não o céu que ele tirou dela; com a luta já aberta, ela cala: o quadro da luta tem o tempo dela.

NN.2 **O que cada céu faz.** São os tempos do 3.9, com os números de sempre (só a neblina do céu é mais rala do que a do feitiço): o céu escolhe qual vale.

| o céu | o que faz na luta | quando cai | a favor de |
|---|---|---|---|
| chuva | −4 no tiro e no feitiço mirado; todos ficam molhados: o raio fere 30% mais e não perde a mira, o gelo prende, o fogo fere 30% menos | começa a qualquer hora antes da noite, e dura de 2 a 4 blocos | o verde |
| vento | −2 no tiro e no feitiço mirado | começa da alvorada ao entardecer, e dura 2 ou 3 blocos | o arcano |
| neblina | −4 no tiro e no feitiço mirado, e a flecha não acha ninguém a mais de 6 casas (na névoa do feitiço, que é mais grossa, 3): só nas DUAS PRIMEIRAS rodadas | só na alvorada e na manhã | o pacto |
| lama | cada ação de andar leva 1 casa, não 2; se a luta não começa longe, só da SEGUNDA rodada em diante | nos 2 blocos depois da chuva | ninguém |
| calor | a armadura de metal cansa 1 a mais por rodada | tarde e entardecer (ou manhã e tarde), na primavera e no verão | a fé |
| limpo | nada | o resto | a fé, só na alvorada |

**O céu de cada tradição:** na luta, cada feitiço dela custa 1 de Mana a menos (nunca abaixo de 1), para quem quer que o lance, dos dois lados. O quadro da luta avisa quando é alguém seu.
O feitiço cuja linha diz que o tempo não o atrapalha segue assim, com céu e sem céu.

NN.3 **De quantos em quantos.** De cada 100 blocos do ano: 63 limpos, 15 de chuva, 9 de lama, 7 de vento, 4 de neblina, 2 de calor. O dia tem um tempo só (de cada 100 dias do inverno, 28 são de
chuva, 20 de vento, 21 de neblina e 31 limpos; o verão tem 22 de calor). São três terras (a da capital e a de cada cidade), cada uma com o seu céu: em mais da metade dos blocos, o céu de
duas delas não é o mesmo. O nome da cidade puxa: na terra de uma cidade "da Névoa", o dia de
neblina pesa uma vez e meia no sorteio. O ermo tem o céu do povoado de onde se sai para ele; a estrada entre duas terras tem, até o meio, o de onde se saiu, e do meio em diante o de para onde se vai.

NN.4 **Onde vale.** Na luta a céu aberto: a praça, a estrada, o ermo, a caçada. Não há céu na masmorra nem na gruta. **A luta debaixo de teto (a taverna, a casa, o templo) leva
`"teto": true` no cenário:** é o Mestre quem diz. Na caçada e na estrada vale o céu do bloco em que o bicho apareceu, como o escuro: a tela do encontro o diz, e a primeira linha da MESA também, se
o de agora já é outro ("céu: limpo; na luta deste encontro: vento forte"). O `"tempo"` que o Mestre escreve
à mão no cenário manda no do céu e vale a luta inteira (`"tempo": ["limpo"]` tira o céu). Fora da luta o céu é cena: não muda o passo da viagem, o rastro, a coleta nem a obra.

NN.5 **O freio, medido** (quem nasce contra o guarda, e o par contra o par de guardas; de 500 a 3.000 lutas por casa, com as mesmas sementes em cada céu). Em pontos de vitória: chuva −5 a −13 em
quem atira ou mira feitiço (o par de magos, −16: no molhado eles perdem também a faísca); vento −2 a −9; neblina −2 a −10; lama −2 a +9; calor −1 a +5. Nenhum céu tira mais de 15 de quem nasce,
sozinho. Sem o freio, a neblina de luta inteira tirava 24 do arqueiro, e a
lama desde a primeira rodada dava 31 ao mago que começa perto: por isso uma abre e a outra demora a pegar. Quem vive da caça tira, num mês, 2,3 diárias por dia com o céu, e 2,7 sem ele.

NN.6 **A magia de improviso.** O feitiço faz o que a página diz. O improviso faz o que a CENA pede, pequeno e uma vez. Cada tradição mexe em quatro coisas, e o jogador diz o que faz com elas:

| tradição | mexe em |
|---|---|
| arcano | fogo, luz, ferro, ar |
| verde | planta, bicho, água, terra |
| fé | corpo, medo, palavra, mortos |
| pacto | sombra, sono, sangue, osso |

**Quem só sabe um truque da casa também improvisa,** na coisa do truque e só no tamanho miúdo: acender e luz (fogo, luz), benzedura (corpo), conservar (planta), remendar (ferro), aquietar (bicho),
limpar (água), achar (terra), vigiar (sono). O ferreiro e o guarda têm a sua magia miúda. Quem não sabe nada não improvisa, e o comando diz quem ali ensina um truque (3 blocos leves, pagos).
O voto quebrado e o verde sem laço não mexem em nada: sobra o truque.

| tamanho | contra | Mana | o que dá (um só) |
|---|---|---|---|
| miúdo: o que cabe na mão | 23 (19 na coisa de um truque que ele sabe) | 1 | +4 no próximo teste, dele |
| médio: uma pessoa, uma porta | 27 | 2 | +6 no próximo teste (também de outro, com `em=ID`), ou tira um estorvo da cena: frio, escuro, fumaça ou barulho |
| grande: uma sala, um bando | 31 (37 se é o que alguém esconde, com `contra=ID`) | 4 | UMA VERDADE, que o Mestre tem de dar; ou a próxima luta começa com neblina, lama, luz ou tempo bom |

NN.7 **O dado** é o da praga: 2d20, metade dos dados do atributo e a Conjuração da tradição. **A chance vai à mesa antes,** com o mesmo número do dado. A Mana se paga, dê certo ou não.
**O retrochoque:** quem falha por 10 ou mais, ou tira dois 1, gasta 1 de durabilidade do foco (se o usa), e leva −4 no próximo teste da cena. A chance dele também vai à mesa.

| quem acabou de nascer | truque 19 | miúdo 23 | médio 27 | grande 31 | escondido 37 |
|---|---|---|---|---|---|
| o guarda ou o caçador que sabem acender | 44% | . | . | . | . |
| o ferreiro que sabe acender | 75% | . | . | . | . |
| a bruxa | 86% | 74% | 57% | 40% | 20% |
| o druida | 92% | 82% | 68% | 50% | 28% |
| o mago da Torre | 96% | 89% | 78% | 63% | 38% |
| o noviço do templo | 98% | 92% | 82% | 68% | 42% |

NN.8 **O freio do improviso.** Um por bloco e três por dia, de quem faz e de quem recebe (o que é da cena, feito por um companheiro, conta no dia do personagem). Um ganho de pé por vez. Vale no
bloco em que foi feito e no seguinte, **num teste só**, e some. **O teto é +8,** com tudo o que já ajuda aquele teste: a habilidade, a árvore, o povo, a única, a sola virada, o truque de casa (o atributo e
a mão não contam). A conta já diz o número certo ("+3, e não +6: ele já leva +5 nele"), e, onde ele não daria nada, o comando recusa antes do dado: o pequenino que anda escondido (+8) não precisa do ar.
Não treina atributo nem tradição. Não se faz com a luta aberta.

NN.9 **Onde o ganho entra,** e em mais lugar nenhum: no `teste.py` (no teste de preço, de obra, de cura ou de estudo, não: ele fica de pé, e o comando o diz); no pedido da `fala.py` (no preço, não); na
fuga da estrada e do bicho (o dado é um só, o de quem comanda a saída: em quem vai junto, o comando recusa); em andar escondido, escutar à porta, procurar (vale a procura inteira da sala; o rastro da caçada e a coleta, não: dão matéria), abrir com a gazua, desarmar e arrombar; e na
abertura da próxima luta. O estorvo do escuro deixa procurar, abrir e desarmar sem luz na masmorra; o frio, a fumaça e o barulho são do Mestre:
ele não cobra pena nem teste por isso. **O comando recusa antes do dado,** e nada se gasta: prata, matéria, peça, comida, cura, preço, obra, estudo e cópia; e o que não mudaria a luta: o tempo bom no céu limpo, a neblina na neblina, a luz de dia (com um bicho à
frente, conta o bloco em que ele apareceu).

NN.10 **O comando** (do personagem, ou `quem=ID`):
- `magia_mundo.py improviso`: o que ele mexe, a chance de cada tamanho e para que serve.
- `magia_mundo.py improviso COISA TAMANHO [PARA] "o que ele faz"`: a conta e a chance, sem dado, e a linha pronta da opção "(magia)" para a pergunta. PARA é o teste em que o ganho entra: `teste`
  (o padrão), `fala`, `fuga`, `escondido`, `escutar`, `achar`, `gazua`, `desarmar`, `arrombar`; no médio, também `frio`, `escuro`, `fumaça`, `barulho`; no grande, `fato` (o padrão), `neblina`, `lama`,
  `luz`, `limpo`. O que se preparou para andar escondido, escutar e os outros entra também no `teste.py`, se o nome do teste o diz ("passar escondido pelo guarda").
- `magia_mundo.py improviso rola`: rola o que foi mostrado neste bloco. Se o jogador já escolheu a opção "(magia)" na pergunta, o comando inteiro com `rola` no fim mostra e rola de uma vez;
  se a chance caiu desde a pergunta (o corpo cansou, o foco gastou), ele não rola: mostra a nova.

NN.11 **Três exemplos, rolados de verdade** (as saídas são do motor):

**O mago.** Ivo, aprendiz da torre, de noite, com chuva, quer sair sem que os guardas o vejam.
`magia_mundo.py improviso ar miúdo escondido "o ar leva o som dos meus passos"` diz: 89%, por 1 de Mana. O jogador quer.
`improviso do ar (miúdo): 5 e 11, 1d6+1d3 (6+1), +7 de Conjuração do arcano = 30 contra 23: PASSA. DEU CERTO: +4 no próximo andar escondido de Ivo, uma vez, até o fim da madrugada.`
O Mestre pede o teste: `passar escondido pelos guardas da porta: 1 e 20+1, 1d3 (3), +4 de Agilidade, +4 (com o ar, de improviso, +4) = 33 contra 29: PASSA`. Na madrugada ele pergunta ao vento quem subiu a
rua (grande, 63%, 4 de Mana): `28 contra 31: FALHA. Não deu: a Mana foi, e mais nada.` Se desse, o Mestre lhe devia uma verdade.

**O ferreiro que sabe acender.** Bento quer dois homens do senhor para abrir a mina velha. Com o truque ele só mexe no fogo, e só no miúdo.
`magia_mundo.py improviso fogo miúdo fala "a brasa se levanta quando eu falo"` diz: 75%, por 1 de Mana. `6 e 17, 1d6 (2) = 25 contra 19: PASSA: +4 no próximo pedido.` A conta do pedido já o traz: `+6 de Vontade +4 do fogo, de improviso,
contra 35: passa 59%`. E o dado: `34 contra 35: FALHA. não ganha.` A magia ajuda; não obriga ninguém. Ao pedir o médio, ouve: `com o truque (acender) Bento só faz o miúdo com o fogo`.

**Quem não sabe nada.** Tomé, filho de caçador, pede o mesmo e lê: `Tomé não tem magia com que improvisar: quem sabe um truque que seja já mexe na coisa dele. Um truque se aprende em 3 blocos leves, com quem o sabe, que cobra a hora dele.
Aqui: Bilita sabe conservar (magia_mundo.py estudar conservar com=bilita)`. Ele paga 9 de prata, estuda 3 blocos, e na manhã seguinte já mexe na planta: `improviso planta miúdo achar "o capim pisado se levanta e mostra o
rastro"`, 44%, 1 de Mana (e 20% de voltar contra ele). `17 e 18, −4 = 31 contra 19: PASSA`, e o teste que o Mestre lhe pede (`teste.py "procurar o rastro do ladrão" Percepção contra=26`) leva +4. O rastro da caçada (`caca.py`) não o leva.

NN.12 **O que é do Mestre.**
- **A verdade** é uma frase, e é verdadeira: o que a coisa viu ou sente ali (a água do poço viu quem bebeu; o osso sabe como morreu). Se não há o que saber, é isso que ele diz. O pedido fica na
  MESA, como nota "(só o Mestre)", até o turno fechar.
- **O tamanho** é o da cena: o que o jogador descreve tem de caber nele. Apagar as velas da sala é médio; calar a rua inteira, não é improviso.
- **O companheiro que sabe magia** improvisa com `quem=ID`, com a Mana e o dia dele. O script não paga a quem ajuda: isso é conversa.

**Linhas de hoje que mudam:** a 3.9 ("O tempo e o chão entram sozinhos, do dia") passa a ser verdade: "o tempo, do céu do dia (capítulo NN); o escuro, da hora". Na caça, a linha "Não há tempo de céu na caça: só
o escuro entra sozinho na luta" sai, e entra "O céu do bloco em que o bicho apareceu vale na luta (capítulo NN)". Em "Os comandos", entram `ceu.py [LUGAR]` (o céu de agora ali, e, só para o Mestre, os
próximos seis blocos nas três terras) e `magia_mundo.py improviso`.

**De fora, de propósito:** o passo da viagem, o rastro da caça e o vapor não mudam com o céu (o contrato manda valer num lugar só, a luta), e não há granizo, neve nem raio que cai.

# (b) A cola do Mestre (GUIA_MUNDO.md)

**O céu e o improviso.** Narre o céu da 1ª linha da MESA. Luta em casa ou taverna: `"teto": true` no cenário. Quem sabe magia improvisa, 3 por dia: quando couber, uma opção da pergunta é
"(magia) o que ele faz: Mana, chance", que `magia_mundo.py improviso COISA TAMANHO PARA "o que ele faz"` escreve pronta. Escolhida, o mesmo comando com `rola`. A verdade ganha é verdade: responda-a.

# (c) As linhas do MUDANCAS.md

**O céu do dia (a equipe do Dia 310).** Por quê: a chuva, o vento e a neblina já pesavam na luta, e ninguém dizia quando chovia. Novos: `ceu.py`, `tabelas_ceu.py`. O céu vai à primeira linha da MESA com o que vem, e vale na luta a céu aberto.
**A magia de improviso (a equipe do Dia 310).** Por quê: o jogador ("muito medieval e pouco mágico"). Novos: `improviso.py`, `tabelas_improviso.py`, `provas_ceu.py` (CE1 a CE9, IM1 a IM7). Quem sabe magia, ou um truque só, mexe nas coisas da cena, com a chance dita antes.
