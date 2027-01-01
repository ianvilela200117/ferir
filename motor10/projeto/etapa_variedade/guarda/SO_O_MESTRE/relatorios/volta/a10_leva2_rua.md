# Área 10, segunda leva, parte RUA (balcão, chave, folha, altar, conta, jura)

## Entrou (7 lados)
fianca, novidade, selo, folha_rasgada, propria_conta, conta_alheia, cobra_jura. Comandos: fianca, troca, novidade, sela, soltar, compra, contrato, jura.
Ordens de luta: selar, arrancar o feitiço, pago eu, paga NOME, cobrar a jura de X.

## Saiu
chave (chave_casa, sem_telhado): não há furto nem dono no motor. altar (altar, adro): o interdito não teria efeito. 11 pedidos, 7 entregues, 4 fora.

## Arquivos (em scratchpad/wt/a10/motor10)
ramos_rua.py, tabelas_ramos_rua.py, provas_ramos_rua.py, projeto/etapa_variedade/regras/10_ramos_rua.md.
provas_liga.py: a cópia de /home/user/ferir/motor10/ não aparece no git status (já é igual ao rastreado ou ignorada); só rodei. Nada escrito em mundo/; sem commit.

## Defeito meu achado pela prova (consertado)
A ordem da Folha usava a marca interna 'ramo', que ramos.py engole: arrancar nunca saía. As medidas de força antigas da Folha (0) não valiam; refeitas.

## [muda], com a medida
- Selo: `selar` sem gastar ação. Com 1 ação: -25% no 1x1.
- Conta: enche fôlego e Mana na hora. A devolução no fim da rodada dava ganho 0.
- Jura, remate: cobrar sem gastar ação. Com 1 ação: -49% no 1x1.
- Selo fecha = não lançar no osso; Folha fecha = não canalizar feitiço longo.
- Própria Conta, remate: compra só dívida. Jura: só paz/fica e o Mestre marca a quebra (`jura viu`). Novidade: venda a cada 28 dias (desenho 7). Fiança: lugar dá +2 na fala.

## Provas (resultado real)
- provas_ramos_rua.py: 0 falhas, 33 a 44 s.
- forca 1000 (erro ±4), Firmada/remate, 1x1 2x2 2x3: Selo +1/+1, -1/-1, +2/+2 · Folha 0/0, 0/0, +1/+4 · Própria +2/+2, +2/+2, 0/0 · Alheia 0, 0, -1.
- forca 4000 (±2) Jura, remate: +7,0 / +5 / +1. O 1x1 está no teto, sem folga. (A 1000 tinha dado +9.)
- Com a resposta (ninguém lança): Selo 0, Folha 0. Os outros lados não têm medida separada "com resposta".
- provas_ramos: 0 falhas. provas_ramos_mundo: 0 falhas. provas_ganchos: 114/114. provas_liga: 22308 chamadas, 0 erradas.
  (Rodadas com os outros três ainda editando a cópia; o integrador deve rodar de novo no fim.)

## Limites da prova
- Robô usa nas lutas: Própria Conta 2 de 12, Conta Alheia 1 de 12 (pouco, mas usa).
- A matriz cobre viagem, preso, masmorra, caça (sorteio), luta aberta e morto (direta); não há caso próprio "estrada" nem "longe".
- 40 dias só com a Fiança; Jura e Própria Conta, 12 dias. Sem prata em todos; "sem metal" = carga zerada.
- Valor entre os dois lados (<15%): não se mede em prata (um lado não mexe com prata). Nada cria prata.

## Linhas a pedir (arquivos de outros)
- tabelas_ramos_mundo.py, linha 7 (comentário): "ramos_rua conta: pedido_ok, chegou, ..., tem_quem, ... (trocam os do desenho)" está velha. O certo: ramos_rua escreve
  noticia_levada, guardou_estranho, errou_e_viveu, pagou_podia, pagaram, provou_quebra; os FEZ do mundo valem como estão.
- ramos_mundo: `promessa_cara` não é escrito por ninguém (a Fiança só abre pelas 15 vendas). Escrever ou tirar da linha FEZ['fianca'].
- integrador: conferir o bloco de ajuda/palavras dos comandos novos (fianca, troca, novidade, sela, soltar, compra, contrato, jura).
- ramos_rua.py envolve RM.vira (chama o original e depois a virada destes lados); se a parte do mundo preferir um ponto em ganchos, trocar.

## Memória
Nada novo a guardar.
