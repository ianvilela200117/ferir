# Área 10 (os lados), 2ª e 3ª levas: prova, chão, leito e presa

Código: `ramos_chao.py`, `tabelas_ramos_chao.py`. Prova: `python3 provas_ramos_chao.py` (`forca` mede os lados de luta). O par presa: `ramos_presa.py`, `tabelas_ramos_presa.py`, `python3 provas_ramos_presa.py` (`forca N`, `leito N`, `valor`).

## Os comandos
- `ramos.py prova MATÉRIA|IID` (Própria Pele) · `prova MATÉRIA em PESSOA` · `prova MATÉRIA casa` (Pele Alheia; `casa` é o remate)
- `ramos.py estaca [finca ERMO|ronda|recolhe|arranca ERMO]` (a ronda já traz o monte para a carga)
- `ramos.py raiz [finca ERMO|guarda|pergunta PESSOA]`
- `ramos.py leito PESSOA|solta sim|passa DE PARA` (Leito Contado)
- `ramos.py batida [longe|perto] [NOME=N]` · `batida toca ERMO` (remate; ermo vizinho, ou de um povoado a uma estrada) · `batida` (o que está armado)
- luta: `recolher NOME` (de Todo Leito) · `uma só PARTE` (Flecha Só: cabeça, tronco, braços, pernas)

## O que cada lado faz
| lado | abre | fecha | defeito | resposta | remate |
|---|---|---|---|---|---|
| Própria Pele | prova em si: a página da matéria abre inteira (1 bloco, 1 unidade ou uma peça sua), +2 de cansaço | não passa adiante peça de matéria que não provou | 1 em 8 de ferida grave | 1 remédio na carga: é gasto e a ferida sai leve | cansaço 1, ferida 1 em 16 |
| Pele Alheia | outro prova (5 de prata, ou gosta muito; quem é da Própria Pele, de graça) | quem provou e quem viu não aceita mais nada seu | 1 em 6 fere quem provou, que lembra | provar sem mais ninguém por perto: só um fica sabendo | `casa`: 8 de prata, 14 em 14 dias |
| Estaca | 1 unidade por semana vai do ermo para o monte (há gente no povoado vizinho) | matéria Rara ou maior só do ermo da estaca | 35 dias sem ronda: arrancada, o monte some | a ronda (corre mesmo com faltas) | 2 por semana |
| Raiz | no seu ermo nenhum bicho aparece sem ser procurado nem ataca primeiro | não se tira erva nem madeira de lá | tirar mais de 1 unidade ou bicho no dia acaba a paz do dia | tirar pouco | paz também nos ermos a até 2 estradas |
| de Todo Leito | de mãos vazias e sem ter batido, gente escolhe outro alvo; `recolher` estabiliza caído | golpe seu não mata | bateu, é alvo como qualquer um | largar a arma antes de entrar e não bater | o do seu lado recolhido levanta com 1 de PV (1 por luta) |
| Leito Contado | o doente ganha 1 dia de repouso por dia e não fecha torto | não trata outro | duas noites longe (sem ser à força) é falta | ficar até sarar | passa a ferida grave de um a outro (28 em 28 dias) |
| Flecha Só | `uma só PARTE`: 1 turno parado; o golpe ou tiro do turno seguinte não erra, vai na parte e a proteção dela vale 70%; no despojo a parte não se estraga (chefe) ou sai 1 unidade a mais (bicho comum); depois, 2 turnos vazios | um golpe por rodada, venha de onde vier (`luta.golpe` cala os outros) | ferido no turno de olhar, o turno se perde | chegar colado, neblina, feri-lo enquanto olha | inimigo surpreendido: na 1ª rodada olha de graça, golpeia no mesmo turno com +3 no acerto, sem turno vazio |
| Batida | com companhia: cada companheiro até 3 casas à frente (sem chegar a menos de 2 do inimigo), (ninguém fica atrás: saiu, media +6,5); com o bicho rastreado à frente, longe ou perto | sozinho, não surpreende ninguém nem sai atrás de bicho de grau C para cima | no resto do dia, naquele ermo e nos vizinhos, todo bicho o vê antes | ser apanhado de surpresa; outra Batida do outro lado; o chefe entra por onde quer | quem foge muda de ermo na contagem, e a horda daquele bicho vai com ele |

## O mundo
- Quem no mundo tem o lado age igual na luta (de Todo Leito). Estaca do mundo: de cada 4 unidades que se tira num ermo vizinho dela, 1 é do dono (`estaca arranca`: 28 dias sem, e o dono lembra).
- Raiz do mundo: tirar mais de 1 no ermo dela custa opinião. Leito Contado do mundo, no seu povoado e gostando de você, vela sua ferida grave (+1 de repouso por dia).
- Flecha Só do mundo olha quando ninguém o toca naquele turno e no outro ele alcança; quem pensa vai em cima de quem olha. Batida do mundo: os companheiros dele que não atiram começam 2 à frente (se ele não foi surpreendido).
- Deveres: Flecha Só, achar em 7 dias o bicho que fugiu ferido (abre na luta da caça); Batida, levar ao ermo quem nunca caçou e voltar com ele vivo (sem ninguém assim, pula).

## [muda] (o desenho foi simplificado)
- Flecha Só: o golpe único da rodada pesa mais (grupo PEÇAS: leve +100%, tiro +90%, pesada +60%, de recarregar 0), porque sem isso o lado perdia de 9 a 15 pontos. O golpe olhado não é crítico (como crítico dava até +20 de longe, e +57 no remate com surpresa): não erra, e a proteção vale 70%. O remate não tem turnos vazios (com eles perdia até 13 pontos).
- Batida: a luta é um corredor. A borda virou longe ou perto, só com o bicho rastreado (o que `caca.py atacar inicio=` já deixa; noutra luta, abrir longe dava +14 a +29 a quem atira). Para trás é 1 casa, não 4 (4 para trás dava até +20 a quem atira); só para um, e só se outro vai à frente (um atirador atrás sem isso: até +7,6); à frente, 4, mas a 2 casas do inimigo (três colados no surpreendido: +8,7). Ele mesmo não muda de casa. As saídas em companhia contam só no ermo.
- Batida, resposta: "tapar a saída" não entrou.
- Pele Alheia: caiu a durabilidade a mais na peça seguinte (a máxima só desce no motor). Conta para o já feito: uma peça sua na mão de outra pessoa.
- Própria Pele, já feito: saber o que uma matéria de nome cobra.
- Estaca: remate é 2 por semana (não 1 em 3).
- Raiz, já feito: 4 dias de coleta ou caça no mesmo ermo (não 7 noites: a saída volta no dia). Caíram "não dorme bem depois de 28 dias fora" e "a estrada muda". Remate: a paz nos ermos vizinhos.
- de Todo Leito: remate é levantar o seu caído (não a trégua). O segundo passo do inimigo da Estaca só fala (não arranca).
- Dever da Própria Pele pula quando não há matéria com "?".

## As medidas (provas_ramos_presa.py)
- Valor num ano (uma conta sobre os custos do código, com uma obra Comum por dia como base): prova 0,3% de diferença (1,9% sem remédio), chão 5,9%, leito 0,5%. Limite: 15%.
- Aberto: a Estaca custa mais em rondas do que o monte rende (cerca de 500 de prata por ano a menos que nada, na mesma conta). Passa no limite de 15%, mas é lado fraco. Proposta: a ronda já trazer o monte.
- Força, 4000 lutas, erro ±2,2: Flecha Só Firmada de −8,3 a +0,2, remate com surpresa até +7,0, resposta (chegar colado) até +1,9. Batida de −3,9 a +7,0 (a mais forte: dois de espada e um de arco, um à frente e o de arco atrás), resposta 0. De Todo Leito com a resposta: −0,1 e −0,8.
