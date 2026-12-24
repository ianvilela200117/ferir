# As ferramentas da obra (não se leem para jogar)
Tudo roda numa CÓPIA do repositório, nunca no save.
- `bateria.py COPIA/motor10 N K [so=a,b] [fora=a,b]`: todos os bancos de provas, K de cada vez; o resumo em `COPIA/logs/RESUMO.txt`. Precisa do `zz_geral.py` copiado para dentro do `motor10` da cópia (as provas gerais).
- `macaco.py SAVE PASTA SEMENTE N`: um jogador maluco dá N ordens numa cópia do save; acusa o que quebra e o que a tela oferece e recusa.
- `ligas.py COPIA/motor10`: as chamadas que não encaixam, sem rodar nada.
- `pagina/`: a página "Nascer em Belogar" (https://claude.ai/artifact/51BFY3aaPgHX8EfQjkPHWS). De dentro do `motor10`: `python3 projeto/ferramentas/pagina/extrai.py PASTA/dados.json`, depois `monta.py PASTA`. Só se refaz se mudar o que a criação oferece.
Banco com N pequeno cai por amostra: antes de mexer num número, repetir com muitas lutas (dons 4.000; árvore 4.000; habilidades 8.000; povos 1.500; dragões 2.000; masmorra 1.200).
