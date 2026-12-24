# PASSAGEM: a obra da etapa do Dia 310, de uma conversa para outra

Escrito em 23/12/2026 pela conversa que fez o motor novo. Quem lê isto é a conversa que a termina.

## 0. O ANDAMENTO (24/12/2026; esta parte vale mais que as de baixo)
- **A leva seguinte JÁ ENTROU no save**, depois da bateria inteira e de medir de novo com muitas lutas o que caiu: `provas.py` 180 de 180 (N=600, com B0), dons DN1/DN3/DN10 (4.000), povos 22 de 22 (1.500), dragões DR2 (2.000), gazua 13 de 13 (2.000), peso 9 de 9, gerais 36 de 36. A única Eu Jurei passou a +4/+5/+6 na Defesa (não crescia).
- **Falta medir:** `provas_ano.py 20` (com 6 sementes caíram AN6 e AN7) e HB1 (queda antiga).
- **As conferências e os jogadores** correm em cópias. O que já foi conferido e junto, e ainda não está no save, fica guardado no ramo `claude/determined-maxwell-6j7824` (a obra em prova): dali sai a próxima entrada, depois de outra bateria. Prontas e juntas: magia, evolui.
- **A página nova:** https://claude.ai/artifact/51BFY3aaPgHX8EfQjkPHWS (a antiga não abre na conta de hoje). Refazer com `passagem/pagina/` se algum número da criação mudar.

## 1. Onde o jogo está
- **O motor novo já está no save** (turno 88, Dia 310, noite). O save está inteiro e pronto para jogar: `estado.valida` não acusa nada.
- **O personagem ainda não nasceu.** As perguntas 1 a 6 e o nome estão feitas; o jogador ainda não respondeu. Ele será `eu_3`.
- **O jogo tem prioridade sobre a obra.** Se o jogador mandar um código, parar a obra e fazer nascer, de dentro de `motor10/`:
  1. ler `mundo/RETOMAR.md` e `GUIA_MUNDO.md` (e, no `LEIA.md`, "O MUNDO NOVO");
  2. `python3 turno.py responde "1x.2y.3z.4w"` (mais `.5v` só para humano, e `.6u` se ele escolher o veio);
  3. `python3 cria.py nasce nome=NOME`;
  4. `python3 turno.py abre`, e ler a saída inteira antes de narrar;
  5. narrar a primeira cena pelo GUIA, com as perguntas que abrem ao nascer (a última lição; e a do feitiço, para quem tem magia) e o pedido que está na caixa;
  6. `python3 historia_publica.py` e `python3 turno.py fecha "o que houve" git`.
- Códigos prontos que o jogador já recebeu: `1b.2a.3e.4b` (ferreiro anão), `1f.2g.3n.4a` (mago gnomo da torre), `1c.2b.3d.4b` (arqueiro elfo), `1d.2f.3b.4c` (lanceiro meio-orc). Os dois primeiros foram nascidos numa cópia, sem erro.
- NÃO refazer a entrada da etapa (`etapa310.py entrada`): ela já rodou, e recusa a segunda vez.
- A página "Nascer em Belogar" é privada, da conta em que foi feita: https://claude.ai/artifact/TDWGkCZBpHc77i6WDPRiZV . Se a conta nova não a abrir, `passagem/pagina/nascer.html` é a página inteira.

## 2. O que o jogador pediu, e vale para tudo
- A luta: duas técnicas ao nascer, de acordo com a build; a mesa mostra as ordens a cada parada.
- A forja de quatro partes (matéria, técnica, acaso e processo), em que tudo o que ele upa conta.
- Matéria Rara à venda (pouca e cara) e coletor contratado. Povos com vantagem e desvantagem muito grandes.
- Mundo mais mágico: poções de cura, magos, muitas classes, cada classe com habilidades únicas.
- "Eu não quero ter que, de novo, pedir para você refazer o motor": acabar bem acabado, e não reabrir o que está pronto.
- Reabrir as perguntas do personagem quando acabar (feito).
Tudo isso está no motor e no `REGRAS.md`. Não refazer: terminar.

## 3. O que já está neste ramo, e como foi provado
O motor deste ramo (commit `08e2bea`) passou pela bateria com 20 lutas por linha. O que caiu, e por quê:

| Banco | O que caiu | Causa |
|---|---|---|
| dragoes | DR2 | queda antiga (a serra, 71% com teto de 70%) |
| oficio | B2 | sorte do dado: em 600.000 rolagens a conta bate |
| dons | B0, DN1, DN3, DN10 | B0 só roda dentro do git; as outras, amostra pequena |
| povos | PO1b | amostra pequena: em 3 × 1.500 lutas dá 60 a 63%, na faixa |
| habilidades | B0, HB1 | B0 só roda dentro do git; HB1 é queda antiga |
| arvore | AR1, AR2, AR3 | amostra pequena |
| catalogo, dons | CT2, DN7 | a prova lia a frase antiga; já acertadas em `08e2bea` |
| unicas | LU2 | a medida guardada da Eu Jurei ficou velha; refeita, e está na leva seguinte |
| provas | B1, B4, B6, M10 | amostra pequena (M10 é queda antiga); o banco ainda corria quando parei, e a última parte não foi vista |

Os outros bancos passaram inteiros. **Não rodaram nesta versão:** `provas_peso.py` e `provas_ano.py`.

## 4. O que falta, na ordem
1. **A leva seguinte** (`passagem/leva_seguinte.patch`; a lista em `leva_seguinte_lista.txt`). Está junta, com a sintaxe e os livros em dia, mas a bateria inteira NÃO rodou nela. Por isso não entrou no motor. Eu disse ao jogador que conserto novo só vai ao save se as provas passarem.
   - Traz: perder a luta na estrada custa a volta a pé; a missão de caça e a de matéria se entregam a quem pediu; a casa de quem criou o personagem não viaja com ele; a árvore não conta mais o talento escondido; a trava que impede uma prova de gravar no save; o capítulo 49 do REGRAS; frases e contas da tela.
   - Conferido nela: estrada 14/14, bancada 14/14, AC5 e AC12 e AC13 dos acertos. `provas_duelo` e `provas_leitura` não acabaram no tempo que dei, sem resultado.
   - Como entra: (a) copiar o repositório para uma pasta de trabalho; (b) na cópia, `git apply --index motor10/projeto/etapa_310/passagem/leva_seguinte.patch`; (c) rodar a bateria na cópia (seção 5); (d) passando, aplicar aqui, conferir que `motor10/mundo/` não mudou, comitar e enviar.
   - Se o patch não casar porque o jogo andou, só `motor10/mundo/` pode ter mudado, e ele não mexe lá.
2. **Peso e ano** na bateria (`provas_ano.py` com 20 sementes; com 6, AN5, AN6 e AN7 caem por amostra), e N grande (200 ou mais) em dons, povos, dragoes, sombra (SO8) e duelo (DU10).
3. **Conferências que parei no meio** (os agentes foram encerrados a pedido da passagem; o que tinham feito está na leva): porta, veio, duelo, magia, catalogo, evolui, sombra e leitura; e os jogadores de guerra, magia e ofício. Se sobrar fôlego, um agente por frente que jogue numa CÓPIA e tente derrubar. Não é preciso para jogar.
4. **A página**: 13 frases mudaram, mais os números do Convite FUNDO (−6 na Defesa, sem fôlego e sem exposto). `passagem/pagina/`: `extrai.py` tira do motor, `monta.py` monta. Publicar de novo só se a conta nova puder.
5. **O fim:** apagar este arquivo e a pasta `passagem/`, tirar do `CLAUDE.md` a linha que aponta para cá, comitar, enviar, e dizer ao jogador que acabou.

### Pequenas coisas sabidas e não mexidas (decidir com critério, sem perguntar ao jogador)
- A MESA na vila tem de 18 a 23 KB: a botica e a oficina podem caber em uma ou duas linhas para quem não tem o ofício, e as explicações do balcão e da coleta só na primeira vez.
- No regateio, "ganha com um preço" não cobra nada: o preço fica por conta do Mestre.
- `rivais.virada`: o companheiro que vem antes do líder na lista solta o plano.
- Argumento que sobra é aceito calado (`viagem.py volta volta`). Não rende nada.
- "os Trunfos nasce" (concordância) em `arvore.trancadas`; o Rebite diz "−2 no acerto" duas vezes.
- Os ganhos "da mão" da árvore contam pela arma do começo da luta, mesmo trocando de arma no meio.

## 5. Como se prova
- **Nunca rodar prova na pasta do save:** a trava que a impede de gravar nele só chega com a leva. Copiar e rodar na cópia.
- `passagem/ferramentas/`: `bateria.py PASTA/motor10 N K [so=a,b] [fora=a,b]` roda os bancos, K de cada vez, e escreve `PASTA/logs/RESUMO.txt`. Antes, copiar `zz_geral.py` e `provas_estrada.py` para dentro do `motor10` da cópia (o segundo já está lá). `macaco.py` é um jogador maluco que acha quebra de comando. `foto.sh`, `nasce1.sh` e as da `pagina/` supõem a pasta de trabalho `/tmp/ferir_obra` (o motor em `obra/ensaio`, a página em `ficha`).
- Dar um teto a cada comando e correr os bancos independentes ao mesmo tempo, sem passar do número de núcleos da máquina.
- Banco que cai com N pequeno: medir de novo só aquela linha com N grande antes de mexer em número.

## 6. Como trabalhar com este jogador
- Joga pelo celular e não é programador: falar em português claro e curto, sem nome de arquivo nem termo de código, dizendo o que muda para ele.
- Responde com códigos curtos ("1a.2b"). Quer mundo vivo e duro, dado de verdade, consequência real: o Mestre não facilita.
- Decidir sozinho o que é de critério; perguntar só o que é escolha dele.
- Dizer a verdade do estado: o que passou, o que caiu, o que não rodou. Erro meu se conta.
- Todo dado sai de script e rola uma vez, na mão do Mestre. Subagente só lê, ou trabalha em cópia: nenhum toca `motor10/mundo/`. O oculto não vai à mesa.
- Poupar tokens: ele tem limite. Equipe grande de agentes só se ele pedir de novo. Saída longa vai para arquivo, e lê-se só o que decide.
