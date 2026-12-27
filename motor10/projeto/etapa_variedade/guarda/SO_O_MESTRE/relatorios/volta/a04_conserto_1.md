# Área 4 (ofícios) · conserto 1

## Ponto de partida
O conserto interrompido já tinha os quatro problemas mexidos; a prova da área passava (saga, alta, outros). Conferi cada um, não desfiz nada.

## Os problemas abertos
1. Saga travada com a segunda vigília perdida no bloco trabalhado (GRAVE): CONSERTADO. A perda é contada em `forja_saga._vigilia_perde` (ponto `bloco.passou`, evento próprio, depois de cada bloco PARADO), nunca no evento do bloco trabalhado. Prova S14 pela linha de comando: 2, 3, 4 e 7 blocos, 1ª e 2ª vigília, com e sem guarda. Todo avanço de relógio com personagem vivo passa por `ato.passa`.
OUTRO CAMINHO: em vez de acertar o `pede` dentro do evento do bloco trabalhado, a perda saiu desse evento (achado já feito pelo conserto interrompido; conferido agora).
2. Largada antes da 1ª martelada sem dizer que o preço não volta: CONSERTADO (quadro e largada dizem; o preço fica pago e não se cobra outra vez). S14.
3. `escolhe` de longe: CONSERTADO (`forja_alta._de_longe`: número, lugar, `larga`). F23e.
4. `na-mao` sem `com=` ou com nome errado: CONSERTADO (lista quem aqui aceita). F23e.

## Irmãos achados nesta volta (decisões c e d), consertados
- A saga podia levar ao fogo, como preço "a melhor obra", uma peça que estava num ajuste/gravação ou na bancada de outro. Agora recusa e diz a obra.
- `saga desfaz` destruía peça que estava numa obra aberta. Agora recusa e diz a obra.
- A palavra cumprida (`saga cumpre`, luta ou morte) troca o código da peça: a obra aberta nela ficava apontando o código velho. Agora segue a peça (`forja_saga.troca_peca`).
- Vampiro ao meio-dia e espectro: a obra andava 0 blocos sem dizer como andar. Agora a tela diz o comando (esperar um bloco / outro dia).
Provas novas: S16 (saga) e um trecho no F24d; regra em `regras/04_obra.md`.

## (c) Do que uma obra em curso depende (provado em categorias 3, 4 e 5)
Pessoa (mão do núcleo: morta, longe, criança, sem querer; guia da reforja: morto, longe), núcleo (vendido, sumido, calado), matéria (entrou ao abrir), prata (guia), lugar, oficina, saber/mão, estação, hora (vampiro/espectro), outra obra na mesma peça, código da peça, a peça (ajuste, gravação, reforço, reforja: sumida, vendida, com outro). Em todos a tela diz a saída e `oficio.py larga` solta (F23a-e, F24c-d, S14, S16). Fregues, quem perguntou e apuro: toda pergunta tem saída sem custo (F23b). A tabela está em `regras/04_obra.md`, "Nenhuma obra fica sem fim".

## (e) Chaves na tela
Percorri as chaves de custo, perda e chance das três tabelas da área contra o código: todas têm linha na tela. Nada a mudar. (`FALHAS_TETO`, 60, é só limpeza interna do registro.)

## Varredura
- symtable nos módulos da área e nos tocados: nenhum nome global inexistente (pyflakes não há).
- Saga: 4 x 250 comandos de verdade, sementes 41 a 44: limpo. A única falha na primeira rodada era do roteiro de sorteio (ele entregava o núcleo da obra a um morto por escrita direta), corrigido no meu rascunho.
- Ofícios e reforja: F23d com 500 e F16 com 900 e 500 comandos, outra semente: limpo. Varredura própria pela linha de comando (`faz`, `manda`, `forjar`, `continua`, `falha`, `larga`, `ver`, `ato`): 1900 comandos, sem exceção, campo recusado, valida ou prata. Os verbos `da`, `quebra`, `abre` quase não passaram nela (sorteio fraco); quem os cobre é a prova da área.

## Provas (depois de tudo)
| prova | resultado | CPU |
|---|---|---|
| provas_forja_alta.py | 0 falhas | 29 s |
| provas_forja_saga.py (S1 a S16) | tudo passou | 34 s |
| provas_forja_outros.py | tudo passou, com a linha PENDENTE do teto 1,6 (do integrador) | 5 s |
| provas_oficio.py (antiga) | 57 de 57 | 81 s |
`provas_unicas_oficio.py` é biblioteca do `provas_unicas.py` (do integrador): não rodei.

## O que fica
- A prova da área soma 67 s de processador, um pouco acima dos 60 (medido com a máquina carregada). Não cortei prova.
- Nada escrito em `mundo/`; sem commit.
