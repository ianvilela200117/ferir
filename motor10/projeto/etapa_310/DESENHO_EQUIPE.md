# A EQUIPE DO DIA 310: o contrato do que entra por cima do motor pronto

O pedido do jogador, nas palavras dele: "Faça um agente só para pesquisar sobre Satisfy, outros RPG, coisas que você pode trazer. Um agente somente para código [...] um só para espionar o RPG [...] pensar em magia
[...] em habilidades [...] em ofícios [...] e você entregar o melhor resultado possível. Eu não quero ter que, de novo, pedir para você refazer o motor."

O que ele já tinha pedido e continua mandando: mundo mais mágico, com muitos magos e muitas classes; habilidade que se sente, de acordo com a build do nascimento; cada classe com a sua ÚNICA;
a forja em que tudo que ele upa conta; o mundo vivo e duro, com consequência de verdade e dado de verdade. O Mestre não facilita.

Sete pessoas pesquisaram, jogaram e mediram. O que elas trouxeram está em `/tmp/claude-0/s/134252466001/scratchpad/equipe/` (`espiao.md`, `pesquisa-satisfy.md`, `pesquisa-outros-rpgs.md`, `oficios.md`, `magia.md`,
`habilidades.md`, `codigo.md`). Este arquivo diz o que ENTRA, por decisão do Mestre, e como. Onde ele cala, vale o relatório; onde ele fala diferente do relatório, vale ele.

## 0. As regras de quem constrói (todas as frentes)

1. **O motor não se refaz.** Tudo entra POR CIMA: um módulo novo (`<frente>.py`, com os números em `tabelas_<frente>.py`) e **ganchos de uma linha** nos arquivos que já existem, com o comentário
   `# (a equipe, <frente>) ...`. Quanto menor a mexida no arquivo dos outros, melhor a junção: nove frentes escrevem ao mesmo tempo.
2. **Quem não usa a regra nova não sente nada.** Uma luta em que ninguém usa a coisa nova sai igual, golpe por golpe, à de hoje (o mesmo dado, na mesma ordem). Os bancos que existem continuam passando sem
   mexer na meta. Se a lei nova muda de propósito uma lei velha, a prova dela se reescreve com o porquê, e o relatório diz qual.
3. **O dado é de verdade e rola uma vez.** Na luta, `luta.D`; fora dela, `teste.rola` (o que o jogador faz) e `estado.sorte`/`estado.sorte_fixa` (o mundo sozinho). A chance vai à mesa ANTES, com o mesmo número que o dado usa.
4. **O oculto não vai à mesa.** O que o jogador não teria como saber sai em `so_mestre(E)` ou em nota `(só o Mestre)`.
5. **A prata não nasce.** Sai de uma bolsa e entra noutra; a matéria e a peça também não nascem de graça. Toda frente que mexe em prata mede a prata do mundo antes e depois (`mercado.prata_do_mundo`).
6. **`estado.aplica` é a única porta**; `estado.valida(E) == []` depois de tudo; todo campo novo tolera a ausência (o save velho não o tem) e tem validação se puder quebrar a mesa.
7. **O save que já existe:** se a frente precisa pôr alguma coisa no mundo (uma loja, um lugar, uma lembrança), o módulo dela tem `efeitos_entrada(E)`, que devolve `[(tipo, efeitos, texto, lugar ou None)]`, com o marco
   `mundo.oculto['entrada/<frente>']` no primeiro evento, e o nome do módulo entra em `etapa310.FRENTES`. O mundo novo do zero (`gera.mundo`) chama os mesmos, no fim. A prata não muda na entrada. Os marcos nunca se rodam duas vezes.
   Sem o marco, a regra que depende do mundo fica calada, sem erro (os bancos e a vila de teste não o têm).
8. **A mesa.** O módulo entra em `tabelas_mundo.MODULOS` com `mesa(E)` ou `voce(E)`: no máximo UMA linha por sistema, e só quando importa hoje. Texto em português simples, frase curta, sem sigla, com o comando exato entre crases
   quando ele tem o que fazer. O jogador lê pelo celular e responde por letra.
9. **Nada promete o que não faz.** Cada frase que a tela mostra tem código que a cumpre, e a prova da frente confere isso.
10. **O equilíbrio.** Tudo tem preço e fraqueza, escritos. Na régua da casa (pontos de vitória a mais num duelo de iguais): 5 é fraco, 10 normal, 20 forte, 40 apelão. Nada novo passa de +15 sozinho no grau em que chega às mãos de alguém.
11. **O banco da frente** é `provas_<frente>.py`, no formato dos outros (`python3 provas_<frente>.py N`, linhas "passa"/"FALHA", a conta no fim, código de saída). Ele prova a regra, a recusa, o texto e o número.
12. **Os livros.** Ninguém mexe em `REGRAS.md`, `GUIA_MUNDO.md`, `LEIA.md`, `MUDANCAS.md` nem `CLAUDE.md`. Cada frente escreve `projeto/etapa_310/regra_<frente>.md` com três partes: (a) o texto do capítulo do REGRAS, em
    português claro, com os números; (b) até 450 bytes para a cola do Mestre (GUIA): o que ele faz com isso na mesa; (c) duas linhas para o MUDANCAS. O Mestre junta.
13. **A cópia.** Cada um trabalha SÓ na sua árvore (o caminho vem no pedido). NUNCA escrever em `/home/user/ferir`, nem em árvore de outro, nem rodar script do jogo contra um `mundo/` de verdade: a prova que precisa do save copia
    `/tmp/claude-0/s/134252466001/scratchpad/tmp_junta/save_equipe` para uma pasta própria e usa `MOTOR10_MUNDO=<cópia>`.
14. **A máquina** tem 4 núcleos para mais de dez pessoas: banco com `nice -n 10`, um processo por vez, N de 60 a 150 enquanto afina, N=300 só no fim e só nos bancos tocados. Nada de `provas.py` inteiro nem de bateria toda: isso é do Mestre.
    Comando de mais de 9 minutos roda em partes ou no fundo, com a saída em arquivo.
15. Sem identificador de modelo em arquivo nenhum. Sem travessão no texto do jogo. As falhas antigas aceitas continuam as mesmas: DN1, HB1, M10 do `provas.py`, AN5/AN7.
16. No fim: `git add -A motor10 && git commit` na sua árvore, com mensagem em português e as linhas de autoria do pedido. Sem push.

## 1. O que já entrou: A BANCADA INTEIRA (frente `bancada`)
O pacote dos ofícios, como veio (`oficios.md`): a pedra de feitiço, a botica nova (4 poções, 2 óleos, 4 frascos com a ordem `atirar`), a encomenda com história (`encomendas.py`), a peça que cresce com o dono, a receita própria, a
bancada de agora, o prato do dia, o fogo brando ou alto, o elixir de sangue. O anel fica de fora. Já está no ramo `e310-junta`, com a entrada em `etapa310.FRENTES`. Falta a conferência de fora.

## 2. PORTA: o mundo bate à porta (`porta.py`, `tabelas_porta.py`, `provas_porta.py`)
O defeito que cura: o dia seguinte ao nascimento é vazio (espião, 1.3 e 1.4; defeitos 7 a 11, 18).
1. **O fio na primeira cena.** Quem nasce num mundo com o fio tem, no próprio dia, um pedido na caixa (`caixa.nova`): alguém do lugar onde ele nasceu, que o olha e reconhece alguma coisa (as mãos, a voz, o nome, o jeito: conforme o
   berço). a) ouve (gasta 1 bloco e abre a PRIMEIRA camada do fio, pela porta que já existe) · b) deixa para outro dia (a pessoa espera, o relógio do inimigo anda 1) · c) manda calar (o relógio anda 1 e a opinião dela cai 1).
   Se quem lembra mora noutra vila, ela está de passagem por ali naquele dia (o `lugar` dela não muda) ou a primeira camada passa a alguém dali: a escolha é de quem constrói, e a história tem de fechar.
   Depois, quando o relógio do inimigo anda, chega um sinal pela boca do povo, sem número ("um homem perguntou por você na taverna").
2. **O quadro de perto.** Todo lugar com gente tem no quadro pelo menos uma missão que alguém do nível do personagem alcança (quando ele está ali ou a 1 dia), e a missão de um mato aparece no quadro da vila mais perto dele. Quem paga é
   quem tem a bolsa (o senhor, a loja, um morador); sem prata, a paga é cama e comida por uns dias, matéria do estoque ou ensino.
3. **O mato de perto.** Os seis lugares sem mato nem masmorra ao lado ganham um arrabalde a 1 bloco, com caça miúda (`efeitos_entrada`; no mundo novo, igual). O caçador que nasce em Ponte da Cruz caça no primeiro dia.
4. **A feira da semana.** Uma vez por semana, quem mora no lugar gasta na loja dali até o caixa dela chegar a 30% do que devia ter (a prata sai de bolsa de gente com nome ou do povo que o motor já conta; nenhuma nasce). Nenhuma loja
   de vila fica em 0 por mais de uma semana. As contas da economia (`provas_mercado.py`: o balcão, a loja a 40%, a mina) continuam passando.
5. **A casa de quem o criou.** Cama e prato são de graça na casa do pai, da mãe, do mestre ou da mestra do berço que mora ali, se a opinião não é negativa; o prato sai do estoque do lugar.
6. **O serviço que não paga** (`oficio.py jornal`) recusa ANTES de gastar o bloco se não há quem pague, ou paga em cama e comida, dito na tela.
7. **A porta bate para todos.** A encomenda com história serve a quem faz peça; os outros também são procurados. Um pedido a cada 6 a 12 dias, nunca dois abertos (conta junto com `encomendas`), feito por gente com nome e por motivo que já
   existe no mundo (mágoa, doença, bicho, ladrão, medo, dívida, luto), conforme a classe, a build e o berço: o de luta guarda uma noite ou acompanha alguém; o mago tira um mau-olhado, aquieta a casa, acha o perdido, lê a marca; o de
   cura cuida; o ladino traz algo de volta ou descobre quem foi; o caçador mata a fera que come o gado. De 8 a 12 moldes. Cada um: quem pede e por quê · o que fazer, com o comando exato (um teste com a chance dita, uma luta de verdade, ou
   uma ida) · o prazo · a paga (da bolsa de quem pede, até 60%; sem prata, favor, ensino, matéria) · o que muda no mundo se ele faz, se falha e se não vai, com nome de gente (memória, notícia, alguém que sara ou morre).
8. Nome de bem com espaço e sem crase: `mercado.py comprar poção de cura Comum` funciona como `cura:0`.
A prova mede: 33 nascimentos (`tmp_junta/nasce33.py` mostra como) com, no primeiro dia, um pedido do fio, uma missão alcançável a até 2 blocos, um mato ou masmorra a até 2 blocos e uma loja com prata; 120 dias de mundo com a prata igual.

## 3. NOME: o nome na lâmina (`nome_lamina.py`, `tabelas_nome.py`, `provas_nome.py`)
1. **O Nome na Lâmina**, como em `pesquisa-satisfy.md`, proposta 1: a compra (no máximo 2 por semana no mundo), o afilhado (`gente.py` dar a peça a alguém que está junto: comando novo), o uso, o feito com notícia, a carta, a mão ruim.
   Vale para as peças de QUALQUER personagem do jogador, vivo ou morto: as do ferreiro morto, que ainda estão nas lojas, começam a ganhar dono, e quem nascer as encontra na estrada. As peças de quem está vivo e as do morto aparecem no
   mesmo bloco da mesa, "SUAS PEÇAS NO MUNDO", junto com as que saíram por encomenda (`encomendas.mesa` tem a linha "Obra sua em mão alheia": unir as duas numa só).
2. **Boatos de glória e o título que vale** (proposta 8).
3. **O orgulho da obra** (proposta 7), com o teto de 20 na vida.
A prova: 26 semanas numa cópia, com as faixas que a proposta pede; a prata do mundo igual; a morte dos aventureiros na faixa de hoje; nenhum título acima de +5.

## 4. DUELO: o duelo, o inimigo que volta e a missão da classe (`duelo.py`, `desafeto.py`, `caminho.py`, os números em `tabelas_duelo.py`; `provas_duelo.py`)
1. **O duelo a primeiro sangue** (`pesquisa-satisfy.md`, proposta 3): `ato.py duelo NOME [aposta=PRATA|ITEM|tecnica]`; o desafio chega pela caixa; ninguém morre, salvo quem não segura a mão (1 em 10, e a fama dele avisa antes).
2. **O inimigo que volta** (`pesquisa-outros-rpgs.md`, proposta 6). Vale também para o bicho com nome da masmorra? Não: só gente e goblin.
3. **A missão da classe em três elos** (`pesquisa-satisfy.md`, proposta 6). Os três elos usam gente do mundo que já existe (o mestre do caminho, o rival da mesma classe, a escolha que custa) e SÃO os feitos que os degraus já pedem
   (Broto, Firmada, Plena): não criam um segundo caminho. Vale para toda classe, também as 37 variantes e as altas; onde não há rival da mesma classe, o rival é do mesmo caminho.
   Quem tem duas classes tem uma missão por vez. O segundo elo usa o duelo (classe de luta) ou a obra contra a obra, a cura contra a cura, o rito contra o rito (as outras), com a chance dita antes.
A prova: 600 duelos sem morte; o desafio de 2 em 2 a 4 em 4 semanas; de 2 a 5 desafetos por ano, nunca mais de 3 vivos; a Firmada da Comum entre os Dias 90 e 200 no ano do robô; `provas_classes.py` igual.

## 5. SOMBRA: a masmorra e o ladino (ganchos em `masmorra.py`, `manha.py`; módulo `sombra.py`, `tabelas_sombra.py`, `provas_sombra.py`)
1. **"O grupo espera na boca da escada" espera** (espião, 4): na `passagem`, todos os que não são o jogador começam segurando o lugar, e assim ficam até ordem dele; `grupo: segurar` não mexe no jogador.
2. **A recusa não conta o segredo** (16). `inicio=colado` com `passagem` avisa que a passagem manda (22).
3. **Escondido, dá para fazer mais que atacar** (17): abrir, procurar e contornar com −4, a chance dita antes; falhar acorda a sala.
4. **A mão na bolsa** (14): o furto do jogador ligado, com freio. A bolsa é de alguém com nome, e a prata sai dela. Cada sucesso soma 3 ao alerta daquela vila por 7 dias (o alerta sobe a dificuldade); no flagra, a guarda, 3 dias de cepo
   ou a multa, e a opinião da vila cai. A meta de prata por dia do ladino fica na faixa dos outros ofícios (`provas_manha.py`, 18.13): a prova que hoje exige o furto desligado se reescreve com essa meta.
5. **A saída do ladino pobre:** com 0 de prata há sempre um caminho honesto e um torto (o recado, o olheiro, o achado): um ato de 1 bloco para cada, com paga miúda de bolsa que existe.
6. O que mais o relatório do caçador de código disser destes dois arquivos.

## 6. VEIO: o veio da única (`veio.py`, `tabelas_veio.py`, `provas_veio.py`; ganchos em `unica.py`, `cria.py`, `classe.py`)
A sua única não é igual à do outro (`pesquisa-satisfy.md`, proposta 5): FUNDO, LARGO ou LEVE, escolhido no nascimento. Entra como pergunta NOVA da criação, a sexta ("6. Em que veio nasce a sua única?"), curta, igual para todos, e a
resposta que falta vale "como todo mundo" (o veio COMUM, a regra de hoje): quem não responde não perde nada. Troca-se uma vez, ao chegar a Firmada. As passivas não têm veio; onde um veio não muda nada, ele não se oferece (a tela diz).
O teto da MESA da criação (BN13) sobe de 12.000 para 13.000 bytes, por decisão do Mestre, para caber esta (a escolha da magia pequena não entra na criação: é A ÚLTIMA LIÇÃO, logo depois do nome, seção 11).
A prova: os três veios em TODAS as únicas de luta que têm número (N pequeno por única, N cheio nas que saírem da faixa), cada um na faixa da raridade; o texto da ordem, do preço e da ficha diz o número do veio.

## 7. LEITURA: a luta que se entende (`leitura.py`, `tabelas_leitura.py`, `provas_leitura.py`; ganchos em `agora.py` e `luta.py`)
O número que manda: hoje, em 56% das paradas da luta só existe UMA escolha que pese diferente, e só 9% têm três (`habilidades.md`, 0 e 3). O jogador disse: "só há o ataque básico". A meta: nenhuma parada com menos de três
ordens, e pelo menos dois terços delas com três que pesem diferente.
1. **O QUE ELES VÃO FAZER** (`pesquisa-outros-rpgs.md`, proposta 2; o protótipo em `equipe/tmp_pesquisa/`): uma linha a cada parada, antes das ordens. Nenhuma luta muda por causa dela (o mesmo dado, na mesma ordem).
2. **SEMPRE PODE** (`habilidades.md`, 3.1): o que já existe e a tela não mostra. Com menos de 40% do PV, as saídas vêm primeiro: recuar, fugir, a poção, render-se (não contra bicho), o aliado que cobre.
3. **A CONTA NA ORDEM** (3.2): "tira uns 30, leva uns 20", pela conta do próprio motor ensaiado numa cópia que esquece o que o inimigo ainda não mostrou; arredondada de 5 em 5; o que não é dano vai escrito ao lado. O tempo por parada
   abaixo de 1 segundo.
4. **A ABERTA** (3.4): a luta também para na hora boa, no máximo uma vez por rodada.
5. **Fugir de verdade** (`espiao.md`, defeito 3 e proposta 6): a ordem `fugir`, com a chance dita antes (a conta de `caca.fuga_contra`: +4 colado, +3 por inimigo colado a mais, −6 largando a carga ou a arma: `fugir largando a carga`). Falhar custa um
   golpe livre; fugir perde o campo e o despojo. O morto que guarda uma sala não passa de 4 casas da porta. Quem comanda um grupo foge com quem o segue.
6. **A tela do celular:** no máximo dez linhas de ordem; as três que mais rendem primeiro; o resto numa linha só ("também: ..."). "Você já agiu nesta rodada: a ordem vale na próxima", quando for o caso. A Arte diz que aceita `sempre`.
   Uma parada de luta inteira cabe em 2.500 bytes.
As ordens novas das outras frentes (os gestos, o feitiço cheio, o improviso) aparecem sozinhas se estiverem em `agora.opcoes`: a leitura não pode depender de uma lista fixa de nomes.

## 8. NOVAS: as técnicas novas, o gesto, a guarda e a hora certa (`habilidades.md`, partes 3.3, 5 e 7; o código em `equipe/habilidades_novas.py`)
1. **As 19 habilidades** (parte 5), com os nove encaixes; as Artes pequenas de hoje sobem pela mesma conta, com as exceções que o relatório manda. A medida se refaz com 1.500 lutas por casa nas que saírem do erro, e vai ao `ARTE_MEDIDO`.
2. **O GESTO DA ARMA, A GUARDA FECHADA e A HORA CERTA** (3.3), só em quem o jogador comanda.
3. **O nascimento sem habilidade vazia** (parte 7): o lance do berço (`lance=` nas builds), as três ordens próprias na primeira parada, e a frase da ordem ao lado do nome na oferta da criação (a MESA da criação cabe em 13.000 bytes).
4. Quem ensina: os mestres de ofício e de tradição com mão 5 ou mais têm a do seu ramo. No save que já existe, isso entra por `efeitos_entrada` (sem dado novo, pela semente).
5. As provas HB14 a HB16, BN1 a BN4 e a nova HB19 (três escolhas). Mestre que mede: se a vitória da masmorra ou da caça subir mais de 3 pontos, a Hora Certa cai para +2 e ×1,25.

## 9. CATÁLOGO: nenhuma habilidade muda (`habilidades.md`, partes 1.6, 1.7, 2, 4.3 e 6)
1. **As 14 que o motor não lê passam a fazer o que dizem** (parte 2, a tabela inteira), com a prova HB17: cada chave do catálogo tem quem a leia, e a cena mínima com e sem ela dá número diferente.
2. **O GRAU QUE SE VÊ** (4.3) e os 83 degraus mudos (HB18).
3. **A árvore:** o nó que não serve com a arma de hoje diz isso antes da compra; `haste_tranco` serve; `alq_paciencia` vira a Medida Certa; o nó que dá habilidade que a pessoa já tem sobe um grau dela (e, se ela está no teto do nó, recusa com a razão).
4. **As únicas que não se sentem** (parte 6): as oito da tabela, medidas de novo (`dados/medida_unicas.json`), e as que não crescem da Recebida à Plena; a Fala no Adro cai para 28 dias; a mesa conta o que falta ("pronta em Ponte da Cruz; em Várzea, daqui
   a 12 dias").

## 10. EVOLUI: a técnica que é só dele (`evolui.py`, `tabelas_evolui.py`, `provas_evolui.py`; `habilidades.md`, parte 4)
1. **O PENDOR** (4.1): no Adepto, a técnica pergunta que jeito ela ganha, a ou b, para a vida toda (uma volta atrás, com mestre). Só nas que se mandam fazer. A pergunta abre sozinha no caderno do turno e a resposta se aplica com um comando.
2. **A TRANÇA** (4.2): duas técnicas viram uma, e o jogador põe o nome. Só a forma "a" (sai todo turno e abre uma vaga). Os pares proibidos, o teto e a cópia como o relatório manda. A prova HB21.
3. A gente do mundo com nome ganha pendor pela semente, sem pergunta (nenhuma luta de banco muda: só em quem tem a técnica no Adepto num mundo com o marco).

## 11. MAGIA: a segunda leva de feitiços (`tabelas_feiticos.py`, `magia_cena.py`, `tempero.py`, `leva_magia.py`, já montados no ramo; `provas_feiticos.py`; ganchos em `magia.py`, `magia_mundo.py`, `agora.py`, `cria.py`)
O pacote do agente da magia já está no motor: mais de quarenta feitiços novos (na luta e na cena), a COMBINAÇÃO (molhado com raio, breu com fogo, gelo que prende), O FEITIÇO DO SEU JEITO (um ganho, uma perda e o nome que o jogador der),
A ÚLTIMA LIÇÃO (todo personagem escolhe, logo depois de nascer, um truque da casa; quem é de uma tradição escolhe também um feitiço de grau 1), a magia que se vê na rua, os escritos no tesouro e a leva no save que já existe. Falta:
1. **A entrada como as outras frentes:** `leva_magia.efeitos_entrada(E)` no `etapa310.FRENTES`, com o marco `entrada/magia`; o mundo novo do zero também a tem; a prata e a matéria não mudam.
2. **A prova** `provas_feiticos.py`: cada feitiço novo faz o que a frase diz (na luta, pela ordem; na cena, pelo comando); a faixa de cada um; a combinação; o feitiço próprio não sai melhor que o de sempre em toda cena; a última lição abre as perguntas, e a
   resposta do jogador (a letra) se aplica com um comando; nenhum feitiço novo sem quem o ensine. As provas velhas que contavam o catálogo antigo se acertam com a razão escrita.
3. **O mago que briga:** o mago que o jogador comanda não anda sozinho para o inimigo (espião, 2); a Mana e os feitiços de quem não é mago aparecem na ficha, com quem ensina (espião, 21); o nome do feitiço vale com espaço, com hífen e sem acento
   (espião, 20), e o da poção também; o pedido de ensino ganho no dado vale (espião, 13: quem criou o personagem não cobra dele o primeiro feitiço); a ordem de grau 5 com `preco=` funciona (hoje é sempre recusada). Todo mago nasce com dois
   feitiços que ferem ou mais.
4. **CURTO OU CHEIO** (`pesquisa-outros-rpgs.md`, proposta 4): `lancar seta cheia em NOME`, a tabela inteira, só na mão de quem o jogador comanda; a linha do cheio aparece quando a cena o pede.

## 12. CÉU: o céu do dia e a magia de improviso (`ceu.py`, `tabelas_ceu.py`, `improviso.py`, `tabelas_improviso.py`, `provas_ceu.py`; ganchos em `ato.py`, `magia.py`, `turno.py`)
1. **O CÉU DO DIA** (`pesquisa-outros-rpgs.md`, proposta 3): limpo, chuva, vento, neblina, lama e calor, da semente, do dia, do bloco e da estação, por região; no alto da MESA, com o que ele muda para o jogador (e só para quem ele muda) e com a promessa
   do próximo bloco ("abre à tarde"), porque esperar é escolha. Vale a céu aberto, num lugar só (`ato.luta_nova`), dos dois lados. Os efeitos usam a COMBINAÇÃO da seção 11 (nada de segunda tabela para a mesma coisa). O freio é da medida: nenhum
   céu tira mais de 15 pontos de quem nasce, a neblina só de manhã. As lutas dos bancos (sem mundo) saem iguais.
2. **A MAGIA DE IMPROVISO** (proposta 1, inteira): `magia_mundo.py improviso COISA TAMANHO PARA "o que ele faz"`, com a chance dita antes; o guerreiro que sabe um truque faz o miúdo; um por bloco, três por dia; o retrochoque; e o que o script recusa (prata,
   matéria, peça, comida, cura, preço, obra, estudo). O ganho vale um teste e some.
3. **A magia no turno:** a MESA diz ao Mestre as coisas que ele mexe e o que resta hoje; o GUIA manda uma opção "(magia)" entre as da pergunta quando couber.

## 13. ACERTOS: os defeitos soltos (o que o espião e o caçador de código acharam e não é de outra frente)
1. **A árvore entra na luta** (espião, 1): os 89 nós que hoje não fazem nada passam a fazer o que dizem, e a Mana do nó entra no máximo de verdade. Prova: comprar CADA nó por evento e ler a ficha.
2. **A ordem que some calada**: a Arte escrita junto com um ataque (espião, 5); o `remate` por cima da única pendente; a Arte ou o `atar` pendentes quando vem depois um `fazer` de única. Guarda-se a segunda para a rodada seguinte ou recusa-se com
   a razão; nunca se perde calada.
3. As ordens aceitam `no`, `na`, `num`, `numa`, e o nome com ou sem hífen, com ou sem artigo.
4. **Cresce pelo que faz** (espião, 12): quem venceu lançando feitiço pode pôr o ponto do nível na Afinidade (ou no atributo da tradição dele).
5. `caca.py larga` diz o que a luta já fez e fecha a que acabou, como o `ato.py luta larga`.
6. A ficha da Volta ao Fogo diz o que ela é (a peça sem a conta guardada). `mercado.ver` conta uma vez só a única que mexe no preço.
7. **O caçador de código** foi cortado no meio pela máquina, antes do relatório: as ferramentas e os achados dele estão em `equipe/codigo/` (`cacador.py`, `arreio.py`, `gram.py`, `arena.py`, `varre.py`, `promessa.py`, `guia.py`, os `*.jsonl`, e três
   consertos prontos em `conserto/`: a ordem entre crases não se contrai, em `tabelas_bichos.contrai`; a bolsa do Quanto te Pagam que divide nome com outra única, em `unica_gente`; e a única que não é de luta no caminho do robô, em `unica_luta`).
   Esta frente termina a caça na árvore dela: cada comando dos livros e cada ordem que a mesa oferece, dada de verdade, em vidas de perfis diferentes; todo Traceback, toda ordem oferecida e recusada, todo None na tela é defeito, e se conserta.
8. A palavra guardada do mago dura 1 bloco e o mato fica a 2 (espião, 19): dura até o fim do dia.

## 14. O que ficou de fora, e por quê
O anel com um feitiço (tipo novo de item; a pedra já dá o gosto) · mirar numa parte (os gestos cobrem) · os dois juntos e a junção (pedem um grupo que ele ainda não tem) · o desenho com o seu nome (a receita própria já é isso) · o sotaque
do feitiço (o jeito da técnica o substitui) · o plano de luta (a leitura do inimigo e as ordens de agora já encurtam a escolha) · a peça viva com querer e voz (a peça que cresce entrou; o querer fica para depois).
