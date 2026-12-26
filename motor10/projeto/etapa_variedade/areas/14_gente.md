# 14 · GENTE E RELAÇÕES: a alma, os laços que duram e a notícia que muda de boca
**Aviso ao jogador: aqui estão os moldes (o que alguém PODE esconder, o jeito certo de curar cada mágoa, como cada boca mente). Quem quer descobrir na mesa para na seção 1.** Quem tem o quê fica em `14_SO_O_MESTRE.md`.
Arquivos: `tabelas_alma.py`, `alma.py`, `provas_alma.py`; linhas marcadas `# (variedade)` em `gente.py` e `noticias.py`. O programador trabalha com este arquivo, o contrato e o mapa 08; do SÓ O MESTRE copia, sem comentar, o código do §1 para o bloco `ALMA` de `tabelas_segredo.py`, e `alma.py` lê de lá (nunca em `tabelas_alma.py`). Em duas entregas, com prova entre elas: (a) seções 2, 3, 5 e 6; (b) seção 4 (até lá, a paga `favor` só se grava).
## 1. O que muda na mão do jogador
1. Falar vira escolha: **prometer** o que a pessoa quer, **apertar** onde ela teme, **usar** o que ela esconde, ou **parar** diante do que ela nunca faz. Cada uma cobra depois.
2. **Mágoa vira farpa.** Presente de prata não apaga mais ofensa grave: cada farpa tem UM jeito certo de sair, que se descobre, e o jeito errado a enterra.
3. **Amizade abre porta.** Cada amigo faz uma coisa grande que só o ofício dele faz, e depois pede o troco. Quem deve a vida e não consegue pagar acaba evitando você.
4. **Ninguém trai do nada.** Há motivo, três sinais e saída. O inimigo também tem porta de volta, e quem ele feriu lhe cobra por isso.
5. **A notícia tem boca.** O taverneiro aumenta, o guarda culpa gente de fora, a criança dá o detalhe certo. Duas bocas dão a verdade, e você pode soltar a sua versão.

**As cinco perguntas.** *O que faz de diferente?* Antes de gastar prata ou partir, ele pergunta quem lhe deve, quem está magoado, quem contou isto e por quê. *Quando é ruim?* Promessa vence, segredo usado duas vezes acende um pavio, amigo cobra, aliado novo custa amigo velho. *Quem mais quer?* A gente anda sozinha atrás do desejo e colide; o inimigo, o rival e as casas usam as mesmas dívidas, segredos e boatos, também contra ele. *Combina ou briga com quê?* O medo entra na luta (11), o ofício é o favor, a peça é a farpa (16), a fama faz rival. *Que história conta?* A de quem perdoou e a de quem não; e, em toda cidade, três pessoas presas umas nas outras.

| A coisa | O defeito | A resposta (o que anula) | Quem mais quer |
|---|---|---|---|
| desejo | prometido e não feito, vira farpa | outro o cumpre antes; ou ele desiste e o desejo vira outro | o rival, que também promete |
| medo | apertar ensina a pessoa a apertar você | um amigo de pé ao lado; medo vencido vira força | o inimigo, na luta |
| limite | é parede também para você | não há: só a exceção escrita | a guarda, que o usa de testemunha |
| segredo | gasta: na 2ª vez, estoura | contar ele mesmo; quem já sabe | quem mais sabe; o mandante de traição |
| dívida comprada | três papéis fazem de você o credor da praça | pagar, ou quem odeia credor não serve você | o mais rico do lugar |
| farpa | três erros a fecham | o jeito certo; no fim, só a trégua | o rival, que recebe o magoado |
| favor | sempre há um troco | negar o troco (e pagar em farpa) | os outros amigos dele, que pedem o mesmo |
| irmão de escolha | as brigas dele passam a ser suas | prender, derrubar ou afastar o irmão antes | quem o tinha por irmão antes |
| mestre | cobra sem aceitar prata | ultrapassá-lo e dizer o nome dele | o outro aluno |
| rival | cresce com o que você treina | respeito, quatro vezes | o freguês, que joga um contra o outro |
| trégua | quem foi ferido por ele lembra | a morte de sangue não tem jura | as casas em guerra |
| traição | – | perceber dois sinais e abrir a saída | o mandante |
| versão solta | cai se houver quem viu | duas bocas diferentes | inimigo, casa, reino |

**A lei dos vinte.** `tabelas_lacos.CORTE_IDADE` passa de 16 a 20 (vale também para a corte e o pedido de hoje; o casal já casado no save fica). Nada de amor (linha, prova, ciúme, corte) toca quem tem menos de 20 anos, dos dois lados, nem parente. Casal do save com alguém abaixo de 20, ou com 18 anos ou mais de diferença, é casamento de papel e teto (3.2, passo 7). Pai ou mãe menos de 18 anos mais velho que o filho é pai de criação, e `filho_fora` não cai nele.
## 2. AS LISTAS DA ALMA (um registro por linha, campos por ` | `; colar em `tabelas_alma.py` entre aspas triplas e ler com `[[c.strip() for c in l.split(' | ')] for l in T.strip().splitlines()]`)
**Quem pode** (o portão): A aventureiro · G guarda, capitão · O ferreiro, coureiro, alquimista, encantador, aprendiz · M mercador, taverneiro, barqueiro · T lavrador, caçador, mineiro, lenhador, pescador · F curandeiro, sacerdote, benzedeira, bruxa, druida, mago · N senhor, nobre, mestre de guilda · S ladino, bardo, escriba, ancião · C criança (papel `criança` ou menos de 14: só tira linha com C) · `*` todo adulto · `*C` todos.
**Condições**, depois do `;`, e valem todas: `conj` cônjuge vivo · `so` sem cônjuge · `filho` · `longe` parente vivo noutro lugar · `parente` · `casa` · `semcasa` · `apr` aprendiz de alguém · `morto` há morto com nome da casa ou do lugar dele · `fama` fama 5+ ou alcunha · `14 20 35` idade mínima · `pobre` menos de 25 de prata · `rico` 80 ou mais.
**Alvo e `com`** (sempre vivo e com nome, salvo `morto`; nunca o personagem, a não ser nas `FIXAS`): `rico` a maior bolsa do lugar, de outra casa · `perto` alguém do lugar, de outra casa, o menos usado · `parente` · `longe` · `conj` · `mestre` · `cargo` quem manda no lugar · `rixa` a pior opinião; sem ela, o do mesmo papel · `saber` mago, escriba, encantador ou ancião · `morto` · `bicho` espécie do ermo vizinho · `frente` a mais perto · `-`.
### 2.1 DESEJOS (36): chave | quem | alvo | quer... | cumpre | paga | se perde, vira | choca com
```
terra | T M O;casa | rico | comprar de volta o chão que a família perdeu e que hoje é de {alvo} | prata:120 | favor | cair | terra cair
cair | * | rixa | ver {alvo} de joelhos uma vez, com gente olhando | some | sinal | quieto | perdao
obra | O | - | fazer uma peça que dure mais que o nome de quem a fez | grau:+1 | favor | ultimo | nome_casa
partir | *;so | - | ver o mar uma vez, e não avisar ninguém antes de ir | sai | favor | quieto | casa_cheia
volta | *;longe | longe | ver {alvo} sentar de novo à mesa de casa | junta | segredo | perdao | partir
mesa | T A C;pobre | - | passar um ano inteiro sem contar grão | prata:60 | cofre | partir | lucro
nome_casa | N O M;casa | - | pôr o nome da casa outra vez na boca do povo | fama:+10 | testemunha | cair | verdade cancao
capa | G A | - | vestir ou empunhar uma peça feita para o corpo dele, e não herdada de defunto | peca:1 | favor | partir | -
largar | G A;35 | - | pendurar a arma antes que alguém a tire da mão dele | prata:80 | mestre | cancao | muralha
ensinar | O F S A G;35 | - | achar quem passe dele, e estar vivo para ver | laco:aprendiz | mestre | ultimo | ultimo
passar | O;apr | mestre | fazer melhor que {alvo}, e que {alvo} diga isso em voz alta | grau:+1 | favor | oficina | ultimo ensinar
ultimo | O F;35 | - | que ninguém aprenda o que só ele sabe fazer | calado:91 | segredo | ensinar | passar ensinar livro
sepultura | *;morto | morto | dar cova direita a {alvo}, que ficou onde caiu | cena | favor | saber_morte | -
saber_morte | *;morto | morto | saber quem deixou {alvo} morrer | sabe:deixou,matou,posto,dose | testemunha | cair | quieto
amor_mudo | *;so;20 | perto;so;20 | que {alvo} repare nele antes de ir embora | cena | segredo | partir | casa_cheia
livre | *;conj;20 | conj | desfazer um casamento que foi decisão dos outros | cena | favor | partir | casa_cheia nome_casa
casa_cheia | *;20 | - | ouvir criança correndo dentro de casa | laco:filho | cofre | ensinar | partir livre
perdao | * | rixa | que {alvo} diga em voz alta que perdoa | cena | segredo | quieto | cair
de_pe | *;parente | parente | ver {alvo} andar sem bengala nem febre | bem:pocao | cofre | voz_deus | -
muralha | G N T | frente | que o lugar esteja de pé quando {alvo} acabar | barra | testemunha | partir | lucro largar
lucro | M S;rico | frente | que {alvo} dure até vender o que estocou | deixa | fiado | dever_nada | muralha mesa
cargo | N G A S | cargo | sentar na cadeira de {alvo} | some | porta | cair | cargo verdade
verdade | S F N | - | escrever a história do lugar como foi, e não como se conta | sabe:*2 | sinal | ensinar | nome_casa cargo
cancao | A S;20 | - | que cantem o nome dele numa taverna onde nunca pisou | fama:+15 | porta | verdade | quieto
nome_limpo | A F G S | rixa | que parem de chamá-lo do que o chamam, e saber de quem veio | sabe:denuncia,inveja | testemunha | partir | cair
voz_deus | F T | - | ouvir outra vez o que ouviu uma noite, sozinho, no mato | cena | favor | ensinar | -
livro | F O S | saber | pôr a mão no livro que {alvo} tranca | cena | mestre | cair | ultimo
fera | T A G | bicho | matar com a própria mão {alvo} que lhe tirou alguém | cena | favor | largar | fera
quieto | *;35 | - | que ninguém bata à porta depois do escuro | quieto:28 | cofre | partir | cancao saber_morte
dever_nada | * | - | não dever nada a ninguém, nem bom-dia | divida | testemunha | oficina | -
oficina | O M A | - | ter porta própria com o nome em cima | prata:150 | favor | ultimo | terra
coroa | N G S M T | - | que a próxima guerra passe longe, seja de quem for a coroa | cena | porta | partir | cargo
de_verdade | C | - | ter uma espada de verdade, e não de pau | peca:0 | sinal | bicho_meu | de_pe
aprender | C | perto | que {alvo} deixe mexer nas ferramentas | laco:aprendiz | favor | de_verdade | -
bicho_meu | C | - | um cachorro que durma dentro de casa | cena | sinal | aprender | -
esperar | C;parente | parente | que {alvo} volte antes da hora de dormir, uma vez que seja | junta | sinal | aprender | -
```
**CUMPRE** (`alma._cumpriu(E, pid)`, na virada da semana): `prata:N` a bolsa chega a N, e N sai para o alvo ou para o estoque do lugar · `peca:C` tem arma, armadura ou escudo de categoria ≥ C chegado depois do batismo · `junta` 7 dias no lugar do alvo · `sai` a 3 estradas ou mais de casa · `some` o alvo morreu, mudou ou perdeu o papel · `grau:+1` · `laco:T` · `fama:+N` desde o batismo · `barra`/`deixa` a frente acabou barrada / chegou ao passo 5 · `sabe:K` alguém lhe contou um segredo dessa chave (`*2`: dois quaisquer) · `calado:N`/`quieto:N` dias sem ninguém aprender dele / sem o personagem lhe pedir nada (**o único que se cumpre deixando em paz**) · `divida` sem dívida · `bem:pocao` · `cena` só `alma.py cumpre PID "como foi"`, do Mestre.
**A PAGA** (8; `mundo.oculto['paga/PID'] = {k, de, dia}`; só nasce se o ato foi do personagem; `alma.py recebe PID`, uma vez): `favor` o favor do ofício dele (4.3), sem troco e em qualquer degrau · `mestre` uma lição sem prata, nos blocos de sempre · `cofre` 91 dias guarda uma peça: ladrão não acha, credor não leva · `testemunha` fala por você: até 3 pessoas do lugar perdem a memória ruim que era só de ouvir dizer · `fiado` até 60 da bolsa dele por 28 dias (vira dívida sua) · `porta` o próximo pedido a quem ele apresentar ganha +6 · `sinal` uma pista sobre alguém dali · `segredo` conta o dele, sem você pedir; se você já o sabe, o que ele guarda de outro (`guarda`), e sem isso um `sinal`.
### 2.2 MEDOS (24): chave | quem | teme... | o gatilho | fora da luta | L = vale na luta | vence quando
```
fogo | * | a casa que pegou fogo com gente dentro | fogo aceso, peça ou feitiço de fogo | não entra em forja acesa: fala da porta | L | acende o fogo três vezes ao seu lado
escuro | *C | o que fica do lado de fora da vela | noite, masmorra | não sai depois do sol posto | L | passa uma noite de guarda acompanhado
agua | *C | água que não mostra o fundo | rio, barco, encharcado | dá a volta de dois dias para não atravessar | L | atravessa com alguém segurando
altura | T A G O | o chão lá embaixo | penhasco, muro, telhado | não sobe, e manda outro | - | desce alguém de lá
fechado | * | teto baixo e uma saída só | masmorra, cela, mina | não desce, nem por ouro | L | sai sozinho de um lugar fechado
sangue | O M N S | ver o próprio sangue | está ferido | desmaia no curandeiro; esconde o corte | L | costura a ferida de outro
bicho | *C | {bicho}, desde pequeno | essa espécie à vista | não pisa no ermo onde ela mora | L | vê uma morta, e toca
mortos | * | que eles voltem para cobrar | morto, espectro, cripta | não passa no cemitério; paga missa demais | L | ouve a palavra certa numa cova
magia | T G A M | que mexam nele por dentro | lançador do outro lado | recusa cura de feitiço e poção; prefere sarar devagar | L | é curado sem ter pedido
trovao | *C | o céu quando abre | raio, som, temporal | dia de chuva, some; a loja fecha | L | trabalha um temporal inteiro
multidao | O F T | muita gente virada para ele | 4 ou mais inimigos; praça | não fala na frente dos outros: peça a sós | L | fala por alguém em público
so | G A C | ser o último de pé | nenhum aliado de pé | não aceita posto sozinho; segue o grupo ruim | L | fica só, e aguenta até a ajuda
gostar | G A T | o quanto gostou, da vez que bateu | derrubou alguém | recusa arma; treina longe dos outros | L | poupa quem podia matar
farda | S A M T | bota de guarda na escada | guarda, capitão | mente ao ver farda, até sem culpa | L | um guarda mente por ele
inutil | *;35 | o dia em que não vão precisar dele | alguém mais novo faz melhor | aceita serviço demais e entrega tarde | - | ensina alguém
fome | * | o inverno em que comeram a semente | falta de comida no lugar | estoca, não empresta, compra antes de todos | - | reparte num mês ruim
grandes | T O M S | que alguém de cima aprenda o nome dele | senhor, nobre, papel com selo | não assina e não depõe | - | um grande lhe deve algo
sangue_meu | *;parente | que {parente} vire o que ele foi | {parente} com arma ou má companhia | esconde arma de {parente}; briga com quem lhe der uma | - | {parente} escolhe outra coisa
vazia | *;parente | chegar e a casa estar vazia | {parente} viaja ou demora | vigia, pergunta demais, chega cedo | - | {parente} vai e volta
riso | *C | que riam | pedido na frente de gente | na frente dos outros, tudo é ofensa | - | ri primeiro
sonho | *C | dormir: o sonho é sempre o mesmo | noite | anda pela rua de madrugada: **vê quem passa** | - | conta o sonho inteiro
febre | F M T C | a casa marcada de cal | peste, doente, miasma | fecha a porta, passa comida na pá | - | cuida de um doente até o fim
cobranca | A S M | que venham cobrar o que o pai fez | estranho que pergunta por sobrenome | dá nome trocado; senta de frente para a porta | - | o filho do outro lhe estende a mão
esquecer | F S O;35 | acordar sem saber o nome de {alguém} | data, nome, receita | anota tudo; conta a mesma história de dois jeitos | - | alguém guarda a memória por ele
```
**L:** com o gatilho na cena, coragem −4 (`luta.fixo`). Um líder ou amigo de pé a até 2 casas anula; vencido (o Mestre diz: `alma.py cumpre PID medo "como foi"`), o medo vira +2 no mesmo gatilho. Vale para o inimigo e para o companheiro: saber o medo do chefe do bando é motivo para escolher a peça (fogo, som, luz) antes de sair. Fora da luta, pedido que leva ao gatilho é tratado como limite, até o medo ser vencido.
### 2.3 LIMITES (20): chave | quem | nunca... | a exceção | com o que se pode contar
```
mentir_morto | *C | mente sobre um morto | para poupar uma criança | o que diz de um morto vale como prova
crianca | * | ergue a mão, nem deixa erguer, para criança | nenhuma | muda de lado na hora se o chefe dele fizer isso
pao | T M F | nega comida a quem pede | a quem queimou celeiro | cama e sopa por uma noite, sempre
hospede | * | entrega quem dormiu debaixo do telhado dele | se o hóspede o roubou | a guarda pergunta, e ele diz que não viu
dormindo | A G S | toca em quem dorme | nenhuma | dá para acampar perto dele, até inimigo
costas | A G N | bate pelas costas | quem bateu primeiro assim | na luta não flanqueia, e avisa antes
palavra | * | volta atrás no que prometeu | promessa arrancada com ameaça | a promessa dele vale como coisa paga
casa | *;casa | fala contra os seus fora de casa | quando os seus matam os seus | cala; mas o silêncio dele aponta a casa
joelho | A G N O | se ajoelha | diante de cova | não se compra com título, e não se humilha com medo
vinganca | O M | vende arma a quem vai cobrar sangue | se o sangue era de criança | se ele vendeu, não era para vingança: a pista vale
altar | F T S;20 | jura em falso num santuário | nenhuma | leve-o ao altar e pergunte: ou diz a verdade, ou não entra
viuva | M N O | cobra viúva nem órfão | nenhuma | dívida de viúva, na mão dele, morre ali
prenhe | T A F | mata bicho prenhe ou com cria | fome de verdade no lugar | mostra a toca, com a condição de esperar
sem_pedir | F O | põe magia em gente sem perguntar | quem está morrendo | se houve feitiço sem licença, não foi ele
de_pobre | S A | tira de quem vai sentir falta | nenhuma | se sumiu da casa pobre, foi outro
nomes | S M F G | diz o nome de quem lhe contou | se o nome já morreu | conte-lhe algo: não volta
para_tras | A G C | deixa um dos seus para trás | se o caído mandar ir | na luta não foge com aliado caído (coragem +4)
mal_feito | O | entrega obra que sabe ruim | fome dentro de casa | peça dele que quebrou, alguém mexeu
matar | * | mata gente | nenhuma: se matar, muda de alma (rola de novo o desejo e o medo) | inimigo dele se rende sem medo
nome_dele | O S N;20 | põe o nome em coisa que não fez | nenhuma | a assinatura dele basta como prova
```
**Limite não rola dado.** O Mestre vê o limite em `alma.py cena`; se o pedido o cruza, `alma.py cruza PID "o pedido"` dá a razão na fala dela, escreve a página e fecha o assunto, sem ofensa e sem gastar o "não" do dia. Quem vê o personagem cruzar o seu limite lembra −3, uma vez (`alma.py cruza PID "o ato" visto`); não é farpa: é outra ideia de quem você é, e o tempo a gasta. Se era amigo do peito, abre o motivo `nao_posso_mais` (4.9).
### 2.4 SEGREDOS (40: 39 aqui e 1 em `SEGREDO_RESERVADO`): chave | família | quem | com | o outro sabe? (S sabe, D desconfia, I ignora) | peso | esconde que... | a prova | se sai
```
filho_fora | sangue | *;filho;20 | perto;20 | S | 3 | {filho} é de {com}, e quem o criou não sabe | a mesma marca na orelha | rompe conj; laco com-filho; noticia
trocado | sangue | *;casa | saber | S | 3 | foi trocado no berço: não é da casa cujo nome usa, e {com} estava lá | o caderno da parteira | fama-5; cair casa; noticia
irmao | sangue | *;20 | perto | I | 2 | {com} é do mesmo pai, e só um dos dois sabe | uma carta com o mesmo sinete | laco:irmao; com+2
pai_vivo | sangue | A O G S | - | - | 2 | o pai que diz morto anda na estrada, do lado errado | a carta que chega por estação | guarda pergunta; fama-3
abrigo | sangue | *;conj | conj | S | 2 | o casamento é só papel e teto: um deu ao outro casa e nome para um credor não o levar | duas camas em duas casas | noticia; credor volta
caixa | prata | N F S M | perto | D | 2 | tira da caixa comum e repõe antes da conta, e {com} faz a conta | a página refeita com outra tinta | prata:40; fama-5; guarda
enterrado | prata | T S F;rico | - | - | 1 | tem um pote enterrado, e chora pobreza | terra fofa onde nada nasce | preco; ladrao
balanca | prata | M O | perto | I | 2 | a balança dele mente um décimo, e {com} é quem mais perde | um peso oco | prata:20; fama-5; com-4
jogo | prata | *;20 | rico | S | 2 | perdeu no dado o que era da família, para {com} | um papel com três cruzes | parentes -3; noticia
assina | prata | O S | perto | I | 3 | põe o nome de {com} em obra que é dele: vende melhor | o defeito igual em duas peças | com-5; fama-8; noticia
semente | prata | M N T | - | - | 3 | vendeu o que o lugar guardava para o ano ruim | o celeiro cheio de palha por baixo | noticia; lugar-2; fome sobe
de_noite | prata | M S G T | perto | S | 2 | passa carga sem taxa, e {com} abre a cancela | rodas embrulhadas em pano | guarda; com foge
deixou | morte | * | parente do morto | I | 3 | ouviu {morto} chamar e não abriu a porta | uma tranca trocada no dia seguinte | com-5; noticia
matou | morte | A G T S;20 | parente do morto | I | 3 | {morto} não morreu do que dizem: foi a mão dele | a coisa do morto que nunca vendeu | com-5; foge; guarda
pediu | morte | F G A | parente do morto | D | 2 | {morto} pediu, e ele fez, e foi piedade | o frasco vazio, guardado | com-4, ou com+4 se já gostava dele
heroi | morte | A G N;fama | perto | S | 2 | o feito que cantam dele foi de {com} | a cicatriz no corpo errado | fama troca de dono; noticia
posto | morte | G A | parente do morto | D | 3 | largou o posto naquela noite, e {morto} ficou | o turno riscado no livro da guarda | com-5; fama-5; perde papel
dose | morte | F O | parente do morto | I | 3 | a febre que levou {morto} foi a dose errada | a receita corrigida depois | com-5; fama-5; some 28
ama | coracao | *;so;20 | perto;conj;20 | I | 2 | gosta de quem tem casa e promessa: {com} | um lenço que não é seu | com+2 ou com-2 (metade cada); noticia
cartas | coracao | S F;20 | perto;20 | I | 1 | as cartas que {com} guarda não são de quem as assina | a mesma letra num recibo | com-3, ou +3 com afeto
inveja | coracao | * | perto | D | 2 | foi ele quem empurrou {com} para baixo, e é amigo dele desde então | a data que não bate | com-5; rompe amigo
nao_quer | coracao | O;apr | mestre | I | 1 | detesta o ofício, e {com} já o chama de herdeiro | as mãos sem calo onde devia haver | com-2; vira partir
descrente | coracao | F | - | - | 2 | deixou de crer há anos, e continua benzendo | reza decorada com um erro que não corrige | fama-3; metade do lugar +1
anota | coracao | M S G F | perto | I | 3 | escreve o que {com} faz e manda para longe | cinza de papel, toda lua | com-5; noticia; destino
outro_nome | nome | A F S;semcasa | perto | D | 2 | não se chama assim, e {com} já o viu com o outro nome | demora a virar quando chamam | alcunha some; medo cobranca acorda
do_bando | nome | A G S;20 | - | - | 2 | andou dois invernos com um bando, e não foi preso | sabe por onde não passar | guarda; fama-3; bando lembra
comprado | nome | N G | rico | S | 2 | o cargo foi comprado, com a prata de {com} | a escritura com data de feira | fama-5; cargo vira alvo
fugido | nome | A T O;semcasa | - | - | 3 | fugiu de um contrato, em terra de fora: ainda tem dono no papel | uma marca queimada no pulso | cobrador
nao_le | nome | N G M T | perto | D | 1 | não lê, e assina o que lhe dão; {com} já reparou | o papel de cabeça para baixo | fama-1; enganado
vista | nome | O G T;35 | perto | D | 2 | está perdendo a vista, e {com} acha que é cansaço | erra a brasa por um dedo | perde encomendas 91; rompe apr (metade das vezes)
dom | nome | T G M O | - | - | 2 | na Noite da Maré acordou sabendo mais do que contou | a água do balde treme quando ele cochila | disputa; fama-1
penhor | lei | T O M;casa | rico | S | 3 | assinou sem entender, e a casa já é de {com} no papel | o papel, na mão do outro | casa muda; noticia
calou | lei | * | perto | S | 3 | viu {com} fazer o que não devia e disse que não viu | a hora que ele errou no depoimento | com foge; guarda
denuncia | lei | * | perto | I | 3 | o papel sem nome que derrubou {com} é da letra dele | a letra | com-5; nome_limpo de com se cumpre
peca_alheia | lei | O S A M | - | - | 2 | tem em casa uma peça que não é dele, e alguém procura | o prego vazio e o pano lavado | dono vem; guarda
rota | lei | M G S | - | - | 3 | diz ao bando quem passa, com quê e quando | paga a rodada nos dias de assalto | guarda; foge; bando-2 na estrada
achado | lei | T S | - | - | 2 | achou uma coisa no mato e não contou a ninguém | barro de uma cor que não é daqui | lugar sabido
viu | lei | C | dono de segredo de peso 3 do lugar | S | 2 | viu {com} fazer uma coisa, e prometeu calar | desenha a mesma cena | a pista do segredo de {com}; com-3
celeiro | coracao | C | - | - | 1 | esconde alguém ou algum bicho no celeiro, e leva comida | pão que some | o escondido aparece: gente de fora (reinos) ou cria de bicho (feras)
```
**SE SAI** (`SAI`): `rompe X`/`laco:T` o laço cai ou nasce (**nunca por cima de um laço que os dois já têm:** aí só a página e `e.s` mudam) · `com±N` o fato na memória de {com} · `fama±N` · `lugar-N` todos os do lugar · `prata:N` da bolsa dele para {com}, até o que houver · `noticia` por `noticias.nova(..., ja=ef, f={'m':'segredo','k','quem','com'})` · `guarda` um guarda ou capitão do lugar lembra −3, e a caixa abre um pedido a quem estiver perto (cala com 5 abertos) · `foge` (e `com foge`) muda para um povoado a 2 estradas · `parentes-3` · `cair casa` o mais velho da casa troca o desejo por `cair`, com alvo nele · `guarda pergunta` caixa: dizer onde ele anda, ou calar (guarda −2) · `credor volta`, `cobrador`, `dono vem` em 28 dias, caixa: pagar (15 a 60 de prata, de quem escolher), esconder (pede o favor `palheiro` ou `leito_calado`), entregar (−5 dele, +2 do outro) · `cargo vira alvo` uma pessoa do lugar passa a querer `cargo` · `preco` a loja paga 10% menos a ele por 91 dias · `ladrao` um ladino do lugar tenta uma vez (até metade da bolsa) · `fome sobe` a frente de falta anda 1 passo; sem ela, nada · `perde papel` guarda vira aventureiro (evento `mestre`) · `some N` não atende por N dias · `vira X` troca o desejo · `enganado` −10 de prata para o `rico` · `bando lembra` o próximo bando da estrada o chama pelo nome · `disputa` um mago e um do santuário, se há, passam a querê-lo de aprendiz · `casa muda` passa a dever `aluguel` a {com} · `bando-2` na pior estrada do lugar · `medo X acorda` troca o medo · `destino` quem recebia as cartas reage em 28 dias (reinos) · `lugar sabido` o ermo ganha página e três vão atrás (terras).
**O SINAL diz a família, nunca o segredo:** *sangue* demora diante de criança; corrige a data de um nascimento. *prata* conta duas vezes na frente dos outros; muda de banca quando alguém chega. *morte* dorme com luz; acende vela em dia que não é de ninguém. *coração* queima papel; sabe a hora em que alguém passa. *nome* demora a virar quando o chamam; puxa a manga. *lei* pergunta quem mais sabe antes de perguntar o quê; tem duas trancas e nada a roubar.
### 2.5 FALAS (24): chave | quem | como fala | a frase de todo dia | quando mente
```
seco | * | três palavras por vez | "Serve. Quanto. Quando." | explica
pergunta | *C | responde perguntando | "E eu lá tenho cara de quem dormiu?" | afirma
menino | *;35 | todo mundo é menino, até o velho | "Menino, ferro não se apressa." | chama pelo nome
conta | M O N | tudo vira número | "Três dias, dois pães, nenhum obrigado." | "uns", "mais ou menos"
ditado | T S F | ditado que só existe na boca dele | "Quem casa com o rio não reclama da cheia." | explica o ditado
de_fora | * | fala de si pelo próprio nome | "{nome} já disse que não." | diz "eu"
baixo | F S M | tão baixo que o outro se curva | "Chegue mais. Isso não é da rua." | fala para a sala ouvir
alto | O T G C | como se houvesse sempre vento | "NÃO É BRAVO, É SURDO DE BIGORNA!" | baixa a voz
cerimonia | N M F | cortesia demais | "Se me der a licença da pressa, eu lhe digo não." | esquece o tratamento
ri_no_fim | * | ri depois do que não tem graça | "Enterrei dois irmãos, há. A vida." | não ri
pela_metade | * | larga a frase e emenda outra | "O seu pai era... segure o balde." | termina todas
o_morto | *;35 | cita quem já morreu | "Minha avó dizia: porta aberta, prato vazio." | cita um vivo
comida | M T O | compara com comida | "Essa lâmina está crua no meio." | fala liso, sem gosto
reza | F S T | benze cada assunto | "Que descanse, e que não volte: a porca sumiu." | esquece de benzer
corrige | S N O | conserta a palavra do outro | "Quase, não. Não." | deixa passar um erro
so_entre_nos | M S C | tudo é segredo, até o tempo | "Só entre nós: vai chover." | conta o importante em voz comum
nega_antes | *C | começa pelo não e acaba no sim | "Não que eu queira. Não é isso. Quero." | começa pelo sim
maos | O T G A | as mãos falam, a boca completa | (dois dedos, o portão, a lua) "Dois. Lá. De noite." | mãos no bolso
colheita | T S F | mede o tempo por safra e desgraça | "Foi duas secas antes da ponte cair." | dá o dia certo
oferece | * | oferece algo antes de responder | "Quer água? Senta. Não fui eu." | não oferece nada
pregao | M S A | cadência de feira, com rima torta | "Quem paga leva, quem chora espera." | perde o compasso
da_terra | *;povo não humano | põe palavra da terra dele e não traduz | "Isso é *korrun*. Na sua língua não tem." | fala só a língua comum
insulta | * | ofende quem estima | "Entra, traste, que a sopa esfria." | é educado
repete | G O A C | repete o fim do que ouviu | "Até o Dia 470. Quatro, sete, zero." | não repete
```
O jeito sai na PRIMEIRA conversa, sem dado. Depois de três conversas em dias diferentes, o personagem nota a quebra: `alma.py diz PID mentira` devolve a frase da mesa ("hoje ele explicou"), nunca "está mentindo". Quem está com medo também quebra: é sinal, não sentença.
### 2.6 DÍVIDAS (12): chave | quem | a quem | deve... | como acaba
```
prata | *;20 | rico | {n} de prata (15 a 80, até o que ganharia num ano) | paga; ou alguém compra o papel
aluguel | T O M;pobre | cargo | três luas de casa | paga, ou sai
enterro | *;morto | F do lugar | a cova de {morto} | prata 12, ou trabalho
remedio | *;pobre | F do lugar | a poção que salvou {parente} | erva ou companhia no mato
semente | T | perto | dois sacos, da seca passada | na colheita, em dobro
aposta | A G S;20 | perto | o que apostou bêbado, e todo mundo ouviu | cumpre, ou vira riso
vida | A G T | perto | a vida, e o outro nunca cobrou | uma vida; não se compra
nome | * | cargo | uma palavra dada por ele na hora ruim | depor a favor; não se compra
silencio | *C | {com} do segredo, se S; senão perto | o silêncio do outro | calar também: cai um, caem dois
oficio | O F | mestre; senão o mais velho do ofício | tudo o que sabe | passar adiante
ofensa | * | rixa | um pedido de desculpa, em público | pedir; ninguém compra
berco | C O S | perto | o teto e o prato que lhe deram em pequeno | cuidar do outro quando ficar velho
```
**Comprar o papel** (`alma.py compra PID`; só `prata`, `aluguel`, `enterro`): você paga ao credor 80% do valor. Depois, `alma.py papel PID`: **cobra**, em 4 parcelas da bolsa dele · **usa**, um pedido até grande, sem dado, que não cruza limite (ele lembra −2 "comprou o meu papel") · **rasga**, na frente dele (+3). No terceiro papel comprado, a praça o chama de credor: quem tem `viuva` ou `pao` lembra −1.
### 2.7 POR CAUSA (o limite é pista do segredo): saiu o da esquerda, as linhas da direita pesam ×4
`matou`→ limite matar, medo gostar · `deixou`→ hospede, sonho · `posto`→ para_tras, escuro · `dose`→ sem_pedir, esquecer · `do_bando`→ de_pobre, farda · `semente`→ pao, fome · `fugido`→ joelho, cobranca · `assina`→ mal_feito, grandes · `penhor`→ viuva, vazia · `denuncia`→ nomes, riso · `trocado`→ casa, vazia · `heroi`→ costas, multidao · `vista`→ mal_feito, inutil · `descrente`→ altar, mortos · `pai_vivo`→ palavra, sangue_meu · `caixa`→ palavra, farda. **Um em cinco é ao contrário** (a linha da direita sai do pote): quem decorar a tabela erra uma vez em cinco.
### 2.8 NOVELOS (10; três pessoas do mesmo lugar presas umas nas outras; não se diz "nó": em Quitânia, nó é dívida): chave | A | B | C | o que a rua vê | o terceiro caminho (custa a você)
```
porta_fechada | quer saber_morte | esconde deixou, com A | teme sonho, e viu da rua | A pergunta de porta em porta, e B troca de calçada | levar B à cova e ficar ao lado enquanto ele conta: 2 blocos, e A lembra que você já sabia (−1)
duas_mesas | esconde filho_fora, com B | quer casa_cheia | cônjuge de A, teme vazia | B dá presente demais ao filho dos outros | B vira padrinho e não diz nada: você carrega o segredo, e um dia a criança pergunta a você
o_papel | esconde penhor, com B | nunca viuva | quer verdade, e sabe ler | B mede a casa de A com os olhos | comprar o papel antes que C o leia na praça (2.6)
a_cadeira | quer cargo, de B | esconde caixa, com A | deve vida a B | falta prata na conta, e ninguém pergunta | repor a falta da sua bolsa (até 40), e B fica devendo a você e não a C
a_marca | esconde assina, com B | quer obra | esconde peca_alheia, de A, com o nome de B | duas peças iguais na praça, e um defeito só | os dois nomes na mesma peça, feita na sua bancada: 6 blocos
mestre_cego | quer ultimo, esconde vista, com B | quer passar, de A | deve oficio a A | o mestre deixa o aprendiz acender o fogo, e reclama do fogo | ser os olhos de A por uma obra inteira, e deixar que B veja: ele aprende, e A não perdoa logo (−2)
a_dose | esconde dose, com B | quer de_pe ou sepultura | esconde descrente, e deu a bênção | A não aceita paga daquela casa | C conta primeiro, no altar: ele perde o santuário por 91 dias, e você perde a cura dele
o_muro | quer muralha | quer lucro, da mesma frente | esconde rota | sobem o preço da pedra na semana do ataque | comprar o estoque de B ao preço dele, e pôr no muro
as_cartas | esconde cartas, com B | quer amor_mudo, de C | quer partir | B relê na taverna, em voz alta, a carta errada | ajudar C a ir, com B sabendo por quem: um cavalo ou 4 blocos de estrada
o_perdao | esconde denuncia, com B | quer perdao, de A | esconde calou, com A | B pede desculpa de uma coisa que não fez | pôr a letra de A diante de A, a sós: ele confessa, e passa a temer você (−2)
```
**O novelo na rua.** Quando o desejo de um dos três chega ao passo 2 (5.1), o lugar toma lado: `mundo.oculto['novelo/LID'] = {k, pids, passo:0, dia}`, um por lugar. Ser visto ajudando um dá −1 no outro e fecha o favor dele por 28 dias. Sem você, a cada 91 dias sobe um passo: **fala** (vai à notícia, por duas bocas que discordam), **prejuízo** (5 a 15 de prata de um deles ao lugar, e a porta dele fechada 7 dias), **sangue** (metade: um vai embora, `foge`; metade: ferido, e a farpa ou o rancor fica entre os dois). Três fins: por A, por B, ou o terceiro caminho, que é o único em que os três seguem morando ali; fecha-se com `alma.py novelo LID a|b|c "como foi"`.
## 3. A FORMA E A REGRA QUE CASA
**3.1 Gravado** em `marca.alma = {'v':1,'q':[k,alvo],'m':[k,alvo],'s':[k,com],'d':[k,a_quem,n],'f':k,'n':k,'nv':[novelo,papel]?,'e':{...}}` (~130 bytes; o texto se monta na leitura). `e` só quando muda: `q` feito|perdeu, `m` vencido, `s` solto|guardado, `u` quantas vezes você usou o segredo, `d` paga|pid de quem comprou, `r` 0 a 3 (o passo do desejo). Regravar sempre o dict inteiro.
**3.2 `alma.batiza(E, lid)`:** pura, sobre `sorte_fixa`, grava uma vez. Por lugar, na ordem do id; os vivos (fora o personagem) na ordem do menor pote, depois id.
1. **À mão:** quem está em `FIXAS` entra como está, por cima dos portões, e conta no passo 5. A dívida `vida:eu_3` é a gratidão de 4.4; a dívida `prata` tira o `n` de `sorte_fixa('alma|PID|d')`, como as outras. As 13 pessoas de peso da 12 (`FIXAS_FORA`) entram igual, no dia em que nascem; a frase mostrada é a de `tabelas_reinos.GENTE[id]`.
2. **O que o save já sabe:** `marca.desafeto.medo`, `querer` gravado e inimigo do fio viram desejo e motivo copiados, nunca inventados. No companheiro e no aventureiro, o desejo sai da família de `gente.ganancia` (prata: terra mesa oficina dever_nada · fama: cancao nome_casa cargo · peça: capa obra · vingança: cair fera saber_morte · casa: volta quieto casa_cheia).
3. **Os novelos:** `1 + vivos//10` por lugar com 5 vivos ou mais, por `sorte_fixa('novelo|LID|i')`, sem repetir no lugar nem na praça vizinha; sem gente que caiba, o molde seguinte.
4. **O resto, por pessoa:** segredo, desejo, medo, limite, dívida, fala; uma chave por parte (`alma|PID|PARTE`: mudar uma lista não mexe nas outras). Peso 1; ×3 se a história ajuda (morto na casa: linhas `morto`; falta no lugar: fome, semente, mesa; frente perto: muralha, lucro; casa pobre: terra, penhor, nome_casa); ×4 do POR CAUSA.
5. **Não repetir:** (a) desejo e segredo já tirados no lugar têm peso 0; quando o pote do papel seca, vale o menos usado, com alvo ou `com` diferente e nunca a mesma casa; o peso de cada linha se divide pelo quadrado de quantos dali também poderiam tirá-la. Medido por fora em 20 sementes, com a gente do save e as `FIXAS`: ninguém passa de 2 vezes; em Vale do Corvo (38 pessoas) repetem 6 desejos e até 3 segredos, em Várzea da Névoa até 3 desejos, em Ribeira até 1, nada nos outros 13. (b) Falas, medos e limites: no lugar, no máximo `⌈vivos ÷ tamanho da lista⌉` de cada, nunca o mesmo na mesma casa ou no mesmo papel enquanto houver outro. (c) Na mesma casa, dois segredos nunca da mesma família. (d) No mundo, o trio (desejo, medo, fala) é único. (e) Ninguém é `com` de mais de dois segredos.
6. **O espelho:** se o outro SABE ou DESCONFIA, `alma.de(E, com)['guarda']` traz o segredo do primeiro: o mesmo segredo se acha pelos dois lados.
7. **Casamento de papel** (a lei dos vinte): o segredo do mais velho É `abrigo`, e o par fica fora de amor_mudo, livre, casa_cheia, ama, cartas e filho_fora.
Quem nasce ou chega é batizado na virada seguinte, só ele. Quem muda de cidade leva a alma. Quem morre: o segredo passa ao espelho; a dívida, ao parente; o que o personagem sabe continua valendo.
**3.3 Como se descobre** (caderno: página `gente/PID@parte`, e as três pistas em `@sinal`, `@voz`, `@prova`; antes, "?")
| Parte | Como | Custo e erro |
|---|---|---|
| fala | a primeira conversa | nada |
| quer | `alma.py pergunta PID quer`: pedido pequeno de `fala.py` (conta mostrada, dado uma vez); o amigo conta sem dado | uma pergunta de alma por pessoa por dia |
| nunca | pedido pequeno; ou esbarrar nele | esbarrar é de graça, e a cena para |
| deve | pedido médio; ou o credor conta | o credor sabe que você perguntou |
| teme | pedido médio, ou vê-lo no gatilho | no duro, falhar ofende |
| esconde | **três pistas:** `sinal` (`alma.py olha PID`: 1 bloco, Percepção ou Empatia contra 24 + 2 × peso; dá a família) · `voz` (quem sabe ou desconfia, taverneiro, criança, quem teme sonho: pedido médio) · `prova` (a coisa da lista: ir, achar, comprar ou furtar) | a voz avisa o dono 1 vez em 4. Com 1 pista, a família. Com 2, três nomes possíveis, e pode **acusar** (`alma.py acusa PID K`): certo, abre tudo; errado, −3, e ele tranca 28 dias. Com 3, sabido |
**Um sinal em cinco mente** (`sorte_fixa('alma|falso|PID')`): dá a família do MEDO (sangue: sangue_meu vazia · prata: fome inutil · morte: mortos sonho sangue febre fogo gostar · coração: riso so multidao bicho · nome: cobranca grandes esquecer magia · lei: farda escuro fechado trovao agua altura). A `voz` acerta: se as duas discordam, já se sabe qual jogar fora. Perguntar o segredo de frente é pedido absurdo; o amigo do peito o torna grande.
**3.4 Usar o que se sabe** (`alma.py toca PID PARTE`, antes do `fala.py conta`; fica em `E['turno']['alma_toca']`, vale o bloco)
- **quer, +4:** é PROMESSA. `mundo.oculto['promessa/PID'] = {k, ate: dia+28}`, uma por pessoa (nos desejos `calado:N` e `quieto:N`, N + 7 dias no lugar de 28; o conserto prometido na luta, `k:'conserto'`, é da 11: sem paga). Cumprida, a paga. Vencida, −3 com o texto `faltou com a palavra` (farpa `palavra`).
- **teme, +5, só no duro:** ele cede e lembra −2; com rancor 30 ou mais, faz o mesmo com você (o próximo pedido dele vem com o SEU ponto fraco: um devedor, um amigo, a oficina).
- **esconde, +6:** na primeira vez, −2. Na segunda acende o pavio: 25% por semana de fugir, queimar a prova ou contar ele mesmo na praça (sai tudo, e você fica com fama −2 e o nome de quem apertava).
- **calar:** `alma.py cala PID`, "eu sei, e não conto", não rola dado. 28 dias sem sair: +(peso + 1) e a paga `segredo`. **Contar:** `alma.py solta PID A_QUEM` faz o `se sai`; ele descobre que foi você em 40, 60 ou 80% (peso 1, 2, 3): −5, `espalhou o que eu contei` (farpa `segredo_solto`).
Tudo o que esta área soma num pedido, junto, fica entre −6 e +6.
## 4. OS LAÇOS
**4.1 A base.** Na outra pessoa: `marca.vinculo = {'de': EU, 't': None|'mestre'|'rival'|'tregua'|'irmao', 'g': 0..5, 'd': dia, 'farpas': [até 3], 'grato': None|{'n':1..3,'d':dia,'o_que':t}, 'favor': {'ult':dia,'devo':None|TROCO}, 'sei': [k da farpa cujo jeito certo já se sabe], 'marca3': n, 'x': {porta:[k,dia], ate, falha, cob:[cobranças pagas], fecha:dia, visto:dia}}` (`x`, só as chaves que houver: trégua, mestre e o último dia em que estiveram no mesmo lugar). Índice em `mundo.oculto['alma/vinc'] = [pids]` (até 40; sai o vazio mais velho). Afeto, rancor e degraus são os de hoje (`gente.degrau`); aqui entra o que o número não diz. **Nunca pôr o laço `amigo`:** quem o tem com o personagem vira companheiro com ganância (`TL.COMPANHEIRO`).
**O ritmo.** Por semana, no máximo UM ato vindo dos laços toca o personagem (`mundo.oculto['alma/semana'] = dia`, que o inimigo de lado da 10 também lê e grava), nesta ordem: traição, troco, farpa, prova do amor, rival, mestre. Com 5 abertos na caixa, cala; pedido novo dela, um a cada 14 dias. **A caixa guarda o efeito do dia em que nasceu:** nenhuma letra leva `marca.vinculo` ou `marca.alma`; leva só `['mundo','oculto','alma/letra/PID','poe',{k, letra, dia}]`, e `alma.virada` a cumpre com o vínculo de hoje e a apaga.
**4.2 AS FARPAS (12).** Registro: `{'k','d','p':2..5,'quem':pid|iid|None,'ped':pedido|None,'erros':0,'fechado':{jeito:dia},'ult':dia}`. **Nasce na virada**, e não na hora: `alma._colhe(E)` lê as memórias sobre o personagem com peso −3 ou pior do dia que acabou, casa o texto com `FARPA_DE` e grava em evento próprio; assim `gente.lembra` não muda. p é o módulo do peso: nasce de 3 a 5 (só o MEIO leva a 2). Enquanto há farpa: **o rancor não desce abaixo de 8 × o MAIOR p dela** (não soma; uma linha em `gente.afeto_ef` e uma em `_semana_peso`), ela não faz favor, e o pedido leva −4 "há uma farpa entre vocês" (uma vez, sejam quantas forem). Cabem três por pessoa: a quarta toma o lugar da de menor p (empate, a mais velha), e se for menor que todas não entra.
`alma.py repara PID` mostra os três jeitos em ordem sorteada, cada um com o preço à vista e o fim em "?". **Certo:** a farpa some, rancor −8 × p, +2 "veio acertar". **Meio:** uma vez por farpa: p −1 (mínimo 2), depois rancor −8 até o piso novo, e a farpa fica. **Pior:** −1 na opinião, `erros` +1, e esse jeito se fecha por 28 dias. Três erros: ela não ouve mais, e só a trégua (4.8) abre. A mesma farpa de novo na mesma pessoa nasce com p 5.
| k | nasce de | enquanto dura (1 vez a cada 28 dias) | CERTO | MEIO | PIOR | se ninguém tira |
|---|---|---|---|---|---|---|
| `mao_armada` a mão que você armou | sua peça matou um dos dela | não lhe vende nem serve; na boca dela, o nome de quem forjou | quebrar diante dela a arma que matou (o item sai do mundo; está com quem lembra "com a peça que me fez, matei X") | forjar de graça o ferro do túmulo (2 metal, 4 blocos) | prata | 182 dias: passa ao mais novo da casa |
| `esperou` e você não veio | pedido de confiança vencido; obra prometida que não chegou | não confia pedido novo | fazer o MESMO pedido, sem paga (`classe._pedido` o devolve igual); se quem esperava a peça morreu, a peça, levada ao túmulo | 2 blocos de trabalho ao lado dela | desculpa bem falada | 91 dias: pede ao seu rival, e conta que ele fez |
| `palavra` | promessa, penhor ou troco vencido | exige testemunha em todo trato (1 bloco a mais) | dizer em público que faltou (fama −2) e cumprir | cumprir calado | prometer coisa maior | 91 dias: avisa os amigos dela: "peçam penhor" |
| `vergonha` você a diminuiu à vista de todos | duelo ganho com ofensa, pedido que ofendeu, obra dela desfeita na praça | espera você errar em público | reconhecer algo dela, na mesma praça (1 bloco, sem dado) | pedir desculpa a sós | presente (parece esmola) | 182 dias: desafio, no que ela é melhor |
| `mentira` | versão falsa ou mentira descoberta | confere o que você diz com outra boca | contar tudo, também o que ela não descobriu (ela aprende um segredo seu) | admitir só o que ela já sabe | negar | todo pedido seu a ela sobe um degrau |
| `segredo_solto` | segredo dela contado por você | cala perto de você | assumir diante de quem mais importa a ela (o `com` do segredo) | ajudar a esconder o que sobrou | dizer que foi outro | 28 dias: o segredo corre a região |
| `outro_lado` | peça ou favor ao inimigo dela | cobra de você o que o inimigo faz | recusar o próximo pedido do inimigo, e que ele saiba | fazer para ela peça igual | dizer que é só negócio | o novelo dos dois sobe um passo; sem novelo, fama −1 no lugar |
| `largou` | fugiu e a deixou; contrato quebrado no perigo | não anda mais com você | voltar com ela ao mesmo lugar | pagar o curandeiro e velar 2 blocos | contar a fuga como esperteza | vira medo: coragem −2 perto de você |
| `ausente` | do peito, cônjuge ou mestre sem ver você há 56 dias | escreve uma carta; depois, não escreve | ficar 3 blocos sem outro assunto | carta com notícia de verdade | mandar prata | afeto −6 por mês, sem piso de sangue |
| `roubo` | furto visto; prata ou coisa dela na sua mão | denuncia uma vez | devolver A COISA na mão dela | coisa igual, de categoria acima | pagar o valor | a guarda fica com o nome |
| `tomou` | crédito, encomenda, posto ou amor que era dela | mede tudo o que você faz | ceder a próxima do mesmo tipo e dizer por quê | dividir a paga | mostrar que você é melhor | vira candidata a rival (4.7) |
| `sangue` você matou um dos dela | morte pela sua mão, com laço | reza alto o nome do morto quando você passa | não há: só a trégua; piso de rancor `max(30, 8 × p)` | pagar o preço de sangue da lei (12; sem lei própria, 30 de prata) | explicar que ele mereceu | 182 dias: cobra, ou vai embora |

**`FARPA_DE`** (pedaço do texto que o motor já escreve → farpa; lê-se nesta ordem, vale o primeiro que casa; −3 que não casa com nada não vira farpa): `armou a mão que matou` → mao_armada · `deixou o pedido de confiança`, `esperei a obra para`, `, e a resposta foi não` → esperou · `com ameaça`, `me pôr um pano na cara` → vergonha · `ficou com a prata que era minha`, `mexeu no que era meu`, `tentou me roubar`, `gazua que me abriu` → roubo · `fez a gazua do furto`, `^armou .+ contra mim$` → outro_lado · `^não pagou` → palavra · `fui embora: não aguentei` → ausente. O pedido que ofendeu não escreve palavra própria: lê-se em `marca.surdo[PID] == ontem`, e só vira `vergonha` se havia outra pessoa com nome no lugar. Textos novos desta área: `faltou com a palavra`, `mentiu para mim`, `me largou no perigo`, `tomou o que era meu`, `^matou ` (só no começo: "com a peça que me fez, matei X" é gratidão), `me levou ao altar sem razão` (vergonha). `espalhou o que eu contei` já existe (`unica_gente.py`) e vira segredo_solto. `outro_lado` também nasce de fato, não de texto: ontem o inimigo dela, ou o outro lado do novelo, ganhou de você uma memória de +2 ou mais, no mesmo lugar.
**O jeito certo se descobre** (entra em `sei`, e a tela troca o "?" pela frase): parente ou amigo dela (1 bloco; sem dado se é seu amigo, senão pedido pequeno) · Empatia 70 ou mais e 1 bloco com ela · o cônjuge (4.5) · a bruxa (4.3) · errar. A frase diz o desejo, não a regra: "ele não quer prata; quer que alguém diga alto o que fez".
**4.3 AMIZADE E FAVOR.** **Amigo** (afeto 40): um favor a cada 91 dias; conta o que quer da vida. **Do peito** (70): a cada 56 dias; vê sinal de traição e avisa; discorda uma vez antes de você cruzar o limite dele, e se afasta se você cruzar. **Irmão de escolha:** não vem de número. Pede afeto 85, nenhuma farpa e um feito: um salvou a vida do outro, ou guardou um segredo com prejuízo. Até dois vivos; laço `jurado` dos dois lados (pode herdar), sem a ganância (`_semana_peso` o pula).
**O irmão entra na frente** (`luta.cai`, uma vez por luta): se um golpe de ARMA derrubaria você e o irmão está de pé, solto e a até 2 casas, você fica com 1 de vida e o dano inteiro vai nele. Vale para os dois. Fogo, veneno, feitiço e quem estiver preso não contam (`luta.dano` anota `S['alma_golpe'] = (id de quem bate, id de quem leva, dano)` se o golpe não é sopro nem feitiço; `luta.cai` só vale se quem cai é esse, tira o dano da vida do irmão, que cai se chegar a 0, e devolve True; `luta.golpeou` e `luta.errou` apagam a nota). O mundo também tem: o jurado de um senhor, o guarda-costas do capitão. **Cobra:** as farpas dele com os outros passam a valer meio peso contra você, e uma vez na vida ele faz o pedido que não se nega (negar: farpa `palavra`, p 5, e deixa de ser irmão).
**OS FAVORES** (16, um por papel; `alma.py favor PID`). Não criam prata. Depois de cada um, um troco.
| k | papéis | o que faz, exato | o risco de quem faz |
|---|---|---|---|
| `ronda` | guarda, capitão | nesta semana patrulha a estrada que VOCÊ escolher: bando −1 a −3 (a conta de `_q_patrulha`) | 1 em 8 volta ferido: você vela, ou nasce `largou` |
| `ouvido` | taverneiro | diz quem perguntou por você em 28 dias (rancor 30+ a até duas estradas), e se um sinal que você viu é de verdade | 1 em 6: o citado sabe de quem saiu |
| `fundo_da_loja` | mercador | separa até 4 de um bem por 14 dias, ao preço de hoje | perde a venda: se você não buscar, −1 |
| `memoria_certa` | ancião, escriba | confirma uma notícia (6), ou abre uma página `lugar/` ou `reino/` que o lugar já viveu | conta a sua pergunta a um amigo |
| `minha_versao` | bardo | leva a sua versão (6) sem teste e sem trocar de boca por 4 estradas | se era falsa e cai, cai com você: `mentira` |
| `leito_calado` | curandeiro, benzedeira | uma cura sem prata, e por 7 dias ninguém sabe onde você está: inimigo e desafeto não agem | gasta a erva dela: o troco é erva |
| `pergunta_no_altar` | sacerdote | chama alguém do lugar ao santuário e faz a SUA pergunta: quem tem altar, mentir_morto ou palavra responde a verdade; os outros, metade cala, e todos veem calar | o chamado lembra −2 de você; se era inocente, −3 `me levou ao altar sem razão` |
| `trilha` | caçador, lenhador, druida, mineiro | antes de sair, diz os bichos e o veio daquele ermo hoje e abre `lugar/` | espera parte da caça |
| `mao_na_bancada` | ferreiro, coureiro, alquimista | trabalha ao seu lado numa obra (o preparo do ajudante de hoje, sem a paga) | vê a sua liga, e passa a sabê-la |
| `olho_sem_paga` | mago, encantador | abre UM "?" de matéria ou núcleo posto na mesa | guarda uma lasca |
| `traz_de_volta` | ladino | em 7 dias busca uma peça ou carta sua: 50% + 5% por mão de manha, até 85% | falhou: a guarda o pega, e ele diz ou não o seu nome (o limite `nomes`) |
| `carta_de_nome` | senhor, nobre, mestre de guilda | uma carta: abre uma audiência (12), ou +6 num pedido a quem o respeita | se você ofende lá, a `vergonha` é dele |
| `sem_soldo` | aventureiro | até 4 dias com você, de graça (`contrato.favor`) | adia o plano dele, e o grupo dele reclama |
| `palheiro` | lavrador, pescador | esconde por 28 dias uma pessoa ou uma peça de ladrão, penhora e busca | se acham, perde a casa: `largou` |
| `olho_de_rua` | criança, aprendiz | segue alguém 3 dias: com quem fala, a quem deve | 1 em 6 é pego: `largou`, dos pais ou do mestre |
| `le_a_magoa` | bruxa | diz o jeito certo de uma farpa, de qualquer pessoa, viva ou morta | quer saber um segredo seu |

**OS TROCOS** (6; em 28 a 91 dias, pela caixa; negar: farpa `palavra`): `conserto` uma peça dele, sem paga · `companhia` até onde ele teme ir (e o medo pode ser vencido ali) · `calar` algo que você preferia contar · `ficar_ao_lado` dele num novelo na rua · `emprestimo` de um décimo da sua prata, até 20, por 28 dias (1 em 5 atrasa) · `receber` alguém dele na sua oficina por 7 dias.
**4.4 GRATIDÃO** (`grato`; só de memória de peso POSITIVO, a maior que houver): 3, a vida (`devo-lhe a vida`, `me achou no mato`, `^trouxe .+ de volta$`, que é gente); 2, `não quis prata`; 1, um favor, ou `^trouxe de volta `, que é coisa. "…e não o trouxe de volta" é −3 e fica fora. Três saídas: **`cobra`**, o favor do papel na hora, em qualquer degrau, e acaba a dívida (a de 3 pode ser perigosa) · **`perdoa`**, "não me deve nada": +2 · **deixar que pague**: aos 91 dias ela vem com o que tem, e pode vir em má hora. **Dívida que ninguém toca azeda:** aos 182 dias a de 3 vira vergonha; ela evita você, e só volta se VOCÊ lhe pedir algo. Cobrar duas vezes a mesma: `palavra`.
**O que o amigo morto deixa** (ponto `morte`, do peito para cima; `sorte_fixa`): um pedido inacabado, a peça que você fez para ele, ou a dívida dele, com o credor à porta.
**4.5 AMOR** (a corte, o pedido e a festa são os de hoje; aqui, o antes e o depois). **O amor mudo pode ser por você:** quando alguém livre, de 20 ou mais, sem ser parente nem aprendiz, vira amigo do peito do personagem também livre, 1 em 6 (`sorte_fixa`) o desejo dele passa a ser `amor_mudo`, com alvo nele. Não há aviso: há um sinal de coração. Responder sim abre a corte de hoje sem a rolagem; dizer não com clareza custa afeto −10, e o desejo vira `partir`; fazer de conta que não viu também é resposta: em 91 dias ele vai embora sem dizer por quê, e o amigo do peito se perdeu.
**A mesa posta:** casado e dormindo em casa, uma vez a cada 28 dias você pergunta UMA coisa: se um sinal é de traição, o jeito certo de uma farpa, ou se o pedido que está na caixa esconde algo (o `oculto` da trama, 15). O cônjuge vê o que você não vê porque ninguém se guarda dele.
**AS PROVAS** (6; no máximo uma por estação, pela caixa; nenhuma tem resposta boa de graça; no prazo, vale "não")
| k | quando | o que pede | sim custa | não custa |
|---|---|---|---|---|
| `a_noite` | doença, luto ou festa na casa, e você tem viagem ou prazo | ficar 3 dias | o prazo corre | farpa `ausente` |
| `o_que_esconde` | você guarda segredo, farpa ou dívida grande há 28 dias | a verdade | ele passa a saber, e pode ser usado contra você | farpa `mentira` |
| `sangue_dela` | parente do cônjuge quer peça para causa ruim | que você faça | a peça volta (16) | o parente vira inimigo; ela entende em 28 dias |
| `outra_terra` | o desejo dela aponta outro lugar | mudar de casa | refazer a oficina lá | afeto −12, e a pergunta volta em um ano |
| `a_crianca` | um órfão no lugar | criar | 2 de prata por semana, e alguém a perder | ela visita a criança sem você saber |
| `quem_veio_antes` | um amor antigo, dela ou seu, chega à cidade | que você não o mande embora | conviver: a mesa posta responde torto uma vez | ele vai, e leva um pedaço dela: a mesa fecha 91 dias |

**Ciúme.** Corte aceita com um e corte a outro, ou favor de alguém do peito que ama você: um dos dois pergunta. Escolher: farpa `tomou` no outro. Calar: `mentira` nos dois. **O mundo:** os casais do save também têm provas, uma por mês no mundo todo; separam, brigam, viram notícia.
**4.6 O MESTRE** (um por vez; `alma.py mestre PID`). Pede-se com pedido grande a quem tem 1 grau ou mais acima do seu, afeto 20, sem farpa. Cinco degraus: **à porta, no banco, na mão, no segredo, passou**; 28 dias ou mais entre eles, e só se sobe pagando uma COBRANÇA, nunca prata. *Banco:* uma página `mat/X@USO` ou `comb/` por estação · *mão:* o preparo do ajudante numa obra por mês, com ele · *segredo:* a chave `caminho:OFÍCIO` em `marca.segredos` (a que hoje só vem 1 em 4) e uma `liga/`.
**As COBRANÇAS** (8; quatro por mestre, sem repetir; o desejo dele escolhe a primeira): `sem_nome` a melhor peça do mês sai com o nome dele · `quebra` partir a sua melhor obra guardada e dizer onde está o erro · `calado` um ano sem ensinar aquela página · `o_outro` vencer, numa obra comparada, o outro aluno, que depende disso · `o_recado` levar um pedido de perdão a quem ele feriu · `a_vigilia` 3 dias cuidando dele ou do fogo dele, com o que você tiver marcado · `a_recusa` dizer não ao freguês mais rico da caixa · `a_volta` ensinar de graça alguém que você não escolheria. Negar não expulsa: a porta fecha 91 dias.
**Passou.** Na primeira obra acima da maior dele, a tela pergunta: dizer quem ensinou (metade da fama vai a ele, e ele fica), ou não dizer. Calou: farpa `tomou`, e mestre magoado fala mal da sua obra com autoridade. Aos 60, ele pede um lugar na sua oficina (16).
**4.7 O RIVAL** (um só vivo). Primeiro o de `ALMA['RIVAL']`, se vivo e a até 4 estradas; senão, candidato: mesmo ofício ou classe, de 3 graus ou níveis abaixo a 6 acima, sem laço de sangue, que já cruzou com você ou tem `tomou`; escolhe-se por `sorte_fixa` no 28º dia da entrada. **Cresce com você:** se está atrás, recebe por semana metade da experiência que você ganhou (`nivel.feito(fixo=)`); nunca é empurrado acima de você: passa por ato. Cinco atos, 28 dias ou mais entre eles, cada um esperando o fato. O imitador de marca é da área 16: outra pessoa.
| ato | o que ele faz | as suas escolhas |
|---|---|---|
| `mede` | compra uma peça sua para abrir | vender · recusar (ele a consegue de outro) · abri-la com ele (ele aprende uma liga, e não nasce farpa) |
| `copia` | faz igual, mais barato, na mesma praça (nunca a peça `so_uma` da 10, e sem a segunda voz da têmpera); o de luta aprende a se guardar da sua arma (`licao`, a de hoje) | baixar o preço · mudar o jeito · provar a cópia na praça (`vergonha`) |
| `passa` | leva encomenda, missão ou título que era seu | deixar · disputar a obra diante do freguês · avisar o freguês do defeito dele |
| `cai` | dívida, ferida, incêndio ou nome manchado, por conta própria | levantar (custa prazo e matéria) · comprar barato o que é dele · não ver |
| `fim` | conforme `marca3` (+1 por ato de respeito, −1 por golpe) | 2 ou mais: sócio, `mao_na_bancada` por mês · −2 ou menos: inimigo, com a sua liga · no meio: disputa uma vez por ano, e o vencido paga a festa |

**4.8 A TRÉGUA** (`alma.py tregua PID`). Precisa de uma PORTA (5); aberta, ele ouve sem dado, e o risco é o de falhar depois: `poupado` você o soltou podendo matar (`S['poupou']` da 11, lido em `luta.volta`; o ponto `vencido` da 11 com `que='poupou'`, se o nome é de gente do mundo; ou `alma.porta_ef`, da 15) · `terceiro` a mesma frente, bando ou credor quer os dois · `o_filho` alguém dele foi salvo ou armado por você · `era_falso` a ofensa foi mentira de outro, e você tem a notícia confirmada · `cansou` ele perdeu três vezes, ou fez 60 anos. Antes do sim, a tela diz **quem vai se magoar**, com nome: quem tem farpa com ele ou parente que ele feriu leva −2 "anda com quem me feriu".
Dura um trabalho juntos (`contrato.favor`, 7 a 28 dias). A chance de ele falhar com você é (rancor − afeto) ÷ 200, de 5% a 40%, rolada no começo; se vai falhar, um sinal de 4.9 aparece no meio. No fim: **perdão** (as farpas dos dois somem, rancor a 20; a `sangue` não some: fica com p 3 e rancor 30, sem o −4) · **jura** (só `poupado` e `o_filho`: laço jurado, com a ganância de hoje) · **cada um na sua** (não age mais contra você). Farpa `sangue` nunca chega à jura. Casas e bandos fazem trégua igual, contra uma frente ou contra você.
**4.9 A TRAIÇÃO QUE SE ENTENDE** (7). Pode trair: companheiro, do peito, cônjuge, mestre, aprendiz, gente em trégua. `gente._trai` começa com `if G.vale(E): return __import__('alma').trai(E, eu, k)`: a conta de hoje (lealdade, oferta, dado) **abre um relógio** em vez de trair, com o primeiro motivo da tabela que estiver presente (nenhum: `preco_melhor`); para os outros, a virada testa 4% por semana, só com o motivo presente. `mundo.oculto['alma/trai'] = {'quem','k','passo':0..3,'d','vistos':[],'mandante':pid|None}`, um só por vez, 182 dias entre dois; passo a cada 14 a 21 dias. Não abre em aprendiz com o `passo` do banco (9) ou o `perto` (16) andando: o primeiro que abre cala os outros. **O ato só acontece com dois sinais vistos** (saíram na MESA ou na notícia onde o personagem estava); senão, espera.
| k | começa se | três sinais, nesta ordem | a saída | o ato | o depois |
|---|---|---|---|---|---|
| `preso_na_divida` | deve a alguém de fora, ou quem é contra você sabe o segredo dele | vende uma coisa de que gostava · paga em moeda nova · pergunta quanto vale o que você guarda | quitar, assumir ou enfrentar o credor | entrega uma receita ou a chave | manda de volta metade, com carta |
| `tem_um_dos_meus` | parente dele some, ou frente com raptor | não fala mais do filho · chega tarde e limpo · pede que você não vá a um lugar | buscar o refém | diz onde você estará | aparece para apanhar |
| `sem_meu_nome` | 3 obras ou vitórias suas com ele, sem citá-lo | corrige quem o elogia por você · assina uma peça escondido · conta a história com ele no meio | dar-lhe o nome, em público | leva a obra e o freguês | vira rival, se você deixar |
| `nao_posso_mais` | você cruzou o limite dele | cala na mesa · devolve um presente · vai ao altar ou à guarda sem dizer | parar, ou explicar tudo | conta o que você fez a quem de direito | não pede perdão; volta se você parar |
| `para_te_salvar` | você corre perigo que ele não crê que vença | pergunta por onde se foge · esconde a sua arma · fala com o seu inimigo às claras | contar o plano, ou aceitar ajuda | entrega você à guarda, vivo | estava certo em parte: quem esperava na estrada estava lá |
| `do_outro_lado` | ama ou é parente de alguém contra você | lama de outro lugar na bota · defende quem ninguém citou · pede um dia sempre igual | receber os dois, ou soltá-lo do juramento | avisa o outro a tempo de escapar | convida você para o casamento |
| `preco_melhor` | `gente.ganancia` sem paga, com oferta | compara o que você paga · tem peça que não explica · já não faz planos com você | cobrir, ou despedir com honra (+1) | o de hoje: leva até metade da prata, e vai | o novo patrão o trata pior |

O sinal vai à MESA numa linha seca, sem comentário ("Danilo vendeu o cinto que era do pai"). **Sinal falso:** a cada 56 dias um inocente mostra UM da lista; nunca dois do mesmo motivo. **`alma.py sonda PID JEITO`** (1 bloco): **pergunta** (lealdade 40+: ele conta, e a saída se abre; senão, pedido médio; se é inocente, −1) · **segue** (favor `olho_de_rua` ou `traz_de_volta`) · **isca**: você lhe conta uma coisa falsa; se em 14 dias ela volta por outra boca, é ele. De 14 a 56 dias depois do ato, o "depois" chega com o motivo, e a caixa pergunta: perdoa (vira trégua), entrega, deixa ir. A traição nunca mata direto nem tira peça da mão, e leva no máximo um: metade da prata, uma receita, um passo de frente, ou uma peça guardada. **O mundo:** a mesma tabela roda uma vez por estação entre senhor e capitão, casa e guilda; vira notícia, com os sinais antes.
## 5. O MUNDO USA TAMBÉM
1. **A semana das almas** (`alma.virada`, `(dia−1)%7==0`, chave `alma|anda`): 2 almas andam, uma onde o personagem está e uma fora (novelo ×3, página lida ×4: o que você aprendeu é o que se mexe). `r` 0→1 dá sinal na rua; 1→2 paga um preço (3 a 10 de prata ao lugar, ou −2 em quem `choca` com ela); 2→3 decide: 50% consegue (o CUMPRE acontece de verdade, se o gravador aceitar), 30% perde e o desejo `vira`, 20% volta a 1. Quem demora encontra o caso resolvido por outro, e a paga é do outro.
2. **Vazamento:** a cada 28 dias, 35% de UM segredo de peso 2 ou mais sair sozinho, entre os que têm espelho, fora os que o personagem prometeu calar.
3. **A alavanca:** `alma.alavanca(E, pid)` → o ponto mais fraco `[(parte, k, texto)]`, de deve, esconde, teme e quer. O mandante da traição, o inimigo que recruta e a casa que chantageia usam esta função, e nenhuma outra.
4. **O choque:** `alma.choque(E, a, b)` → a frase do porquê dois não se bicam (desejos que chocam, ou o desejo de um que é o segredo do outro).
## 6. A NOTÍCIA QUE MUDA DE BOCA
**O fato.** `alma.fato(n)` devolve `{'m','quem','o_que','onde','peca','de','n'}`: lê `n['f']` (de `noticias.nova(..., f=)`) ou tira do texto por molde (`FATO_RE`); o que não casa sai como hoje. O texto gravado não muda. `noticias.chegadas` passa `dict(n, _nid=, _lid=)`; `diz` chama `noticia.diz`; a escolha é crc de `nid|lid`, sem dado. `janela` nunca troca fato.
**Quem conta:** uma pessoa viva do lugar. Primeiro quem tem laço, farpa ou rancor com o citado (o amigo põe o mérito nele; o magoado, a culpa); depois, por crc, uma boca que exista ali. Sai "**Tisso, da taverna:** ...". **Quanto muda:** onde nasceu, só o tom · a 1 ou 2 estradas, a 1ª troca · a 3 ou mais, as duas, com "dizem". Quem morre só se troca por parente a 3 estradas, e **nunca** quando é laço do personagem: aí sai "morreu alguém da casa de X".
| boca | papéis | 1ª troca | 2ª troca | o que acerta sempre | o mesmo javali, a 1 estrada |
|---|---|---|---|---|---|
| `balcao` | taverneiro, bardo | o número dobra, o bicho cresce | põe uma testemunha que não havia | quem ganhou | "eram dois, e o segundo falava" |
| `carga` | mercador | some com o nome | o porquê vira dinheiro | estrada, preço, dia | "um freguês meu limpou o matagal: a estrada está boa" |
| `quartel` | guarda, capitão | a culpa é de gente de fora | tira a falha da guarda | o lugar | "bicho corrido de fora; a ronda já ia lá" |
| `altar` | sacerdote, benzedeira, druida | o motivo vira castigo ou graça | o vencido vira pecador | quem ficou para trás | "foi promessa cumprida; a mãe dele chorou" |
| `velho` | ancião, escriba | troca a pessoa pelo pai ou avô | junta com caso antigo | a casa e a peça | "igual ao avô dele, no ano da seca" |
| `roca` | lavrador, pescador, lenhador, mineiro, caçador, curandeiro | "um moço aí" | o dia escorrega uma semana | bicho e ermo | "um moço aí, no Matagal, na beira do charco" |
| `menino` | criança, aprendiz | cala o que é grave | troca quem começou | um detalhe que ninguém mais conta (do fato gravado) | "o cabo da maça era amarrado com fita azul" |
| `salao` | senhor, nobre, mestre de guilda | o mérito é da gente dele | o povo vira multidão | quem mandou | "com licença nossa, claro" |
| `bancada` | ferreiro, coureiro, alquimista, encantador, mago | só fala da peça | a categoria sobe uma | quem forjou | "a maça aguentou três; é de Ferroem, pelo encaixe" |
| `beco` | ladino, bruxa, aventureiro | "eu não disse nada", e diz | inventa a paga | o culpado | "eu não disse nada, mas ele não estava sozinho" |

**`FATO_RE`**, nesta ordem: `(.+) matou a sós um(?:a)? (.+?) (?:no|na|em) (.+?), com (.+) na mão` · `(.+) cumpriu a missão de (.+?): (.+)` · `(.+) morreu(.*)` · etiqueta `frente` · `(.+) conta da história: no ano (\d+), (.+)` · etiqueta `laço` · etiqueta `crime` · `Nasce uma peça (.+): (.+), de (.+)`.
**OS FATOS** (9; três verbos cada, por crc): `fera` matou, deitou, trouxe morto · `missao` cumpriu, deu conta de, voltou com · `morte` morreu, não voltou, foi enterrado · `frente` "já é a segunda vez", "ninguém fala alto", "vi eu" · `historia` conta, jura que, mostra na parede onde · `laco` casou, largou, fez as pazes · `crime` levou, sangrou, negou · `obra` forjou, assinou, vendeu · `segredo` dizem que, a prova apareceu, ele mesmo contou.
**Enxuga:** três `fera` do mesmo lugar em 28 dias viram UMA linha, com os nomes. **O velho não repete:** `gente._q_conta` guarda os 60 últimos índices em `mundo.oculto['contos']` e prefere a casa ou o lugar de quem conta.
**Duas bocas** (`alma.py bocas NID`, 1 bloco): ouve mais duas, de tipos diferentes; o que duas dizem igual fica certo (`mundo.oculto['certa/NID']`, apagado quando a notícia vence), e a linha passa a sair certa. Pesa quando o errado custa: a estrada fechada, quem armou a mão, quem morreu, de quem é a culpa.
**A sua versão** (`alma.py versao NID JEITO`, até 3 dias depois do fato, uma por notícia): `maior` +1 de fama nos três próximos lugares · `outro=PID` o mérito é dele (+1 de fama a ele; tira `tomou`) · `culpa=PID` · `calo` a notícia para de andar (quem viu continua sabendo). `maior` e `culpa` mentem: em cada lugar onde há quem viu, ou laço do citado, 25% de cair; caiu: fama −2 e farpa `mentira` no citado. **O mundo faz igual:** o `boato` do inimigo (`gente._inimigo_age`) passa a ser uma `culpa` sua na próxima notícia que o cita; casas e reinos plantam as deles (12).
## 7. A TELA, OS COMANDOS E OS PONTOS
**Antes de saber:** `alma.py entre PID`, até 8 linhas: o degrau pelo gesto; cada farpa pela frase dela, com três jeitos e "?"; quem deve o quê; o nome do favor (antes de amigo, "?"); o troco devido. Traição e ato do rival nunca saem ali. **MESA: até 250 bytes**, uma linha: um sinal, uma página nova, ou "há algo entre você e X". No `## SÓ O MESTRE`, 0 bytes: a alma sai por comando.
**Comandos** (todos em `tabelas_palavras.py`, erro com `sys.exit` limpo). Do Mestre: `cena` (antes da cena: até 6 pessoas daqui, com fala, frase, desejo, limite e choque), `ver PID`, `cumpre PID [medo|saida] "como foi"` (o desejo de `cena`, o medo vencido, a saída da traição), `cruza`, `diz`, `novelo LID`. Do jogador: `pergunta`, `olha`, `acusa`, `toca`, `cala`, `solta`, `compra`, `papel`, `recebe`, `entre`, `repara PID [N]` (N quando o ato já foi feito), `favor`, `cobra`, `perdoa`, `mestre`, `tregua`, `sonda`, `bocas`, `versao`. O jogador nunca digita nada: escolhe a letra, e o Mestre roda.
| Ponto (`ganchos.py`) | O que faz |
|---|---|
| `gente.ver` | a alma, o vínculo e o relógio da traição, em até 3 linhas |
| `fala.conta` | `(n, texto)`: "você promete o que ela quer", "aperta onde dói", "usa o que sabe", "há uma farpa entre vocês" (−4), "a carta" ou "a apresentação" (+6). Nunca diz o segredo; o mesmo número na conta e na rolagem |
| `fala.depois` | escreve a página, a promessa e o preço; conta a conversa do dia |
| `ficha.gente` | `F['teme']` (só os L), `F['venceu']` (o medo já vencido), `F['para_tras']`, `F['irmao']` |
| `luta.fixo` coragem | −4 medo, +2 vencido, +4 `para_tras` com aliado caído, −2 `largou` |
| `luta.dano`, `luta.cai` | anota o golpe de arma; o irmão na frente (`luta.golpeou` e `luta.errou` apagam a nota) |
| `luta.volta` | morto com laço: −5 `matou X` (se o motor ainda não pôs); fugiu e deixou caído um dos seus: −4 `me largou no perigo`; a quem o caído deve a vida: `grato` 3; quem está em `S['poupou']`: porta `poupado` (e no `vencido`, da 11) |
| `morte` | o segredo ao espelho, a dívida ao parente, o que o amigo deixa |
| `heranca` | o herdeiro recebe papéis, promessas, gratidão e farpas com p −1; os irmãos de escolha, como do peito |
| `peca.vendida`, virada | testam `peca:C` |
| `peca.feito` | a peça que matou: guarda em `mundo.oculto['alma/arma/IID']` quem morreu |
| `missao.trama` | `('alma', {'k','t'})`, o motivo de quem pede; `('boca', pid)`, quem contou torto |
| `missao.fim` | o pedido refeito tira `esperou` |
| `noticia.diz` | a boca |
| módulo | `virada`, `mesa`, `so_mestre` (vazio), `efeitos_entrada`; primeira linha `if not G.vale(E): return` |

Linhas em arquivos de hoje: `gente.py` (`afeto_ef`, `_semana_peso` em dois pontos, `_trai`, `_inimigo_age`, `_q_conta`), `noticias.py` (`nova(f=)`, `chegadas`, `mesa` para enxugar), `tabelas_lacos.py` (`CORTE_IDADE = 20`). Nenhum ponto novo.
**O que as outras áreas leem:** `alma.de(E,pid)` → `{quer, teme, nunca, fala: {k,t}, segredo: {k,t,com,sabe:[pids],peso,familia}, deve: {a,o_que,k}, guarda: [..]}` (sem marca, `{}`) · `alma.motivo(E,pid)` uma frase sem segredo: por que pede · `alma.alavanca` · `alma.choque` · `alma.novelos(E,lid)` · `alma.pedido(E,q,m)` a frase própria do pedido de confiança (a 15 a chama em `classe._missao_frase`; dois abertos nunca dizem a mesma coisa).
**O que as outras áreas escrevem** (cada uma devolve os efeitos para o evento de quem chama; sem alma ou sem marco, `[]`, e aí quem chama usa `gente.lembra`): `alma.farpa_ef(E, pid, k, p=3, quem=None)` já leva a memória −p (quem chama não soma outra, e `_colhe` pula a farpa nascida no dia) · `alma.grato_ef(E, pid, n, o_que)` · `alma.paga_ef(E, pid)` a paga do desejo dela · `alma.sabe_ef(E, pid, quem)` `quem` passa a saber o segredo · `alma.novelo_ef(E, lid, n)` anda ±1 · `alma.porta_ef(E, pid, porta)` abre a trégua · `alma.visto_ef(E, pid)` a visita conta como ter visto. Todas aceitam `ja=()`, como `noticias.nova`: a segunda no mesmo evento parte do dict da primeira. Ninguém grava `marca.alma` nem `marca.vinculo` por fora.
## 8. AS LIGAÇÕES
**Dá:** à 15, os novelos, o motivo, o mandante e quem contou torto · à 16, o sonho do aprendiz (`passar`, `obra`, `oficina`, `nao_quer`), o sócio, o mestre velho, a peça que volta como farpa · à 11, o medo, o limite `matar` (o inimigo dele se rende), o irmão na frente · à 12, os fugidos, os papéis comprados, a testemunha, o boato plantado · à 13, o lugar do `achado` · à 5 e à 6, por que alguém quer aquela peça (`capa`) · à 1, um nome para quem o mundo dá por sumido.
**Recebe:** da 12, costume e lei (`tabelas_reinos.REINO_CALA`: o segredo que lá não é vergonha pesa 0 na gente de lá; a lista é da 12, aqui só se lê), a audiência, o preço de sangue, **Ler o Muro** (prova contra `preso_na_divida`) e a **Jura de linho** (promessa que não vira farpa, porque se cobra sozinha) · da 16, a fama da marca (`fama:`) e o imitador · da 13 e da 1, o que `trilha` e `olho_sem_paga` abrem · da 3, a espécie do medo e da `fera` · da 5 e da 6, a peça que se vê em você (a boca `bancada` a cita). O que ainda não existir, `try/import` que cala.
## 9. TRÊS CENAS
1. **O papel na mesa.** O ferreiro de uma aldeia já perdeu a casa no papel e não sabe que você sabe. Com 50 de prata você compra a dívida. Rasga, e fica sem metal para a encomenda; usa, e tem um ajudante que o odeia; cala, e no inverno a bigorna dele é de outro.
2. **O cinto do pai.** Seu companheiro vendeu o cinto. Quinze dias depois, paga a rodada em moeda nova. Perguntar pode ferir um inocente; mandar uma criança segui-lo pode ferir a criança; contar a ele uma mentira pequena e esperar para ver quem a repete é ficar um pouco parecido com quem o comprou.
3. **A bota limpa.** O guarda diz que foi gente de fora. A menina diz que o homem tinha a bota limpa. Amanhã enforcam um forasteiro. Uma terceira boca custa um bloco, o sacerdote pode chamar alguém ao altar, e o nome que vai sair é de um freguês seu.
## 10. A ENTRADA NO SAVE (Dia 432)
`efeitos_entrada(E)`, sem prata, sem gente nova, sem `eu_3` em `quem`, sem tocar na ficha do personagem: (a) um evento `mestre`, `(segredo do Mestre)` no texto, com as almas dos 214 (~28 KB, uma vez) e as `FIXAS`; (b) as memórias de −3 ou pior sobre o personagem viram farpas (hoje cinco pessoas: três `esperou`, duas `mao_armada`; ele já lê essas memórias na MESA), e o rancor só sobe ao piso, 24, onde já está; (c) "devo-lhe a vida", "me achou no mato" e "não quis prata" viram `grato`, e a que já teria azedado conta a partir de hoje; (d) `contos` vazio; notícia velha pelo leitor de molde. Rival, traição, prova de amor e novelo na rua não nascem na entrada.
**Os dois pedidos iguais** deixam de ser iguais só na leitura (`marca.missoes` não se regrava; tipo, prazo e paga ficam). **Constança:** "guardar uma caixinha de benzer, fechada, e não abrir nem se ela mesma pedir antes da hora". **Eulália:** "não dizer a ninguém, nem à família, que manda carta a Coval do Vento".
**Aos poucos:** nada de fila própria. Cada passo abaixo espera o seu dia (contado da entrada, o mais cedo) e a vez: `fila.vez(E, 'alma')`, com `fila.marca_ef(E, 'alma', k)` no evento, ou `espera_ef`; um por vez, nesta ordem (o do dia 0 não ocupa a fila): dia 0, as bocas nas notícias e o jeito de falar de quem conversar · dia 3, um sinal em alguém do lugar dele · dia 7, a primeira farpa, com quem estiver perto · dia 14, o primeiro novelo pode ir à rua · dia 21, a primeira gratidão que vem pagar · dia 28, o rival mede · dia 60, pode abrir o relógio da traição. `toca` só aparece depois do primeiro desejo lido; comprar papel, quando alguém oferece um.
## 11. A PROVA MEDE
1. **As listas:** chaves únicas, número de campos, todo alvo de `vira`, `choca`, POR CAUSA e NOVELOS existe, toda linha tem dono possível; as listas somam 36, 24, 20, 40, 24, 12 e 10.
2. **Não repetir,** em 20 sementes: ninguém passa de 2 no mesmo lugar; até 8 desejos repetidos na capital, 3 em cidade, 0 em vila e aldeia; trio único no mundo; um novelo ou mais em todo lugar com 5 vivos. Batizar duas vezes dá o mesmo; nascer alguém não muda os outros.
3. **A lei dos vinte:** nenhuma linha de amor com menor de 20, de lado nenhum; criança só com C.
4. **Força** (`luta.duelos(..., var=True)`): medo ativo, até −3 pontos de vitória, e 0 com líder ao lado; irmão na frente, em 2 contra 2, até +6 (o teto de uma peça Rara), e abaixo de +2 se o inimigo prende primeiro. Nada aqui dá dano nem defesa.
5. **Farpa:** 60 de prata não furam o piso; o certo tira em um ato; três erros fecham; na mesma pessoa, a segunda nasce com p 5. **Promessa, pavio, palpite errado, papel comprado, trégua e cada um dos 7 motivos,** do começo ao fim.
6. **Um ano sem o jogador agir:** 0 a 1 traição, nunca com menos de dois sinais vistos; 4 a 8 trocos; 4 a 6 vazamentos; até 26 pedidos na caixa; prata do mundo constante (`etapa310._prata`).
7. **Notícia:** a mesma `nid` no mesmo lugar sai sempre igual; em 90 dias, nenhuma frase inteira repetida na MESA; toda `janela` certa; duas bocas acertam o campo confirmado sempre.
8. **Peso:** virada até +0,02 s e +2 KB por dia; MESA até 250 bytes. A conta mostrada é igual à rolada, com `toca` e com farpa.
9. **Silêncio** sem o marco: `gente`, `noticias`, peso e porta saem iguais. Nenhum segredo acima de `## SÓ O MESTRE`; os dois pedidos abertos, com frases diferentes.
**No próprio `alma.py`:** `caderno.CAPITULOS.append(('gente', 'AS PESSOAS'))` (sem contar quantas faltam).
**Para depois:** alma de bicho manso; segredo de casa inteira; carta forjada pelo jogador; correspondência longa; segundo rival; escola de rivais; órfão criado que vira herdeiro jogável; alma que muda com a fase da vida.
