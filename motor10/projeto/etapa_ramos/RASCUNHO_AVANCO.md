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
