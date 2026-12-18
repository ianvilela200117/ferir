# O capítulo dos atributos (o rascunho para o REGRAS.md)

O orquestrador junta isto ao `REGRAS.md`: o 1.1 novo (troca o de hoje) e o capítulo 32 (novo, depois do 31). Os números moram no `tabelas_atributos.py`; o banco é o `provas_atributos.py` (no `provas_mundo.py`).

---

## O 1.1 novo

1.1 **Atributos.** Doze, em quatro grupos: **CORPO** (Força, Agilidade, Vigor) · **MENTE** (Inteligência, Sabedoria, Percepção) · **PRESENÇA** (Carisma, Astúcia, Empatia) · **ESPÍRITO** (Vontade, Sorte, Afinidade). O bônus de um atributo é o atributo ÷ 10. Os seis de antes (Força, Agilidade, Vigor, Vontade, Percepção, Afinidade) fazem o que sempre fizeram; os seis novos não entram na luta, na Lei do Valor, no PV, no fôlego, na iniciativa, na firmeza contra a magia nem no preço de tabela das peças: entram pelas portas novas (32.3). O teto de todo atributo é 100. O capítulo 32 diz como eles sobem.

---

## 32. Os doze atributos (a etapa dos atributos)

32.1 **A regra dos doze.** Vale no save que passou pela **entrada** (`python3 atributos.py entrada`, um evento "entrada", uma vez: o marco `mundo.oculto['entrada/atributos']`) e no mundo que o `gera.py` faz (ele nasce com o marco). No save sem o marco, tudo segue como antes: os seis novos se leem 50, o ponto do nível vai ao par de antes, ninguém ganha uso, e o que pede um atributo novo (o ponto, a ordem) recusa com a frase da entrada. A vila de teste (`vila_teste.py`) nasce sem o marco; para jogar nela pela regra nova, roda-se a entrada.

32.2 **O nascer.** Quem nasce no mundo dos doze ganha os seis novos pelo **dado do mundo** (chave por pessoa): 34 + 2d10 cada (de 36 a 54, em volta de 45), **+10 nos dois do papel** (a taverneira, Carisma e Empatia; o velho, Sabedoria e Inteligência; o mercador, Astúcia e Carisma; o sacerdote e o curandeiro, Sabedoria e Empatia; o ferreiro e o coureiro, Inteligência e Sabedoria; o guarda, Astúcia e Sabedoria; o ladino, Astúcia e Sorte; o aventureiro, Astúcia e Sorte; a lista inteira na página), e os pontos do nível pelo **molde dos novos** (+0,02 por nível em cada um; a Sorte, nada). O personagem nasce pelo dado e pelo **berço** (o da forja é ferreiro: Inteligência e Sabedoria), sem os pontos do nível. O povo não mexe nos seis novos. A gente gerada para a luta (`pessoas.padrao`) leva 45 em cada novo, mais o molde, sem dado; quem chega à luta com os seis de antes inteiros na ficha (o bicho, a ficha do cenário) fica só com os seis dele.

32.3 **As portas novas.** Todas pela conta de sempre. **"Soma por cima"** é um termo a mais no que já existe: (atributo − 50) ÷ 10, para baixo, de −2 a +5. Com 50, o número é o de hoje.

| Atributo | Onde entra |
| --- | --- |
| **Inteligência** | **a receita** do jogador (`oficio.py receita`) guarda até 4 efeitos com Inteligência 50, mais (Inteligência − 50) ÷ 20 (cortado na direção do zero), nunca menos de 2 (antes da etapa a receita não tinha teto; o resto da lista fica escrito, sem valer) · **o estudo**: os blocos para aprender um feitiço, a técnica do livro e o ensino de um mestre caem 2% por ponto acima de 50 (até 40%) · **investigar** uma frente: soma por cima · **a leva da alquimia** (fora da Lei do Valor) e **a Conjuração do arcano fora da luta**: soma por cima |
| **Sabedoria** | **a Conjuração da fé e do verde fora da luta**: soma por cima · **tratar a ferida**: meio dia de repouso por passo da soma por cima (nunca menos de meio dia) · **a cura fora da luta**: soma por cima no dado (nunca abaixo de 1) · **a estrada**: acampar e dormir no chão tiram 1 de cansaço a mais por bloco a cada 20 acima de 50 |
| **Carisma** | **vender**: a loja paga 1% a mais a cada 5 acima de 50 (até +10%; abaixo de 50, a menos, até −5%), nos bens e nas peças; a prata sai da caixa da loja (a loja sem prata não paga) · **a opinião**: o fato bom que a cena grava pesa +1 quando quem o causou tem Carisma 70 ou mais · **a conversa** (`fala.py`): no jeito manso, o Carisma soma por cima (a Vontade segue a base) |
| **Astúcia** | **comprar**: os 10% a mais da loja caem 1% a cada 5 acima de 50 (até 0%) · **a barganha** (o regateio, o negócio da fala): soma por cima · **fugir** na estrada: soma por cima · **o furto e o engano** da manha: soma por cima (os dois testes ainda não existem; quando entrarem, ela já soma) |
| **Empatia** | **aprender com um mestre**: soma por cima nos blocos (mais 2% por ponto acima de 50, junto com a Inteligência, até 40%) · **o pedido ganho**: o fato bom de quem foi ajudado (o metal que faltava, a missão paga) pesa +1 com Empatia 70 ou mais · **ler o querer**: com Empatia 70 ou mais, a MESA diz o querer da semana de quem está no mesmo lugar (até 4) |
| **Sorte** | **o achado**: a coleta que passa rende 1 a mais (do que o ermo ainda tem) com a chance (Sorte − 40) ÷ 400 por bloco; o despojo e o tesouro, a mesma chance de 1 de matéria a mais (a prata, nunca); pelo dado do mundo · **o raro do mundo**: com Sorte 70 ou mais, a chance do dom raro de quem nasce vezes 1,5, e o dom que desperta pede os feitos ÷ 1,5 · nunca na luta |

**Fora das portas** (ninguém põe): a luta, a Lei do Valor, o PV e o fôlego, a iniciativa, a firmeza contra a magia, o preço de tabela das peças.
**As portas que esperam** (o desenho as pede; o motor de hoje não tem onde): a paga do companheiro (o Carisma: −5% a cada 10 acima de 50; ninguém cobra para ir junto hoje), a comida que estraga na carga (a Sabedoria: 1% a menos por dia a cada 20 acima de 50; a carga não estraga hoje), o estudo da receita da alquimia e do encanto (todas se sabem), o teste do ensino (o ensino não tem teste). Os números estão na página.

32.4 **O caminho largo.** O ponto do nível vai a um dos **três** atributos do caminho do feito que fechou o nível (o trio guarda-se em `marca.par`), dentro da **metade** (nenhum atributo com mais da metade dos pontos de subida postos, arredondada para cima; os dois primeiros são livres) e do **teto 100**. A missão e o feito do cânone: qualquer um dos doze. A ordem do jogador (`nivel.py par forja=Percepção`) vale entre os três. O NPC põe pelo molde (o de antes mais o dos novos). O Couro de Bigorna e o Sangue Largo seguem como são (o Sangue Largo de quem nasce reparte nos seis de antes).

| Caminho | Os três | Caminho | Os três |
| --- | --- | --- | --- |
| fio | Agilidade · Força · Astúcia | cura | Sabedoria · Empatia · Vontade |
| haste | Força · Vigor · Percepção | encanto | Afinidade · Inteligência · Vontade |
| peso | Força · Vigor · Vontade | arcano | Inteligência · Afinidade · Vontade |
| tiro | Agilidade · Percepção · Vontade | alquimia | Inteligência · Sabedoria · Afinidade |
| forja | Força · Vigor · Percepção | manha | Agilidade · Astúcia · Percepção |
| couro | Agilidade · Vigor · Percepção | fé | Vontade · Sabedoria · Carisma |
| caça | Percepção · Agilidade · Sabedoria | verde | Sabedoria · Vigor · Percepção |
| coleta | Percepção · Vigor · Sabedoria | pacto | Vontade · Afinidade · Astúcia |
| comércio | Carisma · Astúcia · Percepção | a estrada | Vigor · Percepção · Sabedoria |
| a luta sem arma | Força · Vigor · Vontade | a missão e o cânone | qualquer um dos doze |

32.5 **O uso: o que se faz molda quem faz.** Cada atributo tem um **treino** (`treino_at.X`). Ganha treino quem faz, no evento do ato:

| O que se faz | Treina (1 por bloco, salvo dito) |
| --- | --- |
| o bloco de bancada (a obra, o conserto, o jornal, o ajuste; a botica e a mesa de runas) | os três do ofício (a forja: Força, Vigor, Percepção) |
| escolher um efeito da peça; pôr a receita | Inteligência, 2 por escolha |
| o bloco de estrada (a viagem, dormir na estrada, a ida e a volta do ermo e da descida) | Vigor, Percepção, Sabedoria (quem vai junto também) |
| o bloco de coleta; o de procurar rastro | os três da coleta; os três da caça (quem vai junto também) |
| treinar uma arma; a luta | os três da luta: o par da mão da arma e a Vontade (sem arma: Força, Vigor, Vontade); na luta, 1 por rodada, até 6 |
| treinar a manha | os três da manha |
| o estudo (o feitiço, o livro); o ensino com um mestre | Inteligência, Empatia (quem aprende) |
| a prece, o rito, tratar e curar | Sabedoria, Vontade |
| vender e comprar (por dia de negócio, não por peça) | Carisma, Astúcia |
| a conversa (`fala.py`) | o atributo do jeito: o Carisma no manso, a Astúcia na barganha (o teste treina a Vontade, ou a Força) |
| todo teste rolado com um atributo (`teste.rola`) | aquele atributo, 1 |
| o achado da Sorte que acontece | Sorte, 1 (a Sorte só sobe assim, pela missão e pelo cânone) |

**O preço de cada ponto sobe.** Passa-se de V para V + 1 quando o treino chega ao **custo de V**: 60 × 2^((V − 50) ÷ 10) (30 em 40, 60 em 50, 120 em 60, 240 em 70, 480 em 80, 960 em 90; a página afina, o banco julga). O treino que sobra fica para o próximo. O uso não leva atributo acima de 100. O ponto vem no mesmo evento do treino que o pagou (o gravador recusa o evento que deixa o treino no custo sem o ponto). O ponto de Vigor pelo uso sobe o PV atual junto (2 por ponto), como na subida.
**O uso mora à parte** (`marca.uso`), como a subida (`marca.postos`): a ficha mostra o atributo inteiro; **a Lei do Valor lê a Afinidade sem a subida e sem o uso** (a do nascimento e a do Mestre). A Afinidade do uso ajuda na magia e no encanto, não na bigorna.
**Quem ganha uso:** quem age bloco a bloco pelo gravador (o personagem, quem vai junto, quem o Mestre faz agir). O querer da semana dos nomeados e a conta rápida dos rivais não passam blocos: não ganham uso (crescem pelo nível).
O ritmo (AT4): o ferreiro de 4 blocos de bancada por dia, um ano, leva a Percepção de 45 a 62 e a Força de 68 a 73.

32.6 **A ficha e a MESA.** A MESA mostra, em "Você", os doze em quatro linhas (uma por grupo), com o bônus, e, no turno em que um ponto vem pelo uso, a linha "Pelo uso: Percepção 46 → 47 (a bancada)". A loja diz o Carisma e a Astúcia quando eles mudam o preço. A MESA ganha no máximo 0,4 KB (a AT8 mede: o Ferord, no turno da entrada, 396 bytes). O treino de cada um e o custo do próximo ponto: só no `nivel.py ver` e no `atributos.py ver`.

32.7 **A entrada.** `python3 atributos.py entrada` (o Mestre, uma vez; a segunda recusa): a gente que não tem os seis novos ganha-os pelo dado do mundo, pelo papel e pelo molde (32.2; os seis de antes não mudam); o personagem, pelo dado e pelo berço, e com **o uso retroativo dos dias vividos**, lido do registro de eventos desde que nasceu, pela mesma régua de custo: a bancada, a coleta e o treino de arma (pelo treino do ofício e da arma que cada evento somou), o negócio (um por dia), a estrada (o bloco de viagem e a ida e a volta do ermo), as escolhas de efeito e as receitas, o estudo e o ensino, a prece, a luta (as rodadas do texto, até 6) e os testes que o ato sempre rola (o bloco de coleta, o rastro, a obra que fecha, o pedido: o registro não guarda o dado). O ponto de subida que espera com o par de antes passa ao trio do caminho que o fechou. A saída inteira vai a `saidas/entrada_atributos.txt`, com a conta de cada atributo (de onde veio cada ponto).

32.8 **Os comandos.** `atributos.py ver [quem=ID]` (os doze, o treino, o uso, a subida, a Afinidade da lei) · `atributos.py entrada` · `nivel.py poe ATRIBUTO` e `nivel.py par CAMINHO=ATRIBUTO` (agora entre os três).
