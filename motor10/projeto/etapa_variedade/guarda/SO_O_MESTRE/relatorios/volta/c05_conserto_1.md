ARREMATE DA ÁREA 5 (armas), em /tmp/claude-0/s/431089497192/scratchpad/wt/c05/motor10. Sem commit e sem nada escrito em mundo/.

1. **`conter` ligado: consertado.** A opção agora sai como `não conter o jeito`, com o mesmo texto no nome e a descrição "guarda o fôlego: não contém jeito nenhum".

2. **Frases sobre quem já caiu: consertado.** Além da lança, pegavam em quem caiu: a azagaia que fica, a peça malhada, o gasto do peso, o gasto de armadura da podridão, o elo e a passagem que atravessa. A prova E16 cobre as 24 essências nos 3 níveis e os jeitos que marcam o alvo.

3. **Recusa de feitio: consertado.** A frase é "você não sabe fazer feitio com esse nome: ?", igual para o que existe e o que não existe.

4. **Sorte e tempo: consertado.** Os números saem como os dos golpes, os pronomes viraram nomes e a ordem repetida leva o nome da pessoa, não o texto digitado.

5. **A ação a mais não conta: consertado.** Está dito na resposta do chamado do tempo e no texto da essência.

6. **Machado com tempo e vento: consertado, um deles dentro do erro.** A barba tira até 4 da guarda (antes 8) quando a lâmina traz uma dessas essências. O par entrou no AFO6, em duelo contra escudo.
   - Com 800 lutas (erro 4): tempo +14,5 e +18,1; vento +16,1 e +15,0 (Épica e Lendária; tetos 15 e 21).
   - O vento na Épica passa 1,1 do teto, dentro do erro. Uma medida com 1.200 lutas deu +14,5.

7. **Mão do mundo: consertado.**
   - A passagem atira a arma quando não alcança ninguém e, no nível baixo, atravessa quando isso deixa o inimigo entre ele e um aliado. A E18 exige uso mínimo no 2 contra 2.
   - O atravessar não mexe na vitória, nem para mais nem para menos (800 lutas por ponto).
   - O malho não sobe mais contra quem já entrou por baixo. No AFO3/AFO4 do malho (700 lutas): +5,6 sem resposta e -4,3 com ela.

8. **Vida, terra e elo: consertado.**
   - A vida passa a fechar 35% na Épica, 70% na Única e 100% na Lendária. Na cena dela (2.400 lutas), a vitória vai a +1,8 e +3,0 e a cura por luta dobra.
   - A página da terra e a do elo dizem que servem em grupo.

9. **E10 e AFO7: consertado.** A E10 agora confere de verdade o golpe de corte. O AFO7 roda com 2.400 lutas ou mais.

10. **Tela de verdade: consertado.**
    - Abrindo por `ato.luta_nova` e lendo `agora.linhas`, uma varredura de 651 opções da área (antes dos últimos ajustes de número) não achou nenhuma "possível" recusada nem nenhuma "não agora" que servisse.
    - `NOME` no lugar de um nome saiu das recusas, da ajuda e do `chamar` sem alvo.
    - A E20 é a versão curta dessa varredura, dentro da prova.

**Adaga:** ficou como está. A página (`ruim`) agora diz que ela perde em duelo aberto contra gente treinada.

**Ajuste de prova:** na E14 do elo, os alvos passaram a nível 75. A contagem antiga incluía frases ditas sobre quem caía; o limite não mudou.

**Provas:**

| Prova | Resultado | Processador |
|---|---|---|
| `provas_armas_ess.py` | 32/32 | 33 s |
| `provas_armas_var.py` | 34/34 | 58 s |
| `provas_armas_olho.py` | 17/17 | 12 s |

Cada uma fica abaixo de 60 s; somadas passam (cerca de 103 s). Não enxuguei nada.

Da prova longa rodei só o AFO3/AFO4 do malho, o AFO7 da vida e o par novo do AFO6. Não rodei o resto dela nem `provas_leitura.py` e `provas_luta_cli.py`, que ficam com o integrador.

O texto das regras foi atualizado em `projeto/etapa_variedade/regras/05_armas.md` e `05_armas_essencias.md`.