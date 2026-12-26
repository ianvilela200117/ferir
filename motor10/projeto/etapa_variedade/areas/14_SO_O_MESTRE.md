# 14 · GENTE E RELAÇÕES: SÓ O MESTRE (o jogador não lê; não se conta nem em resumo, nem em mensagem de commit)
Os moldes e as regras estão no `14_gente.md`. Aqui: o código que o programador copia (§1), os casos do save (§2 a §5), o que liga a gente ao tronco (§6) e como narrar (§7). **O save manda:** quem morreu ou mudou antes da entrada sai da lista, e nada aqui acontece sozinho.

## 1. Para o código (o bloco `ALMA` de `tabelas_segredo.py`: `ALMA = dict(FIXAS=…, FIXAS_FORA=…, …)`, sem comentário)
`FIXAS`: q desejo:alvo · m medo:alvo · s segredo:com · d dívida:a quem · f fala · n limite · `t` troca o texto do segredo. Passam por cima dos portões e contam para o "não repetir". Alvo `-` é "fora do mapa de hoje".
```python
FIXAS = {
 # Vale do Corvo
 'gilela':    dict(q='coroa', m='sangue_meu:hilda', s='penhor:fausto', d='prata:fausto', f='cerimonia', n='joelho', t='para pagar a guerra, deu em penhor as portas da cidade: o papel está com {com}, que só o guarda para outro'),
 'fausto':    dict(q='lucro', m='grandes', s='de_noite:osoro', d='silencio:gilela', f='conta', n='palavra', t='não é dono do que vende: mede a cidade para quem comprou o papel, e enterra um marco por mês, de luva, no mato'),
 'pedro':     dict(q='bicho_meu', m='escuro', s='viu:fausto', d='berco:herorino', f='so_entre_nos', n='mentir_morto', t='quando se perdeu, viu um homem de luva fina enterrar uma pedra riscada, e o homem lhe deu um doce para calar'),
 'herorino':  dict(q='muralha', m='vazia:pedro', s='posto:nuno', d='nome:nuno', f='repete', n='para_tras', t='na madrugada em que Cecília morreu, ele tinha saído do portão por uma hora, e {com} assinou o turno mesmo assim'),
 'simao':     dict(q='ultimo', m='mortos', s='calou:tome', d='ofensa:tome', f='pergunta', n='mal_feito', t='um núcleo falou com ele na bigorna, uma vez, e pediu. Ele entregou a peça assim mesmo'),
 'tome':      dict(q='obra', m='inutil', s='vista:simao', d='aluguel:gilela', f='comida', n='viuva'),
 'taskar':    dict(q='capa', m='fechado', s='anota:eu_3', d='vida:tarvok', f='da_terra', n='nome_dele', t='foi mandado para o sul com prata que não é dele: encomenda a mesma espada a cada ferreiro que ouve no compasso certo, e escreve para a serra o que achou'),
 'ursula':    dict(q='dever_nada', m='farda', s='matou:-', d='vida:eu_3', f='nega_antes', n='de_pobre'),
 'nara':      dict(q='ensinar', m='so', s='peca_alheia:-', d='vida:eu_3', f='corrige', n='sem_pedir'),
 'vesanado':  dict(q='nome_limpo:eu_3', m='cobranca', s='assina:-', d='prata:-', f='oferece', n='mentir_morto', t='o nome com que assina custa juro por lua, e ele não sabe a quem paga'),
 # Várzea Brava e Coval do Vento
 'eulalia':   dict(q='perdao:eu_3', m='vazia:eu_3', s='irmao:eu_3', d='silencio:lino', f='o_morto', n='mentir_morto', t='criou Ferroem como filho, e é a irmã mais velha: mesmo sangue, mais curto'),
 'lino':      dict(q='de_pe:dulce', m='esquecer', s='os_velhos:-', d='silencio:eulalia', f='pela_metade', n='nomes'),
 'constanca': dict(q='livre', m='cobranca', s='fugido:-', d='vida:eu_3', f='reza', n='palavra', t='fugiu de um contrato de Quitânia levando o próprio papel: quem tem o papel na mão é dono dela, pela lei de lá'),
 'felicia':   dict(q='verdade', m='sonho', s='os_velhos:-', d='enterro:irania', f='ditado', n='crianca'),
 # Castro Real, Ponte da Cruz
 'boskul':    dict(q='quieto', m='trovao', s='os_velhos:-', d='vida:serafina', f='colheita', n='hospede'),
 'gilelina':  dict(q='partir', m='mortos', s='os_velhos:-', d='semente:-', f='baixo', n='palavra'),
 # Ribeira da Névoa
 'davi':      dict(q='cair:baltasar', m='sangue_meu:gilanado', s='jogo:rosareu', d='aposta:inacio', f='ri_no_fim', n='pao'),
 'baltasar':  dict(q='perdao:davi', m='gostar', s='descrente:-', d='ofensa:davi', f='baixo', n='palavra'),
 'gilanado':  dict(q='de_verdade', m='riso', s='viu:baltasar', d='berco:rosareu', f='repete', n='mentir_morto', t='viu a luta do começo: a primeira faca foi de Justa, e Davi mandou calar'),
 # Várzea da Névoa, Castro do Sal
 'danano':    dict(q='saber_morte:eu_2', m='so', s='nao_quer:-', d='silencio:-', f='pela_metade', n='para_tras', t='não quer ofício nenhum: anda atrás de quem lembra o irmão, e tem medo do dia em que a lembrança errar'),
 'herarina':  dict(q='obra', m='grandes', s='dom:-', d='prata:-', f='maos', n='mal_feito', t='na Noite da Maré acordou sabendo mais do que remendar: a mão bate num compasso que ninguém lhe ensinou'),
}
# o 40º segredo (junta-se a SEGREDO; mesmo formato de 9 campos): peso ×3 no ancião com menos de 50 anos
SEGREDO_RESERVADO = "os_velhos | sangue | S | - | - | 3 | é o mais velho do lugar porque os de verdade saíram todos numa noite, e pediram que não contasse | uma lista de nomes na viga | noticia; nasce saber_morte"
# as 13 de peso da 12 (sem o segundo dono; o segredo é o texto do 12_SO_O_MESTRE, peso 3; sem texto lá, nenhum)
FIXAS_FORA = {
 'isaura_serenal': dict(q='cargo', m='multidao', d='vida', f='seco', n='pao'),
 'bartolo_cinzel': dict(q='nome_casa', m='sangue_meu', d='ofensa', f='maos', n='mal_feito'),
 'severo_luzarte': dict(q='saber_morte', m='sonho', f='pergunta', n='palavra'),
 'aldonca_penaforte': dict(q='nome_casa', m='cobranca', f='conta', n='joelho'),
 'gualter_mealheiro': dict(q='dever_nada', m='vazia', d='berco', f='cerimonia', n='de_pobre'),
 'ilduara_trigal': dict(q='livro', m='fome', d='semente', f='corrige', n='pao'),
 'hurdum': dict(q='ensinar', m='inutil', d='nome', f='seco', n='nome_dele'),
 'kreldia': dict(q='muralha', m='esquecer', d='semente', f='colheita', n='para_tras'),
 'ulgrek': dict(q='quieto', m='mortos', d='silencio', f='pela_metade', n='crianca'),
 'hargia': dict(q='muralha', m='vazia', d='vida', f='alto', n='para_tras'),
 'tiberio': dict(q='obra', m='grandes', d='nome', f='ri_no_fim', n='matar'),
 'sabina': dict(q='dever_nada', m='cobranca', d='vida', f='cerimonia', n='hospede'),
 'nessico': dict(q='de_pe', m='inutil', d='oficio', f='ri_no_fim', n='de_pobre'),
}
RIVAL = 'herarina'
MANDANTE = ('fio', 'casa_mae')      # preso_na_divida e tem_um_dos_meus: o inimigo do fio, se vivo; senão a Casa-Mãe (pid None)
DESTINO = dict(vale_do_corvo='r_quitania', castro_real='r_quitania', varzea_da_nevoa='r_orvalia', ribeira_da_nevoa='r_orvalia', castro_do_sal='r_mares', pedra_velha='r_mares')      # antes: anão, 'r_grundar'; lugar fora daqui, o reino mais perto
PLANTA = dict(r_orvalia='altar', r_quitania='carga', r_mares='beco')      # Grundar não planta: cala a `bancada` por 28 dias. A frase plantada sai igual em toda boca
CHAMADO = dict(acima=60, cada=91)      # um dono de `os_velhos` por vez: `lugar` = charneca_dos_sinos, evento `mestre`; vivo
```
`os_velhos` só cai em papel `ancião`. `nasce saber_morte` (acrescentar a `SAI`): duas pessoas do lugar trocam o desejo por `saber_morte`. `livre` em Constança não é casamento: o texto dela é "não ser de ninguém no papel". Cecília morreu no Dia 176.
**Idade que o gerador deixou torta:** Gilanado (12) e Justa (24), Pedro (5) e Herorino (20): criação, não parto. Justa o apanhou na estrada aos dezessete; Herorino ficou com o filho de quem o portão não abriu. Nos dois casos, dói mais.

## 2. Os novelos à mão
1. **As portas penhoradas** (Gilela, Fausto, Pedro). A capital já tem dono no papel. Cada marco enterrado é um pedaço medido; quando o último fechar a volta, a Casa-Mãe cobra, e a guerra dos Astolan vira detalhe. Pistas: o doce que não se vende em Belogar; um marco achado no mato; Gilela muda de assunto quando se fala em consertar portão. Leitura errada boa: Fausto é espião dos Astolan. Escolhas: levar o menino a depor (perigo para ele), comprar Fausto (a palavra dele vale), desenterrar marcos à noite (cada um adia uma lua).
2. **A espada que ninguém quebrou** (Davi, Baltasar, Gilanado; as duas farpas `mao_armada`). No Dia 376 Baltasar matou Justa com a espada Incomum que Ferroem forjou (i1218, Vampira). Ele é grato, confia, e tem um pedido aberto até o Dia 454.
   - O jeito certo passa por Baltasar, que tem a espada na mão, e ela cura quem fere: não quer largar. Pedir, tomar, comprar ou contar a Davi onde ele estará são quatro fins. Cumprir o pedido dele à vista de Davi põe `outro_lado` por cima.
   - **A primeira faca foi de Justa.** Gilanado não mente sobre morto: perguntado direto como ela morreu, diz, na frente de quem for. Contar limpa Baltasar e tira do menino a única raiva que o segurava. Não tira a farpa.
   - **A virada:** Baltasar é curandeiro, e desde então atende sem cobrar, à noite, na porta dos fundos da taverna de Davi. Davi não sabe quem é.
   - Pistas: Davi serve todo mundo e pula o copo de Ferroem; a boca `menino` de Ribeira é Gilanado, e o detalhe que conta é sempre sobre a espada. Aos 13, com a farpa, ele encomenda uma faca, por outra mão, a Ferroem. Fim bom e caro: a espada partida vira a dobradiça da taverna. Fim ruim: o desafeto mais jovem do jogo, e ninguém torce contra.
3. **A encomenda dos olhos** (Tomé, Simão, quem forja). Tomé pede ajuda com uma obra "por cansaço". Quem ajuda percebe pela brasa. Simão lhe deve uma desculpa e não sabe que tem pouco tempo: depois de certo dia, Tomé não verá o rosto dele.

## 3. O que há nos dois pedidos abertos
- **A caixinha de Constança.** Dentro está o contrato dela. O lacre é sempre morno, e chama: em noite sem lua ela vem pedir a caixinha de volta, com a voz certa e os olhos errados. Por isso avisou "nem se eu mesma pedir". Quem entrega antes da hora a perde: em 28 dias chega quem a leva. Quem abre lê o nome dela e, pela lei de Quitânia, é o dono. Destruir o papel não a solta: a dívida passa a quem o destruiu. O fim bom é um só, e longe: o papel rasgado no balcão onde foi assinado. É a primeira vez que o jogador segura uma pessoa na mão.
- **As cartas de Eulália.** Vão para Lino, o único que sabe o que está no livro da casa. O registro diz filho; as contas não fecham: ela tem 36 anos, ele 31, e a casa dos Matos começa quatro anos DEPOIS dele. O pai dos dois era de passagem, e o compasso do martelo veio dele: é por isso que Irania reconheceu a batida de Ferroem e nunca a dela. Nada na crônica se desmente: "é do meu sangue" é verdade. Diante de uma cova, perguntada quem é a mãe dele, ela responde. Não apressar, e nunca diminuir: foi mãe. O jogador decide como a chama depois. **Aceito pelo integrador.** Se sair: nem laço, nem `pais`, nem memória do save se reescrevem; só a página e `e.s`.

## 4. Os três que esperaram, e a rival
- **Danano** acredita que as lembranças do irmão, Fenrir, acordaram em Ferroem. A farpa dele não é o pedido: é que Fenrir teria ido. Sem ela, é o candidato a **irmão de escolha**; com ela, a `nao_posso_mais`: um dia pergunta uma coisa que só Fenrir saberia, e a resposta errada decide.
- **Simão** é o candidato a mestre. A cobrança `o_recado` dele leva a Tomé. A primeira página que ensina errada, de propósito, é teste: ferreiro que não confere não serve. Diante de uma Mítica forjada em Vale do Corvo, sente medo, e não inveja.
- **Berareu** quer só que Ferroem vá. O pedido é pretexto. A farpa mais fácil do jogo, posta ali para ensinar a regra: é a do dia 7, se ele estiver perto; senão, a de Simão.
- **A rival: Herarina** (Castro do Sal, 16 anos). A Maré lhe deu a mão, e ela é melhor do que ele era naquela idade. (Morta ou a mais de 4 estradas, a regra escolhe outra pessoa.) `mede`: compra por terceiro. `copia`: a cópia sai boa demais e traz, por baixo do verniz, **uma marca antiga que ela acha que é enfeite de estoque comprado**: a primeira pista do fio (tronco §3, item 1). `cai`: o vendedor do estoque cobra o que ela não assinou (item 2); levantá-la abre a pista de graça, comprar barato a bancada dá a marca e não o nome. Acusada de cópia na praça, leva a marca ao inimigo dele sem saber que é inimigo. `fim`, sócia: é ela, e não ele, quem percebe que a matriz não é de forja (item 3). O par que faz a bigorna falar é de dois ferreiros. É menina de 16 anos: rivalidade e respeito, nunca corte.

## 5. As dívidas que chegam em má hora, e quem manda
- **Nara e Daninina** (a vida): Nara paga lendo para Ferroem uma peça que a guilda dela mandou não ler (é a peça alheia). Se ele aceita, a guilda planta depois uma `culpa` nele. Perdoar cedo evita isso, e perde a leitura.
- **Úrsula** matou Sancho com o aviso e a adaga dele. Não tem farpa, tem gratidão: é o melhor favor de Vale do Corvo (`traz_de_volta`). Mas Sancho tinha quem lhe vendia, e a dívida dele procura quem a armou: a `preso_na_divida` mais provável da região.
- **Herorino:** a `ronda` dele é a primeira que o jogador deve ver.
- **`mandante`** de `preso_na_divida` e de `tem_um_dos_meus`: primeiro o inimigo do fio, se vivo; atrás dele, a Casa-Mãe, que compra dívida pequena de gente perto de quem lhe interessa (tronco §4). O companheiro não sabe para quem trabalha: sabe a quem deve. Quitar em Belogar não basta se o papel foi revendido: é o mesmo papel, com outro selo. Pista única por vez: o lacre é sempre morno.
- **Quem planta notícia:** Orvália na boca `altar`; Quitânia, na `carga`; as Marés, no `beco`; Grundar cala, e a `bancada` fica sem assunto. Quando três bocas de tipos diferentes dizem a MESMA frase, com as mesmas palavras, a notícia foi comprada. O jogador atento percebe sozinho; não apontar.
- A **isca** funciona também contra quem lê as cartas dele: se a mentira volta e ninguém dos seus a contou, a carta foi aberta no caminho.

## 6. O que a gente sabe do tronco
- **Os velhos que saíram.** Em dez povoados o "mais velho" tem entre 18 e 45 anos. Não é erro: há uma geração, os velhos de Belogar subiram juntos à Charneca dos Sinos para fazer dormir o que dorme, cantando o que a mãe dele cantava. Não voltaram. Quem ficou jurou não contar, para ninguém ir atrás. Cada `os_velhos` tem um pedaço: Boskul, a data (toda vez que troveja sem chuva); Felícia, a letra, que ela acha que é cantiga de ninar; Lino, os nomes; Gilelina, o caminho. **Quando `despertar` passa de 60, o mais velho de cada lugar começa a sonhar que está sendo chamado**, e um por estação parte. São amigos do jogador. As saídas: cantar no lugar deles com os quatro pedaços juntos; devolver o que se tirou; ou deixar ir.
- **Taskar.** A espada que encomendou é prova, não compra. Se vier perfeita e sem alma, ele paga e esquece. Se tiver o compasso de Urka, escreve para casa, e a virada 4 do tronco começa por carta. Primeira leitura, errada de propósito: a prata dele é de bando. O medo de teto baixo, num anão, é a segunda pista: não pode voltar. Pedido adiantamento, ele dá, e toma nota disso também.
- **Vesanado não mente sobre os mortos.** Se alguém, sem acusar, lhe perguntar por Urka, ele conta o lado dele, e é verdade: o mestre assinou obra que não era sua. É a única conversa do jogo em que o inimigo se entrega por um limite. Se já foi ofendido, a porta só abre pela trégua.
- **`fugido`** é sempre Quitânia. **`comprado`** e metade dos **`jogo`**: a prata veio de lá, e o credor não sabe. **`anota`** (o `destino`): Vale do Corvo e Castro Real, Quitânia · Várzea da Névoa e Ribeira, Orvália · Castro do Sal e Pedra Velha, as Marés · anão em qualquer lugar, Grundar. Quem anota não sabe para quem: sabe onde deixar.
- **`achado`:** o primeiro que o jogador descobrir é sempre pista da área 13, nunca lugar vazio.
- **O lobisomem da Charneca** (área 1): dado por sumido em Pedra Velha ou Várzea Brava; escolher, na hora, um morto sem corpo com parente vivo. Nunca parente de Ferroem.
- **O eco.** A Fome da Serra é a farpa `mao_armada` mais velha do mundo: os anões fizeram uma peça do que ela amava. As saídas são as da tabela: devolver, dividir, ou pagar com prata (o que os reinos tentam há séculos, e a enterra). Quem tirou a farpa de Davi já sabe o que fazer com o dragão. Nunca dizer isso; deixar que ele diga.
- **O aviso para o código:** `mundo.oculto['despertar']` só se LÊ em `alma.virada`; quem soma é a área dos núcleos.

## 7. Como narrar
- A alma aparece no que a pessoa faz com as mãos enquanto fala de outra coisa. O sinal é um gesto no meio, sem pausa depois. Nunca dizer "ele esconde algo", nem inventar sinal falso por conta própria.
- Três falas no jeito dela antes da primeira quebra. Sem isso a quebra não vale.
- O limite se mostra em coisa pequena primeiro (não aceita troco errado) e só depois na grande.
- A farpa fala pela pessoa, nunca pela regra. Quem explica o motivo dos outros é o irmão, a criança e o inimigo.
- Um segredo aberto por vez na mesa. Se dois amadurecem juntos, o de peso menor espera.
- Quem tem segredo não é mau. `rota`, `semente`, `matou` e `denuncia` têm um dia ruim por trás, e o Mestre sabe qual antes de abrir a boca.
- Se o jogador inventar explicação melhor que a da lista, e nada no save a desmente, ela passa a ser a verdade (evento `mestre`).
- Quem ele perdoou aparece de novo, uma vez, num dia em que ele não precisa.
