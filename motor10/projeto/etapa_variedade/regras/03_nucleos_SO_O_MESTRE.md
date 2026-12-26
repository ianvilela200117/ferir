# 03. Os núcleos: SÓ O MESTRE

- **O contador** (`mundo.oculto['despertar']`, 0 a 100): só `nucleos.desperta_ef(E, FEITO, n)` escreve nele, e qualquer área chama esta função. Os valores estão em `tabelas_segredo.FERAS['DESPERTA']`; os feitos, um a um, saem em `python3 nucleos.py mestre`. O que não passou pela mão do jogador leva `mundo/` na chave, e soma até 15 por ano.
- **Os três da entrada** estão em `tabelas_segredo.FERAS['ENTRADA_NUC']`: o núcleo calado do fundo da Garça, a serpe certa dos Penhascos das Águas, e a peça do rival, que nasce no Dia 42 da etapa e vira notícia de 10 a 20 dias depois. Se o save já não tem a sala, a serpe ou o rival, aquele se pula sozinho.
- O rival dessa peça não sabe o que ela quer, e nunca aprende sozinho: ou alguém lhe diz, ou alguém a arranca.
- **Os sonhos** do segundo acordo (`SONHOS`): um a cada 28 dias, um por espécie. O da harpia não tem frase no arquivo: `so_mestre` diz de quem é a voz, e o Mestre a escolhe. O primeiro sonho o jogador deve entender mal.
- `nucleos.py mestre` diz também quem, no mapa, traz núcleo certo na próxima morte: é o que o sinal conta a quem souber ler.
- O que uma espécie devolvida deve fica em `nucleos/volta`; a linha do SÓ O MESTRE lembra até ser feita.
