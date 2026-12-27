ÁREA 7 (Magia), cópia __SCRATCH__/wt/a07/motor10. Os 12 problemas foram conferidos: 1 a 10 consertados; 11 e 12 eram para vigiar e aceitar. A prova da área passa 28 de 28 em 57 s de conta.

**A GRADE (`provas_elementos_grade.py`, nova)**
- Mede os 22 feitiços que decidem luta, em 232 cenas cada: nível 20 e 50; 1x1, 2x2 e 3x3; couro, malha, placa, mortos, misturados e magia; mesma categoria e uma acima; perto e longe; amigos de couro ou de arco. Os outros 5 dos 27 não decidem luta.
- São três mãos (robô, ordem escrita, tudo o que a tela oferece), mais o espelho, em que quem lança é o inimigo.
- Resultado: cerca de 12 mil medidas e mais de 200 mil lutas, **nenhuma acima de +20 mais dois erros**, com 400 lutas em toda suspeita.
- Sete cenas ficaram entre +20 e +25 com 400 lutas. Repetidas com 1000 lutas e outro dado, nenhuma passou de +20,0.
- A inteira foi rodada em partes, não num comando único de `fundo`. A trovoada, a rédea, a hora-surda, a enxurrada e a sombra-a-sombra foram remedidas com a regra final. A saída está em `projeto/etapa_variedade/regras/07_grade_SO_O_MESTRE.txt`. As cenas fortes e o corte sem folga também passaram.

**PROBLEMA POR PROBLEMA**
1. **voz-de-dentro (grave): consertado.** Tem defesa de Firmeza, com desconto quando o motivo está certo. Quem é de nível ou categoria acima só hesita um turno. Vale uma vez por luta, de cada lado. Maior da grade: +20,0 (robô), +9,9 (ordem), +9,5 (oferta).
2. **trovoada contra 3 de placa: consertado** (ver 6).
3. **risco-de-sal: consertado.** Há um só por vez, e o morto cruza pagando. Contra múmias com arqueiros, com 1000 lutas: +16,6 e +17,2.
4. **Nome revelado antes de sair: consertado.** Aparece `uma palavra que você não conhece` até sair, também em `enquanto-eu-rezar` e `volta-para-casa`. O nome vazava ainda na previsão da tela, e isso foi fechado.
5. **Provas que não mediam: consertado.** O EV5 mede dentro do ponto certo; o EV4 usa o funil da grade, até 400 lutas; a saída está guardada.
6. **trovoada (grave): consertado.** Maior da grade: +13,0 (robô), +12,8 (ordem), +18,2 (oferta). Na cena dela, +17,6.
7. **Terceira mão: consertado.** O teto vale também nela. Os feitiços que perdem muito fora de hora trazem na frente da linha `agora não paga: quer ...`.
   - A grade achou quatro irmãos do mesmo defeito: rédea-do-vento +31, enxurrada +31, sombra-a-sombra com dois +33, hora-surda +26.
   - A rédea e a hora-surda valem agora uma vez por luta. A enxurrada fere e arrasta cada um uma vez só. O mesmo alvo só é pego pelas costas uma vez. O vento tira 1 casa só do primeiro passo de cada turno.
8. **ferrugem repetida: consertado.** Não é oferecida de novo à toa.
9. **Alvo caído antes da vez, com ` e depois `: consertado.** A ordem de baixo assume no mesmo turno.
10. **Cauda em `espreitar` e no prego: consertado.**
11. **sombra-a-sombra e hora-surda: vigiadas na grade.** Com 1000 lutas, no máximo +17,6 e +16,7.
12. **chama-mão e hora-surda fora da mão do robô: aceito.** É de propósito e está escrito na regra.

**OUTRO CAMINHO:** voz-de-dentro: em vez de baixar número por cena, quem ouve ganhou defesa, limite por nível e categoria, e uma vez por luta. O teto foi conferido na grade, não na cena do autor.

**OUTRO CAMINHO:** trovoada: o total ainda crescia com os corpos porque o raio **saltava de placa em placa** com metade do dano (regra em `elementos.py`), o que valia até +11. O raio da trovoada não salta mais. O primeiro é 1d6 e tira a ação; os outros são 1d3, em qualquer corpo. O robô só a chama com o ferro deles longe e os seus batendo de longe.

**OUTRO CAMINHO:** risco-de-sal: cobra uma fração da vida de quem cruza, em vez de barrar o caminho.

**CHECAGENS**
- **symtable:** nenhum nome inexistente nos módulos da área.
- **Varredura:** mais de mil comandos de verdade em pasta temporária. Nenhuma exceção, `estado.valida` vazio, prata constante no mesmo dia. A única cobrança em prata é a da `raiz-mestra` (6), já dita na regra.
- **Antigas que passam:** `provas_elementos` e `provas_magia` (rodadas de novo depois das últimas regras); `provas_ganchos`, `provas_feiticos` e `provas_magia5` (rodadas antes delas).
- **Antigas que falham, sem relação com esta rodada:**
  - `provas_reacoes` (5), `provas_estados_var` (3) e `provas_feras` (4) falham igual no commit HEAD, sem a área 7. Nas duas primeiras, "olhar" a tela grava `nuc_ok` na luta (`nucleos_luta.py`, linhas 45-46).
  - `provas_leitura` (LE5, LE8, LE14) falha igual na cópia de antes desta rodada; não a rodei no HEAD.
- `mundo/` da cópia está intocado. Não houve commit nem push.

**ARQUIVOS** (em __SCRATCH__/wt/a07/motor10/)
- `elementos_var.py`, `tabelas_elementos_var.py`, `elementos.py`, `magia.py`
- `agora.py`, `leitura.py`, `luta.py` (só linhas marcadas)
- `provas_elementos_var.py`, `provas_elementos_grade.py`
- `projeto/etapa_variedade/regras/`: `07_magia_var.md`, `07_magia_var_SO_O_MESTRE.md`, `07_elementos.md`, `07_grade_SO_O_MESTRE.txt`

**PARA O INTEGRADOR**
- O conserto do `nuc_ok` não é da área 7 e continua aberto.
- Se um número destes mudar, rode `python3 provas_elementos_var.py fundo partes=N` em segundo plano. Aqui a grade levou perto de 5 horas de relógio somadas, com a máquina carregada.