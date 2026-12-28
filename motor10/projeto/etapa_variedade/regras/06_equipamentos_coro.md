# Área 6, parte 3: o coro, os cortes, os conjuntos e o que a roupa diz

Código: `vestes_coro.py` (tabelas em `tabelas_vestes_coro.py`), chamado por `vestes.py`. Provas: `python3 provas_vestes_coro.py` e `python3 provas_vestes_alcance.py` (o que a tabela oferece se alcança, e o que o texto promete acontece); com `longa`, a varredura inteira.

## O coro
A mesma essência em três peças ou mais (contam arma, veste e foco; liga de casa igual vale duas) faz coro, no nível da terceira maior. A oposta no corpo baixa um nível; `baixar ESSÊNCIA` também. Cala pela resposta de cada um. Não soma número a golpe, Defesa nem proteção.
Com mais de um coro, vale o maior; no empate, o escolhido (`vestes.py coro ESSÊNCIA`). O defeito é o `custa` em dobro, cobrado uma vez por pessoa: peça dada não cobra, todas tratadas cobram o simples.
Sabe-se usando na luta ou com um bloco à escuta (`vestes.py escuta`); o que cobra em dobro, quando cobra (na luta, na comida, no dia, na estrada, na conversa). Sem saber, a tela só dá o sinal da terceira peça.
Sem a página, ninguém conta: na fala o número é o mesmo e o motivo é "algo na roupa"; a recusa da mentira e da voz também; e a luta diz o que se viu no coro do outro, sem o nome, a regra nem o preço.
Na luta, a ordem é `chamar coro [NOME [e NOME]]` (ou `coro ...`). Quem não tem as três ouve que nada no que veste responde a isso.

| essência | coro | o que faz | o que cobra | o que cala |
|---|---|---|---|---|
| fogo | Fogo Mandado | o fogo de um corpo em chamas a até 4 casas passa para outro a até 3 casas dele (`chamar coro DE e PARA`) | água ou chuva cala as três pela luta inteira; no escuro, tiro contra você +4 | encharcar o coro; ninguém em chamas, nada a mandar |
| gelo | Chão de Vidro | cada casa que você deixa vira gelo por n+1 rodadas: quem entra nela andando 2 casas ou mais para ali e fica lento | começa a luta com 1 de fôlego a menos (no calor, 2); o golpe de impacto que o acerta tira 2 de durabilidade a mais | fogo na casa derrete; o passo de 1 casa não escorrega; quem voa |
| raio | Fecha o Arco | quem você feriu e um amigo seu fere depois, na mesma rodada, não apara nem dá golpe livre até o fim dela | quem luta colado a você leva um quarto do que o raio lhe tira | não se juntar; alvo com peça de terra |
| terra | O Marco | quem entra numa casa vizinha sua para ali: por você não se passa | anda 1 casa por vez e não foge nunca | salto, voo, tiro; empurrar o Marco 1 casa |
| vento | Carona | ao andar, leva junto um amigo vizinho, à mesma distância, sem golpe livre nele nem em você (`chamar coro NOME`); n vezes | jogado contra parede ou gente, perde 5% do PV por casa que faltou; aparar até 1 menor | preso ou enraizado, um ou outro |
| peso | A Bigorna | o golpe que o acerta e não tira nada (ou menos de 3% do PV) tira 2 de fôlego de quem bateu; 2n vezes | cada dia de estrada cansa 2 a mais | um golpe grande em vez de muitos pequenos; você com metade do fôlego ou menos |
| água | A Cheia | na rodada 4−n, com água por perto ou chuva, o chão a até 3 casas de você enche até o fim da luta: passo 1 e encharcado para quem pisa, menos você | o raio em qualquer um na água alcança você | lutar fora do círculo; o calor seca em 2 rodadas |
| sal | A Roda de Sal | parado, gasta 1 sal e risca a roda (`chamar coro`): sem vida e espírito não entram na sua casa nem nas vizinhas enquanto você não sair | cura e poção rendem metade em você; a ferida arde e cansa 1 a mais | chuva ou vento apaga; qualquer vivo pisa na linha e a abre |
| luz | O Dedo do Sol | uma vez: aponta alguém (`chamar coro NOME`). Até o fim ele fica marcado para todo o seu lado, e você vê uma coisa que ele guarda. Você fica marcado para o lado dele | você não se esconde, e ninguém do seu lado pega de surpresa; mentira sua não passa | névoa; apontar o errado (só há um dedo) |
| sombra | Sombra Comprida | de noite e no escuro, ninguém pega o seu grupo de tocaia | do nascer ao pôr do sol o coro cala; quem fala com você desconfia: 4 abaixo | a luz do dia |
| som | Grito de Obra | uma vez por rodada, fora da vez dele, um amigo que o ouve anda até 2 casas agora, sem golpe livre (`chamar coro NOME`); 2n vezes | nada seu é surpresa; calado na luta, cada peça do coro perde 2 de durabilidade | calar você, ou estar a mais de 6 casas |
| silêncio | Parede Surda | na luta, a até 6 casas de você não há brado nem ordem, dos dois lados | vestido com as três, você não fala: quem o conhece entende o gesto (4 abaixo), o estranho não | lutar a mais de 6 casas de quem as veste |
| vida | Seiva Dividida | passa até 10%×n do seu PV máximo, e só o que falta a ele, a um amigo vizinho (`chamar coro NOME`), caído também: ele se levanta com o que recebeu | você come por dois | você em chamas ou com veneno: a seiva não corre |
| podridão | Ferrugem Vizinha | quem termina 4−n rodadas seguidas a 1 casa de você perde, até o fim da luta, um quarto da proteção no lugar mais grosso do corpo, e a peça lasca | 1 de comida sua estraga a cada dia | sair e voltar zera a conta; peça de sal; a peça Comum não perde |
| tempo | Dia Emprestado | uma vez por luta: um amigo joga outra vez, já (`chamar coro NOME`) | o emprestado volta em dobro: você perde os 2 turnos seguintes | aguentar a rodada e vir em quem ficou devendo |
| sorte | Dobra | dito antes do dado (`chamar coro`): se o próximo golpe acertar, é crítico; se errar, o alvo lhe dá um golpe livre crítico; n vezes | cada dado excelente seu deixa um péssimo à espera | não estar perto quando ele erra; alvo preso ou rendido não aceita aposta |
| passagem | De Mão em Mão | uma vez por rodada, sem ação e sem distância: a sua arma passa à mão de um amigo (`chamar coro NOME`), ou a dele à sua | 1 em 3 vai à mão de quem estiver mais perto, inimigo também | cercar quem recebe; preso ou ancorado, um dos dois |
| espinho | Cerca Viva | ao abrir a luta, planta n+1 casas de sarça entre você e o inimigo: quem pisa fica preso 1 turno, amigo ou não, e a casa se gasta | quem o cura com a mão se fere no mesmo tanto | dar a volta: a sarça se vê; fogo a queima; quem voa |
| vazio | Ar Ralo | a até 3 casas de você, toda magia custa o dobro da Mana, dos dois lados | em você, poção e cura de feitiço não fazem nada | lançar de longe; ferro não tem Mana |
| elo | Linha de Casa | uma pessoa, escolhida de comum acordo (`vestes.py coro elo NOME`): na luta junto dela, se ela fosse cair, você paga um quarto do seu PV máximo e ela fica de pé com 1; uma vez a cada 84÷n dias | o que fere um tira um quarto do mesmo do outro | ligar quem a pessoa não quer; ferir o mais fraco dos dois |
| veneno | Só a Minha Mão | o veneno que corre em quem você fere dobra o prazo | o erro feio envenena os dois mais próximos | quem não tem vida não se envenena |
| sangue | Paga na Veia | antes do golpe, paga 8% do PV máximo (`chamar coro`): aparar e escudo não valem contra ele; n+1 vezes | do 3º dia sem luta em diante, amanhece 10% abaixo a cada dia, até a metade | fazê-lo pagar e recuar |
| fome | Prato Limpo | come a arma de ferro de quem caiu no campo (`chamar coro`): some para sempre; a sua peça mais gasta volta inteira e você recupera (2+n)% do PV por categoria do que comeu | come por três | arma de madeira, com nome próprio ou Lendária não se engole |
| mente | Sonho Trocado | sob o mesmo teto que alguém, n vezes por semana, sonha o que a pessoa mais quer ou teme (`vestes.py coro mente NOME`). Ela sonha uma coisa sua | quem você matou volta: 2 de cansaço por morte de gente | dormir longe; bicho e sem vida não sonham |

## Os cortes
| corte | onde | faz | cobra | vence-se | aprende-se |
|---|---|---|---|---|---|
| Capa de Légua (`legua`) | por cima | a chuva e o frio não cobram no caminho; cobre o tronco e os braços: ninguém vê a peça, a essência nem o brasão debaixo dela | o que ela cobre dorme (essência e coro; a proteção não); largá-la na luta custa a ação | na luta, quem a usa escolhe: a capa, ou o que está debaixo dela | copia-se da rua |
| Avental de Brasa (`avental`) | por cima | diz "este trabalha" sem uma palavra: bem visto na aldeia e em Grundar (+2 na fala); o calor não cobra no caminho | na corte e no quartel é mal visto (-2 na fala) | tirar antes de entrar | copia-se da rua |
| Luva de Fole (`fole`) | braços | forra a mão: o ferro-ouriço se cuida sem gastar a luva de couro; no Lume de Baixo o vidreiro gosta (+3 na fala) | mão grossa: abrir fechadura e desarmar, 2 abaixo | tirar a luva | copia-se da rua |
| Manga de Morder (`morder`) | braços | oferecido o braço (`chamar oferece braço`), o próximo bote de bicho vai nele: metade do dano, e a boca fica presa na manga | enquanto a boca está presa, o bicho e o braço ficam atados (`chamar soltar manga`) | o segundo bicho; a peçonha passa pelo couro | com quem o corta |
| Bota de Prego (`prego`) | pernas | não escorrega nem cai: quem estava de pé continua de pé; a penha não cobra no caminho | ouve-se: escondido 3 abaixo, e não há passo mudo | esperar por ele: ouve-se de longe | copia-se da rua |
| Bota de Feltro (`feltro`) | pernas | o passo não soa: 2 a mais no escondido, e ninguém o pega de tocaia | molhou, vira pedra: na chuva e na água anda 1 casa a menos | água e chuva | com quem o corta |
| Máscara de Bico (`bico`) | cabeça | o ar ruim não cobra no caminho; na luta, a baforada vale metade | não se entende o que diz: fala 3 abaixo | tirar a máscara para falar | com quem o corta |
| Máscara de Fenda (`fenda`) | cabeça | o branco de neve e sal não cobra no caminho, e na luta a luz da peça do outro não o cega | vê por uma risca: quem chega de lado conta como pelas costas | dois contra um | com quem o corta |

- Quatro cortes copiam-se de ver na rua. Os outros quatro (manga, feltro, bico, fenda) sabe-os um ferreiro ou coureiro do mundo cada um, posto na entrada da etapa, de preferência no reino de quem joga; morto o último, na virada da semana outro o sabe. Quem tem a peça na mão, ou o dono dela ao lado, também a copia.
- `vestes.py aprende [CORTE] [de=PID] [servico] [sim]`: sem corte, diz quem ali ensina e, com um ferreiro ou coureiro presente que não lhe queira mal, onde está quem ensina o resto. Com o corte, diz o preço e o tempo e não gasta nada. Com `sim`: 2 blocos pesados de lição, pelo salário de quem ensina por bloco (dentro da jornada dele), de graça se a opinião dele é 1 ou mais, ou `servico`, 2 blocos de trabalho antes, no lugar da prata; quem lhe quer mal (−3) não ensina. Antes de gastar, diz também a mão que o corte pede e a que ele tem. A lição parada retoma de onde ficou, uma conta por corte: começar outra não apaga a primeira.
- `vestes.py corta OBRA CORTE`: antes do primeiro bloco, numa obra de armadura; corte de armadura protege uma categoria abaixo; a peça cobre só a parte do corte; mão 2 no ofício (a lista diz). `corta OBRA nada`, até o primeiro bloco, desfaz. O corte que não se sabe responde como o que não existe, e a lista só diz os que se sabem.
- A peça de por cima não leva efeito nem encanto, na mão de quem for: não nasce com ele, não o sorteia e não o recebe depois. Matéria melhor não a melhora. A obra que já leva núcleo, efeito escolhido, única, segunda matéria ou reforço não aceita esse corte: nada se perde.
- `vestes.py cobre IID|nada`: a peça de por cima. A Capa de Légua põe o tronco e os braços a dormir (essência, coro, brasão); a proteção de baixo segue. `larga capa` na luta custa uma ação. `vestes.py veste` diz, uma linha por corte vestido e uma para a de por cima, o que faz e o que cobra, e o que dorme debaixo dela.
- Manga de Morder: `chamar oferece braço` e `chamar soltar manga`; o bote que ela recebe fere o braço, e não a parte sorteada. Estas ordens e `larga capa` são recusadas na hora, com o porquê e "Nada mudou", a quem não tem a peça ou a tem fora de hora.
- `vestes.py brasao IID CASA|REINO`: diz a conta; com `sim`, grava (um bloco, não se desfaz); só casa nobre de pé ou reino que existe.
- A Farda só se forma em quem é da casa do brasão, ou, no brasão de reino, em guarda, soldado ou capitão no chão dele. Não há crime automático por vestir brasão alheio.
- Sem a página, o coro aparece só quando serve ("as três respondem: ?"), a ordem é `coro`, e toda recusa é a mesma.
- O quadro dos cortes diz só o que o código executa.

## Os conjuntos de gente (vale o primeiro que servir)
Conjunto e fala da roupa só existem em quem usa ao menos uma peça com essência, corte ou brasão (o neutro: sem isso, luta e fala são as de antes, dado por dado).

| conjunto | regra | cobra | cala |
|---|---|---|---|
| O Morto Inteiro (`morto`) | quem vê reconhece as peças de um morto: peça de defunto | na guerra e na estrada é mal visto (-2 na fala) | separar as peças |
| A Farda (`farda`) | capitão, guarda e soldado o tratam como um deles (+2 na fala, na corte e no quartel) | na aldeia o brasão é mal visto (-2 na fala) | cobrir o brasão |
| De Uma Mão Só (`mao`) | encaixam: no fim da rodada, a peça quase rachada toma da mais inteira um décimo da durabilidade, uma vez por luta | a que empresta fica com a falta | separar as peças |
| O Enxoval (`enxoval`) | o que é dado segura: +8 na coragem, e a coragem quebrada não o faz fugir | vender uma: quem deu sabe | tirar uma das três |
| Os Parelhos (`parelhos`) | lado a lado, nenhum dos dois é flanqueado | um cai, o outro fica confuso | separá-los 2 casas |
| Pele da Terra (`ermo`) | os bichos daquele ermo não atacam primeiro: rodeiam e medem | noutro ermo não valem nada | outro ermo |
| O Remendado (`remendado`) | ninguém o acha digno de roubo: ladrão de estrada passa por ele | com uma peça Rara no corpo, nada disso vale | uma peça boa à mostra estraga tudo |

Executados em código: o morto (+2 velado, −3 à luz, a quem o conheceu), a farda (+2 a guarda), o enxoval (não quebra, +8 de coragem; quem deu lembra a venda), os parelhos (sem flanco colados; cai um, o outro fica confuso), o ermo (o bicho não ataca primeiro), o remendado (−2 com mercador e nobre; bando de estrada não o aborda).

## O que a roupa diz
Na fala vale só o maior e o menor sinal, somando de −3 a +3, e com o costume do reino entre −4 e +4; os defeitos que falam (sombra, silêncio, `custa` de fala) entram por fora, com o número. A capa esconde tronco e braços, nunca elmo, arma e bota. Ao chegar, uma linha diz o que a gente olha primeiro, só quando muda.

| lugar | sinal: número |
|---|---|
| Belogar, aldeia e vila | o remendo +1; o avental +2; o couro +1; a placa -2; o elmo fechado -1; o brasão -2 |
| Belogar, corte e quartel | a placa +1; a farda +2; o brasão +1; o avental -2; o remendo -2 |
| Orvália, no alto | a peça que soa e alumia +3; o elo à mostra +2; o metal mudo -2; o silêncio que ela faz -2 |
| Orvália, Lume de Baixo | a luva de fole +3; a máscara +2; a capa sem um furo -2 |
| Quitânia | a peça com nó de autoria +1; as três de uma mão só +2; a peça de graça -1 |
| Quitânia, Penhor da Ribeira | o remendado +2 |
| Grundar | a obra da própria mão +3; o avental queimado +2; a capa limpa -2; a peça sem autor -2 |
| Grundar, túnel e mina | o que se ouve em você +3; só couro no corpo -1; a capa dentro do túnel -2 |
| Ilhas das Marés | a corda +2; o pé no chão +2; o brasão -3; o peso que não nada -3 |
| Guerra e estrada | a sua gente vestida igual +1; a peça de defunto -2 |

## Medidas (robô contra robô; diferença de vitória com o coro, pontos)
Meta: −1 a +5 no duelo, até +9 em cena. Números descidos pela medida: gelo −1 de fôlego (calor −2), Carona aparar −1, A Bigorna tira 2 de fôlego (em vez de `pesado`, que aumentava o golpe de quem batia), Ferrugem Vizinha um quarto da proteção num lugar do corpo (em vez de uma categoria inteira), Dobra um péssimo por dado excelente e o robô só aposta com 75% ou mais.
