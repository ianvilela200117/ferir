# Área 9 · conserto 4

Tudo na cópia de trabalho; `mundo/` intocado, sem commit. Só arquivos da área mudaram. Os cinco problemas procediam.

## A matriz permanente: `provas_passivas_matriz.py` (nova, fora do git; uns 105 s de processador)
407 casos, 0 falham. Antes do conserto: 59 de 408 falhavam (um caso a mais: a amostra do efeito errado, que saiu).
Os 59: 3 do Ferro vai Primeiro, 50 do sinal pela estrada, 3 do castigo que se apagava, 1 do sócio, 1 da concordância, 1 do efeito `item dur poe`.
- M1: toda passiva por todo caminho: mestre (9, até o fim, com o preço cobrado; mais sem com que pagar e preço que some no meio), cópia (13), feito (7), chá, os três graus e dormir/acordar do corpo, trato de boca nas três mãos, deixado (3 famílias), pela carta (10), herdado (10).
- M2: todo verbo por cada desfecho que grava; um espião no gravador pega também a recusa engolida calada; texto cru e `estado.valida` conferidos.
- M3: todo efeito escrito em `passivas.py` e `passivas_renda.py` é lido do código e aplicado; efeito novo sem amostra reprova.
- À mão só: mestre, lugar, bolso, passo do trato, preparo do mundo (veios, caixa, fila). A vaga (`arvore.cabe`) fica aberta (tem prova própria).
- Limite: os graus do corpo se medem pela virada com a conta posta; a conta nascendo do comando está em `provas_passivas_porta.py`.

## Problema por problema
1. GRAVE, Ferro vai Primeiro: consertado. O preço é `dur soma`; a peça é a melhor armadura ou escudo em uso e inteira (antes podia ser a arma, e armadura Comum dava "não traz nenhuma"). Irmão: o preço era calculado antes do treino e cobrado depois; agora se recalcula na hora, e se mudou, o treino fica e o preço se diz de novo, sem texto do gravador.
2. Castigo apagado por `larga`: consertado. Desconto, metade e peças velhas moram em `marca.renda.castigo`.
3. Sinal pela estrada entregue: consertado. Uma função (`sabido`) para `ver`, MESA, `zela`, `larga`, `acaba` e `vira`.
OUTRO CAMINHO: antes só o `ver` olhava o dia da chegada; agora o registro guarda o que ele já sabe (`sabia`) e todos leem dali. A matriz exige resposta idêntica com e sem o segundo sinal a caminho.
4. Sócio rendendo mais: consertado. Metade da paga é a parte dele, em casa e fora; a bigorna segue de dois; `larga` recusa (é para sempre); a letra a diz tudo isso. Fica de fora o "1 encomenda em 3" do desenho: pede gancho em `encomendas.py`, que não é desta área.
5. Concordância: consertado ("você já tem ...").

## Provas e varredura
Passam: `provas_passivas`, `_dons`, `_caminho`, `_forca`, `_porta`, `_renda`, `_save`, `_oficina`, `_matriz`. `_ano`: uma corrida (casa, justo, sem zelo, semente 1) deu a mesma conta de antes do conserto; o juízo das médias não foi refeito. `symtable`: nada.
Varredura descartável pelo comando, com gravação: 1.480 comandos sorteados (216 aceitos), até 381 dias, sem exceção nem campo recusado. Um aviso de vaga estourada veio da própria varredura, que abre a vaga à mão.
Não rodei provas de outras áreas (nenhum arquivo delas mudou).
Regras escritas em dia: `regras/09_passivas.md` e `09_passivas_renda.md`.
