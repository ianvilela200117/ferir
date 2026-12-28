# Área 8 · conserto 1

## Os problemas de abertos_8.json (repetidos juntados)
1. Marcas do chão vencendo em blocos (grave): **consertado**. `chao_ef`/`no_chao` comparam em dias. Prova W14 (Dia 431 a 490: duas marcas convivem e sobrevivem aos rivais).
2. Tapar/fechar a boca sem efeito na coleta (grave): **consertado**. A chave vai sem categoria; recusa antes do bloco (`coleta.recusa`, ponto novo em ganchos.py, ligado em caca, materiais_mundo e contrato). W15, com coleta de verdade.
3. Herança nunca abria (grave): **consertado**. W16 passa por `cria.herda` inteiro.
4. Chance 0% muda e rival tapando mato: **consertado** (recusa com frase; rival só em veio de nome). W14, W15.
5. Eu Disse com fôlego negativo: **consertado**, com prova.
6. Medidas de força: **consertado o banco** (`provas_ativas.py forca`: 600 lutas por caso, piso -3, teto +15, têmpera com calor do jogo). Passou. Seja dito: os pares valem pouco (de -2,5 a +6,8 pontos); os três pequenos negativos cabem no acaso, e não reforcei efeito nenhum.
7. Prova não pegava os graves: **consertado** (W14 a W19; Épica medida em peça que chega lá).
8. Trava do "arrancou": **consertado** (a área anota o dia na virada). W16.
9. Escopo reduzido e virada: **escrito** o que ficou de fora em regras/08_ativas.md. Virada da área: 0,5 ms por dia; cerca de 10 ms por dia somando os ganchos, num dia de 1,2 s. A diferença de 0,4 s relatada não se repetiu nos arquivos da área.

## Achados pelas LICOES.md, consertados
- ALCANCE (grave): num mundo novo, 18 das 40 não se aprendiam de ninguém (as 12 de luta e 6 de forja); 16 delas têm porta de mestre. Havia dois defeitos: o ensino de golpe recusava o mestre sem registro, e faltava gente. Agora `_ensino_conta` serve o mestre do mundo, e há ensino por ofício (`tabelas_segredo.ATIVAS['mestres']`). Duas só abrem por feito. W19.
- O feito ao fim da luta só corria se alguém tivesse usado golpe da área: **consertado**.
- PERDA CALADA: golpe pago cobrava prata sem dizer antes (agora cota e pede `pago=1`); começar outra lição apagava o estudo (agora `estudos`, um por habilidade); a conta agora diz o que se gasta da carga, o que a falha feia cobra e a deixa que será empurrada; corda e balde dizem o que gastam.
- PRESENÇA: a paga do mato punha matéria na carga de quem estava longe: **consertado**. `quem=` aceitava qualquer pessoa: agora só quem é do jogador.

## Varredura
- Nomes: symtable e atributos, limpo (os dois avisos que sobram são a lista local `O`, falso alarme).
- Comandos de verdade em mundo temporário: 600 a 1500 por rodada, várias sementes, mais de 1000 dias: sem exceção, `estado.valida` vazio, prata constante. Versão curta na prova (W18). 1500 lutas com ordens sorteadas; 40 na prova.
- Porta de verdade (`ato.luta_nova`, 25 lutas): toda ordem de golpe com pode=True aceita; quem não tem é recusado; sem "NOME".

## Provas
- `provas_ativas_mundo.py`: TUDO CERTO (53 s de processador). `provas_ativas.py`: 0 falhas (18 s). Cada uma abaixo de 60 s; as duas somadas dão 71 s.
- Antigas: ganchos, materiais_mundo, materiais (37 de 37), porta (14 de 14), coletor (11 de 11), coleta_fx passam.
- `provas_caca.py` e `provas_habilidades.py` no tamanho inteiro passaram de 1 hora com a máquina cheia e foram cortadas. Reduzidas: caça com N=40, 40 de 40; habilidades com 400 lutas, 27 de 28. A que falha (HB1) sai idêntica, linha por linha, na cópia sem a área (HEAD): é o N pequeno.

## O que fica (não fiz)
- Não montei a matriz completa gesto x situação (preso e masmorra não testados um a um), nem a grade de "castigo que paga" (só li as falhas; não achei ganho em errar). SEGREDO conferido por leitura, sem prova nova.
- Fogo na Panela e Temperar na Luta não passaram pela porta de verdade (só pela prova em memória).
- Para o integrador: o ensino por ofício faz gente do mundo saber (e usar em luta) mais golpes; e o `08_SO_O_MESTRE.md` §1 tem uma frase sobre as sem dono fixo que este ensino contraria em parte. Conferir se é o que se quer.
- Nenhum problema marcado como volta de conserto anterior, por isso não há linha OUTRO CAMINHO.
