# 06 · EQUIPAMENTOS · SÓ O MESTRE
O jogador não lê. O que ele descobre, descobre em cena, com três pistas de fontes diferentes antes de cada virada. Nada aqui dá força acima do teto: muda o que as coisas querem.
**No código** (`tabelas_segredo.py`, bloco `VESTES`): só os papéis, as essências e o nível de quem entra no mundo já com coro (§5), que `vestes.efeitos_entrada` põe; e, em `vestes_coro._reparte`, quem ensina os cortes (`marca.vs_ensina`). **Todo o resto é da mesa**, e o motor não o faz: as três viradas (§2) e os números delas, o que os conjuntos escondem (§3), as vestes (§4), os coros por terra (§6) e o martelo (§7). As chaves `vestes/...` e os ganchos escritos abaixo são sugestão para o Mestre anotar; nenhum código os lê (a vontade da peça de núcleo é da área dos núcleos).

## 1. O que o coro é
- **Nenhuma peça canta sozinha porque cada essência foi uma coisa inteira antes de ser partida em matérias.** Três pedaços bastam para ela se lembrar. O coro é a lembrança; o defeito em dobro é o que ela era antes de haver gente. É por isso que o defeito não se cala, e a regra sim.
- Em Grundar isso é sabido e não é dito. "Aguenta" nasceu como a palavra que se diz a quem está começando a ouvir. As pistas: um velho do turno que tira as luvas antes de dormir "para ela não achar o caminho"; o Livro de Pedra com três linhas sobre "o homem que vestiu a serra"; a Prova, que proíbe a terceira peça e chama a regra de costume.
- **O Bordão da Serra (544) foi pensado como a primeira de três.** As outras duas nunca se fizeram: pararam no juramento. Quem terminasse o trio dava ao núcleo uma boca. Encaixa na forja trancada (tronco §2) e na matriz de Urka: **nunca dizer antes da quarta virada do fio de Ferroem.** Se ele um dia vestir duas peças de terra com núcleo e falar em fazer a terceira, o anão mais velho presente pede, sem explicar, que espere um inverno.

## 2. As três viradas do coro (acontecem com qualquer um)
| virada | quando | o que se vê antes (as pistas) | o que acontece | a saída |
|---|---|---|---|---|
| **A pele aprende** | 91 dias seguidos com o mesmo coro, sem passar 7 noites sem ele | o sinal da essência aparece nele nu (a sombra que falta, a vela que baixa); o cachorro estranha; a frase do `AVISO` volta em sonho | por 28 dias, o defeito SIMPLES fica no corpo mesmo sem as peças; se ele ainda não tem voz (área 9), a oferta de corpo que a área 9 fizer vem dessa essência | 7 noites com a peça no baú, antes; depois, só o tempo, ou um coro da oposta por 7 dias (e brigam: dói) |
| **O acorde** | dois coros de essências OPOSTAS a 1 casa um do outro | os dois sentem o defeito do outro por um instante; o chão, a luz ou o som falham entre eles | se são inimigos ou estranhos: os dois coros se calam, defeito junto, até se afastarem. Se há laço de verdade (afeto 70 ou mais dos dois lados): as duas regras seguem e **os dois defeitos somem** enquanto estão lado a lado | separá-los. Não se conta que laço conserta: deixa-se que ele repare |
| **A peça que escolhe** | coro com um núcleo dentro (área 3 e 4) e o dono faz o que o bicho odiava | a peça do núcleo esquenta, pesa, chora: o `quer` do núcleo | naquela luta o coro vale para o lado que o bicho escolheria: a regra toca o dono também (o Marco o prende, a Cheia o molha). Uma vez, e só depois de dois avisos | cumprir o querer, trocar a peça, devolver o núcleo (o que se devolve, lembra) |
`oculto['vestes/pele/PID'] = {e, desde, avisos}`; o acorde se confere em `luta.fecha_rodada`; a peça que escolhe lê `oculto['peca/IID'].vontade`, e o que ela quer é `QUER.get(nucleo_de)` ou `NUCLEOS[nucleo_de]['quer']` (3).

## 3. O que cada conjunto esconde
- **O Morto Inteiro:** depois de 28 dias, o jogador sabe uma coisa que o morto sabia e ele não (um segredo de `alma.de(E, pid)['segredo']`, contado como lembrança: "você sabe onde fica a chave"). Aos 91, uma pessoa o chama pelo nome do morto e ele responde antes de pensar. Tirar uma peça na cova dele, com o nome dito, encerra: a viúva perdoa e o segredo fica.
- **A Farda:** o primeiro que notar a farda falsa não entrega: cobra. Há sempre um (sorte fixa entre os presentes), e ele também não devia estar ali.
- **De Uma Mão Só:** quem fez as três sente quando uma quebra. Vale para as do jogador: ele acorda sabendo que alguém com obra dele apanhou, não quem. Se o ferreiro das três morre, elas rachariam juntas; o que as segura é alguém ainda dizer o nome dele. É o caminho para Urka: na mão ruim da primeira virada do fio, as três peças têm **duas** mãos, e a terceira não encaixa.
- **O Enxoval:** se um dos três que deu trair, a peça dele é a primeira a falhar. Pista para o traidor da área 14, nunca prova: a fivela que abre sozinha.
- **Os Parelhos:** os dois sonham o mesmo sonho nas noites em que estão longe. Quem tem os parelhos de um casal separado pode ser achado por ele.
- **Pele da Terra:** o ermo cobra: quando o quarto bicho dali morre pela mão dele com o conjunto no corpo, os que pensam mandam um só, desarmado, perguntar até quando.
- **O Remendado:** o cobrador da Casa-Mãe é o único que não passa por ele. Olha o remendo, conta os pontos e anota. Quem conserta três vezes não vende: é bom pagador.

## 4. O que ninguém vê nas vestes
- **Máscara de Bico:** o ar parado de um dos ermos (escolher o que ele menos visita; `oculto['vestes/ar_falso']=LID`) não é ar ruim: é gente que não quer visita e queima erva molhada. Quem entra de cara limpa e respira devagar percebe que não dói.
- **O branco:** nas salinas das Marés, com a Máscara de Fenda e a maré baixa, veem-se telhados. É pista do sétimo porto; não dizer o que são.
- **A serra que escuta:** a do Vento não está caindo. Quem passa em silêncio inteiro (feltro em todos) ouve que ela responde. Degrau 40 do despertar.
- **A moda da corte:** a primeira que nascer em Belogar depois do Dia 500 vem paga por alguém: preço da matéria sobe 20% e é Quitânia que tem o estoque. Um alfaiate da capital sabe quem pagou e tem medo da `farda`.

## 5. Quem já tem coro no mundo (a entrada escolhe; não anunciar)
Três pessoas, pelo papel, por `sorte_fixa(E,'vestes|coro|N')`, nível 25 ou mais; sem candidato, não nasce; nenhuma fala com o jogador antes do passo 7 da fila.
1. **Um guarda de portão ou ponte, terra (`n`=1).** Herdou as três. Não sabe o que tem; diz que o lugar "gosta dele". Não corre há onze anos, e a mulher acha que é preguiça. Serve para o jogador ver o Marco e a cobrança no corpo de outro. Se for longe da ponte, morre na primeira retirada: o jogador pode avisar.
2. **Um capitão de bando, sangue (`n`=1).** Ataca de três em três dias porque precisa, não porque quer. Quem repara nas datas dos assaltos entende. Preso oito dias sem luta, definha e negocia; solto, conta quem lhe vendeu as peças (um ferreiro com pressa: a mão ruim do fio de Ferroem, primeira virada).
3. **Uma curandeira, vida (`n`=2).** Está dando a seiva dela aos feridos da guerra, um por dia, e já não se levanta de manhã. Não conta. Tirar as peças dela salva a mulher e fecha o hospital. É a primeira escolha grande com um coro, e nenhuma resposta é a certa.

## 6. Coros por terra: o que cada reino esconde na roupa
- **Orvália:** os sete mestres vestem, por baixo do que soa, uma peça de vazio cada. Nenhum sabe dos outros. É proibido, e é o que os protege da própria torre. Vê-se numa troca de roupa, num ferido, num varal.
- **Quitânia:** a roupa do Selo é um coro de elo com uma peça só presente; as outras duas estão no corpo de quem deve mais. É por aí que ele sabe onde estão.
- **Grundar:** o rei veste avental na sala do trono. Dizem que é humildade. É para não notarem as mãos.
- **Marés:** na noite de luto do sétimo porto, seis capitães saem com três peças de água e uma vaga vazia no banco. Quem se senta nela sem saber passa por morto daquele porto (O Morto Inteiro sem peça nenhuma).
- **Belogar:** a pena preta do Vale do Corvo não é luto da guerra de agora. Há quem a use desde antes. Perguntar "de quem?" a três velhos dá três nomes que não estão na lista dos caídos: gente dada por sumida (área 14, a volta).

## 7. O martelo que não faz barulho, e o que as ferramentas lembram
- **O martelo do avô de Tomé** (passo 6 da fila). A família conta que o velho era preguiçoso: dormia de dia. Forjava de noite, sem ruído, para gente que a coroa mandara desarmar. Três pistas, de bocas diferentes: um cepo de bigorna gasto pelo lado de dentro do porão; uma velha da vila que chama a preguiça dele de "a nossa sorte"; na `escuta` do martelo, doze palavras que só o dono lê (silêncio 3, feitas quando a peça era outra): uma lista de nomes. Um dos nomes tem neto que hoje cobra imposto. Tomé pode saber, ou não: quem decide é o jogador.
- **O juramento preso no ferro** (cena 3): o mais novo já vendeu a parte dele do moinho, por dívida. Se o juramento for feito, ele começa a sangrar na mesma noite, e vem à oficina pedir que o ferreiro minta por ele. Perdoar é do irmão: só ele solta.
- **A ferramenta de mente que fala** responde a verdade do que VIU, e viu a oficina inteira: também o que o jogador fez nela. Quem a rouba pode perguntar.
- **Encostar as duas contas:** a obra forjada com martelo de sombra não chega à fama, mas chega ao Livro de Pedra: Grundar reconhece o peso da mão. Só se diz se ele perguntar lá, de frente.

## 8. Como o Mestre conta
Um sinal por cena. O jogador nota no corpo de outro antes de sentir no dele. Nunca dizer "seu coro tem um segredo": dizer que o cachorro rosnou. O contador da pele e o acorde não vão à MESA; só `so_mestre`, uma linha, até 120 bytes: `pele: 63/91 terra · acorde possível com PID`.
