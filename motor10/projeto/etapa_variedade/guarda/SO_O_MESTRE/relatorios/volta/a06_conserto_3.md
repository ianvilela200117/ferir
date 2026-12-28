# Área 6, conserto 3 (os 8 leves do juiz do jogo)

1. **Peça de por cima com efeito mudo.** Agora nenhuma leva efeito nem encanto, feita pelo jogador ou pelo mundo: não nasce com ele, não o sorteia e não o recebe depois (`efeito`, `encanto gravar` e o próprio estado recusam). `corta` diz "não protege, não leva efeito nem encanto, e matéria melhor não a melhora"; o remate, a janela da peça e a obra dizem o mesmo (a janela mostrava "Proteção 6,3" numa capa que não protege). A obra que já leva núcleo, efeito escolhido, única, segunda matéria ou reforço não aceita esse corte. `corta OBRA nada` desfaz, até o primeiro bloco.
   Matriz (`matriz`, em provas_vestes_alcance.py): 35 lugares (cada parte em couro, malha e placa, os 8 cortes, escudo, pescoço, foco, cada arma) × 6 categorias × todo efeito sorteável = 3.280 pares. Todo efeito que cabe chega à ficha de luta de quem veste; na de por cima não cabe nenhum. Mais 16 obras (na `longa`) de verdade com dado alto, metade por gente do mundo.
2. **Lição paga perdida.** Uma conta por corte: começar outra não apaga a primeira.
3. **Mão 2.** O preço da lição, a lista do `corta` e a recusa dizem a mão pedida e a que ele tem, no couro e na forja.
4. **Seiva Dividida.** Tira só o que o outro recebe; o texto diz.
5. **Molde na explicação.** Na luta, saiu de toda voz, foco e coro; no caderno e nas regras, toda ordem vem inteira, com `chamar`. Provado sobre todos os textos das três tabelas.
6. **Manga.** "o próximo bote", na tabela, na regra e no desenho.
7. **`coro`, `baixar`, `com=`.** Sem a peça: "nada no que ele veste (ou leva) responde a isso. Nada mudou". ID errado em `caminho com=`: recusado.
8. **Cabeçalho do arquivo só do Mestre.** Diz o que o código tem e que o resto é da mesa.

## Arquivos antigos tocados (linhas marcadas `(variedade)`)
oficio.py, itens.py, estado.py, encanto.py. Da área: vestes.py, vestes_coro.py, vestes_foco.py, tabelas_vestes_coro.py, tabelas_vestes_foco.py, provas_vestes_alcance.py, regras/06_*.md, areas/06_*.md.

## Provas
- Curtas, código final: vestes, vozes, conserto, coro, foco (16/16) e alcance, 0 falhas; todas abaixo de 60 s de processador (a do alcance, 58 s, é a mais justa). Na curta, a matriz vai a 3 categorias; na `longa`, às 6.
- `longa` do alcance: foi até o fim, 0 falhas (segredo, segredo na luta, 700 comandos em 102 dias). Depois dela mudei só a recusa do coro calado (abaixo) e a própria prova; a matriz inteira foi rodada de novo e passa.
- Antigas tocadas: ganchos, oficio, materiais, luta_cli, bancada, catalogo, unicas_oficio passam. Não rodei leitura, porta nem a bateria inteira.
- Duas provas da área mudaram ou acusaram: `vozes` esperava "ação desconhecida" no `baixar` sem peça (era o que o juiz pediu para trocar; agora exige a mesma resposta com e sem a peça). `coro` acusou um erro meu: com as três no corpo e o coro calado, a frase nova contava que ele estava calado; consertado, quem tem as três ouve a recusa muda de sempre.
Save intacto, sem commit.
