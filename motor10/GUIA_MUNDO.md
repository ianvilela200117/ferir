# GUIA DO MUNDO NOVO: A COLA DO MESTRE (curta; lê-se inteira ao abrir)

O save é `motor10/mundo/`; os comandos rodam de dentro de `motor10/`. O resto do guia mora no `GUIA_CAPITULOS.md` e NÃO se lê inteiro: `python3 guia.py PALAVRA` traz o capítulo (`python3 guia.py` lista). A regra, no `REGRAS.md`, pelo capítulo (grep).

## Abrir a sessão
1. `cat mundo/RETOMAR.md`: o que houve, a prata do turno, os COMBINADOS VIVOS, os PRAZOS DOS PRÓXIMOS 7 DIAS, as PERGUNTAS ABERTAS, o SÓ O MESTRE.
2. `python3 turno.py responde "1a.2b"` (os códigos do jogador; por extenso: `turno.py livre N "..."`) e `python3 turno.py abre`.
3. A saída do `abre` é a MESA CURTA (até 8 KB): a ficha, a prata, as perguntas, os prazos e só o que mudou. Quando a cena pede uma parte: `turno.py abre parte mercado` (oficina, caça, magia, quadro, notícias, estradas, mestre...). Tudo: `turno.py abre inteira`.

## A mensagem do turno (a ordem é esta)
1. **🎯 PERGUNTAS, NO TOPO.** As perguntas abertas, com o número da MESA e as letras. O jogador lê no celular: a decisão vem antes da leitura.
2. **📢 A VOZ:** os fatos que ele tem direito de saber, entre colchetes, com os números copiados do script (`guia.py voz`).
3. **A CENA:** NÃO se encurta. Cada dia que importa ganha a sua vinheta; em turno de vários dias, de 6 a 12 parágrafos (`guia.py cena`).
4. **🌍 O MUNDO:** de 3 a 8 parágrafos; só o que o personagem pode ver ou ouvir.
5. **🎲 Os dados** do turno e **a prata** (a linha "A prata do turno" do RETOMAR: a cama e a comida aparecem, e a conta fecha).
- **NO MÁXIMO 3 DIAS DE JOGO POR MENSAGEM.** Chegou ao terceiro dia, o Mestre fecha o turno e pergunta. Ordem longa do jogador ("segue até...") vira vários turnos de até 3 dias, cada um com as suas perguntas. A MESA conta os dias e avisa.
- O oculto não vai à mesa: nada do SÓ O MESTRE, rolagem oculta sai como "[rolagem oculta]".

## A cada turno
- Todo dado sai de script e rola UMA vez. Fica para sempre no `dados.jsonl`. **Save não se volta para rolar de novo** (REGRAS 53.2).
- `teste.py "o que se tenta" ATRIBUTO contra=N`: 23 fácil · 27 comum · 31 difícil · 37 duro · 43 quase impossível. A mesma tentativa não se repete no mesmo bloco; o atributo treina uma vez por bloco.
- O que a cena inventa entra por `estado.py mestre '[...]' "o que houve"`. Se mexe em prata, nível, vida ou item, sai no RETOMAR com a marca DO MESTRE e a quantia, à vista do jogador. A luta largada também.
- **COMBINADOS:** favor, promessa, recusa ou nota que ainda vale: `combinados.py novo favor|promessa|recusa|nota "texto" [ate DIA]`. Só sai quando o JOGADOR mandar: `combinados.py sai N "o que ele disse"`.
- **PRAZOS:** `combinados.py ver`. Prazo do personagem que vence em até 3 dias vira pergunta com a chave no texto (`turno.py pergunta "[cx0031] ..." "a=..." "b=..."`), ou o `fecha` recusa. Pedido da caixa: `caixa.py pergunta XID`, e a resposta `caixa.py responde XID LETRA`.
- **O número da pergunta é um só:** o da MESA é o do RETOMAR e o do save. O `fecha` não renumera.
- Fechar: pelo menos duas perguntas abertas, e `python3 turno.py fecha "o que houve" git` (só conversa: `parado`). O `fecha` escreve o RETOMAR e a MESA e guarda o turno em `mundo/turnos/`. Se o push falhar, dizer ao jogador.
- Mudança de regra: perguntar ao jogador antes; aceita, vira regra escrita (REGRAS e `GUIA_CAPITULOS.md`) e linha no `MUDANCAS.md`.

## Se algo quebrar
- "o arquivo X do save está quebrado" ou "falta": `python3 confere.py` (só lê) e `python3 confere.py conserta` (refaz do registro de eventos; guarda cópia em `quebrados/`). Contar ao jogador.
- "OUTRO COMANDO ESTÁ MEXENDO NESTE SAVE": esperar e rodar de novo. Um comando do jogo por vez.
- "DEFEITO DO MOTOR": é erro de programa; o save em disco é o de antes do comando. Dizer ao jogador; não contornar à mão.

## Os comandos de todo dia
- O corpo e o dia: `ato.py comer|dormir N|trabalhar N|treinar N ARMA|descansar N|esperar N|vestir ITEM|tirar ITEM|pecas`.
- A luta: `ato.py luta nova CENARIO ARQ`, `ato.py luta roda ARQ "Nome: ordem"`. Com luta aberta o mundo não anda.
- A loja e o ofício: `mercado.py ver|comprar BEM N|vender ITEM`, `oficio.py` (forjar, consertar, jornal), `bancada.py`, `oficina_propria.py ver`.
- O mato e a estrada: `caca.py`, `viagem.py ir DESTINO`, `masmorra.py`, `mapa.py`.
- A gente: `gente.py ver PID|quem|lembra`, `fala.py` (o pedido e o regateio), `missoes.py ver|toma|entrega|larga`, `frentes.py ver`, `rivais.py ranking`.
- A ficha: `nivel.py ver`, `atributos.py ver`, `habilidade.py`, `arvore.py`, `classe.py ver|pista`, `dons.py`, `magia_mundo.py`, `alquimia.py`, `passivas.py ver`.
- A história e o mapa: `historia_publica.py` (quando nasce alguém ou a história anda) e `mapa.py`.

## O que o Mestre não esquece
- Mundo vivo e duro, consequência real, dado de verdade. O Mestre não facilita.
- O mundo anda sozinho a cada dia que vira; o personagem só sabe o que chegou aonde ele está.
- Economia: abrir lê o RETOMAR, esta cola e a saída do `abre`. O `REGRAS.md`, o `GUIA_CAPITULOS.md` e os `projeto/` só por busca; o `eventos.jsonl` nunca inteiro. Sessão nova a cada uns 8 turnos.
- Os capítulos que mais se pedem: `guia.py criação` · `voz` · `cena` · `classes` · `variedade` · `atributos` · `peso` · `magia` · `mapa` · `lembra` (o que o Mestre lembra deste personagem: a reencarnação, os eventos grandes).
