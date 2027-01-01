# Área 10, parte 1 — relatório do programador

Cópia: /tmp/claude-0/s/431089497192/scratchpad/wt/a10/motor10 (sem commit; mundo/ não foi escrito).

## Arquivos
- Novos: ramos.py, tabelas_ramos.py, provas_ramos.py, projeto/etapa_variedade/regras/10_ramos.md.
- Tocados (1 a 3 linhas, "# (variedade)"): classe.py (firmou e o nome do lado na linha da classe), materiais.py (barril vale como rio), oficina_viva.py (quem vigia o fogo dorme em casa), passivas.py (requisito `ramo:K`).
- tabelas_segredo.py: bloco RAMOS preenchido.
- reinos_vida.py aparece modificado no git e não é meu (parte 2, suponho).

## O que entrou
10 lados em 6 perguntas: Fila, Peça Só, Águas, Fogo Só, Arraial, Ferro Partido, Porta, Praça, Bainha, De Um. Comandos: ver, escolhe, plena, agua, retempera, fogo, risca, fila, arraial, ferro, guarda (mais os da parte 2). Na luta: ordens e robô, pela porta ato.luta_nova + agora.linhas.

## O que ficou de fora (inteiro, não é oferecido)
- 27 lados: molde, letra, frio, pele (pares da entrega a) e os pares presa, prova, chão, balcão, leito, chave, altar, folha, conta, jura (entrega b).
- A água "chuva de trovão" (o motor não tem esse tempo): 8 águas.
- Simplificações e [muda]: lista completa em regras/10_ramos.md, "Mudanças ao desenho". A maior: Ferro Partido deixou de ser "dano pela metade, arma perde 4" (medido: -29 pontos); agora o golpe fere inteiro e come 1/6 da arma (1/5 no remate). Bainha 20% -> 15%. Porta, Praça e ferro sem gastar ação.

## Provas (resultado real)
- `python3 provas_ramos.py`: 0 falhas, 32 s. Cobre listas, dado intacto sem lado (60 lutas), cadeia das Águas, carvão do Fogo, Peça Só, fila/arraial/ferro/guarda, os 6 lados de luta pela porta de verdade, 220 comandos sorteados em vários estados, cópia do save 40 dias (a prova alimenta o personagem: sem isso morre de fome no dia 455), nenhum evento recusado, estado.valida sem nada novo.
- `provas_ramos.py forca 1500` (764 s, antes de baixar a Bainha): 0 falhas com folga de erro ±3; Bainha 1x1 Firmada dava +6. Depois do ajuste, as células do limite com 4000 lutas: Firmada até +4, remate até +6. A tabela inteira não foi rodada de novo. Porta contra arco: -1.
- Segunda voz (P1.3): na ARMA, medida por rascunhos; o que passava do teto entrou em NAO_CABE. Na VESTE só medi as 8 essências das águas (0); as essências que só a memória do Fogo dá NÃO foram medidas na veste. Categorias 4+ não medidas. O modo `provas_ramos.py agua` não foi rodado por inteiro depois de criado.
- P1.5 (Águas x Fogo, 20 sementes de 1 ano, <15%): NÃO FEITA. Só conta de papel, supondo obra de ~5 blocos: com água onde se mora o custo das Águas fica em 6-9% dos blocos; com água a um dia de estrada passa de 15%. Precisa do simulador.
- Deveres nunca a menos de 14 dias: provado pela provas_ramos_mundo.py (0 falhas, rodei).
- Crítico (b) "traidor com dois atos ≤8": NÃO medido (par2 em luta).
- P1.9 não é a matriz completa do plano: comandos sorteados em casa, com viagem e preso (marcas postas à mão); morto, luta aberta e masmorra sem caso próprio.
- Antigas: provas_ganchos 114/114, classes 16/16, materiais ok, passivas ok, forja_alta 0 falhas, luta_cli 7/7. provas_veio 12/13: VE10 falha porque o personagem do save atual já tem veio (confirmei; não vem desta área).

## Para o integrador
- A área 11 (luta) ainda não está nesta cópia: depois dela, rodar de novo `python3 provas_ramos.py forca 4000` (comando único) e a prova curta.
- ramos.py não usa tabelas_palavras/sombra; o comando usa @G.na_tela.
- TR.FEITOS e TR.PARES_FEITOS são a lista do que existe; a parte 2 filtra por ela em do_mundo.
- Conferir FRENTES/FALTAM em etapa_variedade ('ramos').
- Não toquei o save: os lados só entram na onda final.
