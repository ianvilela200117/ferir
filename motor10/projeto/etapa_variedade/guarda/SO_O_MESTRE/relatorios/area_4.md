ÁREA 4 (OFÍCIOS), O CONSERTADOR: os 8 problemas procedem, e os 8 estão consertados pela raiz.
Cópia: __SCRATCH__/wt/a04/motor10. Sem commit; motor10/mundo/ intocado.

**1. GRAVE, o destino do núcleo e a ferida calados: CONSERTADO.**
- `forja_alta.destino` agora só devolve efeitos. A frase sai de `destino_diz`, que lê os efeitos que vão mesmo entrar, e `oficio._remata_valor` a põe em todo fim: peça boa, abaixo da Épica, perdida, reforço que não pega. O foco e o amuleto também a dizem.
- A única que rebaixa a peça já nascida refaz os efeitos e a frase (`rebaixou`).
- Irmão achado na varredura: a resposta a "ele pede" punha o núcleo em fúria (ou desperto) sem dizer. Agora diz.
- Prova F24a: 48 remates por comando, nos três jeitos e nas três categorias.
- OUTRO CAMINHO: antes cada ramo escrevia a sua frase. Agora há um ponto só, no fim de tudo, que lê o que o estado gravou.

**2. GRAVE, o no-fogo não aparecia: CONSERTADO.**
- A mesma linha sai ao abrir, em `oficio.py ver` e em `forja_alta.py ver`, nos três jeitos: a regra, o preço, a chance de hoje de perder o núcleo e, no frio e no na-mao, a de sair abaixo da Épica (ou de o reforço não pegar).
- Antes do primeiro bloco ela diz também os outros jeitos e como trocar. A ficha da peça tem linha curta para os três.
- Prova F24b: confere o número da tela contra a conta da obra.
- OUTRO CAMINHO: uma conta só (`_sorte_nucleo`) para `pede`, abertura e os dois `ver`. Antes cada tela tinha a sua.

**3. Encomenda que não volta: CONSERTADO.**
- O trato diz 1 em 20 ou 1 em 10, o que custa buscar, o prazo e que `olho=fica` tira o risco.
- A linha "não voltou" diz o custo, até quando se busca e que depois fica com outro. A mudança de dono e a peça roubada viram recado.
- A prova cobre os 5 motivos: buscar cobra o que a linha disse.

**4. Vigília perdida: CONSERTADO.** Há recado na hora, a conta das perdidas na linha da obra, no quadro e na MESA, e o motivo no texto do remate forçado. Provado em S9.

**5. Peça na bancada de outro: CONSERTADO.**
- Recusa com "está com Fulano até a entrega" no reforço, ajuste, gravação, runa, volta ao fogo, conserto, `faz` e `manda`.
- Irmãos: `manda` aceitava peça que já estava numa obra, e o núcleo de uma peça assim podia ser arrancado.
- F24c prova sete dessas portas. A runa e o arrancar usam a mesma porta, mas não têm caso próprio na prova.
- OUTRO CAMINHO: uma porta única (`ocupada_nao`) em vez de uma conferência por comando.

**6. "A peça é dela": CONSERTADO pelo texto.** A tela agora diz que quem você escolheu segura o núcleo e a peça continua sua. Não criei regra. Se o integrador quiser que a peça mude mesmo de dono, é regra nova.

**7. Criança de mão: CONSERTADO.** Papel de criança ou menos de 14 anos: recusa dizendo "é criança", e não aparece na lista. Irmão: criança também não guarda mais o fogo da saga.

**8. Recusa sem o número da obra nem "Nada mudou.": CONSERTADO.**
- A recusa do núcleo e a da peça ocupada dizem o código da obra. O reforço sem laço, o frio sem matéria de nome e as demais recusas acabam em "Nada mudou.".
- OUTRO CAMINHO: um embrulho na porta dos comandos (`recusa_diz`, em oficio, encanto e alquimia), que só põe a frase se nada foi gravado.

**DECISÃO (c), do que uma obra depende**
- Provei um por um, nas categorias 3, 4 e 5: pessoa morta, longe ou criança; núcleo vendido ou sumido; lugar, oficina, saber, estação, matéria. São 33 casos (F24d), com a peça do reforço vendida, sumida ou com outro (só na Lendária).
- Em todos a tela diz a saída e `larga` solta. Outra obra na mesma peça é a F24c.

**DECISÃO (e), chaves lidas contra a tela**
- Li as das três tabelas. Faltavam estas, agora ditas antes de valer:
  - quanto o veneno da trégua cobra;
  - o estouro da borra (15% do PV), que também não dava recado depois;
  - os números do trato com o rival (`saga rival` sozinho os mostra);
  - os blocos de cada jeito do saber (`saga porta saber`).
- `saga desfaz ITEM` gastava 9 blocos e a peça sem perguntar. **Agora só diz o custo, e pede `sim` no fim.** Força e equilíbrio não mudaram.

**VARREDURA**
- symtable limpo nos módulos da área e nos tocados (não há pyflakes).
- Comandos de verdade em pasta temporária: cinco rodadas, com quatro sementes, de 500 comandos em volta da obra e 500 gerais, com 2310 a 3225 dias de relógio cada. Nenhuma exceção, nenhum campo recusado, valida vazio, prata constante.
- Uma rodada apontou o irmão do problema 1; depois do conserto, a mesma semente e uma nova passaram.
- A versão curta está na prova da área e agora também acusa núcleo ou mão que muda sem o texto dizer.

**PROVAS**
- As três da área passam, em cerca de 41 s de processador: `provas_forja_alta` 0 falhas; `provas_forja_saga` tudo passou; `provas_forja_outros` tudo passou, com o PENDENTE do teto de 1,6, que é do integrador.
- Antigas: oficio 57/57, bancada 14/14, ganchos 112/112, materiais 37/37, magia 17/17, mercado 22/22.
- `provas_nucleos`: 3 falhas, só a medida longa.
- `provas_unicas` (CU7 a CU9): parei aos 570 s, sem fechar. Uma falha até ali, a passiva `fogo_certo`. Ela dá o mesmo resultado no HEAD, sem o trabalho desta área: não veio daqui.

**PARA O INTEGRADOR**
- Pus uma linha de guarda em `nucleos_mundo.arranca` (área 3), para o caso do problema 5.
- Rodei uma vez `oficio.py ajuda` sem trocar a pasta do mundo; o git não mostra mudança em mundo/.
- Regras em dia: projeto/etapa_variedade/regras/04_obra.md, 04_outros_oficios.md e 04_saga.md.