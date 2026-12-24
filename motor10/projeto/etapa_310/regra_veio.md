# A REGRA DO VEIO DA ÚNICA (Dia 310, a equipe, a frente VEIO)

O texto para o `REGRAS.md`, o `GUIA_MUNDO.md` e o `MUDANCAS.md`. Quem junta as partes cola daqui (33.17 é o número que vem depois do 33.16; se outra frente o tomou, o seguinte).
O módulo: `veio.py`. Os números: `tabelas_veio.py`. A medida: `dados/medida_veio.json`. O banco: `python3 provas_veio.py N`.

---

## 1. O capítulo (REGRAS, depois do 33.16)

33.17 O veio da única: a sua não é igual à do outro
**Quem tem a mesma classe tem a mesma habilidade única (33.12); o VEIO é como ela mora em cada um.** O mesmo Quebra-Dedo é um em quem bate fundo, outro em quem repete, outro em quem o faz sem pensar. Só o personagem do jogador tem veio; a gente do mundo tem a de todo mundo.

| Veio | O que dá | O que custa |
| --- | --- | --- |
| **FUNDO** | os números do degrau de cima (a Recebida vale a Firmada, a Firmada vale a Plena); **na luta, ainda um quarto a mais por cima deles**. Na Plena, que não tem degrau acima: um quarto a mais fora da luta, metade a mais nela | o preço em **dobro**: o fôlego, a Mana, o PV, o cansaço, o sono, a matéria, a prata, a durabilidade, a dívida. A que não tem preço em pontos paga 2 de fôlego na luta; o Convite, cujo preço é a guarda aberta, abre-a em dobro (−6 na Defesa), sem fôlego e sem ficar exposto por cima. **Na luta, quem a usou fica exposto** (+50% no dano que leva) quando o turno dele acaba, até o fim da rodada. Fora dela, 1 de cansaço (a que já cansava cansa o dobro) |
| **LARGO** | **um uso a mais** na janela dela (a luta, o dia, a noite, a semana, a estação, a saída, a viagem), com os números do degrau dele | a vez a mais custa o **dobro** e 1 de cansaço (o Convite e a Palavra na Boca, cujo preço é a guarda aberta: abrem-na em dobro) |
| **LEVE** | **metade do preço** (o quebrado a favor dele: 1 vira nada) e **sem gastar ação** | os números do degrau de baixo; na Recebida, que não tem degrau abaixo, três quartos |
| **como todo mundo** | a regra de sempre (33.12 a 33.16) | nada |

**O preço, até o fim da conta.** Na única que é ela o golpe da arma, o fôlego que sai é o maior entre o da arma e o dela: com arma de 2, o FUNDO que "paga 2 de fôlego" paga o que o golpe já pagava, e o que pesa é ficar exposto; e o LEVE sem fôlego ainda paga o do golpe (a linha da ordem diz a conta feita com a arma da mão; em Duas na Corda o fôlego é além do tiro). O preço que mora numa escolha segue o veio (o Bebe do Meu, em si mesmo: 16% do PV no FUNDO, 4% no LEVE; na vez a mais, 16% e 1 de cansaço). Na Palavra Engolida, a Mana é a do feitiço do outro: em dobro no FUNDO e na vez a mais, metade no LEVE. A Presa Jurada FUNDA cansa 1 ao jurar.

- **O que não se dobra nem se corta:** o tempo (o bloco, a noite, a espera entre uma vez e outra), a reação, a Sanha, a palavra quebrada, o Vigor e o ano de vida. Uma unidade de matéria não se parte: o LEVE a paga inteira. A ação só o LEVE poupa.
- **O que anda por passos anda um passo:** o número contra o qual se rola, 2; o crítico, 1 (19 vira 18); o dado, um lado (d6 vira d8). O resto se multiplica e se arredonda; o meio vai para o lado da mudança.
- **Os tetos da casa valem para o FUNDO como para tudo:** o dano na TÉCNICA (+40%), o número fixo no +8, a proteção nunca abaixo de um terço, o golpe livre em 1,4 do golpe, o estado no inimigo em 3 turnos, o PV do preço que nunca mata, a escada da obra (33.14). O castigo que a única põe nele mesmo (o acerto a menos) não cresce.
- **O exposto começa quando o turno acaba**, e não no golpe a que ela responde: a Meia-Volta funda não abre a guarda a quem ele está desviando. Quem foi fundo por último na rodada não se expõe a ninguém. A luta diz: "Fulano foi fundo e ficou exposto".
- **De qual habilidade é o veio:** da primeira única que se usa da classe principal. As outras da ficha, as da segunda classe e as passivas são as de todo mundo.
- **Na obra, na saída e na viagem** vale o veio com que a ordem foi dada, até o fim dela, ainda que ele troque de veio no meio.
- **Onde um veio não muda nada, ele não se oferece, e a tela diz por quê** (das 288 que se usam, em algum degrau: o FUNDO serve a todas, o LARGO a 267, o LEVE a 220). O LARGO pede uma conta por vezes numa janela que volta sozinha (a que é "uma por obra", "uma por peça", a jura, a que vale a saída inteira não têm segunda vez). Nas seis que tiram matéria do mato (o Dízimo do Mato, o Palmo a Mais, Onde o Bicho Come, a Raiz que Grita, a Pele Pedida, Ficou no Chão) o LARGO vale só na luta: o mato não dá em dobro no mesmo dia. O LEVE pede um preço que se parta e um efeito que se perca.

**A escolha, ao nascer.** É a sexta pergunta da criação (27.2), igual para todos e **à escolha**: `6a` FUNDO, `6b` LARGO, `6c` LEVE, `6d` como todo mundo. Sem resposta, vale a de todo mundo, e quem não responde não perde nada: a troca da Firmada continua dele. O veio que não serve à única daquela build se diz, não se cobra, e ele nasce como todo mundo. O nascimento diz os números do veio dele, na luta e fora dela.

**A troca, uma vez.** Quando a classe principal chega a **Firmada**, o "Você" da MESA abre a linha "O VEIO DA ÚNICA PODE MUDAR"; `python3 veio.py ver` mostra os quatro jeitos com os números dele, `python3 veio.py troca fundo|largo|leve|comum` muda, e `troca fica` guarda o de hoje. Não custa nada, não rola nada, e fecha: naquela classe, o veio não muda mais. No meio de uma luta, não se troca. Quem larga a classe leva o veio para a nova, e a troca abre outra vez quando ela firmar.

**O que a mesa diz.** Tudo o que se lê já traz os números do veio, e não os de todo mundo: as ORDENS DE AGORA (o efeito, o preço, o exposto, a vez a mais do LARGO quando é ela que vem), a ficha (`unica.py ver`, `classe.py ver`), a oferta de uma classe nova. O que a linha promete é o que a luta faz: os dois leem o mesmo número.

**Quem já tinha nascido** antes de haver veio não tem a marca: tudo dele sai como sempre, letra por letra, dado por dado.
**A luta que ninguém vê** (24.2) não conta o veio: pesa a única pela medida de todo mundo.

**A medida** (100 duelos por casa; 300 nas 238 que ficaram na beira da faixa, 400 em 4 e 900 em 23, na cena que serve a cada única, contra a mesma pessoa sem ela; pontos de vitória; `dados/medida_veio.json`). Todas as únicas de luta que têm número, nos três veios, 720 casas, cada uma dentro da faixa da raridade (33.15) com a folga do dado:

| Raridade | quantas | a faixa: a entrada, o teto da Plena | como todo mundo | FUNDO | LARGO | LEVE |
| --- | --- | --- | --- | --- | --- | --- |
| Comum | 14 | 1 a 5, até 10 | +2,9 e +6,2 | +3,9 e +7,3 | +3,2 e +6,1 | +3,2 e +7,2 |
| Incomum | 11 | 3 a 7, até 12 | +3,7 e +6,3 | +1,9 e +5,1 | +3,0 e +6,2 | +3,8 e +5,9 |
| Rara | 66 | 5 a 10, até 20 | +5,9 e +10,8 | +4,3 e +9,4 | +5,2 e +10,4 | +4,1 e +9,1 |
| Épica | 17 | 10 a 20, até 26 | +9,8 e +14,4 | +9,8 e +11,8 | +10,7 e +13,6 | +6,9 e +12,7 |
| Única | 8 | 10 a 20, até 30 | +9,6 e +15,6 | +8,9 e +13,0 | +11,0 e +16,4 | +5,2 e +11,4 |
| Lendária | 15 | 15 a 25, até 40 | +14,0 e +18,3 | +15,2 e +18,9 | +14,5 e +18,5 | +9,7 e +20,5 |
| Primordial | 1 | 15 a 40, até 40 | +14,8 e +25,0 | +7,2 e +15,2 | +7,2 e +25,2 | +3,2 e +8,2 |
| **todas** | 132 | | +7,1 e +11,6 | +6,3 e +10,5 | +6,5 e +11,1 | +4,9 e +10,4 |

O que passava da faixa perdeu o que passou, e está escrito nas tabelas: na luta, o FUNDO da Haste Fincada, do Tiro de Aviso, do Fel no Vento e do Cuspir Brasa é só o degrau de cima, o do Tombar o Tronco, o do Por Cima de Mim e o do Limo na Pedra crescem menos do que o quarto e a metade dos outros, e o da Guarda do Caído não vai mais longe do que o degrau de cima; a vez a mais do LARGO da Mão do Dono, do Salto da Vara e do Tombar o Tronco vale um degrau menos, e a do Onde a Seta Cai vem sem a segunda flecha; o LEVE do Refrão e do Virote Guardado (um feitiço e um tiro de graça) e o do Frasco de Centelha (a Mana voltaria maior do que entrou) não se oferecem. Fora dela, o FUNDO não melhora na Plena o que faria prata demais (a Gota Forte, o Vendido Ainda Quente, que na Firmada também não adianta a próxima encomendada), o que furaria a escada da obra (a Obra Prometida, o Ferro com Sede) nem o que passaria do teto do mato (ou ficaria encostado nele), de 8 de matéria por dia por cima de quem não a tem (o Dízimo do Mato, o Palmo a Mais, Onde o Bicho Come, a Raiz que Grita, a Semente Guardada e o Sumo do Dia, medidos numa estação de 91 dias). Duas foram ao contrário, porque a funda saía pior do que não ir fundo: o Convite chama o golpe, e exposto ele levaria metade a mais justamente nele (por isso a funda paga só com a guarda); e a Ponta e o Conto, na Recebida, cresce mais do que as outras, porque dois golpes de 4 de fôlego comiam o que ela dá e a funda ficava abaixo da de todo mundo. E em duas a de todo mundo, medida com os mesmos dados, já encosta no teto, e o veio soma pouco a ela: o Passo do Raio funda, na Recebida (+17,1; a de todo mundo, +15,1), e a Mão na Goela larga, na Plena (+24,8; a de todo mundo, +23,9).

**O banco** (`python3 provas_veio.py [N] [ve1 ve2 ...]`): VE1 as tabelas · VE2 a conta dos três veios em toda habilidade · VE3 quem não tem veio não sente nada · VE4 a sexta pergunta · VE5 a troca · VE6 o texto diz o número que vale · VE7 na luta paga-se o que se diz · VE8 as ordens de fora da luta, em cada veio · VE9 as faixas · VE10 o save que já nasceu não sente nada · VE11 do nascimento à luta e de volta ao mundo · VE12 a bolsa, a escada da obra e a estação no mato · VE13 a linha que cabe no celular diz os números do veio e o exposto. **Mudou número de única, de cena ou de veio, a medida se guarda de novo:** `python3 provas_veio.py guarda 100 fora`, e depois `guarda 300 fora` (a VE9 diz quais ficaram velhas).

## 2. O que muda em outros capítulos do REGRAS

- **27.2, as perguntas de hoje:** "... · 5 a segunda inclinação (só o humano) · **6 o veio da única (à escolha: 33.17)**". Onde se lê "de 1 a 5" (o `fecha` que devolve as perguntas, o `reabre`), agora é "de 1 a 6".
- **27.2, o nascimento não completa calado:** "... **a 6 é a única que se pode calar**". Entre o que se diz por extenso no `cria.py nasce`, entra `veio=fundo|largo|leve|comum`.
- **27.2, o caderno que só tem as cinco** (um save em que as perguntas da criação se abriram antes do veio, e a 6 do turno é outra pergunta): pergunta-se o veio junto com o nome, e diz-se no nasce: `python3 cria.py nasce nome=NOME veio=fundo`. O SÓ O MESTRE da criação lembra.
- **27.2, a oferta enxuta:** a MESA da criação cabe em **13 KB** (era 12).

## 3. A linha do GUIA_MUNDO.md (depois da linha A HABILIDADE ÚNICA)

- **O VEIO DA ÚNICA (REGRAS 33.17):** a 6ª pergunta da criação, à escolha: FUNDO (mais forte, o dobro do preço, exposto), LARGO (um uso a mais, em dobro), LEVE (metade do preço, sem ação, mais fraca); calou, é a de todo mundo. No caderno que só tem cinco: `cria.py nasce nome=X veio=fundo`. Na Firmada troca-se uma vez: `python3 veio.py ver` e `troca`. Narrar o uso pelo veio: o fundo custa ao corpo e abre a guarda.

E, na linha das perguntas de hoje: "· 6 o veio da única (à escolha)".

## 4. As duas linhas do MUDANCAS.md

- **O veio da única (33.17):** a habilidade que só a sua classe dá já não é igual à do outro: ao nascer (a sexta pergunta, à escolha) ela é FUNDA (mais forte, o dobro do preço, e o deixa exposto), LARGA (um uso a mais, que custa em dobro) ou LEVE (metade do preço, sem gastar ação, mais fraca); troca-se uma vez, quando a classe firma.
- Quem não responde tem a de todo mundo, e quem já nasceu não sente nada; os três veios medidos em todas as únicas de luta, cada um na faixa da raridade; `python3 veio.py ver` mostra os quatro jeitos de qualquer uma.

## 5. Para quem junta as partes

- **O que mudou neste texto depois da primeira junção:** no capítulo 33.17, seis lugares: as linhas do FUNDO e do LARGO na primeira tabela (o preço do Convite e o da Palavra na Boca), a frase da medida, a do banco (a VE13), a tabela da medida e o parágrafo "O que passava da faixa". O resto do capítulo, a linha do GUIA e as do MUDANCAS são as mesmas.
- **Os ganchos da conferência, uma linha cada:** `leitura._linha` (a linha do celular dá lugar aos números do veio antes de cortar o texto; só a de quem tem veio), `agora._unicas` (leva o texto do veio à parte), o nome da única com o veio no quadro (`unica_luta.py`), e o cansaço que o Cheiro de Gente diz (`unica_oficio.py`).
- **O save não pede entrada:** o veio só existe em quem nasce de agora em diante, e `etapa310.FRENTES` não muda. O módulo entra em `tabelas_mundo.MODULOS` numa linha própria (a do "Você", só enquanto a troca está aberta).
- **Se outra frente muda número em `dados/unicas/*.json`, ou traz única ou classe nova:** `python3 provas_veio.py 40 ve1` diz a chave que ainda não tem lugar (cada chave do vocabulário das únicas mora em um grupo do `tabelas_veio.py`; a que não tem lugar não quebra nada, só não cresce nem encolhe), e `python3 provas_veio.py guarda 100 fora` mede de novo só o que mudou (a VE9 pede, enquanto houver mais de 24 casas velhas).
- **As provas velhas que mudaram de propósito, no `provas_build.py`:** a BN7 e a BN11 (a criação tem seis perguntas, e a sexta é à escolha) e o teto da MESA da criação na BN7 e na BN13 (de 12.000 para 13.000 bytes, por decisão do contrato).
