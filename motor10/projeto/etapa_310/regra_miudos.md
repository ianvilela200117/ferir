# A regra das pequenas coisas (a etapa 310, a equipe): o texto para o livro

Escrito pela frente MIÚDOS. Está no REGRAS no fim do capítulo 48 (o preço do regateio, também no 30.4 e no 30.5; o ganho da mão, também no item 1 do 48).

### As pequenas coisas

O que o livro de obra guardava como sabido e não mexido. A prova de cada um está entre parênteses.

1. **A MESA é curta** (`explica.py`; ET23). Numa cidade ela tinha de 17 a 25 KB, e o Mestre a lê inteira a cada turno.
   - **O que é explicação sai por extenso uma vez só:** como o balcão paga, o que a coleta pede, os traços do povo, o preço de cada serviço de magia, a Lei do Valor de quem forja. Quem marca é o `turno.py fecha`, por evento, na pessoa (`marca.explicado`), conforme o que a MESA daquele turno dizia. Sem a marca (o save de antes), a explicação sai.
   - **O que é lista sai sempre curto no mundo novo:** os bens em duas linhas (o que se paga/o que a loja paga; o estoque só quando é pouco); a prateleira com um id de cada feitio, e o que a bolsa não paga só pelo nome; das poções da Incomum para cima, a cura e o que ele leva; e, no SÓ O MESTRE, só o que toca a cena.
   - **Quem não é do ofício lê a oficina em duas linhas.** Quem forja lê os quatro dados de hoje e as ordens.
   - **O pedido da caixa que já é pergunta aberta não se repete:** a caixa diz o número da pergunta, o prazo e o que calar faz. Das velhas histórias que se contam, uma por vez; e a notícia de mais de 7 dias só entra se não há nova.
   - **Nada se perde:** `turno.py abre tudo` mostra a MESA inteira a qualquer hora, sem mudar nada, e cada `ver` continua por extenso.
2. **O que sobra no comando é recusado antes de gastar** (`tabelas_palavras.py`, lida pelo `sombra.palavras`; ET22). `viagem.py volta volta`, `jeitto=manso`, `turno.py fecha "..." gti`: uma frase diz o que não se entendeu e como se escreve, e nada muda: nem bloco, nem prata, nem dado. Comando que aceita texto livre continua aceitando (`oficio.py batiza`, `ato.py luta roda`, a pergunta e o nome das únicas). O comando novo ganha a linha dele na tabela.
3. **O regateio ganho com um preço cobra um preço** (30.4 e 30.5; ET21): o mercador segura 2 dos 5 pontos do desconto, e a tela o diz antes do dado e depois dele. Nenhuma pergunta se abre por isso.
4. **O ganho da mão segue a arma na mão** (o item 1 deste capítulo; AR9): a Defesa, o fôlego, a iniciativa, a coragem e a Firmeza que um nó dá "com a arma da família" mudam na hora em que a pessoa troca de arma no meio da luta. A luta em que ninguém troca sai igual, dado por dado.
5. **O grupo anda junto** (`rivais.segue_lider`; RG16): na virada da semana, o companheiro que vinha antes do líder na lista largava o plano dos outros. Agora ele espera o plano do líder.
