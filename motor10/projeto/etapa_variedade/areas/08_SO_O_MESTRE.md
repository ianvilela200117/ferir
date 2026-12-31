# Área 8 · SÓ O MESTRE: quem tem o quê, o que está por trás, e como narrar
O jogador não lê, e o Mestre não conta: nem em resumo, nem em nome de tarefa, nem em mensagem de commit. O tronco é o `SO_O_MESTRE.md` da etapa; o save e o que o jogador fizer valem mais. Onde este livro e o `14_SO_O_MESTRE.md` falam da mesma pessoa, **o da 14 manda**.

## 1. Quem tem o quê
Vai para `tabelas_segredo.ATIVAS['fixas']`. Lida por `da_gente`, passa por cima do sorteio, e **não grava nada em ninguém**. Quem morreu ou saiu troca-se pelo próximo do mesmo papel, por `sorte_fixa`. O segundo número é o grau (0 Iniciante, 1 Aprendiz, 2 Adepto, 3 Perito, 4 Mestre), acima da mão que o caminho pediria.
```python
ATIVAS['fixas'] = {
 'nuno': (('conta_tres',3),), 'ursula': (('bate_dois',2),('segue_cava',3)), 'herorino': (('corda_dois',1),),
 'simao': (('ouve_ferro',2),), 'herarina': (('ouve_ferro',1),), 'tome': (('muda_forma',2),('poe_obra',2)),
 'ines': (('bate_escuta',3),), 'olimpia': (('arranca_uma',3),), 'leonor': (('tapa_boca',3),), 'lauro': (('le_agua',3),),
 'nora': (('ceva',3),), 'aldo': (('tira_vivo',4),), 'felicia': (('paga_mato',3),),
 'josefa': (('diz_errado',2),), 'sancha': (('espera_curva',2),), 'graca': (('dois_fogos',2),('paga_noticia',2)), 'afonso': (('troca_rastro',3),), 'tarvok': (('crava_marco',3),),
 'fausto': (('cala_espera',3),('levanta_vai',3)), 'urraca': (('verdade_troca',3),), 'isabel': (('testemunha',2),), 'tisso': (('pede_muito',3),),
}
```
Ninguém anuncia: mostra o gesto no meio de outra coisa.
| Habilidade | Quem | O gesto na primeira cena | O que cobra para ensinar (nunca prata), ou o que não diz |
|---|---|---|---|
| `conta_tres` | Nuno, capitão (Vale do Corvo) | treina a guarda contando em voz alta; no dois, ele sempre pisca | perdeu gente numa conta que o outro lado bateu no dois. Se lhe perguntarem por quem, para a aula |
| `bate_dois` | Úrsula, ladina (Vale do Corvo) | ri quando a guarda conta | estava do lado de lá naquela noite, e não sabe que o capitão é o mesmo. É a metade que falta a Nuno: ensinar os dois na mesma mesa faz um deles entender |
| `segue_cava` | Úrsula | chega depois de você, e já sabe de onde você veio | de graça: deve a vida |
| `corda_dois` | Herorino, guarda (Vale do Corvo) | tem uma corda no cinto e nunca diz para quê | anda com ela desde Cecília. É para o menino Pedro, e não para a luta. Pedir a aula é pedir a história |
| `ouve_ferro` | Simão, ferreiro (Vale do Corvo) | encosta o ouvido e manda todos calarem | aprendeu porque precisa: uma vez o ferro falou sem ele perguntar (14). Ensina o Processo; da Técnica diz que "é melhor não" |
| `ouve_ferro`, sem saber que tem | Herarina, ferreira (Castro do Sal) | acerta a nota da peça de olhos fechados | veio na Noite da Maré, com o compasso (14). Acha que todo ferreiro ouve |
| `muda_forma` | Tomé, ferreiro (Vale do Corvo) | tudo o que faz sai menor do que lhe pediram, e melhor | não é escolha: a vista não lhe dá mais o fio comprido (14, `vista`). Elogiar a adaga dói nele |
| `poe_obra` | Tomé | põe a peça na mesa e olha para o chão | que ele ponha na mesa uma obra de Tomé e fale dela como sua, uma vez |
| `bate_escuta` | Inês, mineira (Castro Branco) | encosta a orelha na parede e para de respirar | que bata com ela na galeria que quase lhe levou Irene, a irmã, e diga o que ouviu |
| `arranca_uma` | Olímpia, mineira (Ribeira do Lobo) | tira o dobro e sai correndo antes da poeira | companhia para uma parede ruim, amanhã |
| `tapa_boca` | Leonor, ladina (Várzea da Névoa) | anda numa mata olhando o musgo | abrir uma tampa dela sem perguntar o que há embaixo (2.1) |
| `le_agua` | Lauro, druida (Penha das Rosas) | bebe, cospe, e olha para o morro | achar quem lava minério no riacho dele (2.4) |
| `ceva` | Nora, caçadora (Pedra Velha) | leva sal no bolso e nunca o usa na comida | levar uma ceva por ela a um ermo onde ela não entra mais |
| `tira_vivo` | Aldo, druida (Ermida Verde) | sai do mato com a mão cheia de pelo e sem arma | um mês sem arrancar planta no Bosque do Urso |
| `paga_mato` | Felícia, anciã (Várzea Brava) | deixa uma ferradura na raiz, sem explicar | a primeira peça que ele fez na vida, e é para deixar lá |
| `diz_errado` | Josefa, barda (Vale do Corvo) | despede-se de todos dizendo três destinos | que ele diga quem estava com medo de quê ao ouvir a mentira |
| `espera_curva` | Sancha, caçadora (Castro do Sal) | senta de costas para a estrada, e ouve | uma noite esperando com ela por alguém que não vem |
| `dois_fogos`, `paga_noticia` | Graça, mercadora (Vale do Corvo) | tem sempre lenha para dois, e novidade para um | a rota que ele não usa mais |
| `troca_rastro` | Afonso, caçador (Pedra Verde) | atravessa o rebanho dos outros | que nunca se use contra gente com criança |
| `crava_marco` | Tarvok, anão (Vale do Corvo) | conta os marcos em voz baixa, e falta um | que repregue o que falta, à noite (2.2) |
| `cala_espera`, `levanta_vai` | Fausto, mercador (Vale do Corvo) | olha a peça e não diz nada | não ensina: sofre-se. É dele a primeira vez da entrada |
| `verdade_troca` | Urraca, sacerdotisa (Vale do Corvo) | conta uma culpa pequena, e espera | a culpa que ele nunca disse em voz alta |
| `testemunha` | Isabel, escriba (Vale do Corvo) | molha a pena antes de perguntarem | ser citada (2.3) |
| `pede_muito` | Tisso, taverneiro (Vale do Corvo) | pede a taverna inteira para ganhar uma cadeira | uma história que ninguém contou ali |

As que não têm dono nesta lista (o Ferro, o Mal, a crua, a panela, o Balde e o Choque, quebrar para ler) têm quem as ensine **pelo ofício**: uma pessoa do papel que a ficha dá, por `sorte_fixa` (`tabelas_segredo.ATIVAS['mestres']`), porque os feitos delas o motor não vê sozinho; também chegam por dor. Só a Corda recolhida e a Têmpera na luta não têm mestre nenhum: vêm por feito. O mesmo quadro repõe quem morre da lista de cima (o próximo do papel; não havendo outro, um da lista serve), e quem está em `nao_quebram` nunca ensina as que nascem de quebrar. O par da corda fica bem em Ferroem e Inês, se ele quiser: nunca sugerir; pôr a corda na mão dela numa cena, e calar.

## 2. O que está por baixo
1. **A tampa de Leonor.** Não é veio: é gente. Um cobrador do leste, morto por ela em defesa própria. Quem abre acha o cordão de nós dele, com um nome por acabar. Entregar o corpo solta a família que ele cobrava, e ata Leonor. Se a alma (14) já lhe deu outro segredo, fica só o corpo sem nome.
2. **O marco que sobra.** Tarvok conta marcos porque alguém tem posto pedra onde não há estrada. Quem usa `crava_marco` numa estrada que sai de Vale do Corvo acha, na primeira vez e sem dado, uma pedra riscada que não é marco de caminho: é uma das de Fausto (14 SÓ O MESTRE, §2, novelo 1). A tela só diz: "há aqui uma pedra que não marca estrada nenhuma". Arrancá-la adia uma lua, e Fausto conta as dele.
3. **A testemunha que vende.** O combinado testemunhado por Isabel é verdadeiro e fica guardado; a cópia sai para o leste (09, SÓ O MESTRE). Se cria dívida, em 60 dias o credor pode ser outro. Pista: duas penas molhadas, e uma folha só. Fábio e Urraca testemunham sem cópia.
4. **A água de Lauro.** Quem turva o riacho é o coletor do próprio Ferroem, se ele tem um mandado nos Penhascos das Águas; senão, é Olímpia. É a primeira vez que saber custa um empregado.
5. **A pedra que responde antes.** Do grau Mestre em diante, nas Grutas do Vento ou nos Penhascos, uma vez na vida: a pedra responde ANTES da pancada. A tela diz isso e mais nada, e o gesto não arma deixa. Com `despertar` 40 ou mais, acontece em qualquer rocha da serra. Conta como uma pista do fio; nunca duas no mesmo capítulo.
6. **O defeito em branco.** A linha pior já está escolhida pela regra. O Mestre não avisa além do "?", e deixa a primeira falha cair onde cair.

## 3. O rival que compra para quebrar
- O primeiro, em +91, é por `sorte` entre os ferreiros de mão 3+ com menos fama que ele. **Eulália não quebra** (é outra coisa: 16) e **Simão não quebra**: se cair num deles, passa ao próximo. **O quebrador da 16 (Davi) é outra história:** nunca no mesmo ano, e o rival não compra na loja de Ribeira da Névoa (`i1216`, `i1281`): são as que o pote de Davi espera. Sem outra obra à venda, não há rival desta vez.
- **Quem paga nem sempre é o rival.** Do segundo em diante, 1 em 3 vem com dinheiro de fora: a bolsa é de juro (tronco §3, segunda virada). Quem achar a página da mão de Ferroem com um desconhecido achou uma pista da ordem das viradas, e só se a primeira já saiu. Sem a primeira, o comprador é só um rival.
- O que o de fora quer não é a espada: procura o jeito de fechar que Urka usava. Se a peça tem o sinal do Lobo, ele para na metade da quebra, embrulha os pedaços e vai embora com eles. O rival, perguntado, estranha isso mais do que a prata.

## 4. Taskar e o ouvido
Taskar encomenda a mesma espada a cada ferreiro "que ouve no compasso certo" (14). `ouve_ferro` é o que ele procura e não sabe nomear. Se Ferroem o usar com Taskar no mesmo lugar, ele escreve para a serra naquela semana. Pistas, uma por vez: pede para assistir à obra · nunca olha o fio, olha o rosto de Ferroem · manda carta no dia em que a peça falha, e não no dia em que sai boa.

## 5. O que o ferro diz quando há núcleo
Na obra com núcleo, `ouve_ferro` dá o dado certo e mais uma coisa. Não é número, não é regra, e não se explica: uma frase curta, do bicho, sempre um pedido ("longe", "o filhote", "não me deixe no frio").
- Só com `despertar` em 40 ou mais, ou se o núcleo é de bicho que ele mesmo matou. Uma vez por núcleo.
- Primeira leitura errada boa: o cansaço. Segunda: Simão empalidece ao ouvir contar. Terceira: a frase bate com uma coisa que o bicho fazia vivo.
- Atender ao pedido (quando dá) não rende nada na conta. É a semente da escolha de devolver (tronco §1). Contar isso como vantagem estraga.

## 6. A crua, e a que bebeu de bicho vivo
- A peça crua quer. Passados dois terços do prazo sem beber, uma linha, à noite: a lâmina deixa marca d'água na bainha; o cachorro não dorme no mesmo quarto. Só isso. Se ele a deixar vencer de propósito, nada o castiga, e a linha para.
- Se beber sangue de gente rendida, a história da peça guarda o nome do morto, e a 14 lê como `mao_armada`.
- A que bebeu de bicho vivo: no dia em que o último daquela espécie morre no ermo, a tela diz só que a peça "ficou quieta". De quem foi a mão que matou, ele que vá saber. Se foi um mandado dele, tanto melhor.

## 7. A ordem da entrada (a fila comum, `fila.vez(E,'ativas')`: um por vez, 7 dias entre um e outro, contadas todas as áreas)
| Não antes de | O que se vê | De quem |
|---|---|---|
| 2, na primeira venda com vez | o silêncio do outro lado do balcão (ele sofre, e a tela diz "ele fez alguma coisa: ?") | Fausto (se ele não vender, Graça) |
| 9, se ele for à taverna | três destinos ditos a três pessoas | Josefa |
| 16, na bancada dele ou de outro | o ouvido encostado no ferro | Simão |
| primeira saída ao ermo | sal no chão, limpo demais, ao lado de pegada | a ceva de um caçador da terra |
| primeira luta depois de 10 | uma habilidade, num inimigo só | por `QUEM` |
| segunda viagem | um fogo longe da estrada, e ninguém junto dele | mercador qualquer; quem vai olhar o assusta |
| 23 | "Tomé vendeu a feia pelo preço da boa"; e a primeira oferta de ensino, de quem mais gosta dele | boca de taverna |
| 35 | a primeira pedra que responde "oco", e mente | rival, no primeiro veio Raro que Ferroem tiver ouvido |
| 91 | a obra que se vendeu e sumiu | §3 |

Com prazo apertado (Taskar, Dia 470), só os três primeiros antes dele; o resto anda para a frente, sem se juntar.

## 8. Como narrar
- O gesto primeiro, a regra depois, o nome por último, e só quando ele a viu inteira ou a aprende. "Bate o pé: um."
- A cobrança que o inimigo rouba dele deve doer em silêncio: dizer o que aconteceu, sem dizer que a culpa foi de quem demorou.
- `canta_golpe` contra ele: avisar SEMPRE antes da ordem. Sem aviso, é roubo do Mestre.
- Falha feia tem rosto: quem pagou pela estrada falsa, quem comeu a ceva.
- Nas provas de Tomé e de Urraca não há dado. A verdade que o jogador der em `verdade_troca` tem de ser usada depois, por alguém, ao menos uma vez.
- "Havia alguém me esperando?", depois de um `diz_errado`: responder só o que Ferroem poderia saber.
- Nenhuma destas resolve segredo sozinha. A que mais se arrisca é a do §5: guardar para uma noite calada.
