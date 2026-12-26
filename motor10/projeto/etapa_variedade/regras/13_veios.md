# 13 · OS VEIOS, O TETO, QUEM VAI NO LUGAR DELE E O QUE A ESTRADA MOSTRA (terras_veios.py)
*(O número de cada coisa mora em `tabelas_terras_veios.py`. A prova: `provas_terras_veios.py`. Os comandos são do `terras.py`.)*

## A regra
### O veio e quem o disputa (`disputa [LUGAR[@MATÉRIA]] [ato]`)
A matéria alta mora em `lugar.veios`, conta pouco e acaba. Quando a notícia de um veio corre, alguém com nome vai atrás. A disputa sobe um degrau a cada 7 dias:

| Degrau | O que se vê | O que ele pode fazer |
|---|---|---|
| 1 Boato | alguém pergunta na taverna | `mente`: Astúcia contra a Percepção de quem pergunta. Pegou, 21 dias de sossego; não pegou, amanhã sobe, e sabe-se quem mentiu |
| 2 Enviado | sobe com dois ou três | `mina`: pedir o direito ao senhor da terra (vale também no 1) |
| 3 Acampamento | de seis a dez, uma paliçada, um preço | `paga` (40 de prata, uma estação) · `meias` (metade do que ele tirar) · `ataca` |
| 4 Cerca | guarda e selo da coroa | `licenca` (30 dias). Sem ela, tirar custa 20 de multa e o nome |

- Ao virar acampamento, metade das vezes o lugar **pega o enviado**: ele fica preso ou perdido ali, e pode ser achado (`busca`). Quem o tira de lá tem um devedor de vida.
- **O direito de mina** vale um ano: um em cada cinco fica com a coroa, ninguém mais tira, e o lugar entra num livro que outros leem.
- Quem cala não tem disputa. Quem vende, mostra ou conta, tem.
- Ninguém sabe da disputa antes de conhecer o veio ou de ver o enviado subir. O nome da matéria sai "?" para quem não a conhece, também na recusa; com duas brigas no mesmo lugar, `disputa LUGAR@?` abre a da matéria sem nome.

### O teto que cai (`soterrado bate|cava|cala [escuro]`, de fora `soterrado cava [escora]`)
Só em mina e caverna, só batendo num **veio**, sem escora, e errando por 10 ou mais. A coleta comum nunca derruba nada.
1. **Primeiro o pó**: um fio em linha, no teto. Vale 7 dias. É o aviso, e sempre vem num bloco antes.
2. Quem insiste sem escorar e erra feio de novo: Agilidade contra 32. Falhou, um quinto do PV e fica do lado de dentro.
3. São 9 blocos de pedra e 12 de ar. De dentro, uma escolha por bloco:
   - `bate`: gasta 1 de ar. Chama quem ouça (vila a até 3 blocos); depois, cada batida tira 2 de pedra.
   - `cava`: tira 1, gasta 2.
   - `cala`: gasta metade.
   - com `escuro`: a luz apagada poupa 1 de ar.
4. De fora: um bloco por homem, até quatro juntos, anão vale dois. Escora (1 de madeira) tira mais 1 e segura; sem ela, 1 em 6 de cair mais 2.
5. **Sozinho e longe de tudo, cavar no escuro sai a tempo.** É a saída que sempre há.
6. Quem vem cavar pode ser quem não gosta dele, e põe preço (30).
7. Uma vez por ano, uma mina ou gruta de Belogar cai com três a seis pessoas de nome. São dois dias. Ele chega ou não chega.

### Mandar alguém (`manda PESSOA ORDEM LUGAR [se=] [diz=] [leva=] [dias=] [vai]`)
Sem `vai`, a tela mostra dias, chance com cada parcela, morte e preço, e nada acontece. O dado da morte cai primeiro; as outras três faixas (conseguiu; metade, um dia tarde; deu errado) são de quem volta.

| Ordem | O que traz | Na conta |
|---|---|---|
| olhar | o que há no lugar, e quem está lá | +15 |
| riscar | uma folha (13, a folha) | +5 |
| buscar | 1 a 3 do que ele pediu | 0 |
| trazer | uma pessoa, ou um corpo com o que levava | 0 |
| guardar | fica até 30 dias e diz quem passou | +10 |
| descer | as salas de um nível, e o que viu na parede (+5 se há risco verdadeiro seu numa sala dali) | −10 |

- **Se der errado** (`se=`): `volta` à primeira coisa torta; `insiste` (+10, e metade a mais de morte); `larga` tudo e corre (−5, metade da morte).
- **O que ele conta antes** (`diz=`): `tudo` (+5, e só aceita quem gosta dele 15 a mais), `pouco`, `nada` (−5, e a pessoa descobre: vira mágoa).
- Vão quem gosta dele ao menos 20, está inteiro e não teme aquele lugar (com 60 vai assim mesmo). Dois fora por vez. Diária adiantada; quem já foi duas vezes pede o dobro.
- A chance fica sempre entre 10% e 80%; quando a soma passa disso, a tela diz o limite. A morte: 4% por grau de perigo; com cura na bolsa, metade.
- **O dado é um só, na volta.** Quase conseguiu: metade, e um dia tarde. Deu errado: volta sem nada, volta ferido, ou some.
- **Se o lugar tem regra**, quem vai passa por ela também, e a tela avisa se ele já conhece o lugar. O preparo certo que ele der (`leva=`) vale +5 cada, até três, e serve de folga lá dentro. Se o lugar pega, vale o "deu errado". Quem tem ordem de voltar ou de largar sai no aviso, de mãos vazias.
- **Quem some está vivo e aguenta 6 dias** no lugar aonde foi. `busca PESSOA`, lá: 1 bloco, e acha. No sétimo dia, metade não volta; a outra metade volta sozinha, com um medo novo.
- **Quem morre a mando dele tem casa.** Em 2 a 5 dias a família bate à porta: pagar sessenta dias de soldo, ir buscar o corpo (14 dias), ou não abrir. Não abrir custa 20 de afeto na casa inteira, e ninguém dela trabalha mais para ele.
- O mundo também manda gente às masmorras, uma vez a cada três meses, mais ou menos. Se um desses não volta, a família pode vir pedir a ele.

### Os achados de estrada (`responde a|b|c|d`)
Num bloco de estrada sem encontro, 1 em 10: alguma coisa ali que não estava. Um a cada cinco dias, no máximo; cada um só acontece uma vez na vida. São catorze.
- A viagem **para** até ele responder. Cada saída diz o que custa. Se ele chega ou volta sem responder, vale a última: seguir.
- Quem tem o olho certo na companhia nota um sinal a mais. O sinal é verdade, e não diz tudo.
- Alguns voltam semanas depois, à porta ou de boca em boca. O que ele deixou para trás, outro achou.
- A bigorna do mato, se ele a leva, assenta na primeira oficina que for dele.

## Como o Mestre narra
1. **O achado é uma cena, não um menu.** Contar o que se vê, com um cheiro ou um som, e só depois as saídas. A tela traz a frase; o resto é do lugar.
2. **Nunca dizer que havia outra verdade.** O que ele não olhou, ele não sabe que não olhou.
3. **Quem vai no lugar dele é gente.** A partida é meia dúzia de palavras e um gesto. A volta também. Quem volta de mãos vazias não pede desculpa duas vezes.
4. **A família à porta fala do morto, não da prata.** O número é do jogador; na boca dela é "o que ele ganhava".
5. **Debaixo da pedra, frase curta.** Um sentido por bloco. Não há paisagem.
6. **O enviado de um veio tem nome, ofício e motivo**, e está na MESA como qualquer pessoa: ele pode ser visto antes de ser rival.
7. A prata nunca nasce daqui: o que o achado paga sai do caixa da vila mais perto, e o que ele paga entra lá.

### Exemplos de fala
- Quem parte: "Quinta, se o rio deixar. Se não deixar, dá de comer ao cão."
- Quem volta sem nada: "Tinha fogo aceso lá em cima. Não era de amigo. Eu desci."
- A casa de quem não voltou: "Ele disse que o senhor pagava bem. Era só isso que ele dizia do senhor."
- O enviado, na taverna: "Bonita, essa pedra. Achou perto? Não precisa dizer. Perto, então."
