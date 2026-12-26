# 14a. SÓ O MESTRE: a alma
- **Quem tem o quê** está na marca de cada pessoa: `alma.py ver PID`. As linhas postas à mão, o segredo reservado e o resto estão no bloco `ALMA` de `tabelas_segredo.py`; as histórias delas, em `areas/14_SO_O_MESTRE.md`.
- **O sinal que engana** é um em cinco, fixo por pessoa: `ver` avisa "(e o sinal ENGANA)". Não avisar o jogador; a voz e a prova desmentem.
- **O chamado:** com `mundo.oculto['despertar']` acima de 60, um dono do segredo reservado sai de casa a cada 91 dias (`marca.some`, com `alma: 2`), e a notícia só diz que saiu antes de clarear. Está vivo na Charneca dos Sinos. Trazê-lo de volta em cena: evento `mestre` com `marca.some` em None.
- **O que o segredo deixa escrito quando sai,** para as outras áreas: `alma/destino/PID` (`dia`, `lugar`, `a`: o reino para onde a nota ia), `alma/lugar/PID` (um achado que agora outros procuram), `alma/aparece/PID` (há coisa viva no celeiro).
- **O que corre:** `promessa/PID`, `paga/PID`, `novelo/LUGAR`, e em `alma/`: `pavio`, `aperto`, `vem`, `cala`, `parcela`, `fiado`, `cofre`, `some`, `tranca`, `nega`, `fecha`. O `ver` mostra os da pessoa.
- Se o jogador inventar explicação melhor que a da lista, e nada no save a desmente, ela passa a ser a verdade: trocar o texto (`t` na marca) num evento `mestre`.
