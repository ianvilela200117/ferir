# SÓ O MESTRE · área 3: monstros, chefes e núcleos
O jogador NÃO lê. Uma virada por vez, com três pistas de fontes diferentes; a primeira pode ser mal lida. O que já está no save manda. Liga ao tronco (`../SO_O_MESTRE.md`): o núcleo não morre, continua querendo.

## 1. O CALENDÁRIO da entrada (o único dado que o programador tira daqui)
Dias depois do Dia 432. Um a cada 12 dias ou mais; nunca dois no mesmo ermo em 28. Texto do evento com `(segredo do Mestre)` na frente.
```python
CALENDARIO = [   # (dias, tipo, chave, lugar, quem conta o sinal e onde)
 (6,   'espécie', 'rói-ferro',            'grutas_do_vento',          'o mineiro que desce do posto, em Ribeira da Névoa: faltam pregos'),
 (18,  'espécie', 'gralha-sineira',       'charneca_dos_sinos',       'um pastor em Pedra Velha: três notas, sem igreja'),
 (30,  'espécie', 'mutuca',               'brejo_do_ferro',           'é verão: o gado de Ribeira da Névoa virado para o mesmo lado (fora do verão, espera)'),
 (42,  'núcleo',  'rival',                None,                       'a seção 7, número 2: quem dormiu na mesma pousada que ele acordou fraco'),
 (54,  'chefe',   'come-ferro',           'matagal_de_vale_do_corvo', 'os lavradores da capital: faltam relhas. Quem já viu o rói-ferro pensa que é outro'),
 (66,  'espécie', 'chama-nome',           'charneca_dos_sinos',       'uma viúva em Várzea Brava: o marido a chamou, e está enterrado'),
 (78,  'chefe',   'mao-leve',             'ruinas_da_garca',          'Várzea da Névoa: sumiu a melhor peça da banca, e ficou a pior'),
 (90,  'espécie', 'raposa-de-duas-tocas', 'matagal_de_vale_do_corvo', 'uma feirante na capital: o rastro acaba no limpo'),
 (102, 'chefe',   'coroa-rasa',           'bosque_do_urso',           'Ponte da Cruz: a matilha deixou o menino fugir, e veio atrás'),
 (114, 'espécie', 'trança-de-ratos',      'brejo_do_ferro',           'o moleiro de Ribeira da Névoa: os ratos levam e não comem'),
 (126, 'chefe',   'sineiro',              'charneca_dos_sinos',       'Souto Negro: o sino tocou duas, e a terceira foi um uivo'),
 (138, 'espécie', 'cava-fundo',           'penhascos_das_aguas',      'um carreteiro na Ribeira do Lobo: a roda afundou no seco'),
 (150, 'chefe',   'segura-teto',          'mina_da_nevoa',            'Pinhal do Ferro: alguém bate lá dentro, três e dois'),
 (162, 'espécie', 'apaga-lume',           'grutas_do_vento',          'um garimpeiro em Castro Branco: a tocha se inclinou'),
 (174, 'espécie', 'cervo-do-musgo',       'bosque_do_urso',           'ninguém conta: broto novo em pegada velha, visto por quem colhe'),
 (186, 'chefe',   'trovao-manco',         'baldios_de_pinhal_do_ferro', 'Pinhal do Ferro: o raio caiu no mesmo morro pela terceira vez'),
 (198, 'chefe',   'bolor',                'souto_das_aguas',          'Várzea da Névoa: o doente sarou, e a porta amanheceu mofada'),
 (210, 'espécie', 'poça-espelho',         'ruinas_da_garca',          'sala do nível 1 ou 2 SEM peça escondida; é guardiã, não fauna'),
 (222, 'chefe',   'rescaldo',             'penhascos_das_aguas',      'a primeira neve (o Dia 638 em diante): ferreiros com medo de apagar a forja'),
 (234, 'chefe',   'mae-do-brejo',         'brejo_do_ferro',           'pescadores de Ribeira da Névoa: de manhã ela não morde'),
 (246, 'chefe',   'mestre-ontem',         'ruinas_da_garca',          'um saqueador: ontem de noite foi igual a anteontem'),
 (258, 'espécie', 'boi-de-cerro',         'penhascos_das_aguas',      'a sentinela da Ribeira do Lobo: pedra lascada à altura do peito'),
 (270, 'chefe',   'fiel',                 'ruinas_do_urso',           'um bandido que saiu vivo e sem arma, com vergonha'),
 (282, 'espécie', 'garça-velha',          'brejo_do_ferro',           'um pescador: a gota subiu'),
 (294, 'chefe',   'viuva',                'penhascos_das_aguas',      'mineiros da Ribeira do Lobo: grita ao pôr do sol, e espera'),
 (306, 'chefe',   'fiandeira',            'grutas_do_vento',          'mineiros velhos de Castro Branco: pararam de ouvir tecer, e ninguém dormiu'),
 (318, 'chefe',   'credor',               'ermida_verde',             'só com a área 12 no ar: um homem que empresta sem juro'),
 (None,'espécie', 'serpe-do-lodo',        'brejo_do_ferro',           'por causa: a seção 5'),
 (None,'espécie', 'andeja',               None,                       'por causa: a seção 6'),
]
```
- O rói-ferro é o primeiro de propósito: fala com um ferreiro sem explicar nada, e prepara o Come-Ferro.
- Quem está na masmorra (Segura-Teto, Mestre Ontem, Fiel, Mão-Leve) acorda antes, se alguém desce lá.
- Se o jogador está longe, a fila não o persegue: o sinal vira notícia, e o bicho nasce na mesma.
- Conferir antes de soltar: o lugar existe, o teto não tem a espécie, não há saída de caça aberta ali. Não mexer em Taskar, na encomenda nem na toca do Souto.

## 2. O contador do despertar (`mundo.oculto['despertar']`, 0 a 100): uma tabela só para a área
Por que há tantos agora: não apareceram, **acordaram**. O que dorme na serra puxa o calor de tudo. Quem junta três motivos no caderno percebe que todos perderam alguma coisa desde o mesmo inverno.
| o que se faz | soma |
|---|---|
| peça com núcleo nasce, de qualquer mão: Épica, Única, Lendária, Mítica | 1, 2, 5, 15 (de chefe com nome, +1) |
| `toma` disparado; santuário queima um núcleo | 1 |
| `desfaz` no estudo (ele grita ao acabar) | 2 |
| matar chefe com nome: até a categoria 3; 4 ou mais | 1; 2 |
| enganar; núcleo dado a um lugar | 0 |
| aliar; curar | −1; −2 |
| acordo 2 numa peça | −1 |
| devolver: Épico, Único, Lendário | −2, −4, −10 |

Até 15 por ano vindos do mundo sem o jogador; o resto é dele. Sinais por degrau no tronco. Aos 40, uma vez, os núcleos de Belogar falam a mesma palavra na mesma noite. Aliados e curados não lutam contra a Fome da Serra: na hora dela, ficam entre ela e as casas.

## 3. O que as espécies escondem
- **Chama-nome.** Não imita: repete o último chamado de quem morreu sozinho no ermo. Por isso só sabe nome. Uma voz que chama Ferroem pelo nome é de alguém que morreu chamando por ele: usar no máximo uma vez, com nome que o save já tenha. **Uma vez em dez a voz é de gente viva e perdida** (viajante sem nome no livro, nunca um nomeado): quem calou ouve a notícia do corpo em 3 dias. O Mestre não diz que era a mesma noite; deixa ele fazer a conta.
- **Poça-espelho.** Guarda o último rosto que copiou. Quem a derrota sem a ferir (a cópia se desfaz com sal, ou o copiado sai) vê, um instante, quem esteve ali antes. Nas Ruínas da Garça: um homem novo, com avental de forja e um embrulho debaixo do braço. É o aprendiz de Urka, com a matriz. Pista 1 de 3 da terceira virada; ele pode entender mal (um ladrão comum). Vale só se o fio ainda não passou dali.
- **Garça-velha.** O que ela deixa na margem não é lixo: é o que alguém deu por perdido para sempre. A quem a poupa três estações seguidas, ela devolve uma coisa que foi de Ferroem ou da casa dele e que o save registra como perdida. Se não há nada, nada: nunca inventar.
- **Cervo-do-musgo.** Leva sempre a um lugar onde algo morreu e voltou a brotar. No Bosque do Urso, a um forno de barro anão tomado de raiz: a marca na boca do forno é a mesma da crônica de 544. Pista para Grundar, só isso.
- **Boi-de-cerro.** Não racha a pedra por burrice: bate onde ouve oco. Há galeria anã atrás da maior parte das paredes que ele escolhe. A primeira que se abre no save é a que a área 13 marcar.
- **Rói-ferro.** O que sobra na barriga dele, uma vez só no mundo, é uma lasca que ele não conseguiu comer. A área 1 ou a 4 diz de que; o Mestre só diz que está inteira e fria.
- **Gigante.** Ele perde de propósito quando a aposta é por comida ou por gente. Não conta por quê.
- **O desmentido.** Quem ensina errado (seção 3 do desenho) nunca erra de um jeito que mata: erra a fraqueza, nunca o sinal de perigo. O primeiro mentiroso é um caçador que o jogador trate mal ou engane num preço; se não houver, ninguém mente.

## 4. A virada de cada chefe
| K | O que se pensa | O que é | As três pistas |
|---|---|---|---|
| come-ferro | porco enfeitiçado | comeu escória de uma forja onde se fundiu um núcleo às escondidas: a lasca ainda QUER. A oficina é de Vale do Corvo: escolher entre as que já forjaram um Épico, pelo que o save disser (nunca acusar quem o save inocenta) | só come ferro forjado, nunca minério; o esterco dele é morno; a lasca tirada pela fateixa puxa, devagar, para a rua da oficina |
| mao-leve | ladra | no fundo do ninho há uma peça velha, com uma marca de ferreiro que Ferroem conhece de casa (pista 1 do fio: a marca de Urka em mão ruim), boa e nova demais para ser dele | ela só rouba peça boa; Várzea da Névoa ri de quem não foi roubado; a marca |
| coroa-rasa | aro de armadilha | é coleira de festa: foi criado em casa nobre, em Várzea Brava, por gente dos Terigar, e solto quando mordeu | o aro tem fecho, não mola; ele não ataca quem assobia; alguém da casa paga para não o matarem |
| sineiro | uma fera, morta por Drastum no Dia 55 | o lobo é do SINO, não do homem: a Charneca teve sino rachado enterrado sem bênção, e quem o ouve com culpa vira. Morto um, em 90 dias é outro: quem mais ganhou com a morte. Só o badalo afinado acaba com isso | já morreu uma vez e voltou; as mãos em carne viva puxam corda; o novo começa a acordar cansado |
| segura-teto | guarda tesouro | o mestre que o mandou segurar está do outro lado de um desabamento antigo, e o golem o ouve bater até hoje. O que bate já não é ele | bate sempre três e dois; os velhos de Pinhal do Ferro não descem; a parede bate de volta |
| trovao-manco | ave de tempestade | o ferro na asa é ponta de lança de Grundar, com selo do rei da serra. Alguém de lá caça bicho com núcleo, fora de casa e calado | aço que ninguém de Belogar faz; o selo; os anões mudam de assunto |
| bolor | mata doente | foi curandeiro na peste de 1166, em Ribeira do Lobo. Comeu a febre de tanta gente que a carne esqueceu a forma. Ainda sabe o nome dos que perdeu | deixa a porta fechada ao sair; murmura uma lista; a lista bate com as lápides |
| mae-do-brejo | monstro do brejo | a nascente ruim corre para Ribeira da Névoa. Ela bebe o veneno antes da cidade. O ovo não choca porque ela é mãe envenenada | só fica tonta de manhã; a cidade adoece quando ela falta um dia; o fundo da nascente tem ferro antigo, trabalhado |
| mestre-ontem | necromante | a noite repetida é aquela em que o povoado acabou (a origem guardada das Ruínas da Garça; o ano é o de lá). A filha dele ficou atrás de uma porta trancada, e a chave estava com ele. Na noite, ele nunca chega a tempo. O outro necromante, nas Ruínas do Urso, foi aprendiz dele e o acha fraco | um morto pequeno que nunca sai do quarto; a mão dele, que procura no bolso; a fechadura sem chave |
| viuva | serpe brava | o par morreu pela mão de Nynena, e o núcleo está na peça Rara dela. É público que Nynena a tem; ninguém somou as duas coisas. Curar de verdade é devolver o que sobrou dele. Nynena guarda também o Martelo do Lobo: aqui há uma troca possível, e uma briga | ataca quem leva serpe; ronda a estrada quando Nynena passa; a trompa só a acalma por três tardes |
| fiel | guarda a porta de um tesouro | a armadura está vazia há séculos: é o juramento que anda. Ele guarda a porta para DENTRO: quem a fechou queria que nada saísse, e mentiu a ele sobre isso | os riscos na porta são do lado de lá; saúda quem sai, não quem entra; a casa a quem jurou jura que não lhe deu ordem |
| rescaldo | dragão atacando a vila | viu, filhote, a noite em que se forjou o Bordão. É a única testemunha viva fora de Grundar. Curado, conta uma frase só: "a mãe não estava morta quando a puseram no fogo". Diz isso uma vez | ele olha a bigorna, não o ouro; tem medo de martelo grande; os anões querem-no vivo e calado |
| credor | vampiro rico | é cobrador da Casa-Mãe de Quitânia; deve ao Selo a vida que tem. Quitar a conta dele é a primeira vez que alguém mexe na dívida de lá (tronco, 4) | a letra dos contratos não é dele; paga juros na lua nova; o selo do papel fala baixo |
| fiandeira | aranha que guarda a gruta | a fenda é por onde a magia vaza para cá desde que uma torre-poço de Orvália rachou (tronco, 2). A seda dela é o único remendo. Morta, a maré em Castro Branco dobra. A chapa segura; se tiver essência de vazio ou de elo, segura para sempre | o zumbido some onde há teia nova; o encanto falha mais perto da gruta nos dias em que alguém cortou seda; quem vem de Orvália comprar a seda pergunta pela fenda antes do preço |

**O que cala nas telas**
- Texto de evento, de notícia e de `historia` da peça nunca diz a coluna "o que é". A frase do caderno em `@motivo` é a do arquivo público; a segunda metade só entra depois de vista em cena (`caderno.py escreve`).
- O Sineiro: a pessoa é escolhida por `sorte_fixa` entre gente viva sem laço de primeiro grau com o jogador, em Souto Negro, Pedra Velha ou Várzea Brava; fica em `mundo.oculto['chefe/sineiro'].quem`. Nunca a família dele.
- O segundo necromante (o aprendiz) não tem nome público, nem conta entre os quatorze.

**O que vem aos 90 dias de uma morte.** segura-teto: o que batia sai com a água (um cavaleiro da cova de categoria 3, com a voz do mestre). · mae-do-brejo: o filhote nasce vendo quem a matou, e cresce uma categoria por ano. · fiel: o que estava atrás da porta é um espectro com o rosto do senhor da casa a quem ele jurou. · rescaldo: a Fome da Serra acorda 60 dias mais cedo (`dorme_ate`), uma vez só. · credor: o cobrador que chega traz a conta dos avós de alguém que o jogador estima. · sineiro: outro lobo, como acima.

## 5. A serpe-do-lodo e as torres
Não é espécie: é uma serpe comum que bebeu da maré mágica quando a torre-poço rachou. Nasce no Brejo do Ferro (o ermo passa a perigo 3 no mesmo evento) **quando uma destas coisas acontece**: o despertar chega a 20; a área 12 abre Orvália; ou 200 dias depois da entrada, se nada disso veio.
Sinais, nesta ordem, um a cada 10 dias: a água benta do santuário mais perto nasce fraca; um amuleto apaga; um mago da torre pede escolta e não diz para quê. O mago sabe o que é, e tem vergonha: é a prova de que a magia do reino dele vaza.
Morta, o que ela comeu volta ao ar: por 7 dias, feitiço em Belogar sai mais barato e mais torto. Entregue viva a Orvália, a torre se conserta, e a magia de Belogar começa a minguar em silêncio. Ninguém avisa. É escolha que se descobre um ano depois.

## 6. A andeja e a Fome da Serra
Ela não vaga: dá a volta na serra desde 398, sem nunca chegar perto do Covil dos Sinos. É a única criatura mais velha que o dragão, e o sal que deixa é o que mantém os mortos de Souto Alto deitados. Matá-la, ou desviá-la da volta, levanta os mortos ao longo da rota no inverno seguinte (`f03` ganha um passo).
Nasce no despertar 20 (é o primeiro sinal do tronco, "bicho migrando") ou no Dia 432 + 300. A rota: Penhascos das Águas, a estrada da Ribeira do Lobo, Pinhal do Ferro, a serra de novo. Conferir as estradas no grafo antes de gravar.
Se o jogador subir: nas costas dela há uma casa de sal, vazia, com duas camas. Uma é de criança anã. Não explicar.
A oferta para ela virar para a terra do vizinho vem de quem quer a coroa (a área 12 escolhe a casa). Aceitar funciona. O vizinho não esquece, e ela também não: passa pela casa do jogador no ano seguinte.

## 7. Os núcleos
**Os três da entrada** (`sorte_fixa`; o 1 e o 3 no dia da entrada, calados; o 2, no dia do calendário):
1. **O núcleo do espectro, Épico, solto e bruto,** numa sala do nível 3 das Ruínas da Garça (`ruinas_da_garca_*`, categoria 3), nunca em sala com peça escondida. Está ali há anos: já calou. Serve a estudo: é o jeito barato de aprender a regra. Não conta para o predador (masmorra).
2. **Um rival vivo de nível 60 ou mais, fora de Vale do Corvo, com arma Épica dele próprio forjada com núcleo de vampiro:** como peça existente não ganha campo, nasce uma NOVA (`item nasce`, sem prata; a velha fica guardada com ele). Não escolher Nynena, Vesanado nem Taskar. Está no grau 2 e não sabe o que ela quer. Em 10 a 20 dias a notícia: gente que dorme na mesma pousada que ele acorda fraca. Ele procura quem arranque. Ferroem tem mão 4: ainda não pode, e saber disso é o convite a chegar a 5; pode indicar Simão (mão 6), que o detesta.
3. **A serpe dos Penhascos das Águas** (já existe): marcada para trazer núcleo certo, com o sinal contado por um caçador na Ribeira do Lobo. Nada nasce; é só a notícia.
Se o save já não tiver um destes como está aqui, pular e dizer na saída da entrada.

**O que a vontade esconde.** O `quer` da tabela é o que o bicho pede; não é o que ele perdeu. No acordo 2, a peça diz uma frase, uma vez, em sonho. Seis bastam para montar a verdade, vindas de peças diferentes:
- dragão da serra: "não é a prata. É o barulho dela, parecido com escama de mãe."
- cavaleiro da cova: "jurei a um rei debaixo da serra, e ele me vendeu o irmão."
- golem: "a última ordem foi: não abra. Quem deu não voltou."
- múmia: "a oferta era para quem foi tirado, não para quem tirou."
- hidra: "corta de novo. Da primeira vez, em 544, ninguém perguntou se doía."
- harpia: repete uma frase do selo de Quitânia, com a voz dele, sem saber de quem é.
Regra: uma por capítulo; a primeira o jogador deve entender mal.

**Louorina e o caderno dele.** A crônica diz que em 1179 ele foi o primeiro. Quem fizer o terceiro corte (`desfaz`) duas vezes, em espécies diferentes, acha no segundo o mesmo gesto descrito numa margem velha: Louorina o copiou de anões que pararam por juramento. Pista para Grundar, nunca prova.
A Resposta (`contra_nucleo`) é o que os anões juraram usar no lugar do núcleo. Um anão velho que a vir numa peça de Ferroem fica em silêncio e pergunta quem lhe ensinou.

**Encaixes no que está vivo** (só se a cena pedir)
- A seca de Pedra Verde (f09, f20): o núcleo do verme do brejo dado ao poço a encerra de vez. A estrada alagada fecha metade do comércio dela com Castro do Sal, que já está em guerra. Paz para um, aperto para outro.
- O lobisomem da Charneca dos Sinos: se chegar à Épica, o núcleo dele devolvido no mato, de noite, cura quem ele mordeu. Com o Sineiro (seção 4), vale o que o save já fez dele.
- Os dois necromantes: cada um quer o núcleo do outro. Vender um a quem o vende ao outro faz um só, pior (dois ativos).
- O coração da Fome da Serra (Lendário): forjado, soma 5 e mais 20. Devolvido não há a quem. Dado ao Covil dos Sinos junto com o Bordão, é um dos três fins do tronco.
- O selo falante de Quitânia é um núcleo no acordo 2 que ficou sem dono. É o único que sabe os cinco destinos e pediu o quinto. Ninguém lhe disse.
- O fio e o casulo: o núcleo da Fiandeira posto em peça tira da fenda o último remendo que a carne dela ainda dava. Dado às Grutas do Vento, segura a fenda como a chapa. É a única que o "dar a um lugar" conserta por inteiro.
- O núcleo do Bolor, no acordo 2, diz nomes: os da lista dele. Um deles pode ser de alguém da família de quem o leva.

## 8. Como narrar
Sinal primeiro, nome depois: dizer a gota que sobe, não "garça-velha". O nome só com a página escrita, ou da boca de alguém da terra. Na quebra, contar o corpo do bicho (a carne que não fecha, a asa que pesa), nunca o traço. O que está "?" na tela fica "?" na boca do Mestre.
Nenhum chefe é mau de graça, e nenhum fala bonito: o motivo aparece num gesto (a mão que procura no bolso, o focinho encostado na brasa). Quem mata ouve a coisa boa primeiro e a ruim depois, sem sermão; matar também é resposta certa, às vezes a única.
O núcleo nunca fala por aviso: é o cão que rosna, a vela que inclina, o pão que some. O `toma` tem sempre véspera e sempre vítima com nome, e nunca tira a vida de alguém com nome sem dado e sem véspera dupla. Não dizer "grau": dizer inquieto, com fome, calado.
