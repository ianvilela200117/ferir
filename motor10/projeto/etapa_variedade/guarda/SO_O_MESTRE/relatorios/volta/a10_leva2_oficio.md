# Área 10, segunda leva, parte "ofício"

Cópia: /tmp/claude-0/s/431089497192/scratchpad/wt/a10/motor10. Sem commit, sem push, save intocado.

## Entrou (6 lados, 3 perguntas)
letra (condicao, raspa), frio (neve, calor_alheio), pele (pele_inteira, pano_velho). Comandos: condicao, raspa, neve, calor, deixa, remendo.
Arquivos meus: ramos_oficio.py, tabelas_ramos_oficio.py, provas_ramos_oficio.py, projeto/etapa_variedade/regras/10_ramos_oficio.md.

## Saiu
Pergunta `molde` (molde_rua, molde_quebrado), inteira: depende de cópia do mundo, páginas de `jeito/` e fama, e de `reconhece`, que não existem ligados a ela.

## Ferreiro: o que faltava medir
- P1.5 (modo `tempera`): é uma CONTA sobre os custos do código (matéria e freguês sem fim, 4 blocos/dia), não o jogo rodado. 20 sementes.
  Antes: Águas 58% do sem lado, Fogo 99% (diferença 41%; 45% sem a Pia). REPROVAVA.
  [muda] barril 3 -> 20 têmperas e nenhum vence antes de 28 dias (ramos.BARRIL, ramos.BARRIL_DIAS).
  Depois: Águas 94% / 87% sem a Pia; Fogo 99%; diferença 5,0% / 11,9%.
  Os botões do plano (Pia, 4 têmperas, carvão) não bastavam (grade: 4 têmperas e 28 dias = 66%). Alternativa medida, não adotada: água só exigida de Rara+, 6 têmperas (92% / 86%). Vale o olho do integrador.
- Voz do Fogo na veste (4000 lutas): Sorte +6 na Incomum (teto 3) e +7 na Rara (teto 5): NAO_CABE ('veste',1|2,None,'sorte',1). Épica: +5 (teto 9), cabe.

## [muda] dos 6 lados
- condicao: só arma Incomum+; +2 até Rara, +1 Épica+ (com +2 a Épica dava +7). Sem "1 vez vira 2", sem calar defeito.
- raspa: não tira sinal.
- neve: qualquer oficina no inverno (não há serra no mapa); Incomum/Rara; 2 blocos pelo gelo.
- calor: a que dá perde metade da durabilidade máxima.
- remendo: peça velha com 1/4 ou menos; a volta da veste quebrada é no fim da luta.

## Força medida
condicao +6 / +2 / +3 (cat 2, 3, 4 na tela do teste; teto 5, erro ±2), fora da condição 0. pele contra lobos -1, javalis 0.
Não medi o ganho de: o -1 de Defesa da raspa, o crítico de ponta no remendo (só a conta: proteção x0,75), o teste de coragem do remate da pele.

## Provas (última rodada, todas rc 0)
provas_ramos_oficio 0 falhas (70-80 s, um pouco acima dos 60 s pedidos); provas_ramos 0; provas_ramos_mundo 0; provas_ramos_chao 0; provas_ramos_rua 0; provas_ganchos 114/114; provas_liga 0 erradas.
A minha cobre: 40 lutas sem lado iguais com e sem os ganchos desta leva; cadeia pelo comando; matriz comando x (casa, longe, estrada, masmorra, preso, morto, luta aberta); 204 sorteados; 40 dias (também sem prata e sem metal), sem evento recusado.

## Onde a prova é mais fraca (honesto)
- Lutas abertas por luta.nova, não por ato.luta_nova + agora.linhas.
- "deixa": saída ao ermo posta à mão (marca.caca e estado.onde trocado na prova).
- despojo chamado pelo ponto, não por uma caçada de verdade; os 3 golpes de fogo da neve são um contador posto à mão.
- Uso do mundo (quem não é o jogador): lado posto à mão em marca.ramo; só vale para quem tem a peça no Livro de Itens; a neve, a raspa e o calor o mundo não usa.

## Riscos para o juiz
- Economia: obra de neve não gasta matéria; a loja não compra e o preço é 1/4, mas vender a PESSOA (depois de `neve diz`) ainda dá prata de matéria de graça (Rara: ~270 contra ~1080). Se "nada cria prata" for lido assim, o conserto é recusar a venda e só deixar dar.
- Neve: a tela da venda depende de `venda.recusa`; não conferi se presente passa pelo mesmo ponto.

## Linhas fora dos meus arquivos (já postas)
- ramos.py (meu nesta ordem): virada chama `virada` das PARTES; BARRIL/BARRIL_DIAS; texto de `_diz_agua`; cabeçalho.
- tabelas_ramos.py, TELA['aguas']: "(20 têmperas por barril, que dura ao menos 28 dias)".
- provas_ramos.py: as duas contas do barril usam ramos.BARRIL.
Nada mais a pedir.
