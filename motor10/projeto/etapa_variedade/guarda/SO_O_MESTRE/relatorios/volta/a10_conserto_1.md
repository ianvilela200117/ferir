# Área 10 — conserto 1 (cópia scratchpad/wt/j10/motor10; sem commit; mundo/ não tocado)

Os 9 problemas eram verdade. Todos consertados.

1. Beco da 2ª falta (grave). `_precisa` deixa passar o comando do dever ABERTO (`dever_aberto`). Irmãos: água na obra, cuidar do fogo (acende/fica/sozinho/da; antes travava até a viagem), `remendo` (a armadura não fechava), `fianca paga`, `soltar`, `leito solta`, `estaca finca`. Segundo beco achado: lado de "nunca fazer" com 2 faltas nunca mais acordava. [muda] sem dever que o acorde, acorda e apaga uma falta após 28 dias sem falta (nunca) ou 91 (outros).
2. `fogo come`: o campo era `efeitos`, agora `efeito`; o efeito guardado só sai quando entra; a confirmação diz "mesmo tipo".
3. Desafio da Praça: `luta.abre` não zera mais o que foi feito antes da rodada 1.
4. Força. [muda], com tela e regra escrita:
   - Ferro Partido: os golpes comem a arma só até 1/4; aí, uma vez por luta, 1 em 14 (remate 1 em 10) de partir. Antes, contra placa no 150 partia em 134 e 142 de 150 lutas.
   - Praça: acerto no desafiado +1 (era +3, remate +4). O desafio agora funciona de fato, e o remate ficou só no duelo mais longo.
   - Porta no remate: +1 de Defesa (era +2; dava +9 em placa 150).
   - Bainha: +8% no DELE (era 15%; dava +10 em placa 150).
5. Favor de graça. [muda] `fogo da` custa 1 bloco; brasa e `compra PESSOA` só contam afeto da mesma pessoa a cada 28 dias, e a tela diz.
6. 3ª falta barata. [muda] as duas pagas pedem 7 dias entre si; o lado volta UMA vez (o desenho já dizia).
7. Voz na arma com matéria: `agua OBRA` e `fogo OBRA` avisam que a voz só vai tocar e pedem `sim`; `retempera` diz o mesmo.
8. `desafiar`: a opção lê o número da tabela (o mesmo na Porta).
9. Provas: `provas_ramos.py` ganhou a P1.12 e a grade na medida `forca`. As 7 falhas de `provas_ramos_oficio` eram da prova (dado da raspa, trabalho que para no meio, matéria não conhecida, peça de outro entre as novas, efeito do pedaço que o sorteio já deu): consertadas. `provas_ramos_mundo` ajustada aos 7 dias. As sete provas entram com todas as áreas mais ramos.

## Rodado
- provas_ramos, _altar, _chao, _mundo, _oficio, _presa, _rua, provas_liga, provas_ganchos: 0 falhas. provas_classes: 16/16.
- A `provas_ramos.py` nova sobre os ramos de antes: 22 falhas.
- A curta leva 48 a 61 s com a máquina dividida (no limite dos 60).
- Varredura em cópia do save, todas as áreas: os 37 lados, comandos sorteados (60 a 150 por lado), 200 a 460 dias: sem exceção, sem campo recusado, sem recusa na virada, valida sem nada novo. Muitos comandos sorteados são recusados, então a cadeia válida de cada um vem das provas por lado (a varredura não pegou um NameError meu no `remendo`; a prova do ofício pegou, e está consertado).

## Medidas (2000 lutas ou mais, pontos em 100)
- Ferro Partido 1x1, níveis 20/40/60/100/150 × couro/malha/placa: Firmada até +5, remate até +6. 2x2: até +4.
- Praça (com +1/+2, acima do valor final): todas ≤5/≤7 salvo nível 20 couro 1x1 (R +10); com o valor final (+1/+1), 4000 lutas: até +2/+4 nas 4 células remedidas. 2x2: ~0.
- Porta final: placa 150/100/20 = +3/+3, +3/+3, +2/+2; nível 60 até +5/+5.
- Bainha final: placa 20/40/100/150 = +2, +1, +4, +5; nível 60 até +4.
- De Um e Arraial: ≤+1 nas células medidas (De Um chega a -7 em placa 2x2).
- Sem medir: a grade de Porta, Bainha, De Um e Arraial não está completa (faltam várias células de malha e 2x2); 2x3; e o modo `forca` da prova não foi rodado inteiro (as medidas vieram de um script meu com a mesma conta).
