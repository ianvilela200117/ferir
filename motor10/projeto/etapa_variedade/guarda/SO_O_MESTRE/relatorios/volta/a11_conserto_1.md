# Área 11, conserto 1: devolução

Cópia: /tmp/claude-0/s/431089497192/scratchpad/wt/a11/motor10 (sem commit; nada escrito em mundo/). Sobra da interrupção removida: _a11tmp_leitura_orig.py.

## Problema por problema
1. Oferta do inimigo que nunca saía (grave): CONSERTADO. O robô manda `oferta` + `passagem`, a proposta chega com `falar sim`/`falar nao` (CF9). Irmão: o Couro Velho pedia trégua sem conferir se cabia e perdia a ação; agora confere antes.
2. Força dos bandos (grave): CONSERTADO, com folga estatística declarada. Modo `provas_indole.py grade` (200 lutas, níveis 2 e 8, sem e com a resposta, "cumpriu" e "levou" à parte). `levar` -38,8 -> -8,2/+3,2; `roda` -21,7 -> +0,5/+9,8. `cansar` quebrado por paciência agora quebra como o desenho manda (perdem a ação). A resposta medida contra o chifre só caça o do chifre quando o alcança. Prova rápida: teto/piso nas índoles e em levar/roda/cansar (folga 8 com 40 lutas).
   PENDE: passa só pela folga de 5. Com a resposta, acima de +4: ferro_pescoco +9,0, roda +6,5/+7,5, trapo +7, tempo +6,5, cansar +5,2 (nível 8), olho_branco +5. Abaixo de -6: conta_certa -9 (nível 2, sem resposta), levar até -9,5, cansar -7,5; com resposta, segundo -10,5 e arrastado até -13,5 (este é o prêmio declarado na prova). O `grade` inteiro passa de 10 min; a última volta foi feita em pedaços (índoles e planos cobertos), não numa corrida única.
3. Presos sumindo na entrega (grave): CONSERTADO (CF10).
4. Cenário fraco: CONSERTADO EM PARTE. Mudanças de regra (escritas em regras/11_luta.md): o que se joga se alcança a 2 casas; roda de velas pega 3 casas; braseiro 8%; fole queima e cega 2 rodadas, sem empurrar; farinha cega sem fogo; vagoneta derruba; vespeiro poupa o lado de quem soltou e pica até 3; dano de estante, esteio, mula, vagoneta e roda no teto de 20%.
   Medida (400 lutas por coisa, um lado só, 1x1 / 3x3): roda 8,2/6,8; estante 3,5/3,5; esteio 3,0/4,0; mula 3,2/4,0; braseiro 3,8/6,8; fole 3,2/2,5; vespeiro 2,8/6,5; farinha 1,2/4,2; vagoneta 2,2/1,0.
   PENDE abaixo de +3: vagoneta nos dois; farinha e vespeiro 1x1; fole 3x3. O robô usa a vagoneta em só 16-24% das lutas. Não medi porta, ponte, beira, lamaçal, água, sino e altar (o `grade` as pula). `grade` passou a usar 400 lutas.
   `passar`: agora é uma corrida por rodada: 1x1 72%, 2x2 70%, 3x3 73% (alvo 50 a 70; antes 87-90 na minha medida), 3x5 21%, 1x3 9% (em menor número ficou bem duro).
5. Chifre sem reserva: CONSERTADO (CK14).
6. Armação que não se gastava e conta por ela: CONSERTADO (CK15).
7. CK12 vazia: CONSERTADO.
8. leitura.fechou sem o marco: não procede no código atual: `abertura_de` só se grava com S['var'], e sem ele `fechou` sai na primeira linha.
9. Provas antigas mudadas: CONSERTADO. LE14: o caso antigo voltou ao lado do novo (sem fôlego cheio só se aceita recusa de fôlego), com o porquê escrito: o único caso que falhava era "o Gancho pede 2 de fôlego (tem 0)". CE8: porquê escrito no arquivo. PENDE o aceite do integrador para as duas.
10. Partes do desenho:
    - voltas `estrada` e `mao_de_ferro`: já existiam; vi as duas acontecerem (mao_de_ferro pede maestria de forja no personagem).
    - ermo com presos: agora recusa (e masmorra também).
    - objetivos: o mundo impõe guardar e toque e oferece vivo; passar e segurar a tela oferece. DECLARADO FORA: tirar e obra só entram por `obj` no cenário do Mestre.
    - DECLARADO FORA: oferecer uma peça na conversa.

## Visto em área alheia (não mexi)
- armas_var.py (área 5): `Prova: atravessar` sem objetivo `passar` responde "a mão ainda não sabe: ?" (nome "?" na tela). O verbo é o modo do sabre, o mesmo da área 11: com `passar` em curso, a 11 o toma e o modo do sabre fica sem o verbo naquela luta.

## Provas
- provas_cena 48/48 (cerca de 27 s de processador), provas_cena_fala 0 falhas (5 s), provas_indole 0 falhas (22 s): juntas, abaixo de 60 s.
- Novas: CK16 a CK20 (alcance, roda larga, vespeiro, uma corrida, ordens sorteadas com cada coisa); IN1 de plano.
- provas_ceu 16/16. provas_leitura: rodei le4, le5, le8 e le14 com N=100 (não os 300 de praxe) e todas passam; o resto não rodei.
- Fala fecha a luta em 23% (1x1), 8% (3x3), 20% (2x3): dentro do teto de 25, fora da faixa 10-15 em cada caso isolado.
- Varredura: varredura da fala (150 e 250 comandos) sem falha; varredura de comandos de verdade em mundo temporário (três sementes, cerca de 1.700 comandos) sem exceção, sem campo recusado, prata constante; symtable sem nome faltando. O personagem morreu nessas corridas, o que encurtou a passagem final do tempo.
