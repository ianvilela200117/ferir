# O DUELO, O INIMIGO QUE VOLTA E A MISSÃO DA CLASSE (a etapa do Dia 310, a frente DUELO)

> O pedido do jogador: habilidade que se usa, consequência de verdade, classe que cresce, e nada que prometa o que não faz.
> Os números: `tabelas_duelo.py`. O motor: `duelo.py`, `desafeto.py`, `caminho.py`, e os ganchos marcados `(a equipe, duelo)` nos outros módulos.
> O banco: `provas_duelo.py` (DU1 a DU18).
> As três partes: o capítulo do `REGRAS.md` (A), o texto do `GUIA_MUNDO.md` (B), as linhas do `MUDANCAS.md` (C). No fim, o que a junção precisa saber (D).

---

## A. O capítulo novo do `REGRAS.md` (com o número que couber; aqui, N)

**N. O duelo, o inimigo que volta e a missão da classe.** Três coisas que põem gente com nome do outro lado: quem quer medir-se com ele, quem ele deixou escapar, e quem vive da mesma arte. A luta de quem não duela sai igual, golpe por golpe; e o que chega sozinho (o desafio, o inimigo, a missão) só vale no save que tem o marco `entrada/duelo`.

N.1 **O duelo a primeiro sangue** (`ato.py duelo`). Um contra um, na praça, à luz, a três casas de distância. Os dois precisam de 75% do PV para começar.

- **Acaba** quando um chega à metade do PV, cai, baixa a arma (`Nome: render`, ou a coragem que quebra: num duelo não se foge pelas costas) ou deixa a praça (quem sai perde). **Ninguém morre:** quem cai fica caído e firme, e ninguém bate em quem caiu. Os dois à metade no mesmo instante: perde quem ficou com menos PV (a fração), e iguais, ninguém vence.
- **O preço é de verdade:** a ferida, o fôlego, a Mana e a peça que se gasta são os da luta de sempre. Perto de 1 em cada 4 duelos deixa uma ferida grave em alguém.
- **Quem não segura a mão.** É 1 em cada 10, é da pessoa (a mesma, sempre) e vai dito antes: "dizem que não segura a mão quando o sangue esquenta". Com ele, na metade do PV a luta **para e pergunta**:
  - `Nome: parar`: ele baixa a arma, leva um último golpe, que fere mas não mata, seguram o outro, e vale a regra. Quem não parou perde até 2 de fama.
  - `Nome: seguir`: daí em diante é luta de verdade. Pode morrer gente, e a aposta é de quem ficar de pé.
- **O desafio que chega.** O primeiro, de 8 a 16 dias depois do nascimento (ou da entrada). Depois de cada um, 14 dias de sossego (e pelo menos 7 depois de um duelo lutado); daí em diante, a cada 7 dias, 1 em 2 de chegar outro: dá um a cada 2 ou 3 semanas, contra quem vive de arma ou de feitiço de luta (nível 3 ou mais, 16 anos ou mais). Vem alguém do lugar, ou um aventureiro, um caçador ou um ladino de até duas estradas. Nunca a família, nem quem já desafiou há pouco (os 6 últimos).
  - **De força parecida:** a chance dele é MEDIDA com dado à parte: 40 duelos de ensaio apontam quem serve, 120 confirmam, e é a dos 120 que se diz e que tem de ficar entre 30% e 70%. Conta os dois inteiros, **com o melhor que o personagem guarda** (esconder a arma boa no dia do pedido não rende adversário mais fraco nem partido); a quem está ferido, a mesa diz também a de hoje. Depois de três vitórias seguidas, quem vem é mais forte (de 12% a 35%).
  - Chega pela caixa, com 10 dias para responder: aceito · aceito, e aposto a arma contra a técnica dele · recuso. Calar é recusar. **Recusar custa 1 de fama** (a quem tem), e a pessoa lembra (−1). Aceito, o duelo o espera na praça até 17 dias depois do desafio; **não aparecer custa 2 de fama** e −2 na memória dela. Aparecer e largar antes de um golpe tirar sangue vale como recusa.
  - A classe que carrega o fardo do nome que anda (33) tem 7 dias de sossego em vez de 14.
- **Ele também desafia:** `ato.py duelo` diz quem aceita ali, a arma, o que dizem da mão dele, quanto põe na mesa e a chance; `ato.py duelo NOME` abre. Uma vez a cada 28 dias em cada lugar. Quem já mandou a carta não se desafia à parte: responde-se a ela. A pessoa aceita se a chance dele está entre 20% e 80%. A aposta se escreve como sair: `aposta=40`, `aposta 40` ou `40 de prata`. Com `chance` no fim, só a conta: a de agora, com as feridas, o fôlego e o céu de agora (41).
- **A aposta** sai dos dois e vai a quem vence:
  - `aposta=40`: prata. No desafio que chega, 15% da bolsa mais curta (de 5 a 300; menos que isso, só pela fama). Na que ele propõe, o outro põe até metade da bolsa, e **menos quanto mais certo está de perder** (com 80% de chance para o personagem, um oitavo).
  - `aposta=ITEM`: peça contra peça que valha perto dela (de 0,6 a 1,5 vez o preço, e até uma categoria acima ou abaixo); quem não tem, põe em prata o que ela vale. **Quanto mais certo de perder, menos ele põe;** se a chance do personagem passa de 62%, ninguém põe peça na mesa: só prata. A arma que o outro tem na mão nunca entra.
  - `aposta=tecnica`: a arma da mão (ou o foco, de quem só tem o foco nela) contra o jeito da técnica dele. Vencida, `habilidade.py copia` abre sem ter de vê-la três vezes (29.6). A assinatura de classe e o poder que não se copia ficam de fora.
  - Quem vence quem morreu leva a aposta do que caiu com ele.
- **O que o duelo dá.** +2 de fama a quem vence (a quem jurou o Nome Calado, nada: aqui, na missão da classe e na guarda); a experiência de quem venceu aquele nível; marca às técnicas usadas como uma luta pequena (a dureza para em 2); +1 na memória do outro, vença ou perca. **Não dá:** despojo, feito grande, cópia de graça por ter visto (só a apostada). E 1 em cada 4 vezes alguém da praça que assistiu **aprende uma técnica que ele mostrou**.
- **Matar num duelo** (só depois de `seguir`) não dá fama, a casa do morto não esquece (−5 em cada um) e a notícia diz que passou da regra.

N.2 **O inimigo que volta** (`desafeto.py ver`). Quem escapa de uma luta com ele pode ganhar nome.

- **Quem ganha nome:** no fim de uma luta contra gente (o salteador, o bandido da cena) ou goblin, o mais forte dos que fugiram, saíram ou foram soltos. Se ninguém escapou, um dos caídos que não morreu: o campo ficou com eles, e os dele o levantam; ou é luta da cena e o campo é dele, e o homem está na mão dele (abaixo). **Um a cada 75 dias, e no máximo 3 vivos.** O bicho, o chefe com nome e o morto-vivo não.
- **Sai da conta de onde veio** (o bando da estrada, o ermo, a sala) e leva só a parte dele da prata que já era do bando. O que ele veste existe só na luta: não é peça do Livro de Itens, e ninguém a leva.
- **O que a luta deixou nele:**

| A pior ferida | Leve | Grave | O que fica (metade da pena da ferida, para sempre) |
| --- | --- | --- | --- |
| braços | o braço torto | a mão aleijada | −1 · −2 no acerto |
| pernas | manca de uma perna | a perna dura | −1 · −2 na Defesa |
| tronco | a costela mal colada | o peito afundado | −2 · −3 no fôlego |
| cabeça | um olho vazado | a cara cortada ao meio | −2 na iniciativa (a grave também perde a primeira ação) |

  - **O medo:** do que mais lhe tirou PV (a família da arma, o fogo, o feitiço). −4 na coragem dele quando alguém do outro lado traz aquilo.
  - **A lição:** +2 na Defesa dele contra a arma (ou o feitiço) com que o personagem o feriu. Mudar de arma vale. A cada volta de que escapa, ele aprende outra vez.
- **Como volta:** de 7 a 28 dias depois, 2 níveis acima (e nunca abaixo de três quartos do nível do personagem). Espera na estrada, e toma o lugar do encontro na primeira viagem dele. **Não quer prata: quer ele.** `viagem.py atacar`, ou `viagem.py fugir` (e ele continua lá).
  - **Vem do jeito que acha que basta** para vencer 4 em cada 10: sozinho; com até 3 homens (do bando daquela estrada, que ele completa com gente do lugar maior da ponta; ou goblins do ermo dele); ou mais bem armado (até o Raro, e nunca melhor do que a arma e a armadura que o personagem usa). Quem anda sozinho encontra, quase sempre, um homem sozinho. Se sozinho já é demais (mais de 55%), **veio antes de sarar:** com 85%, 70%, 55% ou 40% do PV, e a tela diz quanto. Ele conta com o melhor que o personagem guarda, e a chance dita é a do que está em uso.
  - A chance vai dita antes de escolher, medida em 60 lutas de ensaio, com o que ele traz à vista e com o escuro e o céu daquele bloco.
  - Contra quem veste Épico ou melhor ele já não chega: quem ficou forte de verdade deixa os velhos inimigos para trás.
  - Volta até 3 vezes; na terceira de que escapa, ou se vence a terceira, desiste. Enquanto não volta, o rancor dele age como o de qualquer inimigo (34). Se fica com o campo, a prata que os salteadores levariam vai para a bolsa dele.
- **Na mão dele** (caído ou rendido, com o campo): a caixa pergunta, e o turno não fecha sem a pergunta à mesa. Sem resposta até o dia seguinte, a guarda.

| A letra | O que faz |
| --- | --- |
| solto | ele volta. **Solto pela segunda vez, 1 em 4 jura a vida:** o laço de jurado, e anda com ele como todo companheiro, com o querer e a ganância dele |
| entrego à guarda | +1 de fama, e a forca. **1 em 5 foge da cadeia antes**, e volta. A mesa fica sabendo no dia seguinte |
| acabo com ele ali | morto fica morto. Custa 1 de fama a quem tem: matou quem já não lutava |

  - A guarda não quer goblin, nem quem não é procurado (na luta da cena, só o que tem nome de bandido: salteador, bandido, ladrão, pirata, capanga e outros assim). Aí são duas letras: solto, ou morto ali. Sem resposta, o homem vai embora (e volta), e o goblin morre.

N.3 **A missão da classe em três elos** (`caminho.py`). A classe chama o passo seguinte sozinha, com gente que já vive no mundo. **O segundo e o terceiro elos SÃO os feitos que os degraus já pediam** (33): não há um segundo caminho, e nenhum degrau vem sem as habilidades no grau dele. Vale para toda classe, também as variantes e as altas; quem tem duas tem uma missão por vez, a da primeira que ainda não é Plena.

| O elo | Quando | O que é | O que dá |
| --- | --- | --- | --- |
| 1. O mestre | 7 a 14 dias depois da classe | alguém que sabe mais do caminho quer ver trabalho: 2 ou 3 obras do ofício dela (ou 2 lutas), ou 12 blocos de prática; 35 dias para fazer e mostrar na terra dele (`caminho.py mostra`) | +6 marcas na habilidade da classe que está mais atrás, e +2 na memória dele |
| 2. O rival | 3 a 6 semanas depois | alguém da mesma classe (sem ninguém, do mesmo caminho) vem medir-se: 10 dias para responder, e mais 10 para a prova | o feito de dureza 3 que a Firmada pede, e fama (+2 no duelo, +1 no ofício) |
| 3. A escolha | 3 a 6 semanas depois da Firmada | o mestre e o rival brigam pelo nome da classe, e ele fica com um: **o outro vira inimigo, para sempre**; 10 dias para escolher, e mais 28 para a prova, que é contra ele, na terra do mestre. Não escolher fecha o elo, e os dois lembram (−1) | o feito de dureza 5, com notícia, que a Plena pede, e +3 de fama |

- **A prova.** Da classe que vive de luta, o duelo (N.1). Das outras, um bloco e um dado, contra o que o outro faria: a obra contra a obra, a leva contra a leva, a cura contra a cura, o rito contra o rito, o rastro, a venda, o passo, o feitiço (`caminho.py prova`). A mesa diz a chance de agora antes do dado, que é um só. O dado: 2d20 + o bônus do atributo do ofício + 2 por grau da mão + 2 por categoria da melhor peça que ele fez e leva (nos ofícios que fazem peça).
- **A chance vai dita antes, e fica na faixa do elo:** de 35% a 65% no segundo, de 25% a 45% no terceiro (se ninguém da arte cabe nela, vem o mais perto, e a carta diz quanto). De força muito diferente, um dá **partido** ao outro: no duelo, a luta acaba antes para quem o dá (de 40% a 10% do PV perdido, em vez de metade); no ofício, um número. O partido se combina no dia do pedido, pelo melhor que o personagem guarda: daí em diante, a mão que cresce e a peça melhor contam inteiras.
- **O preço é o prazo.** Perdeu, recusou, calou ou deixou passar: o elo fecha por uma estação (91 dias), e o outro leva 1 de fama. Duas vezes com a mesma pessoa, ela não o prova mais, e o mundo procura outra. No terceiro elo, perdida a prova, ela volta do mesmo lado: o inimigo já está feito.
- Se o mestre ou o rival morre antes, o mundo procura outro, sem custo. Se a classe muda, a missão da nova começa do primeiro elo; a de quem já é Firmada, do terceiro.

N.4 **As medidas** (`provas_duelo.py`):

- **Parando no primeiro sangue, ninguém morreu em 600 duelos,** nem contra quem não segura a mão; com `seguir`, 48% dessas lutas matam alguém. O duelo dura 2,3 rodadas, a técnica aparece em 84% dos lados, e em 26% deles alguém sai com uma ferida grave.
- **A chance que a tela diz é a do dado** (300 provas de cada): na forja, dita 39% e saiu 39%; na cura, 34% e 36%; no comércio, 29% e 30%; no duelo do segundo elo, 42% e 42%; no do terceiro, 25% e 23%.
- **A missão serve às 975 classes do catálogo:** toda classe tem um mestre e um rival, que são duas pessoas; 499 se provam no duelo, 476 no ofício. Em 42 o rival é da mesma classe; nas outras, do mesmo caminho.
- **O inimigo que volta** vence a volta em 45%, 41% e 37% das vezes, contra um personagem de nível 5, 12 e 25.
- **Num ano inteiro do robô** (uma viagem a cada duas semanas, uma briga a cada sete): 4 inimigos ganham nome, nunca mais de um vivo de cada vez; chegam 17 desafios, um a cada 22 dias; a Firmada da Comum vem no Dia 103; a prata do mundo não muda, e o estado chega inteiro ao fim.

---

## B. O texto para o `GUIA_MUNDO.md` (até 450 bytes)

**O duelo, quem volta e a missão da classe:** chegam pela caixa, com a chance dita. O duelo (`ato.py duelo NOME`) corre como luta e para na metade do PV; com quem não segura a mão, espera `parar` ou `seguir`. Quem escapou volta na estrada: narre a cicatriz, o medo e a lição (`desafeto.py ver`). `caminho.py ver` diz o elo e o que falta. Quem é o mestre, o rival e o inimigo tem nome e casa: use-os na cena.

---

## C. As duas linhas do `MUDANCAS.md`

- **O duelo e o inimigo que volta** (a equipe): `ato.py duelo` (a primeiro sangue: acaba na metade do PV, ninguém morre, com aposta em prata, peça ou técnica); quem escapa de uma luta ganha nome, cicatriz, medo e lição, e espera na estrada (`desafeto.py`).
- **A missão da classe em três elos** (a equipe): o mestre, o rival e a escolha que custa, que são os feitos que a Firmada e a Plena já pediam (`caminho.py`). O banco: `provas_duelo.py`, DU1 a DU18.

---

## D. Para a junção

- **A porta do save:** o módulo `duelo` está em `etapa310.FRENTES` (o marco `entrada/duelo`; a entrada põe só ele, e nada nasce). Num save que já passou pela entrada da etapa: `duelo.py entrada`, uma vez.
- **Os módulos na mesa:** `duelo`, `desafeto` e `caminho` no fim de `tabelas_mundo.MODULOS`; o evento novo `duelo` em `EVENTOS`, e em `estado.XP_EVENTOS` (é nele que sai a experiência de quem venceu quem ficou de pé).
- **Os ganchos,** todos de uma linha e calados sem duelo, sem inimigo e sem o marco: `luta.py` (`_cai`, `_moral`, `_fim`, `passo`, `_turno`, `resultado_diz`, `situacao`, `ordem`, `golpe`), `magia.py` (a Defesa dos três lances, `fere`), `viagem.py` (`anda`, `_diz_enc`, `le`, `pagar`, `_luta_abre`, `acerta`), `ato.py` (o comando, o `luta_fecha`), `agora.py` (`linhas`), `habilidade.py` (`_vistas`), `classe.py` (`da_luta`).
- **Para a lista de comandos do `REGRAS.md`:**

```
python3 ato.py duelo [NOME] [aposta=PRATA|ITEM|tecnica] [chance]      o duelo a primeiro sangue: quem aceita aqui · desafia, ou abre o marcado · só a conta (N.1)
python3 desafeto.py ver | mestre                  quem lhe quer mal · SÓ O MESTRE: quando cada um volta (N.2)
python3 caminho.py [ver] | mostra | prova         a missão da classe: os três elos · o trabalho diante do mestre · a prova de ofício (N.3)
python3 provas_duelo.py [N] [so=DU1,DU8]          as provas do duelo, do inimigo que volta e da missão da classe: DU1 a DU18 (N.4)
```

- **No capítulo 33** (os degraus), depois de "um feito de dureza 3" e "de dureza 5": "(a missão da classe os traz: N.3)".
