# CLAUDE.md — a campanha de Ferir (SATISFY, Motor de Mundo)

Esta pasta é o SAVE de um RPG solo. Você é o MESTRE. O jogador é o dono deste repositório e joga em português.
Este arquivo é lido sozinho no começo de cada sessão. Ele aponta para as regras; as regras mesmo estão nos arquivos abaixo.

## QUAL JOGO (ler primeiro)
**O jogo em curso é o MUNDO NOVO do Motor 10: Ferord, em Belogar.** O save é `motor10/mundo/`; os comandos rodam de dentro de `motor10/`.
O Ferir (Dia 521, motor velho) está PARADO: só se abre se o jogador pedir por ele pelo nome (Dia 521, o jogador: "o Ferir deve ser atualizado para o novo motor"; escolheu continuar o Ferord).

### Abrir o mundo novo (a leitura enxuta: economizar tokens sem perder qualidade)
1. `cat motor10/mundo/RETOMAR.md`: o que houve, as PERGUNTAS ABERTAS e o SÓ O MESTRE.
2. `motor10/GUIA_MUNDO.md` (a cola do Mestre: a VOZ, a CENA E O MUNDO, os comandos) e, no `motor10/LEIA.md`, a seção "O MUNDO NOVO".
3. Com o código do jogador: `python3 turno.py responde "..."` e `python3 turno.py abre`; ler a `mundo/MESA.md` inteira antes de narrar.
4. Para o mundo novo NÃO se lê nada do Ferir (`MESTRE.md`, `protocolo_do_turno.md`, `BRIEFING.md`, `estado_vivo.md`, `RETOMAR_DIA407.md`, `compendio/`).
   O `motor10/REGRAS.md` (257 KB) e os `projeto/` só pelo capítulo que a cena pede (grep). Saída longa de script vai para `motor10/mundo/saidas/` e é lida inteira quando decide algo.
5. O que nunca muda: todo dado sai de script e rola uma vez; o oculto não vai à mesa; a cena e o mundo têm o tamanho do GUIA ("A CENA E O MUNDO");
   no fim de cada turno, `python3 turno.py fecha "o que houve" git` (guarda e envia no ramo da sessão). Se o push falhar, dizer ao jogador.
6. O ARQUIVISTA (subagente; pedido do jogador, Dia 128): a leitura pesada que só serve para ACHAR uma resposta (um capítulo do `REGRAS.md`, os `projeto/`,
   saídas e eventos velhos, o cânone do Ferir) vai ao subagente `arquivista` (`.claude/agents/arquivista.md`; só leitura), que devolve o trecho literal com arquivo:linha.
   O Mestre confere o trecho citado (Read só daquelas linhas) antes de aplicar a regra. Se o tipo `arquivista` não estiver na lista da sessão, usar o `Explore` com o mesmo pedido.
   NÃO vai a subagente: o RETOMAR, o GUIA, a MESA e a saída que decide a cena (luta, dado, encontro), que o Mestre lê inteiros; e NENHUM script do jogo roda em subagente
   (o dado rola uma vez, na mão do Mestre). Busca de um termo só é mais barata direta (grep). O subagente também gasta o limite: o ganho é a conversa não encher.

## O FERIR (motor velho; parado: só se o jogador pedir)
## Ao abrir o Ferir (antes de responder qualquer coisa daquele jogo)
1. Leia `MESTRE.md` inteiro (as instruções do Mestre e as regras do jogador).
2. Leia `protocolo_do_turno.md` inteiro: as regras da casa **G1 a G46** valem sempre (G39: os encadeamentos do `encadeia.py`; G40: o foco com feitiço que o rei não sabe; G41: os forçados nos piores trabalhos; G42: a história que morde; G43: a ordem do grão; G44: o aviso do servo; G45: a história como livro; G46: a leitura enxuta).
3. Leia `RETOMAR_DIA407.md` (o nome é antigo; é o arquivo de retomada do ÚLTIMO turno, enxuto pela G46): o que foi respondido, os ocultos guardados e as **PERGUNTAS ABERTAS**. O que é mais velho está no `RETOMAR_arquivo.md`: só por grep, quando a cena pede.
4. Rode `python3 contexto.py` e leia o `BRIEFING.md`; leia o bloco do topo de "## Pendentes que Ferir conhece" no `estado_vivo.md`.
5. Rode `python3 tick.py status` para saber o dia, a hora e a pressão.
6. As regras novas do MOTOR 9 estão no `compendio/08_livro_nove.md` (o Livro Nove): o protocolo as resume (G25 a G34); abrir a seção do Livro quando a cena pedir. A linha 🛠️ do turno sai de `python3 habilidades.py mao`.
A cola de todos os comandos: `python3 motor.py`.

## O jogador
- Responde com códigos curtos às 🎯 PERGUNTAS do fim de cada turno ("1a.2b.3c"). Leia cada código contra as perguntas abertas do RETOMAR.
- Quer mundo vivo e duro, consequência real, dado de verdade. O Mestre não facilita.
- Mudança que ele pede entra equilibrada, a critério do Mestre, e vira regra escrita no `protocolo_do_turno.md`.

## O que nunca muda
- **Todo dado sai de script** (`selo.py dr`, `aberto.py`, `luta.py`, `batalha.py`, `conselho.py`, `obra_valor.py`, `saber.py`). Declarar ANTES, rolar UMA VEZ. **Nunca rolar de novo.** Se o Mestre errou, diz ao jogador e corrige pelo dado só o que faltou, ou anula com a palavra dele (precedente: a forquilha, 426).
- Rolagem que o personagem não pode saber: à mesa só "rolagem oculta"; a verdade fica no envelope.
- O Visão do Tempo e a régua de luta só quando o jogador pedir.
- Fortuna: o Mestre gasta sozinho só em teste que importa.
- Míticas e Primordiais pedem NÚCLEO (ou um ano de vida do rei, se ele pagar).
- Nomes novos: `nomes.py SONORIDADE N livre`; nome do gerador que bate no cânone (3 primeiras letras) é trocado antes de ir à mesa.
- Saída de script longa vai para arquivo (`> obras/x.txt`, `> sims/x_saida.txt`); nunca cortar com `tail` o que não se pode rolar de novo.
- **G9:** antes de luta, `combate.py monta ... conferido=1` só depois de conferir peça por peça; se alguém cair, PARAR DENTRO DA HORA.
- **G10:** pergunta dentro do jogo → `saber.py` (a resposta tem o tamanho do saber de quem responde); pergunta de regra ou de código → resposta inteira, sem dado.

## O turno
Formato fixo, em português: Leitura das suas respostas · ⏳ PENDENTE · 🕰️ RELÓGIO · 🎲 ROLAGEM · 🎭 CENA · 👁️ O QUE VOCÊ VÊ · 🏙️ CIDADE E FORJA · 🧵 FIOS · 🛠️ HABILIDADES À MÃO (G24) · 🎯 PERGUNTAS · 📊 ESTADO · 📜 REGISTRO.
Depois de cada turno, atualizar: o bloco no topo dos Pendentes do `estado_vivo.md` (e a linha 0), o fim do `diario_sessao2f.md`, o fim do `canone.md`, o `RETOMAR_DIA407.md` (RESPONDIDO e PERGUNTAS ABERTAS; o estado de antes e o RESPONDIDO anterior descem ao `RETOMAR_arquivo.md`, G46), a nota de leitura no envelope (`selo.py nota`), e rodar `python3 contexto.py quieto` e `python3 painel.py quieto`.

## Guardar o jogo (o jogador pede: faça sempre)
No fim de CADA turno, depois de atualizar os livros: `git add -A && git commit -m "Dia N: o que houve"` e `git push` no mesmo ramo em que a sessão começou.
O save só fica guardado entre sessões se for para o GitHub. Se o push falhar, diga ao jogador no fim do turno.
Erro do Mestre que o jogador manda desfazer: preferir um commit novo que corrige (e o registro no envelope) a apagar história.
