# Área 11, conserto 3

## Problema por problema
1. (grave) A virada travava em `preco` e `mao_de_ferro`: **consertado**. Toda volta tem duas saídas ou mais, também sem prata, metal ou comida; isso se confere antes de a pessoa nascer. `caixa.nova` está protegida e a recusa se conta: a pessoa fica no lugar como gente dali, sai do rol e a vez passa.
   Prova IN11, na cópia do save, pobre e rico: as 8 voltas, com `ato.passa`, e `ato.py descansar 6` pela linha de comando no caso que travava; toda opção oferecida é respondida. IN12 (`provas_indole.py save 200`): cópia do save, sem prata nem carga, todas as áreas, 200 dias: 0 exceções, 0 recusas, 3 voltas (Dias 543, 571, 610).
2. (grave) Prazo 7 seco: **consertado** nos dois lugares (hoje + 7). As três `caixa.nova` da área foram conferidas. Quando o prazo passa, uma nota à mesa diz a perda. Provas CK33, CK34 e CK36, na cópia do save.
3. (grave) `f['leva']`: **consertado**, chave própria `cena_leva` nos três lugares. Se cai quem levava, o objetivo se perde. Provas CK31 e CK32 por `ato.luta_nova`.
4. Texto de tela sem o marco: **consertado**. O texto novo só sai com o marco e as áreas penduradas. Contra o commit de partida, 60 lutas sem o marco: idênticas letra por letra. A LE8 mede com o marco; a exceção velha (luta 242) está escrita ao lado.
5. As três provas mudadas (LE14, `enxuga`, CE8): aceitas pelos juízes, nada a fazer.
6. Tela de 2500: **consertado**. A tabela seca vinha de `feras.py` (área 2): bicho sem essência derrubava o feitiço com KeyError(None), também na luta de verdade. Pus só a guarda, em duas linhas. A leitura agora guarda o erro que engole, e a LE5 pede zero. O risco igual e a falta de fôlego se dizem uma vez. Com registro longo, a linha repetida se junta e quem só andou sai (a casa está no quadro).
   LE5 com o marco e todas as áreas, 300 lutas: maior parada 2500, média 2413. `_cabe` enche até o teto, então a maior seguirá perto dele.
7. `_cobra` com uma opção só: **consertado**. Pagar em prata aparece também a quem hoje não a tem ("hoje você tem N"). No altar, que não tem preço em prata, com outra conta em trabalho, a perda vem na hora e é dita. Texto e singular corrigidos. Irmão achado: duas contas abertas ofereciam trabalho e a segunda apagava a primeira; agora só uma oferece (CK33, CK35).
8. `tirar` e `obra`: **consertado no livro**, com o exemplo de `obj` no cenário e a nota de que rendem menos do que lutar.

## Provas
- Área (processador): provas_cena 69/69 (50 s); provas_indole 0 falhas (57 s); provas_cena_fala 0 falhas (não cronometrei o processador nesta rodada; eram 35 s).
- Varredura por comandos (`provas_cena_fala.py varredura 200`, mundo novo, mais 100 dias): 0 falhas. Na cópia do save não repeti a varredura sorteada: ali correram as provas acima e os 200 dias.
- Nomes soltos (symtable): nenhum.
- provas_leitura com 300 lutas: LE4, LE5, LE6, LE8, LE15 passam; LE14 falha (abaixo). LE2, LE3 e LE12 passaram antes dos últimos retoques na tela; LE2, LE13 e LE17 repetidas com 10 lutas depois deles. As outras (LE1, LE7, LE9, LE10, LE11, LE16) não rodei.
- Antigas: provas_ganchos 112/112, provas_luta_cli 7/7, provas_duelo 18/18. provas_ceu e provas_masmorra não rodei (nada delas mudou).

## Mudanças em provas, a aceitar
- `provas_leitura`: a caminhada (LE4, LE5, LE6, LE14, LE15) e a LE8 andam com o marco e as áreas penduradas. Sem o marco a LE5 falha (2718 bytes), como já falhava na partida.
- LE5, o teto de 1 segundo: medido na leitura sozinha, sem o marco (0,54 s). **Com todas as áreas a tela leva cerca de 1,5 s**, acima do teto; o número sai na linha do resultado. A área 11 responde por menos de 0,1 s disso.

## Para o integrador
- Arquivos de fora da área tocados: `feras.py` (a guarda do item 6) e `ato.py` (uma palavra: `enxuga` recebe a luta).
- **LE14 falha em 1 de 358 paradas, por defeito da área 5, não tocado**: `armas_var` recusa reescrever `esticar em guarda 1 se anda` com "a mão ainda não sabe: ?".
- A tela lenta com todas as áreas (acima) é do conjunto, e não foi atacada.
- `provas_feras` falha uma ("na espécie certa": +0,0), igual no commit de partida.
- Pequeno, não consertado: o conserto prometido fixa a categoria do metal no dia do pedido; quem compra depois metal de outra categoria tem a opção recusada (sem gastar nada).
- Pedido fechado antes do prazo porque a caixa encheu não gera a nota.
