# 13 · AS OITO MASMORRAS COM PASSADO E A FOLHA (terras_passado.py)
*(O número de cada coisa mora em `tabelas_terras_passado.py`. A prova: `provas_terras_passado.py`. Os lugares com regra: `13_terras.md`. Os veios e quem vai no lugar dele: `13_veios.md`.)*

**Em uma linha:** as masmorras prontas têm uma história escrita na parede, para quem sabe ler; quem a lê acha outras portas e outros jeitos de acabar com elas, e o que ele põe no papel anda pelo mundo.

## A regra
### Ler a parede
1. **Uma linha de graça por sala,** quando ele entra com luz: há ferro batido de propósito, ossos postos e não caídos, letra na parede. Só o sentido.
2. `terras.py le` (1 lance, sem dado): lê **quem está ali e entende daquilo**. A melhor pessoa do grupo serve.

| Olho | Quem o tem (basta um dos três) |
|---|---|
| ferro | forja 2 · ferreiro, aprendiz · anão |
| pedra | coleta 3 · mineiro · anão |
| osso | cura 2 · curandeiro, benzedeira, bruxa, druida |
| letra velha | arcano 2 · escriba, mago, sacerdote, ancião, nobre |
| rito | fé 2 · sacerdote, benzedeira |
| rasto | caça 2 · caçador, druida · orc, meio-orc, goblin |
| esconderijo | manha 2 · ladino · pequenino |

3. **Sem o olho certo, lê-se metade** (vale meia marca). `le copia=1` leva a cópia para fora: mais 1 lance e 1 papel. Num povoado, `terras.py mostra PESSOA MASMORRA@N` a completa: 1 bloco e 6 de prata, de graça para o amigo (afeto 40). **O preço é que essa pessoa passa a saber.**
4. No escuro não se lê. Marca que alguém pisou antes só dá a metade, para sempre.

### Concluir e contar
1. Com três marcas (no Covil dos Sinos, duas), a pergunta mostra três respostas. `terras.py conclui MASMORRA a|b|c`. **Ninguém lhe diz se é a certa.**
2. `terras.py conta MASMORRA`, em praça (1 bloco), solta a história com o nome dele. Certa: fama +3, e em 5 a 15 dias alguém vem ouvir. Errada: fama +1, e toda semana há 1 chance em 8 de alguém provar o contrário. Aí são −6 de fama, uma farpa em até dois que a repetiram, e a página certa no caderno dele.
3. `terras.py desdiz MASMORRA`, antes de cair: −1 de fama, e acabou.
4. A missão de investigar aceita a conclusão dada, seja qual for. A entregue corre como a contada em praça.

### As outras bocas
1. Há masmorra com mais de uma entrada. A tela não diz quantas, nem que faltam. Uma boca se aprende por uma marca, por procurar na sala dela, por uma folha, por uma pessoa, ou por passar.
2. `masmorra.py descer MASMORRA boca=b`, de onde ela fica: começa-se na sala em que ela dá. `sair` na sala de uma boca conhecida sai por ali, e o grupo aparece do lado de lá. Algumas têm guarda ou condição, e a tela diz qual. Da soleira, quem vai na frente vê sempre o chão armado da primeira sala: o grupo para ali, e pode desarmar, contornar ou sair.
3. **Boca aberta trabalha sozinha.** Por semana, 5% de o que vagueia sair para o ermo do lado; se outros sabem dela, 10% de um rival descer por ali.
4. `terras.py tapa MASMORRA BOCA` (1 bloco e 1 madeira, ou 4 pedras quando houver pedra): não passa mais nada. `tira=1` desfaz.

### Os outros fins
1. Limpar, sempre dá. `terras.py fins MASMORRA` mostra os outros jeitos que ele já pode fazer, e com que custo; o que só lhe falta uma coisa sai com o nome e a falta; o resto é "?". Quem não leu nada só vê "limpar".
2. `terras.py fim MASMORRA QUAL` faz: gasta, e o que tem de voltar volta, daqui a dias ou meses. Uns fecham a masmorra; outros não. O que não se desfaz pede `sim=1`.
3. **O fim que depende da história depende da certa.** Com a errada, gasta-se tudo e nada acontece.
4. O fim conta: a frente de guerra que saía dali para, a missão de limpar aceita, o rival não desce mais.
5. **O rival também acaba com ela.** Se ele limpar primeiro, alguns fins morrem. Em cada masmorra ele pisa até duas marcas que ninguém leu.

### O risco na parede e o barro
- `terras.py risca "até 60 letras"` (1 lance, com luz): fica na pedra; cabem três por sala, e o mais velho some. Rival que lê desce melhor (+0,05), e quem ele manda descer também. Com `falso=1`, um rival em dois volta sem nada naquela semana.
- O golem de barro obedece à letra. Quem leu a ordem na parede: `terras.py ordena passa` (1 lance), e ele deixa passar. Quem a leu e tem alguém que entende de ferro: `ordena segura` (2 lances e a matéria), e ele não larga mais a parede. Letra errada acorda.

### A folha
`terras.py papel N` compra papel (2 de prata; até 10 folhas). `terras.py desenha LUGAR` (1 bloco, com luz) põe no papel o que ele sabe dali:

| Traço | Para quem leva a folha | Se ela vazar |
|---|---|---|
| caminho | 1 bloco a menos na ida (mínimo 1; não soma com a Picada) | em 20 dias, bando no trecho |
| boca | desce por ela sem ter ido lá | rival desce por ali |
| veio | quem ele manda acha o veio | alguém cava antes |
| perigo | na primeira descida, ninguém é surpreendido | nada: avisar é de graça |
| abrigo | metade dos encontros da noite naquele trecho | uma noite em quatro, já há gente lá |
| gente | nada | em 20 a 40 dias, alguém vai cobrar |
| dúvida (no comando, com acento ou sem) | só serve para cruzar | nada |

1. **A tela pergunta** antes de pôr gente, veio ou boca. `sem=TRAÇO` deixa em branco; o branco se vê na folha, e quem a recebe pergunta por quê: `diz=1` conta, `cala=1` custa 3 de afeto.
2. **Onde a folha está decide se vaza,** por semana: na bolsa, 0; em casa, 1%; com outra pessoa, 4%, por pessoa. Aberta na mesa de uma taverna, 5%, uma vez por taverna. Vendida, vaza na hora.
3. `da LUGAR PESSOA` · `vende LUGAR PESSOA` (mercador, escriba, gente de guilda: 4 de prata por traço, 12 por veio ou boca; sai do bolso do comprador) · `copia` (1 bloco, 1 papel) · `guarda` e `pega` (em casa) · `queima` · `folhas` · `mapa` (o desenho, só com o que está nas folhas dele).
4. `desenha LUGAR falso=TRAÇO` põe um traço errado. Quem lê letra velha percebe uma vez em duas, e fica a farpa.
5. `terras.py cruza LUGAR LUGAR` (1 bloco): duas folhas lado a lado podem dizer o que nenhuma diz sozinha. As que não se encontram, só de novo daí a 7 dias.
6. **Morreu:** a folha da casa passa ao herdeiro; a do corpo fica onde ele caiu, e `pega LUGAR` a traz. As páginas do caderno, não.

## O mundo faz igual
O rival desce, pisa marca, lê risco, usa a boca falada e limpa primeiro. Quem completou a cópia sabe, e pode contar. A folha que corre põe bando, cobrador e concorrente no lugar, no prazo dela. Um dia, depois da primeira descida numa das oito, uma pessoa lhe pede o mapa de lá, e outra pede que não o faça.

## O Mestre, em cena
- A marca se conta pelo que se vê, e depois se cala: "a tranca foi batida por fora". Não explicar, não somar por ele.
- **Nunca dizer "você acertou"**, nem com a cara. Quem conclui errado e conta deve ser aplaudido na praça: é assim que história falsa funciona.
- Lembrar que ler pede gente: "quem trabalha ferro saberia dizer". Um ferreiro ou uma benzedeira na companhia passa a valer uma descida.
- Se ele procurar outra porta, é `masmorra.py procurar`. Não dizer que há, nem que não há.
- Quem vem à porta por causa disto entra na caixa, com prazo de 14 dias; a última letra é sempre deixar passar, e não custa nada.
- `terras.py fins` é do jogador: pode ler em voz alta. O que está em "?" fica em "?".
- O bloco do Mestre na MESA traz a certa e o que falta ler. Isso não vai à mesa.
