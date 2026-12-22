# A regra das habilidades únicas na luta (a etapa 310, a parte 10)

Escrito pela parte ÚNICAS NA LUTA para quem junta. O pedido do jogador: "Cada classe também deve ter habilidades especiais, habilidades únicas… Já viu um RPG sem habilidade?", "só há o ataque básico". O contrato: `DESENHO.md`, seções 10 a 10.2; a base: `regra_unucleo.md` (o 33.12). O motor: `unica_luta.py`. Os números: `dados/unicas/*.json`. O banco: `provas_unicas_luta.py` (a cena de cada uma, a medida) e as provas LU1 a LU3 do `provas_unicas.py`.

## 1. O capítulo novo: 33.13 As únicas na luta (entra no `REGRAS.md` depois do 33.12)

### 33.13 As únicas na luta
**Só na luta em que alguém tem classe com única** a luta usa isto: a de quem não tem fica igual, dado por dado.

- **A ordem** (só de quem o jogador comanda): `Nome: fazer PALAVRA [a escolha] [em ALVO | em ALVO e ALVO | em si | casa N] [sempre] [postura]`. Confere-se inteira **antes de qualquer dado**: falta alcance, arma, alvo que sirva, matéria, fôlego, Mana ou uso, e ela se recusa dizendo o motivo e a ordem certa; nada rola, nada se gasta. Longe do alvo, quem a recebeu anda até ele e a faz quando alcança. `sempre` a repete enquanto houver uso e preço.
  - **A que gasta ação** é o turno (a de 2, o turno de duas ações). **A que não gasta** acontece e o golpe da ordem de antes sai no mesmo turno: dá-se a ordem de golpe e, junto, a única.
  - **A que espera** (`fazer cancela`, `fazer virote`, `fazer gume`...) fica armada até o gatilho dela; **a que se arma sozinha** dispara quando o gatilho acontece. `Nome: sem PALAVRA` desarma, `com PALAVRA` (ou `fazer PALAVRA`) rearma. O Amanhã Eu Pago está sempre armado para o golpe que o derrubaria; `fazer amanha` o arma também para o golpe fundo (um quarto do PV).
  - **A que só se paga se pegar** (o Corte de Penitência, a Haste em Flor, a Runa de Chumbo, o Osso por Osso, o Golpe de Rito) vai no golpe e só gasta o preço e o uso quando ele entra.
  - `Nome: fazer remate em ALVO`, só do trio na Plena: o remate sem a única, uma vez por luta (1 ação e 1 de fôlego).
- **As ordens de agora:** a luta parada diz, para cada um que o jogador comanda, as únicas que ele pode dar AGORA, com a ordem pronta, o preço e o que resta; a que não pode, com o motivo.
- **O registro** narra cada uso numa linha, com o nome da habilidade, e em baixo o que ela fez.
- **Os gatilhos:** a luta começa · a rodada vira · o primeiro golpe · acertei · errei · erraram em mim · levei golpe · derrubei · um dos meus caiu · um dos meus foi golpeado · o inimigo chega · o inimigo golpeia · o inimigo lança · o inimigo foge · falhou a coragem · e as portas de fora (o fecho, a obra, a cura, a noite, a fala).
- **O preço e a carga.** O fôlego, a Mana e a reação saem na hora; o PV do preço nunca derruba (sobra 1) e não volta na luta; a matéria, a poção, a flecha marcada e a prata saem do que ele **leva** para a luta, e o fecho desconta da bolsa e da carga; o cansaço e a dívida entram no fecho. A prata que cai no chão muda de mão. Os usos do dia, da saída e da semana voltam ao save pelo fecho.
- **Os estados** que as únicas põem têm prazo em turnos de quem os leva: no inimigo, nunca mais de 3; o turno perdido, 1 em cada 3 (o atordoado e o caído não se emendam). O mesmo estado de duas fontes não soma: vale o maior.
- **Os tetos são os de sempre:** o dano a mais vai na TÉCNICA (+40% com tudo), o acerto, a Defesa, a Firmeza, a Conjuração e a coragem no +8, a proteção nunca abaixo de um terço, a cura no teto do dia. Só quatro habilidades multiplicam o golpe fora da TÉCNICA (`vezes`): o Golpe do Mestre, a Escama Solta, o Ferro Partido e a Lua nas Costas; e o golpe livre que uma única dá nunca bate mais que 1,4 do golpe.
- **Uma ordem de cada vez (o Alferes de Guerra):** o Pendão e o Formar não se somam; a segunda ordem recolhe a primeira.
- **As Resistências da Lendária** (cabeça, pernas, sangue, ânimo, exposto, Mana, veneno, fogo): a carga e a coragem levam o número da passiva no teste de sempre; o que pegava sem teste (o sangrar, o exposto, o veneno, a brasa) passa a ter um: 2d20 + Vigor + o número da passiva contra 32 (perto de 4 em 10 na Recebida). Nunca imune.
- **A Mana do corpo:** quem tem única que se paga em Mana tem Mana, mesmo sem saber feitiço nenhum (a da Afinidade e da Vontade dele).
- **O trio e a Secreta.** O remate só acontece se a única pegou. Quando a única não tem alvo (um grito, uma bandeira, um remédio), o remate que se põe em alguém **fica na mão** e vai no próximo golpe dele que entrar. O sabor do feito torto vai junto da única, uma vez por luta (na Plena, a cada uso); o do pacto troca o preço: 3% do PV, e o fôlego e a Mana que ela custou voltam; se ela não custa nem um nem outra, o pacto não cobra nada.
- **O corpo da peça da Lendária (a Peça da Mão):** a arma que ele mesmo fez não pede lugar dobrado e, uma vez por dia, bate como a melhor dela.
- **Os outros (o robô, o rival, o bando, a gente do mundo) as usam com juízo:** no máximo uma que gasta ação e uma que não gasta por turno, a mais forte que rende primeiro; a de área, com dois ou mais nela e nenhum dos seus no meio; a cura, em quem está abaixo de 60% do PV; a que cobra depois (o Já Morri, a Barriga Vazia), só no aperto; a que custa PV, nunca abaixo de 45%; a guarda do caído, quando há caído.
- **A conta rápida** (a luta que ninguém vê) pesa cada única pela medida dela (`dados/unicas/medida_luta.json`), a seis décimos do que vale na cena que lhe serve, somadas até 40.
- **O banco:** `python3 provas_unicas_luta.py uma CHAVE GRAU [SEMENTE]` narra uma luta na cena dela · `mede N [CHAVE,...]` mede · `guarda N [CHAVE,...]` mede e grava. **Mudou número ou cena, a medida se guarda de novo:** a LU2 recusa a medida velha.

## 2. As linhas velhas a trocar

(Os números das linhas são os do ramo de onde esta parte saiu; conferir por grep antes de trocar.)

LINHAS_VELHAS

## 3. As linhas para o `GUIA_MUNDO.md`

- Na linha da HABILIDADE ÚNICA (a do 33.12), juntar: "Na luta parada, o resumo traz as ORDENS DE AGORA das únicas (com o preço, o que resta e o motivo da que não pode): o Mestre oferece ao jogador, nas PERGUNTAS da parada, a que cabe naquele momento, com a ordem pronta. A que não gasta ação vai junto do golpe: dar as duas ordens. A que se arma sozinha não se pergunta (só o `sem PALAVRA`, se ele não a quiser). A linha do registro com o nome da habilidade se narra pelo que se vê; o nome da dos outros, só se o personagem os conhece."
- Na linha da luta (os comandos): `luta "Nome: fazer PALAVRA [escolha] [em ALVO | casa N] [sempre]"` · `luta "Nome: sem PALAVRA"`.

## 4. A linha para o `MUDANCAS.md`

MUDANCAS

## 5. A medida (N lutas por casa, na cena que serve a cada uma, contra a mesma pessoa sem ela; pontos de vitória)

TABELA

## 6. O que se trocou nos dados, e por quê

TROCAS
