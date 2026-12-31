# Área 16 (oficina e legado): conserto 3

Cópia: /tmp/claude-0/s/431089497192/scratchpad/wt/a16/motor10. Nada escrito em mundo/, nenhum commit.

## Os problemas

1. **GRAVE, presença em `responde`: consertado.** Procedia. A pergunta é uma só e tem duas metades.
   - *Ele*: `comando` (a única entrada da área) chama `estado.presente` antes de qualquer efeito, em todo comando que não só mostra. Morto, em luta aberta, seguro pela guarda, na cela, na mão de alguém, na estrada, na caça e na masmorra são recusados com frase e nada muda.
   - *A letra*: `oficina_viva._longe_da_porta`, chamada em `falta`, para volta, dilema, visita, dia, sonho e "não". Pergunta se ele está no lugar da porta e livre, se quem bateu está ali e livre, e se quem mais a letra põe em cena (tabela `USA`) também está.
   - De outro povoado só vale a letra do silêncio, por recado, e a tela di-lo. Na estrada ou preso, nenhuma.
   - Quem bateu foi levado, preso, morreu ou mudou-se: a porta fecha com frase e ninguém leva a mal.
   - Toda porta diz onde espera, o que vale por recado e que o prazo corre também com ele na estrada ou preso.
   - Irmãos achados e fechados:
     - a mesma resposta pela caixa do mundo (`caixa.responde`), que era uma segunda entrada;
     - a letra já dita no caderno do turno, que se cumpria no vencimento mesmo com ele longe;
     - o que fica marcado e troca de mão dias depois (peça resgatada, parte da casa vendida, prata do aprendiz), que se pagava à distância;
     - a encomenda: presença dos dois fregueses; prazo com quem pediu morto ou ausente;
     - quem vinha de longe bater nunca saía do lugar: agora vem de verdade e volta;
     - a cela não contava como "fora" para as outras pessoas;
     - `casa posto` mostrava a chance de quem não estava ali;
     - o freguês da semana comprava mesmo tendo-se mudado para fora do alcance do balcão.
2. **`casa tira` de qualquer lugar: consertado** (`_pode_na_casa`).
3. **`ver` com a casa vendida: consertado.** Cala "A casa pede" e "Subir"; diz de quem é a casa e o que ficou com ele.
4. **Morto quem comprou: consertado.** `vendida` sai por uma porta só (`_acerta_mortos`), na morte, na virada, na paga da semana e no comando seguinte, e a frase sai uma vez.
5. **Texto repetido nas letras: consertado** nas três apontadas e em `os_dois` a, que tinha o mesmo defeito. A frase vem de `LEVA_A_MAL`.
6. **`marca` sem categoria: consertado** ("espada Rara [i0787]").

OUTRO CAMINHO: a presença já fora consertada comando a comando nas voltas anteriores. Agora é perguntada na entrada única (`comando`) e em `falta`, e a prova deixou de ser por cena: é a matriz inteira, com uma lista que falha se aparecer comando sem linha.
OUTRO CAMINHO: a Vigia passou a olhar também quem não é da casa. Nenhuma prata, matéria ou peça troca de mão, numa resposta, entrega ou encontro marcado, entre quem não está junto.

## A matriz (`provas_casa_presenca.py`, nova)
- M1: 47 comandos × 9 estados dele. M1b: 13 comandos com outra pessoa × 7 estados dela.
- M2: 150 letras × os estados dele e do outro, pelo comando e pela caixa: 3930 casas.
- M3: 610 prazos vencidos com alguém ausente. M4: 48 encontros marcados. M5: a encomenda. M6: quem vem de longe. M7: a casa vendida e os leves.
- Conferi que ela pega o defeito: com a pergunta da letra desligada, M2 erra 369 casas e M3 170; com a dos encontros desligada, M4 erra 125.
- O que se aceita de longe tem o motivo escrito nas tabelas `VALE` e `SEM` da prova.
- "Dormindo ou caído" NÃO foi medido: o save não guarda esse estado (o sono vive dentro do ato; quem tem 0 de vida está em luta aberta ou morto, e esses dois foram medidos).

## Para o integrador
- `caixa.py` (área 15): 1 linha `(variedade)` em `responde`, que entrega a resposta a `oficina_viva.responde_caixa` quando o pedido é desta área.
- `provas_casa_presenca.py` é arquivo novo, fora do git (`git add`).
- Regras em dia: projeto/etapa_variedade/regras/16_oficina_viva.md (seção "Quem está presente"), 16_marca.md, 16_legado.md.
- Mudou o que o jogador vive: responder de longe deixou de ser possível, salvo o recado do silêncio.

## Provas
Da área, na versão final: `provas_casa_presenca` 0 falhas (14 s), `provas_oficina_viva` 0 (53 s), `provas_marca_viva` tudo certo (47 s), `provas_legado` 0 (40 s), `provas_casa_portas` 0 (29 s), `provas_casa_letras` 0 (20 s).

Antigas tocadas, todas certas: casos, nome, quedas, oficio, reinos, reinos_leis, ganchos, pecas, mercado, bancada, tramas, materiais.

Varredura longa (400 dias por semente, comandos sorteados com gravação e relógio, agora também com ele ou outra pessoa na cela, na mão de alguém, na estrada ou longe): 8 sementes sem erro. Depois dela houve dois acertos pequenos (o alcance do freguês e `casa posto`), e repeti só 3 sementes (1, 5 e 7), sem erro.

Duas provas antigas da área mudaram de cenário, sem afrouxar a medida:
- `provas_oficina_viva` C12 chamava para oficial alguém que morava noutro povoado; agora chama alguém dali.
- `provas_casa_portas`: a varredura só come e dorme quando ele não está preso nem na estrada, porque o jogo recusa.

Nomes inexistentes: `symtable` limpo nos 7 módulos e nas 6 provas (não há pyflakes na máquina). `mundo/` sem mudança.

A LETRAS (tabela do que cada letra diz) foi medida de novo; mudaram 7 linhas, por causa dos textos e das devoluções acima.
