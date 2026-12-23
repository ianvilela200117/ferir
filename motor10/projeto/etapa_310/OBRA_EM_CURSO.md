# OBRA EM CURSO: a etapa do Dia 310 (ler ANTES de qualquer comando do jogo)

Este arquivo existe só enquanto a obra não acaba. Quando ela acabar, ele é apagado e a linha do `CLAUDE.md` que aponta para ele sai.

## O estado
- **O motor novo já está neste ramo, mas AINDA NÃO ENTROU NO SAVE.** Não rodar comando do jogo contra `motor10/mundo/` (nem `turno.py abre`, nem `cria.py`, nem `etapa310.py entrada`) antes de terminar a lista abaixo. Ensaios só numa cópia: `cp -r motor10/mundo /tmp/copia` e `MOTOR10_MUNDO=/tmp/copia python3 ...`.
- O save está no Dia 310, com o personagem morto (Fenrir) e o turno 88 aberto. No caderno (`mundo/turno.json`) estão abertas as perguntas 1 a 4 (a criação antiga) e 5 a 9 (o motor).
- **O que o jogador respondeu (turno 88):** 5a, "mas a habilidade deve ser de acordo com a build montada no nascimento"; 6a (a forja de quatro partes, em que tudo o que ele evolui conta); 7c (a matéria Rara à venda E o coletor contratado); 8a (os povos com vantagem e desvantagem muito grandes); 9a (o personagem novo espera o motor novo); "o save é muito medieval e pouco mágico" (poção de cura, muitos magos, muitas classes).
- **E pediu depois:** "cada classe deve ter habilidades únicas"; "quando terminar, você abre as perguntas do personagem de novo"; e uma equipe de agentes, cada um com uma função (pesquisa do Satisfy e de outros RPGs, espião, código, magia, habilidades, ofícios), porque "eu não quero ter que, de novo, pedir para você refazer o motor".

## O que está pronto neste ramo
- A etapa inteira: a forja de quatro partes, o peso novo, os povos, a matéria Rara (a feira rara e o contrato), o mundo mágico (a Maré, as poções, 37 variantes de classe, 11 berços), as 24 Artes, as 359 únicas, as 33 builds, as ORDENS DE AGORA, a economia, a entrada (`etapa310.py`), a oferta enxuta e os quatro livros.
- A revisão: 51 defeitos achados, todos consertados em quatro frentes, e cada conserto conferido por outra pessoa (`projeto/etapa_310/revisao_achados.json`).
- Da equipe, já montado: a bancada inteira (`bancada.py`, `encomendas.py`, `cozinha.py`) e a segunda leva de feitiços (`tabelas_feiticos.py`, `magia_cena.py`, `tempero.py`, `leva_magia.py`).

## O que está sendo montado (a equipe)
O contrato é o `projeto/etapa_310/DESENHO_EQUIPE.md`, uma seção por frente: 1 bancada (por conferir) · 2 porta · 3 nome · 4 duelo · 5 sombra · 6 veio · 7 leitura · 8 novas · 9 catálogo · 10 evolui · 11 magia (terminar) · 12 céu · 13 acertos.
Cada frente tem um construtor e um conferente, numa árvore de trabalho própria (fora do GitHub até ser junta). **Se a sessão cair, o que não foi junto neste ramo se perde: a frente que faltar fica de fora, ou se refaz pelo contrato.** O que entrou está em `etapa310.FRENTES` e tem o `provas_<frente>.py` dele.

## O que falta, nesta ordem
1. **Juntar as frentes** que ficarem prontas (a união em `etapa310.FRENTES` e `tabelas_mundo.MODULOS`; os livros: os `projeto/etapa_310/regra_<frente>.md` entram no REGRAS como capítulos 40 em diante, e no MUDANCAS, LEIA e GUIA).
2. **A bateria inteira com N=300**, de dentro de `motor10/`. Falhas ANTIGAS, que já existiam antes da etapa e não são dela: provas M10, provas_habilidades HB1, provas_dons DN1, provas_ano AN5 e AN7 (acaso).
3. **Refazer a entrada numa cópia do save** e conferir a saída (`saidas/entrada_310.txt`): a prata do mundo igual, o estado inteiro, a segunda vez recusa; nascer pelo caminho do jogador e tocar uma luta pela linha de comando.
4. **Levar ao save, na mão do Mestre, de dentro de `motor10/`, nesta ordem:**
   - `python3 turno.py livre 5 "a, mas a habilidade devem ser de acordo com a build montada no nascimento"` (o `livre` ANTES do `responde`)
   - `python3 turno.py responde "6a.7c.8a.9a"`
   - `python3 etapa310.py entrada` (ler `mundo/saidas/entrada_310.txt` inteiro)
   - `python3 cria.py reabre`
   - `python3 turno.py abre` (ler a MESA inteira)
   - `python3 turno.py nota "..."` (o que o próximo Mestre precisa)
   - `python3 turno.py fecha "..." parado git` (conferir o RETOMAR e o push)
5. **Contar ao jogador** o que mudou, em português simples, e fazer as 🎯 PERGUNTAS do personagem pela oferta enxuta (`python3 cria.py ofertas curto`): povo, berço, inclinação, build, a segunda inclinação (só o humano), o veio da única (se a frente entrou) e o nome.
6. Apagar este arquivo e a linha do `CLAUDE.md`.
