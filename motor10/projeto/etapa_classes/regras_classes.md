# 33. AS CLASSES (a parte 2, fase 4) — rascunho do capítulo

> O contrato: `projeto/etapa_efeitos/DESENHO.md`, seção 8 (e 9, 10, 11, 12.7). Os números: `tabelas_classes.py`. O motor: `classe.py`. O banco: `provas_classes.py`.
> A missão oculta: `projeto/etapa_classes/MISSAO_OCULTA.md`. Onde este rascunho e o DESENHO divergem, vale o DESENHO; as leituras da construção vão marcadas (LEITURA).

## 33.1 O que é
A classe é uma **identidade que o mundo reconhece**: um nome, uma raridade, assinaturas (habilidades do catálogo, próprias e passivas), uma fraqueza e, da Rara para cima, um voto ou um fardo.
**Não se escolhe num menu.** No fim de cada ato o `classe.py reconhece` olha o personagem; quando as chaves de uma classe fecham, ela é OFERECIDA. Nada entra sem o "aceito"
(`python3 classe.py aceita CHAVE`; "agora não": `classe.py recusa CHAVE`). Nenhuma classe toca o total da obra nem o teto dela (5.5): o item decide.

## 33.2 A escada

| Raridade | Chaves (número · feito · segredo) | A nova entra no | Teto | Famílias | Dano fixo | Valor: entrada · topo |
| --- | --- | --- | --- | --- | --- | --- |
| Comum | Iniciante · o trabalho visto | Iniciante | Perito | 1 | 0 | 1–5 · 10 |
| Incomum | Treinado · o exame | Aprendiz | Mestre | 2 | 0 | 3–7 · 12 |
| Rara | Treinado nas duas mães · a PROVA (uma vez só) | Aprendiz | Grão-Mestre | 3 | 3% | 5–10 · 20 |
| Épica | Mestre numa, Treinado na outra · um feito do mundo · o SEGREDO | Adepto | Grão-Mestre | 4 | 5% | 10–20 · 26 |
| Única | Mestre no caminho · o primeiro da medida por uma estação | Adepto | Grão-Mestre | 4 | 5% | 10–20 · 30 |
| Lendária | Lendário na mãe · o legado · a cadeia | Iniciante (+1 por obra, até Perito) | Grão-Mestre | 5 | 10% | 15–25 · 40 |
| Mítica · Primordial | só por evento do Mestre | — | — | 5 | 10% | até 40 |
| Secreta | só o FEITO TORTO (nunca listado à mesa) | como a raridade dela | | | | |

A raridade sobe a variedade (famílias de estado, campos), não o dano: no máximo uma assinatura forte de duelo por classe. O dano fixo entra no grupo TÉCNICA (até +40% com as
habilidades); o número fixo, no teto de +8. Ninguém fica imune.

## 33.3 As chaves e a oferta
- **O número:** a mão nas mães (a maestria; "uma mão de arma" é a melhor das quatro).
- **O feito:** o TRABALHO VISTO (Comum: os atos do personagem contados pelo registro, um ato por sequência de eventos do mesmo tipo; a bancada pelo treino do ofício; as lutas vencidas pela
  luta; a guarda, a defesa e o escondido, o Mestre registra: `classe.py visto CONTADOR N`) · o EXAME (Incomum: `classe.py exame CHAVE com=PID`, diante de quem tem a mão de Mestre e não o
  odeia; paga o salário de um bloco dele; reprovar não fecha) · a PROVA (Rara: `classe.py prova CHAVE`; a chance antes; o dado de cem agora, ou a próxima luta de verdade com a condição;
  **falhou, a classe fecha para sempre**) · o FEITO DO MUNDO, o LEGADO e o EVENTO (o Mestre: `classe.py feito CHAVE "o que"`) · o FEITO TORTO (a luta vê alguns; os outros, o Mestre:
  `classe.py torto TORTO`).
- **O segredo (Épica):** quem tem a classe e o estima (opinião 3 ou mais) ensina em 10 blocos (`classe.py segredo CHAVE com=PID`); o escrito achado, 30 blocos de estudo (`com=escrito`);
  o pedido de confiança cumprido (33.9).
- **A oferta:** uma por vez (a mais alta que fecha, no caminho da mão mais forte; o feito torto oferece sempre: "algo mudou em você"). Diz o que dá, o que custa (a fraqueza, o voto, o fardo,
  o preço da Lendária) e o que deixa. Recusada: a Comum, a Incomum e a Rara voltam em 28 dias; a Épica numa estação; a Única vai ao segundo da medida; a Lendária e a Secreta fecham.
  O mundo só oferece subir (a classe de raridade igual ou menor à que se tem não é oferecida, salvo a Secreta e a segunda classe).
- **A pista:** a MESA mostra uma só, a da classe mais perto (a mão já fecha), contada por quem a tem, ou por quem tem o papel que sabe dela.

## 33.4 Uma por vez, a linha, a segunda
- Aceitar outra deixa a de antes. **Na mesma linha** (as mães se cruzam; as mãos de arma valem como uma), as assinaturas antigas ficam como de classe (sem vaga, com o teto que tinham);
  **fora dela** viram habilidades comuns (lição, até o Perito, ocupam vaga; sem vaga, se perdem).
- **A segunda classe:** as duas Rara ou maior e a primeira Plena. O TRIBUTO: as assinaturas da segunda param no Mestre; as duas fraquezas e os dois votos valem.

## 33.5 O que dá; a fraqueza, o voto, o fardo; os degraus
- As habilidades da classe nascem no grau da raridade (origem `classe:CHAVE`, fora das 6 vagas) e sobem pelo uso até o teto dela. As próprias e as passivas que a luta lê
  (`F['classe']`): acerto, acerto do primeiro golpe, Defesa, coragem, resistência à carga, dano fixo (TÉCNICA), o Temível, a grave que vira leve, o golpe que expõe. **A passiva com número
  vale a metade até a classe ficar Firmada.** As próprias seguem o grau da habilidade mais alta da classe (LEITURA). O dano contra um só (a Presa Jurada) vale até o dobro do teto da
  raridade (8.1); a presa, o jogador a declara e o Mestre a registra (`classe.py presa "NOME"`).
- **O voto** (de coisa que o script vê): diante da ordem que o quebraria a luta PARA e pergunta, como na jura (`Nome: recuar quebra`). Quebrado, a classe APAGA (as assinaturas dormem,
  a passiva some) e abre a PENITÊNCIA: 28 dias para um feito de dureza 4 a serviço do voto (`classe.py voto penitencia "o que"`): a classe acende um degrau abaixo; sem ela, a classe se
  perde e a porta fecha. Os votos que o script não vê, o Mestre registra (`classe.py voto quebra "o que"`).
- **Os degraus:** RECEBIDA · FIRMADA (as habilidades da classe no Adepto e um feito de dureza 3 com ela: a passiva vai ao valor cheio) · PLENA (no Mestre, ou no teto, e um feito de dureza 5
  que vira notícia: a fama de novo, a porta da segunda). A luta vencida conta a dureza dela; o Mestre registra o feito de fora da luta (`classe.py feito dureza=N "o que" noticia=1`).
- **Como se perde:** trocar fora da linha; o voto sem penitência; a Única passa a quem supera na medida; a Lendária volta ao legado na morte do dono; a morte leva todas.

## 33.6 O núcleo e o gerador
O núcleo (46, à mão) e as geradas, função pura da semente (`tabelas_classes.gera(semente, chave)`): o molde de Comum (7), o molde de Incomum (7: os caminhos sem Incomum à mão; LEITURA),
as cruzadas de duas mães (130, Rara) e de três (598, Épica), as Lendárias da crônica (uma por lenda morta e por mestre de peça Única ou Lendária), as Únicas das medidas e dos feitos
únicos, as Secretas dos 12 feitos tortos que valem no mundo (de um banco de 32) × o caminho de quem fez. Perto de mil por mundo. **Nada se grava inteiro:** o `mundo.json` guarda só o dono da
Única e da Lendária (`mundo.classes`); os feitos tortos do mundo, no `mundo.oculto`.

## 33.7 A gente do mundo
Pela mesma função da semente (`classe.da_vida`): Comum a quem tem a mão de Iniciante no caminho do papel; Incomum à metade dos de Treinado; Rara a 1 em 4 dos que têm duas mãos de
Treinado (LEITURA: o DESENHO diz 1 em 3; a CL9 pede de 3 a 8%); Épica à metade dos de Mestre com duas Treinadas. Quem não tem papel nenhum (a gente dos saves de antes do papel):
o caminho da mão mais forte (LEITURA). Os rivais: o novato Comum; o oficial Comum ou Incomum; o veterano Rara a 1 em 2, a outra metade Incomum (LEITURA, pela CL9 no mundo de Ferord)
(Épica a 1 em 4 dos de nível 100 ou mais: LEITURA, pela CL9); a Lenda Épica a 1 em 2, a outra Rara (LEITURA, pela CL9); o primeiro do ranking com a mão de Mestre, a Lâmina-Mor. O
veterano e a Lenda ganham uma segunda mão de Treinado. O mestre ferreiro da capital nasce Temperador ou Mestre de Molde. A gente não recebe oferta: nasce com a classe.
O mundo novo a recebe no `gera.py`; **o mundo que já existe, no evento de entrada da fase 4** (`python3 classe.py entrada`, uma vez; a segunda recusa): o personagem não ganha classe, só
a OFERTA do que as chaves dele já fecham.

## 33.8 As medidas e a Única
Toda semana a conta (o ranking e a caça; `mundo.medidas`). No fim da estação, quem lidera e tem a mão de Mestre no caminho leva a OFERTA da Única (o personagem) ou a toma (a gente;
quem a tinha a perde, as assinaturas viram comuns). Nunca dois donos. A primeira versão conta o ranking e a caça (os bichos mortos; LEITURA: todos, não só os de grau C).

## 33.9 A missão oculta (o pedido de confiança)
Cada pessoa com nome guarda um pedido selado pela semente (`tabelas_classes.missao_de`); alguns lugares guardam um segredo (1 em 5, até 6 por mundo). O pedido abre quando a pessoa
confia (opinião 4 ou mais) e o personagem tem o feito (a mão de Treinado no caminho do papel dela, ou a fama 10), no lugar dela; até 3 abertos. A entrega, a visita e a caça o script vê;
o recado, o segredo e a vingança, o Mestre dá por cumpridos (`classe.py missao cumpre PID`). Cumprido: a paga do bolso de quem pede (a prata nunca aparece nem some), a confiança (+2) e,
1 em 4, a chave segredo de uma Épica da mãe do papel. Vencido o prazo: −3 de opinião e fecha para sempre. O selado não vai à mesa; o SÓ O MESTRE mostra os perto de abrir (opinião 2 ou 3).

## 33.10 A mesa
- No "Você": `CLASSE: o Malhador (Comum) · Firmada · o Malho Quente no Adepto · para Plena: …`; a oferta (uma linha, `classe.py ver` diz o resto); a pista; os pedidos abertos.
- No SÓ O MESTRE: os feitos tortos do mundo, o prazo da cadeia, os pedidos selados perto de abrir, os feitos tortos do personagem.

## 33.11 A régua (a CL1)
O duelo e o 3 contra 3 se medem de verdade (8.000 lutas por casa, espelhado: com menos, o ruído passa da folga). O feitio, a fala, o ofício e as de luta cujas assinaturas fortes a luta do
banco não roda (o Sangrador de Campo: o Sopro de Volta é de dia) se medem pelo modelo (c) (LEITURA): a assinatura mais forte vale metade dos pontos da força dela (a habilidade pelo grau;
a própria normal na Rara, forte da Épica para cima, apelão no topo; a passiva 2,5, metade na Recebida) e cada outra um décimo. Os acertos da régua (LEITURA, pela CL1): o Primeiro Talho +1
(não +2); a Chama de Voto já +2 de Defesa no Aprendiz; a Chama do Reino +3 no Perito; o Troco +3% desde a entrada; a Presa Jurada +5% a +6%; o Anteparo com a Guarda de Bigorna até o Perito.
