# 04 · SÓ O MESTRE: a obra, a saga e o que os outros ofícios escondem
O jogador NÃO lê, e o Mestre não conta: nem em resumo, nem em nome de tarefa, nem em commit, nem em `texto=`, `historia` ou notícia. Liga ao tronco (`../SO_O_MESTRE.md`): o núcleo não morre, **continua querendo**; os anões forjavam com ele e pararam por juramento. Aqui só há PISTA; nenhuma virada do tronco se resolve nesta área. O save prevalece sobre tudo isto, e as decisões do integrador (`00_DECISOES_SO_O_MESTRE.md`) também.

## 1. Para o código (o dict `OFICIOS` de `tabelas_segredo.py`)
```python
MITICAS_ENTRADA = {'i0655': dict(fogo='dragao', lugar='trancada', saber=None, preco=None, palavra='contra', alvo='dragão', presenca=['porta'], modo='uma', muda=False, dado=False, quem=None, d=None)}   # vai em peca/IID.mitica (o item já nasceu); se o IID não existir mais, nada
GASTOS_ENTRADA  = {'fogo': {'dragao': 'i0655'}, 'lugar': {}}      # a trancada NÃO entra como gasta: seção 4
DESPERTA = {      # sempre por nucleos.desperta_ef(E, feito, n), com a chave `feito/ID` (a obra, a peça ou o chefe), separador sempre `/`: o mesmo feito não soma duas vezes, venha da área que vier
 'nega_ele_pede': 1, 'fria': 2, 'fugiu_foi_embora': -2, 'fugiu_reforjado': 1,             # a obra (seção 2)
 'mitica_muda': 6, 'mitica_acorda': 15, 'mitica_solta': 4, 'mitica_desfaz': -12,      # a saga. As duas primeiras usam a chave 'nasce/IID', que só soma a diferença (6, depois mais 9). Nascer (15; de chefe, 16) é só da 3, na mesma chave; presença usada (2) é só da 2, feito 'presenca/IID/DIA': aqui não se dispara nenhum dos dois
 'caca_chefe_que_pensa': 1, 'tambor_de_dragao': 2, 'urko_ajudado': -1}                    # os outros ofícios
ATOS_TETO = {3: 2, 4: 4, 5: 7}                     # atos contados na entrada: um a menos que a virada
RIVAL = dict(mao=6, fora_de='povoado do eu', exclui='quem tem laço 40+ com o eu')      # o de maior mão; empate, sorte_fixa('SAGA|rival|PID')
VELHO = dict(papel='ferreiro', mao_min=4)          # o mais velho que casar, fora do povoado do eu; não havendo, o boato vem na estrada
BOATOS_FOGO = {'raio': 'penhascos_das_aguas', 'frio': 'brejo_do_ferro'}     # um na entrada, o outro na vez seguinte da fila
MANIA_FIXA = {'urko': 'some', 'herinada': 'troca', 'feroria': 'corrige', 'ferorada': 'mede', 'jorano': 'quem', 'lucinda': 'boca', 'joranina': 'jura', 'eloi': 'ponto', 'erorino': 'retalho', 'droggash': 'fundo'}     # vence o sorteio; se a alma (14) de alguém disser o contrário, vale a alma
FALHA_DA_ARCA_LEMBRA = 2                           # na 2ª falha da arca de passagem vem a ficha do cais
COMPRA_BORRA = dict(cada_dias=(20, 40), preco='metade da matéria do lacre, do caixa do peçonheiro', por=('jarro', 1), muda_umbral_dias=7)
TARDIA = (200, 201)                                # o dia: 200 + sorte_fixa % 201; se o dono morrer antes, ela sobe no dia da morte
```
**O nascimento da Mítica é o mesmo feito em toda parte:** o "+15 batida na forja funda" da 12 e o nascer da tabela da 3 são um só (`nasce/IID`); a chave `batida` (12 e 15) só vale quando dali não nasce peça. A `muda` soma 6 no lugar dele, e os 9 que faltam quando acorda. A Épica forjada nas Caldeiras já soma pela 13. Teto desta área, fora da saga: 6 por ano para quem atende sempre, 12 para quem nega sempre.
`preco=None` no Bordão é de propósito, e a tela mostra "?": é a pista. Até alguém o ler a sério, tudo nele aparece "?". O `nao=('trancada',)` do Sopro vale para obra nova: a forja o recusa desde aquela noite, e a prova não o confere no Bordão.
O fogo `dragao` está gasto. O quadro só diz isso quando a porta for aberta: "este fogo já foi dado uma vez". Sobram cinco fogos para cinco lugares; 611 e a brasa dele são o mesmo `velho`.

## 2. O que a obra esconde
- **`ele_pede` é o tronco à vista de todos.** Matéria nenhuma pede; só o núcleo. O Mestre nunca explica: deixa a frase cair e segue. Boticário ou ferreiro responde "é calor que sobra"; um anão muda de assunto (pista 1).
- **Atendido, o primeiro de cada espécie:** 0 no despertar, e +1 em `oculto['forja_alta/ouviu']` (até 22). **Em 5:** na próxima obra parada, à noite, a frase do bicho vem com uma palavra a mais, a mesma em todas dali em diante: "aqui". Uma vez por obra, sem comentário (pista 2). "Mãe" fica guardada para perto do Bordão ou da serra, depois do degrau 40 (como na 02). Se a 3 fixar outra palavra para a noite em que todos falam, vale a dela.
- **`pancada_de_amanha`:** a tela diz "quase sempre"; a conta é 6 em 10. Quem acertou três seguidas ouve do mestre velho: "a marca não adivinha. Lembra." É o martelo de quem bateu antes naquele ferro; em matéria de tempo achada na serra, foi anão.
- **O velho e o juramento** (`mao_velha`, 16): o que larga o avental em obra com núcleo jurou o que os anões juraram. Se a obra é a frio, ele resmunga e fica. O que se jurou não foi "não usar": foi "não queimar vivo". Só se o jogador notar a diferença e perguntar.
- **O terceiro jeito** não está em livro porque o riscaram: em Grundar todo mestre tem um. O anão que vê peça `trato=meu` pergunta quem o ensinou, e não acredita. Grava-se `oculto['forja_alta/jeitos']=n`; com três, a porta de Grundar abre um degrau antes (o efeito está em `12_SO_O_MESTRE.md`, seção 13).

### 2.1 O décimo terceiro apuro (`a_outra_mao`; não está na lista pública)
Uma vez na vida, no último marco da primeira obra **Épica ou mais, com núcleo**, no lugar do que viria, se (a) ele atendeu o `ele_pede` daquela obra e (b) o fio dele passou da primeira virada do tronco.
- *Diz:* "O bicho está quieto. A marca no ferro não é a sua, e é igual à sua."
- *a, deixar a marca:* a peça nasce com o sinal da casa de Urka por baixo do dele. Quem é de Grundar reconhece o sangue (pista da virada 4), e o traidor fica sabendo que há alguém da casa que forja alto: sobe um passo no fio dele.
- *b, bater por cima* (e a pressa): nada, e Ferroem sabe que viu. Volta uma última vez, na primeira Lendária.
Sem prêmio em nenhuma: é só a escolha de ser achado. Se o save já lhe mostrou a marca, a frase é "é a marca que você já conhece".

## 3. As falhas por trás
- **`fugiu`:** não é a espécie, é **aquele** bicho. Vai sempre na direção de onde foi morto; `rastro` por três dias seguidos mostra a linha reta no mapa. Se chega lá (3 estradas ou menos), em vez de sumir aos 28 dias deita e fica: o lugar ganha o `dado` da espécie, e ninguém paga. Quem o segue sem matar vê (pista 3, e a melhor delas). Página `falha/fugiu@voltou`.
- **`fria`:** é o único jeito de um núcleo morrer dentro do ferro, e o que dorme sente. É também a única peça que cala um núcleo falante: o tronco precisa dela uma vez, contra o Selo de Quitânia. Não dizer; se ele tiver uma quando chegar lá, funciona.
- **`marca_velha`:** gente viva com nome, por `sorte_fixa`, menos na PRIMEIRA vez dele: aí o sinal é o do aprendiz que levou a matriz (ferro feito quando moço, antes do roubo, assinado com o nome que Urka nunca lhe deixou pôr). Quem aparece é um viajante que paga bem demais e não diz por quem. O traidor tem razão num ponto. Só se a virada 1 não aconteceu por outro meio.
- **`torta`, a da entrada:** o dono certo é adulto, vivo, a até 3 estradas, alguém que ele já viu; de preferência quem tem coisa contra ele, ou a quem ele deve. Conferir no save antes de gravar: ninguém morto, ninguém que a crônica dê por são.
- **`some`:** as coisas que ela traz são sempre de um mesmo lugar, e nesse lugar falta gente. A 15 decide o quê; se não decidir, é uma casa vazia com a porta fechada por dentro.
- **`bigorna`:** duas na mesma bigorna, de essências vizinhas, e ela fica assim para sempre. Só uma frase: "esta já não esquece". Não abre lugar Mítico.

## 4. A Forja de Baixo (`trancada`): por que ainda aceita
Uma Mítica gasta o lugar quando o PREÇO é pago pelo ferreiro. Em 544 Hodrun não pagou: o coração parava de querer ao esfriar, os mestres de Orvália sabiam mantê-lo batendo, e o que pediram foi gente de sangue de rei. Ele entregou o irmão, Ulvek, que segurava a tenaz (12, §3). O fogo aceitou a peça e deixou a conta aberta. A bigorna espera quem a feche.
- **`abre`:** as duas metades da chave (a do guarda do Terceiro Sino e a que virou matriz na mão de Urka); ou a brasa que não se apagou desde o nível 2 da oficina dele (16), que não é chave, é licença. Núcleo: levar escondido é grau 2; a Bancada deixa se for para FECHAR a conta, com Hurdum presente.
- **`lei`:** na primeira vigília ela pergunta de quem é o preço. Quem pagar com outro (aceitar a oferta de alguém) repete Hodrun: a obra nasce, sem dado, e o preço é a pessoa, inteira. É a única Mítica certa do mundo. Dizer isso uma vez, em voz clara, antes. Se ele aceitar, aceitou.
- **`depois`:** paga a conta pelo próprio, a forja esfria, e os três sinos param: abaixo do Terceiro ninguém mais é avisado do desabamento. A Bancada perde metade do metal fundo, ou perde gente.
- **A virada 7 da MARCA:** a obra de duas mãos, com dois nomes, pode ser feita aqui como saga. O preço `nome` pago pelos dois ao mesmo tempo vale por um, e nenhum dos dois esquece o outro.

## 5. O Bordão da Serra, lido como saga
Matéria: osso, madeira da serra e o ferro-mãe. Núcleo: a mãe do dragão, que não estava morta quando a puseram no fogo (é a frase do Rescaldo). Fogo: o dela, tomado sem pedir. Palavra: contra dragão. Preço: não pago. Por isso o filho a abraça, e por isso a Fome não se cumpre.
**Desfazê-lo** (lugar, fogo, e o dono de acordo): o fogo tem de ser pedido ao filho, e ele tem de ouvir para quê. Ela acaba de morrer. Ele dorme de verdade, ou vai embora: o Mestre decide pelo que se viveu entre os dois. Despertar −12. É o fim mais limpo que o mundo oferece a essa história; nunca dizê-lo como opção, e deixar três pistas: o `preco: ?`; o irmão que falta na canção; o dragão que não ataca quem lhe devolve um nome.

## 6. O saber `mestre`, e o que o mundo não sabe
- **Dolga** (12: mão 8, a única viva que forja com núcleo sem ele mandar nela). Não fez Mítica: segurou a tenaz de uma que deu `solta`, e ouviu um ir embora. O preço dela é ouvir o próprio nome, dito alto, em Grundar. A peça a reconhece como dona também: se Hurdum a chamar de volta, a peça vai querer ir. Morta Dolga, o saber fica sem dono vivo, salvo o morto do fogo da `pira`, se ele a queimou, e o rival com quem ele segurou a tenaz (`junta`).
- **Os cinco lugares não são bons para forjar: são onde a serra é fina.** O que dorme embaixo sente cada martelada. Cinco Míticas novas somam 75, e o contador passa dos 80. Quem quer salvar o mundo desfaz; quem quer ganhar a guerra faz. Ninguém diz isto. Pistas: (1) cachorro não chega perto, em todos os cinco, mesmo sem saga; (2) os sinos da Charneca tocam na noite em que alguém acende longe dali; (3) `depois` é sempre um calar: esfria, racha, cala, fecha, para.
- **A pira suja:** o morto responde uma vez só: "você sabe". Depois, nada.
- **A Luz do Brejo:** a benzedeira tem razão. Há alguém dentro: quem andou de frente. Quem pergunta o nome à panela antes de gastá-la, ouve. Soltá-la na capela rende o favor de uma família, e o fogo não se gasta.
- **`corrompe`:** o empurrão existe. Quem mais lucra com a peça virada, entre os que falam com o dono, pede a segunda e a terceira vez, em causa que parece justa. Um por vez, gente do save. A tela avisa pela peça ("está fria"), nunca pela pessoa.
- **O impostor do preço `nome`:** o rival, se há; senão, o dono de oficina mais famoso do reino. Não mente: o fogo lhe deu a lembrança.
- **`quem`:** ela não volta a lembrar por insistência. Volta a gostar, se ele a conquistar do zero.

## 7. A letra que se escreve sozinha (virada)
As runas não foram inventadas: foram copiadas, muito tempo atrás e mal, de uma porta funda na serra dos anões. Cada runa de ofício é um pedaço de um pedido só, repetido. A `letra_errada` é a mão que escorregou para perto do original. Na Noite da Maré (Dia 310, no save), a pedra da porta de Feroria acendeu dizendo **outra coisa** que não o que ela gravou: por isso o pano. Ela corrige o trabalho dos outros porque a mão dela corrige sozinha, e tem mais medo disso do que o freguês.
**Pistas:** (1) a letra sob o pano é igual à da primeira `letra_errada` de Ferroem, se ele a mostrar. (2) O colecionador paga mais por algumas; as que ele quer, juntas numa mesa, encostam como caco de prato. (3) Um buril velho de Grundar, à venda como ferro, "erra" sempre igual. Leitura errada fácil: maldição da Maré, ou obra de mago de Orvália.
**Código:** a cada `letra_errada` que ele DEIXA, `oculto['oo/letras']` +1; raspar não soma. Na 3ª, linha em `so_mestre`: três letras encostadas dão uma palavra. O Mestre diz só a palavra: **"devolve"**. Quem, o quê e a quem fica para o tronco (viradas 4 e 5).

## 8. Quem compra borra (virada)
O peçonheiro revende os jarros a um homem de fala macia, com carroça de lona clara. O destino não é veneno: é **um poço que bebe**. Borra é essência barata, e no sul há quem precise de essência todo dia sem saber por quê.
**Pistas:** (1) o homem não pergunta de que é o jarro, só quanto pesa. (2) Onde a carroça pernoita, a runa de umbral amanhece muda por uma semana. (3) Os jarros voltam vazios e LAVADOS, sem um risco de cor. Leitura errada que todos fazem: ele envenena rios. Prendê-lo por isso erra o crime e avisa a torre. Quem vai atrás com calma ganha a rota até a fronteira de Orvália, e um nome de baixo escalão que acha que serve a um templo.

## 9. A gente do save, e as coisas miúdas
- **Urko some três dias** porque devolve. A pele que ainda fecha ele leva de volta ao mato e enterra perto da toca; do que coseu, enterra o retalho. "Ela pede." É a primeira pessoa do reino que faz com a pele o que se devia fazer com o núcleo. Segui-lo é a cena. Rir dele fecha a porta; ajudar a cavar abre a página do que uma pele "quer".
- **Herinada troca** porque prata lhe foi paga uma vez por coisa que não devia ter vendido: jarros. Não diz o porquê antes do segundo favor.
- **A arca de passagem** que falha devolve a coisa com sal grosso nas dobras e lodo verde. Na 2ª vez vem junto uma ficha de cais com um sino gravado, de um porto que ninguém sabe dizer qual é (há seis; o marinheiro velho muda de assunto). Pista das Marés, com a 12 e o Fundo do Sino da 13. Não vale nada em loja.
- **O que se levantou da Cadeira Vazia** pagava juros da mesma casa que o morto, e o morto tinha parado de pagar (virada 2 do fio de Ferroem). Escolher entre os vivos de Várzea da Névoa com memória do morto; nunca Jorano, que gosta de Ferroem.
- **A vara de Ferorada** passou pelo fogo do ancião. Encordoada, no silêncio, chia como quem chora, e só quando a Fome da Serra se move. Não é arma contra ele: é o ouvido mais perto do luto dele que existe. Quem a quer verde é sempre a mesma pessoa, mandada por outra.
- **O rapaz que não comeu** (cena 3): quem o mandou não comer foi a avó. Ele não ia matar ninguém: ia avisar a outra família.
- **Prato e tambor de bicho que pensa:** os outros da espécie sabem o nome de quem comeu. Não atacam; vêm conversar, uma vez.

## 10. A entrada, a ordem e o freio
- As peças com dono contam atos já: o Arco da Última Noite e a Acha da Promessa (Laura), o Martelo do Lobo (Nynena), o Bordão da Viúva (Gilela) podem amadurecer antes de qualquer peça de Ferroem. É por uma delas que a entrada 7 se cumpre.
- O velho ferreiro falhou uma Lendária três vezes. Na segunda visita pergunta se ele já viu fogo cair.
- `ultimo` pergunta a quem morre, não ao Mestre: para gente do mundo, decide o laço com a pessoa salva contra o laço com a peça.
- **Freio:** nenhuma pista daqui nos primeiros 30 dias: antes, estas coisas têm de ser só ofício. Depois, uma por estação entre as três da obra (o anão que muda de assunto, a palavra, o bicho que volta), e uma por vez entre as outras. A primeira pode ser lida como superstição. Nunca duas falhas com fio na mesma estação: a segunda sai sem o fio.
- **`so_mestre` mostra:** `ouviu`, `jeitos`, `letras`, para onde vai o bicho fugido, o dono da torta, o herdeiro, o dia da tardia, as portas do rival, quem empurra.
- **Prova que só o Mestre lê:** nenhuma tela, `retomar` ou nome de comando traz `a_outra_mao`, `ouviu`, `letras`, o dono da torta, o dia da tardia, o destino do `fugiu`, nem o que está em `tabelas_segredo.py`.

## 11. Como narrar
Nunca "saga", "porta" ou "rumor" na boca de ninguém: dizem "o que falta", "quem soube". A chance aparece na tela de obra e em mais lugar nenhum. O preço se narra devagar e uma vez só; a pessoa que esquece olha, pede licença, e passa. O fim `muda` não é prêmio de consolo: é uma peça que ele levará anos sem conseguir largar.
