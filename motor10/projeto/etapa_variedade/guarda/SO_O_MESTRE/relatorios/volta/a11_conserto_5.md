# Área 11, conserto 5

OUTRO CAMINHO: antes cada porta ligava-se a outra por um remendo (`com_nome` nos presos). Agora há UMA conta: `cena_fala.destino_de(E, pessoa)` (na mão, na caixa, preso, morto, livre), consultada por todas as portas; `fecha_ef` fecha as outras quando uma decide; e `luta/conta` guarda, por luta, a fama da entrega, o preço de matar e a lei, uma vez por qualquer porta.

## As portas (grep) e o que mudou
- `caixa.py` (responde, vence): recusa ou fecha sem efeito o pedido que outra porta já decidiu; ao valer, tira a pessoa dos que se podem levar.
- `indole.py destino` (presos sem nome, e quem tem nome): consulta a fonte; matar caído com nome custa 1, e não 3; a lei vale também ali; o rendido de dias atrás já não se mata.
- `tramas.py prende` / `entrega casa|solta` / fuga / sumir sem comida / peça da desforra (quedas.py): prender fecha o pedido da caixa sem prêmio nem preço; preso não caça; solto conta como solto na caixa (2ª vez: 1 em 4 jura); devolvido ou fugido volta a caçar. Não se prende duas vezes o mesmo.
- `desafeto.py` (nasce, contas, decide, virada): quem VOLTA também leva a marca de rendido e do lugar da luta; quem ficar "na mão" sem pedido e sem estar preso segue a vida no dia seguinte.
- Duelo: quem vence já não recebe a oferta de prender o outro (o duelo já decidiu). MUDANÇA PEQUENA NA ÁREA 15.
- viagem, caça e masmorra só fecham pela mesma conta; não decidem pessoa com nome por si.

## Problemas
1. (grave) consertado, com os irmãos: fama da entrega uma vez; rendido diz "se rendeu" e custa 3; presos + caixa somam o maior preço; a palavra quebrada na luta já conta; a lei é a do lugar da luta (e não a do povoado de onde ele saiu).
2. (leve) o desafeto na conta dos vivos: consertado.
3. (leve) de chapa em quem foge: consertado (rende). Sangramento ainda derruba: o desenho aceita.
4. (leve) bando menor que a luta: consertado ("2 salteadores saem do bando da estrada: era tudo o que ele tinha").
5. (leve) a lei dita antes: consertado nas duas telas, só em povoado com quem veja.
6. (leve) a recusa que se contradiz: consertado (só lista o que ainda serve).
7. (leve) telas acima de 2500: não mexi; o juiz diz que nada é obrigatório.

## Matriz (`python3 provas_cena_fala.py matriz`, ou com o nome de um lugar ou de uma origem)
- Lugar x como ficou x destino x caixa x ordem: 534 casos, 0 ruins.
- NOVA: de onde vem a pessoa (nome da luta, desafeto que volta pela estrada, desafeto na cena, prisioneiro já guardado, companheiro, gente) x rendido/caído x os outros x 2 portas em cada ordem x 30 dias: 1584 casos. Na corrida inteira, 36 casos ruins, todos de `nome_da_luta`: era erro da prova (punha os outros no estado errado), não do jogo. Corrigida a prova, rodei de novo só essa origem: 400 casos, 0 ruins. As outras cinco deram 0 na corrida inteira.
- A pessoa "nova", sem nome, só tem uma porta (`destino`): está coberta pelos 534.
- Os 30 dias correm pelas viradas da caixa, do desafeto, das quedas e da fala, e não pelo dia inteiro do mundo.

## Sem o marco
36 histórias (cena e estrada, 4 estados, a/b/c, 4 dias) no código de partida e no de agora: telas e estado inteiro iguais, byte a byte.

## Provas
provas_cena 69/69; provas_cena_fala 0 falhas (54 a 72 s de relógio, conforme a carga da máquina; não medi o processador na última); provas_indole 0; provas_ganchos, provas_tramas, provas_quedas, provas_luta_cli passam; varredura de 250 comandos e 34 lutas: 0 falhas; nomes soltos (symtable): nenhum.
Cadeia pela linha de comando (prende, caixa, entrega, prende outra vez): cada porta recusa o que a outra já decidiu.
provas_duelo 18/18; provas_estrada 23/24 (ET22 `oficio escolhe`: o juiz viu que já falha no commit de partida).
Não rodei: provas_ceu, provas_leitura, provas_caca, provas_masmorra.

## Arquivos mexidos
cena_fala.py, desafeto.py, quedas.py (área 15, só com o marco), caixa.py, viagem.py, cena.py, provas_cena_fala.py, regras/11_luta.md.
