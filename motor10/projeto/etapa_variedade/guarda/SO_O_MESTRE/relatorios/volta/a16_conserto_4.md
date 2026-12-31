# Área 16 — conserto 4

Cópia: /tmp/claude-0/s/431089497192/scratchpad/wt/a16/motor10. Sem commit; o save não foi tocado.

## A raiz: uma resposta só para "de onde sai, onde fica"
`oficina_viva.py`, bloco "DE ONDE SAI, ONDE FICA": `em_casa` (ele está na casa e livre?), `onde_esta`, `na_parede_longe`, `fora_da_mao` (arca + casa longe: a pergunta de todo gesto com uma peça dele), `_fica` (o que a casa faz ou recebe com ele longe fica nela) e `_recolhe` (volta à mão quando ele chega). As três partes da área passam por elas. As peças da casa ficam em `oficina_x.parede`; as que esperam por ele levam o modo `guarda`.

## Problema por problema
1. GRAVE, a carga muda com ele longe: consertado. Requisição: longe, ninguém leva nada, diz-se uma vez, e ao voltar ele tem uma semana inteira para responder; se o vento acaba antes, passou. Malho: longe, não gasta nem faz; diz-se uma vez. A peça do oficial vai à parede ou à guarda da casa, nunca à mão dele longe; o mesmo com a que a família devolve.
   OUTRO CAMINHO: a presença fora posta nos comandos e nas portas, e não na virada, que lia a carga por conta própria.
   Irmãos achados e consertados: a matéria que a mão velha salva, o Fogo Novo (cobrava e punha a mesa com ele fora), as parcelas do fiado de quem está preso ou fora, quem abriu porta e está fora, o balcão que sai ou a casa que se perde com peças na parede.
2. Parede usável de longe: consertado. De outro povoado, vestir, vender à loja, dar, `sinal`, `olha`, `entrega`, `casa cuida` e consertar respondem "está na parede da casa, em X". Quem o prende, rouba ou aposta com ele também não a leva. Em casa, sai da parede na hora. `ver` só lista o que ainda é dele.
   OUTRO CAMINHO: a arca já tinha a sua pergunta; a parede não tinha nenhuma.
3. `casa desce` com a casa vendida: consertado, recusa com o nome de quem a comprou.
4. `ver`, a porta: consertado. "À porta, em X"; de longe só a letra que vale por recado; preso ou na estrada, diz que não há como responder.
5. `entrega` com peça na arca: consertado, a mesma pergunta única.
6. `casa publica` sem fama: consertado, "nada hoje (você não tem fama a perder)".
7. Categoria no pedido: consertado, "de categoria X ou melhor".
8. Escola com mestre preso, longe ou morto: consertado. A turma para, o pão não se cobra, `casa escola` diz PARADA; ao voltar, perdem-se só os dias parados. Aluno preso ou fora não come nem se forma.
9. ELE sai no meio dos blocos: consertado em `anda`, que pergunta primeiro por ele. `casa publica` e `casa publica preco forjado` passaram a usar `anda`. A frase diz quem saiu.
10. Frases: consertado. A resposta à requisição tem a sua; toda recusa da área termina a dizer que nada mudou, numa porta só (`comando`).

## Decisão a confirmar pelo integrador: a prata
A NOTA fala em metal, prata e peça. Metal e peça seguem a regra à letra. A PRATA ficou como conta corrente: a paga da semana, a parte da venda, o fiado e o pão da escola correm com ele longe, porque a paga da oficina própria (regra anterior à área) sempre cobrou a bolsa de longe. Mudar só na área 16 deixaria duas regras. Está escrito nas regras. Os encontros marcados (peça resgatada, casa vendida, dívida do aprendiz) continuam a pedir os dois juntos.
Também por desenho: `lutas` abertas não contam como "fora" na virada (ele continua no lugar).

## Linhas em arquivos de outras áreas, com `(variedade)`
- `estado.py` (novo): `_presa` vale também para a peça que ficou na casa longe dele; a parte antiga passou a `_presa_mal`, e o gravador usa só essa.
- Nada mais neste conserto. As outras, já ditas antes, não mudaram. Vestir e vender foram cobertos pelos pontos existentes (`pode_vestir`, `vestiu`, `venda.recusa`, `obra.recusa`, `peca.vendida`).

## Provas
Novas: M8 (a virada: 9 estados dele × 35 dias, com a volta para casa; 6 estados do mestre da escola) e M9 (a peça na casa e os leves), em `provas_casa_presenca.py`; a `Vigia` ganhou a virada (nada da carga muda com ele fora, e o que a casa fez fica nela). Com `em_casa` desligada, a M8 e a Vigia acusam; com a pergunta da parede desligada, a M9 acusa.
Prova mudada: `provas_legado` 11 espera 192 dias em vez de 180, porque a turma agora perde os dias em que ficou sem mestre.
Área, na versão final, 0 falhas: presença 20 s, oficina_viva 59 s, marca_viva 50 s, legado 41 s, portas 36 s, letras 26 s (segundos de processador; oficina_viva está no limite dos 60 s).
Varredura longa (comandos de verdade, `estado.valida`, prata constante): 8 sementes × 400 dias sem erro; depois do último retoque, repetidas as sementes 1 e 5, sem erro.
Antigas, passam: casos, nome, quedas, oficio, reinos, reinos_leis, ganchos, pecas, mercado, bancada, tramas, materiais, estrada, boca, unicas_oficio, e duelo com N=30 (18 de 18; com N=300 passou do tempo de 15 minutos e não acabou). Correram antes de um retoque final de uma linha em `oficina_viva.py`, menos as que terminaram depois dele.
Não acabaram no tempo: `provas_unicas` e `provas_dons` (15 minutos cada); no que imprimiram, a única falha é a abaixo.
FALHA que já existia: `provas_unicas` CU7, a passiva `fogo_certo` não entra na conta. Dá igual no commit HEAD desta cópia, sem as mudanças da área.
`symtable`: nenhum nome inexistente. `mundo/`: sem mudança.
Regras escritas em dia: `16_oficina_viva.md` ("Quem está presente") e `16_legado.md`. `16_marca.md` não precisou mudar.
