# PASSAGEM · continuar a etapa da variedade em outra conversa (27/12/2026)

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
| 1 Materiais 8,7 · 2 Efeitos 8,8 · 3 Monstros 8,6 · 5 Armas 8,6 · 12 Reinos 9,0 · 13 Lugares 8,7 · 14 Gente 8,9 · 15 Missões 9,0 | NO RAMO |
| 4 Ofícios | rascunho a04; última nota 8,2 (1 grave); conserto interrompido no meio |
| 6 Equipamentos | rascunho a06; 8,6 e 8,3 (1 grave); conserto interrompido no meio |
| 7 Magia | rascunho a07; 8,0 e 7,4 (3 graves); conserto interrompido no meio |
| 8 Habilidades ativas | rascunho a08; 6,8 (3 graves); conserto interrompido no meio |
| 9 Habilidades passivas | rascunho a09; 5,0 e depois 7,2 (3 graves); conserto interrompido no meio |
| 11 Luta | rascunho a11; 6,8 (3 graves); conserto interrompido no meio |
| 16 Oficina | rascunho a16; 7,4 (3 graves); conserto da raiz interrompido no meio |
| 10 Classes | só o desenho; começa quando 8, 9 e 11 fecharem |
| Arremate da 3 | rascunho c03; 8,9, nada grave: pode ser junto depois de conferir o que o último conserto mexeu |
| Arremate da 5 | rascunho c05; conserto feito, falta o conferente |

## Recomeçar (cinco minutos)
1. Partir do último commit de `claude/funny-faraday-k53wak` e criar o ramo da sua sessão a partir dele.
2. `bash motor10/projeto/etapa_variedade/guarda/SO_O_MESTRE/montar.sh PASTA_DE_RASCUNHO` recria as cópias (`wt/aNN`), os planos, as listas de defeitos e os roteiros.
3. Com a ferramenta Workflow: rodar `area_04.js`, `area_06.js`, `area_07.js`, `area_08.js`, `area_09.js`, `area_11.js`, `area_16.js`, `arremate_03.js` e `arremate_05.js` só pelo `scriptPath` (os dados já vão dentro). Sem ela: um subagente por área, com o mesmo texto do roteiro.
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

## O que nunca muda
Nada escreve em `motor10/mundo/` antes da onda final. Nenhum dado a mais em fluxo antigo. Sem o marco da etapa, o jogo sai igual, dado por dado. A prata do mundo é constante. Segredo nunca em texto público.
