# 03. Os núcleos (área 3)

Código: `nucleos.py` (as leis, a ficha, o corpo aberto, o caderno), `nucleos_luta.py` (a luta), `nucleos_mundo.py` (a virada, os destinos, os comandos), `tabelas_nucleos.py` (os números e as frases). Prova: `provas_nucleos.py`.
Tudo abaixo só vale no mundo com o marco da etapa da variedade. O que o jogador ainda não sabe sai "?" na tela, e fica "?" na boca do Mestre.

## 1. Quem tem
- Toda espécie da lista (seção 6) que morre com corpo **Épico ou melhor**. Chefe, e dragão do adulto para cima: sempre, um. O Épico que não é chefe (basilisco, gigante, cavaleiro da cova, boi de cerro, garça-velha) e o bicho menor que chegou à Épica: **um em três**, e já está decidido antes da luta: quem lê o sinal sabe.
- Um corpo dá um núcleo, feche a luta onde fechar: caça, masmorra, estrada, guarda da vila, toca, dragão, mão de rival. Sem ninguém no campo, ele fica no chão.
- `guardião da cripta` vale como o cavaleiro da cova. `senhor da guerra`, `xamã goblin` e `bruxa do brejo` valem só pela categoria: sem poder e sem vontade.
- O núcleo de chefe com nome tem o poder do corpo dele, e a essência e a vontade do chefe.

## 2. O humor
| Humor | Quando | O que muda |
|---|---|---|
| desperto | o comum | nada |
| dormindo | morreu sem ter agido, ou de veneno | os números do ativo como uma categoria abaixo; a vontade anda à metade |
| em fúria | a luta passou de 8 rodadas, ou o chefe trocou de fase; ou o núcleo foi arrancado, ou mal aberto | um uso a mais por luta; a vontade anda em dobro |
| dado | criatura viva que o quis dar | não cobra dia: cobra uma promessa. Quebrada (`nucleos.py quebrou ID`, o Mestre), apaga para sempre |

## 3. No corpo
- Peça forjada com núcleo tem um **ligado** (vale sempre) e um **ativo** (`chamar NOME [em ALVO]`; 1 ação, salvo dito; 1 uso por luta na Épica e na Única, 2 na Lendária e na Mítica, 3 na Primordial). `n` = 1, 2, 3 (da Lendária para cima, 3).
- **Dois acordam por corpo.** Quais, o dono escolhe fora da luta (`acorda PEÇA PEÇA`, 1 bloco); escolher uma só cala a outra (a lista e o `ver` dizem, na vestida que ficou de fora, "calada: você escolheu outras"). Sem escolha, ou sem vestir nenhuma das escolhidas, valem as duas primeiras que ele veste. A calada não se escolhe (o comando recusa, sem gastar o bloco). Se uma das duas escolhidas cala depois, fica só a outra; se as escolhidas calam todas, valem as duas primeiras vestidas. O terceiro não tem poder, mas a vontade dele conta igual, vestido ou na mochila. Dois do mesmo bicho são um só, e a peça calada não ocupa vaga: a tela diz, em cada vestida que ficou de fora, o porquê. De essências contrárias, só um ativo por luta.
- **A segunda voz.** Com dois acordados, o primeiro que agir na luta, chamado ou pelo ligado, é a voz do corpo: fica com o ligado dele, e fala de graça. O outro é a segunda voz até o fim da luta: o ligado dele cala, e cada vez que fala sai do sangue do dono, um quinto do PV máximo; sem esse PV, não fala. O cavaleiro, que só fala na queda, em segundo não fala; o vampiro, em segundo, só bebe o que passa desse preço, e guarda o uso para um golpe maior. Os três que calam feitiço (golem, serpe do lodo, Fiandeira) são uma voz só: dois deles no mesmo corpo se estorvam, e na luta nenhum tem o ligado, e falam uma vez só, um ou o outro. A tela diz o preço antes de haver voz, e de novo na hora de pagar. Por isso o segundo núcleo soma pouco: os pares mais fortes, medidos, ficam em até 1,6 vez o melhor dos dois. A escolha é do dono: quais acordam, e qual chama primeiro.
- Não entra em peça com a Sede no aço: duas fomes na mesma lâmina.
- Os que se armam antes, sem ação: hidra, vampiro, cavaleiro da cova, golem, garça.
- Quem não tem ordem (companheiro, rival) usa sozinho: não na primeira rodada se a resposta está à vista. O golem dele engole o primeiro feitiço que caiba e que faria mais do que custa engolir: todo o que fere o dono, e nunca o que não fere (na segunda voz, só o que passa também do preço dela); o de quem recebe ordem, uma vez armado, engole o próximo que couber. Contra quem atira ou lança feitiço, o Sopro e o Bafo dele só saem pegando dois ou mais.
- Na Mítica, o que o núcleo daria a um lugar vale onde o dono dorme, com o preço junto.

## 4. A vontade
Conta-se em dias desde a última vez em que foi atendida: 28 na Épica, 21, 14, 10, 7 na Primordial. Vezes o humor; vezes dois terços se assentado a frio, o dobro se assentado na mão; o dobro com acordo; o dobro no primeiro prazo se a bancada atendeu o que ele pediu. Nunca menos de 3. O do gigante é um quarto disso.

| Passo | O que acontece |
|---|---|
| quieto | tudo vale |
| inquieto | só o sinal; e agora se sabe o que ela quer |
| com fome | o ligado apaga, e vale o que ela cobra. O ativo ganha **um uso a mais**, e usá-lo assim a leva à beira. Um uso a mais não é mais força para todos: ver a lista abaixo |
| à beira de tomar | há sempre uma véspera; na noite seguinte ela toma, uma vez, e volta a ter fome |
| calada | depois do segundo toma sem ser atendida: poder nenhum. Três agrados, em dias diferentes, a acordam |

**O que a fome faz na luta.** O ligado apagado custa, e a segunda vez só rende a quem a aproveita. Medido contra o mesmo núcleo quieto, por quem gasta tudo o que tem:
- **Bate mais com fome:** basilisco, garça-velha, lobisomem, vampiro.
- **Perde com a fome, na Épica:** boi-de-cerro, dragão-das-grutas, espectro, fiandeira, gigante, golem-de-barro, harpia, serpe-do-lodo.
- **Perde com a fome, na Única:** dragão-das-grutas, fiandeira, gigante, verme-do-brejo.
- **Perde com a fome, na Lendária:** dragão-das-grutas, golem-de-barro.
- **Com fome, na Épica, pior do que núcleo nenhum:** fiandeira, gigante, harpia. A segunda vez deles custa mais do que rende, e quem não recebe ordem a gasta assim mesmo. Quem recebe ordem ganha em não a chamar: usados uma vez só, valem o mesmo que quietos.
- Os outros ficam perto do que eram. O dragão das grutas só vale pelo ligado: com fome, na luta, não vale nada. O golem engole uma vez a mais, e quem engoliu bate e lança mais fraco.

- Atender baixa um passo. Atender a que já está quieta é um **agrado** (conta um a cada 3 dias). Três agrados: acordo, e o prazo dobra. Seis: ela escolheu o dono (o prazo segue o do acordo).
- Em mão alheia (tomada, comprada, achada) nasce à beira. Na mão do herdeiro, segue no acordo que tinha.
- A gente do mundo vive a mesma regra: metade sabe o que a peça quer, e a atende; a outra metade acorda com o que ela fez, vira notícia, e bate à porta de quem saiba arrancar.

**O que atende sem comando:** *caça*: mate, em luta, fera de até duas categorias abaixo da dele; *medo*: faça alguém fugir ou se render, em luta; *corte*: leve uma ferida em luta; *sangue*: fira uma pessoa em luta; *prata*: tenha a prata com você quando o prazo vencer; *comida*: leve comida na carga: ele come a parte dele no prazo; *sossego*: durma três noites no mesmo lugar; *fundo*: passe uma noite debaixo da terra; *mato*: passe em claro a noite num ermo; *altura*: passe 1 bloco numa serra; *espera*: passe 1 bloco de dia sem fazer nada, ao pé de água; *boca fechada*: passe um dia inteiro sem falar com ninguém; *pedra*: tire metal numa coleta; *palavra*: cumpra no prazo uma encomenda ou missão.
**O que se dá pelo comando:** *morto*: abra mão do despojo: deixe na mesma hora o que pegou de um corpo (`alimenta IID ITEM`, uma peça da sua categoria ou uma abaixo) e deixe o morto ao tempo; *oferta*: `alimenta IID prata`, ou `alimenta IID ITEM`, numa cripta ou ruína; *vigília*: `alimenta IID MORTO`: 1 bloco num santuário, cripta ou cova, cada vez um morto diferente; *novidade*: `alimenta IID PESSOA PÁGINA`: uma página do seu caderno que ela não tenha; *ordem*: `alimenta IID "o que ele guarda"`: um dia inteiro sem a peça; *lenha*: `alimenta IID`: 1 de madeira, ou 3 de carvão; *doente*: `alimenta IID PESSOA`: 1 bloco à cabeceira; *encanto*: `alimenta IID ITEM` (um escrito, um elixir), ou duas poções da carga; *corte*: `alimenta IID corte`: uma ferida leve em você; *sangue*: `alimenta IID sangue`: um quinto do seu PV.

## 5. O bruto e os cinco destinos
**O bruto na mochila:** aos 30 dias corre a notícia, e vem proposta; aos 60, tentam levar (não onde a guarda é de 20 ou mais); aos 90, cala: vale uma categoria a menos para obra. No ferro de uma obra (do primeiro bloco em diante) os dias não contam, e nem a notícia nem o ladrão vêm por ele; largada a obra, voltam a contar de onde estavam. **Largado num ermo**, em 30 dias o maior bicho dali o come, e passa a lutar com ele; morto, deixa os dois.

`nucleos.py ver ID` mostra as portas abertas.
1. **Forjar:** `nucleo=ID` na obra; nunca se gasta sem ser dito. **Arrancar** (`arranca PEÇA`): assentado no fogo, mão de forja 5, 3 blocos e um teste (22 + 6 por categoria); a frio, mão 4, 1 bloco, sem dado. Deu certo, a peça fica inteira e muda; não deu, quebra. O núcleo volta em fúria nos dois casos. É serviço que se cobra de quem não aguenta mais o que carrega: ele pede pela caixa.
2. **Vender:** loja não compra. `oferece ID` (1 bloco) acha até três, com o dinheiro que têm mesmo e o que dizem que farão; `vende ID N`. O rival forja, e a peça volta contra alguém; a casa guarda no cofre, e o cofre se abre; o santuário queima, paga pouco e fica devendo, e a espécie não perdoa por um ano (não foge de você); a botica faz seis elixires; o criminoso paga o dobro, e o próximo crime tem a cara do bicho; a vila paga com braço e matéria, e o dá à terra dela.
3. **Estudar:** `olha` (1 bloco): essência, sinal e o que quer. `abre` (3, 9 ou 27 blocos; Inteligência e metade da Sabedoria contra 32, 40, 48): o que faz e o que o desfaz; falhou, acorda em fúria. `desfaz` (os mesmos blocos): o núcleo acaba, e fica a página que nenhum outro jeito dá. Com ela, em peça Épica ou melhor feita **sem** núcleo, põe-se **a Resposta** (`contra=ESPÉCIE` na obra): uma vez por luta, o ativo daquele bicho, ou de quem leva o núcleo dele, não acontece. O estudo que para no meio continua de onde parou. `ver ID` diz quantos blocos faltam.
   `pergunta PESSOA ESPÉCIE`: sacerdote, botica, mago, druida e mestre sabem três cada um, sempre os mesmos, e contam por 9 de prata.
4. **Dar a um lugar** (`da ID`, estando lá; 3 blocos; em povoado, com a licença de quem manda: Carisma e a opinião contra 26). Um lugar aceita um só. A tabela abaixo diz o que dá e o que cobra; o motor faz sozinho o que é número (resistência, guarda, santuário, estoque, teto de bichos, feridas, frente de seca ou peste); o resto é regra de cena.
5. **Devolver** (`devolve ID`, no lugar dele). Sem prata e sem peça. A espécie não o ataca primeiro na estrada por um ano, a página se abre inteira, e **uma vez** ela lhe devolve alguma coisa: quando o Mestre a contar, escreve `volta ESPÉCIE "o que houve"`.

## 6. Os 22

### O núcleo da serpe (`serpe`, essência de veneno)
- **Sinal:** a mosca não pousa nele.
- **Ligado.** Cria da Peçonha: veneno que pegue em você acaba na rodada seguinte.
- **Ativo.** Bafo Verde: as 2 casas à frente (3 na Lendária) ficam de névoa verde por 3 rodadas; quem entra ou começa o turno ali se envenena (9% do PV dele por rodada, 11% na Lendária, até um oitavo do seu golpe médio, ou três décimos na Lendária), e quem o sopro pega engasga (perde 1 ação); os seus também.
- **O que o desfaz:** vento devolve a névoa a quem soprou; fogo a estoura; sem vida não liga.
- **Quer** caça: matar fera de até duas categorias abaixo da dele. **Cobra:** 1 de comida da carga estraga por dia. **Toma:** morde quem dorme perto: um companheiro acorda envenenado; sozinho, você.
- **Numa ferramenta**, no lugar dos dois: uma lâmina por semana sai da têmpera já com uma dose de veneno.
- **Quem mais quer:** boticas, e quem mata sem ser visto. **Num lugar:** praga e rato somem; a botica tem antídoto de tudo; em troca, um rebanho por estação (−5% de comida). **Devolve-se:** ninho na serra.

### O núcleo da hidra (`hidra`, essência de vida)
- **Sinal:** a lasca tirada volta ao lugar.
- **Ligado.** Volta Inteira: a peça quebrada amanhece inteira.
- **Ativo.** Duas no Lugar de Uma (sem ação, armada antes): a próxima ferida que você levar não fica grave, e no seu turno seguinte você dá dois golpes a mais, que não são críticos (na Épica, ferida de tiro não brota golpe), e a carne que brota devolve PV (11%; 13% na Única; 16% na Lendária).
- **O que o desfaz:** queimando ou com podridão na ferida, não brota.
- **Quer** corte: levar uma ferida em luta, a peça quebrar, ou cortar-se de propósito (uma ferida leve). **Cobra:** ferida sua leva o dobro do tempo para sarar. **Toma:** a peça racha sozinha: durabilidade 1.
- **Numa ferramenta**, no lugar dos dois: a obra que sai abaixo do que se queria devolve metade da matéria, e a perdida, toda (o núcleo da obra, não).
- **Quem mais quer:** quem está morrendo, e tem prata. **Num lugar:** ferido sara no dobro da pressa; em troca, doença também: peste dura o dobro. **Devolve-se:** água funda do brejo.

### O núcleo do dragão da serra (`dragão-da-serra`, essência de fogo)
- **Sinal:** morno, e mais morno perto de prata.
- **Ligado.** Sangue Quente: filete e chão de fogo não pegam em você, o feitiço de fogo chega um pouco mais fraco (um vigésimo; um décimo na Única; um oitavo na Lendária), e o frio não lhe cobra fôlego.
- **Ativo.** Sopro: 3 casas em linha; quem está nelas leva pouco mais de nove décimos do seu golpe médio (um inteiro na Única, um e um sétimo na Lendária) e fica com um filete de fogo, fino na Épica; na Épica, do segundo da linha em diante cada um leva um décimo a menos; amigo no meio também. Com fome são dois Sopros, cada um com seis décimos da força.
- **O que o desfaz:** chuva, água ou cobertura cortam à metade; encharcado não acende.
- **Quer** prata: 100 × 3 elevado a (n−1), com você ou no lugar onde dorme; vale enquanto estiver lá. **Cobra:** −6 na fala de compra, de venda e de perdão: a mão não solta. **Toma:** uma peça da loja do lugar amanhece na sua mochila. Quem dá falta dela sabe quem dormiu ali.
- **Numa ferramenta**, no lugar dos dois: ouve a bolsa: numa venda por mês, sabe o máximo que o comprador pagaria.
- **Quem mais quer:** casas nobres e bancos. **Num lugar:** nenhum bando ataca (`resiste` +2); em troca, um décimo do cofre não se toca. **Devolve-se:** o covil dele.

### O núcleo do verme do brejo (`verme-do-brejo`, essência de água)
- **Sinal:** sua no pano seco.
- **Ligado.** Filho da Lama: lama, água e chuva não lhe tiram passo nem Defesa.
- **Ativo.** Enrosca: o chão a até 2 casas vira lama por 3 rodadas (5 da Única para cima), e quem está colado fica preso 1 turno (resistência).
- **O que o desfaz:** quem voa ri; o gelo endurece a lama e solta todos.
- **Quer** sossego: três noites seguidas no mesmo lugar. **Cobra:** cada bloco de estrada cansa por dois. **Toma:** não anda: por um dia inteiro a viagem não parte.
- **Numa ferramenta**, no lugar dos dois: enterra uma peça num lugar: ninguém a acha, nem com faro nem com feitiço, até você voltar.
- **Quem mais quer:** aldeia na seca. **Num lugar:** o poço não seca nunca; em troca, as estradas dali alagam: +1 bloco. **Devolve-se:** a lama onde morreu.

### O núcleo do dragão das grutas (`dragão-das-grutas`, essência de sombra)
- **Sinal:** a vela se inclina para longe dele.
- **Ligado.** Olho do Fundo: o escuro só lhe tira três quintos do que tira dos outros, no acerto e no tiro (na Única, metade; na Lendária, dois quintos).
- **Ativo.** Apaga: tocha e luz fraca morrem, e o campo fica escuro por 2 rodadas para todos.
- **O que o desfaz:** essência de luz; quem é noturno agradece.
- **Quer** fundo: uma noite debaixo da terra. **Cobra:** ao sol, −2 no acerto. **Toma:** apaga a forja: a obra aberta não anda por um dia, nem a do vizinho.
- **Numa ferramenta**, no lugar dos dois: entrando num ermo, sente se há veio de nome ali e de que essência (não onde).
- **Quem mais quer:** ladrões e contrabandistas. **Num lugar:** de noite, tropa e ladrão se perdem à porta; em troca, o inverno escurece: −10% de comida. **Devolve-se:** o fundo da gruta.

### O núcleo do necromante (`necromante`, essência de podridão)
- **Sinal:** o cão rosna para a sua mochila.
- **Ligado.** Ouvido na Cova: diante de um corpo de até 3 dias, sabe o que ou quem o matou.
- **Ativo.** De Pé: um caído desta luta (nem enorme, nem imaterial) se ergue do seu lado até o fim, sem vida, com metade do PV; depois vira pó e **não deixa despojo**. Fora da luta, uma vez por mês: um morto com nome responde uma pergunta, só com o que sabia.
- **O que o desfaz:** sal, bênção e esconjuro o deitam.
- **Quer** morto: abrir mão de todo o despojo de uma luta e deixar os corpos ao tempo. **Cobra:** a mão da fé não cura você, e quem tem fé ouve pior (−6). **Toma:** o último morto daquele lugar anda uma noite. A família vê.
- **Numa ferramenta**, no lugar dos dois: pergunta à peça velha: quem a fez, de que matéria e com que liga (caderno).
- **Quem mais quer:** santuários, para queimar; viúvas, para uma pergunta. **Num lugar:** morto de fora não entra; em troca, os de dentro não descansam: `santuario` −1. **Devolve-se:** a cova mais antiga.

### O núcleo do vampiro (`vampiro`, essência de sangue)
- **Sinal:** mais escuro de noite.
- **Ligado.** Noite Dobrada: dormir de noite devolve o dobro do PV; de dia, a metade.
- **Ativo.** Bebe (sem ação, no golpe): em quem já sangra, o dano do golpe volta em PV, até metade do seu máximo e dentro do teto de cura do dia; em segundo no corpo, só bebe o que passa do que a voz lhe custa.
- **O que o desfaz:** sem vida não tem o que beber; essência de sal corta a cura.
- **Quer** sangue: ferir uma pessoa em luta, ou dar um quinto do seu PV. **Cobra:** comida não enche: a fome sobe um por dia. **Toma:** bebe de quem dorme perto: um quarto do PV, e ele acorda sabendo que algo houve.
- **Numa ferramenta**, no lugar dos dois: um bloco por noite na bancada não dá sono, se a janela ficar fechada.
- **Quem mais quer:** velhos ricos. **Num lugar:** o crime cai à metade; em troca, um morador definha por estação. **Devolve-se:** cinza, ao sol nascer.

### O núcleo do basilisco (`basilisco`, essência de terra)
- **Sinal:** você evita olhar sem saber por quê.
- **Ligado.** Não Me Olhe: no primeiro turno dele, o inimigo escolhe outro alvo, se houver; sozinho com você, sai com −2.
- **Ativo.** Olho de Pedra: um inimigo que o atacou nesta rodada testa a resistência; falhou, vira pedra por 1 turno (2 na Lendária): não age, e a pedra o guarda de um vigésimo do dano. Se pegou, o olho não lhe custou a ação.
- **O que o desfaz:** quem atira de longe ou está cego não olha; a Refletora devolve; essência de som estilhaça.
- **Quer** medo: alguém acuado, rendido ou em fuga por sua causa. **Cobra:** gente desvia: pedido manso perde 6. **Toma:** alguém do lugar olhou: acorda com a mão dura (ferida leve), e lembra de você.
- **Numa ferramenta**, no lugar dos dois: a sua marca encara: imitação dela racha na primeira venda.
- **Quem mais quer:** carcereiros e generais. **Num lugar:** o muro vira rocha viva (`resiste` +3); em troca, feira 20% menor: visita não volta. **Devolve-se:** ruína sem gente.

### O núcleo do gigante (`gigante`, essência de peso)
- **Sinal:** a mesa range.
- **Ligado.** Costas de Serra: ninguém do seu tamanho o agarra; e, na cena, ergue e leva o que pede dois homens.
- **Ativo.** Cresce: por 2 rodadas, alcance +1, e todo golpe que fere empurra 2 casas (na Lendária, com um quinto a mais de força); em troca, −3 na Defesa, e em corredor estreito não vale.
- **O que o desfaz:** haste, tiro e lugar apertado.
- **Quer** comida: comer por dois (1 a mais por dia); o prazo dele é um quarto do comum. **Cobra:** −1 de fôlego no começo da luta. **Toma:** some comida de dez pessoas do lugar, e as migalhas dão na sua cama.
- **Numa ferramenta**, no lugar dos dois: forja no tamanho de ogro e de gigante: um freguês que nenhum outro ferreiro atende.
- **Quem mais quer:** mestres de obra e de pedreira. **Num lugar:** pedreira e obra: +20% de metal; em troca, come 15% a mais. **Devolve-se:** alto da serra, com comida.

### O núcleo do cavaleiro da cova (`cavaleiro-da-cova`, essência de elo)
- **Sinal:** fica de pé sozinho.
- **Ligado.** Guarda Jurada: jure guardar UMA pessoa pelo nome; você sabe no mesmo dia se ela foi ferida, onde quer que esteja.
- **Ativo.** Até o Fim (sem ação): o golpe que o derrubaria deixa 1 de PV até o fim da rodada, se um aliado seu ainda está de pé e o golpe não tirou, sozinho, mais de metade do seu PV máximo (na Épica, mais de 45%); você perde ações (3, 2 na Única, 1 na Lendária) e, abaixo da Lendária, fica no chão. É o salvamento do dia: um só, venha de onde vier.
- **O que o desfaz:** derrubar primeiro quem ele guarda.
- **Quer** palavra: entregar no prazo uma encomenda, missão ou promessa. Quebrar uma sobe 2 graus na hora. **Cobra:** nenhuma obra nova abre enquanto houver uma atrasada. **Toma:** de manhã a peça não está: foi esperar na porta de quem você deixou esperando.
- **Numa ferramenta**, no lugar dos dois: encomenda jurada: o freguês dá metade a mais de prazo; falhar pesa em dobro na lembrança dele.
- **Quem mais quer:** senhores que temem os próprios guardas. **Num lugar:** quem entra jurando falso é conhecido na porta; em troca, o senhor também não pode quebrar acordo. **Devolve-se:** ao lado de quem ele guardava.

### O núcleo da múmia (`múmia`, essência de sal)
- **Sinal:** areia no fundo da caixa.
- **Ligado.** Ninguém Leva: quem furtar qualquer coisa sua leva a maldição da cova até devolver.
- **Ativo.** Faixa: um inimigo a até 3 casas fica preso e calado por 1 turno (na Épica, se falhar na resistência).
- **O que o desfaz:** fogo queima a faixa; essência de passagem escorre.
- **Quer** oferta: deixar numa cripta ou ruína 20 × 3 elevado a (n−1) de prata, ou uma peça de até duas categorias abaixo. **Cobra:** metade da prata que achar em masmorra fica na sala. **Toma:** fecha a mochila: nada guardado sai por 3 dias.
- **Numa ferramenta**, no lugar dos dois: sela a peça que você entrega: roubada do freguês, a maldição vai junto, e a notícia volta.
- **Quem mais quer:** mercadores e herdeiros. **Num lugar:** nada se furta ali; em troca, todo enterro custa oferta: −1% da prata, para a cripta. **Devolve-se:** a tumba, fechada de novo.

### O núcleo do espectro (`espectro`, essência de passagem)
- **Sinal:** às vezes não está no bolso, e depois está.
- **Ligado.** Do Outro Lado: encostado numa porta ou parede, sabe se há alguém atrás, e quantos.
- **Ativo.** Atravessa: neste turno você anda por dentro de gente e parede, sem golpe livre, os seus golpes pegam pelas costas (+3 no acerto), e o próximo golpe de aço comum passa por você. Fora da luta, uma vez por semana: uma parede ou porta, sozinho.
- **O que o desfaz:** essência de espinho ancora; bênção e arma mágica acertam.
- **Quer** vigília: um bloco velando um morto com nome, num santuário, cripta ou cova. **Cada vez um morto diferente**. **Cobra:** esquecem você: fama ganha não entra. **Toma:** alguém que mal o conhece o esquece de vez, no bem e na raiva.
- **Numa ferramenta**, no lugar dos dois: uma vez por mês, leva a obra aberta de uma oficina para outra.
- **Quem mais quer:** espiões e presos. **Num lugar:** quem vela ali ouve o seu morto uma vez; em troca, forasteiro esquece o caminho: −10% de comércio. **Devolve-se:** onde morreu, dito o nome.

### O núcleo do lobisomem (`lobisomem`, essência de fome)
- **Sinal:** o pelo do seu braço cresce onde ele encosta.
- **Ligado.** Faro: com uma coisa da pessoa ou do bicho na mão, segue o rastro sem errar, no mesmo lugar ou ermo.
- **Ativo.** A Fera: por 3 rodadas, um golpe a mais por turno (todos com um vigésimo a mais de força); mas você ataca o MAIS PERTO, amigo ou não, e não aceita ordem senão `calma` (Vontade).
- **O que o desfaz:** afastar-se e esperar; essência de gelo o prende.
- **Quer** mato: uma noite em claro num ermo. Na lua cheia sobe 1 grau sozinho. **Cobra:** o sono não baixa inteiro. **Toma:** você acorda no ermo vizinho, com sangue na mão e um rebanho a menos na vila.
- **Numa ferramenta**, no lugar dos dois: com uma peça na mão, sabe se quem a usa vive, e para que lado está.
- **Quem mais quer:** caçadores de gente. **Num lugar:** a caça volta: teto dos bichos vizinhos +25%; em troca, lua cheia de porta fechada: um dia sem trabalho. **Devolve-se:** o mato, de noite.

### O núcleo do fogo vivo (`elemental-do-fogo`, essência de fogo)
- **Sinal:** chia quando você fala baixo.
- **Ligado.** Brasa Que Não Morre: acampamento com ele não tem escuro nem frio, e bicho comum não chega.
- **Ativo.** Acende Tudo: a labareda pega quem está colado (oito décimos do seu golpe médio); por 2 rodadas o primeiro golpe seu que fere abre um filete de fogo, fino na Épica, e a sua casa queima quem ficar colado (um décimo por rodada; três décimos na Lendária), amigo também.
- **O que o desfaz:** água apaga na hora e gasta o uso.
- **Quer** lenha: 1 de madeira ou 3 de carvão jogados nele. **Cobra:** couro e madeira que você veste perdem 1 de durabilidade por dia. **Toma:** pega na madeira do lugar: um décimo do estoque, e talvez a culpa.
- **Numa ferramenta**, no lugar dos dois: forja sem fornalha; e é um fogo que não é comum, dos que a obra Mítica pede.
- **Quem mais quer:** ferreiros. Todos. **Num lugar:** forja com fogo no máximo, e fogo de obra Mítica; em troca, come floresta: a madeira do ermo vizinho cai um terço. **Devolve-se:** pedra quente ou vulcão.

### O núcleo do grifo (`grifo`, essência de vento)
- **Sinal:** aponta sempre para o alto.
- **Ligado.** Vê de Cima: antes de partir, sabe se há bando na estrada; a céu aberto, ninguém o surpreende.
- **Ativo.** Mergulho: um golpe contra qualquer um a até 5 casas, por cima de todos, sem golpe livre, com três quintos da força (três quartos na Única, nove décimos na Lendária); você cai ao lado dele, longe dos seus.
- **O que o desfaz:** teto baixo (caverna, masmorra) não deixa; haste firmada o espera.
- **Quer** altura: um bloco numa serra. **Cobra:** debaixo da terra, −1 de fôlego por rodada. **Toma:** debaixo da terra dorme, e não acorda antes do céu.
- **Numa ferramenta**, no lugar dos dois: uma vez por mês entrega uma peça a até 3 estradas de distância, sem você ir.
- **Quem mais quer:** correios e capitães. **Num lugar:** ninguém chega de surpresa: frente se avisa um passo antes; em troca, leva bezerro: −3% de comida. **Devolve-se:** ninho, no alto.

### O núcleo da harpia (`harpia`, essência de som)
- **Sinal:** repete a última palavra, baixinho.
- **Ligado.** Ouve o Que Se Diz: ao chegar num povoado, ouve o que falam de você ali e de um estranho.
- **Ativo.** Grito: quem está a até 2 casas, dos dois lados, leva carga de cabeça e fica calado 1 turno; o inimigo que não resiste perde as duas próximas ações; feitiço no meio morre.
- **O que o desfaz:** sem vida e essência de silêncio não ouvem.
- **Quer** novidade: contar a alguém um segredo seu ou UMA PÁGINA DO SEU CADERNO que a pessoa não saiba. Contou, ela sabe. **Cobra:** fala no seu sono: ninguém ao seu lado descansa inteiro. **Toma:** conta sozinha: uma página do caderno vira notícia.
- **Numa ferramenta**, no lugar dos dois: a peça canta o seu nome: a fama dela corre em dobro, e nenhuma obra sua é secreta.
- **Quem mais quer:** bardos e inimigos seus. **Num lugar:** notícia chega e sai no mesmo dia; em troca, segredo nenhum dura ali. **Devolve-se:** penhasco com bando.

### O núcleo do golem (`golem-de-barro`, essência de vazio)
- **Sinal:** nada brilha perto, e ele espera.
- **Ligado.** A Magia Escorre: em cada luta, o primeiro feitiço que chega em você conta um vigésimo a menos, e nunca mais de três quartos do seu PV máximo, venha de quem vier; a cura também conta um vigésimo a menos.
- **Ativo.** Engole (sem ação, armado antes): o próximo feitiço de grau 1 (até 2 na Única, até 3 na Lendária) lançado contra você ou contra quem está colado não acontece; e engolir custa a você, em PV, 70% do que esse feitiço faria a você no dado médio (68% da Única para cima; o feitiço longo, dez pontos a mais), contado o que ele ainda queima ou envenena por duas rodadas, e nunca mais de 45% do seu PV máximo; o que não fere custa 3% por grau (com fome, o engolido pesa no braço, e até o fim da luta o seu golpe e o seu feitiço saem um décimo mais fracos): sem PV para pagar, não engole, e o uso fica.
- **O preço, na tela.** Antes de armar, a tela diz a regra; do feitiço que o outro lado já mostrou, ou canaliza agora, diz o PV que custa engoli-lo, ao armar e enquanto está armado: o total que vai sair, já com o preço da segunda voz quando o golem é o segundo a falar. O preço sai da mesma conta que fere (o foco e a força de quem lança, ou a peça encantada, a runa ou a pedra de onde o feitiço sai; a armadura ou o amuleto do dono): engolir custa sempre menos do que levar o feitiço, em qualquer nível e armadura.
- **O feitiço longo** (o de grau 3, e o cheio de grau 2) se engole no começo ou na saída. Quem já estava armado o engole quando o outro começa. Quem se arma enquanto o outro canaliza o engole no turno seguinte, na hora em que ele sai: paga uma vez só, e a Mana do outro já foi. Se na saída o feitiço não chegaria a ninguém, nada se cobra, e o Engole segue armado. O que se joga numa casa conta quando pega em você, ou em quem está colado a você. Engolir o longo custa dez pontos a mais do que o curto (80% do que faria a você na Épica, 78% da Única para cima), com o mesmo teto de 45%.
- **O que o desfaz:** um feitiço fraco de isca, que gasta o uso por pouco; feitiço de grau acima do dele, ou dono já ferido; aço não é com ele.
- **Quer** ordem: ficar um dia inteiro longe de você, guardando um lugar, pessoa ou peça que você disse. **Cobra:** literal: enquanto durar, você não troca de peça. **Toma:** volta ao último posto que lhe deu e fica lá, até ordem nova.
- **Numa ferramenta**, no lugar dos dois: obedece: na obra aberta, dá até 3 blocos sozinho enquanto você viaja, uma vez por obra; mas só repete o que viu, sem capricho.
- **Quem mais quer:** quem teme mago. **Num lugar:** feitiço não pega no lugar; em troca, nem o de cura. **Devolve-se:** o posto que ele guardava.

### O núcleo do boi-de-cerro (`boi-de-cerro`, essência de peso)
- **Sinal:** anda na prateleira até encostar na parede.
- **Ligado.** Cabeça Dura: parado desde o turno passado e sem ninguém nas costas (sem flanco), o primeiro golpe de perto de cada rodada fere um oitavo a menos.
- **Ativo.** Arranca (o turno inteiro): até 5 casas em linha reta; quem está no caminho vai ao chão, os seus também, e quem for prensado contra parede, gente ou beira leva metade do seu golpe médio. Se não prensar ninguém, você fica aberto até o fim da rodada seguinte.
- **O que o desfaz:** sair da linha; haste firmada; pelas costas; essência de vento.
- **Quer** pedra: um bloco de picareta (coleta de metal) ou de derrubar muro. **Cobra:** não volta atrás: na luta não recua; no trato, preço dito é preço fechado. **Toma:** abre a parede de onde você dorme: o dono cobra o conserto, e por uma noite entra quem quiser.
- **Numa ferramenta**, no lugar dos dois: o oco responde: uma vez por mês, diante de uma parede de mina, ruína ou serra, sabe se há galeria ou veio atrás.
- **Quem mais quer:** sitiadores e mestres de mina. **Num lugar:** cerco não fecha: há sempre uma saída nova na rocha; em troca, parede racha: −15% da madeira, para escora. **Devolve-se:** pedreira, de frente para a rocha.

### O núcleo da garça-velha (`garça-velha`, essência de tempo)
- **Sinal:** pinga para cima.
- **Ligado.** O Que Houve: um bloco parado num lugar, e você vê o que se passou ali numa hora dos últimos 7 dias; uma vez por lugar por mês, e quem estava lá sente um frio.
- **Ativo.** Desdiz (sem ação, no fim da rodada): o MAIOR dano único que um corpo à sua escolha levou nesta rodada, com a ferida que abriu, não houve (voltam pouco mais de dois quintos do PV; três quintos na Única, sete décimos na Lendária; do que veio de feitiço, sopro ou outro poder volta só um quinto disso, três décimos na Lendária; na Épica, do que veio de tiro volta um décimo a menos, e o que o feitiço acendeu continua a arder). Quem caiu dele levanta. O golpe que o deu volta a ter o uso que gastou.
- **O que o desfaz:** muitos golpes pequenos em vez de um grande; essência de sorte o trava.
- **Quer** espera: um bloco inteiro de dia, acordado, sem fazer nada, ao pé de água. **Cobra:** tudo lhe chega tarde: cada prazo seu (encomenda, missão, caixa) tem um dia a menos. **Toma:** o que se fez volta: a obra aberta perde 3 blocos; sem obra, a noite dormida não conta.
- **Numa ferramenta**, no lugar dos dois: uma vez por mês, uma peça gasta volta à durabilidade do dia em que nasceu, com os feitos que tem.
- **Quem mais quer:** juízes, viúvas e quem cometeu um erro só. **Num lugar:** trato, venda e jura do dia se desfazem até a noite, sem dano; em troca, nada anda depressa: obra de fora e colheita levam um décimo a mais. **Devolve-se:** água limpa e parada, na alvorada.

### O núcleo da serpe-do-lodo (`serpe-do-lodo`, essência de vazio)
- **Sinal:** a vela benta não pega perto dele.
- **Ligado.** Boca de Lodo: poção de cura, bênção e encanto a até 2 casas não fazem efeito em ninguém, seu ou deles.
- **Ativo.** Papo Cheio: por 2 rodadas, todo feitiço lançado a até 4 casas (3 na Épica) cai na peça e não acontece, e o longo que ia sair ali perto cai na hora de sair; na Épica, cada um lhe custa 8% do PV; o longo é grande demais para a boca, e custa ainda, em PV, metade do que faria a você; o preço do papo nunca derruba (deixa 1 de PV). No fim, o seu próximo golpe leva +5% por feitiço engolido, até +15%; com cinco no papo, ela estoura: um sexto do seu PV máximo (e esse pode derrubar), e o uso do dia acabou.
- **O longo no papo.** O feitiço longo cai no papo no começo ou na saída: o que já canalizava quando a peça abriu a boca é engolido na hora de sair, se quem o lança está ao alcance. A conta e o estouro são os mesmos pelas duas portas, e o engolido no começo não conta de novo. O longo custa a mais, em PV, metade do que faria a quem engole (no começo ou na saída), e a tela diz quanto enquanto o outro canaliza: o total que sai do PV, com a segunda voz se houver, e nunca mais do que o PV que há menos 1 (o papo não derruba o dono; o Engole do golem, sem PV, recusa).
- **O que a Boca de Lodo bebe.** A bênção (a bênção, o escudo, a guarda, o círculo-santo) e o encanto (todo feitiço que sai de peça, runa ou pedra) que chegariam a até 2 casas dela, seus ou deles; o longo, também na saída. Das poções, só a que cura: o elixir de fúria, o antídoto, a Mana, a guarda e os da bancada passam. Dos escudos, só o que se chama escudo ou guarda: a muralha de luz e as outras proteções passam. Quando quem é do mesmo lado sabe do ligado, a linha da ordem que ele beberia diz isso.
- **O que o desfaz:** aço; fartá-la de feitiço miúdo; essência de elo a cala.
- **Quer** encanto: dar-lhe um escrito, um encantado ou duas poções. **Cobra:** amuleto e foco dos seus dormem a menos de 3 casas de você. **Toma:** come: a melhor peça encantada do lugar onde você dorme apaga por 30 dias, e o dono sabe quem estava lá.
- **Numa ferramenta**, no lugar dos dois: prova a peça: diz se é encantada, maldita ou limpa; e come uma maldição por estação.
- **Quem mais quer:** o rei vizinho dos magos; e os magos, para que ninguém o tenha. **Num lugar:** a terra ruim limpa: maldição e morto andante somem de um ermo vizinho por estação; em troca, água benta não nasce ali; mago e encantador vão embora. **Devolve-se:** a lama que a criou.

### O núcleo do Bolor (`bolor`, essência de podridão)
- **Sinal:** o pão ao lado mofa em desenho.
- **Ligado.** Nada se Joga Fora: comida estragada, carniça e erva murcha valem como boas para você, e só para você.
- **Ativo.** Canteiro: uma casa a até 4 floresce por 2 rodadas; quem está nela ou entra não recebe cura nenhuma, de qualquer lado, é comido pelo mofo (pouco mais de metade do seu golpe médio por rodada) e testa a resistência ou fica lento.
- **O que o desfaz:** fogo limpa a casa; vento a empurra uma casa para lá.
- **Quer** doente: um bloco à cabeceira de um doente ou envenenado que não seja você. **Cobra:** curandeiro não o recebe, e cão e criança se afastam (−6 no pedido manso). **Toma:** entra na casa de um doente do lugar: ele acorda são, e um são acorda doente.
- **Numa ferramenta**, no lugar dos dois: faz do estrago matéria: no canto da oficina, comida estragada vira 1 de erva Comum, até 5 por mês.
- **Quem mais quer:** benzedeiras, e quem envenena poço. **Num lugar:** a peste não passa dos muros; em troca, ferida demora o dobro a fechar. **Devolve-se:** a cabeceira de quem vai morrer.

### O núcleo da Fiandeira Cega (`fiandeira`, essência de silêncio)
- **Sinal:** o martelo bate ao lado dele e não faz eco.
- **Ligado.** Fio na Porta: até 3 fios, um bloco cada, em porta, baú ou caixa; você sabe na hora qual foi aberto, esteja onde estiver.
- **Ativo.** Rodada Muda (três ações na Épica, duas na Única, uma na Lendária, e 6 de fôlego na Épica, 4 da Única para cima; na Épica, também 8% do PV): até o fim da rodada seguinte ninguém no campo lança, ordena, grita ou se rende, você também; e nenhum golpe pode ser guardado por outro.
- **O que o desfaz:** quem só bate não perde nada; essência de som a rasga.
- **Quer** boca fechada: um dia inteiro sem falar com ninguém (sem fala, venda nem ordem). **Cobra:** o primeiro pedido do dia não é ouvido (−8). **Toma:** um dia sem voz para você; e alguém do lugar amanhece enrolado e vivo no celeiro.
- **Numa ferramenta**, no lugar dos dois: tece: 1 bloco e 1 de couro viram uma rede que prende uma vez (1 turno); até 2 por semana.
- **Quem mais quer:** espiões, e casas com testemunha para calar. **Num lugar:** o que se diz ali não sai; em troca, nem entra: notícia de fora chega dez dias depois. **Devolve-se:** o canto mais fundo de uma gruta.

## 7. Fora da luta
- **Acontece sozinho:** o faro do lobisomem (+5 no rastro), a brasa do elemental (o acampamento sem escuro), a vista do grifo (ninguém o surpreende a céu aberto), o sono do vampiro, a peça da hidra que amanhece inteira, o que a harpia ouve ao chegar, a jura do cavaleiro (`jura PEÇA PESSOA`), a obra perdida que devolve a matéria (ferramenta de hidra), um bloco da noite na bancada sem dar sono (ferramenta de vampiro), a metade a mais de prazo da encomenda que ele jura, e a falha que pesa em dobro na lembrança de quem pediu (ferramenta de cavaleiro). Com fome: a mão da fé não pega em quem leva o núcleo do necromante, e o curandeiro fecha a porta a quem leva o do bolor.
- **Pede-se com `usa PEÇA [ALVO]`:** necromante e garça-velha (uma vez por mês), lobisomem, grifo. Na ferramenta: serpe, garça-velha, bolor, golem (até 3 blocos numa obra, estando você longe dela), necromante, lobisomem, grifo, espectro, serpe do lodo, dragão da serra, fiandeira.
- **Regra de cena, na mão do Mestre** (o motor não a rola, e a tela diz "na cena, o Mestre julga"): os ligados do espectro (quem está atrás da porta), da múmia (a maldição de quem furta) e da fiandeira (os três fios), e o que o do gigante ergue (o motor não conta peso); as ferramentas de verme, dragão das grutas, basilisco, gigante, múmia, elemental, harpia e boi; e o que um lugar dá ou cobra sem ser número.

## 8. Como narrar
- O sinal primeiro, o nome depois. Dizer a mosca que não pousa, a vela que se inclina, o pão que some; "é o núcleo da serpe" só com a página escrita ou da boca de alguém.
- O núcleo nunca fala por aviso de sistema. Não dizer "grau": dizer quieto, inquieto, com fome, à beira, calado.
- A véspera do toma se mostra em cena (o cão que rosna, a peça quente na bainha), e dá tempo de fazer alguma coisa. O toma tem vítima com nome, e a vítima lembra.
- Com fome ela pede para ser usada outra vez: contar isso como tentação, não como prêmio. Força a mais, só dizer de quem está na lista dos que batem mais (capítulo 4). Nos que perdem, o que se vê é a peça pedindo e o braço pagando: a mão que pesa, o passo que falta, o frio onde o ligado calou.
- Quem compra diz o que fará; o que fez volta por notícia, meses depois, na boca de outro.
- Devolver não rende nada na hora. Não prometer. O que volta, volta uma vez, sem aviso.
