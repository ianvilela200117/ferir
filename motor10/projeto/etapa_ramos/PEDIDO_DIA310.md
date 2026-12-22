# O PEDIDO DO DIA 310 (depois da morte de Fenrir, turno 87; conversa de 2026-12-22)

O jogador, nas palavras dele (por voz): na luta só há o ataque básico ("no Ferir eu tinha habilidades, magias, um monte de coisa; aqui não tem nada");
os atributos não mudam nada na forja e quase nada na coleta; a forja da Rara pede matéria Rara, a matéria Rara pede coleta, "e pra coletar eu morro toda hora";
e os povos: "por que só pega humano e coloca forja? fica a mesma coisa. Cada coisa tem que ter uma vantagem muito grande e uma desvantagem muito grande".

## O que o Mestre achou no motor
1. **A luta:** as técnicas existem (Roda do Malho, Tranco, Riposta, Sanha...) e a magia se compra em Vale do Corvo (seta, escudo, lança de fogo), mas um personagem de ofício quase não ganha nenhuma:
   vêm por estalo raro em luta, por lição de mestre ou por cópia. Fenrir tinha 5 habilidades, 4 de forja; na luta, só a Guarda de Bigorna. E o Mestre não mostrou as ordens de habilidade nas paradas.
2. **Os atributos:** a forja soma Afinidade ÷ 10 (a Força não entra); a coleta, Força ÷ 10. O peso novo (5 + (A − 50) ÷ 5 e 1d6 a cada 10 acima de 40) está meio feito e DESLIGADO
   desde o turno 48 (`tabelas.PESO_NOVO`, `PESO_NA_OBRA`; o que falta: RASCUNHO_AVANCO.md, seção 10).
3. **A matéria Rara:** não se vende; só do ermo, com coleta Treinado (160 blocos); sozinho no ermo, o bando de ratazanas é "perigo de morte mesmo com peças Incomuns" (matou Ferord e Fenrir).
4. **Os povos (`tabelas_povos.py`):** os números são mansos de propósito ("nenhum povo pese mais que o Grande Dom", 59,8% no duelo). Com o peso de hoje (÷ 10, aos degraus de 10),
   um +2 ou +5 quase nunca muda o bônus: o anão (Vigor +2, Vontade +5, Agilidade −5, Percepção −2) sai quase igual ao humano. E só o humano tem a SEGUNDA INCLINAÇÃO, que é a maior
   vantagem do jogo: por isso "humano e forja" sempre ganha. A raiz é a mesma da reclamação 2: com o peso novo ligado, um ±10 vira ±2 em tudo.

## As propostas (as perguntas do turno 88; o jogador responde por código)
- **A luta:** a) todo personagem nasce com 2 técnicas de luta da arma dele, a mesa mostra as ordens de habilidade e de magia a cada parada, e aprender com mestre fica mais fácil · b) só mostrar o que já existe
- **Os atributos:** a) terminar e ligar o peso novo fora da luta (forja, coleta, fala, manha), e a Força entra na forja do metal · b) ligar o peso novo, com a forja só na Afinidade
- **A matéria Rara:** a) à venda, pouca e cara, na capital e nas cidades · b) o coletor de mão Treinado que se contrata e vai junto · c) as duas
- **Os povos:** a) cada povo com uma vantagem grande e uma desvantagem grande (o esboço abaixo), e a segunda inclinação deixa de ser só do humano (cada povo tem o seu caminho forte) · b) só ligar o peso novo, e os números de hoje passam a pesar
- **O personagem novo:** a) espera o motor novo · b) nasce agora

### O esboço dos povos (a opção a; os números se afinam no banco, `provas_povos.py`, com a lei nova a combinar com o jogador)
- **Humano:** a segunda inclinação e aprende depressa (mais experiência); sem traço, vida curta, nenhum atributo acima.
- **Anão:** a forja e a mina (soma na obra de metal e na coleta de minério; vê no escuro; o veneno pela metade; Vigor e Vontade altos); lento e duro de jeito (Agilidade baixa, anda menos, o verde contra).
- **Elfo:** o tiro e o olho (Agilidade e Percepção muito altas, vê no escuro, vida longa); frágil (Força e Vigor baixos: menos PV, a peça pesada pesa).
- **Meio-orc:** a força (Força muito alta, a fúria na luta); a gente desconfia (a opinião começa abaixo), o encanto e a fala contra.
- **Pequenino:** sem medo e sem ser visto (furtivo, sorte, a coragem); miúdo (Força muito baixa, a arma grande fora da mão).
- **Gnomo:** o encanto e o mecanismo (Afinidade muito alta, a gazua e a armadilha); miúdo e fraco de braço.

Feito o que o jogador escolher, a regra entra no GUIA_MUNDO.md e o banco (`provas_mundo.py`) tem de passar.
