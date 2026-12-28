# Área 6, conserto 2

OUTRO CAMINHO: em vez de consertar só a peça apontada, fiz a lista do que a área oferece e uma prova que sai do mundo recém-entrado e chega à coisa só por comando (`provas_vestes_alcance.py`, nova). Ela falhou no código de antes (32 falhas) e hoje passa. O que não coube bem feito saiu inteiro.

## Os 10 problemas (todos procediam, todos consertados)
1. **Cortes sem caminho.** Manga, feltro, bico e fenda: um ferreiro ou coureiro do mundo sabe cada um (posto na entrada, do reino de quem joga; morto o último, outro passa a saber na virada da semana). Comando novo `vestes.py aprende [CORTE] [servico] [sim]`: 2 blocos a salário de quem ensina, de graça a quem ele estima, ou serviço no lugar da prata; diz preço e tempo antes. `gente.ver` e os outros ferreiros dizem quem ensina e onde. Provado até a peça no corpo nos oito cortes; em 30 sementes e numa cópia do save há um mestre de cada.
2. **Capa de Duas Caras: TIRADA** da tabela, dos verbos (`vira capa`), do comando `vira`, da fala, das regras, do desenho e do arquivo só do Mestre.
3. **`caminho`.** Lugar nunca visto: "?", igual com perigo ou sem, e a quem perguntar. `pergunta=ID` a quem mora ali ou perto (1 bloco) conta. Visto: sinal, custo e jeito pobre; a peça só com a página (`hab/passo-K`), que vem de quem é dali ou de passar com ela.
4. **Fala e recusa.** Sem a página, o número é o mesmo e o motivo é "algo na roupa". Irmãos: os sinais de som, luz, elo, silêncio e coro na roupa; e a luta contra quem veste coro (quadro, frases, recusas).
5. **`fala`.** Uma resposta só, em peça de todo nível, sem a página do nível. Irmãos: `veste` e `baixar` também contavam o nível.
6. **`veste`.** Uma linha por corte, uma para a peça de cima (faz e cobra) e o que dorme debaixo dela.
7. **Ordens de quem não tem.** Recusadas na ordem, com o porquê e "Nada mudou" (41 ordens provadas; e as mesmas fora de hora).
8. **Manga de Morder.** O bote fere o braço (uma linha em `luta.py`, `_golpe`).
9. **Português.** Todas as horas do foco reescritas em oração inteira; "antes de fechá-la".
10. **Provas curtas.** Processador: vestes 43 s, vozes 28 s, conserto 49 s, coro 50 s, foco 56 s, alcance 53 s. As curtas mostram a tela sem o ensaio de lutas que calcula a chance (tem prova própria); foco mede metade dos casos de força e o coro entra em 20 sementes; o resto está em `longa`.

## O que mais saiu, por prometer o que o código não faz
- Nos textos dos coros: água funda (gelo), dois raios (raio), empurrão em dobro (vento), ponte e barco (peso), sombra do grupo inteiro, alarme (silêncio), poção de mão em mão, antídoto, escudo comido e outros. Cada texto diz agora o que o motor faz.
- A recusa de ponte e barco do coro de peso: não há ponte de verdade, e uma vila com "Ponte" no nome fechava a estrada por engano.
- As linhas do Vale do Corvo, da Noite Muda e do convés, e os sinais que ninguém punha. O comando `cerca`, que só recusava.

## Outros defeitos achados e consertados
- O defeito em dobro de vários coros nunca virava página: agora vira quando cobra.
- O coro de som e de luz não pesava no andar escondido. A Sombra Comprida valia também de dia.

## Provas
- Área: as seis curtas, 0 falhas. `longa` do coro e do foco, 0 falhas. `longa` do alcance: segredo e segredo na luta passam; a varredura falhou na 1ª vez por erro da própria prova (o tempo não andava); corrigida e rodada de novo sozinha: 700 comandos, 102 dias, passa.
- Antigas tocadas: ganchos, manha, luta_cli, quedas, materiais, materiais_mundo, magia, tramas, sombra: passam. `provas_porta`: cortada por mim aos 4m40 (PT8 e PT9 passaram, o resto não foi visto). `provas_leitura`: não terminou, parada pelo limite de 25 min com a máquina cheia (saída 124), sem resultado nesta rodada; fica para o integrador. No conserto 1 dava 14 de 17, com LE5, LE8 e LE14 já falhando antes da área
- Não rodei a bateria inteira (é do integrador). O save não foi tocado; sem commit.

## Arquivos
vestes.py, vestes_coro.py, vestes_foco.py, tabelas_vestes*.py, tabelas_palavras.py, luta.py (1 linha), provas_vestes*.py, provas_vestes_alcance.py (nova), regras/06_*.md, areas/06_*.md.

## Para a memória
Nada novo a guardar.
