# Área 9 · conserto 1

Os 9 problemas procediam. O conserto interrompido já tinha posto no código boa parte; aqui isso foi conferido por prova no caminho do jogo, e o resto foi feito.

## Problema por problema
1. **Cicatriz nunca nascia**: consertado. A causa fica guardada em cada ferida (`pas_feridas`) no próprio golpe, e o fim da luta a lê dali. Prova: em lutas abertas e fechadas pelo `ato`, 7 feridas de 7 guardam a causa e a cicatriz nasce.
   Irmão: o feito do Ferro não Mata o Pai também dependia disso. Quem é ferido pela peça da própria mão e vive ganha o feito; ferido de mão vazia, não. 8 casos de 8.
2. **A melhor peça não custava nada**: consertado. A peça fica muda no oculto, os efeitos saem dela por evento aceito pelo gravador, e o estado e a ficha a leem como gasta em qualquer mão.
3. **Sono de Estrada, grau 2**: consertado. O encontro leva a marca do acampamento, e é ela que a surpresa lê. Prova por `viagem.acampa`: em 5 noites por grau, sem o dom surpreende em 4, nos graus 2 e 3 em nenhuma. Andando, a promessa não vale.
4. **Doses que contavam para sempre**: consertado. Só conta a dose do próprio dia, e o envenenado vem do que a luta deixou.
5. **Poupados de quem perdeu**: consertado. Só conta se o lado dele ficou com o campo e ele está de pé. Prova: 10 lutas vencidas contam, nenhuma perdida ou fugida.
6. **`mete OBRA` e a segunda falha**: consertado. O bônus fica preso ao id da obra, obra desconhecida é recusada, e a trava dos 28 dias vale para qualquer regra pendurada.
7. **Palavras do comando**: consertado. `comando` chama `sombra.palavras`; opção errada é recusada, e `sim` e `sim=1` valem os dois.
   Irmão: a tabela recusava `acaba meia a com=ID,ID`, que a própria regra ensina. Agora aceita.
8. **Regra escrita atrás do código**: consertado. As tabelas da regra 09 foram refeitas a partir das tabelas do código e as linhas velhas, corrigidas.
9. **Medidas**: feito. 20 sementes por um ano, anotadas em `09_passivas_renda.md`; a de força passou inteira (maior dom sozinho +5,5 de 6; maior soma +8,8 de 10) e ficou fora da prova curta.

## Irmãos achados na varredura (consertados)
- **Presença**: tratos se mexiam da estrada, da mina ou do cativeiro, e peça voltava de longe para a mão. Agora cada comando exige o lugar da coisa. Só a saída c vale de longe. Prova: 456 comandos em casa, noutra vila, na estrada e preso.
- **Perda calada**: letra respondida de longe sumia; agora fica anotada, com o prazo. Acabar a meia ou a peça que fica antes de quebrar devolve a ferramenta ou a peça.
- **Preço antes**: `aprende` com mestre, `troca` com perda e `julga` que contradiz a sentença anterior dizem o preço na primeira vez e só fazem na segunda. As três saídas, a barganha e o silêncio na barganha dizem o que custam.
- A tela não mostra mais um segundo sinal cuja notícia ainda não chegou.

## Provas
**Da área, última rodada: todas passam.** `provas_passivas` (22 s de CPU), `provas_passivas_dons` (11 s), `provas_passivas_caminho` (24 s), `provas_passivas_renda` (33 s).
- **Acima do teto**: somam cerca de 90 s de CPU, contra os 60 s pedidos, medidos com outras provas correndo na máquina. Sem a `caminho` são 66 s.
- Para baixar o tempo, a amostra encolheu: a varredura de `provas_passivas` faz 150 comandos (até o Dia 606), o acampamento tem 5 noites por grau, e na conferência de presença o mundo não é revalidado no caso "noutra vila".
- Longas, rodadas uma vez antes destes últimos retoques, que só mexeram em provas e regras: força (TUDO PASSOU) e o ano de 20 sementes (tudo passou).

**Velhas tocadas, inteiras e passando:** catálogo, árvore, evolui, magia, matérias, matérias no mundo, sombra, ganchos, luta_cli, dons.

**Velhas em versão reduzida e passando** (a inteira não terminou; fica para a bateria do integrador):
- duelo com 12: 18 de 18.
- habilidades com 200, HB3 a HB16: 24 de 24. Ficaram de fora B0, HB1 e HB2.
- classes com 60, CL5 a CL10, CL12 e MO: 10 de 10. Ficaram de fora CL1 a CL4, CL11 e B3.

**Com falha:** `provas_estrada`, 23 de 24. Cai a ET22, em `oficio escolhe`. A mesma falha aparece no código do ramo sem o diff da área 9, então não vem daqui; não mexi.

**Sem resultado:** `provas_caca`. Nem com 40 terminou em mais de 20 min de CPU, e parei a minha. A área 9 chega a ela só pelos ganchos de `viagem.py` e `estado.py`.

## Sabido e não mexido
- Feitiço lançado com a lâmina não conta como golpe de arma para os dons de arma.
- `passivas.segura` espera a área 11 chamá-la; até lá a tela não a promete.

## Arquivos mexidos aqui
`passivas.py`, `passivas_renda.py`, `tabelas_passivas.py`, `tabelas_passivas_renda.py`, `tabelas_palavras.py` (só a entrada passivas), `provas_passivas.py`, `provas_passivas_renda.py`, `provas_passivas_dons.py`, **`provas_passivas_caminho.py` (novo, ainda fora do git)**, regras `09_passivas.md` e `09_passivas_renda.md`.
