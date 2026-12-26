"""tabelas_alma.py — MOTOR 10, A ETAPA DA VARIEDADE, ÁREA 14: OS MOLDES DA ALMA (o desenho: projeto/etapa_variedade/areas/14_gente.md, seções 2 e 3; o código: alma.py).
JOGADOR: aqui estão os moldes (o que alguém PODE esconder). Quem quer descobrir na mesa não lê. Quem tem o quê não está aqui: mora na marca de cada pessoa e no arquivo do Mestre.

AS CINCO PERGUNTAS (o DESENHO, seção 0)
1. O que faz o jogador agir diferente? Antes de pedir, ele escolhe entre prometer o que a pessoa quer (+4), apertar onde ela teme (+5, só no duro), usar o que ela esconde (+6) ou calar; e lê
   quem é quem antes de escolher com quem lutar (o medo tira 4 da coragem; o limite de quem não deixa ninguém para trás soma 4).
2. Quando é ruim, e qual a resposta? A promessa vence e vira farpa. O medo apertado ensina a pessoa a apertar de volta; um líder de pé ao lado o anula, e vencido ele vira força. O segredo usado
   duas vezes acende um pavio; contar ele mesmo o desarma. O papel comprado três vezes faz de você o credor da praça. O palpite errado tranca a pessoa por 28 dias.
3. Quem mais quer, e o mundo usa? As almas andam sozinhas, os desejos chocam, o inimigo e a casa usam a mesma alavanca (alma.alavanca), o medo vale para o companheiro e para o chefe do bando.
4. Combina ou briga com quê? O medo entra na coragem da luta; a peça feita cumpre o desejo `capa`; o morto do save dá segredo e sepultura; a frente dá muralha e lucro; o limite cruza com o pedido.
5. Que história conta? A de cada pessoa em três frases (o que quer, o que teme, o que esconde), e, em toda cidade, três pessoas presas umas nas outras (os novelos).

COMO SE LÊ: um registro por linha, campos por ` | `. O campo "quem" é o portão: as letras do papel e, depois do `;`, as condições (valem todas). O alvo é um código (alma._alvos)."""

_DESEJOS = '''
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
muralha | G N T | frente | que o lugar esteja de pé no fim disto: {alvo} | barra | testemunha | partir | lucro largar
lucro | M S;rico | frente | vender tudo o que estocou antes que isto acabe: {alvo} | deixa | fiado | dever_nada | muralha mesa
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
'''      # chave | quem | alvo | quer... | cumpre | paga | se perde, vira | choca com

_MEDOS = '''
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
'''      # chave | quem | teme... | o gatilho | fora da luta | L = vale na luta | vence quando

_LIMITES = '''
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
'''      # chave | quem | nunca... | a exceção | com o que se pode contar

_SEGREDOS = '''
filho_fora | sangue | *;filho;20 | perto;20 | S | 3 | {filho} é de {com}, e quem o criou não sabe | a mesma marca na orelha | rompe conj; laco com-filho; noticia
trocado | sangue | *;casa | saber | S | 3 | foi trocado no berço: não é da casa cujo nome usa, e {com} estava lá | o caderno da parteira | fama-5; cair casa; noticia
irmao | sangue | *;20 | perto | I | 2 | {com} é do mesmo pai, e só um dos dois sabe | uma carta com o mesmo sinete | laco:irmao; com+2
pai_vivo | sangue | A O G S | - | - | 2 | o pai que diz morto anda na estrada, do lado errado | a carta que chega por estação | guarda pergunta; fama-3
abrigo | sangue | *;conj | conj | S | 2 | o casamento é só papel e teto: um deu ao outro casa e nome para um credor não o levar | duas camas em duas casas | noticia; credor volta
caixa | prata | N F S M | perto | D | 2 | tira da caixa comum e repõe antes da conta, e {com} faz a conta | a página refeita com outra tinta | prata:40; fama-5; guarda
enterrado | prata | T S F;rico | - | - | 1 | tem um pote enterrado, e chora pobreza | terra fofa onde nada nasce | preco; ladrao
balanca | prata | M O | perto | I | 2 | a balança dele mente um décimo, e {com} é quem mais perde | um peso oco | prata:20; fama-5; com-4
jogo | prata | *;20 | rico | S | 2 | perdeu no dado o que era da família, para {com} | um papel com três cruzes | parentes-3; noticia
assina | prata | O S | perto | I | 3 | põe o nome de {com} em obra que é dele: vende melhor | o defeito igual em duas peças | com-5; fama-8; noticia
semente | prata | M N T | - | - | 3 | vendeu o que o lugar guardava para o ano ruim | o celeiro cheio de palha por baixo | noticia; lugar-2; fome sobe
de_noite | prata | M S G T | perto | S | 2 | passa carga sem taxa, e {com} abre a cancela | rodas embrulhadas em pano | guarda; com foge
deixou | morte | * | do_morto | I | 3 | ouviu {morto} chamar e não abriu a porta | uma tranca trocada no dia seguinte | com-5; noticia
matou | morte | A G T S;20 | do_morto | I | 3 | {morto} não morreu do que dizem: foi a mão dele | a coisa do morto que nunca vendeu | com-5; foge; guarda
pediu | morte | F G A | do_morto | D | 2 | {morto} pediu, e ele fez, e foi piedade | o frasco vazio, guardado | com-4|afeto
heroi | morte | A G N;fama | perto | S | 2 | o feito que cantam dele foi de {com} | a cicatriz no corpo errado | fama troca; noticia
posto | morte | G A | do_morto | D | 3 | largou o posto naquela noite, e {morto} ficou | o turno riscado no livro da guarda | com-5; fama-5; perde papel
dose | morte | F O | do_morto | I | 3 | a febre que levou {morto} foi a dose errada | a receita corrigida depois | com-5; fama-5; some 28
ama | coracao | *;so;20 | perto;conj;20 | I | 2 | gosta de quem tem casa e promessa: {com} | um lenço que não é seu | com+2|metade; noticia
cartas | coracao | S F;20 | perto;20 | I | 1 | as cartas que {com} guarda não são de quem as assina | a mesma letra num recibo | com-3|afeto
inveja | coracao | * | perto | D | 2 | foi ele quem empurrou {com} para baixo, e os dois são amigos desde então | a data que não bate | com-5; rompe amigo
nao_quer | coracao | O;apr | mestre | I | 1 | detesta o ofício, e {com} já o chama de herdeiro | as mãos sem calo onde devia haver | com-2; vira partir
descrente | coracao | F | - | - | 2 | deixou de crer há anos, e continua benzendo | reza decorada com um erro que não corrige | fama-3; metade+1
anota | coracao | M S G F | perto | I | 3 | escreve o que {com} faz e manda para longe | cinza de papel, toda lua | com-5; noticia; destino
outro_nome | nome | A F S;semcasa | perto | D | 2 | não se chama assim, e {com} já o viu com o outro nome | demora a virar quando chamam | alcunha some; medo cobranca acorda
do_bando | nome | A G S;20 | - | - | 2 | andou dois invernos com um bando, e não foi preso | sabe por onde não passar | guarda; fama-3; bando lembra
comprado | nome | N G | rico | S | 2 | o cargo foi comprado, com a prata de {com} | a escritura com data de feira | fama-5; cargo vira alvo
fugido | nome | A T O;semcasa | - | - | 3 | fugiu de um contrato, em terra de fora: ainda tem dono no papel | uma marca queimada no pulso | cobrador
nao_le | nome | N G M T | perto | D | 1 | não lê, e assina o que lhe dão; {com} já reparou | o papel de cabeça para baixo | fama-1; enganado
vista | nome | O G T;35 | perto | D | 2 | está perdendo a vista, e {com} acha que é cansaço | erra a brasa por um dedo | perde encomendas 91; rompe apr
dom | nome | T G M O | - | - | 2 | na Noite da Maré acordou sabendo mais do que contou | a água do balde treme quando ele cochila | disputa; fama-1
penhor | lei | T O M;casa | rico | S | 3 | assinou sem entender, e a casa já é de {com} no papel | o papel, na mão do outro | casa muda; noticia
calou | lei | * | perto | S | 3 | viu {com} fazer o que não devia e disse que não viu | a hora que ele errou no depoimento | com foge; guarda
denuncia | lei | * | perto | I | 3 | o papel sem nome que derrubou {com} é da letra dele | a letra | com-5; limpa com
peca_alheia | lei | O S A M | - | - | 2 | tem em casa uma peça que não é dele, e alguém procura | o prego vazio e o pano lavado | dono vem; guarda
rota | lei | M G S | - | - | 3 | diz ao bando quem passa, com quê e quando | paga a rodada nos dias de assalto | guarda; foge; bando-2
achado | lei | T S | - | - | 2 | achou uma coisa no mato e não contou a ninguém | barro de uma cor que não é daqui | lugar sabido
viu | lei | C | peso3 | S | 2 | viu {com} fazer uma coisa, e prometeu calar | desenha a mesma cena | pista com; com-3
celeiro | coracao | C | - | - | 1 | esconde alguém ou algum bicho no celeiro, e leva comida | pão que some | aparece
'''      # chave | família | quem | com | o outro sabe? (S sabe, D desconfia, I ignora) | peso | esconde que... | a prova | se sai

_FALAS = '''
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
da_terra | *;estrangeiro | põe palavra da terra dele e não traduz | "Isso é *korrun*. Na sua língua não tem." | fala só a língua comum
insulta | * | ofende quem estima | "Entra, traste, que a sopa esfria." | é educado
repete | G O A C | repete o fim do que ouviu | "Até o Dia 470. Quatro, sete, zero." | não repete
'''      # chave | quem | como fala | a frase de todo dia | quando mente

_DIVIDAS = '''
prata | *;20 | rico | {n} de prata | paga; ou alguém compra o papel
aluguel | T O M;pobre | cargo | três luas de casa | paga, ou sai
enterro | *;morto | f_do_lugar | a cova de {morto} | prata 12, ou trabalho
remedio | *;pobre | f_do_lugar | a poção que salvou {parente} | erva ou companhia no mato
semente | T | perto | dois sacos, da seca passada | na colheita, em dobro
aposta | A G S;20 | perto | o que apostou bêbado, e todo mundo ouviu | cumpre, ou vira riso
vida | A G T | perto | a vida, e o outro nunca cobrou | uma vida; não se compra
nome | * | cargo | uma palavra dada por ele na hora ruim | depor a favor; não se compra
silencio | *C | do_segredo | o silêncio do outro | calar também: cai um, caem dois
oficio | O F | mestre_oficio | tudo o que sabe | passar adiante
ofensa | * | rixa | um pedido de desculpa, em público | pedir; ninguém compra
berco | C O S | perto | o teto e o prato que lhe deram em pequeno | cuidar do outro quando ficar velho
'''      # chave | quem | a quem | deve... | como acaba

def _le(t): return [[c.strip() for c in l.split(' | ')] for l in t.strip().splitlines()]


DESEJOS = {l[0]: dict(quem=l[1], alvo=l[2], t=l[3], cumpre=l[4], paga=l[5], vira=l[6], choca=[] if l[7] == '-' else l[7].split()) for l in _le(_DESEJOS)}
MEDOS = {l[0]: dict(quem=l[1], t=l[2], gatilho=l[3], fora=l[4], luta=l[5] == 'L', vence=l[6]) for l in _le(_MEDOS)}
LIMITES = {l[0]: dict(quem=l[1], t=l[2], menos=l[3], conta=l[4]) for l in _le(_LIMITES)}


def segredo_de(l): return dict(familia=l[1], quem=l[2], com=l[3], sabe=l[4], peso=int(l[5]), t=l[6], prova=l[7], sai=[x.strip() for x in l[8].split(';')])


SEGREDOS = {l[0]: segredo_de(l) for l in _le(_SEGREDOS)}      # o quadragésimo mora no arquivo do Mestre (alma.segredos junta os dois)
FALAS = {l[0]: dict(quem=l[1], t=l[2], frase=l[3], mente=l[4]) for l in _le(_FALAS)}
DIVIDAS = {l[0]: dict(quem=l[1], a=l[2], t=l[3], fim=l[4]) for l in _le(_DIVIDAS)}

# O PORTÃO: a letra → os papéis. `*` todo adulto; `*C` todos; C criança (o papel, ou menos de 14 anos)
PAPEIS = dict(A=('aventureiro',), G=('guarda', 'capitão'), O=('ferreiro', 'coureiro', 'alquimista', 'encantador', 'aprendiz'), M=('mercador', 'taverneiro', 'barqueiro'),
              T=('lavrador', 'caçador', 'mineiro', 'lenhador', 'pescador'), F=('curandeiro', 'sacerdote', 'benzedeira', 'bruxa', 'druida', 'mago'),
              N=('senhor', 'nobre', 'mestre de guilda'), S=('ladino', 'bardo', 'escriba', 'ancião'))
CRIANCA = 14; AMOR = 20; PAPEL_DIF = 18      # menos de 14: criança. Nada de amor abaixo de 20, dos dois lados. Casal com 18 anos ou mais de diferença: casamento de papel e teto
IDADE_FALTA = 30            # a idade de quem o save não diz

# O MEDO QUE PRECISA DE ALVO (o texto cita alguém): a chave → o código do alvo
MEDO_ALVO = dict(bicho='bicho', sangue_meu='parente', vazia='parente', esquecer='querido')

# POR CAUSA: o segredo que saiu puxa estes limites e medos (×4); um em cinco é ao contrário (o peso vira zero)
CAUSA = dict(matou=('matar', 'gostar'), deixou=('hospede', 'sonho'), posto=('para_tras', 'escuro'), dose=('sem_pedir', 'esquecer'), do_bando=('de_pobre', 'farda'), semente=('pao', 'fome'),
             fugido=('joelho', 'cobranca'), assina=('mal_feito', 'grandes'), penhor=('viuva', 'vazia'), denuncia=('nomes', 'riso'), trocado=('casa', 'vazia'), heroi=('costas', 'multidao'),
             vista=('mal_feito', 'inutil'), descrente=('altar', 'mortos'), pai_vivo=('palavra', 'sangue_meu'), caixa=('palavra', 'farda'))
CAUSA_VEZES = 4; CAUSA_CONTRA = 5; HISTORIA_VEZES = 3; GANANCIA_VEZES = 6

# a família do querer do companheiro (gente.ganancia) → os desejos dela
GANANCIA = {'prata': ('terra', 'mesa', 'oficina', 'dever_nada'), 'fama': ('cancao', 'nome_casa', 'cargo'), 'peça': ('capa', 'obra'), 'vingança': ('cair', 'fera', 'saber_morte'), 'casa': ('volta', 'quieto', 'casa_cheia')}
HISTORIA = dict(morto=('sepultura', 'saber_morte', 'deixou', 'matou', 'pediu', 'posto', 'dose', 'enterro'), falta=('fome', 'semente', 'mesa'), frente=('muralha', 'lucro'), pobre=('terra', 'penhor', 'nome_casa'))
DE_AMOR = ('amor_mudo', 'livre', 'casa_cheia', 'ama', 'cartas', 'filho_fora')      # quem está num casamento de papel fica fora destas

# O SINAL diz a família, nunca o segredo. Um em cinco mente: dá a família do MEDO
FAMILIAS = dict(sangue='sangue', prata='prata', morte='morte', coracao='coração', nome='nome', lei='lei')
SINAL = dict(sangue=('demora diante de criança', 'corrige a data de um nascimento'), prata=('conta duas vezes na frente dos outros', 'muda de banca quando alguém chega'),
             morte=('dorme com luz', 'acende vela em dia que não é de ninguém'), coracao=('queima papel', 'sabe a hora em que alguém passa'), nome=('demora a virar quando chamam', 'puxa a manga para baixo'),
             lei=('pergunta quem mais sabe antes de perguntar o quê', 'tem duas trancas e nada a roubar'))
SINAL_MEDO = {k: f for f, ks in dict(sangue=('sangue_meu', 'vazia'), prata=('fome', 'inutil'), morte=('mortos', 'sonho', 'sangue', 'febre', 'fogo', 'gostar'), coracao=('riso', 'so', 'multidao', 'bicho'),
              nome=('cobranca', 'grandes', 'esquecer', 'magia'), lei=('farda', 'escuro', 'fechado', 'trovao', 'agua', 'altura')).items() for k in ks}
SINAL_MENTE = 5

# OS NOVELOS: três pessoas do mesmo lugar presas umas nas outras. Cada papel: {parte: (chave, a quem)}; a quem = A, B, C ou None. `rua`: o que se vê de fora. `terceiro`: o caminho que custa a você
_N = lambda a, b, c, rua, terceiro: dict(A=a, B=b, C=c, rua=rua, terceiro=terceiro)
NOVELOS = dict(
    porta_fechada=_N(dict(q=('saber_morte', None)), dict(s=('deixou', 'A')), dict(m=('sonho', None)), '{A} pergunta de porta em porta, e {B} troca de calçada',
                     'levar {B} à cova e ficar ao lado enquanto conta: 2 blocos, e {A} lembra que você já sabia (−1)'),
    duas_mesas=_N(dict(s=('filho_fora', 'B')), dict(q=('casa_cheia', None)), dict(m=('vazia', None)), '{B} dá presente demais ao filho dos outros',
                  '{B} vira padrinho e não diz nada: você carrega o segredo, e um dia a criança pergunta a você'),
    o_papel=_N(dict(s=('penhor', 'B')), dict(n=('viuva', None)), dict(q=('verdade', None)), '{B} mede a casa de {A} com os olhos', 'comprar o papel antes que {C} o leia na praça'),
    a_cadeira=_N(dict(q=('cargo', 'B')), dict(s=('caixa', 'A')), dict(d=('vida', 'B')), 'falta prata na conta, e ninguém pergunta', 'repor a falta da sua bolsa (até 40), e {B} fica devendo a você e não a {C}'),
    a_marca=_N(dict(s=('assina', 'B')), dict(q=('obra', None)), dict(s=('peca_alheia', None)), 'duas peças iguais na praça, e um defeito só', 'os dois nomes na mesma peça, feita na sua bancada: 6 blocos'),
    mestre_cego=_N(dict(q=('ultimo', None), s=('vista', 'B')), dict(q=('passar', 'A')), dict(d=('oficio', 'A')), '{A} deixa {B} acender o fogo, e reclama do fogo',
                   'ser os olhos de {A} por uma obra inteira, e deixar que {B} veja: {B} aprende, e {A} não perdoa logo (−2)'),
    a_dose=_N(dict(s=('dose', 'B')), dict(q=('de_pe', None)), dict(s=('descrente', None)), '{A} não aceita paga daquela casa', '{C} conta primeiro, no altar: perde o santuário por 91 dias, e você perde a cura dali'),
    o_muro=_N(dict(q=('muralha', None)), dict(q=('lucro', None)), dict(s=('rota', None)), 'sobem o preço da pedra na semana do ataque', 'comprar o estoque de {B} ao preço dele, e pôr no muro'),
    as_cartas=_N(dict(s=('cartas', 'B')), dict(q=('amor_mudo', 'C')), dict(q=('partir', None)), '{B} relê na taverna, em voz alta, a carta errada', 'ajudar {C} a ir, com {B} sabendo por quem: um cavalo, ou 4 blocos de estrada'),
    o_perdao=_N(dict(s=('denuncia', 'B')), dict(q=('perdao', 'A')), dict(s=('calou', 'A')), '{B} pede desculpa de uma coisa que não fez', 'pôr a letra de {A} diante de {A}, a sós: confessa, e passa a temer você (−2)'))
NOVELO_TROCA = {('a_dose', 'B', 'q'): ('sepultura',)}      # a mesma ponta com outra linha
NOVELO_MIN = 5; NOVELO_CADA = 10; NOVELO_SOBE = 91; NOVELO_FECHA = 28; NOVELO_PASSOS = ('', 'fala', 'prejuízo', 'sangue'); NOVELO_PREJUIZO = (5, 15); NOVELO_PORTA = 7
PRECO_REMEDIO = 10; FOME_SOBE = 126      # o remédio comprado para quem não anda; a frente de falta anda na próxima vez que rolar

# OS NÚMEROS
MEDO_CORAGEM = -4; VENCEU_CORAGEM = 2; PARA_TRAS_CORAGEM = 4; AMIGO_CASAS = 2
PEDE = dict(quer='pequeno', nunca='pequeno', deve='medio', teme='medio', esconde='absurdo', voz='medio'); PERG_BLOCO = ('voz', 'esconde')      # o degrau de cada pergunta de alma; as que gastam 1 bloco
OLHA_CD = 24; OLHA_PESO = 2; VOZ_AVISA = 0.25; ACUSA_ERRO = -3; TRANCA = 28; PISTAS = ('sinal', 'voz', 'prova')
TOCA = dict(quer=4, teme=5, esconde=6); FALA_TETO = 6; PROMESSA = 28; PROMESSA_FOLGA = 7; PROMESSA_FURA = -3; APERTA = -2; APERTA_RANCOR = 30
USA_1 = -2; PAVIO = 0.25; PAVIO_FAMA = -2; CALA_DIAS = 28; CALA_PAGAS = 3; NEGA = 28; SOLTA = -5; SOLTA_SABE = {0: 0.4, 1: 0.4, 2: 0.6, 3: 0.8}      # CALA_PAGAS: quantos segredos calados rendem outro segredo nos mesmos CALA_DIAS; NEGA: os dias em que quem disse não ao segredo não ouve outra vez a pergunta
DIVIDA_N = (15, 80); COMPRA = ('prata', 'aluguel', 'enterro'); COMPRA_PARTE = 0.8; DIVIDA_VALOR = dict(aluguel=30, enterro=12); PARCELAS = 4; USA_PAPEL = -2; RASGA = 3; CREDOR = 3; CREDOR_PESO = -1
CRUZA_VISTO = -3; PAGA_COFRE = 91; PAGA_FIADO = (60, 28); PAGA_PORTA = 6; TESTEMUNHAS = 3
GUARDA_PESO = -3; VEM_DIAS = 28; VEM_PRATA = (15, 60); PRECO_PARTE = 0.10; ENCOMENDA_PARTE = 0.20; ENGANADO = 10; FOGE_SALTOS = 2; ENTREGA = (-5, 2)
CALENDARIO = (('sinal', 3), ('farpa', 7), ('novelo', 14), ('gratidao', 21), ('rival', 28), ('traicao', 60))      # contado da entrada: o mais cedo. A alma abre o sinal e o novelo; os laços, o resto

# o que se diz quando o alvo de uma linha não existe (só nas linhas postas à mão)
FALTA = dict(rico='gente mais rica', perto='alguém daqui', parente='alguém da casa', longe='quem partiu', conj='quem casou consigo', mestre='quem ensina', cargo='quem manda', rixa='quem o feriu', saber='quem sabe', morto='quem morreu',
             bicho='o bicho', frente='o que vem aí', querido='alguém', f_do_lugar='quem cura', do_segredo='quem sabe', mestre_oficio='quem ensinou', do_morto='a família', peso3='alguém grande', filho='a criança')
FALTA['-'] = 'alguém'
# o ofício que faz a paga e a peça do desejo `peca:C` (e o que a tela chama de peça)
PECA_TIPOS = ('arma', 'armadura', 'escudo')
# o gesto de cada degrau, quando a pessoa ainda não é ninguém para o personagem
GESTO_NEUTRO = 'trata você como trata a rua'

# O PEDIDO DE CONFIANÇA dito com a coisa dela (alma.pedido; tipo, prazo e paga são da área das classes). Duas pessoas têm o seu; as outras tiram da lista, e dois pedidos abertos nunca dizem a mesma coisa
PEDIDO_DE = dict(constanca=('segredo', 'guardar uma caixinha de benzer, fechada, e não abrir nem se ela mesma pedir antes da hora'), eulalia=('segredo', 'não dizer a ninguém, nem à família, que manda carta a Coval do Vento'))
PEDIDOS = dict(
    segredo=('guardar uma chave sem dizer de que porta é, e devolvê-la quando a pedirem', 'não contar a ninguém que o viu chorar, e perguntar de novo daqui a uns dias', 'guardar um embrulho de pano que faz barulho de metal, e não abrir',
             'ficar com uma carta que não é para ler, e queimá-la se ninguém vier buscar', 'dizer, se perguntarem, que naquela noite estavam os dois na mesma mesa: e é verdade', 'decorar um nome e uma data, e só repetir quando a hora chegar',
             'guardar metade de uma moeda partida, e entregá-la a quem trouxer a outra', 'não dizer por que comprou duas passagens, quando só vai uma pessoa'),
    recado=('levar um recado de sete palavras, e trazer de volta a cara de quem ouviu', 'dizer a uma pessoa, a sós, que a resposta é não', 'levar um recado que não se escreve, a quem vai fingir que não entendeu', 'avisar uma pessoa de que já se sabe, e não dizer o quê',
            'perguntar por alguém sem dizer quem pergunta', 'levar um pedido de desculpa que o outro talvez não queira'),
    vinganca=('cobrar, sem sangue se der, uma ofensa que só ele ainda lembra', 'fazer alguém devolver o que tomou, e pedir desculpa na frente de gente', 'pôr diante de quem mentiu a pessoa de quem ele mentiu', 'achar quem lhe quebrou a mão, e perguntar por quê'))

# A BUSCA DE QUEM ALGUÉM ESCONDE (o segredo saiu, e vem alguém): o que se diz à porta
VEM = {'credor': 'o credor de {n} achou o caminho', 'cobrador': 'há um homem de fora com o nome de {n} num papel', 'dono': 'quem procura o que {n} guarda chegou perguntando', 'guarda': 'a guarda quer saber o que você sabe de {n}'}
APERTO_PRATA = (10, 25)         # o que pede de volta quem foi apertado onde dói
CONVERSAS_MENTE = 3             # quantas conversas, em dias diferentes, até o jogador poder notar que a pessoa mudou o jeito de falar
PARCELA_VEZES = 8               # semanas sem prata até o papel cobrado valer o que já rendeu, e só
MESA_BYTES = 170      # a linha dos laços e da alma; o resto dos 250 da área é das bocas (boca.mesa_cabe)
