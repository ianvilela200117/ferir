# Área 9: os 6 problemas menores do juiz do código

Arquivos em /tmp/claude-0/s/431089497192/scratchpad/wt/a09/motor10 (sem commit, sem tocar em mundo/).
Cópia de antes dos quatro que mudei: /tmp/claude-0/s/431089497192/scratchpad/a09_antes/

## O que mudou e a prova (casos em provas_passivas_matriz.py)
1. Banco, segurar antes de quebrar. `passivas_renda.py:_sai`: rola o mesmo dado de depois da quebra; quem fica vai ao passo 1 (antes: 0, sem rolar).
   `tabelas_passivas_renda.py`: `BANCO_FICA = 4` dá a frase e a rolagem. Prova `banco · segurar`: 300 sementes, antes e depois de quebrar, perto de 40%.
2. Punho, letra b. `_sai` guarda o silêncio em `marca.renda.castigo['calado']`; `_r_punho` lê de lá.
   Prova `punho calado · a primeira notícia`: com e sem largar e refazer, nada vem antes do dia dito.
3. Paga dita depois de sócio ou falsário. Novas `paga_bigorna`, `parte_pct` e `mao_diz` em `passivas_renda.py`; `_r_bigorna_rua`, `revendida`, `aceita` e `c_puxa` usam.
   `mao_diz` também avisa o silêncio do Punho e do Ouvido. Prova `a tela diz o que a conta paga`.
4. `ver` e o sócio. Nova `_tirado` (bloco "O QUE AINDA LHE TIRAM": desconto, silêncio, metade, armas velhas, trato barrado, porta seca, cada um com o dia do fim ou "sem prazo").
   Ouvido mostra "calado até o Dia X". O sócio aparece na linha do trato, sem zelo; `c_zela` recusa antes de gastar.
5. Preço do Ferro vai Primeiro. `passivas.py`: `_vestivel_inteira` escolhe entre as armaduras e escudos dele, vestidos ou não; nova `_marca_ferro`.
   `c_aprende` fixa a peça dita pelo código dela (não só pelo nome); se mudou, diz e não gasta; o comando seguinte paga.
   Começado o treino, não vale peça de categoria menor que a dita (`marca.passivas['ferro_dito']`, apagado ao aprender, em `_ganha`).
   O preço do Erro Guardado também passa a conferir a peça pelo código. Provas `a peça dita · sem uso / dada / trocada`.
6. Matriz. Cabeçalho agora lista o que é posto à mão. Nova M5 (`a vida solta`): oferta, sinal e quebra vêm da virada e da caixa;
   à mão só o corpo descansado, a prata da bolsa e a resposta `a`.

## Grade pedida
`castigo · trato × letra a/b/c × (largar e refazer | sair e voltar)`, para os 10 tratos: nenhum castigo encurtou, e `ver` diz os que ficam.
Onde há sócio ou sinal aberto, `larga` recusa, e o caso para nessa recusa.

## Resultado
- provas_passivas_matriz.py: 474 casos, 0 falham.
- Passaram: provas_passivas, _caminho, _dons, _forca, _oficina, _porta, _renda, _save, provas_quedas, provas_coletor, provas_ganchos.
  Depois só acrescentei comentários `# (variedade)` em passivas.py e repeti provas_passivas.py.
- Não rodei: provas_passivas_ano.py (fora da ordem) nem as provas de outras áreas.

## Para o juiz saber
- Ajustei provas antigas da matriz: "sem com que pagar o Ferro" agora tira as peças dele (não só o uso) e "cobrado" exige a melhor peça.
- O preço do Ferro pode ficar mais caro que antes: a melhor peça guardada agora conta, sempre dita pelo nome antes.
- Se as peças da categoria dita acabarem, a lição espera até ele ter outra (ou troca de treino após 91 dias).
- Visto e não mudado: perder a oficina encerra o trato da bigorna, e um trato novo depois nasce sem sócio.
