# 01 · MATERIAIS: SÓ O MESTRE
O jogador não lê, e nada daqui vai em `texto=`, `historia`, notícia, nome de tarefa ou commit. O programador copia para `tabelas_materiais.py` só a seção 1. O resto é para quem narra.

## 1. As tabelas para o código
```python
VEIOS_ENTRADA = {   # lugar: {material: (tem, teto)}, Dia 432. Sala que não existir mais: a última do mesmo nível
 'brejo_do_ferro': {'ferro-do-brejo': (12, 12), 'estanho-de-corrente': (4, 4), 'amieiro-afogado': (4, 4), 'boca-do-brejo': (2, 3)},
 'charneca_dos_sinos': {'ferro-sineiro': (8, 8), 'ferro-de-ceifa': (5, 5), 'carvalho-do-raio': (0, 3)}, 'souto_das_aguas': {'carvalho-do-raio': (1, 3)}, 'devesa_de_pedra_verde': {'cobre-de-raiz': (3, 3)},
 'bosque_do_urso': {'cobre-de-raiz': (6, 6), 'carvalho-do-raio': (0, 3), 'avô-da-mata': (3, 3), 'cerne-verde': (1, 1)},       # o cerne só se mostra com 2 páginas de vivo no caderno e um feito Épico
 'penhascos_das_aguas': {'chumbo-manso': (8, 8), 'ferro-ouriço': (4, 4), 'aço-da-geada': (5, 5), 'chumbo-doce': (3, 3), 'ferro-da-outra-margem': (5, 5), 'flor-da-geada': (3, 3), 'osso-de-gigante': (3, 3)},   # e o fio de trovão, quando chove
 'grutas_do_vento': {'ferro-do-vento': (6, 6), 'cobre-de-brasa': (3, 3), 'ferro-de-amanhã': (2, 6), 'ferro-da-outra-margem': (5, 5)},      # a outra margem: UMA conta só, espelhada nos dois ermos
 'rossio_de_castro_do_sal': {'barrilheira': (6, 6)}, 'penha_das_rosas': {'roseira-da-penha': (2, 2)},       # a cova do saque de 1124
 'toca_do_sal_12': {'prata-de-salina': (6, 6)}, 'ruinas_da_garca_9': {'ferro-de-soleira': (4, 4)}, 'ruinas_da_garca_20': {'vespeiro-azul': (1, 1)}, 'ruinas_da_garca_36': {'ouro-dalva': (4, 4)},
 'cripta_dos_vericor_8': {'prata-viúva': (4, 4)}, 'cripta_dos_miraves_6': {'chumbo-mudo': (4, 4)}, 'cripta_dos_miraves_3': {'candeia-de-cova': (2, 2)}, 'mina_da_nevoa_13': {'azougue-velho': (5, 5)},
 'ruinas_do_urso_35': {'ferro-cego': (5, 5)}, 'ruinas_do_urso_24': {'cobre-irmão': (4, 4)}, 'covil_dos_sinos_3': {'ouro-dormido': (6, 6)},       # cada unidade conta como um punhado (dragoes.punhado): a mesma vigília, que sobe
}   # onde um dragão queimou ermo há 60 a 364 dias: 1 a 3 de pinho-da-queimada. Os de bicho saem do despojo. Os outros, pelas regras da seção 2
SEGUNDA = {'ferro-do-brejo': 'fome', 'prata-de-salina': 'silêncio', 'chumbo-doce': 'tempo', 'ouro-dalva': 'sangue', 'bronze-da-maré': 'água', 'seda-surda': 'elo', 'pele-do-lobisomem': 'mente', 'osso-de-gigante': 'terra', 'pinho-da-queimada': 'vida'}
RECEITA = {   # liga: (as duas essências, o gesto, o detalhe)
 'latão-de-pregoeiro': (('som', 'sal'), 'sal'), 'bronze-tardio': (('som', 'gelo'), 'noite'), 'ferro-gêmeo': (('sangue', 'elo'), 'a-dois'), 'ouro-de-feirante': (('sal', 'podridão'), 'sozinho'), 'amieiro-de-parteira': (('água', 'vida'), 'benta'),
 'osso-de-fogueira': (('fogo', 'vento'), 'carvão'), 'ferro-de-penhor': (('espinho', 'sangue'), 'sangue'), 'ferro-semente': (('vida', 'fome'), 'céu'), 'aço-de-neblina': (('fogo', 'gelo'), 'carvão'), 'aço-anzol': (('passagem', 'espinho'), 'sal'),
 'couro-de-defunto': (('silêncio', 'podridão'), 'noite'), 'osso-de-responso': (('vento', 'mente'), 'sozinho'), 'estanho-do-dado-guardado': (('sorte', 'tempo'), 'noite'), 'aço-de-trégua': (('vazio', 'elo'), 'a-dois'),
}   # a trégua: o com=PID tem rancor 30 ou mais, ou é inimigo ou desafeto, está presente e aceitou (fala, degrau grande). Com outra pessoa, a escória diz "faltou a pessoa certa"
PISTA = {     # a frase na boca de alguém de ofício ou num objeto; nunca a receita
 'latão-de-pregoeiro': 'todo sino de pregoeiro é salgado, e ele diz que é contra a ferrugem', 'bronze-tardio': 'em noite de geada, o sino da charneca toca duas vezes para quem puxou uma', 'ferro-gêmeo': 'uma viúva soube do marido antes da carta; a peça era de ferro de campo de batalha',
 'ouro-de-feirante': 'a espada "Épica" que entortou na primeira pedra era ferrugem salgada por baixo', 'amieiro-de-parteira': 'a parteira velha molhava a vara na pia do santuário', 'osso-de-fogueira': 'um acampamento queimado em que não sobrou nem o osso da janta',
 'ferro-de-penhor': 'o martelo do velho Guiomar aparece em três livros de contas, sempre com sangue no cabo', 'ferro-semente': 'um veio esgotado há cem anos, uma picareta nova ao lado, e o chão regado', 'aço-de-neblina': 'o melhor aprendiz de Borda errou a têmpera, e não contou',
 'aço-anzol': 'o arpoador que voltou contando a viagem agarrado ao bicho', 'couro-de-defunto': 'um coveiro que cochilava entre os que se levantam', 'osso-de-responso': 'o frade que acertou três culpados e foi mandado calar', 'estanho-do-dado-guardado': 'todo Ninkel ruim é irmão de um Ninkel perfeito, do mesmo mês', 'aço-de-trégua': 'só se faz com alguém que o odeia segurando o outro cabo',
}
```
O feito que acorda a segunda é o da tabela `ACORDA`, uma regra só. Um segundo caminho fica na mão do Mestre: se ele, por vontade própria, levar o consolo que a matéria pede (a família do lobisomem perdoa; a ossada fica coberta; a muda do pinho é plantada), a peça acorda ali.
**O sinal que só faz sentido depois:** o ferro do brejo pesa demais porque comeu · ninguém deixa a prata de salina no pão, e ninguém diz por quê · o vinho com chumbo doce não azeda · a sombra de quem segura o ouro d'alva fica mais fina · o bronze da maré é molhado por dentro · dois fios de seda de peças diferentes se procuram · quem veste o lobisomem sonha com uma casa que não é a sua · a pegada de quem leva o osso do gigante fica funda · o cabo de pinho brota sem água.

## 2. O que entra por regra, e não por veio
- **As cinco placas do telhado** (Vale do Corvo): quatro de chumbo manso e uma de chumbo doce, no lote por engano. O torrão de Tomé é manso, e ele diz a verdade sempre, sabendo pouco.
- **Ouro de tolo** (4): `sorte_fixa` escolhe um de três rejeitos: Castro Branco (a mina de Marana, 833), Ribeira da Névoa (a de Fuma, 598), Souto Negro (a de Drastum, 1211). Nos outros dois há ouro falso de verdade, e rir dele é certo.
- **Ferro de estrela** (4): cai uma vez, entre 120 e 400 dias depois da entrada, num ermo a duas estradas ou mais do jogador. Três sinais, um por semana: um curral que não dorme, uma runa que falha sem motivo, um velho anão que manda cobrir a bigorna.
- **Bronze da maré** (5): só por mar, uma unidade por vez, na mão de quem não quer dizer de onde. **Ferro-mãe**: 3 na forja funda; fora dali, só o que está no Bordão da Serra.
- **Âmbar**: nenhum em Belogar; um chega por mercador de porto depois da área 12. **Corça branca**: `souto_das_aguas`, `bosque_do_urso` ou `charneca_dos_sinos`, a primeira no verão. **Andeja**: `sorte_fixa` por dia, nunca duas vezes seguidas na mesma estrada. **Flor da geada**: a noite sai de `sorte_fixa(E,'materiais|geada|LID|ANO')`; se cair em céu fechado, a primeira limpa depois. O próximo inverno começa no Dia 638.
- **Chapéu**: o cemitério de Várzea da Névoa conta 10 mortos de partida. **Lírio cego** (3): um campo a um bloco de Várzea da Névoa, onde Valelado fechou a fenda em 721 (área 13; até lá, `x/lirio`).
- **As cinco relíquias**: santuários de Vale do Corvo, Ribeira da Névoa e Várzea da Névoa, e duas em mão de casa nobre. Só a de Ribeira da Névoa e uma das casas são `osso-de-alba`; duas são de porco (`osso:0` com o mesmo nome à vista; o risco desmente), e o templo de uma delas sabe; a quinta é `osso-de-alba` com `x/reliquia5`. Até a prova, na tela são iguais.
- **As ligas sem dono**: `sorte_fixa` escolhe um mestre rival de mão 6 que já procura o osso de fogueira ou o ferro-semente (uma tentativa por estação, 15%). O sinal é ele comprar o par na feira. A trégua, nenhum rival procura.

## 3. De onde vêm de verdade
- **Chumbo mudo**: é o que Brarku trouxe da Cripta dos Miraves em 1127, "o que ninguém trouxe"; em 1130 virou o Malho do Silêncio. Nunca contou, porque o trato é não falar. Pistas: as duas datas, um eco que falta, o velho de Pedra Velha que diz que ele "voltou calado".
- **Prata viúva**: a do Bordão da Viúva (966). Ela pediu a prata de volta em vida; Marelão disse que não achava. Quem a usa sonha com alguém contando.
- **Azougue velho**: a poça onde a Mina da Névoa acaba. O corpo de Drastum está em `mina_da_nevoa_7`, e na sacola dele há 1 `ferro-da-outra-margem`. Ele não descia: voltava, e saiu na boca errada.
- **Ferro cego**: uma estrela velha, de antes do primeiro reino. A Ruína do Urso foi erguida para guardá-la; os mortos do necromante de lá se levantam mais fracos, e ele não sabe por quê (narrar, não mudar número).
- **Ouro d'alva**: folha de altar de Souto Alto. O sangue escondido é o de quem morreu diante dele no saque. **Maça da Maré** (Fuma, 604): bronze da maré com chumbo comum; saiu Épica porque Fuma não soube tratar o que tinha.
- **A candeia da Cripta dos Miraves.** A cripta foi selada em 1112, depois da peste. Os últimos não foram enterrados: foram fechados **vivos**, doentes, pela própria gente. A luz nasce de quem morreu esperando a porta abrir; acesa sobre um deles, mostra unha gasta, não ferida. Pistas: arranhão do lado de dentro; o livro da casa que conta nove caixões e doze nomes; o ancião que muda de assunto. Contada a história em praça, o guardião se deita sozinho e a frente dos mortos (`f03`) perde a razão.
- **A roseira.** Entre os mortos de 1124 há um que abriu o portão por dinheiro. Gravado o nome dele, a roseira aceita, e a rosa que ela dá murcha à toa: mente.
- **O lobisomem.** O da Charneca caiu no Dia 55, pela mão de Drastum. O próximo é alguém dado por sumido em Pedra Velha ou Várzea Brava antes do Dia 1 (a área 14 escolhe entre os vivos com parente perdido; nunca parente de Ferroem). Não sabe o que é. Vivo e contado, o lírio cego o cura, uma vez, e gasta a unidade. E alguém ainda pergunta de quem era a pele que Drastum levou.
- **O chapéu.** Um comprador paga bem demais e aparece antes da batalha, não depois: é a mão de baixo da fila dos vilões (tronco, seção 4). O texto público não o diz.

## 4. O que esta área planta do tronco (nenhuma resolve sozinha)
- **Os vivos são o ensaio do núcleo.** Ele aprende, com um couro que fecha e uma planta que come, que matéria tem vontade. Quando o núcleo entrar, "alimentar" e "devolver" já são verbos de ferreiro. Nenhuma pista diz isso com palavras.
- **O sal que Orvália compra acima do preço** é para as torres. Três compras seguidas, sempre pelo mesmo intermediário, é a primeira pista; a segunda é da área 12.
- **O lírio nasce onde a magia foi bebida**: há um campo em cima de cada raiz das torres-poço. Três campos no mapa apontam as torres. A fenda que Valelado fechou não era porta de mortos: era uma torre que rachou, a primeira. Pistas: os magos o queimam com pressa demais; ele cresce em linha reta; os mortos de 721 não tinham ferida. Por isso, no trato, "de quem era a magia" tem resposta que assusta.
- **O ouro dormido** é o ouro da primeira dívida. Quem vender 1 a Quitânia recebe do Selo uma carta que não pede nada, só agradece "em nome de quem não come". Cada unidade tirada soma 1 em `oculto['despertar']`.
- **O ferro-mãe** é a rocha da forja funda. A picareta que pende se vê desde a primeira semana de estrada em Grundar. O lado `b` do trato é o que o rei do Bordão escolheu; o irmão dele ficou lá.
- **A ossada** do gigante: ele levava para longe da serra o que restou da mãe do dragão, depois da forja do Bordão, e morreu nisso. Quem vem visitar é o neto: "ele levava uma mãe às costas". Não explica.
- **O avô lembra de 544.** Perguntado por um anão morto naquela mata: "eles juraram parar, e já tinham jurado antes". Uma vez por estação, e a verdade do morto pode estar errada.
- **A quinta relíquia não é de gente**: é um osso do irmão que o rei anão vendeu. Cura de verdade. Forjada, não apaga quando se mata um rendido: esquenta. Falsa contada em praça: a fé de um lugar cai.
- **O âmbar vem do sétimo porto**: a resina é do cais afundado, e o bicho é a mesma vespa em todas, do mesmo dia. Contado o que resta em cada uma, dá a data do afundamento, que não é a que os portos contam. Quando as três acabam, os sinos tocam uma vez fora da maré.
- **As letras do bronze da maré** (lado `a`, um pedaço por obra, na ordem; páginas `lugar/bronze@1` a `@4`): 1. "...DA SEXTA E DA..." (lê-se como hora; é a conta dos portos) · 2. "...TOCA PARA OS SETE, E OS SETE RESPONDEM." · 3. "...FUNDIDO COM A PRATA QUE DEVEMOS AO LESTE." · 4. um nome de cidade que não está em mapa nenhum; dito em voz alta num porto, a taverna se cala. O lado `b` apaga o que faltava: não avisar mais que "há letra na casca".
- **A marca de Urka**: o Martelo do Lobo foi temperado com ferro de ceifa. Numa peça de ceifa, 1 em 10 fivelas é da oficina dela, reconhecível só por quem já viu a marca (fio, virada 1; não antecipar).
- **O cerne** não é o coração da mata: é o que a mata pôs no lugar, quando alguém tirou o primeiro. *Dado*, pede volta em sete anos. *Cortado*, o Bosque morto abre a trilha para o que dormia debaixo. `despertar`: cortado +10, dado +3, replantado −5. O avô e o cerne são um só: quem levou o avô com a promessa cumprida não precisa pedir.

## 5. Por que as receitas se perderam
Ninguém esqueceu. Cada uma foi comprada, calada ou enterrada, quase sempre pela mesma mão.
| liga | a verdade | três pistas (a primeira se lê mal) |
|---|---|---|
| **ferro de penhor** | Guiomar recebeu a receita como empréstimo de um cobrador de Quitânia. A matéria que falta sai de outro penhor, em outro lugar. A última dívida ele fechou dentro do Martelo da Fome. O save já diz que essa peça "prende alguma coisa" (`fio/eu`): isto só dá nome à coisa, e o save manda | dizem que ele era caloteiro · em 1060, no dia do martelo, três ferreiros de longe acharam ferrugem no cofre · o contrato, num livro da Casa-Mãe, com assinatura que não envelhece |
| **ferro gêmeo** | os irmãos o fizeram para se achar na guerra. Quitânia comprou a receita: põe uma peça no pulso do devedor, como presente, e fica com a outra | o cobrador que sempre acha a porta · a pulseira de quem deve, igual em três vilas · uma gaveta de peças sem par, com nomes |
| **osso de responso** | o quarto morto de frei Anselmo acusou o próprio templo | a lei fala em respeito aos mortos · o registro do convento pula um enterro · o corpo do frade: sal na boca, posto por dentro |
| **estanho do dado guardado** | no Martelo do Rei Velho entrou o azar de uma obra anterior, e o aprendiz levou a culpa | a família ainda diz que ele era ruim · duas obras no mesmo mês, uma riscada · o martelo, perdido na Mina da Névoa ao lado do da Fome: um entalhe por dado, e um a mais |
| **aço de neblina** | o aprendiz errou de propósito: escondia de Borda que ela via pior a cada ano. Borda soube, e deixou que ele levasse a fama do erro | "Borda não admitia falha" · a Gume do Inverno tem o fio torto de quem mirou de lado · o neto guarda a carta |

**O aço de trégua** (a que toca o tronco). A lei de Belogar proíbe vender um metal que ninguém viu: é a primeira pista, à vista desde o primeiro dia. Foi feito uma vez, antes de 544, por duas mãos que se odiavam: um anão e **a mãe do dragão**. O rei do Bordão quebrou a trégua com a própria mão, e a arma nunca mais lhe obedeceu.
- O que a regra não diz: a Fome da Serra entende palavra. Fincado diante dele, ele para. Não obedece: escuta, até alguém ferir primeiro. Dá uma conversa; o que se oferece nela é do jogador. Diante de outro dragão, ele recua um passo e olha para a serra. Narrar só isso.
- Pistas: a lei sem objeto · uma gravura na casa de um velho, dois punhos no mesmo cabo, e um não é mão · o que o avô diz. O inimigo que segura o outro cabo também sabe a receita, e nem todo que segura quer paz. O traidor da marca, se um dia for ele, quer ver como se faz: o cabo dele fica quente. Não antes da virada 2 do fio.
**Ferro-semente**: Grundar o proíbe dizendo que envenena o veio. O veio não morre: fica verde, cresce para cima, e as portas fundas não aguentam raiz.
**Quem compra receita em silêncio**: um homem educado, sem nome de casa. É de Quitânia. Quem lhe vende três ligas recebe a quarta de presente, e ela é um ferro gêmeo.

## 6. Quem mente em Belogar
O mestre que diz "coisa de segunda" tem comprador certo: se a cobiça passar de 2, foi ele (decidir por `sorte_fixa`, nunca pela conveniência da cena). O lote falso da feira vem quase sempre da mesma mão: um pintor de metal, discípulo de Gil Dourado; achado, prefere ensinar o ouro de feirante a ir preso. Metade das caravanas "roubadas" (os 7%) o mercador roubou a si mesmo: o sinal é a caravana sem ferido. O morto do responso diz a verdade **dele**: quem morreu enganado acusa o inocente; o mandante só aparece se o morto sabia. O druida Aldo guarda o avô e mente se perguntado; o druida Lauro sabe os nomes da roseira.

## 7. Como narrar
O gesto e o sinal primeiro, pelo corpo (mão, cheiro, ouvido), nunca pelo nome da essência. A escória fala por coisa vista, nunca por "grupo hora". O vivo tem humor, não barra: "ela apertou de manhã". A pressa não se anuncia como castigo: cobra numa hora ruim. A consequência de arrancar aparece no ermo vazio, meses depois, na boca de quem passava ali. Página errada por risco falhado se narra com a mesma certeza das certas. Nunca dizer quantas ligas existem, quantos são vivos, quais têm outra voz, nem quantas relíquias são falsas. Um segredo por vez.
