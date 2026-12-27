ÁREA 6, CONSERTO: os 6 problemas foram conferidos. 5 estão consertados e 1 (o 5) ficou aceito por escrito.
Cópia de trabalho: __SCRATCH__/wt/a06/motor10. Não houve commit e o mundo/ não foi tocado.

**Para o integrador saber primeiro**
- Mexi em arquivo alheio: `luta.py`, função `_solta_artigo`, 5 linhas novas e 2 trocadas, com a marca `# (variedade)` (ver o problema 4).
- `provas_acertos` tem 1 falha, AC7. Ela vem de `duelo.py desafia`, escrito em `reinos_leis.py:622`. A frase já está no HEAD e não é desta área; não mexi.

**1. GRAVE, `arriscar` na rodada 0: CONSERTADO**
- A prova nova falhou com o código antigo no foco de sorte, categorias 2, 3 e 5 ("ação desconhecida").
- OUTRO CAMINHO: na rodada passada o remédio foi passar a luta só na chamada que falhava. Agora `_focos(S, f)` em `vestes_foco.py` exige a luta em todas as chamadas, e nenhuma consegue mais ler a ficha sozinha antes da rodada 1.
- A prova também mudou. Ela compara a tela e as recusas da rodada 0 com as da mesma luta já com a conta do corpo escrita, e exige motivo escrito para cada oferta que só aparece depois.

**2. GRAVE, `atravessa` não abria a cela: CONSERTADO** (`vestes.py`, `c_atravessa`)
- A prova `prisoes`, em `provas_vestes_conserto.py`, falhou com o código antigo. Hoje faz 30 travessias: cela de grau 2 e 3, a corda, cada tipo de cativeiro com e sem companheiro, grau 1 e rua, tudo com e sem a página.
- A saída agora é a da fuga, pelas funções da área 15, sem dado:
  - Na cela, o que não vai no corpo e a prata ficam na portaria, e ele vira procurado.
  - Na corda, o pedido pendente se fecha e ele vira procurado.
  - No cativeiro, quem foi preso junto continua preso e guarda mágoa, e a casa o procura.
- Irmão do mesmo defeito: no cativeiro, a versão antiga soltava os companheiros de graça e não gerava procura.
- `atravessa` sozinho só avisa o que fica para trás; `atravessa sim` faz. Sem a página, o aviso é uma frase única com "?".
- A detenção de grau 1 não tem parede, e o comando recusa.
- Texto da regra, `tabelas_vestes.py`, `tabelas_palavras.py` e a ajuda do comando estão em dia.

**3. Varredura curta demais: CONSERTADO** (`provas_vestes_porta.py`)
- A prova da área agora reparte as categorias 2, 3 e 5 e os inimigos (lobos, magos, guerreiros) entre as essências.
- A varredura inteira é `MOTOR10_MUNDO=PASTA_TEMPORÁRIA python3 provas_vestes_porta.py longa [foco|veste|coro]`, em segundo plano.
- Resultado: 720 lutas, 0 falhas. As 240 de foco chegaram todas à rodada 4. Em coro e veste, 16 das 480 acabaram antes dela.
- Para a luta durar, a versão longa aumenta o PV de todos e usa aliada fraca.
- Achado no caminho: o ajudante não repunha o arquivo da luta entre uma ordem e outra, então cada ordem era testada numa luta já andada. Corrigido, e refeito sem falhas.

**4. Nomes com artigo solto ou com " e ": CONSERTADO**
- A prova `nomes` acusou 68 defeitos com o código antigo e agora dá 0.
- Na área, `vestes.nomes_ditos` casa primeiro os nomes inteiros, do mais longo ao mais curto, sem artigo nem acento. Serve a `atar`, `juntos`, `poupar` e `coro`; os dois últimos tinham o mesmo defeito.
- Só isso não bastava. O leitor geral de ordens trocava o nome antes de a área o ver: "guarda da ponte e Rui o Coxo" chegava como "guarda da ponte e do rio Rui em Rui o Coxo". Daí a mudança em `luta.py`.
- Irmão achado pela varredura longa: com "Rui o Coxo" na luta, `chamar soltar o chão` era recusado, porque o "o" sozinho virava nome. Consertado.

**5. Vozes que se repetem: É VERDADE, e aceito por escrito; nada foi acrescentado**
- Escrever essas vozes seria obra nova. A regra `projeto/etapa_variedade/regras/06_foco_ferramenta_passos.md` agora lista os 11 focos Épicos e Únicos que falam a voz do Incomum, e o silêncio Incomum e Raro, que ainda não fala.
- Com a página sabida, a tela da peça já diz as duas coisas.
- Se o integrador quiser as vozes, são 12 linhas a criar.

**6. "O brasão de os Tavovira": CONSERTADO** (`vestes_coro.py`)
- As duas frases (a do evento e a da resposta) usam `estado.de_nome`: "dos Tavovira", "da Casa Longa". A prova ficou em `provas_vestes_coro.py`; esta não rodei contra o código antigo.

**Provas**
- Sem falhas: `provas_vestes`, `_foco`, `_coro`, `_vozes`, `_conserto`, `provas_quedas`, `provas_tramas`, `provas_luta_cli` e `provas_ganchos`.
- `provas_quedas` e `provas_vestes_vozes` rodaram antes do último ajuste no leitor de nomes (o do artigo sozinho).
- Tempo de processador das provas da área: de 20 a 56 s cada. No relógio foram de 2 a 11 minutos, com a máquina em carga de 20 a 30.
- Comandos de verdade: 1.020, em três mundos de 183 a 286 dias, agora também com o personagem preso. Sem exceção, sem campo recusado, prata constante.
- Conferi também que nenhum módulo da área usa nome sem definição.