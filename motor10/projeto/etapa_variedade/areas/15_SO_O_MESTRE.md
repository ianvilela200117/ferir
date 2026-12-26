# SÓ O MESTRE · ÁREA 15: a verdade dos casos, a marca, quem paga, as missões abertas e as quedas
O jogador não lê, e ninguém conta: nem em resumo, nem em nome de tarefa, nem em commit. **O save vence tudo o que está aqui**; onde outra área já escreveu a verdade (3, 12, 14, 16), aqui só se costura.
## 0. O que o programador copia (sem comentar)
Treze literais, no bloco `TRAMAS` de `tabelas_segredo.py` (`TRAMAS = dict(ENTRADA=…, TEXTO_PROPRIO=…, …)`): `ENTRADA TEXTO_PROPRIO AGENDA` (§2) · `GATILHOS TEXTOS RUMOS JUNTA` (§4) · `MARCA FINS_MARCA` (§5) · `QUEM_PAGA OFERTA` (§6) · `NAO_CONTA CAPTOR_OCULTO` (§7). As notas de código estão no fim do §4.2 (a linha do `{OF}`), no §4.3 e no §5, logo depois de cada literal. O resto é para o Mestre narrar. Nenhum deles sai em tela, prova impressa ou mensagem de commit.
## 1. Como tudo se liga (uma página)
- **Belogar está sendo comprada em metal.** Quitânia tem pão, papel e cera, e não tem forja (12). A dívida de 949 vence este ano, e a Casa-Mãe quer receber adiantado o que Belogar tem de melhor. Três herdeiros de três erros compram todo o metal de três cidades, cada um achando que é por conta própria. São os inimigos das **três vidas** do jogador: Lesoril (f14, de Ferord), Iria (f16, de Fenrir), Vesanado (f19, de Ferroem). Ele viu o mesmo sinal três vezes. Este é o maior achado da área, e é dele: ninguém conta a ele.
- **Quem recebe o metal dos três** é Nororado Astasal, de Castro do Sal. A veia de sal secou (12) e ele deve dois invernos. Acha que ganha tempo. O metal desce para a Ponte do Fiado de noite, em saco de sal.
- **Acima dele**, Gualter Mealheiro, que cobra; acima, o que assina.
- Cada caso traz um dos cinco detalhes que se repetem (`s`): `lacre` (sempre morno), `no` (o mesmo nó), `tres` (três batidas e um silêncio), `cantiga`, `morna` (água ou pedra quente onde não devia). Os dois primeiros sobem a escada; os três últimos são a serra.
- **Os dois papéis mornos da capital** são contas diferentes do mesmo dono: o das portas (este arquivo, `portas_no_papel`) e o de quem compra casa de ferreiro (16 §9). Quem puser um ao lado do outro ganha o detalhe `lacre`. Não juntar por ele.
- **Não é conspiração:** o come-ferro, a Viúva e a mágoa dos Astolan são só o que são. Dizer isso quando ele perguntar. Um mundo em que tudo é o mesmo vilão fica pequeno.
## 2. A ENTRADA: as missões, os pedidos e as datas
```python
ENTRADA = {   # mid: (motivo, complicação ou None, pessoa do meio, versão)
 'm0233': ('boca_de_outro', None, 'josefa', 0),             # Tisso: 5 de madeira para um berço (Vale do Corvo, até 444)
 'm0229': ('hora_escondida', 'mora_ali', None, 0),          # Nuno: a Cripta dos Miraves (Vale do Corvo, até 454; paga 6)
 'm0228': ('ferro_que_conta', 'ouvido_na_porta', 'bilita', 0),   # o anel que Constança confia, para Bilita (Várzea Brava, até 437)
 'm0231': ('fera_de_casa', None, 'lino', 0),                # Dulce: a surucucu da trilha da água (Coval do Vento, até 442)
}
TEXTO_PROPRIO = {   # o que troca o do motivo, só nestas; `x` junta-se ao do motivo, fim a fim
 'm0233': dict(diz='"Berço, sim. Fica melhor feito em casa. Para quem? Para quem nascer."', rua='Tisso não tem mais ninguém em casa desde Moninho', mao='a medida que ele deu é de berço que caiba atrás de um balcão, e não num quarto'),
 'm0229': dict(diz='"Seis de prata é o que há. E antes da lua cheia, se puder."', rua='o capitão mandou contar os degraus da cripta duas vezes, e não disse o número a ninguém', mao='o ar ali não sobe: desce'),
 'm0228': dict(diz='"Já não é de ninguém daqui. Só entregue na mão dela."', rua='ninguém em Várzea Brava viu Constança noiva, e em Ponte da Cruz ninguém viu Bilita de visita', mao='por dentro do aro há um sinal gravado que não é de noivo: é número de folha, e está morno', v='não é joia, é aviso: quem o recebe sabe o que tem de queimar', ou='o número de dentro vale dinheiro para alguém, e Constança quer ver-se livre dele', vence='Constança manda o anel por outra mão, e ele chega',
               x=dict(oficio=dict(n='raspar o número de dentro'), dono=dict(n='devolver a Constança', coisa='de', de=4, suj=0, conta=None))),
 'm0231': dict(diz='"É uma cobra como as outras. Só não a traga para dentro de casa."', rua='o remédio daquela casa sempre veio de uma cobra viva, e nunca faltou', mao='ela não arma o bote: levanta a cabeça e espera, como quem espera comida'),
}
AGENDA = {   # dia: (o que, chave, nota). É o dia mais cedo; `gente`, `livre`, `caso` e `queda` ainda pedem a vez (fila.vez). Entrada depois do 432: tudo desliza junto, menos 434, 437, 440 e 445, que são do save (já passou, não acontece)
 432: ('gente',  'tibalde',           'pessoa nova: 44 anos, humano, guarda dispensado, em vale_do_corvo, 0 de prata, sem laço; marca.sequela={"pernas": {"d": 380, "arrimo": None}}'),
 434: ('tenta',  'constanca',         'o homem de luva na soleira'),
 437: ('tenta',  'eulalia',           'alguém do sangue dela pergunta'),
 440: ('vence',  'os dois pedidos',   'guardou = feito, com 14 dias para voltar'),
 441: ('livre',  'reescrito',         'papel reescrito passa a poder sair'),
 443: ('gente',  'ludovina',          'pessoa nova: 29 anos, na cela da capital, linha devedora, 0 de prata, até 471'),
 445: ('janela', 'oficina',           'só se a oficina ainda deve: a perda seria no 459. Alguém parou na porta e mediu a janela com a mão, de luva'),
 446: ('caso',   'guerra_de_barriga', 'a notícia já chegou a ele: só a pergunta na tela'),
 453: ('queda',  'mundo',             'a primeira queda da gente do mundo; pode deslizar até 480'),
 486: ('caso',   'ferro_que_falta',   'quando a 3 soltar o come-ferro; as notícias dos Dias 408 e 414, que ele já tem, entram como `viu`'),
 547: ('caso',   'portas_no_papel',   'o outono da Prova do Rei; antes, se ele tiver a página de Quitânia'),
 638: ('caso',   'primeira_neve',     'o inverno'),
}
```
**A ordem de aparecer.** Só a m0233 e a m0229 estão na cidade dele. As outras esperam que ele passe; se vencerem, o `vence` conta sozinho. Antes da obra, conferir que cada uma segue aberta. A espada de Taskar (até o 470), fechada, é a obra que abre a porta da virada 1 da marca. As duas pessoas novas nascem em evento `mestre`, com id livre; nenhuma prata entra no mundo. Nos dois pedidos abertos, a tentação é a da `AGENDA`, e não a dos 60% do prazo.
### 2.1 O que cada missão é
**m0233, o berço de Tisso (a primeira: leve, sem luta).** O taverneiro perdeu Moninho, e a cidade sabe disso. O berço é para Josefa, a bardo (39), que esconde a barriga porque quem canta grávida perde o lugar no salão de Gilela. Se a área 14 deu a Josefa outro segredo, a pessoa é uma viajante sem ficha hospedada nos fundos. *Bom fim:* `bolso` (o berço com três pregos dele) dá a Josefa como boca amiga: ela põe o nome dele numa cantiga, e a cantiga corre. *Mau fim:* `chama`. Não há vilão. Serve para ensinar que perguntar vale.
**m0229, a Cripta (a grande, e a paga é seis moedas).** Nuno sabe que os mortos sobem mais degraus a cada lua, e não diz por ordem: Gilela não quer pânico enquanto as portas da cidade estão penhoradas. As pistas: o número de degraus calado, o ar que desce, e a família que `mora_ali`, na boca da cripta, porque ali não faz frio. O fundo é a Sétima (12). Aqui só cabe o ar que desce, e o jogador pode ler errado (um poço, um túnel de ladrão): é a leitura errada boa. O motivo não fala da Sétima. *Contar* faz o povo exigir as portas, e isso abre o penhor de Gilela. *Calar* com o capitão rende o favor dele, e um passo da frente no escuro. Risco real para um só: o Mestre lê a conta da masmorra antes; Nuno diz "não vá só".
**m0228, o anel (liga ao segredo que ele já guarda).** O papel está em Várzea Brava, onde Constança mora; Bilita, que recebe, mora em **Ponte da Cruz**. O aro é a segunda via do contrato de Constança em Quitânia: o número da folha está por dentro. Bilita a escondeu quando ela fugiu, e o anel quer dizer "me acharam; queime o que tem meu". Não é noivado de ninguém. Quem lê o número e se lembra da caixinha morna junta as duas coisas sozinho: **não dizer**. *Feito:* Bilita queima o que tinha, e Constança perde a única prova de que a dívida já foi paga uma vez (nada se anuncia; `oculto['tramas/anel']='queimado'`). *`fica`:* ele passa a ter a caixa e o número, e o número vale no balcão. *`oficio` (raspar o número):* o anel esfria, e na mesma noite a caixinha esquenta. *`dono`:* devolver a Constança; ela chora, e não explica. O fim bom do contrato continua sendo o da 14, longe daqui.
**m0231, a cobra de Dulce (a da casa).** Lino criava a surucucu numa caixa, para o remédio de picada. Soltou-a quando Dulce veio morar com ele e não dormia; a cobra não foi longe, e ele ainda lhe leva ovo. Dulce descobriu ontem, e pôs o papel sem dizer ao marido. Não há vilão. *Feito:* Lino acha a pele à venda. *`poupa`:* solta longe, no Souto; volta, e nesse ano há remédio em Coval. *`oficio`:* uma gaiola de ferro com tranca, e a chave com Dulce: os dois ficam em paz, e é a primeira coisa que ela lhe agradece. *`conta`:* Lino ri, e depois não ri. A visita põe Ferroem ao lado de Lino, o das cartas (2.2) e da lista (4): se ele perguntar de uma coisa, responde-se **essa**; nunca as três no mesmo dia. **`erva_em_dobro`** não entra aqui; quando sair sorteada, noutro ano, **não narrar método nem medida**, além de "dorme e não acorda".
### 2.2 Os dois pedidos abertos
**A caixinha.** Quem oferece 20 de prata (do estoque do lugar; com a 12, do cofre do leste) para vê-la "só por fora" é um homem educado, de luva, que não entra na forja: fica na soleira e não olha o fogo. Trabalha para o balcão de Quitânia e só quer saber se o lacre está morno. *Mostrar:* em 28 dias a Casa sabe onde está (é a primeira camada do lance da 12). *Recusar:* ele agradece, e deixa a prata assim mesmo na soleira; pegar é aceitar, e ele cobra uma pergunta respondida. *Não dizer nada:* ele sai com a resposta, porque só quem guarda se cala. O melhor é uma mentira boa, dita antes que ele pergunte.
**A carta.** Quem pergunta por Eulália é gente do sangue dela, com preocupação de verdade: ela emagreceu. O outro lado das cartas é Lino, em Coval do Vento. O que há nelas é da 14 (aceito pelo integrador). A cena não pede solução: pede que ele minta à própria família olhando nos olhos, ou não. (A 16 traz a peça dela no 456: quem a visitou por causa da pergunta já viu a forja acesa de noite. Não apontar.)
**As duas vencem no mesmo dia (440).** As duas moram em Várzea Brava, a dias de estrada: ou ele viaja, ou as duas esperam. Os 14 dias de volta existem por isso. Na noite do mesmo 434, sem lua (`fila.lua` 'nova'), Constança pedirá a caixinha **antes**, e não será ela: a luva do homem está suja de terra na manhã seguinte. É cena, e não segundo pedido na caixa; entregar é `contou`.
## 3. A camada de baixo das missões
- `fiador`, `carta_que_prende` e `bolsa_alheia` são, 1 vez em 3, obra do mesmo escrivão: a letra tem o "g" fechado. Três papéis com essa letra, em três cidades, são a pista de que alguém **escreve missões** para achar quem assina. É a mão do Primeiro Credor procurando quem tem bigorna e palavra. O sinal vai na descrição, e nunca se explica antes da terceira. Contador: `oculto['tramas/g']`, 0 a 3; com 3, o degrau 4 de quem paga passa a poder ser juntado sem o nó.
- O papel reescrito é pago por quem pediu, menos nesses três motivos: neles, quem sobe a paga é outro, e o próprio dono do papel estranha.
- O homem que "não erra" em `salva_o_alvo` é sempre o mesmo sem nome até a terceira vez que se fala dele. Depois, é um rival vivo do save (Lourenço ou Vesanado, o que estiver mais perto). Nunca Nynena.
- `quem_foi_antes` usa o morto de verdade, quando o save tiver alguém que largou missão naquele lugar e morreu (ou o morto do gelo da 13).
- `tres_roubos`: o acusado é sempre alguém que ele já viu e de quem não gostou. O castigo errado cai em gente antipática: é o que faz a letra c parecer razoável.
## 4. Os dez casos
### 4.1 Os gatilhos das pistas 2, 3 e 4
```python
GATILHOS = {
 'ferro_que_falta': ('olha:matagal_de_vale_do_corvo', 'mostra:simao|mostra:tome|fim:come-ferro:curar', 'fala:nara|papel:guarda@vale_do_corvo'),
 'portas_no_papel': ('fala:fausto', 'mostra:isabel', 'mostra:hilda|fala:gilela'),
 'setimo_sino': ('fala:zozzo|fala:targo', 'pagina:mat/bronze-da-maré|pagina:mat/chumbo-mudo|olha:charneca_dos_sinos', 'obra:2&essencia:som@penha_das_rosas'),
 'agua_de_ribeira': ('olha:brejo_do_ferro', 'mostra:inacio', 'fala:erorino|fala:zeno'),
 'os_que_subiram': ('mostra:lino|mostra:boskul|mostra:gilelina|mostra:felicia', 'olha:charneca_dos_sinos', 'mostra:isabel|papel:sacerdote@varzea_da_nevoa'),
 'linha_dos_lirios': ('olha:cripta_dos_miraves|olha:varzea_da_nevoa', 'mostra:tomasia|mostra:iraria', 'fim:fiandeira|pagina:reino/r_orvalia'),
 'guerra_de_barriga': ('olha:pedra_verde|lugar:pedra_verde', 'fala:louao|fala:domingas', 'mostra:isabel|fala:valada'),
 'mesma_noite': ('fim:mao-leve|pagina:chefe/mestre-ontem@habito', 'mostra:tome|mostra:simao', 'mostra:isabel|fim:mestre-ontem:aliar'),
 'grito': ('olha:penhascos_das_aguas', 'fala:nynena|fala:olimpia', 'pagina:nuc/serpe|mostra:nynena'),
 'primeira_neve': ('estacao:inverno&olha:penhascos_das_aguas', 'mostra:taskar|mostra:tarvok|mostra:helena', 'mostra:hurdum|fim:rescaldo:curar'),
}
```
### 4.2 A verdade, as suspeitas (a primeira é a certa), as pistas, a virada e o "sem você"
`p` = os quatro textos que vão ao caderno (o primeiro repete o `ouve` público, com a voz da cena); `s` = o detalhe de cada pista, ou `None`. `{OF}` = a oficina da rua de baixo: por `sorte_fixa`, entre as de Vale do Corvo que já fecharam uma Épica; sem nenhuma, a de Simão. **Se a única for a do próprio jogador, é a dele**, e a cena é outra: a culpa é da escória que ele jogou fora. Em `faz`, `OF` é o dono dela; se é o próprio jogador, `laco`, `some` e `farpa` de `OF` calam.
```python
TEXTOS = {
 'ferro_que_falta': dict(
  verdade='um porco-do-mato comeu escória de uma forja onde se fundiu um núcleo às escondidas; a lasca ainda quer. A oficina é {OF}',
  suspeitas=(('coisa','escória','o que jogaram fora de uma oficina'), ('gente','vesanado','o homem que compra o metal'), ('bicho','bando','ladrão de estrada, com carroça')),
  p=('Sumiram as relhas, e depois as dobradiças do estábulo. O ferro novo da loja, ninguém tocou.', 'O esterco ainda está morno, e tem prego roído. Nenhuma pedra de minério: só come o que já passou por fogo.', 'O ferreiro vira a lasca na tenaz e não a devolve logo. "Isto não é escória. Isto ainda quer." Na palma, ela dá três puxões, e para.', 'Há três luas uma forja da rua de baixo acende de madrugada, sem encomenda na tábua.'),
  s=(None,None,'tres',None), virada='A lasca, pendurada num fio, aponta. Ele a segue pela rua até uma porta que conhece.',
  sem_voce=('Batem no homem que compra metal, e não era ele. O bicho desce à praça e come a corrente do poço.', ('opina:vale_do_corvo:-1','preco:ferramenta:vale_do_corvo:1.3:60'))),
 'portas_no_papel': dict(
  verdade='Gilela penhorou as portas da capital para segurar a cadeira até o outono; Fausto guarda o papel para outro. Quando a Cláusula for lida, quem tem o papel tem a rua',
  suspeitas=(('coisa','clausula','uma dívida mais velha que as casas'), ('gente','fausto','Fausto quer ser senhorio'), ('gente','valada','os Astolan compram a cidade por dentro')),
  p=('Um marco de pedra foi enterrado de novo, dois palmos para dentro. A terra em volta é fresca.', 'Fausto não vende a casa vazia por preço nenhum. "Não é minha. Eu só guardo a chave de quem não quer aparecer."', 'O escriba passa o dedo no lacre e tira a mão. "Está morno. Está morno desde que chegou, e chegou na primavera."', 'Hilda tem um anel que não usa. Pergunta quanto pesa uma coroa derretida, e ri antes da resposta.'),
  s=(None,None,'lacre',None), virada='O papel não fala de casas. Fala de "quem tiver a cadeira no dia da leitura", e as portas são só a garantia.',
  sem_voce=('No outono leem um papel na praça. Doze famílias descobrem que moram de favor.', ('opina:vale_do_corvo:-1','desce:4'))),
 'setimo_sino': dict(
  verdade='seis portos afundaram o sétimo em 1141 para matar o fiador e a dívida; o sino de aviso foi embrulhado em chumbo mudo. O da Charneca toca porque foi enterrado sem ninguém dizer o nome dos mortos',
  suspeitas=(('coisa','marulho','um porto de que ninguém fala'), ('bicho','lobisomem','um lobisomem que mexe em sino'), ('gente','targo','o capitão de Penha esconde contrabando')),
  p=('O sino tocou duas vezes, e a terceira foi um uivo.', 'Conta os portos nos dedos, em voz alta, e para no sexto. Recomeça. "Seis. Sempre foram seis." O cordão do sal, que era do avô, tem sete nós de volta dupla, com a ponta escondida.', 'O martelo bate nisto, e não se ouve. É chapa velha: alguém a arrancou de um telhado, com prego e tudo.', 'Quando a peça canta, dois velhos no cais tiram o gorro ao mesmo tempo, e um deles diz um nome de lugar.'),
  s=(None,'no',None,None), virada='Não é um sino perdido. É um porto. E quem o afundou preside a mesa onde se pergunta por ele.',
  sem_voce=('Na noite das luzes, um barco sem lanterna sai para o mar com um velho dentro. Volta vazio, e o sino da Charneca passa a tocar três.', ('pista:os_que_subiram.1','acorda:2'))),
 'agua_de_ribeira': dict(
  verdade='uma grade de anões, posta depois de 980, tapava a nascente ruim. A mina nova de Ribeira puxou o ferro dela para vender. A Mãe-do-Brejo bebe o veneno antes da cidade; a febre vem quando ela falta',
  suspeitas=(('coisa','grade','alguma coisa que tiraram do fundo'), ('bicho','mae-do-brejo','a coisa do brejo estraga a água'), ('gente','erorino','o alquimista despeja o que não serve')),
  p=('A coisa do brejo não morde de manhã. E há febre na rua de baixo.', 'De madrugada ela bebe na nascente, até ficar tonta. Onde bebeu, a água fica limpa meia hora. A água é morna.', 'O ferreiro raspa a ferrugem. "Isto é grade, e é de anão. Repare no rebite: três e um vazio. Vendi umas iguais ao quilo, no ano passado. Vieram da mina."', 'No dia em que ela não veio beber, entraram onze com febre. Está anotado. Ninguém juntou as duas colunas.'),
  s=(None,'morna','tres',None), virada='A cidade vendeu a tampa do poço, e um bicho está bebendo no lugar dela.',
  sem_voce=('Matam a coisa do brejo, com festa. Na semana seguinte a febre sobe a rua.', ('passo:peste:+1','opina:ribeira_da_nevoa:-1'))),
 'os_que_subiram': dict(
  verdade='há uma geração, os velhos de Belogar subiram juntos à Charneca para fazer dormir o que dorme, com a cantiga da mãe dele. Restam poucos. A voz está falhando',
  suspeitas=(('coisa','cantiga','foram cantar para alguma coisa'), ('coisa','peste','a peste levou os velhos'), ('gente','sacerdotes','o santuário os mandou embora')),
  p=('Dois "mais velhos do lugar" que não têm quarenta anos. Perguntados, os dois mudam de assunto com a mesma frase.', 'Tem uma lista de nomes riscada na viga. Um deles é da casa de quem lhe pergunta. "Prometi que ninguém ia atrás."', 'Um círculo sem neve nem mato, e a pedra morna. Pegadas de gente descalça, em roda, muitas vezes por cima das mesmas.', 'É cantiga de ninar, diz quem a copiou. Mas não tem menino nela, e o compasso é de quem respira muito devagar.'),
  s=(None,'cantiga','morna','cantiga'), virada='São nove, de cento e tantos. Cantam por turnos. O mais velho pergunta se ele trouxe alguém.',
  sem_voce=('Uma manhã, em quatro povoados, o mais velho não está na cama. A porta ficou aberta, e o pão, cortado.', ('some:lino:0','some:gilelina:0','acorda:-6'))),
 'linha_dos_lirios': dict(
  verdade='os lírios crescem por cima da raiz de uma torre que bebe magia: a Sétima, cavada em 715, fechada em 721, embaixo da Cripta. O que sobe dela são os mortos da f03',
  suspeitas=(('coisa','setima','alguma coisa cavada, em linha'), ('bicho','necromante','o necromante da Cripta planta-os'), ('gente','valedel','uma maldição dos enterrados ali')),
  p=('Flor opaca num campo onde nem vaga-lume acende. Terra de cemitério, dizem.', 'Vistos do alto, os campos fazem uma linha reta, e a linha entra na Cripta. A parede do fundo tem nove caixões e doze nomes.', 'Põe a mão no chão, que está morno, e a vela dela apaga. "Isto não é maldição. Isto é sede." O sal na soleira é novo todo ano, e ninguém sabe quem põe.', 'O mesmo zumbido, no outro lado do reino, debaixo de outra coisa que alguém teceu para o tapar.'),
  s=(None,None,'morna',None), virada='Não é uma cripta com uma fenda. É um poço, e puseram uma cripta em cima.',
  sem_voce=('Em Várzea, uma benzedeira desmaia no meio da cura. No dia seguinte, os mortos vêm sem que ninguém os chame.', ('passo:f03:+1','acorda:4'))),
 'guerra_de_barriga': dict(
  verdade='Valada já assinou: três sacas por mês, desde a seca. Quem empresta vende ferro aos dois lados. A guerra não é para ganhar a coroa: é a única coisa que a deixam comprar fiado',
  suspeitas=(('coisa','emprestimo','alguém paga esta guerra'), ('gente','valada','ela quer o pão dos outros'), ('gente','gilela','a capital faz a vila passar fome')),
  p=('A senhora que marcha é a da vila que não tem pão.', 'No celeiro de Pedra Verde há três sacas novas, contadas, num canto. Ninguém pode tocar. Há recruta comendo casca.', 'O mercador conta os sacos à noite, em voz baixa. "Entram três. Saem seis lanças. Ninguém compra lança aqui."', 'A assinatura é dela e a letra do resto não é. O lacre está morno, e ela não o deixa sobre a mesa: segura-o, como se fosse mão de gente.'),
  s=(None,None,None,'lacre'), virada='As lanças do inimigo e as da capital vieram na mesma carroça.',
  sem_voce=('A guerra chega ao último passo. Quem ganha herda o papel.', ('passo:f15:+1','desce:4'))),
 'mesma_noite': dict(
  verdade='Vale da Bruma acabou na noite em que alguém fugiu pela porta do poço e não a fechou (1134; a verdade é a da 13). Mestre Ontem parou no pátio para ajudar um moço com um embrulho a carregar o cavalo; por isso não chegou à filha. O moço tem a cara de Vesanado',
  suspeitas=(('gente','fugidos','alguém da vila fugiu, e deixou por onde entrar'), ('gente','mestre-ontem','o necromante matou a vila'), ('bicho','mortos','os mortos vieram do bosque')),
  p=('"Ontem à noite foi igual a anteontem", disse o saqueador, e riu, e parou de rir.', 'Na noite repetida, os de fora só entram depois da terceira badalada, e o portão continua fechado.', 'O embrulho que o moço amarra na sela é pesado para o tamanho, e o nó é de volta dupla, com a ponta escondida. O ferreiro olha o desenho: "Isso é avental de forja. E esse volume é um molde."', 'Vale da Bruma devia oito anos de sal. No livro, a dívida acaba no dia em que a vila acaba.'),
  s=(None,None,'no',None), virada='Ele fica no pátio e vê passar, a um palmo, uma cara que conhece. Oitenta e cinco anos mais nova. Nem um dia mais nova.',
  sem_voce=('A noite já não cabe na ruína. Um pastor da estrada volta para casa três vezes na mesma hora.', ('passo:f03:+1','opina:varzea_da_nevoa:-1'))),
 'grito': dict(
  verdade='o par da Viúva morreu pela mão de Nynena, e o núcleo dele está na peça Rara dela. É público que Nynena a tem; ninguém somou. Ela também tem o Martelo do Lobo',
  suspeitas=(('gente','nynena','alguém leva o par dela na mão'), ('bicho','grifo','os grifos mataram o par'), ('coisa','ninho','roubaram-lhe os ovos')),
  p=('Grita ao pôr do sol, e fica ouvindo.', 'Há dois lugares gastos na pedra, lado a lado. Um tem musgo.', '"Ela ataca quando eu passo", diz, como quem fala do tempo. "Sempre a mim. Deve ser o cheiro."', 'Encostado à peça dela, o pôr do sol dá um puxão. A mão dela fecha sozinha. Ela nunca disse isso a ninguém.'),
  s=(None,None,None,None), virada='A Viúva não caça ninguém. Está respondendo a uma voz que sai do cinto de uma lenda.',
  sem_voce=('Um rival derruba a Viúva, e a taverna canta. Ao pôr do sol, a peça de Nynena ainda puxa, e ninguém responde.', ('laco:nynena:-2','passo:f13:+1'))),
 'primeira_neve': dict(
  verdade='o Rescaldo, filhote, viu a noite em que se forjou o Bordão. É a única testemunha viva fora de Grundar. Curado, diz uma frase, uma vez: "a mãe não estava morta quando a puseram no fogo"',
  suspeitas=(('coisa','testemunho','ele viu alguma coisa que os anões calam'), ('bicho','rescaldo','ele quer o ouro das forjas'), ('gente','taskar','os anões o mandaram para vigiar')),
  p=('Nenhum ferreiro da serra quer apagar a forja.', 'Há um baú aberto ao lado dele, com prata, e ele dorme de costas para o baú. Olha a bigorna. Respira no compasso de uma cantiga.', 'O anão dobra o papel sem o ler até o fim. "Esse não se mata. Esse também não se ouve."', 'Quando se bate no ferro frio, três e um vazio, ele acorda e recua até à parede.'),
  s=(None,'cantiga',None,'tres'), virada='Ele não tem medo do frio. Tem medo do martelo grande.',
  sem_voce=('Caçam-no por conta de um rei. Morreu sem dizer nada, e os anões mandaram flores, que é coisa que anão não faz.', ('acorda:10','passo:f13:+1'))),
}
```
### 4.3 Os 28 rumos e o que junta
`depois` é só do Mestre; a tela diz "e depois: ?". `cedo` = o desconto de quem disse certo.
```python
RUMOS = {
 'ferro_que_falta': [
  dict(k='baixo', tela='levar a lasca à oficina, a sós', pede='fim:come-ferro', cobra='calar; e alguém vai perguntar', cedo='o dono confessa antes de ele falar', faz=('laco:OF:+3','pagina:caso/lasca'), rua='o bicho sumiu, e ninguém soube de quê', depois='o dono volta a fazê-lo em 119 dias, melhor, e lhe conta'),
  dict(k='praca', tela='mostrar a lasca na praça', pede='', cobra='a oficina de alguém fecha 28 dias', cedo='a guarda protege o homem que compra metal, e ele fica devendo', faz=('some:OF:28','opina:vale_do_corvo:+1','farpa:OF:segredo_solto','preco:ferramenta:vale_do_corvo:1.25:28'), rua='foi o ferreiro que contou', depois='os aprendizes da oficina passam à do rival'),
  dict(k='fica', tela='guardar a lasca', pede='fim:come-ferro', cobra='ela quer ferro: 1 de metal por semana', cedo='já sabe como a calar com sal', faz=('pagina:nuc/lasca','acorda:1','peso:metal=0:1:7:17'), rua='', depois='na próxima obra Épica dele, a lasca entra no fogo sozinha: a peça fecha com um defeito a mais e o sinal de fome')],
 'portas_no_papel': [
  dict(k='rasga', tela='mudar os marcos de volta, numa noite, com os donos', pede='fala:fausto', cobra='3 noites, e o cobrador vem em pessoa', cedo='Fausto abre a gaveta', faz=('tarefa:9','opina:vale_do_corvo:+2','desce:4'), rua='amanheceu tudo no lugar, e ninguém viu', depois='Gualter aparece em 28 dias e pergunta o preço de uma dobradiça'),
  dict(k='regencia', tela='dizer a Gilela que ela pode perder com honra', pede='fala:gilela&mostra:hilda', cobra='um voto: Valada conta contra', cedo='Hilda fala primeiro', faz=('laco:gilela:+3','laco:valada:-2','pagina:reino/r_hoje@cadeira'), rua='a senhora mandou calar os tambores', depois='abre a regência (12): a única saída limpa da dívida'),
  dict(k='compra', tela='comprar o papel de uma rua só', pede='mostra:isabel', cobra='160 de prata, a Fausto', cedo='pela metade', faz=('prata:eu:fausto:160','laco:fausto:+2','farpa:gilela:outro_lado'), rua='há uma rua que tem dono de martelo', depois='são sete famílias que lhe devem o teto; escolher o que pedir é a conta')],
 'setimo_sino': [
  dict(k='sino', tela='fundir o sino e tocá-lo em público', pede='obra:3&pagina:mat/bronze-da-maré', so_um='bronze', cobra='a obra; e a Mesa dos portos se parte', cedo='o velho sineiro segura a corda', faz=('acorda:-3','pagina:reino/r_mares@sino'), rua='disseram mil e trezentos nomes, e amanheceu', depois='Quitânia ouve que há um fiador vivo'),
  dict(k='badalo', tela='gastar o bronze no badalo da Charneca', pede='fim:sineiro', so_um='bronze', cobra='o porto continua sem nome', cedo='o homem dorme na mesma noite', faz=('opina:souto_negro:+2','acorda:-1'), rua='a Charneca calou', depois='o velho do porto deixa de o procurar, sem se zangar'),
  dict(k='cala', tela='não contar', pede='', cobra='guardar o segredo de um porto inteiro', cedo='', faz=('laco:targo:+2',), rua='', depois='a Lanterna passa a dever-lhe; e uma vez alguém morre por não saber')],
 'agua_de_ribeira': [
  dict(k='grade', tela='refazer a grade da nascente', pede='fim:mae-do-brejo:curar', cobra='a obra; e a água sobe no nível de baixo da mina: 28 dias sem trabalho', cedo='Inácio devolve o ferro velho', faz=('preco:metal=0:ribeira_da_nevoa:1.3:28','opina:ribeira_da_nevoa:+1'), rua='a febre parou, e a mina também', depois='o ovo choca'),
  dict(k='mina', tela='contar à cidade o que ela vendeu', pede='mostra:inacio', cobra='alguém perde o cargo, e não é o culpado', cedo='as duas colunas do sacerdote calam a praça', faz=('some:erorino:28','laco:inacio:-2','opina:ribeira_da_nevoa:+2'), rua='comeram do dinheiro da tampa', depois='a cidade faz a grade ela mesma, mal; aguenta um ano'),
  dict(k='bolsa', tela='entregar o bicho ao alquimista', pede='fim:mae-do-brejo:matar', cobra='um bicho que não tinha culpa', cedo='', faz=('prata:erorino:eu:60','passo:peste:+1'), rua='o brejo está livre', depois='a febre sobe a rua; o remédio que Erorino vende é feito dela')],
 'os_que_subiram': [
  dict(k='sino', tela='pôr um sino no lugar das vozes', pede='obra:3&pagina:mat/bronze-da-maré', so_um='bronze', cobra='a obra; e três deles descem para morrer em casa', cedo='ensinam-lhe o compasso inteiro', faz=('acorda:-10','opina:varzea_brava:+1','marca:6'), rua='voltaram três velhos, a pé, de mãos dadas', depois='o sino pede quem o puxe, toda noite. Alguém de Souto Negro se oferece'),
  dict(k='gente', tela='deixar que outros subam', pede='mostra:lino', cobra='Lino e Gilelina vão, e não voltam', cedo='vai um só', faz=('some:lino:0','some:gilelina:0','acorda:-6'), rua='saíram antes do sol, com farnel', depois='Dulce fica à porta; ela não o culpa, e é pior'),
  dict(k='chama', tela='trazê-los para baixo', pede='', cobra='o que dorme, dorme pior', cedo='', faz=('acorda:15','opina:castro_real:+1','opina:varzea_brava:+1'), rua='nove famílias puseram mais um prato', depois='a f13 anda um passo na mesma lua')],
 'linha_dos_lirios': [
  dict(k='sela', tela='fechar o poço como fecharam da outra vez', pede='mostra:iraria', cobra='sal, um nome dito em voz alta, e alguém que fica', cedo='basta quem já está lá embaixo', faz=('passo:f03:-3','some:iraria:0','acorda:-2'), rua='o santuário de Várzea ficou com uma cadeira vazia', depois='o sal novo dura uma vida, se alguém o trocar todo ano'),
  dict(k='racha', tela='rachar a parede e deixar sair', pede='olha:cripta_dos_miraves', cobra='feitiço falha 1 em 6 em Várzea por 60 dias', cedo='a cidade é avisada', faz=('passo:f03:-2','acorda:8','torto:varzea_da_nevoa:60','pagina:reino/r_orvalia@torres'), rua='choveu para cima, dizem', depois='a do sul seca um pouco mais'),
  dict(k='carta', tela='avisar quem sabe consertar', pede='pagina:reino/r_orvalia', cobra='um reino ganha motivo para entrar', cedo='vem um só, e desarmado', faz=('passo:f03:-3','opina:varzea_da_nevoa:-1'), rua='uns de roupa clara compraram o cemitério', depois='eles não vieram fechar: vieram ligá-la')],
 'guerra_de_barriga': [
  dict(k='pao', tela='levar pão a Pedra Verde, sem papel', pede='lugar:pedra_verde', cobra='40 dias de comida, de algum celeiro com nome', cedo='Louão ajuda a juntar', faz=('comida:pedra_verde:40','passo:f15:-2','passo:f20:-1','laco:valada:+3'), rua='ela parou para comer', depois='o que emprestava procura outra vila'),
  dict(k='praca', tela='ler o papel na praça de Pedra Verde', pede='mostra:isabel', cobra='Valada cai, e a vila fica sem ninguém', cedo='Domingas lê, e ninguém bate nela', faz=('passo:f15:-3','some:valada:91','opina:pedra_verde:-1','desce:3'), rua='leram o nome de cada um que ia à guerra, e o preço', depois='um bando nasce dos recrutas sem soldo'),
  dict(k='toma', tela='assinar no lugar dela', pede='fala:valada', cobra='a dívida passa a ser dele', cedo='uma saca a menos', faz=('passo:f15:-3','laco:valada:+3','no:gualter_mealheiro:90','desce:4'), rua='o ferreiro pagou a guerra dos outros', depois='é um nó de verdade (12, 7.2): a 7.4 cobra')],
 'mesma_noite': [
  dict(k='abre', tela='abrir a porta que nunca se abriu', pede='fim:mestre-ontem:curar', cobra='a única testemunha acaba com a noite', cedo='antes de acabar, ele aponta o moço', faz=('passo:f03:-1','marca:3'), rua='a ruína está vazia; ouviram uma menina rir', depois='as duas casas de Ermida Verde que descendem de quem fugiu (13) ficam sabendo que ele esteve lá'),
  dict(k='fica', tela='deixar a noite como está, e voltar', pede='fim:mestre-ontem:aliar', cobra='uma noite por mês, e uma menina atrás da porta', cedo='', faz=('marca:3','acorda:1','peso:noite:1:28:13'), rua='', depois='ele responde a uma pergunta por estação. A primeira é sempre a errada')],
 'grito': [
  dict(k='conta', tela='dizer a Nynena o que ela leva', pede='mostra:nynena', cobra='a peça dela, que ele terá de calar com as próprias mãos', cedo='ela já desconfiava, e agradece', faz=('laco:nynena:+3','acorda:-2'), rua='a lenda subiu a serra a pé e desceu de mãos vazias', depois='ela oferece o Martelo do Lobo por uma obra Épica dele, sem prata: é a porta da quinta camada do fio'),
  dict(k='troca', tela='propor a troca do martelo, e não dizer nada', pede='fala:nynena', cobra='uma obra Épica; e o que ele calou', cedo='', faz=('laco:nynena:+1',), rua='trocaram martelo por martelo', depois='ela soma sozinha em 182 dias: farpa, de nível 165'),
  dict(k='trompa', tela='ensinar a serra a responder', pede='fim:viuva:curar', cobra='três tardes; e a verdade fica com ele', cedo='uma tarde só', faz=('opina:ribeira_do_lobo:+1',), rua='há duas vozes na serra', depois='dura enquanto a trompa for boa: um ano')],
 'primeira_neve': [
  dict(k='brasa', tela='refazer o fogo dele, com brasa de três forjas', pede='fim:rescaldo:curar', cobra='3 forjas de donos diferentes, e um inverno sem lenha sobrando', cedo='Tomé dá a brasa sem perguntar', faz=('marca:5','acorda:-3','preco:lenha:pinhal_do_ferro:1.5:56'), rua='nevou, e uma chaminé da serra não apagou', depois='ele diz a frase, uma vez, e não a repete'),
  dict(k='reis', tela='dizer aos reis onde ele dorme', pede='', cobra='um rei lhe deve; os anões, nada, nunca mais', cedo='', faz=('acorda:10','farpa:taskar:outro_lado','opina:vale_do_corvo:+1'), rua='mataram um dragão que não mordia', depois='a Fome da Serra acorda 60 dias mais cedo (03)')],
}
JUNTA = {   # o detalhe → a frase que entra no caderno e o que abre. Dois casos diferentes, ou um caso e a marca
 'lacre':   dict(frase='O mesmo lacre morno, em duas mesas que não se conhecem. Quem o pôs é um só.', abre='degrau:4'),
 'no':      dict(frase='O mesmo nó, na sela de um morto e no cordão de um vivo. Alguém amarra tudo do mesmo jeito, há muito tempo.', abre='degrau:4'),
 'tres':    dict(frase='Três e um vazio. O rebite, a lasca, o sino, o susto do bicho. Alguma coisa bate, e tudo o que é de ferro sabe o compasso.', abre='marca:4'),
 'cantiga': dict(frase='A cantiga não é para menino. É para uma coisa que respira devagar.', abre='pista:os_que_subiram.4'),
 'morna':   dict(frase='A água do brejo, a pedra da Charneca. O chão está quente por baixo, e não é de hoje.', abre='pagina:caso/serra'),
 'metal':   dict(frase='Três cidades, três compradores, e o peso escrito do mesmo jeito: em sacas de sal.', abre='degrau:3'),
}
```
- **`acorda` soma pelo contador único da 3** (a chave, no §11 do público). Onde o rumo pede o `fim:` de um chefe (`fica`, `badalo`, `brasa` e outros), a chave é a do chefe, e a 3 já somou o dela: vale o maior dos dois, uma vez. Somando os piores rumos de todos os casos dá uns +37; sozinha, esta área não chega ao sinal de 60.
- O detalhe `metal` não está em caso nenhum: nasce de três notícias. Quando alguém de Várzea (Teodoro, Prisca) ou de Ribeira (Estela, Inácio) lhe contar da compra de lá, entra no caderno como pista solta `caso/metal@1..3`. Duas já se juntam; com as três, ele recebe também os nomes.
- `mesma_noite` e os fins `porta` e `fechar` da Garça (13) são a mesma história: quem chegar primeiro escreve `fim`, e o outro lê.
- `no:` com credor que ainda não existe no save: `valada` segura o papel, e ele muda de mão quando o outro nascer (7.4). O que `cobra` diz e não está em `pede` nem em `faz` (calar, 3 forjas, uma menina atrás da porta), o Mestre narra.
## 5. A marca: as sete viradas
**O tronco:** Urka assinou uma obra que era do aprendiz. O aprendiz levou a matriz e o nome. A matriz é meia chave da forja funda de Grundar. Vesanado não sabe. Está vivo desde 1049 porque penhorou os anos: um nó que não envelhece, em Mealha (12). Parece ter 28 anos, usa lança, e **não forja**: penhorou também a mão. Quem faz as peças da marca é gente a quem ele paga. É o que mais lhe dói, e é verdade.
```python
MARCA = {
 1: dict(nome='A mão que não é a dele', porta='obra:2', pistas=(('peça','marca:primeira','A marca é a do mestre. A peça é nova. Está na cinta de um homem que bate em mulher.',None), ('gente','fala:adelaide|mostra:tome','"É a sua mão", diz quem vê, "e não é. Falta-lhe a pressa."',None), ('rua','missao:entrega@castro_do_sal|fala:herarina','O estoque veio de um vendedor que não discute preço e nunca volta à mesma feira.',None)),
         virada='Alguém ainda assina com o nome do morto. E assina bem.', da='pagina:caso/marca', cobra='duvida:14'),
 2: dict(nome='O juro', porta='caso:*', pistas=(('papel','mostra:isabel|olha:vale_do_corvo','Por lua nova, da mesma casa, sai uma bolsa e não entra nada. A boca vai atada com nó de volta dupla, a ponta escondida.','no'), ('gente','fala:tarvok|fala:alba','"Ele ganha mais do que qualquer um aqui, e é o único que nunca tem prata."',None), ('rua','noticia:f19&frente:f19>1','O metal que ele compra não fica na cidade. Sai em saco de sal.','metal')),
         virada='Ele não enriquece com o nome. Paga por ele.', da='passo:f19:-1', cobra='sabem:4:+1'),
 3: dict(nome='Não é molde', porta='ouve:vesanado|caso:mesma_noite', pistas=(('bicho','pagina:esp/poça-espelho|caso:mesma_noite','Um moço de avental, com um embrulho debaixo do braço. O embrulho tem dentes de um lado só, e o nó é de volta dupla, com a ponta escondida.','no'), ('gente','ouve:vesanado','"Tentei fundir nela a vida inteira. Não pega. O metal corre para um lado, como se faltasse o resto." E depois, mais baixo: "a obra era minha, sabe? A do Lobo. Ele assinou."',None), ('matéria','obra:3','O verso do Martelo, na sua própria mão de ferreiro: há duas marcas. A de baixo foi lixada com cuidado por quem teve pena.',None)),
         virada='Os dentes não são para o metal. São para uma fechadura.', da='escolha:tomar|comprar|trocar|deixar', cobra='a frente f19 passa a andar dobrado até ele escolher'),
 4: dict(nome='De quem você é filho', porta='toque:3', pistas=(('gente','lugar:batente','Ela pergunta de quem ele é filho, e depois quem lhe ensinou. Espera a segunda resposta de pé.',None), ('peça','mostra:hurdum|mostra:taskar','Um velho vê o desenho do molde e fica branco. "Onde está a outra metade" não foi uma pergunta.',None), ('lugar','lugar:livro_de_pedra','Na parede, no ano do Lobo, há um nome raspado. A pedra em volta está lisa de tanto passarem a mão.',None)),
         virada='Em Grundar o nome dele abre a boca das pessoas, e a fecha.', da='caminho:terceiro', cobra='o nome dele vai para o Livro como sangue de quem levou a chave: +3 com ferreiro, e a Bancada passa a vigiá-lo'),
 5: dict(nome='O que está atrás da porta', porta='item:matriz&fala:ulgrek', pistas=(('gente','fala:ulgrek','"Ela chama. Eu digo que não há ninguém. Ela chama."','tres'), ('bicho','caso:primeira_neve','"A mãe não estava morta quando a puseram no fogo."',None), ('lugar','fala:kreldia|lugar:candeia','A canção de ninar fala do homem que segurava a tenaz. Não diz que ele largou.','cantiga')),
         virada='Não há tesouro. Há uma bigorna, uma tenaz ainda no fogo morto, e uma confissão cortada na parede, à altura de quem escreve ajoelhado.', da='bigorna funda (a Mítica pode nascer aqui)', cobra='não dá para desouvir: contar à Bancada derruba Hurdum ou o salva, conforme a Prova; calar deixa um rei que mente sem saber'),
 6: dict(nome='Quem ouve', porta='batida', pistas=(('lugar','lugar:ribeira_do_lobo','A serra treme no compasso da batida que ele deu. Uma vez. Depois espera.','tres'), ('peça','essencia:fogo@ribeira_do_lobo','Toda peça com núcleo, naquela noite, virou-se para o mesmo lado.',None), ('gente','caso:os_que_subiram','"Ela cantava. Nós só copiamos."','cantiga')),
         virada='O que dorme não guarda ouro. Dorme abraçado ao que sobrou da mãe.', da='saber: a f13 deixa de ser "um dragão"', cobra='acorda:15'),
 7: dict(nome='Devolver, matar ou forjar de novo', porta='frente:f13>3|escolha', pistas=(('peça','item:bordao','O Bordão, perto dele, fica pesado de um lado.',None), ('matéria','pagina:liga/aço-de-trégua','Duas mãos que se odeiam, no mesmo ferro. Já se fez, uma vez.',None), ('gente','ouve:vesanado|morte:vesanado','O que ele queria era um nome na peça. O dele. Só isso, e cento e setenta anos não chegaram para pedir.',None)),
         virada='', da='FINS_MARCA', cobra=''),
}
FINS_MARCA = {
 'devolver': dict(pede='o Bordão, levado à boca do covil e largado', da='a serra dorme de verdade (f13 barrada, acorda = 0); passagem livre nos Penhascos e em Grundar para ele e os dele, para sempre', tira='o mundo perde uma Mítica; Grundar perde a vergonha e o orgulho juntos; quem tinha o Bordão é inimigo'),
 'matar':    dict(pede='a Fome da Serra morta (a luta mais alta do jogo)', da='o maior núcleo que há, e o nome dele na crônica', tira='nenhum bicho grande volta a pedir nada a gente: os fins curar e aliar ficam fechados por dez anos; e o núcleo quer a mãe'),
 'forjar':   dict(pede='o aço de trégua, a bigorna funda, e OUTRA mão na obra: Vesanado, se vive e se se falaram; senão, quem o odeia', da='a peça que não manda: fincada diante dele, os dois param e ouvem. Dois nomes assinados, lado a lado', tira='o voto da lâmina: a obra não pode levar só a marca dele. A mão penhorada do outro volta por uma noite, e os anos também: ele acaba velho, de manhã, contente'),
}
```
- **Pista 1, uma fonte só** (`marca_vista`): a cópia de Herarina (14), a caixa do falsário ou a soleira (9, 16), o ninho da Mão-Leve (3), a `sucata` (16 §9). A primeira a acontecer é a virada 1; a de Herarina, se vier depois, é pista da 2 (o vendedor cobra) e, se ela ficar sócia, da 3 (repara que os dentes não são de molde).
- **As palavras só da marca:** `marca:primeira`, `batida` (ele bateu na bigorna funda), `escolha` (já se sabe qual dos três fins ele diz que quer). `da`/`cobra` com verbo próprio: `duvida:D` (por D dias, vender pede uma fala antes), `sabem:N:+K` (6.3 do público), `escolha:a|b|c` (pergunta na caixa), `caminho:LUGAR` (a passagem se abre no lugar da 13). Duas frases também são código: a `cobra` da 3 (sem `escolha` gravada, a f19 dá um `frentes.passo` a mais a cada 28 dias) e a da 4 (+3 em `fala.conta` com ferreiro de `r_grundar`). O resto é frase: o Mestre narra. O fim escolhe-se com `tramas.py decide marca devolver|matar|forjar`.
- **`acorda:15` da virada 6 é o MESMO +15 que a 12 dá pela bigorna funda batida:** chave `batida`, uma vez (nasceu ali a Mítica: só o `nasce/IID` da 3). O fim `devolver` usa a chave `trama/marca/devolver`, com −100: o contador para em 0.
- **`item:` por nome:** `bordao` é o i0655; `matriz` é o id em `singular/abre` (2). Ela nasce quando sai da mão dele (tomada, comprada, dada, ou achada na oficina), sem prata, e o mesmo evento troca o `fora` pelo id.
- **`marca:N`** em `faz`/`JUNTA` abre uma pista da virada N, mesmo que ela ainda não esteja na vez; fica guardada.
- **f19 barrada antes da 3:** a pista `ouve` some; o embrulho fica na oficina paga por ele (`item:matriz`: a Única `abre`, da 2). Em `FINS_MARCA`, `forjar` só com outra mão que o odeie. A f19 no desfecho: a matriz atravessa a Ponte do Fiado, e a virada 5 pede ir buscá-la em Mealha. O remate do Molde Quebrado (10) contra a peça do Lobo só adianta: f19 −1 passo, uma vez.
- **Tomar, comprar, trocar, deixar.** Tomar: a luta, e o lado dele se perde. Comprar: 400 de prata, e ele a vende sem saber, o que um dia dói nos dois. Trocar: pelo nome dele no Lobo, gravado de novo em público (contra o voto, exige dizer que Urka mentiu): f19 barrada sem sangue, e o "Sangue de Urka" perde 3 de fama. Deixar: ele abre a porta ao lado do jogador.
- **Ferroem já ouviu o nome de Vesanado** (a camada 3 do fio está aberta). O que não sabe: a vida penhorada, a mão penhorada, quem recebe, e que a obra era do outro. Pista já no save: ele parece ter 28 anos, usa lança e carrega metal que não sabe bater.
## 6. Quem paga: a escada do save
```python
QUEM_PAGA = {
 1: dict(quem='sorte', de='aventureiro ou ladino vivo de Vale do Corvo, sem guilda ou da Mesa do Corvo Branco, nível 15 a 45, sem laço bom com o jogador; sem ninguém assim, o degrau fica vazio até aparecer', paga=6, alavanca='alma', leva='voz'),
 2: dict(quem=('vesanado','lesoril','iria'), frente={'vesanado':'f19','lesoril':'f14','iria':'f16'}, paga=20, leva='mesa',
         vira={'vesanado':'tirar-lhe o juro de uma lua, ou dizer em voz alta que a obra era dele', 'lesoril':'ela não quer o que a peça prende solto: quer ver quem está lá dentro. É a mesma cara de um retrato que traz há duzentos anos', 'iria':'é Matos, como Ferroem. Eulália sabe de que ramo. A vingança é herdada, e ela está cansada dela'}),
 3: dict(quem='nororado', paga=60, leva='livro', faz='o metal desce em saco de sal para a Ponte do Fiado, na lua nova', cai={'expôs':'mostrar o sal de fora: Nicolau, o irmão, tem sal grosso de mar na bota', 'virou':'dizer que a veia secou, e que ele sabe; e ficar calado', 'quitou':'dois invernos de sal'}),
 4: dict(quem='gualter_mealheiro', paga=0, leva='?', nasce='com a área 12; até lá só se ouve falar: "um homem que sabe o dia dos anos dos meus filhos"', cai={'matou':'vem outro igual, mais novo, com a mesma frase', 'virou':'a conta mais velha do livro é dele: deve o próprio nome desde que nasceu'}),
 5: dict(quem='selo', paga=0, leva=None, diz='ver tronco §4: quer deixar de ser peça. Não aceita "sempre". Para se alguém escrever "quite" no cordão dele. Solto, quebra Quitânia, e a fome entra no lugar da dívida'),
}
OFERTA = [   # a encomenda honesta (6.4 do público), uma por ano, na ordem do que já aconteceu
 dict(degrau=3, obra='doze grades de janela, com o trinco do lado de fora', paga=120, cat=1, fim='são para a casa de quem não pagou: 60 dias depois, uma família do lugar dele dorme atrás delas'),
 dict(degrau=4, obra='um fecho de livro, Raro, "que só abra para quem assinou"', paga=400, cat=2, fim='fecha o livro de 949: a cópia do juiz deixa de valer, e a regência fica um passo mais longe'),
 dict(degrau=4, obra='uma tenaz comprida, para segurar uma coisa que não se pode tocar', paga=900, cat=3, fim='é para o que assina. Quem a fez pode, uma vez, abri-la'),
]
```
- **Quando a mesa cai:** f14, f16 e f19 perdem 2 passos cada (sem patrão, sem prata para comprar metal). Se a f16 ou a f14 chegar ao passo 6 antes de ele juntar, a pista do metal continua valendo pelo passado: Iria e Lesoril seguem vivas, e agora sem nada a perder. A que perdeu tudo é a mais fácil de virar.
- **Ferord e Fenrir não sabem disto juntos.** Adelaide, Danano e Berareu têm cada um um pedaço do que o morto deles viu. É o jeito de os mortos dele ajudarem sem fantasma nenhum.
- **A pergunta do `sabem` 3** (com nome): Gualter pergunta pela saúde de Eulália, com a data certa do aniversário dela. Pede só que ele não aceite uma certa encomenda. É educado de verdade.
- **A oferta das grades** e os grilhões da 16 são encomendas diferentes: nunca as duas no mesmo ano.
- **O segredo do último:** o que assina é o único da escada que tem medo do jogador, porque um ferreiro é quem o pode partir, e quem o pode soltar.
## 7. As quedas
```python
NAO_CONTA = {   # a coluna "?" da COMPANHIA: (o defeito, as três pistas)
 'selador':  ('o selo que o pôs ali era dele mesmo, e quem encomendou paga para ele ficar preso: solto, morre em 28 dias', ('come bem demais para preso pobre', 'o carcereiro não o revista', 'pergunta sempre quem mais entrou hoje')),
 'desertor': ('não desertou: saiu com ordem de ver quem ajuda desertor. Dito a ele o nome de um amigo, esse amigo é preso em 14 dias', ('as botas são novas', 'dorme na hora certa da troca', 'sabe a patrulha de amanhã, não a de ontem')),
 'devedora': ('o irmão morreu, e ela paga a dívida de um morto para ninguém ir perguntar como. Os 20 de prata vão ao dono do papel', ('não diz o nome do irmão duas vezes igual', 'o papel é dobrado de um jeito que ninguém dobra ali', 'o lacre, na mão dela, está morno')),
 'barbeiro': ('cortou o senhor errado por ordem de alguém da casa; se sair, é procurado pelos dois lados, e quem o ajudou também', ('sabe o quarto por dentro', 'pergunta se o senhor ainda manca', 'não quer fiador')),
 'velho':    ('é um dos que subiram à Charneca dos Sinos e voltou. Pediu para ser preso: dentro da pedra ele não ouve', ('canta a mesma nota e para no mesmo lugar', 'não aceita a janela', 'onze anos preso, e o livro da cela não tem a entrada')),
 'calada':   ('é gente do lado de quem procura o ferreiro. O favor é real e é avaliação: ela conta o que ele fez quando não tinha nada', ('não toca na comida até ele tocar', 'as mãos têm calo de martelo', 'sai um dia antes, pela porta da frente')),
}
CAPTOR_OCULTO = dict(depois_de='caso:*', chance=(1, 4), por=('bando', 'culto'), sinais=('não tomam a peça das mãos', 'pedem que ele forje diante deles', 'contam as marteladas'))
```
O `velho` só entra depois que o jogador ouviu falar da Charneca por outra boca. A `calada` só entra uma vez no jogo, e nunca antes de um caso ter chegado ao fim.
**7.1 Quem compra o papel, de verdade.** Quando a linha `mercado` compra, 1 em 3 o mercador é testa de ferro da **Casa-Mãe**, que junta dívida pequena de quem lhe interessa e das pessoas ao redor (em Penha das Rosas e na conta das bigornas, é Zozzo: 16 §9). Não cobra: espera. O pedido vem como `palavra`, na ordem já escrita na 12. Pistas: o lacre é sempre morno; a carta não pede data; o comprador pagou o valor cheio, e não os 80%. Ele pode descobrir cedo indo a quem vendeu: o vendedor ri de ter recebido o preço inteiro. Pagar tudo de uma vez a assusta: o papel volta com uma pergunta escrita atrás ("Quem lhe ensinou o compasso?"). O resgate pago por amigo é o papel que ela mais quer: laço bom e bolsa vazia. Se o amigo vendeu, foi por necessidade, e tem vergonha: três visitas adiadas.
**7.2 Por que o querem vivo.** Depois do primeiro caso fechado, `por='bando'` pode ser ordem de fora (`CAPTOR_OCULTO`). O que querem ouvir é o compasso de Urka, não a arma. `forja torto` engana o bando e não engana quem escuta. O `culto` não o quer para o rito: quer que ele feche com ferro uma coisa que está abrindo. **Moninho morreu e a f07 está barrada:** só há culto se outra frente dessas nascer, ou se alguém levantar o que ele deixou. Se ele escapa sem saber, acha depois o molde da peça no próprio bolso. Pistas: a cela dele é a única sem símbolo; dão-lhe carvão, não corda; perguntam o nome da mãe. Preso 7 dias em qualquer lugar de pedra, ele ouve à noite uma batida lenta, que o tronco explica. Uma frase só, e só uma vez.
**7.3 A oficina de Vale do Corvo.** Se ela se perde, a primeira linha que serve hoje é **Simão** (29 anos, ferreiro da praça, rancor com ele, prata no bolso). É homem de ofício: **não raspa a marca da bigorna**. Cobre com um pano, e o pano é a porta para a paz. Quem lhe disse que a oficina ia vagar foi quem mediu a janela: um ajudante de **Fausto**, que mede a cidade porta por porta para quem comprou o papel (14, `portas_no_papel`). Não há mais ninguém de Selina: ela morreu, e a f06 está barrada. Pistas: Simão soube o dia antes do escriba; o homem mede com a mão enluvada, em palmos, e não pergunta preço; na semana seguinte há terra fresca no canto do muro. Em `obra_contra_obra`, Simão aceita e perde sem raiva se a peça for melhor; se ganhar, oferece `metade`. Gilela julga com pressa de ver a cidade quieta: prisão ou degredo que faça barulho ela troca por serviço. Quem repara nisso tem uma alavanca que não sabe usar ainda.
**7.4 A visita, no save de hoje.** `sangue`: Eulália. `grato`: Úrsula (que traz a chave, não a fiança), depois Danano e Nara. Herorino está de guarda e finge não o conhecer na primeira noite: é o jeito de ele ajudar. `rival`: Simão. A pergunta que Simão responde com a verdade, se feita: quem lhe disse que a oficina ia vagar. Quem **não** vem importa mais: se Eulália falta, ela está pagando outra coisa (14), e não é desamor.
**7.5 Tibalde, o veterano da perna dura.** Foi da guarda na noite de um morto que a 14 já tem em segredo (o do aviso e da adaga). Com o arrimo posto, sobe onde não subia: o quarto de cima da taverna, e reconhece uma adaga. Não ameaça ninguém. Fica devendo a Ferroem e com o segredo na mão, e vai perguntar **a ele** o que fazer. Pistas: pergunta de quem era a cama; paga a bebida de Herorino e não bebe; conta degraus.
**7.6 A armadilha do `calar`.** O serviço `calar` pedido pela casa em Vale do Corvo é sempre sobre as portas. Aceitar e depois ver as portas trocadas de mão põe o ferreiro dentro do segredo, com nome no papel.
## 8. Como narrar
1. A frase `diz` vai na boca da pessoa, sem o Mestre dizer que há algo ali. O teste falho não vira "você acha que ela mente". A pista `mao` é uma coisa vista, nunca uma conclusão.
2. Fins com letra e preço; as consequências longas, só o tamanho ("isso pode voltar"), nunca a conta e a data.
3. Uma trama em cena por vez. As de alívio (o último gosto, a moeda a mais, a companhia, o berço) vêm depois de luta ou de morte, e não têm punição escondida.
4. Se o jogador inventar um fim que não está na tabela e fizer sentido, vale: usar o que mais se parece e trocar a frase.
5. A conclusão errada da rua não é burrice: é o que qualquer um diria. Narrá-la com gente boa a dizê-la. Dizer errado em voz alta tem de doer em cena: a pessoa acusada entra na taverna no meio da frase.
6. Nunca apontar um detalhe repetido. Descrevê-lo com as mesmas palavras, as da pista. Se ele não juntar em meio ano, alguém que lê muito papel diz "já vi este jeito", uma vez.
7. Vesanado: nunca vilão de discurso. Paga a conta, segura a porta para os outros e não olha quando alguém bate ferro.
8. Nas quedas, um segredo por vez, três pistas antes de cada virada, nenhuma apontada. Primeiro o silêncio da cela; depois quem vem.
