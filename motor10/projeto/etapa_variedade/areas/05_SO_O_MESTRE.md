# 05 · ARMAS: SÓ O MESTRE
O jogador não lê. Nada daqui vai a resumo, nome de tarefa ou commit. Encaixa no tronco (`SO_O_MESTRE.md` §1, §3) e não o adianta. No código: bloco `ARMAS` de `tabelas_segredo.py`, que o módulo lê.

## 1. O jeito de erguer
O Malho Erguido de Ferroem não é igual ao dos outros: ele para o malho meio palmo atrás da orelha, e respira. Ninguém lho ensinou. É assim que se ergue na forja funda de Grundar, para não bater no teto baixo, e era assim que Urka erguia.
- **Quem repara:** um anão com mais de 100 anos, ou Taskar (que já ouve compasso: `14_SO_O_MESTRE`), se o vê erguer o malho EM LUTA. Diz só: "onde você aprendeu a ter medo do teto?" Uma vez, e muda de assunto.
- **Vale como** pista solta da virada 4 (Grundar reconhece o sangue). Só fala alto depois das três primeiras; antes disso, a pessoa fica calada e a opinião sobe 1 sem motivo dito.
- Grava: `mundo.oculto['armas_var/erguer'] = {'viu': PID, 'dia': n}`. Uma pessoa só, e não junto de outra pista de Urka na mesma semana.

## 2. O bico na parede da taverna
O bico de corvo Comum pendurado em Vale do Corvo tem o bico virado para o lado errado. Não é erro: é de canhoto. O taverneiro acha que era do avô. Era de um dos raspados de Grundar (os Sem-Letra, 12), e no cabo, debaixo do couro, há um nome raspado a faca. Quem DESMONTA a peça acha o raspado; quem só a examina, não. No código: `oculto['peca/IID'].raspado = True`, e o `desmonta` diz a linha.
- O nome não se lê. O que se sabe é que alguém ali já o leu: o couro foi trocado há menos de um ano.
- Primeira pista, a que se lê mal, de que gente de Grundar passa por Belogar sem dizer o nome. O dono do nome é da área 12. Se ela não o usar, é só um homem morto, e está bem assim. Nunca é o `Ulvek` do Livro de Pedra: aquele raspado é outro, e mais velho.

## 3. "Foi você?"
O salteador da cena 2 comprou mesmo a espada, com prata boa, de quem vende obra com a marca de Ferroem e não é Ferroem. Só vale se a área 16 já tiver falsário vivo (o nome e a cara são os de lá), ou depois da virada 1. O teste para o Mestre: a marca está certa, a guarda tem a curva certa, e a trinca **não está onde ele pensa**. Malhar a Peça então vale pela PRIMEIRA, e o jogador percebe na hora: a obra não é dele.
- O código compara `feito_por` (o verdadeiro), nunca o que a marca diz; a linha do quadro, para peça imitada, mostra o que a MARCA diz. Conta como UM vestígio na `falsa` da 16, e vale na praça.

## 4. A porta de noite
A pessoa sem culpa, na soleira armada em casa, é de quem mora na rua e tem opinião 1 ou mais dele (menino primeiro, se há). Nunca morre no tiro: ferida grave. Quem morre, se morrer, é por falta de cura em dois dias, e isso é escolha dele. Se ele avisou a vizinhança, a chance vai a 1 em 200, e o ladrão da semana passa a entrar pela janela.

## 5. A ferida que não é de lâmina
O núcleo continua querendo (tronco §1), e a ferida o mostra antes de a peça falar. Com `mundo.oculto['despertar']` em 40 ou mais, `le CORPO` de morto por arma COM NÚCLEO dá uma linha a mais, só a quem passa por 6: "no fundo do corte, marca de dente". A espécie, só com a página dela.
- A lâmina não tem dente. A tela não comenta, e o capitão que lê o mesmo corpo diz "bicho", e fecha o caso errado: quem empunhava a arma sai livre.
- Primeira pista do juramento dos anões, e a que se lê mal (parece fera à solta). Uma por estação (`mundo.oculto['armas_var/dente'] = dia`), e nunca com arma feita por ele antes de ele ter visto um núcleo de perto (alguma página `nuc/`).
- Abaixo de 40, nada: a leitura dá só a marca da essência da matéria.
