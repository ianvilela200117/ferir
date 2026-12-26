# Área 9 · SÓ O MESTRE: quem ensina, quem está do outro lado, e o que fala no chão
O jogador não lê, e o Mestre não conta, nem em resumo. O tronco é o `../SO_O_MESTRE.md`; o save e o que o jogador fizer valem mais. Quem morreu ou saiu, troca-se pelo próximo do mesmo papel, por `sorte_fixa`. Quando este livro e o `14_SO_O_MESTRE.md` falam da mesma pessoa, o da 14 manda.

## 1. Quem tem o quê na entrada (`efeitos_entrada`)
Põe `marca.passivas.regra.K` em gente viva (o bloco de código no fim da seção). Texto com `(segredo do Mestre)`. Ninguém anuncia: mostra o `sinal` numa cena de outra coisa. Quem tem `barganha_chao` entra já com `perdeu={'nome': dia}`; a pessoa esquecida está em `LARGOU`.
| Passiva | Quem | O sinal na primeira cena | O preço que ele não diz |
|---|---|---|---|
| `troca_palma` | Graça, mercadora (Vale do Corvo) | aperta a mão e só depois pergunta o preço | já trocou coisa que não era dela. A quem pertencia, diz a alma dela (14) |
| `um_por_vez` | Nuno, capitão (Vale do Corvo) | puxa a cadeira da parede | aprendeu na noite em que o homem colado nele levou a metade que era sua |
| `suor_reza` | Fábio, sacerdote (Vale do Corvo) | conserta o telhado do santuário, e a voz acompanha o martelo | acha que é pecado, e quer que alguém lhe diga que não |
| `erro_guardado` | Simão, mestre ferreiro (Vale do Corvo) | uma espada torta no melhor prego da parede | não é dele: é de Tomé. É assim que pede a desculpa que nunca disse (14: a dívida `calou:tome`) |
| `ouvido_credor` | Isabel, escriba (Vale do Corvo) | escuta olhando o livro, não a cara | a dívida que faz o aluno assinar é verdadeira, e ela a revende para o leste (tronco §4) |
| `sai_chuva` | Úrsula, ladina (Vale do Corvo) | alegra-se com o céu fechado | nenhum; é presente de quem deve a vida |
| `dor_depois` | Mushag (rival) | ri apanhando no treino; some por sete dias | já não sabe parar: tem três feridas que nunca contou |
| `deixa_um` | Aldo, druida (Ermida Verde) | pedra em cima do veio | o veio que ele guarda é de um material que a área 1 pôs ali |
| `lei_fogo` | um mercador fora da capital | corta o pão antes de perguntar o nome | já comeu com quem matou o irmão, e cumpriu |
| `fiel_balanca` | Lino, ancião (Coval do Vento) | duas pessoas se calam quando ele senta | uma sentença errada, há quinze anos (ele tem 40): desde então não julga causa "da verdade ou da paz". É também quem guarda as cartas de Eulália (14 §3): pedir-lhe que julgue o jogador é pedir que se cale na cara dele |
| `ferro_primeiro`, `ferro_pai` | Urko, coureiro (Vale do Corvo); Jorarado, ferreiro (Várzea da Névoa) | a costela a mais na couraça; a espada que treme | nenhum |
| `sonho_ferro` | Nara ou Feroria, por sorte | dorme de punho fechado | a guilda a acorda para saber o que viu |
| `barganha_chao` | Ernesto (rival, nível 98) | nunca diz o nome da esposa; ninguém lhe conta que houve uma | perdeu `nome`. É Terinada, guarda na mesma Ribeira da Névoa: sabe, e o cumprimenta |
```python
# tabelas_segredo.PASSIVAS (copiar sem comentário). Tupla: um só, por sorte_fixa(E,'passivas|regra|K'). Morto ou fora: o próximo do mesmo papel
PASSIVAS = dict(REGRA=dict(troca_palma='graca', um_por_vez='nuno', suor_reza='fabio', erro_guardado='simao', ouvido_credor='isabel', sai_chuva='ursula', dor_depois='mushag', deixa_um='aldo',
    lei_fogo=('rolko','tania','mateus'), fiel_balanca='lino', ferro_primeiro='urko', ferro_pai='jorarado', sonho_ferro=('nara','feroria'), barganha_chao='ernesto'),
  CADEIRA=dict(tisso='pascoal', agueda=None), BANCO=('hugo','adelaide','gilo'), LARGOU=dict(ernesto='terinada'))
```

## 2. Quem são os outros lados dos combinados em Vale do Corvo
| Combinado | Quem | O que ele não diz |
|---|---|---|
| `bigorna_rua` | Tomé, ferreiro que trabalha para a loja e não tem porta | está perdendo a vista (14, `vista`). Quer a bigorna de Ferroem para refazer, de noite, a espada torta que Simão pendurou, enquanto ainda enxerga o aço. O segundo sinal ("a oficina do outro") é verdade, e não é ambição: a vila viu a luz acesa. **A saída boa não está na tabela:** se Ferroem fecha a obra com ele (1 bloco), Tomé a leva a Simão, e o passo zera por um ano. É a mesma encomenda dos olhos (14 §2, 3): um fio só, contado uma vez |
| `cadeira` | na taverna de Tisso, a cadeira é de um homem que não volta há dois anos. Tisso deixa o copo cheio | é Pascoal, mercador: está vivo, em Ribeira da Névoa, e tem vergonha. Quem senta ali sem perguntar de quem era leva o primeiro sinal na mesma semana |
| `cadeira` | na de Águeda, a cadeira é de qualquer um | Águeda vende a hora em que cada um chega. É a taverna mais barata, e a pior para ter inimigo |
| `ouvido` | a oferta natural é gente de fora que gosta dele. Isabel oferece-se para "guardar as cartas" | as cartas que passam por ela são lidas: o passo anda em dobro, e a mentira que volta tem a letra dela |
| `banco` | não há aprendiz de forja na cidade. Vem Hugo (19, Pedra Verde), Adelaide (19, Pedra Velha) ou Gilo (19, Castro Branco), por `sorte`. Os dois últimos são casados: só vêm com o sim do cônjuge | Adelaide é de Pedra Velha, a terra de Ferord: conheceu a forja da família e já viu aquele jeito de bater. Percebe quem Ferroem foi antes que ele conte. Não pergunta: guarda, e é por isso que é a melhor |
| `corvo` | é o mesmo que os guardas alimentavam no tempo do saque de 1194 | junta selo morno. O sexto achado `vidro` é metade de um lacre do Primeiro Credor |

## 3. A voz no chão (`barganha_chao`)
Não é a morte. É **o Selo de Quitânia** (o núcleo do bicho pensante, `12_SO_O_MESTRE.md`). Quem está no chão está devendo tudo, e ele só sabe falar com quem deve. Toma a coisa no lugar da vida e escreve num cordão: o que se perde na barganha **não some: fica em penhor**, em Mealha, no cordão velho e sem nome.
- Os seis penhores estão lá de verdade: o olho num vidro, os anos num nó que não envelhece, o nome numa folha em que falta o de quem lembrou, a voz num sino sem badalo, os dedos em cera, a peça ainda quente.
- **Três pistas, de fontes diferentes, uma por capítulo.** (1) A frase da oferta é sempre de contrato: "aceita, ou lê primeiro?" (parece delírio). (2) Ernesto tem, no pulso, a marca de um nó que ninguém fez; quem conhece Quitânia estranha. (3) No Muro, o nome de Ferroem com a data do dia em que ele caiu, e a letra do Primeiro Credor.
- **Resgatar:** vai-se lá, e o preço é outra coisa que doa igual, ou escrever "quite" no cordão dele. Escrito, todos os penhores voltam a todos, a barganha acaba no mundo inteiro, e quem está caído morre como sempre se morreu. É uma escolha de verdade: ele salva quem perdeu e tira a rede de quem ainda vai cair.
- Ele não é cruel. Se Ferroem perguntar "por que me deixa viver?", responde a verdade: "vivo, o senhor ainda pode dever."
- Nunca oferece "sempre" (o contrato que ele não aceita). Um jogador que responda "para sempre" à oferta o faz recuar: morre-se, ou acorda-se sem perder nada. Decidir com o dado do mundo: 1 em 2, uma vez na vida.

## 4. O que está por baixo de outras
- **`sonho_ferro`:** o sonho de um núcleo é a frase dele (`03_SO_O_MESTRE.md`). Vale como UMA das seis, e conta para a regra "uma por capítulo". Com `despertar` 40 ou mais, a matéria sem núcleo também sonha: sempre o mesmo barulho de escama. Quem dorme com qualquer ferro da serra nessa altura ouve alguém chorando, e pensa que é o dragão com fome.
- **`mao_brasa` no grau 3:** é a mão que a bigorna da forja funda de Grundar reconhece (tronco §3, item 5). Ela não abre a porta: sem ela, quem encosta na bigorna se queima. O traidor tem a matriz e não tem a mão: por isso nunca conseguiu usá-la.
- **`voto_velho` no grau 3, voto da lâmina:** Urka fez o mesmo voto, e o quebrou na noite em que assinou a obra do aprendiz. Só um ancião anão o sabe; diz depois que vê Ferroem recusar uma espada linda.
- **`boca_tumulo`:** os dois primeiros segredos à mão são os pedidos abertos, e são DIFERENTES (14 §3): a caixinha de Constança e as cartas de Eulália. Guardar os dois até o fim já dá o primeiro grau. A armadilha de cada um está lá; quem conta o de Eulália para o bem de alguém zera a boca, e é o caso em que contar pode ser o certo.

## 5. A mão de fora
- O mandante é sempre alguém que já existe: desafeto ou rival vivo primeiro; depois, com fama 40 ou mais, a Casa-Mãe (tronco §4), que não quer destruir o combinado: quer comprá-lo. No passo 2, aparece um homem educado que paga a dívida do outro lado. O aprendiz, o inquilino ou o mineiro continuam ali, iguais, e passam a dever a outro.
- **O lacre morno é uma pista só, repartida com a 14 (§5) e a 12.** Aparece uma vez por capítulo, venha de onde vier. Se já saiu por outra área, aqui o rastro é só a bebida paga. Não apontar.

## 6. O falsário da `parte`
- É registro da 16 (`16_SO_O_MESTRE.md` §2 e §3): quem é, que caixa tem e o que há nela, está lá. A quebra da `parte` só pergunta a `oficina_viva` quem é, e nunca faz outro. A rival da 14 (Herarina) assina o próprio nome: não é falsária.
- As caixas de **sinais prontos** vieram de um tropeiro. O de Ferroem é o mais novo. O lobo de Urka (tronco §3, item 1) sai por UM lugar só: antes de o narrar, `tramas.marca_vista(E, fonte)` (15). Quem faz os sinais escolhe cedo demais, e acerta: há um que ainda não é de ninguém. Se a falsária for a do §3 da 16, vale o que está lá; se o registro for de outra pessoa, é o de um aprendiz de 14 anos. Um só.
- Pô-lo no banco é a melhor saída da lista: ele sabe de onde a caixa veio, e só conta depois da terceira lição.

## 7. O fundo da `meia`
- Fundura 6: a pedra desconhecida é o que a área 1 pôs naquele ermo. Fundura 10: a parede dá num corredor cortado por gente, alto demais para anão: a boca de cima de uma obra velha (área 13). Se nada estiver desenhado ali, é um cocho de pedra com carvão ainda seco: alguém trabalhou ali depois que a serra foi fechada.
- O mineiro que ouviu a parede "respirar" diz a verdade. Com `despertar` 40 ou mais, a respiração tem ritmo, e é o mesmo em toda mina do mundo, na mesma hora.
- Quem cavou e tirou o homem vivo: na cama do santuário, ele devolve a picareta e diz que lá dentro havia alguém batendo de volta. Não era o jogador.

## 8. A peça que fica
- Peça com núcleo deixada em altar sossega: `despertar` −1 a cada 91 dias, enquanto ninguém a usa em luta, sempre por `nucleos.desperta_ef(E, 'altar/IID/N', -1)` (N = a quantos 91 dias vai; aceito pela 3). Não dizer. O sinal é a gente dormir melhor perto dela.
- Ela nunca é do lugar para o núcleo: no segundo ano, uma criança repete dormindo a frase dele.
- Peça de fado no altar de uma cidade com senhor: ninguém mente diante dela, e Gilela evita passar por ali. É pista do que ela esconde (12, 14), e motivo de mandar buscá-la.

## 9. O fogo de noite
- Se há inimigo com nome, foi ele. Se não há, foi a chaminé, e o Mestre diz isso com clareza: nem tudo tem culpado.
- Quem salva a pessoa e perde a melhor obra vê a obra de novo: alguém a tirou das cinzas e a tem, torta, na parede. Não sabe consertar e tem vergonha de devolver.

## 10. Como narrar
- **Da vida:** pelo corpo, em três frases: o gesto, o que ele não sentiu, o que perdeu. Nunca o nome antes do gesto. **De regra:** na primeira vez que age, espanta também quem a tem.
- **Combinado:** o sinal é um gesto no meio de outra cena, em uma frase, e a cena segue. O segundo é dito por quem não ganha nada com isso. Na quebra, o outro lado fala primeiro e tem razão em alguma coisa. Nunca dizer "combinado", "passo" nem "porta" dentro da cena. Quando a saída é a **c**, por silêncio, a notícia chega pela boca de um terceiro, dias depois, já acabada.
- **A barganha** é a única cena do jogo sem pressa: o som some, a voz é educada, e as três coisas são ditas pelo nome comum. Se sair `nome`, dizer só "uma pessoa que lhe quer bem": ele não sabe qual, e o jogador também não, até vê-la passar.
