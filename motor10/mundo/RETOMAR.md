# RETOMAR · depois do turno 86

**Agora:** Dia 310, noite (20h) · inverno · Fenrir FORA, no Brejo do Ferro (a saída está aberta) · PV 120/126 · sem fome (fome 1) · sem sono (sono 3) · com forças (cansaço 7) · fôlego máximo −2 · 66 de prata

**O que houve no turno 86:** Turno 86 (Dia 310): Fenrir mata o javali do Brejo com um só golpe; segue a coleta, e cinco ratazanas aparecem na noite

**Saída aberta:** tirando madeira Comum no Brejo do Ferro desde o Dia 310; não resta bloco; À FRENTE: 5 ratazanas: `caca.py atacar`, `deixar` ou `fugir` (a ameaça e o que a posição dá: `caca.py ver`)

**Respondido:** O JAVALI (Dia 310, 16h, no Brejo do Ferro, sozinho; ele viu você). A sua arma no pelo dele vale o triplo; o golpe dele na sua malha, um terço. A investida: se ele correr 2 casas, +8, três dados e derruba. Ferido, pode fugir. PV 126/126. → ataca (a luta começa perto; ninguém é surpreendido) · A CRIPTA DOS MIRAVES (o que precisa, na mesa): a 1 bloco de Várzea da Névoa; mortos que se levantam (esqueletos em bando, que pedem impacto: o seu martelo serve); o guardião, um cavaleiro morto de montante e placa velha que, ferido, ergue os ossos da sala; tocha (você tem 2); sozinho, um bando de 4 esqueletos é perigo de morte. Coleta: 25 de 40 para Iniciante. → primeiro a mão de Iniciante (uns 8 dias de coleta), depois Castro Real: pede gente para descer (Branca, Serafina, Danano: o pedido é dito antes, com a chance)

**Os fatos do turno** (do registro de eventos):
- Dia 310, entardecer: Fenrir luta com o javali no Brejo do Ferro (começa perto)
- Dia 310, entardecer: luta: a casa fica com o campo, em 1 rodada · morreram: o javali
- Dia 310, entardecer: a luta e a classe
- Dia 310, entardecer: Fenrir fica com o campo no Brejo do Ferro: 1 javali a menos; leva 6 de comida, 2 de couro Comum, 1 de osso Comum
- Dia 310, entardecer: Fenrir tira madeira no Brejo do Ferro
- Dia 310, noite: Fenrir tira 2 de madeira Comum no Brejo do Ferro
- Dia 310, noite: aparecem 5 ratazanas no Brejo do Ferro (viram o caçador)

## PERGUNTAS ABERTAS
1. AS RATAZANAS (Dia 310, 20h, no fundo do Brejo: 5, e viram você). Cinco juntas valem perigo de morte para um homem armado sozinho, mesmo com peças Incomuns: até 4 mordem na mesma rodada e cada uma tira 3 da sua Defesa para a próxima. Pequenas (+2 na Defesa). O seu golpe no pelo delas vale o triplo; a mordida na sua malha, um terço. Feridas, podem fugir. Foram ratazanas das Grutas que derrubaram Ferord. PV 120/126, cansaço 7.  **a)** ataca (a luta começa perto) · **b)** deixa (elas podem vir, e a luta é a mesma) · **c)** foge (larga a coleta: Agilidade contra 27; se alcançarem, a luta começa colado e você perde o primeiro turno)
2. O DESPOJO DO JAVALI (6 de comida, 2 de couro Comum, 1 de osso Comum)  **a)** guarda o couro e o osso (o osso e a erva são a essência da runa de ofício) · **b)** vende o couro e o osso na volta

## SÓ O MESTRE
- Turno 86 (Dia 310): 1a (ataca o javali), 2a (a Iniciante primeiro, depois Castro Real pedir gente). A luta: rodada 1, o javali investe e erra, morde 6; Fenrir CRÍTICO 445 (Gume e o martelo no pelo Comum, o triplo): morto. O MOTOR QUEBROU no luta_fecha (classe.da_luta comparava a dureza, um dict por lado, com int: o bug desde a fase 4, 2026-12-18, nunca visto porque o personagem não vencera luta com classe desde então); NADA do fecho foi gravado (o estado só salva no fim do comando); a luta ficou no arquivo com o fim; consertado classe.py:684 (a dureza do lado, como habilidade.volta) e fechado por caca.py luta (o caminho da luta já acabada, sem rolar a luta de novo; o estalo oculto rolou de novo, pois o primeiro nunca entrou). Despojo: 6 comida, 2 couro, 1 osso. caca.py segue: 2 de madeira, e APARECEM 5 RATAZANAS (20h; viram): a pergunta 1. Coleta 26 blocos.
