# Área 11, parte 2: quem está na frente, o motivo, o plano, quem volta

Código: `indole.py`, `tabelas_indole.py`. Prova: `python3 provas_indole.py`.

## Como funciona
- **Índole.** Com o degrau 2 ou mais, até três dos que estão do outro lado (e os aliados com nome) têm uma índole: um jeito de agir e um fraco. Antes de saber, vê-se só o sinal. Quem a conhece: `medir NOME` na luta (1 ação, até 4 casas, não no escuro nem na neblina), ou ter visto o ato; a página fica no caderno.
- **A essência oposta** (em arma, veste ou feitiço, grau 2 ou mais) cala a índole por uma rodada, uma vez por luta.
- **Motivo.** Um por bando, lido do mundo (desafeto, frente viva na região, povo e lugar). Muda o que o bando aceita e o que um preso conta.
- **Plano.** Às vezes (degrau 3 ou mais) o bando entra com um plano; cada um tem um sinal e um jeito de quebrar. O do refém: qualquer ferida em quem segura solta o refém e acaba com o plano. O da rendição falsa: `medir` ou `amarrar` quem se ajoelhou mostra a faca.
- **Quem volta.** Quem saiu vivo das mãos do personagem entra num rol (até 12). Quem está pronto para voltar entra na espera das novidades, como as outras áreas, e assim a vez dele chega. No máximo uma volta a cada 28 dias: novo dono da estrada, farda, aviso de noite, quem pergunta pelo morto, caído na beira, o que vende o seu jeito. Todo pedido tem ao menos duas saídas, também para quem está sem prata, sem metal e sem comida. Responde-se pela caixa ou por `indole.py volta PID LETRA`, em 7 dias.
- **O rival** aprende: se a mesma fonte é a que mais fere em três lutas e em metade delas, ele entra sabendo se guardar dela. Só troca depois de 28 dias.

## Como narrar
- Mostrar o sinal como gesto de gente, nunca o nome da índole nem do plano antes de a tela o dizer.
- Quando o jeito se calar (essência oposta), narrar a hesitação, sem explicar.
- Quem volta chega como pessoa, com o que aconteceu entre os dois; não como recompensa.
