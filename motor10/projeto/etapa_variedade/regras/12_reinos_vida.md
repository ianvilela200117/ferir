# 12 · AS TERRAS DE FORA: o que se pode virar, as pontes, a cidade que acorda (reinos_vida.py)
*(O número de cada coisa mora em `tabelas_reinos_vida.py`. A prova: `provas_reinos_vida.py`; os dois anos, em `provas_reinos_longas.py`.)*

## A regra
### As pontes
1. **Quatro pontes, uma por reino**, cada uma ligada a uma vila só. Abre na hora em que ele chega à vila da borda, e o caderno guarda a ponte; ou por conta do mundo, quando um lance passa por ali depois do 45º dia, no máximo uma a cada 28 dias. O caixa dela é um quarto do da vila: nenhuma prata nasce.
2. **A estrada para dentro abre na virada do dia seguinte.** O preço de passar aparece na chegada.

| Ponte | Da vila | Como se passa |
|---|---|---|
| Portela das Velas (Orvália) | Castro Branco, 3 blocos | vela acesa com feitiço, ou fita cinza no braço |
| Ponte do Fiado (Quitânia) | Ermida Verde, 2 blocos | entra-se de graça; sair custa 2 de prata, mais 1 por dia lá dentro; sem prata, um nó no cordão |
| Batente da Serra (Grundar) | Pinhal do Ferro, 4 blocos | bigorna: mão de forja Treinada em diante passa; menos, espera mais um dia. Peça quebrada, ou Comum de mão de Mestre, não entra |
| Barra da Maré Seca (Marés) | Penha das Rosas, 3 blocos | só na alvorada e ao entardecer; o nome dele é vendido no mesmo dia |

3. **A cidade nasce quando a estrada chega a ela**, com gente, mercado e caixa tirado do cofre do reino (até metade dele). As seguintes acordam quando ele parte para elas.
4. **O teto: duas pontes e duas cidades acesas.** A terceira põe para dormir a mais longe dele. Dorme também a que passou 56 dias com ele a mais de 3 estradas. Dormir guarda povo, produção, estoque e gente como estavam; a prata da cidade volta ao cofre e sai dele na volta.

### Passar o que a lei não quer (`reinos.py passa`)
Sem palavra, diz o que pararia e o preço de cada jeito.
- **mostra**: fica guardado na ponte, e volta na saída.
- **esconde**: 40 em 100, +10 por grau de manha, +10 com peça de sombra, silêncio ou passagem, −5 por unidade além de 3, menos a guarda; de 5 a 90. Pego, vale a lei do reino.
- **paga**: um quinto do valor, só na Barra e no Fiado. Funciona, e quem recebeu lembra. Não serve para o metal que cala a magia.
- **guia**: o papel de quem passa às claras, se a lei o vende.

### Os papéis
**Cidadão** (`jura REINO`). Belogar: nasceu, é; de fora, três serviços. Orvália: tom 2 e alguém de tom 3 que responda por ele. Quitânia: dever 100 ou mais, sem contar o que já se executou; quem se quita deixa de ser. Grundar: o nome na pedra. Marés: 28 noites, e puxar corda.
- Dá: não paga a saída do Fiado, não espera na ponte, passa o Taxado sem guia, e é julgado antes de punido (14 dias para contestar: `jura REINO contesta`).
- Cobra, em Orvália e Quitânia, a cada 90 dias: peça Incomum ou melhor, 3 dias de muro ou 60 de prata. Na guerra, o prazo cai para 28 dias. Dois deveres faltados, e acabou.
- **Os dois juramentos**: jurou a dois reinos, e eles se fecharam. 14 dias para escolher; quem não escolhe perde os dois.

**Procurado.** São três passos, e a tela os diz por estes nomes, nunca por número. **Aviso**: 30 de prata ao chegar, uma vez por visita (em Belogar, uma a cada 28 dias). **Cartaz**: não passa a ponte às claras, a guarda ouve com −2, e a patrulha pode reconhecê-lo na estrada. O cais de onde o barco liga dois reinos (Barra Branca, Foz da Penha) lê o cartaz como a ponte: a chegada avisa e diz a chance de `passa esconde`; dali para dentro, só escondido. **Prêmio**: de 100 a 600; a cada 28 dias, 1 em 4 de um rival de perto vir (1 em 2, se o nome foi vendido na Barra): paga, duela ou vai com ele. Do outro lado: na Barra a peça dele vale 20% a mais, e reino fechado com quem o procura o recebe sem conta.
- Desce um passo (o prêmio vira cartaz, o cartaz vira aviso, o aviso some) por ano limpo, ou por três dias de serviço a um capitão, uma vez a cada 90 (`jura REINO limpa`). Em Quitânia, nem um nem outro enquanto ele dever do que já se executou.

**Detido.** 3 dias, 14 ou 28, conforme a lei. Não parte; fala e trabalha ali. Sai pela pena, e limpo; por fiador (`solta fiador=QUEM`: opinião 3 ou mais; se ele errar de novo em 90 dias, o fiador paga, e lembra); ou fugindo (`solta foge` diz a conta, `solta foge ja` rola): conseguiu, é procurado; falhou, mais 7 dias. **Expulso**: quem não é cidadão e cumpriu os 28 dias tem 7 dias para sair, e a tela diz até que dia; por um ano, nem a ponte nem o barco o levam de volta. Ficou além dos 7 dias, o nome entra na lista, com aviso, e outra vez a cada 28 dias se o limpar e ficar; a mesa troca a data por "já devia ter saído". Preso, ou atrás da Porta fechada, os dias não contam contra ele. A carta do caçador diz a expulsão antes; três dias de serviço ao capitão que limpem o nome inteiro também a tiram.

**Senhor de terra** (`terra`). Vem de três portas: a casa a quem ele deu 3 pontos de arma numa guerra; o casamento com quem é senhor; a dívida de um povoado empenhado, comprada ali (`terra compra`).
- Escolhe uma: courela (15 de comida por semana), pedreira (1 de matéria Incomum; quer picareta) ou portagem (parte do caixa, até 20 de prata por semana; estrada fechada, nada). Tudo sai do que o lugar tem. A oficina própria ali não paga a semana.
- Cobra: a cada 90 dias, um homem armado com arma feita por ele; e com menos de 10 dias de comida, a parte dele para (ou ele manda cobrar), e a culpa é dele.
- **Julga** uma causa a cada 28 dias, com duas pessoas do lugar, e as duas têm razão: a contrariada lembra (−3), a ouvida também (+2); a terceira saída sai do bolso dele. Sem resposta, julgam os velhos, em nome dele.
- Perde com dois deveres faltados, ou 28 dias depois de cair o selo que a deu, se não o resgatar (`resgata`).

### A matéria própria
A cidade acesa repõe por semana até 3 da Incomum e 1 da Rara que só aquele reino tem. Da Épica para cima, só por troca. A lista das matérias é a da área 1: sem ela, a loja não repõe nada.

### O que o mundo faz sem ele
Lance abre ponte, de qualquer dos dois lados dele. Gente do mundo também é procurada, caçada e entregue. O senhor da vila onde ele está julga uma causa por lua, e o lugar comenta. Quem jurou a dois escolhe a terra onde nasceu.

## Como narrar
- A ponte é gente antes de ser regra: a capitã que apaga vela com os dedos, a que conta passos, a que só acredita em peso, a que põe tudo em votação.
- Diga o preço antes da escolha, na boca de quem cobra. Depois, deixe acontecer.
- A causa não tem lado certo. Mostre os dois rostos antes das letras, e a cara de quem perdeu semanas depois.
- Cidade que dorme não some: quando ele volta, a mesma gente está lá, e conta o que ele perdeu.
- O prêmio pela cabeça chega como pessoa, com nome, que fez a conta e veio.
