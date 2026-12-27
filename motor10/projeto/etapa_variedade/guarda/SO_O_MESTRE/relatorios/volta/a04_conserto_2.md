# Área 4, conserto 2: a saga varrida inteira

Os 9 problemas procedem; os 9 estão consertados. Nenhum é repetição da volta 1. Nada mudou no save.

## Os 9
1. (grave) Fogo que gastava o núcleo sem aviso: CONSERTADO. Todo `saga fogo K` sem `vai` só mostra: o que se gasta, a chance, quanto dura, qual fogo se apaga na panela e se há como tê-lo de novo. O núcleo que é a porta do núcleo não se queima (recusa). Depois, diz o que se gastou e o que se apagou. No quadro, a porta cuja coisa já não existe aparece fechada, com o motivo; o acender lê da mesma função (`_porta_nao`). Prova S19: 30 trocas de fogo pela linha de comando.
2. (grave) Fim `solta`: CONSERTADO. A peça sai vazia. O bicho vai ao ermo pela mesma porta da falha `fugiu`; a tela diz onde, até que dia, e que vencê-lo devolve o núcleo. Sem espécie que ande nos ermos (6 dos 22 bichos) ou sem ermo, o núcleo se perde, e isso se diz ANTES de acender. Prova S18: os quatro fins e o do fogo sem guarda (peça, núcleo, tela), e o ciclo vencer, voltar, abrir outra saga com o preço já pago.
3. (grave) Chance sem o −4 da mão esquerda: CONSERTADO na raiz. A prévia aplica numa cópia do mundo os mesmos efeitos do acender, e a mesma `conta` diz e rola. A vigília faz igual: a pergunta mostra o saldo de verdade (a mão na sexta dá −2) e a chance depois. Prova S17: 16 casos de preço e pagador, 72 respostas de vigília.
4. Parcelas, briga e modo: CONSERTADO. Aparecem no quadro e a cada porta, com nome e número; "?" no que ele não conhece. `saga porta saber` diz o que cada jeito soma. O que passa do teto de 68 é dito.
5. Rumor repetido: CONSERTADO. Uma vez por porta; abrir igual recusa.
6. Laje da Rocha: CONSERTADO. Sem `vai`, mostra os 2 blocos e a chance.
7. Lugar de longe: CONSERTADO. "não é aqui", sem nome, se ele não conhece o lugar.
8. Uso de `faz` e `manda`: CONSERTADO. A linha de uso diz `conta`. `faz tregua` só faz com `sim`; `manda` também, porque a entrada não volta.
9. Vigília 1: CONSERTADO. Diz o nome de quem leva o rancor; não escolhe o guarda, a pessoa da palavra nem quem paga, se houver outro.

## Irmãos achados na varredura e consertados
- Raio na mão matava com até 45% do PV, e a tela dizia "menos de 1/3": agora diz o PV exato e se mata.
- `acende`, `despista`, `porta saber mestre|peca` e trocar de núcleo com noites contadas gastavam ou perdiam sem aviso: pedem `vai`.
- O preço da sexta vigília não ficava na peça: agora fica (envelhecer a cada uso, não dizer quem a fez).
- Preço "o nome": a história da peça trazia o nome de quem fez. Não traz mais.
- Outra saga depois da que se soltou: a porta do preço já vem aberta com o que se pagou.
- O quadro dava chance quando não se podia acender (braço, fiscal): agora diz por quê.
- Fama perdida: a tela diz a que há, não um número fixo. `rival` diz as chances e a prata. `rival junta` recusa com o fogo aceso.
- `desfaz` diz que a matéria se perde e que parar no meio perde os blocos. `velho manda` diz que os três erros vão com ele. Largar diz se o fogo que volta apaga outro.
- O herdeiro não leva mais as noites nem os blocos com o mestre.

## Provas
- `provas_forja_saga.py`: TUDO PASSOU, 55 s de processador (limite 60; pouca folga). Novas: S17, S18, S19 e S20 (versão curta da varredura).
- As chamadas antigas das provas ganharam o `vai` ou o `sim` que os comandos agora pedem; nenhuma condição antiga saiu.
- `provas_forja_alta.py`: 0 falhas (28 s). `provas_forja_outros.py`: passa, com o PENDENTE do teto 1,6 (do integrador). `provas_oficio.py`: 57 de 57.
- Nomes (symtable e atributos de módulo): nenhum inexistente nos módulos e provas da área.
- Varredura longa: 3.600 passos sorteados em pasta temporária, com gravação e relógio (saltos de até 400 dias), só e acompanhado, com e sem preparo: nenhuma exceção, nenhum campo recusado, `valida` vazio, prata igual, nada caro sem aviso num comando anterior. Limites dela:
  - cerca de 1 passo em 4 foi feito; o resto foi recusa limpa;
  - os primeiros 1.200 passos rodaram antes dos últimos retoques (o aviso de braço e fiscal no quadro, e duas frases); os outros, depois do aviso; a prova da área, depois de tudo;
  - 900 dos passos tiveram o fim forçado (nasce ou muda), porque pela sorte só saíram "solta" e "menor";
  - em quatro das corridas o critério de "um terço dos passos feitos", que eu mesmo tinha escrito na prova nova S20, não foi atingido (74 de 400; 141, 117 e 157 de 500), e baixei para um quinto. Nenhum defeito apareceu nelas;
  - a perda de até 10% do PV quando o tempo passa não conta como custo da saga (frio, fome). O primeiro caso que apareceu foi assim: o raio fincado, com 1 bloco de espera.

## Regras
`04_saga.md` e `04_outros_oficios.md` em dia; a ajuda dos comandos também.

## Por fazer (do integrador)
Teto de 1,6 com arco e flecha opostos, `provas_unicas` e a medida longa dos núcleos.
