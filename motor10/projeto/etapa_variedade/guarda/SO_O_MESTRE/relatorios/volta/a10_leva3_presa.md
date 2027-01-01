# Área 10, 3ª leva: o par `presa` (Flecha Só, Batida)
**Arquivos meus:** ramos_presa.py, tabelas_ramos_presa.py, provas_ramos_presa.py (modos `forca N`, `batida N`, `leito N`, `valor`), regras/10_ramos_chao.md, `'ramos_presa'` em tabelas_ramos.MODULOS.
**Linhas (variedade) em arquivo de outros:** luta.golpe e luta._turno (um golpe por rodada); caca._abre (grau C sozinho); caca.acerta, 3 pontos (para onde foi o que fugiu, sem rastro de sangue atrás dele); unica_oficio.surpresa (sozinho não surpreende); provas_ramos_chao.py linha 64 (agora exige o par dentro); docstring de tabelas_ramos_chao.py.

## Provas
provas_ramos_presa: 0 falhas, 39 s. As sete de fora (liga, ramos, ramos_mundo, ganchos, ramos_chao, ramos_oficio, ramos_rua) rodadas de novo no fim: ver a saída em scratchpad/s_*.txt.

## Medidas (4000 lutas, erro ±2,2)
- Flecha Só: Firmada −8,3 a +0,2 · remate com surpresa −4,0 a +7,0 · resposta (colado) −5,1 a +1,9.
- Batida: −3,9 a +7,0; resposta 0 por construção (as casas não mudam). Três números acima ou perto do teto de +5: espada+espada+arco +6,5 e +7,0; espada+arco+arco +4,0. Cabem só dentro do erro.
- De Todo Leito com a resposta: −0,1 (2x2) e −0,8 (2x3).
- Valor no ano (CONTA com suposições escritas em `valor()`, não jogo rodado): prova 0,3% (1,9% sem remédio), chão 5,9%, leito 0,5%. Nada a ajustar em ramos_chao.py.

## [muda]
- Flecha Só: o golpe único pesa mais (leve +100%, tiro +90%, pesada +60%, recarregar 0); o golpe olhado não erra e a proteção vale 70% (crítico passava do teto); remate sem turnos vazios, +3 no acerto.
- Batida: borda = longe/perto, só com o bicho rastreado; companheiros até 4 à frente, nunca a menos de 2 do inimigo; um só 1 atrás, e só se outro vai à frente (4 atrás dava +20). Saídas contadas só no ermo. Ele mesmo não muda de casa. "Tapar a saída" não entrou.

## Aberto
- Com peça de muito fio, o teto de +100% do grupo PEÇAS come a compensação da Flecha Só: ela enfraquece com arma boa. Não medido.
- Na lança e no machado 2x2 a Flecha Só perde 8,3 e 6,5: é o fecho que dói.
- Batida com um companheiro só quase não muda a luta (0); o que ela dá ali é o remate e a escolha do lugar.
- Estaca: rende menos do que as rondas custam (cerca de −500 de prata por ano na conta). Proposta: a ronda já trazer o monte.
- No começo rodei até 4 medições juntas, contra a ordem de 1; parei e segui com uma. Uma das tabelas ficou uns minutos com erro de sintaxe na cópia comum: quem viu falha de import em tabelas_ramos_presa naquela hora, era isso.
