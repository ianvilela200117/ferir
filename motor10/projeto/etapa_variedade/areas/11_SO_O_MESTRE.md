# 11 · LUTA: SÓ O MESTRE (o jogador não lê; não se conta nem em resumo, nome de tarefa ou commit)
As regras estão no `11_luta.md`; o tronco, no `../SO_O_MESTRE.md`. O programador copia só o §1 para `tabelas_segredo.CENA`, sem comentário. O save e o que o jogador fizer valem mais: estrada sem bando no dia da entrada perde o cabo; quem morreu sai. Uma destas histórias por vez, só com pista antes.

## 1. Os literais
```python
CABOS_DO_SAVE = {
 'estrada_pedra_verde_ponte_da_cruz': dict(n='Belmiro da Foice', ind='sem_nada', mo='fome', teme='fogo', plano1='levar', outros=['arrastado', 'primeira'],
    boca='os da estrada de Pedra Verde pediram pão antes de pedir prata'),
 'estrada_pedra_verde_varzea_brava': dict(n='Ourico', ind='couro_velho', mo='ordem', teme='sangue', plano1='tempo', outros=['segundo'],
    boca='na estrada da Várzea Brava há dois homens que param carroça, olham a carga e deixam passar'),
 'estrada_castro_do_sal_pedra_verde': dict(n='Zulmira', ind='segundo', cabo='pe_leve', mo='divida', teme='agua', plano1='trapo', outros=[],
    boca='quem vem do sal paga taxa a uma mulher de luva, e ela dá recibo') }
FIXAS_MESTRE = {   # somam-se às FIXAS públicas; `mestre=1`: o uso extra não vai a `luta.lugar`, só ao oculto. `ela`: a coisa que o bando usa ali (de='B'), na 2ª rodada
 'estrada_pedra_verde_ponte_da_cruz': dict(k='lustre', ela=1, nome='o fardo na corda', sinal='sapé amarrado alto demais para secar'),
 'charneca_dos_sinos': dict(k='sino', nome='a corda que sai do chão', mestre=1, sinal='uma corda nova num lugar sem ninguém'),
 'covil_dos_sinos_2': dict(k='sino', nome='o que pende na galeria', mestre=1, despertar=2, sinal='um eco que chega antes do passo') }
```
`cabo`: ela NÃO é o cabo da luta; o cabo é o outro homem, sem nome, com essa índole. `plano1` vale na primeira luta com plano naquela estrada, sem olhar o mínimo de gente nem o nível; as travas continuam (o plano só da 3ª luta de gente em diante, o `trapo` só depois da 8ª: antes disso Zulmira usa `levar`). Cada cabo nasce por `talento.nasce` só quando ele o encontra; até lá são três linhas no oculto. A prata deles é a do bando. A `boca` é a notícia dos Dias 435, 442 e 449, nesta ordem, se ele está por perto; no Dia 456, um tropeiro conta de um feixe que caiu do céu, amarrado, na estrada da Ponte.

## 2. Os três cabos
1. **Belmiro da Foice** (cinco, Pedra Verde a Ponte da Cruz). Não são salteadores: são lavradores da seca. O `primeira` é o filho mais velho, Quintino, de 17 anos. O `arrastado` é um que devia a Belmiro e veio por isso. Duas de comida no chão acabam com a luta, e ninguém na região sabe, porque ninguém tentou.
   - **Pistas:** a notícia do pão; as mãos têm calo de enxada, não de cabo; a foice é boa e está amolada para trigo.
   - **O que custa saber:** o celeiro de Pedra Verde está vazio porque três sacas por mês saem por papel assinado (12, 15). Contar isso na praça alimenta gente e faz inimiga a senhora, Valada. Calar deixa Belmiro na estrada até o inverno. Prender os cinco à guarda é justo pela lei, e são cinco cordas para cinco homens com fome.
   - Quintino morto: a volta `parente` é a mãe, e ela traz pão, porque é o que se leva a uma casa. Quintino poupado e na `farda`: em um ano é o melhor guarda de Ponte da Cruz.
2. **Ourico** (dois, a Várzea Brava). Soldado velho da guerra dos Astolan que não desertou: está de serviço. Conta carroças, marca o que é ferro e o que é grão. Nunca rouba, e isso é o sinal. O `tempo` dele não é medo: atrás da curva, um terceiro homem leva o caderno embora.
   - **Quem mandou:** a verdade que ele diz, preso, é um nome de casa em Pedra Verde. Ele acredita. O nome é de um morto: quem paga usa a assinatura. (Ele não mente; está enganado. É a única vez em que "couro velho não mente" leva ao lugar errado.)
   - O caderno, se ele o pega: a forja de Ferroem está lá, com a contagem das peças que saíram, e um sinal de quem já comprou.
3. **Zulmira** (dois, o caminho do sal). Dá recibo porque deve: cada taxa abate um papel de Quitânia. Quer o fim da dívida, não a estrada. O chefe dela é quem aparece na frente; ela é a `segundo`, e ele não sabe que o recibo é de verdade. Derrubado o chefe, a trégua que ela oferece é honesta. **O trapo dela, não.** Quem aceita a trégua ganha a melhor estrada da região e um nome no livro de recibos: o dele, como testemunha.

## 3. O fardo da estrada Pedra Verde–Ponte da Cruz
- É do bando de Belmiro da Foice (§2). O fardo é um feixe de sapé com pedra dentro, e o nó é **nó de feixe de trigo**, não de tropeiro nem de cais. Quem corta a corda, ou a olha depois, e já segou, sabe: isto foi atado por gente de roça. É a quarta pista de quem eles são, e a única que se acha sem falar com eles.
- Quem o amarrou foi Quintino, de 17 anos. É ele quem fica na corda, na 1ª rodada, e treme: o fardo cai uma rodada tarde (`de='B'`, usado na 2ª). Se alguém dos seus está embaixo e é moça ou criança, ele não corta. Isso se vê: a mão na corda, e nada.
- Preso ou poupado, é bom de nó: no fole de Ferroem, a talha nunca mais escorrega.

## 4. A corda de Ponte da Cruz
- A corda não gastou: foi limada por dentro, três fios de sete. Ferreiro que a conserta vê (Percepção 45, sem dado; Ferroem vê). Dizer à aldeia traz pânico e uma caça ao culpado; calar guarda a prova.
- Quem limou é gente dali, com medo da guerra dos Astolan: queria poder cortar a ponte depressa se o exército viesse. Tem razão. Escolhe-se por `sorte_fixa` entre os adultos vivos da aldeia sem laço com o jogador.
- Se o jogador conserta e cala, essa pessoa fica devendo. Se a guerra chega à estrada, ela o procura com o machado na mão e pergunta se ele corta com ela.

## 5. Os dois sinos
- O `sino` da Charneca dos Sinos não se vê: há só a corda, saindo do chão. É o sino rachado enterrado da área 3 (o Sineiro, `03_SO_O_MESTRE.md`). Quem a puxa numa luta ganha o que a tabela diz contra mortos e feras; e o Sineiro, se vivo, vem ao lugar em 1 noite. Puxada **três vezes**, em qualquer tempo, quem puxou acorda com as mãos feridas na lua cheia seguinte (`fila.lua(E) == 'cheia'`): entra primeiro na lista de quem vira.
- A regra da área 3 continua (nunca a família do jogador), e o próprio jogador também NÃO vira. Fica o sinal nas mãos, e o sonho; serve de aviso e de ligação com a cura (o badalo afinado). Se quem puxou é companheiro sem laço de primeiro grau, vale por inteiro.
- Pistas: a corda é nova num lugar sem ninguém; o pastor de Pedra Velha ouve três notas; os pássaros se calam antes do som.
- No Covil dos Sinos, puxar o sino acorda o que dorme lá: `nucleos.desperta_ef(E, 'sino/covil_dos_sinos_2', 2)`, que não soma duas vezes.

## 6. O que cai no vão
- Quem cai em fundo 3 e não é buscado: 1 em 3 morre; os outros voltam em 30 a 60 dias pela tabela das voltas (8 do desenho), com cicatriz do lugar. O primeiro inimigo COM NOME que cair sempre vive.
- No poço da Mina da Névoa e nas Grutas do Vento, quem desce para buscar um caído acha uma escada cortada na pedra, de degrau alto demais para anão (é a obra velha da 9 e a escada de gente alta da 13). Uma vez, e só se desceu para salvar, não para saquear.

## 7. O fio até o tronco (um degrau por feito; nunca dois na mesma lua)
- **Capanga → chefe → casa → Casa-Mãe → Selo.** O degrau que esta área mostra é só o primeiro e o segundo. A verdade do motivo `ordem` ou `divida` leva um degrau acima, nunca dois.
- **Pista de quem paga:** a prata de quem é pago vem em peças do mesmo cunho, limpas, contadas em dúzias; e o lacre do papel de Zulmira está morno, mesmo no inverno. Não explicar. Se ele puser a mão de ferreiro no lacre: não esfria, e não é fogo. Só isso.
- **Pista da primeira virada de Urka** (a marca numa peça nova e boa em mão ruim): depois de um feito dele, UM cabo de estrada nova leva uma arma boa demais. O medir diz "a arma não é dele". A marca só se vê com a peça na mão, e portanto só para quem tomou a arma ou aceitou a rendição: quem matou de longe e seguiu viagem não a vê. O preso não sabe quem fez; sabe que "não era para vender, era para mostrar".
- **`preco` (quem vende o jeito dele de lutar):** o comprador, a partir do segundo caso, é o mesmo que lê o caderno de Ourico.

## 8. Quando o sinal engana
- O sinal nunca mente; a leitura, sim. Os enganos bons: o Segundo passa por Cão; o Arrastado calado pelo avesso vira soldado; o Olho Branco sem cinza na testa é só um homem bêbado de medo (1 em 10: é `sem_nada`).
- **O trapo honesto:** depois do primeiro trapo, a próxima rendição cedo demais é verdadeira. Se ele a mata, é quebra da palavra, com tudo o que vem. Não avisar; o sinal está lá: as duas mãos vazias.
- **A mão de ferro:** quem a pede não vem vingar. Mas alguém lhe disse o caminho da forja e lhe deu a metade do metal. Se ele pergunta "quem pagou o metal?", o homem responde a verdade. O trabalho feito com a mão, bom ou ruim, traz um cliente que Ferroem não teria. Nos 3 em 4 bons, contar a cena em Ribeira ou Ponte da Cruz por boca de outro, meses depois; no ruim, o capitão traz a mão num pano e pergunta de quem é o sinal.
- **O aviso de noite** é sempre verdadeiro e nunca inteiro: falta o dia, ou falta quem.
- **O do fole:** no 9º dia ele conserta alguma coisa sem ninguém mandar. É o dia em que, se for embora, dói. A falta do bem solto se vê de manhã, e a cama está feita.
- **A trégua que presta:** se não há sinal, é honesta, por pior que seja a cara do homem. "Quem mandou" segue a verdade do motivo, um degrau e não dois. O que ela dá a mais é barato e vale muito: quem recolheu o caído do outro lado ouve o nome dele. Usar o nome na luta seguinte.

## 9. Como narrar
- O sinal vem dentro da frase, com o corpo da pessoa: "o de gorro olha a estrada outra vez". Nunca "há um sinal", nunca o nome da índole antes de sabida, nunca "parece que ele quer fugir".
- Nome só depois da luta, ou quando alguém grita por ele. O nome dito por um companheiro ("Quintino, para!") vale mais que uma página de história, e é de graça.
- Preso fala pouco. Uma verdade, na língua dele, e depois pede água.
- Não moralizar. Quem mata ali mesmo não ouve sermão: ouve, meses depois, alguém perguntar na feira se foi ele.
- Não oferecer sempre a saída boa. Mostrar o que se vê; se ele não pergunta, a luta corre como luta. O jogador que descobre sozinho que dava para jogar pão é a melhor cena desta área: guardar isso até ele achar, ou até alguém contar tarde demais.
- Se Ferroem é quem se rende, a mesma tabela vale ao contrário: a índole do cabo diz o destino (Belmiro dá água e solta; Ourico leva; Zulmira faz papel; `mao_fria` escolhe quem corta).
- A coisa do cenário entra na descrição do lugar, no meio de outra, nunca em lista; o sinal da oculta vem uma vez. Fala do inimigo é curta e tem um desejo dentro. Nunca dizer "Lei do Olho", "parcela" nem "coisa" dentro da cena.
