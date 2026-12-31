# Área 9, parte 1: as habilidades passivas

Código: `passivas.py` e `tabelas_passivas.py`. Os dez combinados que rendem: `passivas_renda.py`.

## As regras gerais
- Três tipos: de REGRA (mudam uma regra; ocupam a vaga própria), da VIDA (o corpo aprende; não ocupam vaga) e COMBINADOS (rendem sozinhos; ocupam a vaga própria).
- A vaga própria: 3, mais 1 a cada 25 níveis até o 150, depois mais 1 a cada 50; teto 12. A que não couber ocupa vaga de golpe. A passiva do catálogo entra primeiro nela. Num mundo sem a etapa a conta é a antiga.
- A de regra dorme enquanto se veste peça acordada da essência oposta, e não se aprende com ela vestida. A da mesma essência corta o treino pela metade.
- A da vida conta no máximo 1 por dia, sobe no máximo um grau por semana entre todas, dorme se fica sem uso. O grau 3 dá uma voz ao corpo (essência nível 2), uma só (`corpo ESSÊNCIA`, 28 dias entre trocas).
- Largar leva 7 dias; para reaprender, o dobro. Aprender: `aprende K de=PESSOA [blocos=N]` (mestre), `aprende K` (o que aconteceu com você), `copia K de=PESSOA` (visto em três dias diferentes; o dobro). Um treino por vez.

## As de regra (13)
| chave | nome | o que faz | custa | anula |
|---|---|---|---|---|
| ferro_pai | O Ferro não Mata o Pai | golpe de arma que você forjou nunca o mata: a zero de PV você cai firme, e continua caído (o sangue e o fogo que ele deixa correm como sempre) | vale ao contrário: golpe seu não mata quem veste armadura da sua mão; cai firme, e volta | largar a arma e bater com outra; matar depois, preso |
| ferro_primeiro | O Ferro vai Primeiro | o golpe de arma que o derrubaria parte uma peça que você veste (Incomum ou melhor, com metade da durabilidade, da sua mão ou feita para você): você vai ao chão, com 1 PV. É o salvamento do dia | a peça acaba e não se conserta: só se funde | feitiço, sangue, veneno e fogo não param no ferro; gastar o aço antes |
| barganha_chao | A Barganha no Chão | você não morre: fica caído e firme, e perde outra coisa para sempre, à escolha entre três | o que se perde; cada coisa só se perde uma vez, uma barganha por ano, e sem três que restem morre-se | golpe em quem já está caído; fogo que consome; morrer fora de luta |
| dor_depois | A Dor Vem Depois | as duas primeiras feridas leves abertas nesta luta não pesam nem derrubam até o fim dela (o sangue corre como sempre; a grave pesa na hora) | acabada a luta, abrem todas, e a leve abre grave; se cair, abrem ali | alongar a luta: o sangue não espera |
| um_por_vez | Um de Cada Vez | se não saiu do lugar desde o turno passado, do segundo inimigo de perto que o acerta na rodada em diante o golpe entra um terço a menos | o que não coube procura outro: o aliado colado em você leva o terço cortado | tiro, bicho grande, quem voa; empurrá-lo |
| suor_reza | O Suor que Reza | cada bloco pesado de malho (forja, treino) devolve 2 de Mana, até 6 por dia | o sono e o descanso devolvem metade | tirar-lhe o martelo; bloquear a oficina |
| erro_guardado | O Erro na Parede | a obra sua que saiu abaixo pode ir para a parede (`pendura ITEM`): a próxima do mesmo tipo e categoria, em 91 dias, leva +8 no Processo | a pendurada não rende nada, e enquanto está lá toda obra de outro tipo leva −2; se a segunda também sair torta, 28 dias sem pendurar | roubá-la, ou rir dela na praça |
| sonho_ferro | O Ferro no Travesseiro | `travesseiro BEM ou ITEM`: 2 blocos de sono, uma vez a cada 7 dias, trazem duas essências: a certa e uma da mesma família | sono ruim: o dia seguinte pesa | vazio no corpo; vigia que o acorda |
| troca_palma | A Troca na Palma | `troca ITEM BEM`: a loja paga a peça em bens dela, 15% acima do que daria em prata, e a prata do balcão não importa (uma peça por praça a cada 7 dias) | a praça aprende: por 14 dias aquela loja paga 3 pontos a menos em prata | balcão vazio; mercador que lhe quer mal |
| fiel_balanca | O Fiel da Balança | `julga LUGAR a\|b`: num nó de três gentes que está na rua, a sua sentença é aceita na hora, sem dado | a sentença vira lei: o mesmo princípio tem de sair igual; contrariou, perde o dom de julgar | provar que você tem parte no caso |
| deixa_um | Deixa Um | o veio em que você deixou a última unidade volta: o Raro em 60 dias, o Épico em 182, o Único em 364, até 2 | o último pedaço fica para quem chegar primeiro; tirar o último de qualquer veio perde o dom por um ano | cavar o que ele deixou |
| lei_fogo | A Lei do Fogo | acampado, o bando que chega é hóspede se cada um comer (`senta`: 1 de comida por cabeça): até o sol ninguém fere ninguém, e eles contam uma coisa verdadeira da estrada | você também não fere; e eles veem a carga | bicho não senta; sem comida para todos, não vale |
| sai_chuva | Sai com a Chuva | partindo com chuva, neve, vento forte ou neblina, gente nenhuma o encontra na estrada (só se todos os seus também souberem) | o bicho encontra, e vê primeiro; viajando com o tempo ruim, +1 de cansaço por bloco | esperá-lo na chegada; o céu limpo |

- Um de Cada Vez: do SEGUNDO inimigo de perto que o acerta na rodada em diante, entra um terço a menos (o desenho dizia do terceiro, pela metade; medido, quase não agia). O terço cortado vai num aliado colado.
- Das três da queda (Ferro vai Primeiro, Ferro não Mata o Pai, Barganha no Chão) age uma só por luta. Só a primeira gasta o salvamento do dia.
- Barganha: pede três perdas possíveis; não age no golpe em quem já está caído, no fogo, nem duas vezes. A escolha: `perde CHAVE`; sem resposta até o dia seguinte, a primeira.
- Olho perdido: −4 no acerto do tiro, e uma reação a menos na primeira rodada.
- Peça perdida na barganha: fica muda no Livro (`peca/IID.muda`) e sem os efeitos dela, na mão de quem for, dentro e fora da luta.

## As da vida (11)
| chave | nome | essência | passos (dias ou fatos) | graus | custa |
|---|---|---|---|---|---|
| mao_brasa | A Mão de Brasa | fogo | 20/60/150 | o primeiro fogo de cada luta tira dele metade / pode meter a mão na obra (`mete OBRA`): +4 no Processo, e uma ferida leve no braço, certa / todo fogo, metade; o corpo tem voz | gelo morde um quarto a mais nele |
| ferro_so | A Mão de um Ferro Só | mente | 5/12/30 | nesse tipo, a conta usa a melhor oficina em que você já fez um / nesse tipo, +1 no Processo / nesse tipo, +2 no Processo; o corpo tem voz | os outros tipos: −1 no Processo / os outros: −2 / os outros: −3 |
| palavra_vale | A Palavra que Vale | elo | 3/8/20 | na praça, a loja fia bens a 10% acima do preço (`fia BEM N`), até 60 de prata / uma vez por estação, `volto` basta para um bando deixar passar / o fiado vai até 120 de prata; o corpo tem voz | fiado vencido desce um grau inteiro |
| cicatriz | A Cicatriz que Avisa | sangue | 2/6/14 | lembra 1 causa: o primeiro golpe dela em cada luta entra um terço a menos / lembra 2; bicho de espécie lembrada nunca o pega de surpresa / lembra 3; o golpe que o deixaria com mais uma ferida leve na parte marcada não abre; o corpo tem voz | contra a causa lembrada, a coragem custa mais / contra a causa lembrada, a coragem custa mais; dormir sob chuva ou neve dá +1 de cansaço / contra a causa lembrada, a coragem custa mais; dormir sob chuva ou neve dá +1 de cansaço |
| mao_matou | A Mão que Acaba | gelo | 3/10/25 | aliado que cai e sangue alheio não lhe testam a coragem / uma vez por luta, quando derruba alguém, um inimigo colado nele testa a coragem / gente que fugiria dele trava onde está; o corpo tem voz | o pedido no manso leva −1 / o pedido no manso leva −2, e a cura da fé rende metade em você / o pedido no manso leva −2, e a cura da fé rende metade em você |
| mao_poupa | A Mão que Solta | vida | 3/8/18 | gente que fugiria dele se rende / um dos poupados diz uma verdade antes de ir / bando que o conhece perde um homem antes do primeiro golpe; o corpo tem voz | sabem que ele poupa: os inimigos têm mais coragem; cada morte pela sua mão tira 1 da conta, e matar um rendido a apaga / os inimigos têm mais coragem; cada morte tira 1 da conta, e matar um rendido a apaga / os inimigos têm bem mais coragem; cada morte tira 1 da conta, e matar um rendido a apaga |
| sono_chao | O Sono de Estrada | vento | 10/30/80 | o chão descansa como cama / acampado, ninguém o surpreende / uma vez por dia, um bloco de sono vale dois, onde for; o corpo tem voz | a cama descansa menos / a cama descansa menos; depois de 14 noites sob o mesmo teto, −1 no Processo / a cama descansa menos; depois de 14 noites sob o mesmo teto, −1 no Processo |
| olho_fundo | O Olho de Mina | terra | 6/18/45 | antes de abrir a sala, sabe se alguma coisa respira nela / uma vez por descida, sai por outra boca (`boca`) / na descida nada o surpreende; o corpo tem voz | de dia, a céu aberto, o tiro sai pior |
| sangue_amargo | O Fel no Sangue | veneno | 8/25/60 | veneno nele dura a metade / bicho que o acerta fica envenenado / veneno nele dura um turno só; o corpo tem voz | poção de cura rende 20% a menos / 35% a menos / 50% a menos |
| cheiro_deles | O Cheiro Deles | espinho | 6/15/40 | bicho sozinho dessa espécie sai do caminho dele / o bando dela testa a coragem ao vê-lo / a espécie que ele mais caçou nunca o pega de surpresa; o corpo tem voz | no bando dela, você é o primeiro alvo; no rastro dela, −4 |
| voto_velho | O Voto Velho | sal | 30/120/365 | o feitiço da fé sai sem palavra: calado, ele ainda lança / o primeiro golpe de lâmina ou ponta de cada luta entra um terço a menos / a coragem dele não se dobra (+1); o corpo tem voz | nada além do próprio voto / forjar lâmina ou ponta: −2 no Processo / forjar lâmina ou ponta: −4 no Processo |
- A Mão que Acaba: o terror alcança um só inimigo colado (o desenho dizia todos a 3 casas; medido, passava da meta). O primeiro golpe lembrado (cicatriz, voto) entra um terço a menos, uma vez por luta entre os dois.

## O que conta, e quando
- Cicatriz: cada ferida que a luta deixa guarda a sua causa (`marca.passivas.aberta`); quando sara, conta 1 e entra nas causas lembradas (as 3 últimas).
- O feito do Ferro não Mata o Pai: ser ferido, ou cair, por golpe de peça feita por você, e viver. Feitiço lançado com ela não é golpe dela.
- Fel no Sangue: o dia da luta em que o veneno entrou, e o dia de duas poções, uma vez cada dia.
- Mão que Solta: só poupa quem ficou de pé com o campo; quem perdeu ou fugiu não poupou ninguém.
- Sono de Estrada, grau 2: vale para o encontro que chega no acampamento; andando, não.
- `mete OBRA`: o +4 vale só na obra pedida, e a ferida vem quando ela fechar. Obra que não existe recusa.
- O Erro na Parede: errada também a segunda, 28 dias sem pendurar (a tela diz até que dia).

## O preço se diz antes
- O mestre que cobra diz o treino e o preço no primeiro comando, com o nome da peça se for uma peça, e nada começa: o mesmo comando, outra vez, começa. No Ferro vai Primeiro a peça é a melhor armadura ou escudo em uso e ainda inteira. Se o que se ia pagar muda no meio do treino, o treino fica feito e o preço se diz de novo antes de ser cobrado. A troca da palma diz quanto a loja dá (e se não chega ao que a peça vale) antes de fechar. A sentença que contraria outra sua avisa que custa o dom.
- A barganha sem resposta até a virada do dia cobra a primeira das três; a tela diz.

## Comandos
`ver [PID]` · `repara PID` · `aceita K` · `aprende` · `copia` · `larga K` · `pendura ITEM` · `mete OBRA` · `travesseiro BEM|ITEM` · `troca ITEM BEM` · `fia BEM N` · `senta` · `julga LUGAR a|b` · `volto` · `boca` · `corpo ESSÊNCIA` · `perde CHAVE`

## Bancada
O que a área soma no Processo de uma obra para em +8 e, o que tira, em −6; depois entra no teto comum. O Ferro Só troca a oficina pela melhor em que ele já fez um, sem mexer no teto.

## O que esta entrega não faz
- Fora por inteiro: a Boca de Túmulo (da vida) e o Ouvido do Credor (de regra).
- A regra não passa por herança. Quem é copiado não percebe.
- Suor que Reza: a prece devolve inteiro; o sono e o descanso, a metade.
- Sai com a Chuva: o bicho vê primeiro, e viajar com o tempo ruim dá +1 de cansaço por bloco; erva e pano não se perdem.
- Voz perdida: o brado só alcança metade das casas, e o pedido manso ou firme leva −4.
- Força (teto +6 por dom, +10 somados): numa luta só UM dos jeitos de aguentar age, o primeiro que a cena pedir (`um_por_vez`, `dor_depois`, `ferro_primeiro`, `cicatriz`, `voto_velho`, `mao_brasa`); o Ferro vai Primeiro deixa com 1 PV e no chão. A prova `provas_passivas_forca.py` reprova acima do teto.
- Sono de Estrada: no chão vale a cama; na cama, 1 de sono a menos; no grau 3 o primeiro bloco dormido do dia vale por dois.
- Deixa Um: conta a coleta e o veio de matéria com nome; o veio volta ao ermo de onde saiu; quem tira o último fica um ano sem o dom.
- Sai com a Chuva: o tempo é o da hora da partida; o feito conta só a viagem que chega ao destino.
- Lei do Fogo: depois do `senta` ninguém marcha sozinho; até o sol, nem bando nem desafeto.
- Mão que Solta: rendido morto apaga a conta; cada outra morte pela mão dele tira 1. Mão que Acaba: cada vida poupada tira 1.
- O Cheiro Deles: a conta é por espécie, e o alvo é a mais morta.
- Peça que Fica: só as famílias fundo, brasa e a comum fazem efeito; as outras caem na comum.
- Palavra que Vale: conta por missão cumprida, encomenda entregue ou fiado pago no prazo (uma por dia), e desce por fiado vencido. Não há adiantamento de encomenda.
- Ocupado, para as passivas, é luta aberta, viagem, caça ou descida. O dia do próximo desafiante, que o jogo guarda sempre, não ocupa ninguém.
- Bicho e sem vida não são gente: não contam na Mão que Acaba nem na que Solta, e não se rendem a ninguém. A espécie do bicho é a da ficha da luta.
- Mão que Solta: quem quer contar vidas segura a mão e deixa os outros se renderem; cada morte sua tira 1.
- Ferro que Morre Primeiro: a peça que não quebra não serve de escudo.
- Cicatriz que Avisa: a coragem custa mais enquanto houver de pé, do outro lado, quem bata com a causa lembrada.
- Mão que Solta: nenhum poupado volta como desafeto.
- Voto Velho: a arma recusada não se cala; o custo é só o do Processo, se a lâmina for a obra.
- Mão que Acaba: a prova de Vontade para aceitar rendição está em `passivas.segura`, à espera de quem a chame (a área 11); enquanto ninguém chama, a tela não a diz nem a cobra.

## As provas
- A matriz (uns 110 s de processador): `provas_passivas_matriz.py`, toda passiva por todo caminho em que se aprende, todo verbo por cada desfecho que grava, e todo efeito da área aceito pelo gravador. Efeito novo sem amostra nela reprova.
- Curtas, em toda mudança: `provas_passivas.py`, `provas_passivas_dons.py`, `provas_passivas_caminho.py` (a luta, o acampamento, a dose e a obra pelo caminho do jogo) e `provas_passivas_renda.py`.
- Longas, só quando os números mudam: `provas_passivas_forca.py` e `provas_passivas_renda.py ano 20`.
- A força medida, em pontos de vitória: um por vez +4,7; mão que mata +2,2; ferro primeiro +5,5; dor depois +3,8; cicatriz e voto velho no grau 3, juntos, +6,3; três juntas +8,8. Tetos: +6 por dom, +10 somados.
