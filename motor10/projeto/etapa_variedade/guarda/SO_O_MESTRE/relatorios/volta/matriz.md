# Provas de conjunto da etapa da variedade

Cópia: /tmp/claude-0/s/431089497192/scratchpad/wt/nmat/motor10 (sem commit; só três arquivos novos, nenhum código do jogo mudado).
Arquivos: provas_troca.py · provas_cruzada.py · provas_tempo.py
Frentes: as de provas_cena_fala.TODAS (16 aqui), lidas do texto do arquivo (importá-lo registra o banco e sujaria o "mundo velho"); `ramos` entra sozinha, depois das passivas, quando ramos.py existir (provas_troca.frentes()).

## 1. provas_troca.py (~80 s): PASSA, 0 falhas
Velho 1 = velho 2 = processo que nunca viu o novo; novo 1 = novo 2 = novo de processo próprio; as tabelas do motor voltam ao que eram.
História: luta, caça, viagem, forja, fala, 10 dias (cada trecho faz alguma coisa nos dois mundos).
Fica fora do resumo `E['_casos_dia']` (casos.py:1145-1146 guarda `id(E['mundo'])` na memória; não vai ao save).

## 2. provas_cruzada.py
Curta: 12 casas, 32 lutas, ~36-66 s, passa (folga de 25 pontos: é amostra e só pega excesso grande). Longa: 400 lutas por lado, acima do teto remedido com 1600.
A longa passa de 10 min; rodei em pedaços (`longa so=...`). Os recortes "de onde vem" dos pedaços que estouraram o tempo medi à parte.
Medida: o dono jogado pelo robô, contra o mesmo corpo sem essência, núcleo, passiva, ativa e classe; PV do outro lado calibrado (~50%).

### Passou
- 146 casas da longa (A 44, B 24, C 48, D 12, E 18): a luta abre, vai até o fim, o mundo fica válido, nenhuma ordem oferecida (1ª tela e paradas 1 e 3) é recusada; 0 defeitos MX1/MX2/MX3.
- D (foco de silêncio/vazio com mago amigo): ganho -5 a +3; a Mana gasta pela aliada não cai. O foco cobra o próprio dono (silêncio 9,2→7,3; vazio cat 1-3 7,6→4,1).

### Acima de +15 (ganho em pontos de vitória, 1600 lutas)
- C, nível 3 com peça Primordial (arma+veste da mesma liga): peso +26,5 · raio +22,0 · podridão +20,6 · vento +19,2 · sangue +15,1. Quase tudo vem da arma (peso: arma +26, veste +3).
- A: A18 arma garça-velha + ouro-dalva + liga vida +23,6 (liga +18, núcleo +8) · A17 arma boi-de-cerro + estanho-de-corrente + liga sombra +17,7 (liga +14) · A12 veste lobisomem + ferro-de-amanhã + liga gelo +15,5.
- B: arma gelo × veste fogo +16,0 (toda da arma de gelo).
- E (3 contra 3): toma_mal/cobra_junto + ferro_pai/sangue_amargo + lamina_centelha +19,4 · balde/choque + dor_depois/mao_matou + anteparo +17,4 · toma_mal/cobra_junto + anteparo +15,9.
  Numa primeira rodada de E em 2×2 os mesmos pacotes deram até +25,1 (lamina_centelha) e +19,9 (anteparo).
  A maior parte do E é a CLASSE (anteparo +14, lamina_centelha +8 a +9), que já existia antes da etapa; as ativas somam ~0 (-5 a 0). A base não tem classe nenhuma: um personagem real já tem uma, então E superestima o que a etapa acrescenta.
Nota: pelo contrato §3 uma peça Lendária tem até 15 (matéria) + 15 (núcleo), e uma Primordial 24 de matéria; o teto cobrado aqui é o da ordem (+15 somados). Se o teto é por peça, A e C cabem quase todas (C peso +26 ainda passa dos 24).

### Defeito: o fogo da própria peça anula o Canteiro do bolor, e o uso é gasto
- Repetir: `python3 provas_cruzada.py longa so=A20` (arma com núcleo bolor + liga fogo + ouro-de-tolo): ganho -21; tirar a liga fogo devolve 30 pontos. No log de 100 lutas, 181 vezes "o fogo limpa a casa antes de ela abrir".
- nucleos_luta.py:440-441: `gasta(...)` cobra o uso na 440 e só na 441 pergunta se há arma de fogo em QUALQUER um de pé, a do próprio dono inclusive.
- Proposta: perguntar antes de gastar e fazer a tela dizer "não agora" com o porquê; decidir se a arma do próprio dono conta.
- Outro que piora o dono (parece desenho, não defeito): A04 dragão-das-grutas (Apaga, escurece o campo para os dois) -12.

### O que a medida não cobre
- balde_tempera/choque_tempera: 0 usos do robô em 100 lutas nesta cena (pede inimigo quente).
- conta_tres só abre com três de pé do mesmo lado (ativas.py:843), por isso E é 3×3; em luta menor a tela diz "não agora".
- C: fogo, terra, sal, passagem, vazio, elo dão ganho 0 no nível 3 e no 150 (ou quase); não investiguei se é por desenho ou pela cena (chuva).

## 3. provas_tempo.py (~2 min, cópia do save, 30 dias): PASSA a cota
Virada: mediana 0,096 s sem a etapa → 0,164 s com (+0,068; outra medida +0,057; cota +0,100). P95 0,93 → 1,06 s.
5 mais caros por dia (média; duas medidas): virada·porta 97-116 ms (P95 830 ms, pior 1,4 s; motor velho) · estado.aplica 44-57 ms · oficina_viva 13-14 · mercado 13-17 (velho) · ficha.gente·ativas 9-14.

Comandos de luta (mediana; com a etapa / sem):
| comando | com | sem |
|---|---|---|
| ato.luta_nova | 2,0 s | 1,06 s |
| processo `ato.py luta nova` (n=3) | 1,85 s | 1,33 s |
| processo `ato.py luta roda` (n=3) | 1,58 s | 0,64 s |
| ato.luta_roda (P95) | 1,24 s (2,6) | 0,02 s (1,1) |
| grava o save | 0,10-0,13 s | 0,07 s |
Não há cota escrita para comando; a etapa quase dobra a abertura da luta. Num perfil, ~80% do luta_nova é o ensaio das ordens (leitura.py:249-280, `_ensaia`/`conta`, 21 chamadas, ~1300 passos de luta).
Proposta: teto de amostras ou de tempo no ensaio quando S['var'].
