# Área 8, parte 2: as habilidades de fora da luta (forjar, coletar, viajar, falar)

Código: `ativas_mundo.py`, `tabelas_ativas_mundo.py` (chamados por `ativas.py`). Prova: `python3 provas_ativas_mundo.py` e a cadeia (`provas_ativas_cadeia.py`).
Todo gesto: `ativas.py usa NOME [palavras]` mostra a conta; com `vai` no fim, paga e rola uma vez.

## Forjar
- **Quebrar para Ler** `ITEM mão|coisa NOME`: peça sua, inteira, Incomum+, de outro ferreiro, sem núcleo; na bancada; uma vez a cada 7 dias. A peça some sempre. Passando: a mão de quem a fez, ou a resposta para um efeito ou essência dela. Falha: volta metade da matéria e a página não vem. Falha feia: nada volta.
- **Forjar Contra** `NOME`: gasta a página e um efeito da obra. Se a obra se perde, ou nasce sem efeito, a página volta (a deixa `vivo` da crua também, se ainda está no prazo). Na luta, a peça vestida cala aquilo nas primeiras vezes (o número cresce com o grau): o efeito que vai no golpe não age naquele golpe, o que puxa outro golpe não o puxa, e a arma do outro volta a ser a mesma depois.
- **Ouvir o Ferro** `processo|técnica`: com os blocos feitos (falta o último), rola já o dado daquela parte; o ouvido não se troca; a outra parte fica com -2 (no grau alto ouvem-se as duas, sem pena). Metal que não fala: a conta recusa, e nada se gasta.
- **Mudar de Ideia** `corta PEÇA` ou `cresce`: só depois de ouvir. Cortar: peça da mesma família que pede menos matéria; a sobra vira bônus na Matéria. Crescer: com um dado ouvido de 15 ou mais, obra até a Comum+1, mão Treinada: gasta 1 de matéria uma categoria acima e +3 blocos; o teto sobe um; não chegando ao degrau, nasce duas abaixo dele.
- **Deixar Cru**: a peça nasce com um efeito por dar; até a têmpera bate e protege 10% menos (no escudo, o bônus é que perde 10%). O que ela bebe, ou o fim do prazo, sorteia só ESSE efeito: os outros que a peça tenha por escolher seguem por escolher. Passado o prazo, o efeito vem por sorteio comum.
- **Fogo na Panela** `colhe`, `acende OBRA`, `tempera ITEM`: colhe-se numa forja; come 1 de carvão por dia. Acende uma obra fora de casa, tempera uma crua sua, ou (na luta) `chamar panela em NOME`.
- **Têmpera na luta** `chamar têmpera em NOME`: 2 ações, fica aberto; o alvo precisa ter algo forte (fogo, gelo, sangue, peçonha, essência, chefe) ou um feitiço ter caído em quem traz a peça. Fogo que pegou nele ainda serve enquanto ele está quente (2 rodadas), mesmo já apagado: a panela numa ação e a têmpera na outra. Quando o fogo pega, a luta para e pergunta. A panela não pega com chuva nem em quem está encharcado. O efeito sai depois da luta, puxado por aquela essência.

## Coletar (no ermo, numa saída)
Bater e Escutar (acha veios escondidos; prefere o que se possa tirar hoje, e, se só há o de outra estação, diz que não é a hora dele) · Arrancar de Uma Vez (duas num teste; falhando, as duas se perdem) · Tapar a Boca (só veio de nome; responde oco aos outros) · Ler a Água (aponta um ermo; com gente ou coletor mexendo lá, a água vem turva: +6 no número, dito na conta) · Seguir Quem Cava · A Ceva (o bicho vem sem rastreio; comida uma vez, acaba, e outra se põe) · Tirar sem Matar (parte que cresce de novo, uma por cabeça a cada 28 dias) · A Paga do Mato (uma peça sua por um veio refeito).

**A tampa.** De 7 em 7 dias cada tampa pode ser achada (1 em 10; 1 em 5 com coletor de mão 4 por perto): quem acha abre e tira 1. Se era do jogador, ele fica sabendo, e a notícia corre. Fica sabendo também quando a tampa ou a ceva dele chega ao fim. O que tem dono ninguém toma, e o veio que esteve tapado pelo mundo descansa o dobro desse tempo antes de ser tapado de novo.
**Abrir** (`ativas.py abre`, e `abre vai`): no ermo, 1 bloco, sem pedir habilidade. Serve à própria tampa e à alheia que ele notou (vê o musgo: sempre, se já conhece o veio ou já sofreu uma tampa; senão, 1 em 3 por ida). Quem tapou pode saber (1 em 3) e guarda como coisa tomada.
**O que é oculto** (Ler a Água, Seguir Quem Cava, Dizer Aonde Não Vai): a mesa vê só que houve uma rolagem oculta. A falha fala como o acerto: outro ermo, outro veio, uma conta maior; ou o silêncio.
**A Paga do Mato:** o que se refaz é de categoria até a da peça e vale até metade dela (mínimo 1 unidade); a planta arrancada até o fim volta uma só, e o ermo passa a dar uma. A conta diz antes se há o que refazer ali ou se virá matéria. A matéria sai do próprio ermo, é da categoria da peça ou menor, vale até metade dela (mínimo 1 unidade) e espera na raiz até a ida seguinte dele. Se no dia nada há a refazer nem a dar, o mato responde 7 dias depois. Onde nada há, a peça é recusada.

## Viajar
Dizer Aonde Não Vai (antes de sair) · Esperar na Curva (com boato, isca ou ceva) · Dois Fogos (uma noite; o descanso não tira cansaço) · Trocar o Rastro (não vale na estrada dos seus marcos; com `proximo`, quem paga é alguém que mora numa das pontas dela: metade da bolsa, em 3 dias) · Pagar com Notícia (um veio verdadeiro abate o pedágio; o veio é cavado em 7 dias) · Cravar os Marcos (1 de metal:0 por bloco de estrada; fuga mais fácil ali, até alguém os arrancar: na estrada com bando, 1 em 20 a cada 7 dias, e o dono fica sabendo). Quem viaja só faz estes gestos parado: `viagem.py ir DESTINO devagar` para a cada trecho, e `viagem.py acampa N` acampa.

## Falar
Deixar o Silêncio Trabalhar · Uma Verdade por Outra · Pôr a Obra na Mesa · Chamar Testemunha · Pedir para Ouvir Não · Levantar e Ir Embora. O que elas somam (ou tiram) num pedido não passa de 6.
- **Pedir para Ouvir Não**: o sim deixa um favor devido, na caixa, com o dia (hoje + 30). Paga-se a qualquer hora até lá: em prata (o preço justo do pedido) ou com um dia de braço, com a pessoa à frente (pedido grande: cansaço +6, sono +3, fome +3; absurdo: +8, +4, +4; corpo que não aguenta não paga assim). Não pagar ou calar: ela lembra mal (-2; absurdo -3). Enquanto a dívida está aberta não se pede de novo a ela. Morto um dos dois, acaba.
- **Levantar e Ir Embora** vale depois de um não ou de um preço alto, em qualquer pedido de hoje. A pergunta do preço se fecha. Em 1 a 3 dias a pessoa vem atrás e aceita por metade do preço (o motor diz que veio; a conta da metade é do Mestre, que foi quem disse o preço), ou não vem. Não vindo, a porta fica fechada 30 dias: `fala.py` recusa novos pedidos a ela e diz até quando.
- **Chamar Testemunha** pede um sim de hoje. Enquanto a testemunha viver ali, o outro não falta (quem faz valer é o Mestre). Se o personagem empenhou a palavra (`penhor=`) e deixa vencer o prazo, a falta pesa em dobro. Morta a testemunha, o combinado perde quem o segurava. Quem estava por perto fica sabendo do combinado.

## O que se guarda e se cobra
Deixas: escuta, rumo, boato, isca, vivo, silêncio, não (na cabeça, com prazo); ceva, tapado, conhecido, testemunha (no chão, qualquer um topa).
**Boca tapada ou fechada:** vale contra o veio de nome e a coleta comum; a ordem é recusada ("ali soa oco") antes de gastar o bloco, o coletor da oficina não sai para ela, e o mundo (poda, disputa, encomenda) passa ao largo. O dono da tampa colhe o que tapou. Só se tapa veio de nome; a boca fechada ao arrancar vale para todos. O rival só tapa veio de nome.
Quem arrancou há menos de 91 dias (contados da virada seguinte) não aprende de gente do mato.
O mundo também tapa veios e põe cevas, e peça sua à venda pode ser comprada e quebrada.

## Avisos e guardas
- A conta diz também que deixa da cabeça o gesto gasta. Em Levantar e Ir Embora, avisa quando há ali outro do mesmo ofício (a chance cai pela metade).
- A conta (o comando sem `vai`) diz o que se gasta da carga, passe ou não, o que a falha feia cobra e, com três coisas já na cabeça, que uma nova empurra a mais antiga.
