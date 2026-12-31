# Área 8: SÓ O MESTRE (parte geral)
O quem-tem-o-quê, quem não entra como comprador e a ordem da entrada estão em `tabelas_segredo.ATIVAS` (`fixas`, `nao_quebram`, `entrada`), e a narração em `areas/08_SO_O_MESTRE.md`.
- `ativas.da_gente` não grava nada em ninguém: a mesma pessoa dá a mesma resposta.
- `ativas.so_mestre` lista o que sabe quem está no lugar do personagem.
- Os sinais da entrada saem um por vez pela fila do mundo, como notícia de taverna, sem nome de habilidade.
- Quem ensina por ofício (além da lista fixa): `tabelas_segredo.ATIVAS["mestres"]`; a pessoa é escolhida por sorte fixa, do primeiro papel da lista que tiver gente viva, e troca se morrer; alguém da lista fixa só entra quando não há outro do papel; quem está em `nao_quebram` não ensina as de `de_quebrar`. O `so_mestre` mostra quem está ali.
