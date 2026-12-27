# Área 16 — conserto 2 (cópia: v/wt/a16/motor10)

## Os cinco problemas
1. **Recrutador (grave): CONSERTADO.** A letra `a` dá a arma mais simples das guardadas, fora da parede; o nome e o [id] estão na letra, com "fica com X e não volta para você". Só essa sai: se já não está guardada, a letra é recusada e nenhuma outra vai no lugar. Sem arma guardada, a letra não aparece. P8 mede com Comum, Épica e uma na parede, em 4 sementes, e 58 dias depois.
2. **`c:ladrao` do curioso: CONSERTADO.** Abre pela mesma `_abre_visita` (k='ladrao'), com a mesma guarda da casa e as letras a, b, c; espera o intervalo entre portas. A letra do curioso nomeia a peça e diz 1 em 3; só ela pode ser levada. `casa ver` diz qual peça um ladrão levaria hoje.
3. **Recusar pior que calar: CONSERTADO.** Recusar e calar tiram a mesma mágoa, e as duas letras o dizem. "Cobra caro" só cai quando quem pediu é pobre, e nunca em trabalho sujo (tabela `SUJO`). Em `para_quebrar` e `pagina`, com quem é pobre, calar pesa mais do que recusar na hora (a praça fala), e a letra o diz. P9 mede recusa, silêncio respondido e silêncio vencido em todos os dilemas.
4. **DIA c e d: CONSERTADO.** c diz: até -6 de fama, 2% por semana, os aprendizes vão embora, ele leva a mal, sem quinto nível. d nomeia a ferramenta apostada e diz fama -2 se perder; só a nomeada se perde.
5. **Gênero em `c_conserta`: CONSERTADO** (o canto concorda pelo nome).

## Irmãos do mesmo defeito, achados e consertados
- Quem leva a mal, a praça que passa a falar, o prazo do aceite e a mágoa de não entregar: faltavam em muitas letras de voltas e dilemas e nas palavras da bigorna. Agora saem de uma conta só (`marca_viva._tira`, tabela `TIRA`).
- Sonhos do aprendiz e o "não": metal gasto, fama e mágoa ditos na letra.
- Gênero: "Sai calado" e "já achou sozinho", em `legado.py`.

OUTRO CAMINHO: em vez de remendar letra por letra, a perda é medida. A prova nova `provas_casa_letras.py` responde cada letra, compara o save inteiro antes e depois, no pior e no melhor dado, cumprindo e largando, e cobra o que ficou marcado até o prazo. Perda não escrita, ameaça que nunca acontece, chance não dita, ou mudança que a prova não sabe classificar: falha. P7 cobre 222 letras.
A P6 saiu de `provas_casa_portas.py` para lá, para cada prova caber em 60 s. As duas tabelas `LETRAS` foram medidas de novo.

## Para o integrador
- Arquivo novo ainda fora do git: `provas_casa_letras.py` (sem `git add`).
- O desenho (§15.4) dizia que a tela não daria o preço da letra c do dia; a sua nota manda dizer, e valeu a nota. Conferir se o arquivo SO_O_MESTRE da área ainda diz o contrário.
- `entrega como=recusa` a quem não tem prata continua sem mágoa, mas o quadro geral das palavras avisa "leva a mal": erra para o lado do aviso.
- Regras em dia: `regras/16_oficina_viva.md`, `16_marca.md`, `16_legado.md`.

## Provas (tempo de processador)
Última rodada, com os arquivos finais, todas com 0 falhas:
- provas_oficina_viva: 17 blocos, 53 s. provas_marca_viva: 37, 48 s. provas_legado: 22, 39 s. provas_casa_portas: 5, 31 s. provas_casa_letras (nova): 4, 22 s.
- Nomes inexistentes nos módulos e provas da área (symtable): nenhum.

Rodadas uma vez, antes disso, sem falha:
- Varredura longa, 8 sementes x 400 dias. Durante a primeira parte dela entraram os três ajustes de gênero em `legado.py` (só texto); ela não foi repetida depois.
- Antigas tocadas: casos, nome, quedas, oficio, reinos, reinos_leis, ganchos, pecas, mercado.

Nada escrito em `mundo/`; nenhum commit nem push.
