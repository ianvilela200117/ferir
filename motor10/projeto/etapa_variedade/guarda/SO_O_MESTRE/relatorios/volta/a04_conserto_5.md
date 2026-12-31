# Área 4 (Ofícios), conserto 5

Cópia: /tmp/claude-0/s/431089497192/scratchpad/wt/a04/motor10. Sem commit; `mundo/` intocado.

## 1 (GRAVE). Foco e amuleto da Épica à Lendária abriam de graça: consertado
- Uma função só decide a porta de toda obra: `forja_alta.porta_nao(E, pid, cat, materia, nid, solta)`. Chamam-na a obra de peça de qualquer ofício (`_recusa`, por `_de_porta`: tudo o que é 'forjar') e a leva, a gravação e a runa (`essencia_alta`). `_forja` ficou só para o que é das quatro partes (marcos, bicho do núcleo).
- Épica, Única, Lendária: matéria de nome da categoria ou núcleo dela. Mítica: só o núcleo. Rara comum sozinha não abre nada.
- `pede`, abertura, `ver` e recusa do foco e do amuleto dizem as duas portas e o que ele tem. `encanto.py pede|fazer` aceita materia=, trato=, nucleo=, assenta=, com=, ligado=, tom=, promessa=, gasta=, liga=, jeito=, troca=, pelo mesmo leitor do oficio.py (`forja_alta.na_peca`).
- Reforço do foco: `reforco_nao` vale para ele como para a arma (o núcleo que já está nele segue; abre com matéria de nome; troca= só quando não há outro caminho).
- O desenho manda que, do que o jeito da matéria soma, um quarto (até 3) entre no teste de passar do foco. A tela prometia "no Processo", que o foco não tem. Agora entra, pela mesma conta na tela e no dado (`forja_alta.conta_passar`), e a tela diz "+N no teste".
- O teste de passar só faz nascer uma categoria acima com o núcleo no fogo, como já era na forja (`oficio.passa_acima`): sem isso, a porta da matéria daria de graça o que na arma só o núcleo dá.
- F26c corrigida: o reforço do foco sem pagar tem de ser RECUSADO; com matéria de nome, abre e o núcleo segue.

OUTRO CAMINHO: antes, cada ofício tinha a sua porta (a forja numa função, a leva e a gravação noutra, a runa em nenhuma). Agora há uma função só, e a prova é a matriz de todas as formas, por comando.

### A matriz (F27, por comando): 19 formas × Rara a Mítica × 6 pagamentos
Ordem das casas: sem nada, matéria comum, de nome certa, de nome de categoria abaixo, núcleo, núcleo abaixo. A = abre, - = recusa, . = não há matéria dessa. Agora / antes da área.

| forma | Rara | Épica, Única, Lendária (iguais) | Mítica |
|---|---|---|---|
| espada, malha, couro, escudo, ferramenta | A-A--- / A-A--- | --A-A- / ----A- | não se faz |
| foco, amuleto (encanto.py) | A-A--- / A----- | --A-A- / ----A- | não se faz |
| leva de cura | A----- / A----- | --A-A- / ----A- | não se faz |
| leva de sangue | nasce só da Épica | --A-A- / ----A- | não se faz |
| gravação | abre, paga essência (igual a antes) | --A-A- / ----A- | ----A- / ----A- |
| runa de ofício | A----- / A----- | --A-A- / A----- | ----A- / A----- |
| pedra de encanto | A----- / A----- | só até a Rara | não |
| flechas, gole, bainha, trégua | --AA-- / não existiam | --AA-- | --.A-- |
| avesso | --A.-- | não há matéria da essência oposta nessas categorias (na Épica, só a de baixo) | igual |
| tambor (pele de um bicho só) | --AA-- | Épica igual; Única só a de baixo (--.A--); na Lendária não há pele dessas | não há |

- O que antes se recusava e agora abre: só a porta "matéria de nome certa" (o desenho a manda) e o núcleo na runa (que antes saía de graça e nem aceitava núcleo). Na Rara, foco e amuleto passaram a aceitar matéria de nome pelo encanto.py; pelo oficio.py já aceitavam.
- As cinco coisas pequenas (flechas, gole, bainha, avesso, tambor) e a trégua pagam sempre com matéria de nome, e a categoria delas é a da matéria dita: a "de baixo" abre uma obra de baixo. A cozinha de pratos não tem categoria.
- A matriz achou dois erros, consertados: gravação e runa em peça Mítica quebravam sem pagamento, e aceitavam núcleo Lendário ou matéria abaixo. Agora só o núcleo Mítico.

## 2. A peça ocupada que se oferecia ou se gastava: consertado
- `materiais._raras`, `_vao` e `_encantada` deixam de fora a peça em obra, na bancada de outro e a do próprio `reforca=`; `gasta=` com ela diz onde está.
- A mesma pergunta (`forja_alta.ocupada_nao`) entrou em: ouro dormido (`materiais_defeito.cuida`), enxerto (doadora e receptora), núcleo que come encanto, pede despojo ou oferta (`nucleos_mundo.alimenta`), derreter (`unica_oficio._derrete`), Monte e parede de Grundar (`reinos.livre`), quebrar na Terra Calada (`terras`), o rumo de um caso (`casos._obra_do_rumo`), o que um laço pede (`lacos_var._cobra_custo`). Os três últimos não estavam na lista do juiz; são o mesmo erro.
- `larga` diz o que o jeito cobrou ao abrir e não volta (as três peças pelo nome, a bigorna, os anos).
- O pedido cuja peça sumiu ou mudou de mão: `manda PESSOA busca` diz o que houve com o sinal, a matéria e o resto, antes e depois da virada.
- Prova F28: 65 casas (livre, ajuste, gravação, reforço, encomenda × cada boca).

OUTRO CAMINHO: nos consertos de antes, "uma peça, uma obra" valia só onde se ABRE obra. Agora a pergunta está também onde a peça se GASTA, e a F28 cruza as bocas com os estados da peça.

## 3. A gravação ao abrir não dizia chance nem risco: consertado
- Diz pega, grau abaixo, se perde, durabilidade e MALDITA, e o que some pelo nome. Conta única: `catalogo.conta_da_gravacao`, a do `conta`. A ajuda do encanto.py e a da alquimia.py dizem a matéria de nome.

## 4. As cinco frases: consertado
- "a matéria volta como estava" / "a peça e a matéria voltam como estavam"; "O Avesso ... é seu", "A Bainha ... é sua"; "da Vila de Prova"; "linho de jura Raro" (o nome da ficha era igual à chave; e o gênero passou a sair da primeira palavra: boca-do-brejo Rara); `cresce`: "tem os atos, mas hoje não há o que aprender nem outra forma a tomar".
- O nome do linho e o da barba mudaram só no texto, em `reinos_materia.py` (área 12): nenhuma regra dela mudou.

## 5. Foco, amuleto, leva, gravação e runa: chance e risco ao abrir: consertado
- `forja_alta.risco_diz`: a chance de cada saída e o que se perde, com o núcleo pelo nome; a do reforço do foco diz de que categoria em diante ele pega, a chance e o que se gasta. `pede` aceita nucleo=.
- Da Épica para cima, sem `blocos=`, essas obras só abrem: a tela avisa, e larga-se sem custo antes do primeiro bloco.
- Prova F29: chance dita × rolada em 300 por forma.

## 6. A runa da Épica para cima saía de graça: consertado
- Cobra por `essencia_alta`: um núcleo, ou 1 de matéria de nome (`nucleo=`). Dito no `conta`, ao abrir e ao perder; volta se largada antes do primeiro bloco.

## Regras
- `regras/04_obra.md`: as portas (dizia "Obra Rara"), o foco, a runa, a peça que se gasta.

## Provas
- Área: provas_forja_alta 0 falhas, uns 32 s de processador (novas: F27 porta, F28 gasto de peça, F29 chance dita e rolada, F30 varredura da mesa de runas e da botica).
- Antigas, todas com saída 0: forja_outros, forja_saga, materiais, materiais_mundo, oficio, bancada, catalogo, marcas_var, reacoes, chefes, casos, lacos_var, reinos, reinos_conserto, reinos_leis, reinos_vida, terras, magia, magia5, feiticos, unicas_oficio.
- provas_nucleos: só as 3 linhas da medida longa (do integrador). Não rodei provas_unicas nem a bateria inteira.
- Varredura longa: 1.200 obras sorteadas em 4 sementes (cerca de 2.300 comandos com gravação) na mesa de runas e na botica, e 2.400 comandos de reforço: nenhuma exceção, nenhum campo recusado, `estado.valida` vazio, prata constante, nada some sem aviso num comando anterior.
- Fora do marco: 32 mundos de comandos de foco, amuleto, leva, gravação e runa iguais ao código de antes da área, letra a letra; e 25 mundos de forja, reforço e ajuste iguais aos de antes deste conserto.
- symtable nos arquivos mexidos: nenhum nome inexistente.

## Fica dito
- `gravar` em peça até a Rara ignora um `nucleo=` a mais, sem o gastar e sem o dizer: já era assim antes da área, e não está na lista. Não mexi.

