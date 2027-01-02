# Área 5, parte 3: as 24 essências na arma

Código: `armas_ess.py` (chamado pelo `armas_var.py`). Números: `tabelas_armas_ess.py`. Prova: `provas_armas_ess.py`.

## Níveis
A arma fala UMA essência de cada vez, no nível do corpo (`essencias.no_corpo`): sussurro (Incomum, Rara), voz (Épica, Única), lei (Lendária para cima). O nível de cima leva junto o que o de baixo dava onde a
tabela diz "o mesmo"; a lei que se gastou, ou que não achou o que fazer naquele golpe, deixa falar a voz. Em quem já caiu, a essência não diz nada. Essência que veio do núcleo só toca: não fala.

## Quando fala
- Só no golpe do dono, no turno dele. Golpe livre, segundo golpe e golpe de resposta não falam (a corda, o malho erguido, a arma atirada e o golpe da ordem falam).
- Se o golpe disparou uma reação, a reação foi o prêmio: a essência cala nele.
- A RESPOSTA da essência (água apaga o fogo, e assim por diante) cala o poder; a tela diz uma vez por alvo. O defeito continua.
- Nunca dois estados no mesmo golpe.
- Liga com virtude (bronze-tardio, aço-de-neblina, aço-anzol, aço-de-trégua, amieiro-de-parteira): a virtude fala, a essência dorme.

## Ordens
| ordem | o que faz | custo |
|---|---|---|
| `baixar a voz` | a arma fala um nível abaixo (voz ou lei) | de graça antes do 1º golpe; depois 1 ação |
| `calar a arma` | some o poder, o defeito e o sinal; luta como a mesma arma sem essência. A lei não se cala com o dono abaixo da metade do PV | idem |
| `acordar a arma` | volta tudo; o primeiro golpe tem +2 (uma vez por luta) | idem |
| `chamar terra`, `chamar sal` | a lei | 1 ação |
| `chamar vida em ALIADO`, `chamar elo em ALVO` | a lei | 1 ação |
| `chamar passagem em ALVO` | a voz atira a arma; a lei alcança através de gente | 1 ação |
| `chamar sombra em ALVO` | a lei | de graça, uma vez por luta |
| `chamar sorte`, `chamar sorte em ALVO` | rola de novo, ou troca o dado | de graça, dito antes |
| `chamar tempo e ORDEM` | se o golpe errar, a ação e o fôlego voltam e faz-se a ORDEM; a ordem que estava na fila fica | de graça, dito antes |
| `chamar vento`, `chamar passagem` (sussurro) | liga ou desliga o passo depois de ferir | de graça |
| `arrancar espinho` | tira o espinho cravado em você | 1 ação |

## O defeito
Matéria de nome: a área 1 cobra o defeito dela. Parte de chefe e essência de núcleo cobram a linha abaixo, sempre com o número na tela; peça dada não cobra; o coro da essência cala.

| essência | o que se cobra |
|---|---|
| fogo | no escuro: -2 na Defesa (-4 contra tiro): metade da pena do escuro some para quem bate em você |
| gelo | cada aparo, seu ou contra você: 1 de durabilidade a mais |
| raio, água | feitiço de raio: +25% |
| terra | fuga -6 |
| vento | Defesa -2; o empurrão leva 1 casa a mais |
| peso | a luta inteira com 1 de fôlego a menos (sai do máximo) |
| sal | toda cura 20% menos |
| luz, som | sem surpresa |
| sombra | sob sol forte, sem abrigo: dorme a luta inteira (a tela diz no começo) |
| silêncio | sem brado nem animar |
| vida | 7 dias sem uso: dorme até abrir ferida |
| podridão | aliado colado se cura 25% menos |
| tempo | no 3º turno, 1 ação a menos |
| sorte | depois de um crítico, o golpe seguinte tem -4 |
| passagem | abaixo de 1/4 do PV, cai na casa errada |
| espinho | no começo da luta, -2% do PV máximo |
| vazio | poção, feitiço de cura e o acerto da bênção em você: metade |
| elo | aliado colado que cai: -5% do PV máximo |
| veneno | falha total: você se envenena |
| sangue | rodada sem ferir ninguém: -1% do PV máximo |
| fome | da 5ª rodada em diante, rodada sem ferir: -1 de fôlego |
| mente | depois de ferida grave ou de matar gente, a noite rende metade do sono |

## As 24
O texto de cada nível, a cena, quem quer e a marca na ferida estão em `tabelas_armas_ess.ARMA_ESS` (é o mesmo que a página do caderno diz). A tela só mostra o que o personagem conhece; do
resto, "a arma pede alguma coisa: ?" (a ordem às cegas funciona).

## Com o jeito (§8)
Arma pesada (machado, martelo, as de duas mãos) e vento: a casa a mais não traz acerto a mais, e o contragolpe da lei sai uma vez por rodada, uma rodada sim, outra não. Alabarda e espinho: um golpe por saída. Adaga (com jeito ou sem, porque fere muitas vezes por turno), só na lei: veneno com a dose do sussurro e teto de 20% de um golpe, uma vez por turno; vento com o contragolpe da arma pesada. Azagaia e passagem: não há o que chamar. Machado ou malho e peso: fica só o gasto do aço. Sabre e vento (não recua no golpe em que atravessou), machado
e água (aparado não passa dano).
- Raio, nível 3 (arma Lendária): quem leva o golpe larga a arma de metal só se não a segurar (2d20 + a mão que tem nela contra 22; chefe: só no crítico); a tela diz a conta. O som na voz e no nível 2 baixou: zune 1; o eco é de 7% (12% na Lendária) do golpe.

## Força medida (`provas_armas_forca.py`, AFO6 a AFO9)
Tetos: a essência sozinha até 9 na Épica e 15 na Lendária; com o jeito, até 15 e 21. 200 lutas por medida (erro 8); vento e espinho com 800 (erro 4). O que ela soma na cena dela:

| essência | cena | Épica | Lendária |
|---|---|---|---|
| fogo | 3 contra 3 | +2 | +4 |
| gelo | com um malho dos seus | +4 | +3 |
| raio | 3 contra 3 (num duelo, a Lendária soma +11 contra malha e +19 contra placa) | 0 | +3 |
| terra | 3 contra 3 (no corredor contra três fracos a luta já estava ganha: 0 e +1) | 0 | +3,5 (2.400 lutas) |
| vento | duelo | +9 | +10 |
| peso, água | placa contra placa | +4, +3 | +7, +4 |
| sal | contra morto-vivo ou trasgo | +4 | +6 |
| luz | 3 contra 3 no escuro | +6 | +8 |
| sombra | contra três mais fracos; contra placa | +6; 0 | 0; +12 |
| som | contra placa | +6 | +8 |
| silêncio | contra placa; contra mago com um guarda | +10; +2 | +10; -2 |
| vida | 3 contra 4 | +2 | +3 |
| podridão | couro; peça com efeito | 0; +2 | +4; +6 |
| tempo | 2 contra 2 | +4 | +12 |
| sorte | duelo | +4 | +4 |
| passagem | de trás dos seus, em corredor | +4 | +1 |
| espinho | contra arqueiro | +11 | +15 (2.400 lutas) |
| vazio | contra clérigo | +4 | +4 |
| elo | 2 contra 2 | +2 | +2,5 |
| veneno | duelo | +7 | +9 |
| sangue | duelo | +1 | +7 |
| fome | contra três mais fracos; peça com efeito | +3; 0 | 0; +6 |
| mente | couro contra placa | +4 | +5 |

Na bateria final: o tremor da terra tira 25% do PV máximo de quem cai e 12% de quem fica de pé (era 12% e nada), e só empurra quem de fato bate em algo; o elo dá +4 no acerto e 60% / 75% no dano da conta dele (era +2 e 25% / 30%); o espinho da Épica só prende com golpe de 30% do PV máximo ou mais.

As mais fracas são terra, vida, passagem e elo: movem pouco a vitória (2 a 4), e o que dão está no lugar e na ordem da luta.
No 3 contra 3, a terra já não custa vitória ao próprio lado (0 e +1).

Essência somada ao defeito, na cena que cobra o defeito (as duas juntas; nenhuma perde mais de 8 nem passa do teto): fogo no escuro 0 e 0 (só o defeito: -2 e -4); vento +2 e +6 (só o defeito: -6);
luz e som surpreendidos -6 e -4, -4 e 0; fome e vazio até -2; as outras ficam no que a essência dá. O defeito que não move a vitória aparece mesmo assim, com o número: raio, água, sal, elo, espinho, podridão, sangue.

## Depois dos juízes (o que mudou)
- O peso tirava 1 do fôlego do começo, e o fôlego que se toma no primeiro turno devolvia no ato: não custava nada. Agora sai do MÁXIMO, a luta inteira; a arma calada devolve, a acordada tira de novo. A fuga da terra também volta com a arma calada.
- O vento (-2 na Defesa; -1 se só o núcleo o traz) e a sorte (-4 depois do crítico) saem na tela com o número, a cada vez que cobram.
- O fogo no escuro: metade da pena do escuro, e não a pena inteira.
- Silêncio: quem está sem voz não ouve o golpe vir (+4 no acerto contra ele). Vazio: cada ponto de Mana arrancado tira 1% do PV. Terra, na lei: quem cai perde 25% do PV, quem fica de pé 12%. Raio: na voz salta até 2 casas para outro inimigo, e só pega um dos seus se não há inimigo ao alcance.
- A lei que não achou o que fazer deixa falar a voz.

## O arremate

- A vida: o golpe que fere fecha 35% do que feriu na Épica, 70% na Única e 100% na Lendária (até dois golpes). Na cena dela (3 contra 4, 2.400 lutas): Épica +2, Lendária +3; a cura por luta dobra (8% para 16% do PV máximo).
- A página da terra e a do elo dizem: serve em grupo; num duelo quase não muda nada.
- Passagem na mão do mundo: atira a arma quando não alcança ninguém (a voz e a lei); no sussurro, também atravessa quando isso deixa o inimigo entre ele e um dos seus.
- Sorte e tempo: os números saem como os dos golpes; a linha e a ordem levam o nome da pessoa; o chamado do tempo diz que o erro na ação a mais não conta.
- A prova longa (`provas_armas_forca.py`): o AFO6 mede o machado com tempo e com vento em duelo contra escudo (800 lutas ou mais); o AFO7 roda com 2.400 lutas ou mais.
