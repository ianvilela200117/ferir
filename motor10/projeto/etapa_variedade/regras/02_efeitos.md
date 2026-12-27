# OS EFEITOS NOVOS DAS PEÇAS E AS PEÇAS QUE CONVERSAM (área 2, parte 1)

Código: `reacoes.py` (a porta única da área e tudo o que é fora da luta), `efeitos_var.py` (os 21 efeitos na luta), `combina_var.py` (as conversas na luta). Números e textos: `tabelas_efeitos_var.py`. Prova: `provas_reacoes.py` (e `provas_reacoes.py mede` para a força).
Só vale em mundo com o marco da variedade e em luta com `S['var']`. Vale igual para o jogador, para os companheiros, para a gente do mundo e para o inimigo.

## 1. As leis

1. Um efeito novo entra na peça pelas portas de sempre: a forja, o tesouro novo, o enxerto. Força fraca abre na Comum, normal na Incomum, forte na Épica, apelão na Lendária. A peça que a história já tem não muda.
2. Todo efeito tem um defeito e uma resposta, e os dois são de verdade: contra quem sabe a resposta, a Conta Aberta, a Sombra de Pé e o Feitiço que Pensa caem de uns 23 a 35 pontos (2.000 lutas no duelo e, na Conta e na Sombra, também em um contra três) para uns 5: o que vale um efeito fraco. O Feitiço que Pensa é arma de DUELO: entre dois magos vale um apelão inteiro; sozinho contra três não salva ninguém (o mago quase nunca ganha essa luta, com ele ou sem ele), e em três contra três rende uns 9.
3. A peça do outro mostra um SINAL, nunca o nome: "o escudo dele estala: ?". Usou uma vez à vista, a mesa passa a dizer o nome, e o caderno do jogador ganha a página.
4. A resposta fica em "?" na peça até alguém a usar à vista do jogador (ou alguém a contar).
5. Duas peças certas no mesmo corpo CONVERSAM (§4). Uma conversa por corpo e por luta.
6. Desarmado, caído, calado ou sem a peça, o efeito cala com ela. Quem perde a peça perde o que ela guardava.
7. O que se chama no próprio turno, à palavra, não gasta ação, salvo quando a linha diz "1 ação".

## 2. As ordens na luta

`NOME: chamar EFEITO [em ALVO]` · `NOME: chamar cai por você: só o mortal | qualquer grande | nunca` (o mesmo com `prende o aço` e `passa por baixo`) · `NOME: apagar sombra em ALVO` · `NOME: apagar feitiço` · `NOME: apagar tocha` · `NOME: juntar CONVERSA` · `NOME: chamar espelho em ALVO`.
A mesa mostra, desde a parada de abertura, TUDO o que ele traz e pode chamar: o que cabe agora, com a ordem escrita; o que não cabe, com o porquê; os que valem sozinhos com escolha (`: nunca`, `: sempre`) ficam no fim, no `também:`, com o que vale agora ("vale sozinho: qualquer golpe grande; ou `: mortal`"), porque calá-los não é conselho; o que se chama e não coube em cima vai para o `também:` com o que faz em poucas palavras e o preço; e, na abertura, os que não se chamam (Lê na Ferida, Arpéu, Come o Nome, Nada Gruda), para ele saber que os tem. As conversas de que ele tem a página aparecem todas. Ordem que não cabe é recusada com o mesmo porquê, e nada rola.
Desenhar a tela nunca muda a luta nem gasta dado: o que se desfaz (a peça que quebrou, a arma que saiu da couraça) desfaz-se no golpe, no turno e no fim da rodada, nunca na pergunta.

## 3. Os vinte e quatro

G é o golpe médio de quem tem a peça contra aquele alvo. "Usos" vazio: sempre que couber.

### Arma

| efeito | força | usos | o que faz | o defeito | a resposta |
|---|---|---|---|---|---|
| **Lê na Ferida** | normal |  | cada golpe que fere mostra UMA coisa que o alvo escondia (técnica, elixir, efeito de peça, feitiço; na ordem do que ele usaria primeiro). Enquanto ele não a gasta, o lado do dono bate nele com +1 no acerto por coisa lida (até +3). Quando ele a usar pela primeira vez, isso lhe tira 1 ação, e o +1 se acaba | a lâmina clareia: o dono não pega ninguém de surpresa com ela na mão | gastar o trunfo antes de ser ferido; quem não esconde nada não perde nada |
| **Arpéu** | normal |  | o golpe que fere põe `ancorado` 3 turnos no alvo (um por vez), preso ao dono a 2 casas (12 no arco e na besta). Enquanto dura, no turno dele o dono puxa o ancorado 1 casa, de graça (e nessa rodada o acerta melhor: +8), e voador puxado desce | a corrente tem duas pontas: o dono também não recua nem salta; o que é maior que ele é que o puxa | `soltar`: 1 ação do preso, que leva um filete de 1/3 de G por 2 rodadas; derrubar o dono |
| **Golpe Guardado** | forte | luta | chamado a primeira vez, o golpe que acerta não fere: fica na lâmina, até 3. Chamado de novo, o próximo que acerta leva junto todos os guardados, valendo o dobro em quem os teria levado, e o valor simples em qualquer outro. Um ciclo por luta | a lâmina carregada brilha e pesa: todos veem quantos há; se o dono cai ou larga a arma, metade cai nele | desarmar, derrubar, ou obrigá-lo a soltar no lacaio |
| **Dose que Espera** | forte | luta | cada golpe que fere deixa uma dose dormindo no alvo (até 3; cada uma 0,8 de G). Não dói. Chamada pelo dono no turno dele, acordam todas. Fora da luta duram 3 noites, e a palavra as acorda no mesmo lugar, a qualquer distância | se o dono cai, morrem com ele; e fogo no alvo as estoura antes da hora (reação `estoura`), cegando quem está colado | antídoto e sal tiram todas; quem não tem vida não as leva |
| **Come o Nome** | forte | luta | derrubado pelo dono alguém com nome ou um chefe, a peça come UMA coisa que ele sabia lutar (a de menor porte que o dono não tem) e a empresta, 4 usos por luta, até comer outro nome | a cada 28 dias sem nome novo ela come uma página do caderno do dono, a mais velha: aquilo volta a ser "?" | deixá-la com fome; tirá-la dele: o que ela comeu não obedece à mão seguinte |

### Armadura

| efeito | força | usos | o que faz | o defeito | a resposta |
|---|---|---|---|---|---|
| **Passa por Baixo** | normal |  | uma vez por rodada, quem erra o dono de perto o deixa andar 1 casa sem golpe livre, até para o outro lado dele; tendo passado, o próximo golpe do dono nesse inimigo tem +6 no acerto, o das costas | quem passa larga o que guardava: o aliado de trás fica descoberto | lama, água, corredor cheio e `preso` o seguram; quem não erra não o deixa passar |
| **Prende o Aço** | normal | luta | uma vez por luta, a arma de perto que feriu o dono com um golpe grande (mais de 1/5 do PV dele) fica presa na peça: o inimigo gasta 1 ação para arrancá-la, ou a larga e luta com o que tiver. `chamar prende o aço: sempre / grande / nunca` (não gasta ação) | enquanto está presa, o dono não sai do lugar: estão os dois amarrados | dente e garra não prendem; o fogo solta na hora; ter outra arma no cinto |
| **Nada Gruda** | forte |  | no fim de cada rodada, depois de morderem uma vez, caem do dono todo estado e todo filete: preso, exposto, gelado, sangue, fogo, veneno | o que é bom também cai: bênção, casca, elixir de luta e postura de feitiço duram uma rodada nele | bater muito na mesma rodada em que se põe o estado; golpe limpo |
| **Tocha Viva** | forte |  | o dono se acende, sem gastar ação. A casa dele, a do lado e cada casa que ele deixa queimam até o fim da rodada seguinte: quem entra nela ou acaba a rodada ali, amigo também, perde na hora 6,5% do PV máximo (nunca mais que um golpe médio do dono), leva outro tanto num filete de 1 rodada e é TOCADO por fogo. Ninguém o agarra; teia e raiz nele se queimam | ele perde 2,5% por rodada; apagar custa 1 ação | água, chuva e distância; empurrá-lo para junto dos dele |

### Escudo

| efeito | força | usos | o que faz | o defeito | a resposta |
|---|---|---|---|---|---|
| **Compasso** | normal | luta, 1 ação | duas vezes por luta, o dono marca o compasso no escudo: os seus a até 3 casas que ainda não agiram nesta rodada agem já, antes de qualquer inimigo, e com +6 no acerto e +40% de dano nela, e ele também; com `em NOME`, esse vai primeiro | na rodada seguinte, os que ele apressou agem por último; e ouve-se longe: na masmorra, alarme +1; no ermo, a chance de bicho dobra no bloco seguinte | agir antes do dono; quem está `calado` ou longe não acompanha; derrubá-lo |
| **Guarda-Trovão** | normal | 1 ação | cada golpe aparado carrega o escudo (até 3). Chamado em alguém colado: 0,5 de G por carga, e TOCA raio; se a reação não faz o salto, metade salta para um vizinho dele que vista metal | carregado, chama raio: o feitiço de raio que pega o dono fere 25% a mais por carga; encharcado, a carga cai nele: a ordem é recusada e diz quanto cairia em quem, e só vale com `assim mesmo` no fim | não bater no escudo: agarrar, atirar, dar a volta; jogar água |
| **Cai por Você** | forte | luta | o golpe que derrubaria o dono, ou que lhe tiraria 40% do PV, dá no escudo e não fere. UMA vez por luta, TRÊS na vida da peça. `chamar cai por você: só o mortal / qualquer grande / nunca` (não gasta ação) | cada vez tira da peça 1/3 da durabilidade máxima, e o braço dormente custa ao dono 1 ação; na terceira o efeito morre, e só reforçar a peça com matéria nova o acorda | muitos golpes pequenos; feitiço que não é golpe; gastar o escudo antes |
| **Conta Aberta** | apelão | luta | uma vez por luta o dono abre a conta: por 3 rodadas, golpe e feitiço não o ferem, só se escrevem no escudo, cada um com o nome de quem deu. No fim, UM TERÇO da conta cai nele de uma vez. O que foi escrito por quem já caiu, fugiu ou se rendeu está pago; e o golpe dele que fere risca tudo o que aquele inimigo escreveu | a conta não olha armadura, e o salvamento de 1 PV não a segura; e enquanto ela está aberta, o golpe dele em quem não lhe deve nada (não bateu nem tentou, nesta rodada e na passada) vale 20% | parar de bater e recuar três rodadas; escrever e sair vivo do alcance dele; fogo e sangue seguem valendo |

### Amuleto e foco

| efeito | força | usos | o que faz | o defeito | a resposta |
|---|---|---|---|---|---|
| **Punhado de Casa** | fraco |  | leva terra de um lugar escolhido. Com ele, dormir no chão descansa como cama | pede terra nova a cada 28 dias, colhida lá; e quem foge de uma luta a derrama: cala até encher de novo | roubar a terra, ou não deixar voltar para buscá-la |
| **Boca Costurada** | normal | semana | uma vez a cada 7 dias, na fala: a pessoa conta uma verdade que calava (o segredo dela), porque sabe que dali não sai. O dono fica com ela escrita, e não a pode repetir | repetiu (o Mestre o declara, `reacoes.py trinca IID`): a peça trinca, sem efeito até consertar, e a pessoa sabe na hora | quem não tem segredo não tem o que dar; quem odeia o dono recusa |
| **Palavra de Peso** | normal | mês | uma vez a cada 28 dias, a palavra dada com a mão no amuleto vale como penhor: leva-se fiado até o preço do próprio amuleto. Nasce uma dívida com dia certo | enquanto a dívida corre, nenhuma loja compra o amuleto. Passou o dia, ele é do credor, onde quer que esteja (na mão de outro, no chão, na prateleira), e quem quebrou leva o mau nome na praça | credor que já foi enganado não aceita; roubá-lo não cobra a dívida, cobra do ladrão |
| **Risca o Feitiço** | normal | luta | uma vez por luta, sem gastar ação, o dono risca um feitiço que já viu lançar (nesta luta, ou escrito no caderno): ninguém mais o lança até o fim, de lado nenhum; o que estava no ar com esse nome acaba, e o inimigo que já o tinha lançado perde 2 ações | risca também para o dono e os dele, até a cura | saber mais de um feitiço; esconder o melhor até a hora |
| **Sombra de Pé** | apelão | dia, 1 ação | uma vez por dia, a sombra do dono se levanta ao lado dele, e do turno seguinte em diante dá quatro golpes por turno dele, com a arma dele, 8/10 do dano e sem os efeitos da peça (cinco, se há mais de um inimigo ao alcance). Dura 5 turnos | desfeita antes do prazo, ele fica sem sombra até o amanhecer: −3 de Firmeza, e gente que repara nisso se benze | `apagar sombra em NOME`: 1 ação de quem está a 1 casa (ou um tiro), sem dado; golpe de área que o pega a desfaz; no escuro sem luz ela não vem |
| **Troca de Casa** | forte | luta, 1 ação | duas vezes por luta, o dono e outra pessoa a até 4 casas trocam de lugar. Aliado aceita; inimigo resiste (peça contra Firmeza) e, trocado, chega tonto: perde 1 ação e fica aberto até o fim da rodada seguinte. Quem estava preso ou agarrado sai livre; quem agarrava fica com o que chegou | o dono vai parar no meio deles; e se o inimigo resiste, o uso se perde | quem está `ancorado` ou `enraizado`, ou é maior, não troca (reação `nao_sai`) |
| **Água Passada** | forte | luta, 1 ação | duas vezes por luta, tira de um corpo (o dono ou um aliado a 3 casas) todo estado ruim e todo filete, e os entrega a um inimigo a 3 casas, com o prazo que restava | se o inimigo resiste (peça contra Firmeza), tudo vai para o dono, não para quem o tinha | não encher de males quem está ao lado do foco; Nada Gruda |
| **Feitiço que Pensa** | apelão | luta | uma vez por luta, um feitiço de dano de grau 1 ou 2 que o dono lança não acaba: fica numa casa, vivo; leva uma rodada a abrir os olhos, e daí, no começo de cada uma, sai de novo, inteiro, sem Mana e com a mira afiada (+16) e mordendo três décimos a mais, no corpo mais perto DELE, até a sexta rodada. É arma de duelo de magos: contra três, ou no meio de muita gente, rende pouco | escolhe o mais perto, amigo ou não; só o dono ele não toca; e morto antes da hora, fere quem o fez (12% do PV) | `apagar feitiço`: um golpe nele (Defesa 12 + 4 × categoria do foco) ou um contra-feitiço o mata; afastar-se e deixá-lo com os deles |

### Ferramenta

| efeito | força | o que faz | o defeito | a resposta |
|---|---|---|---|---|
| **Mão Emprestada** | forte | ao abrir a obra com outro ferreiro junto e de acordo, UM efeito de uma ferramenta de forja dele vale na sua obra, à sua escolha; e, por 28 dias, o mais forte da sua vale na próxima obra dele | a peça sai com os dois sinetes, e o outro aprende o que viu entrar no fogo: a página da matéria e da liga | ferreiro sozinho, ou brigado com todos, não a usa; quem deu a mão pode contar o segredo |
| **Enxerto** | forte | uma vez a cada 28 dias, 3 blocos: desmancha uma peça de luta e passa UM efeito dela, sorteado entre os que cabem, para outra do mesmo tipo que ainda tenha lugar. Cada peça recebe um enxerto na vida | a que recebe herda o que a outra era: maldição, lembrança, dono antigo que a reconhece. Não serve de doadora: peça com núcleo, Única ou acima | essências opostas (a da matéria de uma e do efeito da outra): não pega, e as duas se perdem |
| **Mão Errada** | forte | um em cada seis blocos que passam traz, no lugar do que se buscava, UMA unidade de matéria de nome da região, que chega como "?" (no máximo uma a cada 7 dias) | o bloco não traz o que se foi buscar: na encomenda com pressa, atrapalha | Golpe Certo e veio de nome já aberto a calam |

Notas de aplicação:
- **Come o Nome**: na mão de outro, o que ela comeu não obedece. A fome conta do último nome; a página mais velha do caderno some, e aquilo volta a ser "?".
- **Dose que Espera** fora da luta: o ferido leva as doses para casa. Até a terceira noite, `reacoes.py dose PID` as acorda, a qualquer distância. É crime de forca onde há lei.
- **Cai por Você**: na terceira vez o efeito dorme. Reforçar a peça com matéria nova o acorda.
- **Palavra de Peso**: a prata sai da bolsa do credor. No dia seguinte ao prazo, o amuleto é dele, a praça sabe, e quem quebrou a palavra não acha outro credor por 28 dias. No 28º dia volta a ter crédito.
- **Enxerto**: as duas peças passam por três blocos de oficina. A que recebe herda a maldição, a lembrança e o dono antigo.
- **Mão Emprestada**: a peça sai com dois sinetes. Quem emprestou aprende a matéria que viu entrar no fogo.

## 4. As conversas

Com as duas peças vestidas e o gatilho dado:
- quem não sabe de nada vê o sinal, com "?" (nada acende);
- na segunda vez que o gatilho acontece, a conversa acende sozinha, uma vez, e a página vai para o caderno;
- com a página, só acende se ele mandar: `juntar`, antes do gatilho ou no turno dele;
- viu outro fazer duas vezes, aprende. Ferreiro, capitão e caçador de nível 20 para cima sabem uma página cada um, e a contam a quem lhes fez favor (`reacoes.py pergunta PID`).
Enquanto acesa, os efeitos marcados com * dormem.

| conversa | as peças | quando acende | o que faz | o troco | a resposta |
|---|---|---|---|---|---|
| **Ferro em Brasa** (forte) | Brasa + Devolve* | alguém o golpeia de perto enquanto há um inimigo ardendo pelo seu fogo | o que o Devolve tiraria queima quem bateu: a maior parte na hora, e mais num filete de fogo por 2 rodadas; e TOCA fogo: pode reagir | você brilha: fica marcado enquanto houver fogo seu aceso | bater molhado ou de longe; chuva |
| **Laço de Fogo** (forte) | Arpéu + Tocha Viva | você está aceso e puxa quem o Arpéu prendeu | a corrente arde: enquanto você estiver aceso, o ancorado conta como dentro do seu fogo, esteja onde estiver, e a corrente ainda abre nele um filete seu (11% do PV máximo, 2 rodadas), e soltar-se lhe custa 2 ações, não 1 (a segunda sai do turno seguinte) | o fogo corre nos dois sentidos: você perde 3,5% por rodada, não 2,5%, e não pode se apagar enquanto ele estiver preso | água e chuva; bater em quem está aceso; chegar a um aliado que o solte |
| **Sede Antiga** (forte) | Vampira* + Sangria | um inimigo sangra por dois filetes seus | no fim da rodada você cura três vezes a parte da Vampira sobre TUDO o que os seus filetes tiraram, a qualquer distância (no teto da cura do dia) | o golpe não cura mais; rodada em que ninguém sangra, você perde 1 de fôlego | atar, cauterizar, gelar o ferido; quem não tem sangue |
| **Bate-Estaca** (normal) | Segundo Golpe + Derruba | o seu golpe corpo a corpo fere quem está no chão | a estaca entra (fere de novo, 4/10 do seu golpe médio) e prega o alvo: preso 1 turno (ferro), no chão; ele não levanta sem um aliado que o solte | a arma fica fincada: você também fica preso 1 turno | Firme; um aliado colado; quem ataca você parado, de longe |
| **A Resposta do Ferro** (normal) | Segundo Golpe + Devolve* | você leva dois golpes de perto na mesma rodada | quatro vezes o que a armadura devolveria fica GUARDADO na arma (até três golpes médios seus) e sai inteiro no próximo Segundo Golpe que acertar; gastos os Segundos Golpes da luta, sai pela metade no próximo golpe que acertar | enquanto guarda, quem bate em você não leva nada; acabou a luta com ele guardado, a arma perde 3 de durabilidade | não bater de perto; aparar e sair do alcance com a arma dele carregada |
| **O Nome que Corre** (normal) | Medo + Temível* | um inimigo foge da luta com medo de você | no fim da rodada, os do lado dele a até 4 casas têm mais uma fonte de medo (a CD do Medo da arma, e mais 14); quem fugir corre e CONTA | os seus colados em você também testam, contra 4 a menos. E a notícia nasce com o seu nome: 30 dias, na praça dali, jeito duro +2 e jeito manso -2 | gente calada ou cega; chefe de moral firme; morto-vivo |
| **A Mão que Poupa** (normal) | Fio Manso + Coragem* | você derruba alguém e ele fica vivo | todo inimigo ACUADO se rende na hora, todo abalado fica acuado, e quem ainda não tremeu tem de aguentar o Medo ali mesmo (só gente) | quem você derruba nesta luta fica vivo e firme: não dá para acabar com ninguém; cada um deles sabe o seu rosto, e um volta | bicho e morto não se rendem; o líder de pé os segura firmes |
| **Espelho Fundo** (forte) | Refletora* + Guarda Mágica* | um feitiço que fere o acerta | ele só fere pela metade: a outra metade fica no escudo por 3 rodadas. `chamar espelho em NOME` (1 ação) devolve metade do que ficou, em quem você quiser | com ele dentro, nada o protege de magia; golpe crítico em você, ou o fim do prazo, e ele estoura em VOCÊ (metade) | mandar primeiro um feitiço fraco; bater no escudo |
| **Rastro Quente** (forte) | Arrancada* + Ceifadora | você derruba alguém, ou deixa alguém abaixo de 6/10 da Vida, e há outro a até 3 casas | a Ceifadora bate no outro (uma vez por ferido, e a cada queda), com metade de dano a mais; se ele está longe, o pé vai até lá antes, até 3 casas, de graça e sem golpe livre | quando o pé anda, você sai da linha: aberto (-4 na Defesa) até o fim da rodada seguinte, e quem você guardava fica só | fila funda, chão ruim, alguém fincado no caminho |
| **O Nó dos Dois** (forte) | Atar + Firmeza | o Atar enche e ata um lançador | enquanto o nó dura, o feitiço dele que tem alvo só sai contra VOCÊ (a Mana dele fica, a ação vai), e a voz partida em duas fere você só com 40% da força | o nó é dos dois: nesses turnos você não lança, não bebe poção e cura de magia não o alcança | desfazer; feitiço de área; esperar 2 turnos |
| **Lanterna de Caça** (forte) | Luz + Caçadora | você fere no escuro uma presa do tipo da Caçadora | ela fica marcada 3 turnos, e enquanto a luz está nela o seu golpe a fere com +80% (somado aos outros bônus da peça, no mesmo teto); se foge marcada, a luz segue com ela no mundo: por 3 dias, +6 no rastro naquele ermo | nesses 3 dias quem é visto primeiro é você: não surpreende ninguém | sombra; a toca funda; água corrente |
| **Carne de Bigorna** (normal) | Regenera* + Robusta | no fim da rodada você tem dois males ao mesmo tempo (filete, veneno, gelado, lento, pesado, encharcado) | a Regenera passa a dar só metade, e só com mal para fechar: a cada fim de rodada ela fecha até TRÊS males (o veneno, depois o filete mais forte, depois um estado) | sem mal nenhum, nenhum PV volta; e o corpo cobra depois: +1 de fome ao fim da luta | golpe grande e limpo, sem mal nenhum |
| **Nada se Perde** (normal) | Poupa-Ferro + Recobro | você fecha a quinta obra de metal com as duas na mão | cada obra de metal, boa ou perdida, de matéria até a Épica, deixa 1 raspa da matéria principal na caixa de limalha; 5 raspas da mesma categoria, 1 bloco: viram 1 matéria, do nome que mais aparece nelas | a caixa guarda o NOME de tudo o que você já forjou: numa revista, a matéria proibida está lá | roubar a caixa, ou fazê-la falar |
| **Feita para Um** (normal) | Sinete + Mão de Medida | você ajusta sob medida uma peça que já levou o seu sinete | a peça passa a conhecer o dono: na mão de outro, o último efeito dela dorme; e marca nenhuma se falsifica nela: quem a examina lê de quem é e quem a fez | não se revende: vale metade em qualquer loja; e o que ela fizer na mão dele é seu também, na boca do povo | o herdeiro do dono a acorda com 1 bloco de oficina |
| **Teima da Pedra** (normal) | Insistência + Olho do Veio | três blocos seguidos falham no mesmo dia, no mesmo lugar | a pedra mostra o que esconde: o nome de UM material dali, mesmo que ninguém o conheça, ou a certeza de que não há nenhum | -5 de durabilidade, e o barulho chama: a chance de bicho dobra no bloco seguinte | uma vez por lugar; quem ouviu a batida também vem ver |
| **Penhor de Segredo** (normal) | Boca Costurada + Palavra de Peso | você leva fiado pela Palavra de Peso com um segredo guardado na Boca Costurada | o segredo entra no lugar do amuleto: venceu o dia sem pagar, a dívida morre, o amuleto fica, e o credor passa a saber o segredo | no mesmo dia o dono do segredo sabe quem o vendeu (inimigo, com motivo), e a boca trinca | quem já sabe aquele segredo não o aceita; o dono dele pode pagar a sua dívida antes, e aí deve-se a ele |

## 5. O que a peça mostra

`python3 reacoes.py ver IID` diz, para a peça do jogador: o nome, o que faz, o que cobra (é aqui que se avisa o preço, antes do comando que o paga: a dose acordada é forca onde há lei, o nome raspado só volta por outra pessoa, a Mítica usada se sabe em todos os reinos), e "O que a cala: ?" até ele o ver. Para a peça do outro: o sinal e "?", até haver página.
Na mesa entram, quando há: a dose que dorme e até quando, o fiado e o dia, a terra que secou, a fome da peça, o segredo guardado, a caixa de limalha.

## 6. O mundo usa também

- O inimigo joga cada efeito pela regra dele: o senhor da guerra abre a conta no primeiro sangue; o mago velho risca a cura do grupo; o capitão adianta os arqueiros. E joga a resposta: gente de moral firme para de bater em quem abriu a conta, apaga a sombra, tira o preso da corrente.
- **As peças chegam aos poucos.** Depois das duas primeiras notícias da etapa, uma peça nova por vez, com 7 dias ou mais entre uma e outra (depois de postas todas, só a bigorna, a cada 14) e sempre pela fila das novidades: ora na mão de quem a procura (paga do bolso dele), ora na loja, saída da bigorna de um ferreiro do mundo de mão boa. O ferreiro gasta o metal da loja, a loja paga com a prata que tem, e o que a peça sai valendo é a Lei do Valor quem diz: Incomum, ou Rara na mão de mestre. A praça ouve que há uma peça estranha, nunca o que ela faz.
- Fora da luta, na virada do dia: o ferreiro enxerta arma de defunto ou peça quebrada, chama o rival para uma obra só; quem está sem prata e tem a Palavra de Peso leva fiado de mercador, nobre ou senhor; a peça faminta come o que o dono dela sabia. A virada da área custa até 10 ms por dia, e até 60 ms no dia da primeira obra de ferreiro de cada comando (a conta do ofício, feita uma vez). Cada coisa dessas vira notícia de praça.
- O barulho do Compasso e da Teima da Pedra dobra a chance de bicho no bloco seguinte naquele ermo; na masmorra, sobe o alarme.

## 7. Como narrar

- Primeiro o corpo e a coisa, depois o nome, e o nome só se ele já o sabe. "O golpe acerta em cheio e não faz ferida nenhuma. A lâmina fica zunindo." O nome vem quando ele vir soltar.
- O defeito se vê na mesma frase que a força. A Tocha: "o fogo sobe pelas correias, e a pele dele também chia". A Conta: "cada golpe risca uma linha no escudo, e ele olha as linhas".
- A resposta nunca se diz; mostra-se alguém fazendo. "O velho não bate mais. Dá um passo atrás, conta nos dedos, e espera."
- A Sombra de Pé, desfeita, deixa um homem sem sombra ao meio-dia: a gente repara, se benze e sai de perto até o amanhecer.
- A conversa das peças que ele não sabe é um arrepio só, sem explicação: "o fio fica escuro antes de tocar: ?". Não insistir; a segunda vez explica-se sozinha.
- O escudo que morre no lugar dele merece uma linha de luto. Na terceira, um enterro.
- Do Come o Nome não se diz o que a peça comeu com número: diz-se de quem era. "É o corte do Tião, saindo da mão de outro."
- O Compasso é som: quem está longe ouve antes de ver. Bicho também.

