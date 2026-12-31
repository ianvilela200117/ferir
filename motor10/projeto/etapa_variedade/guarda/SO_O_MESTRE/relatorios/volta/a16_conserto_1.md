# Área 16, conserto 1: relatório

Cópia: /tmp/claude-0/s/431089497192/scratchpad/wt/a16/motor10. Nada escrito em mundo/, nenhum commit.

O conserto interrompido estava quase inteiro na cópia (portas únicas, obra guardada, vigia, tabela das letras). Conferi tudo contra a lista, terminei o que faltava e achei três irmãos novos do defeito "obra paga some sem frase".

## Problema por problema (abertos_16.json)
1. (grave) Aprendiz que foi embora e volta: CONSERTADO.
   OUTRO CAMINHO: uma porta de saída só (`oficina_viva.sai_ef`), que tira do posto e da lista de aprendizes no mesmo evento. Prova P1: 10 caminhos de saída, 30 dias depois.
2. (grave) Quem está fora com o recrutador trabalha e recebe: CONSERTADO.
   OUTRO CAMINHO: uma pergunta só (`na_casa`) para treinar, fazer peça, receber, atender e abrir porta. Prova P2.
3. "a põe à venda": CONSERTADO (o par concorda com a peça).
4. "No lugar de o Balcão": CONSERTADO (visto na tela: "No lugar do Balcão", "No lugar do Mastim").
5. As provas não pegavam os graves; tempo e linhas soltas: CONSERTADO.
   OUTRO CAMINHO: a classe `Vigia` confere a casa inteira depois de cada comando e de cada virada.
   A prova da oficina caiu de 72-73 s para 54 s de processador. Nenhuma meta mudou e nenhuma semente saiu: a C9 e a queda da C4 partem do mundo já vivido (`mundo_p`), e a procura do quebrador em `marca_viva` ficou mais barata, com a mesma escolha. Saiu a linha solta "[] []".
   A C9 mede agora outra sorte: visitas por ano 4,5 (eram 4,0); voltas e dilemas iguais.
6. (grave) Obra paga some quando a casa desce, PRONTO falso: CONSERTADO.
   OUTRO CAMINHO: a queda guarda a obra, parada até a casa voltar ao nível, e diz isso no aviso, na queda e em `casa ver`. PRONTO só quando ficou pronto. Prova P3.
7. Conserto cujo canto a noite leva: CONSERTADO. Prova P4.
8. Letra b do `dote`: SAIU. O dilema fica com a e c.
9. Custos que a porta não dizia (`santo`, `pagina`, `prego`): CONSERTADO, "[na entrega, leva ...]" em toda letra que aceita. No `santo` a, a relíquia não chega e ele completa com 1 de metal Incomum; pela palavra `lasca`, nenhum metal.
10. `pagina` com caderno vazio: CONSERTADO. Só abre com página que o ferreiro não tem, diz qual é, e na entrega ela passa ao caderno dele.

O arquivo traz 10 entradas; todas procediam.

## Irmãos do mesmo defeito, achados e consertados agora
- O aprendiz que saía levava sem uma palavra o que estava a meio com ele: a lição por acabar e a peça de quem morreu, com o metal Raro já pago. Agora isso se diz na saída, por qualquer porta, vai com ele e volta com ele se for chamado outra vez, sem pagar de novo. Se ele morre, perde-se, e diz-se.
- `casa desce`, `casa solta` e `casa porta` avisam disso antes. Mudança de uso: `casa solta QUEM` pede `sim` quando há trabalho a meio com o aprendiz.
- Com a morte do personagem, a obra pública por acabar, a escola em obra e a escola aberta sumiam caladas. A herança diz cada perda.
- A escola que não abre dizia sempre o preço cheio como perda; agora diz o que ele pagou.
- Dois textos: a resposta c da `pagina` dizia que a pessoa agradecia, e ela guardava mágoa; a b de `a_venda` não dizia que o antigo dono levava a mal.
- A vigia passou a conferir também as lições, a peça a meio, a obra pública e a escola. Calando de propósito a frase nova, a P1 falha, como deve.

## Dilemas, voltas e visitas
Tabela por letra (promete, custa, muda), conferida pela P6 em todas as respostas. Saiu só a letra b do `dote`; nenhum dilema ficou com uma letra só.
Fica como está: em várias recusas a pessoa guarda mágoa, e isso se vê na resposta, não no rótulo da letra. Não o tratei como custo escondido.

## Provas (versão final do código)
- Área: oficina_viva 0 falhas (54 s); casa_portas 0 (43 s); legado 0 (44 s, com a 9b nova); marca_viva tudo certo (54 s).
- Varredura longa: 8 sementes, 400 dias cada, com queda, atraso, morte, viagem e casa perdida forçadas: 8 de 8 limpas.
- Comandos com gravação e relógio, sozinho, acompanhado e sem casa, além do maior prazo (C11): nenhuma exceção, prata constante, nada caro sem aviso.
- Antigas, todas com saída 0: casos, nome, quedas, oficio, reinos, reinos_leis, ganchos, pecas, mercado.
- Nomes inexistentes (symtable): nenhum. O pyflakes não está instalado.

Regras escritas em dia: regras/16_legado.md (o trabalho a meio, a herança). Por fazer: nada desta lista. A bateria inteira é do integrador.
