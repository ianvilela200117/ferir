# O AVANÇO DE CLASSE: o rascunho do Mestre (turno 47, Dia 183; antes das respostas)

O jogador: "No SATISFY também existe os avanços de classe a cada 100 níveis."

## 1. O que há hoje
- O nível vai até 300 (`tabelas_dons.TETO_NIVEL`); 100 de experiência por nível, no máximo um nível por dia. O novo personagem nasce no 5: o nível 100 é, no melhor caso, perto de cem dias de feito.
- A classe (REGRAS 33) sobe pela RARIDADE (Comum a Lendária), pelas chaves (a mão, o feito, o segredo), e pelos DEGRAUS (Recebida, Firmada, Plena). O nível não entra em nada disso.
- No mundo vivo, 2 de 185 passam do nível 100: a rival Nynena (165) e o rival Drastum (130). O avanço é coisa rara e vista.

## 2. A proposta: um eixo a mais, o AVANÇO
A raridade diz QUE classe você tem; o avanço diz QUÃO LONGE você a levou. São três avanços: no nível **100**, no **200** e no **300** (o teto: o último avanço).
- **Como se ganha:** no nível 100 (200, 300), quem tem classe recebe a PROVA DO AVANÇO: uma missão dura, do caminho da classe, dada por quem tem o avanço
  (ou pelo lugar: o templo, a torre, a forja grande, o ermo). Passou: avançou. Falhou: tenta de novo depois de mais 10 níveis.
- **O que dá (cada avanço):**
  - a classe EVOLUI: ganha um nome novo e o jogador escolhe UMA de duas ou três evoluções, cada uma pendendo para um lado (ex.: o Malhador: o Mestre da Bigorna, que forja;
    o Martelo de Guerra, que luta; o Malho Rúnico, que encanta);
  - uma ASSINATURA nova da evolução (uma habilidade de classe ou uma Arte/feitiço de classe, fora das vagas, que nasce no Adepto);
  - as passivas da classe sobem um passo e o teto das habilidades da classe sobe um grau (até o Grão-Mestre);
  - pontos para a build (os da árvore da classe).
- **O mundo:** a gente de nível 100 ou mais com classe já tem o avanço (Nynena e Drastum hoje têm o primeiro); quem o tem pode dar a prova. A notícia conta o avanço de um rival.
- **O que não muda:** o item vence o nível (5.5); o avanço não toca o total da obra nem o teto dela; a raridade continua vindo das chaves; um avanço por vez.

## 3. O que as perguntas decidem
O que o avanço dá; como se ganha; se o avanço também vale para quem não tem classe ainda.
O número de cada passo sai do banco das classes (CL1, a régua de 33.11).

## 4. As respostas do jogador (turno 48, Dia 183): 6c, 7 livre, 8b, e o nível máximo 500
- **O nível máximo passa a 500** (`tabelas_dons.TETO_NIVEL`, já no motor). Os avanços: no **100, 200, 300, 400 e 500** (cinco; o do 500 é o último).
- **6c, o que dá:** a classe EVOLUI por escolha. Em cada avanço o jogador escolhe uma de duas ou três evoluções da classe que tem; cada evolução tem nome, uma assinatura nova
  (habilidade de classe, Arte ou feitiço de classe, fora das vagas, nasce no Adepto), as passivas sobem um passo, o teto das habilidades da classe sobe um grau, e pontos para a build.
  As evoluções saem da mesma função da semente que gera as classes (`tabelas_classes.gera`): cada classe, com as mães dela, pende para os caminhos que ela cruza.
- **7, livre ("mix de a e b, a missão aparecerá"):** a PROVA DO AVANÇO aparece sozinha ao chegar no nível (ninguém precisa procurá-la): o mundo a traz, com um lugar, um alvo e um prazo,
  e é preciso cumpri-la. A leitura do Mestre: falhou ou venceu o prazo, uma nova aparece dez níveis depois (a porta não fecha).
- **8b, quem chega sem classe:** a prova do avanço lhe dá uma classe Comum do caminho mais forte, já avançada.
- **O mundo:** a gente gerada com nível 100 ou mais e classe já nasce com os avanços do nível dela (Nynena e Drastum, o primeiro).

## 5. O que o 500 pede para não desandar (a pergunta do turno 48)
Com o 500, a regra de hoje da build daria 54 vagas e 500 pontos livres (as 17 árvores inteiras custam perto de 760; sete árvores cheias, perto de 290).
O Mestre propõe: até o 100, como está (+1 vaga a cada 10, 1 ponto por nível); depois do 100, a vaga vem com o avanço (+2 por avanço) e o ponto livre a cada 2 níveis.
No 500: 22 vagas e 300 pontos livres. A pergunta decide.

## 6. A ordem (junto com a magia: RASCUNHO_MAGIA.md, seção 6)
Depois do passo 1 da magia (o mundo com magia) e antes das Artes: as evoluções (a função da semente), a prova do avanço (aparece no nível; o lugar, o alvo, o prazo),
os avanços da gente de nível 100+, e a linha na MESA. Banco das classes (CL1) com o avanço.

## 7. O ritmo (a pergunta do turno 48)
O nível 100 não chega no ritmo de hoje: Ferord fez o 12 em 183 dias; o robô do banco que caça e luta um dia sim outro não chega ao 40 perto do Dia 359 (REGRAS 31, NV1).
A gente do mundo já passa do 100 (Nynena 165, Drastum 130), porque nasce assim. Se o ritmo mudar, a experiência de cada feito e a régua do nível (`tabelas_dons`) mudam juntas,
e o banco NV1 e NV2 dizem o novo ritmo.

## 8. O que mais o banco do turno 48 achou (consertado no turno 48)
- `oficio.py`: o `nivel` sem import em duas contas (a obra quebrava com o peso ligado); a linha da árvore na MESA (`habilidade.voce`) com um nome solto (quebraria ao nascer o personagem).
- Os dados falsos das provas (`provas_oficio`, `provas_dons`) não aceitavam o bônus e os d4 da obra.
- O peso novo DESLIGADO em tudo até a pergunta do peso (a obra e a coleta fora do equilíbrio).
- O selo do Fio (a Lâmina que Lê): o dano +5% trocado pela iniciativa +2 (a AR2 do Fio cheia dava +37,5 a +43 para o teto de +40; agora +38,3 em 1.500 lutas).
- O banco depois dos consertos (300 por linha): o ofício 35 de 35; a caça inteira; a build inteira (AR2 a 1.500); os dons: só a DN1, que pede 4.000 lutas por linha (a luta não mudou).

## 9. As respostas do turno 49 e o que fica para a sessão nova
- **5c com d6 (o peso inteiro entra):** a forma exata dos d6 está na pergunta de confirmação. Ligado, o Mestre sobe as dificuldades (os `contra` da forja, da coleta, do rastro, da fala, da manha),
  os bichos e a magia na mesma medida, até o mundo seguir duro (o jogador: "quer mundo vivo e duro"); as metas que medem chance absoluta mudam com a palavra dele (5c), as que medem
  o equilíbrio (o item vence o nível, a Lendária rara, o homem contra o bicho do mesmo degrau) se reafinam. As chaves: `tabelas.PESO_NOVO`, `PESO_NA_LUTA`, `D4_NA_LUTA`, `PESO_NA_OBRA`;
  o d6 troca o `teste.d4s` e o `oficio.d4_dist` (o nome dos campos `d4` fica).
- **6 mudada (FEITA no turno 49):** as FAIXAS (`tabelas_arvore.FAIXAS`): até o 150, 1 ponto livre a cada 2 níveis e 1 vaga a cada 25; do 151 ao 300, 1 por nível e 1 vaga a cada 15;
  do 301 ao 500, 2 por nível e 1 vaga a cada 10. No 500: 625 pontos e 40 vagas. O Fio aparado mais um passo (o Peso do Montante, dano .06 → .03): a AR2 do Fio cheia +36,5.
- **7b:** a experiência fica bem mais rápida: uma carreira boa chega ao 100 perto de um ano de jogo e ao 200 em uns três; a gente do mundo sobe junto. Mexe em `tabelas_dons`
  (a experiência por feito, o XP_DIA, a régua NV1 e NV2) e no `gera`/`gente` (os níveis do mundo); ainda por fazer.
- **5b (turno 50):** 1d6 a cada 10 acima do 40 (`tabelas.DADO_ATR = 6`, já no motor: o teste, a luta, a magia, a obra e as chances exatas). A chave `PESO_NOVO` segue desligada até o reajuste.

## 10. O reajuste do peso, primeira parte (turno 52, Dia 183; o jogador: "5c. comece a trabalhar")
O peso medido em três jeitos (as saídas em `mundo/saidas/t52_*`): hoje (tudo desligado) a luta passa 179 de 180 (o B0 só quebra fora do git); **com o peso inteiro dentro da luta, 111 de 179**
(caem a arma que decide, a armadura, a fantasia, a duração, os bichos B1 a B8, a magia M2 a M20, a poção, o encanto, os EF1 a EF7). A raiz: a gente gerada passa do 100 (o nível 500 tem Força 220:
+16 e 18d6 no golpe; o 50, +5 e 4d6; antes, +9,5 contra +3,8), e uma categoria de arma vale 4. **A luta é a pergunta do jogador** (a lei "a arma decide" e o peso inteiro não cabem juntos).

**Feito no motor (inerte com as chaves desligadas; com elas desligadas, o banco passa igual: caça 32/32, dragões 21/21, manha 12/12, ofício 35/35):**
- `tabelas.cd(n)` e `tabelas.CD_PESO = 3`: com o peso, as dificuldades FIXAS fora da luta sobem 3 (a média do 1d6 do mediano): o rastro, a fuga do bicho, a manha (achar, gazua, arrombar, escutar),
  a masmorra (atenção, escondido, esquiva, o fosso), a fala (os degraus), o fio, a corte, a investigação da frente, quebrar maldição, a vigília do dragão, a fuga na estrada, o sono que derruba.
- `tabelas.passivo(a)`: o atributo de quem NÃO rola, quando entra no número contra, soma o bônus e a média dos d6 dele (o bicho de quem se foge, o ouvinte na fala, o vigia do bando na masmorra, o dragão que dorme).
- A coleta: a base pelo `cd` (23) e o degrau por categoria 16 com o peso (`tabelas_caca.COLETA_CAT_PESO`): a Comum do mediano 77% → 79%, a do 40, 74% → 57%; o Treinado de 90 na Rara, 99% → 55% (K3 passa).
  E um defeito consertado: a conta exata da coleta (`caca.coleta_conta`, a do robô e da mesa) esquecia os d6.
- A obra: a escada da Lei do Valor com o peso, `tabelas_oficio.VALOR_CD_PESO = [22, 55, 80, 118, 150, 182]` (o de baixo fica, como o jogador disse; o topo estica) e a CD de cima 214;
  o teste final, `TESTE_CD_PESO = [31, 37, 44, 56, 70, 86]`. A NV5 passa (o melhor possível acerta a Lendária em 22%; na Lei, 1,8%, como antes).
- `oficio.dist_valor` e `dist_efeitos` guardadas (`oficio._MEMO`): com os d6, o banco do ofício levava horas; agora, minutos. O resultado é o mesmo.
- Os bancos que conferiam a fórmula velha: a vigília do dragão (`provas_dragoes`), o dado preso do rastro (`provas_caca`: os d6 presos também), a conta exata da fala (`provas_habilidades`: os d6).

**Com o peso ligado fora da luta, o que ainda cai (a sessão nova começa daqui):**
- O ofício, 15 de 35 (`mundo/saidas/t52_provas_oficio_peso.txt`): as tabelas exatas do contrato (T1 Ferord hoje, T2 o Iniciante, T3 o Mestre, FJ1 as contas de 5.6, FJ9 o dom) medem as chances de antes:
  pelo 5c, elas se reescrevem com os números novos (a forja fica mais fácil para quem tem Afinidade alta). As de EQUILÍBRIO se reafinam: a ESCADA (a primeira Única no Dia 399, a meta 130 a 200;
  a Lendária), FJ1 "abaixo da mão não é mina" (1,49 vez), FJ8 e MA9 "a loja não é mina" (o ferreiro de loja ganha mais); FJ5, FJ6 e FJ10 quebram num cenário que espera um cheio (a obra sai acima).
- A manha, 8 de 12 (`t52_provas_manha_peso.txt`): MA8 (a tabela do projeto A, de antes), a gazua pelo item (as faixas), o dado do ladino, MA9 (a loja).
- As habilidades, 13 de 15 com o peso (`t52_provas_habilidades_peso.txt`; sem o peso, 14 de 15: o B0 só quebra fora do git): a HB9, a loja que vira mina (a mesma raiz da FJ8 e da MA9: o ferreiro de loja
  com o peso na obra). A caça, os dragões e a masmorra passam com o peso (a MA6, por ruído: o Maro morre 3% com o ladino e 3% sem; hoje, 2% e 4%).
- Depois: o banco inteiro (`provas_mundo.py`, com o ano), e só então `PESO_NOVO = True` e `PESO_NA_OBRA = True` no save.
- A gente do mundo tem Afinidade baixa (Simão 41, Inácio 42): o peso quase não toca a forja dela; o personagem de Afinidade alta ganha muito (Ferord, 75: a Rara de 69% para 71%, a Épica de 5% para 28%).
