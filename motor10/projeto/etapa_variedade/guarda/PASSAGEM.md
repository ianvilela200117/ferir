# PASSAGEM · continuar a etapa da variedade em outra conversa (atualizada em 31/12/2026)

Leia este arquivo inteiro, depois `../CONTRATO.md`, `../PROGRAMAR.md` e a última parte de `../PROGRESSO.md`. O pedido do jogador e as decisões dele estão em `../DESENHO.md`.
A pasta `SO_O_MESTRE/` tem segredos da história: nunca contar ao jogador o que está nela, nem em nome de tarefa ou de commit.

## O pedido, em uma linha
MODO CONSTRUIR (não jogar): terminar as 16 áreas da variedade, juntar, ensaiar em cópia e só então ligar no save. Ele autorizou subagentes por área, em paralelo, e disse "termina tudo de uma vez".

## Como falar com o jogador
Lê no celular, não programa. Português simples e curto: o que entrou, a nota, o que falta. Avisar quando **Ofícios** e **Equipamentos** fecharem, com a nota (Armas já foi avisada). Reclamou da demora e do gasto de créditos: nada de volta à toa. "Não perca a qualidade."

## Quem faz o quê (regra dele)
- Haiku: achar arquivo, listar, contar. Sonnet: programar, escrever, testar, primeiro conserto. Opus: planejar, dar a nota, o problema sério que sobrou do primeiro conserto. Fable: não usar.
- Um juiz de cada vez: se o primeiro reprova, o segundo não roda. Para passar, os DOIS dão 8,5 ou mais e não resta nada grave. O mesmo problema duas vezes: outro caminho, e contar a ele.

## Onde está cada área
| Área | Estado |
|---|---|
| 1, 2, 3, 4, 5, 6, 12, 13, 14, 15, 16 (as notas estão no PROGRESSO) | NO RAMO |
| 7 Magia | rascunho a07; conserto 3 entregue; juiz do jogo 3 |
| 8 Habilidades ativas | rascunho a08; conserto 3 |
| 9 Habilidades passivas | rascunho a09; conserto 2 |
| 11 Luta | rascunho a11; conserto 2 |
| 10 Classes | só o desenho; começa quando 8, 9 e 11 fecharem |

## Gastar menos, com a mesma prova (31/12)
- Volta nova = agente NOVO com a ordem escrita em arquivo; não religar conversa comprida (só se o limite a cortou no meio). Quem procura ou conta é o Haiku.
- Ordem curta: o que mudou desde a última volta e os defeitos abertos. O relatório vai para arquivo; de volta, só a nota e os graves.
- Menos código: usar o que já existe antes de escrever função nova. Nunca cortar prova para gastar menos.
- Conversa comprida: atualizar este arquivo, enviar e abrir outra.

## Recomeçar (cinco minutos)
1. Partir do último commit de `claude/hopeful-ptolemy-0qwgl8` e criar o ramo da sua sessão a partir dele.
2. `bash motor10/projeto/etapa_variedade/guarda/SO_O_MESTRE/montar.sh PASTA_DE_RASCUNHO` recria as cópias (`wt/aNN`), os planos, as listas de defeitos e os roteiros.
3. Um subagente por área, com a ordem escrita por `node gen.js area_NN.js FASE VOLTA` (FASE: conserto, jogo, codigo).
4. A máquina tem 4 processadores: quatro ou cinco áreas ao mesmo tempo é o melhor; mais do que isso, as provas se atrasam umas às outras. Ordem: 6, 4, 16 e os dois arremates; depois 7, 8, 9, 11; por fim a 10 (`area_10_do_zero.js`, com a cópia `wt/a10` criada do ramo já junto).

## Juntar uma área (uma de cada vez)
- Cópia nova do ramo; `git diff --binary HEAD` da cópia da área; `git apply --3way --index`; as provas dela, `provas_ganchos.py` e as das áreas que ela toca (`roda_provas.sh`); `ensaio.py` em cópia do save; `entra60.py` (a entrada em 60 mundos). Depois commit, push e uma linha no PROGRESSO.
- As áreas 8, 9 e 11 nasceram em cima de RASCUNHOS de 4, 5, 6 e 7: ao juntar, comparar só com o commit pai do rascunho delas, e conferir as ligações.
- A 3 altera `medidas_feras.json`: antes de ligar `feras`, ver `../regras/03_INTEGRADOR.md`.
- Quando 4, 5 e 6 estiverem juntas: `provas_forja_outros.py` (o teto de 1,6 do corpo inteiro), `provas_chefes.py soma 400`, `provas_materiais.py forca=1500`.
- PROVA DA TELA DE VERDADE: abrir a luta por `ato.luta_nova`, ler `agora.linhas(S)`: toda opção oferecida é aceita digitada tal qual; nada que serve agora cai em "não agora"; a palavra NOME nunca aparece no lugar de um nome.
- Falhas antigas, iguais na partida: LE5, LE8, LE14 (leitura), CE8 (céu), CU7 e CU11 (únicas), VE10 (veio), B0 (provas.py). CE8 e LE* são da área 11.

## A onda final
Bateria inteira com a máquina livre (caça, masmorra, únicas e mundo passam de 90 minutos com ela cheia); ensaio de 30 a 60 dias em cópia do save MAIS NOVO (o jogador pode ter jogado noutro ramo: procurar o mais recente, a começar por `claude/upbeat-gates-tk18yx`); ligar `etapa_variedade.entra` e `FRENTES`; Ferroem não perde nada (`eu_3` igual); ritmo da fila das novidades; miudezas de `abertos/` e de `SO_O_MESTRE/abertos/`; REGRAS, GUIA_MUNDO, LEIA e MUDANCAS em dia; apagar esta pasta `guarda/`.

Da revisão de fora (31/12), também na onda final:
- `etapa_variedade.pronta()` barra a entrada enquanto `FALTAM` não estiver vazio: tirar cada área de `FALTAM` só ao juntá-la com as duas notas.
- No MESMO processo: mundo velho → novo → velho → novo, com todas as frentes de verdade (hoje `provas_ganchos.py` faz isso só com módulo de mentira). O velho sai igual, dado por dado.
- Matriz cruzada: essência + matéria + núcleo na mesma peça; duas essências opostas no corpo; nível baixo com peça alta e o contrário; foco de silêncio/vazio ao lado de mago amigo (hoje custa uns 10 pontos: decidir se é o desenho).
- Falhas da bateria: separar antiga, nova e mudada, contra o commit de antes da etapa. Tempo da virada por gancho, mediana e P95.

## O que nunca muda
Nada escreve em `motor10/mundo/` antes da onda final. Nenhum dado a mais em fluxo antigo. Sem o marco da etapa, o jogo sai igual, dado por dado. A prata do mundo é constante. Segredo nunca em texto público.
