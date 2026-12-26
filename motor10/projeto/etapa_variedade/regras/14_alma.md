# 14a. A ALMA DE CADA PESSOA (`alma.py`, `tabelas_alma.py`; prova: `provas_alma.py`)

**Em uma linha:** cada pessoa quer uma coisa, teme outra, tem um limite que não cruza, esconde uma terceira, deve a alguém e fala de um jeito só dela; quem descobre isso pede melhor, luta melhor e paga por isso.

## A regra
1. **Todo mundo tem alma,** escrita no dia em que a etapa entra (quem nasce ou chega, na virada seguinte): o que quer, o que teme, o que nunca faz, o que esconde, a quem deve, como fala. No mesmo lugar ninguém passa de duas vezes a mesma coisa. Nenhuma linha de amor existe com menor de 20 anos, de lado nenhum.
2. **O jogador só vê o que descobriu.** O resto é "?". `python3 alma.py entre PID` mostra, em até 8 linhas, o que há entre os dois: o gesto, as farpas, a promessa, a paga devida, o que se sabe e o que falta.

### Como se descobre
| Parte | Como | O custo |
|---|---|---|
| como fala | a primeira conversa | nada |
| o que quer, o que nunca faz | `alma.py pergunta PID quer` (ou `nunca`): pedido pequeno. O amigo conta o que quer sem dado | uma pergunta destas por pessoa por dia; ganhar por pouco faz a pessoa lembrar (−1) |
| a quem deve | `pergunta PID deve`: pedido médio | o credor, se mora ali, fica sabendo (−1) |
| o que teme | `pergunta PID teme`: pedido médio | no duro, falhar ofende |
| o que esconde | **três pistas**: o sinal, a voz, a prova. De frente (`pergunta PID esconde`), só com ao menos uma pista na mão, e é pedido absurdo (grande, para o amigo do peito) | 1 bloco; quem diz não só torna a ouvir essa pergunta daqui a 28 dias |

Toda pergunta mostra a chance antes: `... conta`; sem o `conta`, o dado rola, com a mesma conta.
- **O sinal:** `alma.py olha PID`, 1 bloco, o maior entre Percepção e Empatia contra 24 + 2 por peso do segredo. Dá a família: sangue, prata, morte, coração, nome ou lei. Um sinal em cinco engana. `olha PID conta` mostra a chance sem gastar o bloco, como uma faixa (do segredo leve ao pesado): o número exato diria quanto pesa o que ela guarda.
- **A voz:** `alma.py pergunta OUTRO voz de=PID`, 1 bloco, ganhe ou perca: quem sabe ou desconfia; no mesmo lugar, também o taverneiro, a criança e quem anda de madrugada. A voz acerta sempre. Uma vez em quatro, alguém leva a pergunta ao dono (−1); a tela do `conta` diz isso e o bloco. Com o tempo cobrado nas duas pontas (aqui e na pergunta de frente), quem não faz outra coisa por 10 dias, na praça dele, sai com menos de um quarto dos segredos do lugar (medido na A12, também com o personagem do save).
- **A prova:** a coisa que fica (um papel, um frasco, uma marca), achada em cena. O Mestre a escreve: `alma.py olha PID prova "como a achou"`.
- **Com duas pistas,** `alma.py acusa PID` mostra três nomes possíveis (só com o olhar, dois da família que o gesto deu e um de outra, quer o gesto engane, quer não; com a voz, os três da família certa), e `acusa PID NOME` acusa. Certo, abre tudo. Errado, −3, e a pessoa se fecha por 28 dias. **Com três,** está sabido.

### Como se usa (`alma.py toca PID quer|teme|esconde`, antes do `fala.py conta`; vale um pedido, no mesmo bloco)
| O que se toca | Soma | O preço |
|---|---|---|
| **promete** o que ela quer | +4 | é PROMESSA, de 28 dias (nos desejos de esperar, o prazo deles e mais 7). Cumprida, ela paga. Vencida, −3 e a farpa "faltou com a palavra" |
| **aperta** onde ela teme | +5, só no duro | ela cede e lembra (−2). Com rancor 30 ou mais, faz o mesmo com você: um pedido na caixa, e a prata ou o seu nome |
| **usa** o que ela esconde | +6 | −2 cada vez. Da segunda em diante, 25% por semana de ela fugir, queimar a prova, ou contar tudo na praça (e você fica com fama −2) |

Tudo o que esta área soma num pedido (isto, a farpa, a carta, a apresentação) fica entre −6 e +6.
- **Calar:** `alma.py cala PID` ("eu sei, e não conto"), sem dado. 28 dias sem nada sair rendem a lembrança (peso do segredo + 1) e uma paga: ela conta outro segredo. O mesmo segredo se cala uma vez só. Quem cala muita coisa é lembrado por todos, mas só três rendem a paga a cada 28 dias.
- **Contar:** `alma.py solta PID A_QUEM` (com `conta` no fim, só mostra a chance). O segredo sai, e o que ele faz acontece de verdade: laço que rompe, credor que chega, guarda que pergunta, gente que foge. Ela descobre que foi você em 40, 60 ou 80% das vezes, conforme o peso: −5 e a farpa.
- **Quem vem atrás** de alguém chega em até 28 dias. Com você por perto, é pergunta: pagar, esconder (com um amigo que tenha palheiro ou leito), dizer onde dorme, ou não se meter. Longe, a pessoa paga ou foge.

### O papel da dívida
`alma.py compra PID`: prata, aluguel ou enterro, por 80% do valor, com quem tem o papel. Depois, `alma.py papel PID`: **cobra** (quatro semanas, do que ela tiver), **usa "o pedido"** (um serviço, sem dado, até um pedido grande; −2, e o papel morre) ou **rasga** (+3, e o papel morre). O terceiro papel comprado faz de você o credor da praça: quem nunca nega pão nem cobra viúva passa a olhar torto (−1).

### A paga (`alma.py recebe PID`, uma vez; sem dizer o quê, só explica)
favor do ofício, sem troco · uma lição sem prata · guardar uma peça sua por 91 dias (`peca=`; buscar: `volta`) · falar por você (três pessoas largam o que era só ouvir dizer) · fiado, até 60 de prata por 28 dias (`n=`) · apresentar você a alguém (`a=`, +6 no próximo pedido) · uma pista de outro · um segredo.

### Na luta
- **O medo:** treze dos medos valem na luta. Com aquilo na cena (o fogo, o escuro, o lugar fechado, quatro inimigos, estar só, a farda...), a coragem perde 4. Se mais gente do mesmo lado teme o que está na cena, o medo se divide: −2 em cada um de dois, −1 em três ou mais; o do líder conta como dividido, porque já pesa em todos. **A resposta:** o líder, ou um amigo dele, de pé e a até 2 casas: o medo não pesa.
- **O medo vencido** (o Mestre diz quando: `cumpre PID medo "como"`): diante daquilo, coragem +2.
- **Quem nunca deixa um dos seus para trás:** coragem +4 com um aliado caído.
- Vale igual para o companheiro e para o inimigo. Nada disto muda acerto, dano ou defesa.

### Os novelos
Em todo lugar com cinco vivos ou mais há três pessoas presas umas nas outras. Um dia o caso vai à rua, e sobe a cada 91 dias: fala, prejuízo, sangue. Quem é visto ajudando um lado perde o outro (−1, e 28 dias sem favor). Há três fins: um vai embora, o outro vai, ou os três ficam, e isso custa a você.

## O mundo faz igual
Duas almas andam por semana, uma onde ele está e uma fora: primeiro o gesto na rua, depois um preço pago, e então a pessoa consegue, perde ou recua. O que você aprendeu é o que mais se mexe. Quem demora acha o caso resolvido por outro, e a paga é do outro. De 4 a 6 vezes por ano um segredo pesado, que alguém já sabe, sai sozinho (o que você prometeu calar, só depois que o calar já rendeu). Quem manda trair, quem recruta e a casa que chantageia usam o mesmo ponto fraco que você usaria.

## O Mestre, em cena
- Antes: `python3 alma.py cena` (até 6 pessoas dali: a fala, a frase, o desejo, o limite, quem não se bica com quem). Uma pessoa a fundo: `alma.py ver PID`. As duas saídas são SÓ O MESTRE.
- `diz PID`: a frase do jeito dela, e conta a conversa do dia. `diz PID mentira`: a partir da terceira conversa em dias diferentes, o jeito quebra; antes disso, o jogador não tem como notar, e o comando avisa.
- `cruza PID "o pedido"`: o pedido esbarra no limite. A cena para, nada rola, e a razão sai na fala dela. Se ele cruzar o limite na frente dela: `cruza PID "o ato" visto` (−3).
- `cumpre PID "como foi"`: o desejo que só a cena mostra. Os outros o mundo mede sozinho, e o comando recusa.
- `novelo LUGAR`: as três pessoas, os três fins. `novelo LUGAR a|b|c "como foi"` fecha; `novelo LUGAR ajuda PID` é ser visto ajudando.
- O jogador escolhe a letra; quem roda é o Mestre. Ofereça `toca` só depois do primeiro desejo lido, e o papel só quando alguém o oferece.

## Como narrar
- A alma aparece no que a pessoa faz com as mãos enquanto fala de outra coisa. O sinal é um gesto no meio, sem pausa depois. Nunca dizer "ele esconde algo", nem inventar sinal por conta própria.
- Três falas no jeito dela antes da primeira quebra. Sem isso, a quebra não vale.
- O limite se mostra em coisa pequena primeiro (não aceita troco errado), e só depois na grande.
- Um segredo aberto por vez na mesa. Se dois amadurecem juntos, o de peso menor espera.
- Quem tem segredo não é mau: há um dia ruim por trás.

## O que as outras áreas chamam
Leem: `de(E, pid)` · `motivo(E, pid)` · `novelos(E, lid)` · `pedido(E, q, m)` · `alavanca(E, pid)` · `choque(E, a, b)` · `sabe_parte(E, eu, pid, parte)`. Sem o marco ou sem a alma, devolvem vazio.
Escrevem (devolvem os efeitos para o evento de quem chama; `ja=` são os que já vão nele): `paga_ef(E, pid)` · `sabe_ef(E, pid, quem)` · `sai_ef(E, pid)` · `cumpre_ef(E, pid)` · `desejo_ef(E, pid, k, alvo)` · `passo_ef(E, pid, r)` · `novelo_ef(E, lid, n)` · e, dos laços, `farpa_ef`, `grato_ef`, `porta_ef`, `visto_ef`. Ninguém grava `marca.alma` por fora.
