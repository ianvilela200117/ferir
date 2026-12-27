Área 8 (ativas), teste e conserto em __SCRATCH__/wt/a08/motor10. Sem commit, nada em mundo/.

PROVAS (depois dos consertos)
- provas_ativas.py: FALHAS 0, cerca de 110 s com a máquina em carga 20-25. Passa do limite de 60 s. Os casos novos rodam sozinhos com `python3 provas_ativas.py tela` (3 s).
- provas_ativas_mundo.py: TUDO CERTO, 48-108 s.
- provas_ganchos.py: 112 de 112. Rodada antes da última troca de textos, que só mexeu em ativas*.py.
- Não rodei provas_habilidades (passou de 600 s com os programadores), provas_oficio nem a bateria inteira.

VARREDURA
- Comandos reais sorteados em mundos temporários: cerca de 2.000, sem exceção nem campo recusado. O estado.valida só acusou o que a minha própria preparação criou (habilidades demais, origem ou grau impostos, bem inexistente).
- 41 lutas sorteadas com as ordens da área: nenhuma opção oferecida foi recusada, nenhum lixo no texto.
- O tempo NÃO passou do maior prazo (cerca de 182 dias, página de mão): os mundos por comando chegaram a 24 dias. A virada longa só está coberta pelo W12 (120 dias).

CONSERTADO
1. `turno.py abre` quebrava em qualquer mundo com a etapa (`voce(E, p)`, mas o motor chama `voce(E)`). Era o mais grave.
2. A tela e o caderno mostravam o texto do desenho (g, g%, nomes de código), e várias promessas não existiam no código. Criei TELA e NUM (número por grau) em tabelas_ativas.py e tabelas_ativas_mundo.py.
3. Pagar com Notícia dava passagem de graça por 60 dias. Agora abate o mesmo percentual, e o comando diz isso.
4. chao_ef lia o campo errado: duas mudanças no chão no mesmo evento se perdiam.
5. A página de mão envelhecida continuava valendo na luta.
6. O que o dia trazia na virada (brasa que morreu e afins) não chegava à MESA.
7. Panela e têmpera ofereciam a ordem com a palavra NOME.
8. Pena de Paga ao Mato agora diz quanto se perdeu.
9. Pronomes: NPC vem da ficha; para o personagem, troquei por frases sem gênero nas recusas e linhas que achei.
- Há caso na prova para 1, 2, 3, 4, 5, 6, 7 e o pronome de NPC. Não há caso próprio para o 8 nem para as frases sem gênero.

ITENS 1-14
1. Não auditei ato longo por ato longo. Não usei relógio falso nos comandos.
2. Não auditei se a prova de equilíbrio conta todo custo.
3. Força em grade, grau 5, ordem escrita na primeira oferta, 80 lutas por célula (ruído de uns ±11). Níveis 20/50/100/200, 1x1/2x2/3x3, couro/malha/placa, em 6 combinações, não no cruzamento completo. Nenhuma passou de +15 (máximo +9). Só as ativas de luta.
4. Viagem aberta antes de a etapa entrar: ver e abre passam. Obra e caça abertas antes não testei.
5. Não auditei além do W6.
6. Coberto pelos textos reescritos. Ver a divergência abaixo.
7. Ok nas 41 lutas.
8. Não conferi a chance dita contra a rolada de forma independente.
9. A recusa da Ceva lista as espécies não-chefe do ermo. É coerente com a regra da caça ("todo mundo sabe o que vive ali"); deixei.
10. `ver` e `usa` sem `vai` nas 40 não mudaram o save.
11. Consertado só o caso 8. Não auditei as outras perdas uma a uma.
12. Não auditei repetição de cena.
13. Coberto pelas provas dos programadores.
14. Consertado como no item 9. Pode sobrar alguma linha que não vi.

MEDIDAS DO CRÍTICO
- Conta de três: 68% chegam ao três (cena da prova existente). Abre só com três de pé, então em 1x1 e 2x2 não existe. Em 3x3: +0 a +8.
- O DOIS do inimigo apareceu em 30 de 34 lutas. Bater no Dois: 68 para 62%, paradas 3,3 para 3,1. Não separei a conta com e sem inimigo que se guarda.
- Metade que prepara (Balde): de -15 a +8 na grade, sem passar o teto.
- Choque da Têmpera: sem fonte de calor nunca dispara (os números do par saem iguais aos do Balde sozinho). O par depende de fogo de outra área.
- Deixar o Ferro com Cobrar Tudo Junto: de -8 a -21. Usado na primeira oferta, enfraquece quem usa. Fica para o juiz decidir se é armadilha.
- Forja: Épica em 0,0% (teto 45); peça crua 2,00 efeitos contra 2,00 da comum.

FICOU, PARA O INTEGRADOR
- Os `faz`/`defeito`/`resposta` originais das tabelas prometem mais do que o código cumpre. Não são mais mostrados, mas o desenho 08_ativas.md segue divergente nesses pontos. Não implementei nada novo.
- `gera.mundo(2)` falha antes da etapa ("casaco de Lupico é de gente grande: não serve no corpo de Lupico"). Não é da área 8. Usei as sementes 1, 3 e 5.

Meus rascunhos: __SCRATCH__/a08_teste/