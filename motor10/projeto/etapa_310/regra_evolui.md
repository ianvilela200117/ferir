# A regra da TÉCNICA QUE É SÓ DELE (a equipe do Dia 310, a frente EVOLUI): o texto para o livro

O contrato: `projeto/etapa_310/DESENHO_EQUIPE.md`, seção 10. Os números: `tabelas_evolui.py`. O código: `evolui.py`. As provas: `provas_evolui.py` (EV1 a EV20). O pedido do jogador: "cada classe também deve ter habilidades especiais, habilidades únicas"; "habilidades são muito importantes, principalmente no RPG". Aqui a técnica deixa de ser a mesma para todo mundo: ela ganha um jeito que ele escolhe, e duas podem virar uma que ninguém mais tem, com o nome que ele puser.

# (a) O capítulo do `REGRAS.md` (depois do 29.11; o número é o que o Mestre der, aqui 29.12)

### 29.12 A técnica que é só dele: o jeito e a trança

**O JEITO.** Quando uma técnica que se manda fazer chega ao **Adepto**, ela pergunta que jeito ganha: um entre dois, **para a vida toda**. A pergunta abre sozinha no caderno do turno, com número, no fim da luta (ou do treino, ou do turno) em que o grau subiu; no máximo duas abertas ao mesmo tempo, e as outras esperam a vez.

> 4. O Corte de Brasa quer um jeito, e é para a vida toda: a) FUNDO: o fogo que ele deixa vale metade a mais · b) SEGUIDO: se fere, devolve 1 de fôlego (uma vez por turno)

O jogador responde `4b`; o Mestre anota (`turno.py responde "4b"`) e cumpre (`evolui.py cumpre`). O turno não fecha com a escolha respondida e por cumprir. Daí em diante ela sai com o nome inteiro na MESA, nas ORDENS DE AGORA e no registro da luta: "o Corte de Brasa, seguido". A ordem é a de sempre (`fazer corte de brasa em Rui`), e o nome inteiro também é entendido, ou o apelido com o jeito (`fazer tranco, fechado em Rui`). A resposta pode vir em palavras: "ainda não" ou "depois" adia a escolha, sem prender o turno, e a pergunta volta; "não quero o fundo" não grava nada, e o comando pede ao Mestre que diga qual. Os números que a mesa diz são os dele: o preço da poupada já vem com 1 de Mana a menos, e quando o grau sobe a linha traz os números com o jeito dentro ("★ O CORTE DE BRASA, FUNDO, SOBE: Adepto → Perito").

O par sai do que a técnica faz (da linha dela na tabela), e não de uma lista de nomes: a técnica nova já chega com o par dela.

| A técnica que... | a | b |
|---|---|---|
| deixa fogo, sangue, carga nas pernas ou na cabeça, ou estorva o golpe do outro (o Corte de Brasa, o Gancho, a Flecha de Brasa, o Corte Fundo, a Rasteira) | **FUNDO**: isso vale metade a mais (no Perito, 40% de fogo viram 60%; 11 de carga viram 17) | **SEGUIDO**: se fere, devolve 1 de fôlego, uma vez por turno |
| é golpe seco, ou bate e se afasta (o Passo Fantasma, a Estocada Longa, o Empurrão, o Giro do Malho, o Tiro Firme, o Tranco, a Varrida, a Guarda de Ponta) | **SEGUIDO** | **FECHADO**: depois dela, +2 na Defesa até o próximo turno (com a Pele de Ferro ou a guarda vale a maior; o teto de +8 é o mesmo) |
| paga Mana (as Artes grandes) | **CHEIO**: +2 no acerto e 15% a mais de dano (a que não tem dado de dano, só o acerto) | **POUPADO**: custa 1 de Mana a menos (nunca abaixo de 1; a que já custa 1 ganha o SEGUIDO ou o FECHADO no lugar) |

As que dizem outra coisa:

| A técnica | a | b |
|---|---|---|
| a Pele de Ferro | FUNDA: 2 a mais de Defesa (no teto de +8) | SEGUIDA: chegou ao próximo turno sem perder vida, 1 de fôlego volta |
| a Mira Firme | FUNDA: o tiro mirado ganha 2 a mais no acerto | FECHADA: quem mira fica com +2 na Defesa |
| o Golpe de Voto | CHEIO: o voto dá 15% a mais de dano | POUPADO: 1 de Mana a menos |
| o Brado de Guerra | FUNDO: o medo é 2 mais difícil de aguentar | FECHADO |
| a Mão que Estanca | FUNDA: devolve metade a mais de vida, também a quem ela levanta do chão | SEGUIDA: cada vez que ata, 1 de fôlego volta a quem ata |
| o Ferro em Brasa (na luta) | SEGUIDO: 1 de fôlego volta a quem o passa | FECHADO: quem o passa fica com +2 na Defesa |
| o Sopro de Volta | FUNDO: quem se levanta volta com metade a mais de vida | FECHADO: quem dá e quem se levanta ficam com +2 na Defesa |

As que não são de luta (a de fala, a de casa e a de oficina que se mandam fazer) perguntam também, quando têm dois números a crescer, um para cada jeito:

| A técnica | a | b |
|---|---|---|
| a Ameaça Surda | LONGA: o medo que ela deixa dura 1 dia a mais | SECA: +2 no teste da ameaça |
| o Penhor | FIRME: a palavra salva também quem falha por 2 a mais | MANHOSO: a palavra quebrada pesa 2 a menos na lembrança dele |
| a Paciência | CAPRICHOSA: 1 a mais de prumo nas obras do dia | LEVE: a obra que fecha tira 1 a mais de cansaço |
| o Benzimento | FORTE: a coragem e a Firmeza que ele dá valem 1 a mais | LARGO: alcança metade a mais de gente |
| o Risco do Talho | AGUDO: +2 no estudo da peça | FARTO: cada talho abre 1 obra a mais por mês |

(Medido no Adepto, com doze ouvintes da vila: a ameaça seca passa de 69% para 76% no pedido médio e de 45% para 53% no grande; o Penhor firme, de 81% para 87% e de 60% para 68%. Estes números são os do catálogo novo, a frente CATÁLOGO: sem ele, estas cinco não perguntam nada.)

- **Quais não perguntam:** a passiva, a reação, a postura e a acesa (a Roda, a Sanha); o gesto que todo mundo sabe; a que já é trança; e a de fala ou de oficina que só tem um número a crescer (a Língua de Feira, a Voz da Praça, a Têmpera Certa, o Colher o Jeito): não haveria o que escolher.
- **Para sempre, com uma volta atrás na vida:** `evolui.py volta CHAVE com=PID [blocos=N]`: 10 blocos de treino junto de quem tenha a mesma técnica no Mestre, de graça ou pelo preço do ensino dele (29.6). No último bloco o jeito some e a pergunta abre de novo. Não há segunda, com esta nem com outra técnica. Vale também para a técnica que só a classe dá (o Golpe de Voto, o Benzimento): desfazer não é ensinar. Quem esquece a técnica e a aprende de novo recomeça do zero, e no Adepto ela pergunta outra vez.
- **Quem copia** (29.6) leva a técnica **sem o jeito**: o segredo não vai junto. Ela pergunta de novo, a ele, quando chegar ao Adepto na mão dele.
- **A gente do mundo com nome** (o rival, o capitão, o mestre) também tem o jeito dela nas técnicas de luta, do Adepto para cima: sai da semente, é sempre o mesmo para a mesma pessoa, e o jogador o descobre na luta, pelo nome que o registro diz.

**A medida do jeito** (EV14; duelo de iguais de nível 50, no Perito, 400 lutas por casa; pontos de vitória sobre quem não tem a técnica: sem jeito · com o a · com o b). O jeito vale de 0 a uns 10 pontos: menos que um grau, e muda como se joga. A que mais ganha é a Cabeçada funda, contra quem não usa elmo: 13 pontos (2.000 lutas).

| A técnica | sem | a | b | | A técnica | sem | a | b |
|---|---|---|---|---|---|---|---|---|
| o Corte de Brasa | +13 | fundo +16 | seguido +14 | | a Lâmina de Vento | +12 | cheia +20 | poupada +18 |
| o Passo Fantasma | +8 | seguido +18 | fechado +10 | | a Dança das Lâminas | +15 | cheia +21 | poupada +16 |
| a Estocada Longa | +11 | seguida +15 | fechada +16 | | a Lança de Luz | +12 | cheia +20 | poupada +13 |
| o Gancho | +11 | fundo +11 | seguido +15 | | o Martelo que Volta | +10 | cheio +13 | poupado +14 |
| o Empurrão | +9 | seguido +11 | fechado +11 | | o Tiro que Não Erra | +18 | cheio +26 | poupado +19 |
| o Tiro Firme | +8 | seguido +9 | fechado +11 | | o Corte Fundo | +6 | fundo +10 | seguido +8 |
| a Flecha de Brasa | +8 | funda +9 | seguida +11 | | o Tranco de Luta | +13 | seguido +12 | fechado +12 |
| o Brado de Guerra | +6 | fundo +9 | fechado +8 | | a Rasteira | +0 | funda +1 | seguida +1 |

**A TRANÇA.** Duas técnicas que andaram juntas viram **uma, que ninguém mais tem, com o nome que o jogador puser**.

1. **Quando.** As duas no Adepto ou mais, e usadas as duas na mesma luta em **três lutas ganhas de dureza 2 ou mais** (surrar um fraco não ensina nada). O fim da luta conta: "O Corte de Brasa e o Passo Fantasma andaram juntos (2 de 3 lutas ganhas para se trançarem)". Na terceira, a pergunta abre sozinha.
2. **A pergunta** diz o que ela vai fazer, com os números, o preço e o que se perde, e traz dois nomes; o jogador escolhe um, escreve o dele (`turno.py livre 3 "Coice do Trovão"`) ou diz "ainda não". O nome é só de letras, até 5 palavras e 30 letras, e não pode ser o de outra técnica, de um feitiço nem uma palavra das ordens da luta ("sem voto", "sempre"), nem o nome inteiro de outra técnica com o jeito dela ("Corte Fundo Seguido"); "sim" não é nome, e o comando pede um; o artigo que falta o motor põe ("Ventania" é a Ventania), e o "no" de dentro do nome é do nome, e não o alvo (`fazer corte no escuro em guarda 1`). Depois do "ainda não", ela volta com mais 5 lutas, ou quando ele pedir (`evolui.py tranca A B`).
3. **O treino:** 10 blocos (`evolui.py treina [blocos=N]`), dele com ele mesmo, onde estiver. Até o último, as duas seguem como são e o nome ainda se troca (`evolui.py nome "..."`). Quem mudou de ideia larga (`evolui.py larga`): os blocos feitos se perdem, e as duas ficam. Quem esquece uma das duas no meio do treino também o perde, e o comando diz. Com o Tiro Firme, a Flecha de Brasa ou a Veia da Pedra dentro, a trança pequena soma a metade na besta, e a pergunta avisa quem a usa.
4. **Ela nasce:** as duas somem para sempre, com o jeito que tinham, e **sobra uma vaga**. O grau é o menor dos dois, e sobe pelo uso como as outras, até o Grão-Mestre. Não ganha jeito e não se trança outra vez.
5. **O que ela faz:** um golpe só, uma vez por turno, por **1 de fôlego** além do da arma, com o acerto e o dano das duas (o dano nunca acima de 140%) e **o que cada uma deixa**: "um golpe que queima 40% do dano por 3 rodadas e depois recua 3 casas sem dar abertura (+3 no acerto, 20% a mais de dano)".
   - Uma pequena com uma que **paga Mana:** sai a grande, pela Mana dela, com o que a pequena deixa.
   - **O teto:** a trança não passa da faixa de uma Arte do mesmo porte. Quando as duas somadas passariam, cede primeiro o acerto e o dano a mais; depois o que a segunda põe, no máximo até a metade; e só então o golpe da pequena bate mais leve. As duas continuam lá dentro. A conta é uma soma: cada número da linha pelo peso que a medida deu a ele (`tabelas_evolui.PESA`), contra o teto do grau (`TETO`; o da que só pega quem está de um jeito, como o Bote de Tocaia, é maior: ela sai menos vezes). Onde a medida disse que as duas juntas rendem mais do que a soma, a conta sabe disso, e a trança sai com números menores: o Tranco dentro de outra, a Cabeçada de mãos nuas (sem elmo, a cabeça do outro enche em dobro) e o tiro que joga para trás quem ainda vem (é mais um tiro antes de ele chegar). O motor a faz sozinho, para qualquer técnica, e a pergunta já traz os números prontos.
   - **A que pega vários** (o Arco de Aço, o Giro do Malho, o Ciclone, a Chuva de Setas) **ou bate mais de uma vez** (a Dança das Lâminas): os alvos, os golpes e o dano são os dela, e o que a outra põe se reparte por todos: o acerto, a corrida e a Defesa valem a metade. Na que paga Mana, o fogo e o sangue também; na pequena, o golpe bate 20% mais leve em todos quando deixa fogo, sangue ou Defesa. Na **guarda em riste** (a Guarda de Ponta), que golpeia cada um que chega, o acerto da outra também vale a metade.
   - Cada grau que ela sobe muda um número.
   - O que uma das duas pede (o pé parado, o escudo no braço, o inimigo caído, um pouco do próprio sangue), a trança também pede. O Tranco vai com os usos dele por luta; com a que empurra, quem perde o turno cai onde está, e o empurrão vale quando o Tranco já não pega.
6. **O que não se trança** (o comando diz o porquê): duas que pagam Mana; as que não têm arma em comum; a que derruba, prende ou tira o turno com a que pega vários de uma vez; a que puxa com a que empurra; a pequena que prende com a que tira o turno; a que pede o pé parado com a que anda; a que sai sem gastar ação com a que recua (o Berro de Feira com o Passo Fantasma: ele se afastaria antes de bater); duas que pegam vários; a que não deixaria nada na outra (o Carvão Vivo num sinal que não fere: a brasa só pega em quem o golpe feriu; ou a técnica seca que somaria quase nada); a corrida do Tiro Andando com o gesto que custa até 2 de Mana (o arqueiro fugiria todo turno quase de graça); a que pede escudo com a de mãos nuas; a passiva, a de fala, a de oficina, o gesto, o apelão, a de uma vez por inimigo e a assinatura da classe.
7. **Quantas na vida:** uma até o nível 29, duas até o 59, três depois.
8. **O que virou trança não volta:** nem por mestre, livro, cópia, estalo, legado ou árvore, nem pelo Eco de Golpe; não serve de aposta num duelo, e pedir que alguém a ensine para antes do dado. O nó de Arte dela é recusado; o nó comum fica como caminho, e a árvore o diz antes da compra. A assinatura da classe é a exceção: a classe ainda a dá.
9. **O segredo se guarda:** a pessoa com nome que levar a trança **três vezes na mesma luta e sair viva** pega o jeito dela, se tem a arma e uma vaga: nasce no Iniciante, da cópia, e para no Mestre. É a única porta, com a cópia de sempre: ela não se pega de um golpe só pelo Eco, nem de quem assiste a um duelo. Isso vai só ao SÓ O MESTRE; o jogador descobre quando a levar.

**A medida da trança** (EV15, a HB21 do contrato; no Perito, na cena da técnica, 150 lutas por casa, e 600 de novo para quem passou do teto na primeira; as treze mais altas e mais baixas de novo, com 800). Dos 314 pares que as técnicas de hoje deixam, nenhum passa da faixa da Arte (a pequena até +14, a que paga Mana até +25, com a folga do acaso do dado), e em média ela vale 3 pontos a mais que a melhor das duas sozinha. Alguns, com 800 lutas: o Giro do Malho (+10) com o Empurrão (+6) dá +15 · a Estocada Longa (+13) com o Tranco de Luta (+12), +16 · o Dedo no Nervo (−3) com o Tranco (+12), +14 · a Chuva de Setas (+16) com o Carvão Vivo (0), +21. Umas poucas rendem menos do que a melhor das duas sozinha no duelo (a Cobrança com o Agarrão, +3; a Estocada Longa com o Sinal de Amarra, −11): prendem ou derrubam sem ferir, e servem a quem luta acompanhado. O ganho não está na força, e é de propósito: são dois efeitos num golpe só, uma vaga livre, e uma técnica que ninguém mais tem. Com o catálogo novo os pares são uns trezentos: todos foram varridos uma vez (60 lutas cada, e 300 de novo para os vinte que pareceram altos). A pequena vale em média +8 e a que paga Mana +14; as mais altas encostam no teto (a do Tiro Firme com a Flecha que Prende é a maior), e a que passava dele, a da Flecha de Brasa com o Virote que Joga, foi acertada. A conferência varreu os 315 de novo (100 lutas cada) e mediu os 24 mais altos com 1.200 ou 2.400: a Veia da Pedra passava no Tiro Andando (16,9), na Flecha de Brasa (16,1) e no Tranco (17,1), porque a armadura furada não entrava na conta do teto; agora entra, e as três dão 13,2, 13,0 e 11,7. As mais altas que ficaram: o Corte de Brasa com a Cobrança (+25,2) e o Carvão Vivo com ela (+25,4), e o Agarrão com o Dedo no Nervo (+15,3), de 0 a 2 pontos acima da faixa, dentro da folga do dado.

**Os dados e os verbos** (junta ao 29.9). `habilidades[CHAVE].pendor` (fundo, seguido, fechado, cheio, poupado; nas que não são de luta: longo, seco, firme, manhoso, caprichoso, leve, forte, largo, agudo, farto) · `trancas: [{chave, nome, de: [A, B], dia}]` · em `marca`: `pares`, `pares_nao`, `tranca` (a que está em treino), `tranca_vista`, `pendor_treino`, `pendor_volta`. Os verbos: `['pessoa', id, 'hab.CHAVE', 'pendor', JEITO]` (uma vez, do Adepto para cima, em habilidade e mestre; com `None`, só no evento em que a volta se cumpre, ou no do Mestre) e `['pessoa', id, 'tranca', 'faz', {nome, de: [A, B]}]` (num golpe só, as duas saem e ela entra). A origem nova é `tranca` (sobe até o Grão-Mestre; ninguém a ensina). Ao abrir o mundo, a trança de quem a fez entra no catálogo; a de outro mundo não existe.

**Os comandos.** `evolui.py ver` (os jeitos, o que falta escolher e quem anda junto) · `cumpre [nome="..."|nome=nao]` · `pendor CHAVE a|b` (dito de viva voz) · `volta CHAVE com=PID [blocos=N]` · `tranca A B` · `treina [blocos=N]` · `larga` · `nome "..."` · `entrada`. A entrada no save que já existe é só o marco `entrada/evolui` (o mundo novo já nasce com ele; num save em que a etapa 310 já entrou, o `etapa310.py entrada` recusa a segunda vez e não o põe: roda-se `python3 evolui.py entrada`, uma vez): a prata é a mesma, e as perguntas das técnicas que já estão no Adepto abrem no primeiro turno que fechar.

# (b) Para o `GUIA_MUNDO.md` (a cola do Mestre)

- **A TÉCNICA QUE É SÓ DELE (REGRAS 29.12):** no Adepto ela pergunta o jeito (a ou b, para a vida); duas que ganham 3 lutas juntas pedem para virar uma, com o nome que ele der. A pergunta abre sozinha: `turno.py responde "4b"` (ou `livre 4 "NOME"`) e logo `evolui.py cumpre`; a trança pede `evolui.py treina`. Narre com o nome inteiro. O rival que levar a trança três vezes e fugir volta sabendo.

# (c) Para o `MUDANCAS.md`

- **A técnica que é só dele** (`evolui.py`, `tabelas_evolui.py`, `provas_evolui.py` EV1 a EV20; REGRAS 29.12): no Adepto a técnica que se manda fazer pergunta que jeito ela ganha, a ou b, para a vida toda; duas que ganham três lutas duras juntas viram uma, com o nome do jogador, e sobra uma vaga. A gente do mundo com nome tem o jeito dela pela semente.
- **Mexidos, uma linha em cada ponto:** `habilidade.py`, `fala.py`, `estado.py`, `arvore.py`, `classe.py`, `pessoas.py`, `agora.py`, `turno.py`, `tabelas_mundo.py`, `etapa310.py`, `catalogo.py`, `duelo.py`, `ensino.py`. Quem não tem jeito nem trança luta a mesma luta, dado por dado (EV2). Entrada: o marco `entrada/evolui`.
