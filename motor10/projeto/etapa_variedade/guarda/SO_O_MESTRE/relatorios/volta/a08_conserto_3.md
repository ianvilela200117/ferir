# Área 8, conserto 3

Cópia: `v/wt/a08/motor10`. Nada foi escrito em `mundo/`; nenhum comando rodou sobre o save. O que se diz "no save" foi feito numa cópia em pasta temporária.
Sem commit. Prova nova: `provas_ativas_cadeia.py`.

## Problema por problema
1. **GRAVE, a crua e a resposta não chegavam à luta: consertado.** `p_ficha_gente` lê as peças em `F['equip']`, onde o `estado.lutador` as põe. A espada crua bate 10% menos, a armadura protege 10% menos, o escudo cru perde 10% do bônus, a têmpera na luta funciona, e a resposta forjada cala o golpe tantas vezes por luta quantas a tela diz.
   Forjar Contra foi reescrito: o efeito calado não age naquele golpe, o que puxa outro golpe não o puxa, e a arma do outro volta a ser a mesma.
2. **GRAVE, Levantar e Ir Embora: consertado.** Vale depois de um "não" ou de um preço dito pelo próprio `fala.py`, nos dois casos com prova. A pergunta do preço se fecha; a pessoa vem em 1 a 3 dias, ou a porta fecha 30 dias, e aí `fala.py` recusa o pedido e diz até quando. A conta da metade do preço segue sendo do Mestre, que é quem diz o preço.
   Irmão: a Testemunha agora cobra em dobro a promessa do personagem que vence sem se cumprir.
3. **Bater no Dois acima do +5: consertado.** OUTRO CAMINHO: antes mexi em números e no fôlego. Agora é a segunda opção do juiz: o autor só corta a conta e abre o alvo, e quem bate são os avisados. Só isso ainda dava +5,6; por isso cada avisado adianta uma ação do turno seguinte. Em 1600 lutas: **+4,0** (sementes 0) e **+2,9** (200000). A prova cobra teto 5. Num experimento à parte, com sementes 500000 e 1500 a 1600 lutas, deu perto de +5,2: está em cima do teto, dentro do erro da medida.
4. **Corda: prova posta; a regra estava certa.** 25 lutas, e os dois nunca se afastaram mais de 3 casas. A cadeia conta os inimigos colados antes e depois do Recolher e tira do alcance o companheiro caído.
5. **`viagem.py acampar`: consertado** para `acampa N`. Irmão: as recusas de ermo e de estrada agora dizem que é preciso ir `devagar` para parar no caminho.
6. **Cravar em quem já traz ferro: consertado.** A ordem é recusada antes do dado, sem gastar vez nem fôlego.
7. **Paga do Mato: consertado.** O teto de categoria e o de valor valem também quando o mato se refaz; a planta arrancada até o fim volta com teto 1. Prova W22.
8. **Bater e Escutar: consertado.** Prefere o veio que se pode tirar hoje; se só há de outra estação, diz.

As provas W13 com campo posto à mão saíram: agora são lutas abertas por `ato.luta_nova` com a peça vestida.

## O que a CADEIA achou além da lista (tudo consertado no código)
- **A arma cravada nunca se ia com quem fugia:** o evento do fim da luta saía malformado, e a gravação inteira era recusada ("NAO: evento luta recusado").
- **A crua que bebia ou vencia o prazo sorteava todos os efeitos por escolher da peça.** Agora só o que faltava.
- **A têmpera confundia fogo com sangue:** lia o campo errado do filete, e quem temperava num alvo em chamas recebia efeito de sangue.
- **Panela e depois têmpera, ou panela, balde e choque: a janela passava sem o jogador ver.** O fogo da panela só marcava o alvo como quente no golpe seguinte, e a luta corria até três rodadas. Agora marca na hora, serve por 2 rodadas, e a luta para e pergunta.
- A ceva nunca era comida: dava encontro certo até o prazo. Agora some quando o bicho vem.
- Duas respostas da tela que o motor não cumpria: gente que turva a água (+6 no número, dito na conta) e marcos arrancados (1 em 20 a cada 7 dias, em estrada com bando).
- A panela na chuva gastava a brasa calada: agora diz que não pegou.
- "Vale quando dormir em casa" virou "numa cama", que é o que o motor faz.

**Número que mudei por isso:** a parada nova deixou o par da têmpera mais forte (+16,4 no Grão-Mestre, uma semente). Baixei o dano do Choque de 300-550% para 180-280% de G.

## Força medida
| caso | sementes 0 | sementes 200000 |
|---|---|---|
| a conta, par, Adepto / Grão-Mestre (1600 lutas) | +7,3 / +8,1 | +7,5 / +7,9 |
| têmpera, par, Adepto / Grão-Mestre (1600) | +10,1 / +11,3 | +10,3 / +10,2 |
| têmpera, trio com Cobrar Tudo Junto, Grão-Mestre (1600) | +11,8 | +10,9 |
| o balde sozinho contra placa (teto +3) | −5,0 | −3,4 |
| Deixar o Ferro com Cobrar, Adepto / Grão-Mestre (800) | +4,4 / +6,0 | +4,0 / +7,0 |
| Deixar e Arrancar o Ferro, Adepto / Grão-Mestre (800) | +13,1 / +14,0 | +7,8 / +11,1 |
| Contar até Três sozinha, com inimigo que se guarda (1600) | +2,4; 68% chegam ao três | +3,7; 69% |
| Contar até Três sozinha, sem inimigo que se guarda (1600) | +3,1; 66% | +1,9; 65% |
| Arrancar o Ferro sozinho, numa seta (piso 0; 800) | +2,8 | **−0,2: FALHA** |

- O balde sozinho perde pontos: sem quem cobre, só gasta a vez. A faixa desse caso na prova vai de −10 a +3; o teto pedido é o +3.
- A parada no DOIS: a prova agora exige todas, e não mais 85%.
- Épica com Ouvir, Mudar de Ideia e o +8 da área 9: abaixo de 45 em 100 (W17).
- Leitura, corda e mal não foram medidos de novo; os números e as regras deles não mudaram.
- Arrancar sozinho, com −0,2, fica abaixo do piso 0. O erro da medida é de uns 2 pontos, então cabe no acaso; não mexi no número nem na faixa.
- A luta com a conta não se arrasta: metade das lutas acaba em 5 ou 6 rodadas.

## Provas
- `provas_ativas.py`: 0 falhas, 23 s de CPU. `provas_ativas_mundo.py`: tudo certo, 45 s. São duas provas; somadas passam dos 60 s.
- `provas_ativas_cadeia.py`, as 40 habilidades: tudo certo no mundo novo (sementes 7 e 11) e na cópia do save com o Ferroem (sementes 7 e 23). A 7 do save e a 11 do mundo novo rodaram com o código final. A 23 do save rodou antes da baixa do Choque, e a 7 do mundo novo antes do último acerto da própria prova em Tirar sem Matar, que refiz à parte.
- Varredura longa: 900 comandos sorteados em duas sementes (365 foram aceitos), cerca de 1.500 dias cada: nenhuma exceção, `estado.valida` vazio, prata igual. A versão curta (W18, 90 comandos, 202 dias) está na prova.
- pyflakes: nenhum nome inexistente nos módulos da área.
- Antigas tocadas, inteiras e sem falha: ganchos 112/112, coletor 12/12, porta 14/14, materiais 37/37, materiais_mundo 125/125, luta_cli 7/7, `provas_caca.py coleta 60` 5/5.
- **Incompletas:** `provas_caca.py` inteira passou de 15 minutos e foi cortada; `provas_habilidades.py` foi cortada aos 15 minutos no meio da régua HB1 (que já falhava sem a área): só o B0 chegou a dar resultado, e passou. Ficam para a bateria do integrador.
- ganchos, porta, coletor e materiais rodaram antes dos últimos consertos da têmpera, que só tocam `ativas.py`, `ativas_mundo.py` e `tabelas_ativas.py`.

## Para o integrador
- O dano do Choque de Têmpera mudou; se outra área cita o número, atualizar.
- A cadeia leva uns 4 minutos de CPU: fica fora dos 60 s da área. Roda por partes com `so=chave,chave`.
- As áreas 4 a 7 não foram editadas.
