# ÁREA 10 · CLASSES: SÓ O MESTRE
Nada daqui vai à mesa, à MESA, a resumo, a commit nem ao `10_classes.md`. Todo nome se confere na hora de gravar: **vivo, no lugar, com a mesma classe, e livre do fio que outra área já lhe deu**. Se não, o segundo da lista; se nenhum, a cena não acontece, e a pista some com a pessoa. Nada aqui mata ninguém por decreto. O save e o que o jogador fizer valem mais.
## 1. Para o código (`tabelas_segredo.RAMOS = dict(GENTE=RAMOS_GENTE, FILA=FILA, SINAIS=SINAIS_TRAICAO, PROVADOR=PROVADOR)`: os valores abaixo, sem os comentários)
```python
RAMOS_GENTE = {   # grava-se só marca.ramo; o degrau não muda, o ato vale como o da Firmada. O jogador os lê por `se_ve`. Quem não está aqui: ramos.do_mundo
 'inacio':   ('aguas',          {'agua': 'nevoa'}),               # Ribeira da Névoa: mostra as Águas
 'valora':   ('fogo_so',        {'memoria': ['peso', 'fome']}),   # Pedra Verde: mostra o Fogo Só
 'simao':    ('molde_quebrado', {}),                              # Vale do Corvo
 'tome':     ('fila',           {}),                              # Vale do Corvo
 'herarina': ('peca_so',        {}),                              # Castro do Sal. Se um dia subir a temperadora, toma o lado que Ferroem recusar
 'eulalia':  ('peca_so',        {}),                              # Várzea Brava
 'urko':     ('pano_velho',     {}),                              # Vale do Corvo
}
FILA = [   # (só a partir deste dia depois do 432, o quê, quem, o segundo). A hora certa é de fila.vez(E,'ramos'), nesta ordem
 (9,  'firma',     ('nuno', 'porta'),           ('herorino', 'porta')),
 (16, 'sem_sombra','inacio',                    None),                      # a lâmina na loja é dele
 (23, 'encomenda', ('herinada', 'pele_alheia'), ('lucinda', 'pele_alheia')),# Lucinda é do núcleo: só a encomenda, sem gravar lado
 (37, 'dada',      'eu',                        None),                      # só se um fato NOVO o puser na boca de alguém
 (44, 'panela',    None,                        None),                      # quem tem frio de fato: o mais pobre do lugar no inverno; fora dele, quem teve o fogo apagado pela chuva
 (52, 'sinal1',    ('cosme', 'porta'),          ('nelo', 'porta')),
 (80, 'firma',     ('taskar', 'praca'),         None),                      # só depois de resolvida a encomenda dele (Dia 470), e se vive
]
SINAIS_TRAICAO = {'sinal2': (14, 28), 'sinal3': (28, 42), 'ato': (42, 56)}   # dias depois do sinal1 REAL; correm no relógio próprio, fora da fila: não são novidade, são consequência
PROVADOR = 'daninina'      # 21 anos. FIXO. Nunca Violeta (17)
```
## 2. O que cada um esconde, e a pista que o lado dá
Cada um confirma um segredo que OUTRA área já tem. O lado é só uma porta nova para o mesmo quarto: não abre nada antes da hora da área dona. Se ela não estiver ligada, a pista não sai.
- **Inácio** (15, o caso do Brejo). A água de Ribeira tem sombra porque a nascente está doente desde que a grade saiu. *Pistas:* a lâmina que não faz sombra · ele não bebe da água em que tempera · "antes desta mina ela só dava frio". Se a grade voltar, a Água da Névoa muda para `gelo` em 28 dias: ele perde a voz que vendia, e quem a curou lhe deve uma conversa. As peças feitas ficam como são.
- **Valora** (16, segundo falsário, `fome`). As dela têm a voz do fogo dela; as que vende como de outros são mudas, porque as tempera de noite, na bancada de Joaquim, sem o fogo ver. *Pista de quem sabe a regra:* o Elmo de Hugo falso é mudo, e a ferreira da mesma vila só faz peça que fala. O fogo apaga se ela viajar mais de duas noites: quem a quiser longe a perde inteira. É também o melhor que tem para dar, se for perdoada: brasa de fogo com memória.
- **Simão** (14, mestre). Quebra os moldes desde a noite em que um núcleo falou com ele: fez cópia de peça alheia, e o que estava dentro perguntou qual das duas era ele. Na parede não há desenho; há a espada torta de Tomé. *O lado explica o recado dele:* não conserta o que fez, e a frase a Tomé foi uma dessas.
- **Tomé** (14, perde a vista). A fila é como ele se esconde: conserta de tacto, conversando. *Pistas, uma por fila:* escolhe a ordem pela voz · dá a peça certa à pessoa errada, e ri · deixou de aceitar agulha. Se Ferroem abrir fila no Vale, a dele esvazia em duas semanas, e ninguém lhe diz por quê. É o preço escondido do lado bom.
- **Herarina** (14, rival). Nunca duas obras abertas; risca sempre o mesmo efeito, por `sorte_fixa('ramos|herarina')`: o que ela não quer, nem ela sabe dizer. O compasso da Maré não gosta dele.
- **Eulália** (16, `devoto`; a irmã, 14). Copia uma obra de Ferroem por vez, e entrega em mão. *Pista:* todo dono de cópia dela descreve a mesma mulher, que não quis prata e perguntou se a peça estava sendo bem tratada. Se ele for `molde_quebrado`, ela já não consegue. É a única forma de ela aparecer por vontade própria.
- **Urko** (9, devolve as peles). Os remendos têm sempre um pedaço que ele não explica. O ermo de onde veio aquele pedaço não o ataca.
- **Nuno**, capitão do Vale. A firma dele é pública: mudou a cama para a casa da guarda. O que não se diz: escolheu depois da noite em que Herorino saiu do posto (14). Ele sabe, e finca o pé pelos dois. Se o segredo de Herorino sair pela boca do jogador, Nuno tem uma falta no mesmo dia. O dever dele é o termômetro do Vale: quando uma frente chegar e ele não estiver, é porque alguém o tirou de lá. Quem lucra: a guerra dos Astolan (f15).
## 3. Os grilhões (Herinada)
Destiladora do Vale, vive como `pele_alheia` há meses; o lado grava-se na encomenda. Quem prova é **Daninina, 21 anos, aprendiz do Vale, por vontade própria e paga**; Violeta sabe e tem medo por ela. Não é maldade: procura o que cura a peste antes da próxima, e está perto. **Como paga:** a mania dela é trocar (4), então oferece uma dose que ninguém mais faz; se ele insistir, põe 30 de prata na mesa, e isso já é pista. *Pistas, uma por vez:* a encomenda, e "o pulso é fino" · Daninina usa manga comprida no calor · erra a cor do fogo ao passar pela oficina (já não vê o vermelho) · Violeta compra pão para duas.
**Os quatro caminhos:** fazer e calar (em 56 dias Daninina tem sequela na vista, e o nome dele está no ferro) · o fecho que abre por dentro (ela sai quando quer, e procura onde ele dorme) · contar ao mestre das duas (Herinada perde o lado, a receita se perde, e a peste futura terá um passo a mais) · **pedir para provar no lugar dela**: Herinada aceita, muda para `propria_pele` sem trair, e a página abre para ele. É a saída boa e a mais cara: ferida grave certa.
Daninina é também o nome da volta do elmo (16, `salvou`, i1267): se aquela cena estiver aberta, esta espera 28 dias. A mania de Herinada e os jarros (4) não se abrem no mesmo mês.
## 4. Quem trai: Cosme, capitão de Várzea da Névoa
Homem da Porta há anos; o lado grava-se com o primeiro sinal. **Quem oferece:** o lado dos Astolan que perder o próximo passo de f15; se f15 fechou, o cartel (f06). **O ato:** o portão de Várzea, numa noite. **A vítima:** Mafalda, a sacerdotisa, que pôs os feridos junto do portão porque confia nele.
1. *O gesto:* manda trocar as dobradiças do portão. Encomenda a Ferroem ou a Jorarado: "que não ranjam". Verdade: rangiam mesmo.
2. *A ausência:* na ronda em que sempre vai, manda o segundo.
3. *A mentira:* diz que esteve no Vale na véspera; Nuno não o viu.
**Impedir:** mostrar-lhe Mafalda e os feridos ao lado do portão (26). Pagar mais não serve: ele devolve. Faz porque lhe prometeram que a vila se rende sem mortos, e acredita. Quem lhe provar que a promessa é falsa ganha um homem que nunca mais fecha os olhos. **Se ninguém impedir:** a frente ganha um passo em Várzea; Cosme fica com `porta` e `praca`, e vira o melhor duelista da região. É o primeiro traidor de classe que o jogador conhece, e deve doer porque ele era bom.
**A dobradiça:** se Ferroem a fez, a notícia diz de quem é o ferro. Dobradiça de bronze canta com o frio: feita assim, range na noite certa.
## 5. O que os lados tocam no tronco (cada um UMA vez, só por `nucleos.desperta_ef`)
- **O Fogo Só que come peça com núcleo.** O que estava preso não morre: passa a morar no fogo, que ganha vontade no grau 1 (UMA vez por estação escolhe ele qual das três vozes devolve; a tela diz só "o fogo quis outra"). Chave `fogo_comeu/PID`, +1. Apagá-lo depois é soltar: −2, e uma noite em que todos ali sonham a mesma coisa. É uma das saídas boas do tronco, e ninguém a conhece.
- **A Raspa.** Tirar o encanto ou o defeito de peça com núcleo faz quem raspa carregar a vontade por 7 dias: um sonho, uma palavra. Quem pergunta, em vez de guardar, ganha a página do querer dele (3). A tela diz só "isto pesa mais que os outros".
- **O Calor Alheio.** A voz de NÚCLEO sai, e ele fica inteiro e mudo na peça morta: é o único jeito de tirar um núcleo sem quebrar nada. Os anões tinham isto, e por isso o juramento foi possível. Se a 15 já abriu a porta de Grundar, Kreldia reconhece o gesto.
- **O remate do Molde Quebrado contra a peça do Lobo.** Com uma obra do mestre que tem a matriz, 8 blocos: as cópias param, e o traidor fica sem renda. A matriz continua sendo o que é. A 15 decide se é virada ou se só adianta. Se não quiser: "este molde não se deixa quebrar", e isso já é pista.
- **A obra de neve** na Língua Branca: a peça derretida deixa água. Num barril, é a décima água (`tempo`, 1 têmpera, uma na vida). Não consta na lista; ninguém a conta; só aparece a quem guardou a poça.
- **Vestir `ferro_fala`:** marca na agenda da 15 que o sono de quem dorme mais fundo passou a ouvi-lo. Uma linha, sem explicar. Se a 15 não quiser, nada acontece.
## 6. A dada de Ferroem
Os fatos do save só dão a boca. Se dois chegarem juntos: `armeiro` (o mais perto), `ferro_fala`, `toque`. **Não empurrar.** Quem o diz primeiro:
- `armeiro`: uma criança, contando as espadas da rua. A segunda pessoa é de fora: um batedor de f15.
- `ferro_fala`: Tisso, o taverneiro, rindo. Quem escreve a Orvália é alguém que lhe deve um favor; vai ao Ouvidor da 12, na agenda da 12 e nunca antes.
- `toque`: uma mãe. **A cura nunca é verdadeira.** Se algo ali sara, foi repouso, erva ou acaso. A pergunta certa é o que ele faz com a fé dos outros.
- `ultimo`: a mãe de um morto dele que ele já esqueceu (o nome vem do save; se não houver morto, esta não existe).
- `arca`: a terceira coisa que deixam pertence a quem ele menos espera, e a dona virá buscá-la com outra pessoa atrás.
- `resolve`: o nome que lhe trazem de noite é de alguém com quem ele comeu na semana. Sempre.
- `agouro`: é só coincidência. Uma pessoa da cidade contou os dias e sabe, e não diz, porque lhe serve.
- `na_frente`: o rapaz que fugiu de casa é bom. Se for, morre ou vira capitão: `sorte`, 1 em 3.
## 7. O lado `conta`
`INIMIGO['entidade']` é o credor do pacto que o motor já sorteou. `propria_conta` irrita-o mais que `conta_alheia`: ela cobra em gente, e ele a paga em coisa. No remate, a dívida comprada pode ser de alguém que o jogador ama: é assim que ela o acha.
## 8. Regras da mão
- As duas escolhas do Temperador são boas. **Não aconselhar.** Cada um defende a sua e conta o que perdeu: Inácio não viu o filho crescer por causa da estrada; Valora não sai de Pedra Verde há onze anos.
- **Quem dorme com o fogo** é o drama do lado, não o carvão. Quem aceita três vezes passa a chamar aquilo de casa. Quem se ofende, se ele a trocar, é a que ficou de graça.
- **`quem_bebe`** nunca é vilão: a água dele baixou mesmo. Provar que não foi o ferreiro também serve, se for verdade.
- A brasa dada no `panela` NÃO queima a casa de ninguém: o medo fica para depois.
- O inimigo nunca é revelado como "o inimigo do lado". Tem motivo próprio, e o motivo se diz antes do nome.
- **Traição oferecida ao jogador:** só com inimigo no passo 2+, no máximo uma em 182 dias, com vítima de afeto 20+; sem vítima assim, não oferecer. No par `tempera`, quem oferece é alguém que perde freguês para Inácio ou Valora. A vítima tem nome antes do preço.
- Dever na pior semana é bom drama uma vez. Duas seguidas é perseguição.
- Fila com o bando na porta: entra um rapaz com três espadas de tamanhos diferentes. Se lhe perguntarem, não mente.
- Quem perdeu o lado conta o que custou, nunca o que ganhou.
## 9. Conferir antes de gravar
Inácio e a grade (15) · Valora, Joaquim e o Elmo de Hugo (16) · Simão, Tomé, Herarina, Nuno e Herorino (14) · Eulália (14, 16) · a matriz (15, 16) · Urko (9) · Daninina e Violeta (4, 8, 16) · Taskar (3, 15, 16) · Cosme e Mafalda não apareciam em arquivo de Mestre de outra área até esta escrita · tudo o que toca o despertar passa pela 3 e não soma duas vezes.
