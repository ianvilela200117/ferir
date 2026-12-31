# Área 4 (Ofícios): conserto 3

Cópia: /tmp/claude-0/s/431089497192/scratchpad/wt/a04/motor10. `mundo/` não foi tocado; nada de commit.

## Os cinco problemas

1. **GRAVE, o fogo morto dava Lendária certa: procedia, CONSERTADO.** (`forja_saga.py`: `_comum`, `_solta`, `_morta`, `conta_morta`, `_vigilia_perde`, `remata`)
   - Fogo morto: o que as portas e as vigílias davam vai-se com ele. A obra passa a pedir 243 blocos (os da Lendária comum, contados os já feitos), e a peça sai no PIOR entre o castigo do desenho (`menor`), o que uma Lendária comum daria com aqueles dados, e o que a obra viva daria com eles. Se a soma solta, solta.
   - O núcleo só fica na peça se ela sair Lendária; senão, solta-se como nos outros casos.
   - **O irmão do defeito: a que se solta também pagava.** Dava Única certa, com 3 efeitos, em 63 blocos. Agora é o pior entre a Única vazia e o que os dados dariam na conta de uma Única comum (sem o que as portas deram), com até 3 efeitos; três dados em 1 perdem a matéria.
   - A tela diz a chance de verdade na linha da vigília perdida, no quadro, na MESA e antes de acender. O quadro dizia "o fogo está aceso" com o fogo morto: diz "o fogo morreu".
   - Desenho 4.7 (`areas/04_oficios.md`) e regra escrita (`regras/04_saga.md`) mudados.
   - Prova S21, em grade: 4.480 somas e dados, e 1.120 casos (mão, atributos, fogo, ferramenta, momento em que se larga). Largar nunca rende, por bloco nem por matéria, mais do que a obra comum da categoria. S9, S14, S15 e S18 reescritas para a lei nova (S18 cobre os dados piores: Única, Épica, Comum tosca e matéria perdida).
2. **`com=` perdido no núcleo na mão: procedia, CONSERTADO** (`forja_alta.na_peca`, `_jeito_pede_com`). O mesmo `com=` serve ao jeito e ao núcleo. Prova F25a, por comando, com cobre-irmão, ouro-dormido e osso-de-gigante (na mão, a frio, e sem `com=`, que recusa).
3. **A entrada marcava o código fixo sem olhar a peça: procedia, CONSERTADO** (`efeitos_entrada`: só de Lendária para cima). Prova F25c: categorias 0 e 4 não marcam nem gastam o fogo; 5 e 6 marcam.
4. **Frases: procedia, CONSERTADO.** `estado.em` em `_onde_fugiu` e nas outras três frases iguais; a frio, "fica preso nela"; lugar e dia na linha curta de `ver` e de `falha`; a frase da brasa trocada. Provas F24a e F25c.
5. **A chance descia pelo corpo sem dizer: procedia, CONSERTADO.** A tela diz quanto o corpo tira, e que vale o do último bloco (saga: acender, vigília, quadro). O irmão, a obra alta aberta (chance do núcleo, do reforço e de cada resposta), também calava, e agora diz: prova F25d. A saga não tem prova própria desta frase; foi lida na tela numa simulação.

## O mesmo defeito nos outros castigos (pedido do integrador)

- **Achado e consertado: a falha "a que ainda não é".** Ela sobe sozinha, mais tarde, à categoria que a obra tentava. Como bastava sair abaixo, tentar uma obra impossível rendia peça alta por metade das falhas. Agora só nasce de obra que errou por pouco (a soma chegou, ou faltou menos de 5, a margem que o ofício já usa). Prova F25b, em 300 casos. Desenho e `regras/04_obra.md` mudados. **Muda uma linha do desenho que a ordem não citava: o integrador confirma.**
- Lidos no código, sem prova nova: torrão, marca velha, caco, clarão, bigorna, a fria e o que fugiu não pagam mais do que acertar; largar depois da primeira martelada perde matéria, preço e fogo; desistir da encomenda perde a entrada; a falha dos outros ofícios devolve no máximo metade da matéria; uma vigília perdida sozinha não dá nada.

## A varredura, e o que ela achou

- symtable: nenhum nome inexistente nos módulos e nas provas da área.
- Comandos de verdade, com gravação e relógio: 1.600 na versão longa sem forçar nada (4 sementes), e 750 com o fim forçado (solta, nasce, muda). As passadas finais saíram limpas.
- **Achado 1, defeito meu desta volta, consertado:** o quadro e o `acende` quebravam quando a chance de se soltar era quase zero (`_chances_hoje`). Só apareceu com o fim forçado em "nasce". Ficou na S21, com os quatro fins.
- **Achado 2, defeito da prova, consertado:** a S15 punha o núcleo na mão de outro (às vezes de um morto) e depois cobrava o estado que ela mesma estragara. Agora não o dá a morto, e desconta só essa frase da conferência, e só enquanto o núcleo está com o outro. Tudo o mais segue cobrado.
- Tempo: a prova grava o mundo temporário sem recuo, para caber no limite. S20 passou de 30 para 35 passos.

## Provas

- provas_forja_saga: TUDO PASSOU (56 s de processador, limite 60)
- provas_forja_alta: 0 falhas (26 s)
- provas_forja_outros: TUDO PASSOU (o PENDENTE do teto 1,6 é do integrador)
- provas_oficio: 57 de 57; provas_materiais: 37 de 37
- Não rodadas: a bateria inteira, provas_unicas e provas_nucleos (integrador).

## Por fazer

Nada da ordem. O integrador confirma a mudança da "que ainda não é".

Nenhum dos cinco era problema já consertado que voltou.

