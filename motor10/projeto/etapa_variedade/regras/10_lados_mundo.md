# Área 10: os lados no mundo

Código: `ramos_mundo.py` e `tabelas_ramos_mundo.py`, chamados por `ramos.py`. Prova: `provas_ramos_mundo.py` (numa cópia do save).
As linhas cobrem os 37 lados e os 20 pares; cada uma só vale quando o lado está em `tabelas_ramos.FEITOS`.

## O que já foi feito (o que o lado pede antes de chamar)
A lista é `FEZ` em `tabelas_ramos_mundo.py`, e só ela. Basta uma das alternativas, e a tela diz quanto já se fez (`você tem 2 de 3`).
[muda] Todo feito anunciado se faz com comando do jogo por quem ainda não é do lado (`provas_ramos.py caminhos` anda os 37 do zero).
De Um: a porta por luta é nova [muda] (3 lutas ganhas saindo ferido com a mesma pessoa inteira ao lado).

## A lição de quem perdeu
`ramos.py licao PESSOA [LADO]` (4 blocos): quem já teve o lado, está aqui e tem opinião 1 ou mais conta o que custou; vale o que o lado pede. Quem traiu não aprende os lados do par traído.

## O dever
- Um por vez; 14 dias entre duas aberturas, também para quem tem dois lados.
- De relógio (`cada`): abre sozinho. Fila (28), Águas (91), Ferro Partido (28; pula se não houve arma partida em luta com você no mês que se possa entregar).
- Ferro Partido, o que conta: a arma que o seu golpe partiu, ou a do outro lado que acabou a luta em zero; `ramos.py ver` lista e `ramos.py ferro` entrega. [muda] Se no vencimento não sobrou nenhuma (sumiu do mundo ou o dono consertou), o dever passa sem falta.
- [muda] O ermo fica a 1 estrada do povoado vizinho (antes, longe de todos: o dever do ermo não nascia). [muda] Na Água da Pia, vale gente de qualquer santuário.
- Dever que veio por carta: cumprido, largado ou perdido o lado, a carta sai da caixa junto.
- Que vem à caixa (`vem`): só com motivo real (alguém, num lugar). O Mestre pode declarar: `viu motivo LADO PID FRASE`. Respostas: vou, não vou (falta), mais 7 dias (uma vez).
- De nunca fazer (`nunca`): é regra, quebrá-la é falta.
- Preso, ferido grave ou longe demais: o relógio para.
- Porta e Fila cumpridos pagam o dever de cidadão (`jura REINO nome`), até 14 dias.

- [muda] Porta, Arraial e Enraizado: a mesma guerra chama uma vez só. Na Porta e no Arraial, estar no lugar quando o prazo vence cumpre (quem respondeu que não vai, falta).

## Faltas e perder o lado
- 1ª falta: alguém diz na cara. 2ª: o que o lado abre dorme até cumprir o próximo dever. 3ª: a classe se apaga 28 dias; cumprindo duas vezes, volta com o lado; senão acende um degrau abaixo e sem ele.
- Dois deveres seguidos cumpridos apagam uma falta.
- Sem o ofício: aviso aos 91 e 154 dias, dorme aos 182, um degrau abaixo aos 364.
- Sequela sem arrimo em braço, mão, olho ou perna: dorme.

## O inimigo
Gente viva a até 3 estradas, três passos de 28 a 56 dias: mede (`sinal`), age, e chega à caixa.
O 2º passo é a resposta própria de cada lado (`RESPOSTA`): boca na praça, arma ou veste perde durabilidade (nunca a última), têmpera perdida, obra perde um dia de folga, cansaço, companheiro que pensa pior. Sem o que estragar, vira boca. [muda: mais simples que o desenho]

## Trair
`trai`, `trai sim`: um preço em prata e mais uma paga conforme o par (segundo comprador, a melhor peça da vítima, favor de senhor, três fregueses, ou o dever de cidadão adiado um ano).
Quem é de um dos dois lados do par não anda mais com o traidor e pensa pior dele. Perde o remate para sempre. Nenhuma prata nasce.

## Dois lados no grupo
Companheiro de lado oposto no mesmo lugar: a cada 14 dias, a pergunta do par chega à caixa. Tomar um lado agrada um e desagrada o outro; calar três vezes faz o outro ir embora.

## A lei do reino
Onde o lado é proibido (Orvália: Folha Rasgada, Raspa, Própria Conta, Conta Alheia; Quitânia: Sem Telhado): ao chegar há aviso [muda: no desenho, um bloco antes]; do dia seguinte em diante o que o lado abre dorme ali.
`ramos.py lei insiste sim`: age mesmo assim, e a lei cobra como crime.

## A classe que a rua dá
Quatro nomes: o que Voltou, a Frente, a Mão que Livra, o Ferro da Terra. Não ocupa a classe. Boca, rua, pele: sobe com fato novo, desce depois de 91 dias sem nenhum.
`ramos.py dada veste sim` (para sempre) ou `dada nega`; `dada segura` (Ferro da Terra: a frente do lugar para 14 dias). Não depende de ter lado, e vale o que já foi feito antes.
Quem jurou o Nome Calado fica só na boca. Voto de não recuar e Porta: só aviso, o Mestre decide largar o voto.
Não entraram [muda]: arca, agouro, o que Conversa com Ferro e o resolve (sem fato que o código conte).

## O mundo
- Gente de nível 30 ou mais (ferreiro, 20) tem lado; tomam o lado do rival, traem com sinais antes (`trai impede`).
- Quem tem lado pode trazer a encomenda "do jeito dele" à caixa.
- Sem Telhado vale +1 de fala nas Marés. Três barris na estação: a cobrança das Águas vem 14 dias antes. Orvália oferece comprar a falta de quem deve nó.
