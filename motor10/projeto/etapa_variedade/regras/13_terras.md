# 13 · OS LUGARES COM REGRA (terras.py)
*(O número de cada coisa mora em `tabelas_terras.py`. A prova: `provas_terras.py`. Os veios, o teto que cai, mandar alguém e os achados de estrada: `13_veios.md`. As masmorras com passado e a folha: `terras_passado.py`.)*

## A regra
### A lei do aviso
1. **Cada lugar mede uma coisa só**, e a mesma para todos: para ele, para quem ele manda, para a gente do mundo.
2. A conta sobe um degrau por vez: **sinal**, **AVISO**, **golpe**. Nenhum dano, prisão, luta ou morte sai sem o AVISO ter aparecido num comando anterior daquela ida. Quem sai no aviso sai inteiro.
3. **O preparo** segura a conta: cada preparo certo engole uma subida, ou tira 4 do número do teste nos lugares de regra própria. São três por lugar, e nenhum lugar aceita o de outro. A roupa da área 06 que atravessa aquele perigo vale mais um; a ferramenta certa também.
4. **O que o lugar cobra sempre** está na página desde a primeira visita. O preparo não tira isso.
5. No segundo golpe da mesma ida, quem falhou no teste e já estava abaixo de um terço do PV morre ali. Dado o primeiro golpe, a tela diz o nome de quem está nesse ponto: "com o PV que ele tem, o próximo golpe mata".
6. **A chance antes do dado.** Onde um ato dele vai rolar, a tela diz antes a chance, pela mesma conta que rola: `tirar` (por bloco, na boca e em `faz LUGAR`), correr da maré na Areia (de cada faixa antes de descer; voltar agora, com a carga de agora, já na areia), os quatro jeitos de falar com o guarda do Posto, `olha` (na boca), o próximo toque do sino e a descida para buscar, encarar os grupos no Buraco com a lei fechada dele (dita na lei e a cada bloco), escutar a pedra, subir a fenda ou cavar sozinho, a flor do Colo, o nome no último patamar do poço, costurar na Terra Calada, mentir o empate no Campo e as duas respostas do mar que rolam. Os golpes do lugar não são ato dele, e não trazem número. A tela não promete chance que o jogo vai recusar: com o ano cheio, ou com a parte dele já levada pela lei, diz a recusa no lugar. Na Areia o aviso diz: correr agora (`largar`) não fere ninguém, e custa tudo o que se carrega. A conta é a do corpo de agora, e a linha avisa que a fome, o sono e o cansaço do bloco a baixam. Com a luta do lugar aberta não se diz chance; preso fora, só a do ato que ele ainda pode.
7. Três rodadas de luta dentro de um lugar valem um bloco da conta.
8. **Um comando de vários blocos para no aviso.** `masmorra.py descansar 6` na galeria, com o ar no fim, dorme até o AVISO, diz PAROU e quantos blocos restavam. O golpe só pode vir no comando que ele der depois, e um comando nunca dá dois. Vale para o sono, para a caça e para a forja.

### Como se vai
- O ermo com regra: `caca.py sair LUGAR blocos=1 preparo=a,b,c`. O lugar que fica dentro de um ermo: o mesmo, com `recanto=NOME`. As letras são as da página, na ordem dela, e a página diz ao lado de cada uma o que ela gasta (matéria, prata, papel ou bloco). O preparo que pede matéria confere o número e gasta-o na saída, e a tela diz o que gastou; se falta, a tela diz quanto, e aquela letra não vale. O que só se combina com os outros leva 1 bloco. O que já é verdade sem ninguém fazer nada vale sozinho: no Colo, um homem só não fala, e até quatro já são poucos.
- Lá dentro: `terras.py faz LUGAR ATO` (sozinho, `faz LUGAR` diz o que cabe). `caca.py volta` sai. O ato que não teria efeito nenhum (cavar sem ninguém debaixo da neve, buscar sem ninguém no fundo, cruzar sem peso do outro lado) recusa e não gasta bloco.
- `terras.py olha LUGAR`, na boca dele: 1 bloco, aprende o preparo e a resposta, sem risco.
- `terras.py` mostra as páginas que ele tem. O que falta sai "?".
- A Galeria da Vela Curta fica numa masmorra: vai-se com `masmorra.py`. O Fundo do Sino sai do porto: `faz fundo ir com=ID,ID preparo=a,b,c`. Enquanto o barco está por cima do sino, nada mais se faz: `faz fundo subir` volta ao porto (1 bloco). A encruzilhada não se procura.

### Os dezoito
| Lugar | O que mede | O que serve saber | O que se faz |
|---|---|---|---|
| Caldeiras Mansas | o ferro que levam, somado | até 4, três blocos de graça; a picareta conta 2 | `despir` · `vestir` · `forja [N]` |
| Língua Branca | atados ou soltos | atados, um cai e todos seguram, ou caem todos; soltos, cai um | `atar` · `soltar` · `descer` · `entrega` (o corpo que o gelo devolve, à família dele) |
| Colo da Véspera | o barulho | até quatro, em silêncio | `gestos vez\|metade` · `gritar` · `cavar` |
| Mata Andante | o que se tira e o que se deixa | deve-se tudo; quem deve demais deixa um | `plantar` · `deixar` · `enterrar` · `apagar` · `atalho` |
| Galeria da Vela Curta | o ar de cada um | 12 de ar para todos; tocha respira como gente | `preparo a,b,c` · `ventilar` · `arrastar` · `abafar` · `escorar` |
| Terra Calada | o que nele é magia | ferida que a magia fechou há até 10 dias abre; peça amaldiçoada se quebra sem preço | `costurar` · `desfazer` · `quebrar` · `enterrar` · `desenterrar` |
| Areia do Avesso | até onde, e com que peso | só na alvorada e no entardecer; quem larga tudo chega | `ir perto\|meio\|longe\|quarta` · `largar` · `volta` (só já na areia) · `espera` (1 bloco: quem chega fora de hora lê quantos faltam para a maré baixar) |
| Fundo do Sino | quem chama por ele | três toques; o afeto de quem está no barco puxa para cima | `descer` · `puxar` · `buscar` · `subir` |
| Mar Aberto | nada: escolhe | água de sobra, piloto, carga atada | `responde a\|b\|c` |
| Posto do Último Guarda | como se fala com um homem bom | na terceira insistência ele não pergunta mais | `senha` · `verdade` · `enganar` · `pedir` · `render PID` |
| Buraco da Estrela | quem escreveu a primeira lei | três pessoas a ditam; contar em voz alta a quebra; dura 30 dias; cada lei cobra de um jeito (abaixo) | `lei aberta\|quinhão\|fechada` · `dividir` · `palavra` |
| Campo dos Dois Lados | de que lado ele diz que é | de dia não perguntam | `lado a\|b` (só depois da pergunta) · `quem_venceu a\|b\|empate` · `paz` |
| Passo da Outra Margem | se vem alguém no sentido contrário | só cruza quem encontra peso igual vindo de lá | `cruzar` · `esperar` · `murar` |
| Sala da Areia Lenta | o sono de quem entra | um bloco lá é um dia aqui; quem dorme, dorme 30 | `deixar PID` · `buscar PID` · `fundo` |
| Encruzilhada que Falta | onde ele faz falta | ler a placa, e escolher | `colher` · `deixar_ir` · `passar` |
| Abaixo do Terceiro Sino | quantos golpes a pedra aguenta | o primeiro sino toca a três do fim; o terceiro não avisa | `bater` · `escutar` · `largar` · `metade boca\|bancada` |
| Boca do Eco | o que ele larga para subir | cada patamar tira uma coisa; subiu, volta, se nada ficou lá | `descer` · `deixar` · `subir` · `buscar` · com ele no poço, `buscar` basta (o nome de quem segura a corda também serve) · fora: `buscar PESSOA` (diz-lhe o nome) · em cima: `devolver PESSOA [N]` · `vender PESSOA [N]` |
| Casal Sem Dízimo | a quem ele conta | três rastros contam por ele | `calar` · `contar` · `esconder PID` · `trocar BEM N` · depois: `cobrar pena\|paga` |

- **`tirar MATÉRIA`** cabe onde há veio: um bloco de trabalho pesado, o número da categoria, e a conta do lugar anda junto. **De tudo o que os lugares dão, sai uma Lendária por ano**, venha ela da mão dele, da areia, do barco ou de quem ele mandou; com o ano cheio, a tela o diz antes de gastar. A exceção é o Buraco da Estrela: quem o fecha e encara cada grupo que chega leva até **duas** Lendárias ao todo, e elas ocupam a vaga da Lendária do ano (se outro lugar já a encheu, o buraco não dá nenhuma). Matéria de nome que ninguém sabe tirar recusa antes do bloco e do dado.
- **Quem fica para trás** (preso, enterrado, refém, dormindo) aparece na MESA com o dia em que o prazo acaba. `buscar`, `descer`, `cavar`, `deixar` ou `puxar` o tiram, conforme o lugar. Passado o prazo, morre, e a notícia corre.
- **Ele mesmo** nunca fica sem saída. Com raiz no pulso, `faz mata deixar` paga ou `faz mata dormir` espera quem gosta dele. No poço, quem segura a corda faz o teste para se lembrar dele: a pessoa que ficou na boca (o preparo b) ou, sem ela, quem mais lhe quer dos que desceram. Se falha, ele fica lá embaixo até `faz boca buscar`, e essa pessoa desce. Se está sozinho de verdade, é ele quem faz o teste: falhou, sobe e perde o nome por 7 dias.
- **As Caldeiras são forno** até o Único, sem carvão. `forja` arma a bancada; a obra se abre com `oficio.py forjar ... blocos=0`, e anda com `faz caldeiras forja N`. A bigorna alcança o que alcança. Na bancada, todo bloco conta: o de forja, o de sono e o de qualquer outra coisa. Quem dorme lá em cima acorda no AVISO; `faz caldeiras sair` desce a serra (com a bancada armada não há saída de caça para voltar). Cada bloco conta uma vez, e a forja que parou diz só os blocos que a obra ainda pede.
- **Senhor do lugar**: três idas inteiras sem golpe. Vale um preparo a mais, e ele guia os outros.

### O que cada escolha custa
- **O Posto.** `pedir` vale só naquela ida: passa-se dali mesmo, e depois de `caca.py volta` a porta está fechada outra vez (o prazo do posto continua a correr). Com a porta aberta a tela diz por onde se passa (`masmorra.py descer MASMORRA boca=K`, com `com=` para quem veio), e de dentro da ida esse comando desce sem voltar para casa. Os atos que já não servem (`senha`, `verdade`, `enganar`, `pedir`, `render`) saem do menu.
- **Quem o lugar pede vai até ele.** Quem não larga o que faz, ou não tem mão de ermo (criança e aventureiro, nunca), aceita o contrato comum se tem o que um preparo já lido pede (`com:` olho, papel ou povo) ou o olho de uma marca de uma masmorra onde ele já desceu. O contrato é só para lá: a mais lado nenhum, e não serve de coletor de oficina. O limite é dito antes da prata, junto do preço; para onde ele não vai, a recusa não traz preço nenhum. Esse contrato se mostra antes: a primeira chamada diz o preço e o limite sem cobrar; a segunda assina.
- **As três leis do Buraco.** *Aberta*: uma tirada por grupo, a dele também; ninguém lhe deve nada, e a briga é mais rara. *Quinhão*: uma dele e uma de cada grupo, e alguém de cada grupo fica a dever-lhe um favor (memória boa). *Fechada*: é tudo dele enquanto lá estiver; cada grupo que chega o encara, e um teste de Vontade diz se dá meia-volta ou se briga; quem se vai embora guarda raiva. Se ele não está, esperam 3 dias e servem-se. `dividir` quebra a lei.
- **O Terceiro Sino.** Descer é crime em Grundar, uma vez por ida, se ninguém da Bancada responder por ele. A licença são dois moradores de Grundar, que vivam ali e gostem dele (afeto 20). Companheiro trazido de fora não conta. Sem licença, ele tira o que tirar; a tela diz a pena, que espera em cima e começa inteira no dia em que ele sobe ("A pena começa agora: até o Dia N"). **O detido não parte**: nem por estrada, nem de barco, nem para o ermo, nem para uma masmorra. Fala e trabalha onde está, até a pena acabar ou `reinos.py solta`.
- **A Boca do Eco cobra a sério.** Sem *a voz*: não fala preço (nem regateia, nem contrata), o resto pede com as mãos (−8), o feitiço dito não sai, e na luta ninguém lhe ouve a ordem. Sem *a letra*: não lê carta, folha, mapa nem parede, não desenha e não assina contrato. Sem *o calor*: dorme e acorda mais cansado, e começa toda luta gelado (perde a primeira ação). *O nome*: quem mais gostava dele esquece-o, afeto e raiva a zero; e, para quem subiu sozinho, a Mana e as passivas da classe dormem por 7 dias. Acaba antes se alguém que o quer bem (afeto 40) lho diz, fora do lugar e com sossego: `terras.py faz boca buscar PESSOA`, 1 bloco.
- **O que sobe do poço** aparece em `terras.py`, com uma marca que diz de onde veio. Devolvido a quem pertence: memória boa, e a pessoa conta o que sabe. Vendido a mercador, escriba ou senhor: prata, e mais nada. Qualquer outro devolve-lho na mão.
- **O Casal.** `calar` faz prometer a ele e a quem está com ele: quem prometeu não conta. Quem não prometeu pode contar na primeira taverna (uma vez em quatro), e é mais um rastro. `contar`, numa cidade de Belogar: a coroa fica a dever um favor, que se cobra uma vez (`cobrar pena`: a pena dele em Belogar desce um grau; `cobrar paga`: 40 de prata); quem tinha prometido com ele fica sabendo, e não gosta.
- **O Campo.** Tomar um lado é lutar contra o outro, e a tela o diz antes: `lado` só vale para quem foi perguntado (no escuro ou na neblina); se o AVISO ainda não saiu, o primeiro `lado` o dá, e o segundo abre a luta. Quem já lhes contou quem venceu não é perguntado de novo. O lado que ele recusou lembra: na vez seguinte vem na frente, não espera, e traz mais dois. Vencido de novo, esquece.
- **A Areia Lenta.** Quem fica deitado vive um dia em cada seis: a praga e a cura andam seis vezes mais devagar.
- **O mar cobra no cais.** O barril bebido fora da conta paga-se à chegada (6 de prata). A mão que ele deixou na água tem alguém à espera no porto.
- **O risco na parede** (`terras.py risca`) soma 5 na conta de quem ele manda descer ali.
- **Morrer dentro de um lugar** fecha a saída: quem foi junto fica solto, e a tela conta a morte.
- **Palavra a mais** em qualquer comando de `terras.py` recusa, e nada se gasta.

### O Mar Aberto
Rota de até 3 blocos: no máximo um encontro. Mais longa: até dois. O barco para e espera `terras.py responde LETRA`; nada mais anda até lá. Cada resposta diz antes o que custa.

### Como se descobre
Três pistas, nesta ordem: uma **no chão** ou vista da estrada, uma **na boca** de alguém que fala de outra coisa, uma **na mão** de quem voltou. Com a segunda, o lugar entra no caderno como boato; com a terceira, a boca dele se acha. A boca do povo erra o lugar uma vez em quatro, nunca o perigo. Um lugar em aberto por vez, três semanas entre uma pista e outra, e sempre pela fila das novidades. O que ele acha por conta própria não espera fila.

### O mundo também
- No primeiro ano alguém acha dois lugares sem ele, e dá nome à notícia. Ele chega em segundo.
- Uma semana em doze, um a três caçadores, mineiros ou ladinos vão a um lugar aberto, pela mesma conta. Uns trazem, uns viram nome.
- O posto não espera para sempre. O buraco volta a ser pasto. O Campo anda, se alguém lhe disser quem venceu.

## O defeito, e a resposta
O defeito de cada lugar está na página ("cobra sempre"). A resposta de quem está do outro lado também existe: quem segue a companhia usa o lugar contra ela, e o guarda, a neblina e a gente do buraco lutam de verdade. O guarda do posto derruba sozinho um homem de peças Comuns. No Campo, tomar um lado põe um lado em cima dele; não responder põe os dois.

## Como narrar
- **O lugar fala por sinal, não por regra.** A gota demora. A pegada já tem água. Nunca "a conta subiu".
- Um sinal por bloco. O AVISO vem inteiro, com a frase de que sair ainda não custa: é a hora em que ele decide, e ela precisa ser clara.
- Depois do aviso, encurtar. Uma frase, e o que ele faz.
- O golpe é do lugar, não de alguém. Nenhum deles é mau.
- O preparo que funcionou aparece no gesto: o pano que não deixa a chapa bater, a corda que estica e aguenta.
- Quem ficou lá não some da história. A mulher pergunta. A cadeira sobra.
- Não dizer o que há num lugar que ele não conhece, nem que há um lugar. O "?" fica "?".
