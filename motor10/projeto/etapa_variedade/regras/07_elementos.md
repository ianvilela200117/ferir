# 07. O elemento contra quem e onde (área 7, parte 1)

Código: `elementos.py` (a conta, o chão, o céu, os lugares que puxam, a porta, como se descobre) e `tabelas_elementos.py` (os números e as frases). Prova: `provas_elementos.py`. O corte, os feitiços novos, o resto no corpo e as obras contra magia: `07_magia_var.md`.
Tudo abaixo só vale no mundo com o marco da etapa da variedade. O que o jogador ainda não sabe sai "?" na tela, e fica "?" na boca do Mestre: o Mestre conta o **sinal** (o que se vê e se cheira), nunca o que aquilo faz.

## 1. A conta
- Todo feitiço tem uma essência (alguns, duas: a primeira decide). `seta`, `juízo` e `espinho` são de pão: o lugar e o corpo não mudam nada neles.
- **Puxada** (o chão, o céu ou a roupa a chama): o feitiço fere ×1,15 (a tela diz "15% a mais"). **Engolida**: ×0,7 ("30% a menos").
- Tudo o que ajuda, somado (o chão, o céu, a roupa, a combinação de estados e a quebra da fera), não passa de ×1,5; tudo o que atrapalha não desce de ×0,5. O come-magia continua zero.
- Feitiço que dura, e não fere: onde é puxado dura 1 rodada a mais; onde é engolido, 1 a menos (nunca menos de 1). O feitiço de campo não tem prazo: puxado, o chão o sustenta sem Mana por rodada; engolido, custa 2 de Mana por rodada. Cura de uma vez não muda.
- O cenário (gás, pedra, chama, eco) nunca tira mais de 20% do PV de um corpo de uma vez; do chefe, 8%.

## 2. O chão
Sai do lugar da luta (o habitat, o tipo, o molde da masmorra). O Mestre pode dizê-lo no cenário: `"chao": "oficina"`, `"santuário"`, `"rio"`, `"neve"`, ou qualquer outro da tabela. `"onde": LUGAR` diz em que lugar a luta acontece.
| Chão | Puxa | Engole | O que só ele faz | A resposta |
|---|---|---|---|---|
| brejo | água, veneno | terra | o primeiro fogo de grau 2+ que fere acende o **gás**: 40% do dano em quem está até 1 casa do alvo, dos dois lados; uma vez; depois engole o fogo | sair de perto; 2 rodadas de vento, ou chuva |
| mata | vida, espinho | luz | fogo de grau 2+ deixa a casa **acesa** 3 rodadas; com vento, anda. Dois desses sem água nem chuva, e a mata pega depois da luta: madeira e erva a zero | água de feitiço, chuva |
| descampado | vento, som | sombra | raio de grau 2+ vai em **quem está mais alto**, seja quem for o alvo pedido | descer; ficar entre os outros |
| serra | terra | água | som ou terra de grau 3+ solta **pedra** na casa do alvo: quem já agiu apanha e cai | agir depois |
| gruta | sombra, som | vento, luz | do terceiro fogo em diante **falta o ar** (1 de fôlego por rodada, a todos). O som **volta** na rodada seguinte, pela metade, em quem estiver na casa | feitiço de vento; sair da casa |
| ruína | podridão, sal | vida | sangue ou podridão de grau 3+ **levanta um morto** contra quem lançou, uma vez | sal ou luz antes, na mesma luta |
| povoado | elo | podridão | fogo de grau 2+: 1 em 3 de pegar num **telhado**. Quatro rodadas, e a casa se perde: o dono traz a conta (20 de prata) | água de feitiço, chuva; vizinho que gosta de você encurta o fogo |
| oficina | fogo | gelo, água | o fogo de inimigo no **dono** (10 peças feitas) vale metade, uma vez por rodada; a obra aberta ali guarda a outra metade | apagar a forja antes, com água |
| rio | água | fogo | o que empurra leva 1 casa a mais; enxurrada e aguaceiro custam 1 de Mana a menos | sair da água |
| santuário | luz, sal | podridão, sangue | pacto de grau 2+ dobra a **dívida**, e o sacerdote sabe quem foi. Quem cai ali não morre de sangrar | lutar na porta |
| neve | gelo | fogo, vida | o fogo **derrete** a casa (encharca) e na rodada seguinte ela gela: prende quem ficou | andar |

## 3. O céu (só a céu aberto)
| Céu | Puxa | Engole | E mais |
|---|---|---|---|
| chuva | | som | apaga a casa acesa em 1 rodada; som não passa de 4 casas |
| vento | vento | veneno | sopra para um lado, que a tela diz: a chama e a névoa vão para lá |
| neblina | sombra, água | luz, raio | feitiço mirado não passa de 4 casas; quem lança mostra onde está ao arqueiro |
| sol alto (limpo, meio do dia) | luz | sombra | um lado tem o sol na cara: cego dura 1 turno a mais nele |
| noite | | | fogo e luz mostram quem os lançou até o fim da rodada seguinte |
| inverno | gelo | vida | água de feitiço vira gelo no chão: quem anda para lá testa Agilidade contra 24, ou cai |
| lua cheia (noite limpa) | mente, sorte | | feitiço de mente que não pega procura o mais perto do alvo, de qualquer lado |

## 4. A roupa (o peito, só em gente)
- **Placa:** o raio que a fere salta para outro de placa ou malha a 1 casa, com metade (o da `trovoada`, não: ele já escolhe o corpo); e fogo de feitiço tira 1 de fôlego. `elementos.py forra`: 1 couro da carga, 1 bloco, 28 dias sem salto.
- **Malha:** o raio gosta dela. **Couro:** encharcado dura 1 turno a mais. **Pano:** o gelo gosta dele, e o primeiro fogo que o acerta fica ardendo; mas nunca fica molhado mais de 1 turno.

## 5. Os lugares que puxam
- Há lugares cujo chão chama uma essência só, qualquer que seja o habitat. Quem tem olho (Percepção ou Sabedoria 30) nota um sinal ao chegar, uma vez. O que é, só provando.
- Ali o feitiço daquela essência vai mais forte, e o de grau 3 ou mais **não deixa resto no corpo**: o chão o bebe. Cada um estraga alguma coisa, e a página diz o quê.
- **O chão guarda.** Magia forte da essência dele, largada ali três vezes em 28 dias, faz o lugar responder por 7 dias. A luta avisa antes da terceira ("mais uma vez destas, tão cedo, e ele responde"), e quem mora ao lado vem perguntar. O que ele faz, o Mestre lê no `turno.py mestre`; a mesa sabe pela notícia.
- **Estudar ali** (`magia_mundo.py estudar FEITIÇO lugar`): com a página do lugar aberta, no lugar ou no povoado ao lado. Sem mestre; os blocos de sempre e mais metade, e metade deles à noite. O feitiço sai com o sotaque do lugar: na luta ele responde ao que aquele lugar puxa.

## 6. A porta é uma balança
- Pela `porta-da-torre` (`magia_mundo.py lancar porta-da-torre para=LUGAR`) e pelo porteiro passa carga, mas o **mesmo peso volta**. Uma pessoa pesa 10; a carga, uma por uma.
- O contrapeso sai primeiro do lastro pousado na marca de lá; sem ele, do estoque do lugar de chegada, comida primeiro. Falta estoque: a porta não abre, e nada se gasta. Tirar comida de uma vila é notado.
- **A marca:** `elementos.py porta risca` (1 bloco, onde se está; à vista de todos). Cabem na cabeça 2, e mais a mão do arcano. `porta apaga` a desfaz.
- **O lastro:** `porta faz N` numa oficina (3 de metal comum cada), `porta lastro N` pousa, `porta tira N` leva. Pesa 15 na marca e 5 nas costas. Qualquer um que passe o leva.
- Passam por porta 12 de carga por semana. Lugar fechado a salto (hora surda, casa presa, estaca) não abre, nem de lá nem de cá.
- **O porteiro** (a notícia chega; só na capital onde ele estiver): `porta chama LUGAR peso=N [com=ID,ID]`, 40 de prata por pessoa, até três, para uma marca sua. Peso errado: ele fecha o livro, e nada se paga. Só o jogador faz a conta do peso.

## 7. Como se descobre
| Caminho | O que abre |
|---|---|
| acontecer numa luta | a primeira vez diz a regra e abre a página daquela essência naquele chão ou céu |
| `elementos.py prova [LUGAR] [com=FEITIÇO]` | 1 bloco, e 1 de Mana ou uma pedra de feitiço (dita em `com=`: ela se gasta): diz se puxa, engole, ou nada. No lugar ou num ermo ao lado |
| `elementos.py pergunta PESSOA` | o que o ofício dela sabe do chão: de graça a quem ela gosta; senão, 4 de prata (diz o preço antes; só o `vai` paga) |
| fazer ali | a poção que sai errada ensina |

`python3 elementos.py`, sozinho, diz o que se sabe do lugar e o que se pode fazer agora. `elementos.py paga` paga a casa queimada; `elementos.py abre` abre a fogo a estrada que o mato fechou (3 de Mana com feitiço de fogo, ou 2 tochas).

## 8. O mundo também
O mago do mundo troca de feitiço quando o chão engole o dele, e não acende o gás em cima dos seus. Quem lança por aí também larga magia no chão. Cada lugar conta para os dois lados.
