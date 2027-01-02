# MOTOR 10 — o motor novo, para um MUNDO NOVO

Esta pasta NÃO faz parte do save do Ferir. Nada daqui vale para aquele jogo, e nenhum script daqui lê ou escreve os arquivos dele.
É o motor que o jogador mandou fazer depois da revisão do Dia 507 (`../REVISAO_MOTOR10.md`), para começar um mundo do zero.

Para trabalhar no Motor 10, ler nesta ordem:
1. `PROJETO.md`: o plano, as etapas e as decisões do jogador (o que já foi decidido está marcado).
2. `REGRAS.md`: o livro de regras (um só, por assunto).
3. `MUDANCAS.md`: o que mudou, quando e por quê.

Conferir que tudo segue de pé: `python3 provas.py 600` (a luta, os itens, os bichos e a magia na luta), `python3 provas_mundo.py` (o mundo, em 24 partes: as três dele, da etapa 1 e do alicerce da etapa 2, e os 21 bancos que ele chama, do mercado à build do nascimento e ao ano em 20 sementes; a última linha diz quantas provas passam) e `python3 estresse.py 1500` (lutas ao acaso, com e sem magia). Os dois primeiros são longos: contar com meia hora ou mais cada um. À parte, porque o `provas_mundo.py` não os chama: `provas_habilidades.py`, `provas_dons.py`, `provas_arvore.py`, `provas_unicas.py`, `provas_luta_cli.py` e os treze da equipe do Dia 310 (abaixo). As saídas da última rodada ficam em `dados/`.
Para experimentar: `python3 vila_teste.py PASTA [povo=POVO] [inclinacao2=CAMINHO]` cria a vila de teste, fora do cânone (o guia é o `GUIA_VILA.md`); `python3 vila_teste.py magia PASTA` acrescenta a etapa da magia a uma vila que já existe, e `python3 vila_teste.py fantasia PASTA [inclinacao2=CAMINHO]` acrescenta a etapa 4b a uma vila que já tem a magia.
Os números moram nas páginas `tabelas*.py`. Só o `estado.py` grava o mundo. Os rascunhos de projeto ficam em `projeto/` (os contratos: `projeto/ETAPA_MAGIA.md` e `projeto/ETAPA_4B.md`).

## A etapa da magia (feita)

Os dons e os talentos (capítulo 10 do `REGRAS.md`), a magia na luta (11), a alquimia e o encanto (12), as maldições (13), a magia no mundo (14), as criaturas (15) e os covis e a vila de teste com a magia (16).
Os módulos novos: `talento.py`, `magia.py`, `magia_mundo.py`, `alquimia.py`, `maldicao.py`, `encanto.py`, `criaturas.py`; as páginas novas: `tabelas_talento.py`, `tabelas_magia.py`, `tabelas_magia_mundo.py`, `tabelas_criaturas.py`.
Os bancos novos (o `provas_mundo.py` roda os três): `provas_talento.py`, `provas_magia.py`, `provas_criaturas.py`; as metas da magia na luta estão no `provas.py` (`python3 provas.py 600 magia`).

## A etapa 4b (feita): as masmorras e o mundo de fantasia

As masmorras (capítulo 17 do `REGRAS.md`), o ladino (18), os povos do personagem (19) e os dragões (20). O juízo e as respostas do jogador (E1 a E4): `projeto/etapa4b/DECISOES.md`.
Os módulos novos: `masmorra.py`, `manha.py`, `povos.py`, `dragoes.py`; as páginas novas: `tabelas_masmorra.py`, `tabelas_manha.py`, `tabelas_povos.py`, `tabelas_dragoes.py`.
Os bancos novos (o `provas_mundo.py` roda os seis): `provas_4b.py` (o alicerce), `provas_masmorra.py`, `provas_manha.py`, `provas_povos.py`, `provas_dragoes.py` e `provas_fantasia.py` (a integração: o comando da vila, o povo do personagem, o covil pela masmorra, quem vê no escuro, a mina, o anão na pedra).

O verificador independente conferiu a 4b e achou 13 defeitos; o acerto os consertou, com prova no banco (`MUDANCAS.md`, "Etapa 4b, segunda volta").
**Depois dela, a etapa final** (as etapas 3, 5, 6 e 7: a região, a corrida, o medo, a história e a criação): ver abaixo.

## A vila de teste do jogador (`ensaio/`)

**O save do jogador já tem a etapa da magia** (posta no turno 5 com `vila_teste.py magia ensaio inclinacao=fio`: a inclinação do Maro, escolhida pelo jogador, é nas lâminas).
**A etapa 4b ainda não está no save:** entra com `python3 vila_teste.py fantasia ensaio [inclinacao2=manha]` (só por eventos; recusa rodar duas vezes; com a luta aberta, espera ela fechar). A segunda inclinação do Maro só pode ser a manha, o único caminho que ele ainda não rolou: é escolha do jogador.

**O Maro não é o personagem do jogador** (decisão 20): o `ensaio/` não se joga mais e fica só como vila de teste que os bancos copiam para conferir o motor (por isso ninguém escreve nele). O jogo de verdade é o mundo novo (`mundo/`, abaixo). O que segue é como a vila de teste se jogava.

O jogador jogou uma vila de teste, fora do cânone, para sentir a luta, a forja e o custo de viver, e mandar mudar o que quisesse. O save é a pasta `ensaio/` (Maro, guerreiro, em Pedra Rasa).
Para retomar, de dentro de `motor10/`:
1. `export MOTOR10_MUNDO=ensaio`
2. ler `ensaio/RETOMAR.md` (o que houve e as PERGUNTAS ABERTAS: o jogador responde por código, "1a.2b");
3. `python3 turno.py responde "1a.2b"` e `python3 turno.py abre` (a `MESA.md` traz o que é preciso para narrar);
4. jogar pelos comandos do `GUIA_VILA.md`; todo dado sai de script e rola uma vez;
5. no fim: duas perguntas (`turno.py pergunta`), `turno.py fecha "o que houve"`, e commit e push.
O que o jogador mandar mudar no motor vira regra no `REGRAS.md`, com linha no `MUDANCAS.md`, e só vale depois de os bancos passarem.

## A etapa final (feita): a região que responde, a corrida, o medo, a história e a criação do personagem

As estradas e a viagem, a gente com memória e o querer da semana, a notícia, a caixa, as missões (capítulos 21 a 23 do `REGRAS.md`); os 40 rivais, a conta rápida, o ranking,
o torneio e o leilão (24); as frentes, a calamidade, o herdeiro e o nêmesis, o diretor (25); a história de 400 a 1.000 anos e o mundo gerado (26); a criação do personagem dentro
de uma casa (27). O contrato: `projeto/ETAPA_FINAL.md`; as escolhas para o jogador rever: `projeto/etapa_final/DECISOES.md`.
Os módulos novos: `tabelas_regiao`, `nomes`, `historia`, `gera`, `regiao`, `viagem`, `gente`, `noticias`, `caixa`, `missoes`, `frentes`, `rivais`, `conta`, `diretor`, `cria`;
os bancos: `provas_regiao.py` (as peças) e `provas_ano.py` (o ano em 20 sementes e os robôs), os dois no `provas_mundo.py`.

## A etapa do Dia 310 (feita): a build, as únicas, a forja de quatro partes, os povos, a matéria Rara e o mundo mágico

O pedido do jogador no turno 88 ("o save é muito medieval e pouco mágico"; depois, "cada classe deve ter habilidades únicas"). Quem nasce escolhe a build (a arma, duas técnicas e uma classe com a única dela), e a luta mostra as ordens de agora; a forja rola quatro partes; cada povo tem vantagem grande e desvantagem grande; a matéria Rara se compra, e o coletor se contrata; a loja paga 40%, com o balcão; o peso dos atributos vale fora da luta; o mundo tem truques, poções de cura e as Artes.
A regra: `REGRAS.md` (3.17, 7.3 e 7.6, 8.8, 19, 27.1 e 27.2, 29.6, 29.11, 33.12 a 33.16, 37.1, 38 e 39); o contrato e os treze rascunhos: `projeto/etapa_310/`.
Os módulos novos: `etapa310.py` (a entrada no save), `mare.py`, `contrato.py`, `tabelas_build.py`, `agora.py`, `unica.py`, `unica_luta.py`, `unica_oficio.py`, `unica_gente.py`, `cura.py`, `tabelas_unicas.py` e os dados em `dados/unicas/`; refeitos: `povos.py` e `cria.py` (com as builds).
Os bancos novos: `provas_build.py` (BN1 a BN13) e `provas_mare.py` (MM1 a MM11), os dois no `provas_mundo.py`; à parte, `provas_unicas.py` (chama o `provas_unicas_luta.py` e o `provas_unicas_oficio.py`) e `provas_luta_cli.py [N] [so=LC1,...,LC7]` (a luta pela linha de comando, um processo por ordem, como o Mestre a toca: a luta retomada, a técnica que sobe de grau e o largar; e se a luta faz o que a linha da ordem promete). Refeito: `provas_povos.py`. O peso novo se prova no `provas_atributos.py` (AT11 a AT13) e no `provas_caca.py`.
**No save:** `python3 etapa310.py entrada` (uma vez; sem ela a criação recusa) e, só depois, `python3 cria.py reabre`: o personagem morreu, e quem nasce agora é o terceiro do jogador neste mundo.

## A equipe do Dia 310 (feita): treze frentes por cima da etapa

O jogador pediu uma equipe (um agente para cada coisa) e "não quero ter que, de novo, pedir para você refazer o motor". O contrato: `projeto/etapa_310/DESENHO_EQUIPE.md`; o texto de cada frente: `projeto/etapa_310/regra_*.md`. A regra e o que cada uma trouxe (o módulo e a página de números · o banco):
- **A luta que se lê** (3.18 a 3.20): `leitura.py`, `tabelas_leitura.py` · `provas_leitura.py`. **Os gestos da arma, a Hora Certa e as 19 técnicas** (42): `novas.py`, `tabelas_novas.py` · `provas_novas.py`.
- **Nenhuma habilidade muda** (29.12): `catalogo.py`, `tabelas_catalogo.py` · `provas_catalogo.py`. **A técnica que é só dele** (29.13): `evolui.py`, `tabelas_evolui.py` · `provas_evolui.py`. **O veio da única** (33.17): `veio.py`, `tabelas_veio.py` · `provas_veio.py`.
- **A segunda leva da magia** (40): `tabelas_feiticos.py`, `magia_cena.py`, `tempero.py`, `ensino.py`, `leva_magia.py` · `provas_feiticos.py`. **O céu e o improviso** (41): `ceu.py`, `improviso.py`, `tabelas_ceu.py`, `tabelas_improviso.py` · `provas_ceu.py`.
- **A bancada inteira** (43): `bancada.py`, `encomendas.py`, `cozinha.py` e as tabelas delas · `provas_bancada.py`. **O nome na lâmina** (45): `nome_lamina.py`, `tabelas_nome.py` · `provas_nome.py`.
- **A porta** (44): `porta.py`, `batida.py`, `tabelas_porta.py` · `provas_porta.py`. **O duelo, o inimigo que volta e a missão da classe** (46): `duelo.py`, `desafeto.py`, `caminho.py`, `tabelas_duelo.py` · `provas_duelo.py`. **A sombra** (47): `sombra.py`, `tabelas_sombra.py` · `provas_sombra.py`.
- **A parceria de ferreiro** (51): `parceria.py` · `provas_parceria.py`.
- **O ritmo do mundo** (52): `ritmo.py` · `provas_ritmo.py`.
- **Os acertos** (48), o que o livro dizia e a mesa não fazia · `provas_acertos.py` (a AC7 dá cada comando escrito nestes livros).

A entrada no save é a mesma da etapa, uma vez só: o `python3 etapa310.py entrada` chama as frentes que precisam dela (`etapa310.FRENTES`).

## A etapa da variedade: as 16 áreas

O pedido do jogador: mais variedade e mais fundo. A regra está no capítulo 50 do `REGRAS.md` e, inteira, em `projeto/etapa_variedade/regras/`; o desenho e o contrato, em `projeto/etapa_variedade/`.
Só vale no mundo com o marco da etapa: `python3 etapa_variedade.py entrada`, uma vez. Ela recusa enquanto faltar área. Sem o marco, o jogo sai igual, dado por dado.
Os números moram nas páginas `tabelas_*.py` de mesmo nome. `tabelas_segredo.py` e os arquivos com SO_O_MESTRE no nome guardam o segredo da história: nunca vão ao jogador.

Os módulos e as provas (a área · os módulos · as provas):
- A base · `ganchos.py`, `essencias.py`, `caderno.py`, `fila.py`, `etapa_variedade.py` · `provas_ganchos.py`, `provas_liga.py`, `provas_cruzada.py`.
- 1 Materiais · `materiais.py`, `materiais_mundo.py`, `materiais_defeito.py` · `provas_materiais.py`, `provas_materiais_mundo.py`.
- 2 Efeitos · `reacoes.py`, `efeitos_var.py`, `combina_var.py`, `estados_var.py`, `marcas_var.py` · `provas_reacoes.py`, `provas_estados_var.py`, `provas_marcas_var.py`.
- 3 Monstros · `feras.py`, `chefes.py`, `nucleos.py`, `nucleos_luta.py`, `nucleos_mundo.py` · `provas_feras.py`, `provas_chefes.py`, `provas_nucleos.py`.
- 4 Ofícios · `forja_alta.py`, `forja_outros.py`, `forja_saga.py` · `provas_forja_alta.py`, `provas_forja_outros.py`, `provas_forja_saga.py`.
- 5 Armas · `armas_var.py`, `armas_ess.py`, `armas_olho.py` · `provas_armas_var.py`, `provas_armas_ess.py`, `provas_armas_olho.py`.
- 6 Equipamentos · `vestes.py`, `vestes_coro.py`, `vestes_foco.py` · `provas_vestes.py` e os `provas_vestes_*.py`.
- 7 Magia · `elementos.py`, `elementos_var.py` · `provas_elementos.py`, `provas_elementos_var.py`, `provas_elementos_grade.py`.
- 8 Ativas · `ativas.py`, `ativas_mundo.py` · `provas_ativas.py`, `provas_ativas_mundo.py`, `provas_ativas_cadeia.py`.
- 9 Passivas · `passivas.py`, `passivas_renda.py` · `provas_passivas.py` e os `provas_passivas_*.py`.
- 10 Classes · `ramos.py` e os `ramos_*.py` · os `provas_ramos*.py`.
- 11 Luta · `cena.py`, `cena_fala.py`, `indole.py` · `provas_cena.py`, `provas_cena_fala.py`, `provas_indole.py`.
- 12 Reinos · `reinos.py` e os `reinos_*.py` · `provas_reinos.py` e os `provas_reinos_*.py`.
- 13 Lugares · `terras.py`, `terras_passado.py`, `terras_veios.py` · `provas_terras.py`, `provas_terras_passado.py`, `provas_terras_veios.py`.
- 14 Gente · `alma.py`, `lacos_var.py`, `boca.py` · `provas_alma.py`, `provas_lacos_var.py`, `provas_boca.py`.
- 15 Missões · `tramas.py`, `casos.py`, `quedas.py` · `provas_tramas.py`, `provas_casos.py`, `provas_quedas.py`.
- 16 Oficina · `oficina_viva.py`, `legado.py`, `marca_viva.py` · `provas_oficina_viva.py`, `provas_legado.py`, `provas_marca_viva.py` e os `provas_casa_*.py`.

## O MUNDO NOVO (o jogo de verdade): `mundo/`

**O mundo já está em jogo:** em que pé ele está, o `mundo/RETOMAR.md` diz. É a semente 5 (a primeira que passou em todas as faixas do banco do ano). O guia do Mestre: `GUIA_MUNDO.md` (a cola curta) e `GUIA_CAPITULOS.md` (os capítulos, por busca: `python3 guia.py PALAVRA`).
Para nascer um personagem, de dentro de `motor10/` (o mundo novo é o padrão: sem `MOTOR10_MUNDO`; depois de uma morte sem herdeiro, antes de tudo, `python3 cria.py reabre`, que abre as perguntas de hoje):
1. `python3 turno.py abre` mostra a MESA da criação: os povos (cada um com a vantagem, a desvantagem, os números e os caminhos fortes), os onze berços (famílias do mundo, e quem cria o filho dos outros; uma linha cada, com a prata que a casa dá hoje), com as três builds de cada um (também uma linha cada), os caminhos e as perguntas. Dito o berço, as três builds dele saem por inteiro. A oferta inteira: `python3 cria.py ofertas`.
2. O jogador responde por código ("1a.2c.3e.4b.5h": povo, berço, inclinação, build; a 5, só o humano, que a diz sempre: um caminho, ou "5r", nenhuma; a 6, à escolha, o veio da única) e diz o nome: `python3 turno.py responde "..."` e `python3 cria.py nasce nome=NOME`. Nada se completa sozinho: o que falta, o nascimento recusa e diz. Depois, `python3 historia_publica.py` refaz a `mundo/HISTORIA.md`.
3. Daí em diante, o turno de sempre (`GUIA_MUNDO.md`), e no fim de cada turno: `python3 turno.py fecha "o que houve" git`.
4. Desde o Dia 59 (a resposta 3a), o turno tem o bloco 📢 A VOZ: os fatos que o jogador tem direito de saber, entre colchetes, com as janelas da peça, da missão e da ficha (`GUIA_MUNDO.md`, "A VOZ").
