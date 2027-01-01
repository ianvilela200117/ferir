# 11. FALAR, POUPAR E OS VIVOS (`cena_fala.py`, `tabelas_cena_fala.py`; prova: `provas_cena_fala.py`)

**Em uma linha:** no meio da luta se fala, e a hora decide; quem sobra vivo é uma decisão com preço.

## Falar (`NOME: falar JEITO com ALVO [por ...]`)
Custa a ação. A conta: 2d20 contra a base do jeito + Vontade e coragem de quem ouve, menos o bônus do atributo de quem fala e as parcelas da hora (ele ferido, abalado, o chefe caído, a sua palavra, a índole quando se sabe). `(?)` na tela: há coisa que o personagem não sabe e que entra na conta. 4 falas por lado numa luta, uma por turno; repetir no mesmo alvo vale −4.

| Jeito | Passa | Falha |
|---|---|---|
| `ameaca` (Força) | medo nele | feio: vem em quem falou |
| `oferta` (Carisma): `por 12 prata`, `2 comida`, `conserto`, `passagem` | vai embora; ao chefe, leva todos e encerra | agora sabem que há prata |
| `insulto` (Astúcia) | +2 no acerto e −2 na Defesa dele; vem em você | um abalado deles se refaz |
| `nome` (Carisma) | perde a reação; a próxima fala sua vale +6 | ele aprende o seu |
| `largar` (Força; alvo abalado, acuado ou por um fio) | SE RENDE | encurralado, +2 no acerto |
| `tregua` (Carisma; ao chefe, com 2 de 4 condições) | a rodada seguinte sem golpe: `falar embora`, `falar recolher NOME`, `falar pergunta` | tomam por fraqueza |
| `semear` (Astúcia; `por 1` a `7`, fato verdadeiro) | ele para de caçar; o chefe deixa de firmar | o chefe ri, eles se firmam |
| `blefe` (Astúcia) | medo em todos que temem a lei | tudo o que disser vale −4 |
| `aviso` (sem dado, sem ação; a um dos seus) | ele sai do lugar e perde uma ação | |
| `baixo` (Empatia; bicho sem ferida) | os seus recuam, ninguém deve nada | o bicho avança |

O inimigo também fala. Ao seu personagem a fala dele é uma escolha (`falar sim` / `falar nao`), nunca tira a sua mão. Sem resposta até o seu turno, é não.
Golpear na trégua por ordem nova é quebrar a palavra (e erra ou acerta, dá no mesmo); os companheiros não golpeiam sozinhos.

## Pegar vivo
- `de chapa [em ALVO]` / `de fio`: dano ×0,75, só de perto e em gente; o golpe que derrubaria faz render.
- `amarrar NOME`: quem se ajoelhou de mentira mostra a faca (o truque acaba); o rendido solto pode apanhar a arma quando os dele são mais.
- `acabar NOME`: matar o rendido custa fama 3 e, ali e a duas estradas, ninguém mais se rende por 91 dias.
- `tomar chifre de NOME`: disputa de Força ou Agilidade.

## Os vivos (`indole.py presos`, `pergunta NOME`, `destino CHAVE [NOME|todos]`)
Sem resposta até o próximo bloco, vão embora. Uma pergunta é de graça (há quem minta).

| Chave | O que acontece |
|---|---|
| `solta` | vai embora; volta ao bando (se foi fome, leva 1 de comida da sua carga, dito antes, e sai dele); 1 em 4 reaparece um dia |
| `descalca` | 1 de metal a cada dois; com perigo, 1 em 3 morre no caminho |
| `amarra` | em 100: 50 a patrulha, 30 os dele soltam, 20 o mato |
| `entrega` | vai junto, come 1 por dia, foge (6%; de noite 12%); chega pela lei do lugar |
| `jura` | sobre uma peça sua; quem quebra volta em 28 dias |
| `fole` | um, 14 dias, num povoado com forja; preso na estrada, vai junto até lá (come, e pode fugir) e só lá começa |
| `troca` | só o cabeça: 3 a 7 dias; prata do bando (até metade do que há), 1 em 4 nada |
| `mata` | fama −1; se rendido, é a palavra quebrada e crime |

Lei (a fama é uma por captura, e não uma por entrega): Belogar enforca (fama +1); Quitânia, um mês de trabalho; Grundar, um ano de picareta; Orvália pergunta quem lança; nas Marés ninguém recebe preso.
**Um corpo, um destino.** Uma conta só diz onde está quem se venceu e tem nome (`cena_fala.destino_de`: na mão, na caixa, preso com você, morto, ou livre), e todas as portas a consultam: a caixa, `indole.py destino`, `tramas.py prende` e `entrega`, e a virada do dia. A primeira que decide fecha as outras: levar preso fecha o pedido da caixa, sem prêmio nem preço; responder à caixa tira a pessoa de quem se pode levar. Quem ganha nome na sua mão sai da conta dos presos; quem não respira e o cabeça do bando não ganham nome; quem caiu lá embaixo é só do `cena.py desce`.
**O inimigo que volta, levado preso,** não caça ninguém enquanto está com você. Solto de graça, conta como solto na caixa (na segunda vez, 1 em 4 jura a vida a você); devolvido à casa ou fugido, volta a caçar. Quem vence num duelo não leva o outro preso: o duelo já decidiu.
**Uma vez por luta,** por qualquer porta: a fama da entrega (caixa e guarda somadas), o preço de matar (o maior: 3 se tinha se rendido, senão 1; conta também o que a palavra quebrada já custou dentro da luta) e a lei do lugar (em povoado com quem veja, e dita antes, nas duas telas). A lei é a do lugar da luta. O pedido aberto passa a dizer só o que ainda cobra. O silêncio não mata rendido. Na estrada, a conta diz à parte quem morreu e quem ficou vivo, e quem tem nome não entra nela. O golpe de chapa também rende quem foge.
**Palavra cumprida** (pagar o prometido, honrar a trégua) soma +3 nas falas quando a fama passa de 20. **Prata:** nada nasce; o que sai da bolsa entra em alguém ou no lugar.

Não há (ainda): oferecer uma peça na conversa.

## Para o GUIA do Mestre
- Depois da luta com vivos, a pergunta do fim do turno é o destino deles: há prazo de um bloco.
- A índole e o motivo nunca se dizem pelo nome sem a página; narra-se o gesto.

## A CENA: o chão que se usa (cena.py, tabelas_cena.py)

As leis. (1) Lei do Olho: o que cai só pega quem não pode sair da frente (já gastou a vez, está no chão, preso, cego, surpreendido); quem guardou a ação em `segurar` sai; a essência oposta grau 2 na arma ou na roupa também salva. (2) O dano de cena é um só por corpo por rodada, no máximo 20% do PV (8% em chefe ou grande); a única exceção é a queda da beira. (3) Ser empurrado contra o que barra dói (um quarto do golpe médio por casa que faltou). (4) O preço que a tela diz é o que se cobra: nas coisas que se jogam em alguém, 1 de fôlego, e ainda se golpeia (uma vez por turno; o esteio que pede dois golpes leva 1 ação a mais); nas outras (porta, ponte, altar, água, sino), 1 ação e 1 de fôlego. (5) O que o jogador faz com o chão, o inimigo também faz, com a mesma conta.

Alcance. O que se joga em alguém (braseiro, roda, estante, farinha, fole, esteio, mula, vagoneta, vespeiro) se alcança a até 2 casas; porta, ponte, altar, água e sino seguem como antes. Mexer nelas não custa o golpe. A roda é larga: pega a casa de baixo e as duas coladas (o teto de 20% e a Lei do Olho valem). O braseiro queima 8% do PV por rodada. O fole queima e cega por 2 rodadas quem já agiu (não empurra mais). A farinha, sem fogo, cega por 2 rodadas quem já agiu. A vagoneta joga 2 casas adiante, no chão, quem acha. O vespeiro não pega quem o derrubou nem os dele: pica até 3 do outro lado, e ali eles não têm reação nem feitiço e batem com −3.

As coisas. Braseiro, roda de velas (cortar a corda; de longe, 2d20 contra 14), estante, porta (trancada corta golpe, tiro e feitiço; arrebenta a golpes), ponte de corda (sempre 2 golpes na corda, e cada um dá só um por rodada; quando cai, quem está atento sai, um só fica pendurado na ponta e os outros se atiram para a margem), beira (empurrado fica pendurado; naquela rodada ainda se segura, e um amigo ao lado o iça; da rodada seguinte em diante o golpe derruba; `mexer beira em NOME` iça, `puxar` rende o inimigo, `pular` salta), água, lamaçal, farinha (com fogo perto, estoura), fole, sino, esteio, mula, vespeiro, altar e vagoneta.

O que se quer. `quero passar` (todos 2 casas além do último deles, com `atravessar`, uma corrida por rodada: quem já correu não bate naquela rodada; quem está colado bate nas costas; sem despojo) e `quero segurar` (6 rodadas sem nenhum passar da linha: segurou, a luta acaba em acordo, sem despojo; a partir da 2ª rodada eles tentam passar correndo, um de cada vez), antes da primeira rodada de graça. Objetivo perdido não se retoma na mesma luta, e o que o mundo impõe não se troca. Nenhum deles dá a vitória que a força não daria: pegar vivo e terminar a obra só encerram a luta quando menos da metade deles está de pé. O mundo impõe sozinho: ninguém toca nele (escolta), antes que toque (gongo da sala) e oferece pegar vivo (gente com nome). Tirar de lá e terminar a obra só o cenário do Mestre põe, no arquivo que ele dá ao `ato.py luta`: `"cena": ["estante@3"], "obj": {"k": "tirar", "alvo": 1}` (`alvo`: o número da coisa na lista `cena`), ou `"obj": {"k": "obra", "alvo": 1}`. Quem levava a coisa cai: o objetivo se perde. Não são caminho mais fácil: medidos, vencem menos do que lutar; o Mestre também pode impor os outros: ninguém toca nele, tirar de lá (`tomar`, 2 ações), pegar vivo, antes que toque, terminar a obra (`trabalhar`, 5 pontos em 8 rodadas).

O mundo. O chão do lugar é sempre o mesmo e lembra o que quebrou (conserta em 14 ou 28 dias; o esteio nunca). Ponte cortada fecha a estrada até ser refeita. O dono cobra pela caixa, com 7 dias para responder: prata (também a quem hoje não a tem), trabalho (`cena.py paga`, em 28 dias; vencido, custa fama e o dono guarda a mágoa; uma conta em trabalho por vez) ou a farpa. Passado o prazo, vale não pagar, e uma nota o diz à mesa. Se não há o que escolher (sem preço em prata, e já com conta em trabalho), a perda vem na hora, dita no fim da luta. Quem caiu lá embaixo pode ser buscado em 2 dias (`cena.py desce`). Entra uma novidade por vez, contando as lutas contra gente.

Armar o chão de um povoado: `cena.py prepara`, sem palavra, diz de cada armação a matéria, os blocos e quanto dura (`cena.py lugar` também, quando se está num povoado).

Comandos: `python3 cena.py lugar | prepara [COISA] | desce | paga | mestre`.

Linhas para o GUIA_MUNDO.md:
- CENA: ler as linhas do chão antes de narrar a luta; narrar quem sai da frente e quem é pego. `?` na opção quer dizer que o personagem não sabe o que a coisa faz: o Mestre não diz.
- Antes de armar ou esperar em casa: `cena.py prepara`. Depois de briga que quebrou coisa: ver a caixa.
