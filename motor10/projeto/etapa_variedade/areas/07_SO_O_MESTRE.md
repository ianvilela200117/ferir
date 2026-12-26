# 07 · MAGIA: SÓ O MESTRE
Nada daqui vai à MESA, ao caderno, à notícia nem à fala de quem não sabe. O programador copia os três literais (`ONDE_PUXA`, `ACORDA`, `QUEM_SABE`) para `tabelas_segredo.ELEMENTOS` (chaves com o mesmo nome). Um segredo por vez; três pistas para cada; a primeira pode enganar.

## 1. Os sete lugares, e por que puxam *(liga ao tronco e à área 12)*
```python
ONDE_PUXA = {'charneca_dos_sinos':'som', 'grutas_do_vento':'vento', 'brejo_do_ferro':'sangue', 'souto_das_aguas':'água', 'bosque_do_urso':'vida', 'penha_das_rosas':'espinho', 'castro_do_sal':'sal'}
```
Se um LID não existir mais: o ermo ou povoado mais perto do que sobrou. O recanto da 13 dentro de um deles manda no que é dele; o hospedeiro continua puxando do lado de fora.
As Torres bebem do chão de Belogar, e **cada uma bebe por uma boca**. O lugar que puxa não tem magia sobrando: tem sede. Por isso o feitiço da mesma essência sai mais forte ali e não deixa resto em ninguém: o chão ajuda, para ficar com ele. É a pista mais limpa de todas, e está na regra que o jogador usa.
| boca | torre | o que se nota, sem explicação |
|---|---|---|
| Charneca dos Sinos (som) | Vau do Eco, **rachada no Dia 310** | as três notas são do sino enterrado (3 e 15), e são velhas; desde a noite do Dia 310 ouvem-se a duas léguas. É a única boca que devolve. O eco da ponte de Vau do Eco responde em sotaque daqui |
| Souto das Águas (água) | Altafonte | o ribeiro baixa uma mão nos dias de oração grande em Orvália |
| Bosque do Urso (vida) | Pomar dos Sete | o pomar deles dá fruto no inverno; aqui o toco brota só na primavera em que lá houve geada |
| Castro do Sal (sal) | Barra Branca | a veia de sal secou. Astasal acha que cavou demais |
| Penha das Rosas (espinho) | Runal | podada, a roseira cresce para o lado de Orvália |
| Grutas do Vento (vento) | Lume de Baixo | o vento entra, nas duas bocas, e não sai em nenhuma |
| Brejo do Ferro (sangue) | a Sétima, a que foi cavada em Belogar (12) | a água ficou vermelha em 715, o ano da Sétima. Só um livro velho tem as duas datas. Fechada em 721 (o poço dela é a Terra Calada, 13; o Brejo é só por onde bebia), ela não bebe mais: a boca é que não soube |
- **Torre que racha** (12): a boca dela acorda na mesma noite, por 28 dias (sem `acordar/`: o feito já conta em `torre/CID`), e daí em diante puxa 1,25 em vez de 1,15 (dentro do limite de 1,5). A Charneca já nasce assim.
- **Juntar tudo:** três páginas de lugar que puxa abertas e um mapa de Orvália na mão: Sabedoria contra 32 (ou Tomásia, de graça, com laço acima de 40): "são sete, e lá também são sete".
- **Pista falsa:** o povo jura que é túmulo de santo. Em Penha das Rosas há até o nome do santo, inventado há 80 anos por um estalajadeiro.

## 2. O que acontece quando cada um acorda (7 dias)
Cada acordar: `nucleos.desperta_ef(E, 'acordar/LID/DIA', 1)` (na Charneca, 2), no máximo +4 por ano (somar antes, em `oculto['despertar/feitos']`, as chaves `acordar/` dos últimos 364 dias, com e sem `mundo/`); se o jogador não lançou nenhuma das três, a chave leva `mundo/` na frente. Ninguém liga uma coisa à outra; o Mestre só mostra o sinal.
```python
ACORDA = {
'charneca_dos_sinos': 'o que se fala em voz alta ali chega inteiro aos dois povoados vizinhos, na voz de quem falou. Bom: um aviso corre sem mensageiro. Ruim: uma confissão, o preço de uma encomenda, um nome. O segredo (14) de quem passar por ali se espalha, 1 em 3',
'souto_das_aguas':    'sobe uma névoa até Várzea da Névoa: por 7 dias nenhuma tropa, bando ou cobrador acha a vila, e nenhum doente sai dela. Poço cheio na seca',
'bosque_do_urso':     'tudo brota: madeira e erva voltam ao teto, ferida cura em dobro ali, grávida pare antes. E os ursos acordam com fome e descem ao povoado mais perto na terceira noite',
'penha_das_rosas':    'a roseira fecha a estrada e as portas: três dias em que ninguém entra nem sai. Quem estava fugindo fica preso com quem o perseguia. Fogo a abre, e ela não floresce por um ano',
'castro_do_sal':      'todo encanto, poção e pedra de feitiço na vila dorme por 7 dias (não se estraga), e nenhum morto se levanta num raio de um dia. A feira de magia perde a semana; um cerco com mago também',
'grutas_do_vento':    'o vento muda de sentido: sai. Traz para fora o que estava lá dentro: 1 unidade de matéria do lugar na boca, ou o que andava caçando no fundo (metade a metade)',
'brejo_do_ferro':     'ferida aberta ali não fecha nem mata, por 7 dias. Quem está morrendo não morre enquanto não sair. E o rastro de quem já sangrou naquele chão, em qualquer ano, brilha de noite',
}
```
Usos que ele pode descobrir querendo: esconder uma vila, parar um cerco, levar um moribundo ao Brejo enquanto alguém busca o remédio, prender um perseguido na Penha, fazer o rei ouvir uma confissão.

## 3. Quem sabe o quê (conferido no save do Dia 432)
Cinco destes têm mão menor que a que o grau pede (`TM.MAO`): sabem e ensinam, e só o lançam forçado. Não é erro.
```python
QUEM_SABE = {   # feitiço: ('gente', pid) na entrada | ('lugar', LID): PUXA ensina | ('escrito' ou 'livro', LID): item só quando alguém chega lá | ('segredo', S): quem tem o segredo S da 14; sem ela, o ancião mais velho | ('laço', pid): só com laço 40+ | ('fora', reino): não entra em Belogar sozinho
'mão-de-chumbo': ('gente','droggash'), 'risco-de-sal': ('gente','urraca'), 'enxurrada': ('gente','terina'), 'carrapicho': ('gente','noreu'), 'aposta': ('gente','mararada'),
'contra-palavra': ('gente','tomasia'), 'raiz-mestra': ('gente','lauro'), 'mão-limpa': ('gente','fabio'), 'chama-mão': ('gente','roque'), 'sombra-a-sombra': ('gente','mecia'), 'nó-na-língua': ('gente','mecia'), 'moeda-quente': ('gente','mecia'),
'rédea-do-vento': ('lugar','grutas_do_vento'), 'sino-de-guerra': ('lugar','charneca_dos_sinos'), 'ferida-trocada': ('lugar','brejo_do_ferro'), 'enquanto-eu-rezar': ('lugar','bosque_do_urso'), 'sopro-do-cogumelo': ('escrito','souto_das_aguas'),
'parede-de-terra': ('segredo','os_velhos'), 'caminho-de-raiz': ('laço','aldo'), 'volta-para-casa': ('livro','ribeira_da_nevoa'), 'hora-emprestada': ('escrito','ruinas_da_garca'), 'trovoada': ('escrito','ruinas_do_urso'), 'ferrugem': ('escrito','cripta_dos_vericor'),
'hora-surda': ('escrito','cripta_dos_miraves'), 'dobra': ('escrito','ruinas_da_garca'), 'prato-alheio': ('fora','r_quitania'), 'voz-de-dentro': ('fora','r_grundar'),
}
```
Se morto ou longe, o próximo vivo da mesma tradição, por `sorte_fixa`. O que cada um conta, e o que cobra:
- **Droggash** (Ribeira da Névoa) aprendeu de carregar pedra: ensina a quem forjar um martelo que ele não quebre. **Urraca** (Vale do Corvo), da avó: risca toda noite desde que ouviu alguém andar no adro; ensina de graça a quem fizer a ronda com ela uma noite. **Terina** (Castro Branco): uma enchente que ela diz que foi do céu, e não foi. **Noreu** (Penha das Rosas): da roseira; nem sabe que é feitiço. **Mararada** (18, Ribeira da Névoa) ganhou o dela do bruxo que a ensinou, e ele quer de volta.
- **Tomásia** (Várzea da Névoa) corta por gosto, e ensina a quem lhe cortar uma palavra. **Lauro** (Penha) prende o próprio terreiro toda noite, e não diz contra quem. **Fábio** enterra o sal preto sempre no mesmo canto do adro: é o que Urraca ouve andar. **Roque** (Várzea da Névoa) tem prata demais para quem só sabe saltar oito casas; um dia alguém de Runal vem fazer a conta. **Mécia** (Castro Branco) nega saber a moeda quente; aprende-se também levando uma e devolvendo.
- **Rédea:** Louado morreu nas Grutas (o save manda) atrás dela; metade está num caderno que ninguém desceu para buscar, e os do grupo dele não sabem o que ele procurava. **Sino:** quem estuda de noite na Charneca ouve, por baixo das notas, gente cantando para dormir alguém: são os velhos (14 e 15). Não diz quem. **Parede:** foi com ela que os velhos fecharam a entrada; qualquer `os_velhos` a ensina, e se cala quando perguntam para que serviu.
- **Volta para Casa:** no livro do santuário da Ribeira da Névoa; Aerion o leu, e nunca disse que funciona. **Hora Emprestada:** na mão de um duelista que morreu parado, de pé, sem ferida pelas costas. **Trovoada:** escrita em pele; o xamã dos orcs da serra a tem de cor. **Enquanto Eu Rezar:** o forno de barro tomado de raiz no Bosque (3): a última ali rezou por um exército anão. **Ferrugem:** a casa Vericor caiu para camponeses; o escrito está assinado com nome de família que hoje é nobre. **Sopro:** onde o bolor vai nascer (3): quem o aprende antes reconhece o chefe pelo cheiro. **Ferida Trocada:** Olga sabe que existe, e tem medo. **Hora Surda:** ao lado do que Valelado fechou; foi com ela que ele conseguiu chegar perto.
- **Prato Alheio:** um credor da Casa-Mãe o usa à mesa: quem janta com ele sai com fome. É assim que se acha. **Voz de Dentro:** uma cópia só, no norte, com quem compra segredo. O bruxo que vier com ela já pagou por um motivo: **o do companheiro com quem Ferroem menos conversou**.

## 4. A balança também pesa gente
- **A verdade.** Porta aberta sem lastro leva o contrapeso do que houver na marca. Quase sempre é coisa. **1 em 20** (`sorte(E,'elementos|porta|LID')`, uma vez por porta sem lastro com 10 de peso ou mais, e só se havia alguém dormindo ou parado ali), é uma pessoa: some de lá, e não aparece onde o viajante estava. Fica no meio.
- **Quem:** gente viva daquele lugar, nunca da casa do jogador, nunca criança, nunca dono de fio aberto. `mundo.oculto['balanca'] = [{pid, dia, porta_de, lid}]`; ela continua `vivo`, com `marca.some = {'onde': uma estrada dali, 'ate': None}` (a forma da 15; o lugar tem de existir), e nenhum sorteio do lugar a pega enquanto estiver na lista. No máximo uma por 182 dias. **A primeira porta dele nunca leva ninguém.**
- **Pistas.** (1) *Engana:* a notícia diz que Fulano fugiu de dívida; a cama está feita. (2) No lugar de onde ele partiu, o contrapeso "?" pesa exatamente uma pessoa, e está quente: um pouco de ar que ninguém atravessa, por 3 dias. (3) O porteiro que recusa quem não sabe o peso tem um nome riscado no livro, e o mesmo livro guarda todos os que faltaram.
- **Volta.** Pesar de novo: a mesma porta, no sentido contrário, com lastro igual ao da pessoa, até 91 dias. Ela sai sem ter vivido os dias. Depois disso, só pelo Passo da Outra Margem (13), e alguém tem de ficar. Contar à família o que houve, ou deixar que pensem em fuga, é a escolha cara.
- **Runal.** As portas que "não abrem mais para o dono" (12) são de porteiros que devem peso. As famílias que somem no Pomar dos Sete são o contrapeso de uma aduana que economiza lastro. Quem o prova tem Runal na mão, e Runal sabe disso.

## 5. Para onde desce o resto do chão
- Resto largado no chão não some quando a nódoa fecha: desce pela boca mais perto, e é por ela que a torre bebe. A cada 10 restos de grau 3+ que o chão de Belogar leva (largados, ou bebidos num dos sete), `nucleos.desperta_ef(E, 'resto/N', 1)` (N = a dezena; `mundo/` na frente se ele não largou nenhum dos dez), no máximo +2 por ano. A conta: `mundo.oculto['elementos/fundo'] = dict(n, dele, dias)` (`n` de sempre; `dele`, os que ele largou na dezena em curso; `dias`, os das dezenas que somaram). Resto batido na bigorna não conta: morre mesmo. O ferreiro que bate é, sem saber, quem segura aquilo.
- **Bater na boca certa:** resto batido numa bigorna levada até um dos sete deixa a torre daquela boca 28 dias com sede: falta luz numa cidade inteira de Orvália, e alguém vem perguntar por quê.
- **O comprador de vaso cheio** é de Orvália, educado, paga adiantado da própria bolsa e nunca pergunta de qual essência. Vaso cheio é comida para o fundo do poço. Vender 3 vale 6 restos no contador, e uma porta aberta em Orvália.
- **Pistas.** (1) *Engana:* ele diz que é adubo, e a horta que mostra dá mesmo em dobro. (2) O vaso devolvido vem limpo como nunca se limpou ferro, e frio por dentro no verão. (3) No mapa, as nódoas de Belogar fazem fila, e a fila aponta para lá.
- **A noite do Dia 310:** aquele chão recebeu de volta o resto de um feitiço que ninguém lançou. Se ele perguntar a um druida: "não foi largado, foi devolvido".

## 6. Feroria
- Começa **cheia de brasa**. Não é só cansaço: ela guarda no corpo o resto de um encantamento que gravou para alguém que morreu com a peça. Se o vaso for feito e batido, a faísca sai de cor que não é a de brasa. O nome da pessoa e da peça: `sorte_fixa(E,'elementos|feroria')` entre os mortos do save com peça de efeito, para não contradizer livro nenhum. Se não houver, é o mestre dela.
- Curada, dorme quatro dias seguidos e perde o que a deixava trabalhar de noite: as encomendas dela atrasam um mês. Ela agradece, e sente falta.

## 7. As guardas do Mestre
- `voz-de-dentro` contra a companhia: uma vez por campanha antes do Dia 600, e só depois de dois sinais (alguém fez perguntas demais ao companheiro; um segredo dele apareceu na boca errada). O companheiro que vira **não mata** Ferroem: derruba e foge. Depois é cena da 14.
- `enquanto-eu-rezar` em mão inimiga guarda um chefe só, e a tela diz na primeira vez "ele devia ter caído": quem procurar a voz acha. `trovoada` do xamã: a primeira vem com aviso de uma rodada (cabelo em pé), sempre.
- O carrapicho leva a uma pessoa conhecida em 1 de 6; nas outras, à toca, ao mandante sem nome ou a um acampamento vazio há um dia. Nunca a parente de Ferroem.
- **A primeira moeda quente** que chega a ele vem de gente de quem ele gosta, com vergonha, e não de inimigo. Devolvida com "isto é seu", a pessoa chora e conta tudo.
- Se ele perguntar se os lugares são obra de Orvália antes das três páginas: ninguém sabe, e quem ri é sincero.
- Lírio-cego (1) pode nascer onde uma nódoa de véu fechou por luz: 1 em 6, um pé só, 40 dias depois. A página que o fado levou não volta com a Terra Calada: só se alguém que a leu com ele a contar.

## 8. O teste do que é oculto
Nenhuma saída de `mesa`, `voce`, `noticia.diz`, `retomar` do jogador ou caderno contém `balanca`, `despertar`, `ONDE_PUXA` de lugar sem página, nem o comprador ligado a Orvália; em 10 mundos de 364 dias, de 0 a 2 pessoas no meio, e sempre com a porta de volta possível.
