# Área 10, parte 1: os lados da classe

Código: `ramos.py` e `tabelas_ramos.py` (chama `ramos_mundo.py`). Prova: `python3 provas_ramos.py` (menos de 60 s com a máquina livre); `... longo`, `... solto`, `... caminhos` (os 37 feitos andados do zero), `... cadeia` (os deveres), `... forca` e `... agua` (medidas).

## A regra de todos
- Quando a classe firma (e o passado pede), o jogo faz UMA pergunta sobre como a pessoa vive, com dois lados. Responde-se com `ramos.py escolhe LADO` e depois `... sim`. É para sempre. Nunca se escolhe por ninguém.
- Na classe Plena: `ramos.py plena remate|solto`. Remate: o lado fica fundo; onde o dever tem relógio (Fila, Águas, Ferro Partido) o prazo cai à metade. Solto: acabam dever e inimigo, **o que o lado fechava se abre, em todos os 37** (a frase de cada um está em `tabelas_ramos.SOLTO`), o ato menor continua, abre uma vaga de passiva, e o remate nunca vem. No código, toda proibição pergunta `ramos.fecha(E, p, LADO)`, e nunca `tem`.
- Antes do `sim`, a tela diz o inimigo, as três faltas e, onde cabe, a segunda voz, as águas (uma por linha) e o carvão que se tem.
- `ramos.py ver` mostra a pergunta e os lados; `ramos.py ver PESSOA` mostra o que se nota em outro.
- Gente do mundo adulta também tem lado, e quem é comandado pelo jogo usa o dele na luta.

## Os lados que existem
Os 37, em 20 perguntas (`tabelas_ramos.LADOS`, `PARES`). Esta página cobre os dez da oficina e da luta; os outros estão em `10_ramos_oficio.md`, `10_ramos_chao.md` e `10_ramos_rua.md`, e o dever, o inimigo e a falta em `10_lados_mundo.md`.

| pergunta | lados |
|---|---|
| Quem entra na sua oficina? | da Fila · da Peça Só |
| De onde vem a sua têmpera? | das Águas · do Fogo Só |
| Na luta, para que serve um ferreiro? | do Arraial · do Ferro Partido |
| Quando todos correm? | da Porta · da Praça |
| Quando a briga acaba? | da Praça · da Bainha Seca |
| Quem fica atrás de você? | da Porta · de Um Só |

O que cada um abre, fecha, cobra e ganha no remate é a tela (`ramos.py ver` e a confirmação do `escolhe`): o texto está em `tabelas_ramos.TELA`.

## Números (botões em `tabelas_ramos.py`)
- Porta: fincar pé não gasta ação; fincado, +1 de Defesa [muda: o remate dava +2, e contra placa no nível 150 dava +9]; no remate os aliados colados também param o inimigo; quem atira nele fincado ganha +2, e a tela e a opção dizem.
- Praça: desafiar não gasta ação; aceito, +1 no acerto no desafiado [muda: era +3 (+4 no remate); contra couro dava +9 e +17]. [muda] O duelo é de 2 rodadas; no remate, de 5, e o vencido cai vivo e os companheiros dele rolam coragem (dificuldade 24). [muda] Enquanto o desafio corre, os dois vão um no outro (comandados ou não) e, sem alcance, esperam; caiu um dos dois, o desafio acabou. Golpe de fora não entra nem sai: nem em golpe, nem em reação, nem em guarda-costas, nem em feitiço mirado ou ação combinada. O desafio feito antes da rodada 1 vale na rodada 1. Não se desafia quando o seu lado está em maior número contra dois ou mais (o robô), nem contra bicho.
- Ferro Partido, remate: a ordem é `NOME: medir o ferro de X` (1 ação): diz quanto o ferro dele aguenta, e o golpe seguinte vai na arma e tira o dobro.
- Arraial: a arma remendada na luta volta a sucata quando a luta acaba.
- Ferro Partido: o golpe na arma tira, além de ferir, 1/6 da durabilidade máxima dela (1/5 no remate), nunca menos de 4; maça e malho o dobro. [muda] Os golpes comem a arma só até sobrar 1/4; da 3ª rodada em diante (ou depois de medir o ferro), UMA vez por luta, rola-se 1 em 10 (1 em 8 no remate) para ela partir; quem a perde puxa a de reserva, uma categoria abaixo. Com 1 em 6 passava do teto (+7 e +12). O comandado escolhe com `na arma de NOME`.
- Bainha Seca: +8% de dano no DELE [muda: era 15%; contra placa no nível 150 dava +10]. [muda] Na Firmada, um só por luta; no remate, caído o dele, o próximo que ele ferir passa a ser, e os outros rolam coragem (24).
- Água e fogo: a segunda voz respeita o teto da categoria (3 · 5 · 9). O que passava não entra (fica só o sinal): na arma sem matéria de nome, Incomum e Rara sem `fome` e `veneno`, a Rara também sem `peso`; Épica sem `fome`, `veneno` e `mente` em sussurro, e `podridão` e `vida` só em sussurro.

## Medida (força, pontos de vitória a mais)
Ferro Partido, Praça e Bainha de novo, em grade (níveis 20, 60, 150; couro, malha, placa; 1x1 e 2x2; 2000 a 3000 lutas; erro ±1,3 a ±1,6): Firmada até +5,4 e remate até +6,4 (Ferro), +3,9 e +4,1 (Praça), +4,9 e +4,9 (Bainha). Porta, De Um e Arraial: até +5 e +7 na grade anterior; Porta contra arco: -1.

## Mudanças ao desenho [para contar ao jogador]
- Os 37 lados estão ligados, nas 20 perguntas.
- Das nove águas ficaram oito: o motor não tem temporal com trovoada.
- Arraial e Ferro Partido: "não vende arma" vale só na loja.
- Fila: saiu o "não recusa conserto"; o que fecha é: no dia da fila, obra Rara ou maior não anda.
- Peça Só: sem o "ver a pressa no apuro".
- Praça: o remate é o duelo de 5 rodadas e o vencido vivo (sem a aposta do que se perde).
- Bainha: o que ela fecha são as ordens (de chapa, amarrar, trégua, aceitar rendição).
- Arraial: o lugar que ficou de pé segura a frente um passo por 7 dias.
- Ferro Partido: no lugar de "dano pela metade e a arma perde 4", o golpe fere inteiro e come a arma em 1/6 (a versão do desenho dava -29 pontos a quem a usava).
- Águas: um barril a cada 28 dias por santuário, e o sacerdote tem de não estar contra.

## Consertos (a leitura do código)
- Lado dormindo por falta: o comando que paga o dever ABERTO passa. Passa sempre o que a própria proibição exige ou desfaz: água na obra, cuidar do fogo, o pedaço velho na armadura, pagar a fiança, soltar o que selou, largar o leito, fincar a estaca.
- [muda] Sem dever que o acorde, o lado acorda e apaga uma falta depois de 28 dias sem falta nova (lados de nunca fazer) ou 91 (os outros).
- [muda] As duas pagas da 3ª falta pedem 7 dias entre si; o lado volta UMA vez na vida.
- [muda] Dar brasa custa 1 bloco; brasa e `compra PESSOA` só contam no afeto da mesma pessoa uma vez a cada 28 dias.
- Em arma com matéria de nome fala uma voz só: `agua OBRA` e `fogo OBRA` avisam quando a voz dada só vai tocar, e pedem `sim`.
