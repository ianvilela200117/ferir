# 03. O que a área 3 deixa para quem junta as áreas

Não é regra de mesa. Cada linha diz o que falta, quem faz, e como se confere.

## A condição de entrada
A frente `feras` só se liga no mundo do jogador (`etapa_variedade.entra(E, frentes=('feras', ...))`) **depois** da área 1 (`tabelas_materiais.py` e `materiais.py`).
Sem ela, a parte tirada de quem tem nome fica numa conta à parte (`marca.chefes_partes`) e nenhuma obra a aceita: o conjunto não se forja, só o sangue tempera e só o rival tem peça.
Antes de ligar, nesta ordem:
1. `python3 provas_chefes.py materia`: as partes estão na tabela dos materiais, e a peça feita delas fala a essência.
2. `python3 provas_chefes.py soma 400`: a soma num corpo só (matéria + par + trio + núcleo) fica em até 1,6 da melhor peça. Sai com erro se passar. A de dois núcleos no mesmo corpo é outra conta, com o mesmo teto: `provas_nucleos.py pares CAT 1500 grava`, e a prova curta exige que esteja gravada e em dia. **Se passar, não liga:** desce o número da matéria ou o do conjunto, e roda de novo.
3. As medidas longas outra vez, porque a luta das outras áreas entrou por baixo delas (a carimbada não vê isso). Em segundo plano, sem folga; saem com erro se algum ficar fora:
   `python3 provas_nucleos.py medir 3 1500 grava` · `python3 provas_nucleos.py pares 3 1500 grava` · `python3 provas_nucleos.py engole 3 500 grava` (o Engole do golem, na grade de armaduras, níveis e fome) · os três com `4` e com `5` · `python3 provas_chefes.py medir 1000 grava`.
   A dos núcleos é a média de três sementes. O que ficar a menos de um erro da borda mede-se de novo com 4500 (`medir CAT 4500 grava ESPÉCIE`) antes de se mexer no número.
4. A prova curta: `provas_feras.py`, `provas_nucleos.py`, `provas_chefes.py`.

## Funções prontas que ninguém chama ainda
| Função | O que devolve | Quem deve chamar |
|---|---|---|
| `chefes.fogo(E, pid)` | verdadeiro se a forja de quem trabalha tem o fogo do Rescaldo | área 4, na saga da Mítica, ao perguntar pelo fogo que não é comum (`04_oficios.md`, a linha `fera` dos fogos) |
| `nucleos_mundo.dado_ef(E, pid, k, cat, promessa)` | os efeitos de nascer um núcleo dado por criatura viva, com a promessa; quem chama aplica | área 4, na saga (o núcleo `dado` com promessa); áreas 14 e 15, quando a cena ou a trama faz um bicho vivo dar o seu. Quebrada a promessa: `nucleos.py quebrou ID` |

## O que outro módulo precisa saber
- `obra.fechou`: quem devolver matéria de obra perdida soma o que devolveu em `o['volta']`, e pendura-se antes da ordem 55. É nela que o trio de Mestre Ontem lê o que ainda falta; quem não somar cria matéria do nada.
- `luta.solta` (ponto novo, em `ganchos.py` e no `magia.comeco`): fala quando o feitiço longo vai sair, e o texto devolvido o tira (a Mana já foi). O `luta.vai_lancar` só fala no começo dele. O Engole ouve os dois.
- `f['var_lance'][k] = [a peça de onde sai ou None, se é o cheio, a casa]` (o `magia.lanca` escreve antes do `luta.vai_lancar`, só na luta em que alguém tem núcleo, `S['nuc']`): como f lançou k da última vez. Quem fizer conta do feitiço antes de ele sair passa a peça ao `magia.conj`, que sem ela conta pela mão.
- `luta.opcoes`: a `ordem` tem de ser a frase exata que a `luta.ordem` aceita, com o nome de alguém que está ali, nunca `ALVO`. A tela testa cada uma numa cópia da luta.
- `ato.luta_nova`: quem abre a luta de um dos que têm nome diz o lugar em `chefe_onde` (o `enfrentar` já diz). Sem isso, só o ermo e a masmorra se acham sozinhos.
- `medidas_feras.py` e `medidas_feras.json` são da área 3: a medida longa escrita, com a carimbada do que ela mediu. A prova curta falha se um número dos núcleos ou dos que têm nome mudar sem nova medida, e se a lista da fome em `03_nucleos.md` (capítulo 4) deixar de dizer o que a medida diz: aí se corrige a lista. Quem mexe num só pode medir só esse (`medir 4 3000 grava ESPÉCIE`). As sementes são sempre as mesmas, para o comando repetir o número escrito; `semente=N` confere com outras.

## Na junção com o ramo principal
- `nucleos_luta.py`: no ramo principal `_esta` passou a receber `(S, e, estado)`. A linha do Sopro (`_sopro`) e a do Acende Tudo chamam `_esta(e, 'encharcado')` e `_esta(f, 'encharcado')`: juntar com `S` na frente nelas todas (`grep -n "_esta(" nucleos_luta.py`), ou o Sopro quebra a luta.
- `agora.opcoes` chama `nucleos_luta.nas_ordens(S, f, out)` (o aviso da Boca de Lodo): a linha tem de ficar.
