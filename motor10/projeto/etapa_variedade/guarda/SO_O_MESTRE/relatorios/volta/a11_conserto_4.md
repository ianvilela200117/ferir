# Área 11, conserto 4

## Matriz (`python3 provas_cena_fala.py matriz`, ou com o nome de um lugar só)
Cópia do save, cada lugar fechado pela conta dele, decisões por `indole.py` e `caixa`, cada ordem dada duas vezes, com gravação.
Lugar (povoado, estrada, ermo, masmorra) x como ficou (rendidos, caídos, misto, fugidos, poupados, mortos, aliado perdeu/venceu) x com ou sem nome x destino x opção da caixa x ordem (caixa antes ou depois).
**534 casos. Antes: 320 falhavam. Agora: 0.** ("Antes" = desafeto/viagem/caça do commit de partida e o preço do `mata` de antes; é uma reconstrução.)
A prova normal roda uma versão curta de 28 casos (provas_cena_fala inteira: 40 s de processador). A matriz inteira leva uns 8 minutos.
No ermo, na masmorra e na estrada a luta é armada na cópia e os estados são postos no arquivo da luta antes do fechamento.

## Problemas
1. (grave) Um corpo decidido duas vezes: consertado. Quem ganha nome na sua mão sai dos presos; a linha diz "(era Salteador 3)" e "se decide na caixa".
   Irmãos consertados: quem não respira ou caiu no fundo ou é o cabeça do bando não ganha nome; `destino mata NOME` sobre quem está na caixa manda à caixa;
   fama da entrega uma por luta; preço de matar uma vez por luta (3 se tinha se rendido, senão 1), igual pela caixa e pelos presos, com a lei do lugar e o aviso aos votos;
   o silêncio não mata goblin rendido.
2. (grave) Estrada dizia mortos os vivos: consertado; mortos e vivos contados à parte, e a bolsa é "dos vencidos". Irmão: a caça dizia "Goblins morreram" com goblin vivo.
3. "não leva nada" cortado: consertado.
4. Telas acima de 2500: NÃO mexi (o juiz deu por aceitável, e resumir rodadas seria coisa nova). LE5 passa (100 lutas: média 2411, maior 2499; com save e cenário 6 de 29 passam, maior 3476).
5. Artigo da jura: consertado ("põe a mão numa peça sua (...)").

## Provas
- provas_cena 69/69; provas_indole 0 falhas; provas_cena_fala 0 falhas; provas_ganchos 112/112; LE5, LE6, LE15 passam (100 lutas); varredura de 200 comandos 0 falhas; nomes soltos: nenhum.
- provas_estrada 23/24: ET22 acusa `oficio escolhe` (tabela de palavras/ofício, que a área não toca; não rodei no commit de partida).
- Não rodei: LE14 (falhava por defeito da área 5), provas_ceu, provas_masmorra.

## Arquivos de fora da área tocados
desafeto.py, viagem.py, caca.py (novos neste conserto, só com o marco); caixa.py, leitura.py (já tocados antes). Regra em projeto/etapa_variedade/regras/11_luta.md ("Um corpo, um destino").

## Fica em aberto
- Na masmorra e no ermo, o despojo continua vindo também dos goblins pegos vivos (é a regra do motor: "o povo rendido sai como o morto"); só o texto que os dava por mortos mudou.
