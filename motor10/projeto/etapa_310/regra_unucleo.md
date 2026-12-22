# A regra das habilidades únicas: o núcleo (a etapa 310, a parte 10)

Escrito pela parte ÚNICAS-NÚCLEO para quem junta. O pedido do jogador: "Cada classe também deve ter habilidades especiais, habilidades únicas, entendeu?". O contrato: `DESENHO.md`, seções 10, 10.1 e 10.2. Os dados: `dados/unicas/*.json` (tirados de `projeto/etapa_310/classes/`). O motor: `tabelas_unicas.py` (os dados e o conferidor), `unica.py` (o núcleo), `unica_luta.py`, `unica_oficio.py`, `unica_gente.py` (as portas dos três domínios). O banco: `provas_unicas.py`.

**O capítulo só entra no livro com a CL-TEXTO zerada** (as três partes que fazem as habilidades: a luta, o ofício, a gente). Até lá, a mesa marca "[o motor ainda não faz]" ao lado do nome, e o motor recusa o uso antes de qualquer preço.

## 1. O capítulo novo: 33.12 As habilidades únicas (entra no `REGRAS.md` depois do 33.11)

### 33.12 As habilidades únicas: o que só a classe dá
**Toda classe tem uma habilidade que ninguém mais tem.** Vem com a classe: a Recebida já a dá, e quem nasce com a classe a tem desde o primeiro dia. Mestre, livro, lição, eco e legado não a ensinam; quem perde a classe a perde; com a classe apagada, ela dorme. Trocar de classe nunca a faz virar habilidade comum.

- **Quem tem quantas.** A Comum e a Incomum têm uma. Da Rara para cima, as próprias da ficha (a maioria tem duas; o Malheiro de Guerra, o Fiel do Santuário, o Sangrador de Campo, o Espreitador e o Eco de Ferida têm uma). A cruzada de duas mães tem a do par; a de três, a do par mais forte com o **remate** da terceira mãe (o que acontece se a única pegou); a Secreta, a do feito torto com o **sabor** do caminho de quem o fez; a Lendária da crônica, a da lenda. As passivas de classe ("sempre") são à parte.
- **Os três degraus.** A Recebida tem o número menor, a Firmada o do meio, a Plena o maior. A passiva também: o número é o do degrau, e a de número 1 já vale na Recebida (antes, metade de 1 arredondava para nada).
- **As duas formas de usar.** A que se usa por ordem: na luta, `Nome: fazer PALAVRA [a escolha] [em ALVO | em ALVO e ALVO | casa N]` (`fazer convite`, `fazer chama escudo`, `fazer osso perna em Rui`, `fazer duas em Rui e Ana`); fora dela, o comando que a ficha diz. A que não gasta ação vai junto do golpe: dá-se antes a ordem de golpe, depois a única, e as duas saem no mesmo turno. A reação dispara sozinha, quando o gatilho dela acontece. O preço e o limite se conferem **antes de qualquer dado**: sem com que pagar, sem uso, sem o gatilho, nada acontece e nada se gasta.
- **O limite** é por luta, rodada, dia, noite, semana, estação, saída ao ermo, viagem, obra, peça, ferida, carcaça, fechadura, lugar, masmorra, pessoa, ou "tantas de cada vez" (a vaga volta quando a coisa acaba), e conta no save (`marca.unicas`). O que é do dia ou da saída e se gasta na luta volta da luta gasto.
- **O preço** (o fôlego, a Mana, o cansaço, o sono, o PV, a matéria, a durabilidade, a prata, a dívida) sai no mesmo evento do uso. A prata do preço muda de mão, não some. O PV do preço nunca mata: sobra 1.
- **Os tetos são os de sempre:** o dano a mais entra na TÉCNICA (+40%), o número fixo no +8, a couraça em 75%, a proteção nunca abaixo de um terço. Um dado só se rola de novo uma vez. A venda melhor não passa do teto da loja, e vale o maior dos motivos, não a soma.
- **A gente do mundo também a tem:** o mestre ferreiro, o rival, o bandido com classe. Quem o personagem conhece se apresenta com o nome dela; de quem ele não conhece, só o que se vê.
- **Os comandos:** `python3 unica.py ver` (as suas, com os números do degrau) · `ver CHAVE` (a de uma classe) · `lista` · `usa CHAVE [alvo=...]` (a que se usa fora da luta).

**As ligas** (a dupla de mãos do par: a mão dupla, a troca ligeira, o ofício na luta...) deixam de ser número que valia sempre: agora são o jeito da única do par (`dados/unicas/cruzadas.json`, "ligas").

**O banco** (`python3 provas_unicas.py [N] [so=CU1,...]`): CU1 toda classe de 12 sementes tem a sua, nenhuma repete, ninguém a usa sem a classe · CU2 o conferidor dos dados e o que ele recusa · CU3 os limites e os preços · CU4 as portas da luta (os 15 gatilhos da luta acontecem; sem quem faça, a luta é a mesma, dado por dado) · CU5 a ordem chega a quem a faz, uma vez, com o alvo e a escolha; a torta se recusa · CL-TEXTO nenhum texto morto (`provas_unicas.py falta` lista o que falta).

## 2. As linhas velhas a trocar

- `REGRAS.md:3239` (33.1): trocar "assinaturas (habilidades do catálogo, próprias e passivas)" por "assinaturas (habilidades do catálogo e passivas), **a habilidade única dela (33.12)**".
- `REGRAS.md:3257` (33.2, fim): juntar " A habilidade única de cada classe: 33.12."
- `REGRAS.md:3275` (33.4), depois de "**fora dela** viram habilidades comuns (lição, até o Perito, ocupam vaga; sem vaga, se perdem)": juntar "; a única some com a classe, e não vira comum".
- `REGRAS.md:3280` e `3281` (33.5): trocar "**A passiva com número vale a metade até a classe ficar Firmada.**" por "**A passiva com número tem um para cada degrau (33.12), e já vale na Recebida.**"; e trocar "As próprias seguem o grau da habilidade mais alta da classe (LEITURA)." por "As próprias seguem o DEGRAU da classe (33.12)."
- `REGRAS.md:3286` (33.5, os degraus): trocar "a passiva vai ao valor cheio" por "a única e a passiva sobem de número".
- `REGRAS.md:3316` (33.10): juntar no fim " Debaixo dela, `ÚNICA: …` (o nome, a ordem, o limite do degrau e o que resta) e as passivas."
- `REGRAS.md:3320` (33.11): juntar no fim " O Guarda-Linha se mede no campo dele, a luta no lugar onde mora: é só ali que o Posto vale."
- `REGRAS.md`, "Os comandos": juntar `python3 unica.py ver | lista | usa CHAVE | falta` e `python3 provas_unicas.py 300`.

(Os números das linhas são os do ramo de onde esta parte saiu; conferir por grep antes de trocar.)

## 3. As linhas para o `GUIA_MUNDO.md` (na seção AS CLASSES E A MISSÃO OCULTA)

- **A HABILIDADE ÚNICA (REGRAS 33.12):** cada classe tem uma que só ela dá. A MESA mostra a linha `ÚNICA:` do jogador (a ordem, o limite, o que resta); na luta é `Nome: fazer PALAVRA` (a que não gasta ação, depois da ordem de golpe); fora dela, o comando da ficha ou `python3 unica.py usa CHAVE`. O Mestre a oferece na parada quando ela cabe, e narra a dos outros quando a luta a mostra: o nome só de quem o personagem conhece.
- Onde a mesa disser "[o motor ainda não faz]", a habilidade não se usa nem se promete.

## 4. A linha para o `MUDANCAS.md`

## A etapa 310 (fora do jogo): as habilidades únicas, o núcleo
- **Por quê:** o jogador: "cada classe também deve ter habilidades especiais, habilidades únicas". As 18 classes Comuns e Incomuns não tinham nenhuma própria, e a maior parte das próprias das outras era só um número. **O que entrou:** o catálogo (`dados/unicas/`, 322 habilidades com os números dos três degraus), o conferidor dele (`tabelas_unicas.py`), o núcleo (`unica.py`: quem tem, quando pode, o que custa, o que diz; a conta em `marca.unicas`, com o gravador que recusa), as portas dos três domínios (`unica_luta.py`, `unica_oficio.py`, `unica_gente.py`), a linha na MESA, na ficha, na oferta e na apresentação, e `provas_unicas.py`. **Mexidos:** `tabelas_classes.py` (PROPRIAS, PASSIVAS e LIGAS leem do catálogo; as chaves velhas do save seguem lidas), `classe.py`, `estado.py`, `pessoas.py`, `luta.py`, `oficio.py`, `encanto.py`, `alquimia.py`, `caca.py`, `viagem.py`, `fala.py`, `mercado.py`, `manha.py`, `masmorra.py`, `corpo.py`, `magia_mundo.py`, `ato.py`, `gente.py`. A luta de quem não tem classe segue igual, dado por dado (B0). **Consertos no caminho:** o Primeiro Talho valia em todo golpe (o `classe_bateu` nunca se gravava); a passiva de número 1 zerava na Recebida; o `classe.py exame` quebrava no teste do ofício.

## 5. O que mudou de força, medido (a CL1, 4.000 lutas por casa, o motor de antes e o de agora, as mesmas sementes; pontos na Recebida · na Plena)

| A classe | antes | agora | por quê |
| --- | --- | --- | --- |
| o Guarda-Linha | −0,0 · +5,8 | −0,6 · +5,4 longe do posto; +0,3 · +9,6 no posto dele (8.000 lutas) | o Posto só vale na luta do lugar onde ele mora |
| o Pelejador | +3,4 · +10,4 | +3,4 · +7,7 | o Primeiro Talho valia em todo golpe; agora é +1, +2, +3 só no primeiro |
| o Anteparo | +2,5 · +10,6 | +2,5 · +5,8 | o Corpo na Frente dava Defesa sempre; agora só a quem se põe na frente de um dos seus |

As outras onze (as Raras, Épicas, Únicas e Lendárias de luta) ficaram iguais, número por número: as próprias delas seguem no número velho até a parte da luta registrar a habilidade nova. **Quando a parte da luta fechar, a CL1 se mede de novo inteira.**

## 6. Os dados: o que se ajustou ao tirar de `projeto/etapa_310/classes/`

A fonte agora é `dados/unicas/`. Os ajustes: o PV baixo que se pede do alvo (`pv_abaixo`) e o dele mesmo (`pv_abaixo_eu`, o Já Morri) são números diferentes; o Golpe de Rito se arma por `fazer rito`; o Bolso Falso se usa na luta por `fazer bolso`; o Osso por Osso diz a escolha na ordem (`fazer osso perna em ALVO`); 53 habilidades ganharam o limite escrito em número (`usos` e `por`), que só estava no texto.
