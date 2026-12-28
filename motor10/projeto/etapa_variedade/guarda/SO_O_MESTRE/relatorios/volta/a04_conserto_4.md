# Área 4 (Ofícios): conserto 4

Os cinco problemas procediam, e os cinco estão consertados. Seguida a nota do integrador: no reforço, nome, matéria, núcleo e história seguem.

## Problema por problema
1. **GRAVE, o reforço apagava o núcleo antigo calado: procedia, CONSERTADO.**
   - Núcleo novo em peça que já tem um é recusado, com o nome do que ela traz. O mesmo para outra matéria de nome, ou outro jeito dela.
   - Só quando a obra não abriria de outro modo sem tirar um dos dois se troca, com palavra explícita: `troca=nucleo` ou `troca=materia`. Sem ela, a recusa diz pelo nome o que se perde para sempre. Com ela, o `pede`, a abertura, a obra e o fim o repetem. Se o reforço não pega, a peça não perde nada.
   - O `pede` agora lê `reforca=ITEM` (forja e encanto), com as mesmas recusas do `forjar`.
OUTRO CAMINHO: o remédio velho era uma lista de campos que só preenchia o que faltava na peça nova, já nascida; ela perdia sempre que a obra nova trazia o mesmo campo. A lista saiu. Agora `forja_alta.plano` decide ANTES o que segue, o que entra e o que se troca; a recusa, as telas e o nascer (`forja_alta.segue`) leem esse mesmo plano.
   - Irmãos achados pela matriz (campo de nascença x obra em peça pronta) e consertados:
     - ferramenta e foco reforçados: passam pela mesma conta da arma e da armadura;
     - `ajustar` tomava calado o sob medida ou o talhe de outra pessoa: pede `troca=medida` e diz de quem é; e a mão menor não piora a medida que já havia;
     - gravação ou runa que falha feio em peça já maldita trocava a maldição dela: a antiga segue;
     - peça que muda de categoria sem obra (a saga, o dia que faltava) perdia os lugares de efeito a mais: seguem;
     - `saga desfaz` devolvia um núcleo que já lhe tinham arrancado: só devolve o que ainda está nela;
     - a reforja diz ao abrir que perde o laço, a bainha e o forro do avesso.
2. **Duas oficinas e o núcleo que desfaz bloco: procedia, CONSERTADO.** A metade que espera a outra oficina não se desfaz, nem na bancada nem na estrada, e a tela o diz. Toda recusa de `materiais.py leva` diz a saída (`continua` onde, ou `larga`).
3. **F16c não repetia: procedia, CONSERTADO; a causa era maior.** O dado do jogo não é semeado, então `semente=` nunca repetia a prova. O dado sai agora da semente (só dentro da prova), e a forma que o sorteio não traz ganha a vez. Com a mesma semente e dois hashes, a saída da F16 é igual byte a byte. Seis outras sementes passaram.
4. **A outra metade do par ficava calada: procedia, CONSERTADO.** O fim da obra diz que ela não entrou em peça nenhuma, e por quê: a pessoa morreu, ou já não tem peça de uso que sirva. Com a pessoa viva, tudo como era; a regra da área 1 não mudou.
5. **As duas frases: procediam, CONSERTADO.** Só a primeira letra sobe ("Abaixo da Épica"), em todos os lugares da área. A história da peça diz a matéria de nome e o núcleo que ela levou.

## A matriz (provas novas, em `provas_forja_alta.py`)
- F26a: 47 reforços por comando (33 recusas, 6 em que segue, 8 trocas), campo a campo. O que se perde está no `pede`, na abertura e no fim.
- F26b: 12 obras em peça com todos os campos cheios (gravação, runa, ajuste, conserto, bainha, avesso, reforja, saga, dia, herança): só muda o que a obra diz.
- F26c: foco, núcleo arrancado, obra aberta antes desta regra, mesma matéria, matéria casada, palavra fora do lugar.
- F26d: duas oficinas com a hidra; o par com vivo, morto e sem peça; as frases.
- F16e: na varredura, nenhuma peça muda calada de matéria ou de núcleo.
- `provas_forja_saga.py`: o `desfaz` com e sem o núcleo na peça.
- Contra o código de antes, as provas novas não passam: F26a falha e F26b quebra antes do fim.
- O enxerto (`reacoes.py`) é de outra área e já diz o que faz: não mexi.

## Varredura
- symtable nos 13 arquivos tocados: nenhum nome inexistente.
- Reforços sorteados por comando, com gravação e relógio (peças com e sem matéria e núcleo, com e sem `troca=`): 2.100 cenas, cerca de 20.300 comandos. Nenhuma exceção, nenhum campo recusado, `estado.valida` vazio, prata constante, nenhuma perda sem aviso.
- F16 (700 comandos por semente) em 6 sementes, e a saga com 400 comandos (6 fechadas): limpas.
- Fora do marco: 25 mundos com reforço, ajuste e gravação deram o mesmo texto e o mesmo estado do código de antes.
- `mundo/` intocado.

## Provas
- Passaram inteiras: provas_forja_alta (28,9 s de processador), provas_forja_saga (58,6 s), provas_forja_outros, provas_materiais, provas_materiais_mundo, provas_oficio, provas_bancada, provas_marcas_var, provas_chefes, provas_catalogo, provas_feiticos, provas_magia.
- provas_nucleos: falha só nas 3 linhas da medida longa (Épica, Única, Lendária), que é do integrador.
- provas_chefes falhava antes deste conserto, também no código de antes: a obra pergunta (apuro) e a prova não respondia. A prova agora responde, do mesmo jeito que provas_materiais já fazia; o que ela cobra não mudou. É prova de outra área: avisar o dono.
- provas_magia5: passou (3 de 3).

## Regras escritas
`regras/04_obra.md` (o que segue, a troca, o ajuste, a metade que espera, a outra metade), `areas/04_oficios.md` e a ajuda dos comandos.

## Para o integrador
- Falta a medida longa dos núcleos (`provas_nucleos.py medir 3|4|5 1500 grava`).
- `provas_unicas` e a bateria inteira não foram rodadas.
- `provas_forja_saga` gasta 58,6 s de processador: está no limite dos 60.
