# PLANO DA ÁREA 10 · CLASSES: OS LADOS

Cópia: `/tmp/claude-0/s/431089497192/scratchpad/wt/a10/motor10` (tudo abaixo é relativo a ela; nunca `/home/user/ferir/motor10`).
O QUÊ está em `projeto/etapa_variedade/areas/10_classes.md` ("D" + seção): cada um lê inteiro. Aqui está o COMO. Onde brigam, vale este; a diferença leva **[muda]** e o motivo.
Segredo: só em `areas/10_SO_O_MESTRE.md`; no código, só em `tabelas_segredo.RAMOS` (hoje `{}`). A parte 1 copia para lá a seção 1 daquele arquivo, e nada dele vai a comentário, a texto que se lê ou a relatório.
Linha citada que andou (a área 11 entra antes): procure o nome da função. As linhas são desta cópia, sem a 11.
Nenhuma prova foi rodada para este plano: os números de força e de economia são metas, com a ordem de ajuste dita em 0.9.

**Já está no código, não refaça:** `'ramos'` em `ganchos.MODULOS` e em `tabelas_mundo.MODULOS` (a `virada`, `mesa`, `voce`, `retomar`, `so_mestre`, `efeitos_entrada`, `recusa_fecha` são chamadas se existirem) · os pontos `conserto`, `venda.recusa`, `luta.recusa` · `obra.recusa` no conserto e no ajuste com `o['tipo']=='conserto'`, `o['iid']` (`oficio.recusa_conserto`, 1606) · `['item', IID, 'dur_max', 'soma', -n]` (`estado._um`, ~1209; a atual desce junto) · `unica_oficio.em_casa` (188) chama `ramos.em_casa(E, pid, lid)` · `materiais._como_esta` (239) lê `peca/IID.tempera` e `peca/IID.ramo` · `passivas.fechada` lê `marca.ramo` · o capítulo `lado` do caderno · a lei `sem_registro`/`sem_porta` e o veto `'ramo'` (`reinos_leis.crime`, 106; `_recusa_obra`, 1661).

# 0. O QUE VALE PARA AS DUAS PARTES

## 0.1 Quem é dono de quê
| módulo | `main`? | quem o importa | escreve |
|---|---|---|---|
| `ramos.py`, `tabelas_ramos.py` (TR), `provas_ramos.py`; 2 linhas de `classe.py`; `tabelas_segredo.RAMOS` | sim: `if __name__ == '__main__': import ramos; ramos.comando(sys.argv[1:])`, com `@G.na_tela` (molde `passivas.comando`, 1549) | o motor | **parte 1** |
| `ramos_mundo.py`, `tabelas_ramos_mundo.py` (TM2), `provas_ramos_mundo.py` | não | `ramos`, no topo (`import ramos_mundo as RM`) | **parte 2** |

- **Um dono por ponto.** `ramos_mundo` **não pendura nada** e não entra em MODULOS: a parte 1 pendura todo ponto e, dentro da sua função, chama a de RM (0.2). `ramos_mundo` importa a parte 1 só dentro de função (`def _R(): import ramos; return ramos`): no topo daria import circular.
- Enquanto a outra não chega: `getattr(RM, 'x', None)`. Antes de devolver, a parte 1 tira os `getattr`: nome errado tem de gritar.
- `LADOS`, `PARES`, `PAR_DE`, `PAR_FORJA`, `NUCLEO_PAR`, `AGUAS`, `CONDICOES`, `LACO` em TR. `FEZ`, `DEVER`, `DEVERES` (0.6), `INIMIGO`, `PASSO`, `PERDE`, `TRAI`, `DADAS` em TM2. Copie os dicts do D à letra; o que muda está aqui.
- Linha em arquivo de outra área: só as de 0.8, marcadas `# (variedade)`. Ninguém edita `luta.py`, `leitura.py`, `agora.py`.

## 0.2 As assinaturas fechadas
**Parte 1 dá** (`ramos.X`):
```python
lado(p)                  # marca.ramo['lado'] se a classe está viva; None se não há. Não diz se dorme
ativo(E, p, k=None)      # o lado que AGE agora (classe acesa, sem `dorme`, sem peça oposta em voz ou lei vestida); com k: True/False. Vale para os DOIS do traidor e para `velho` só em obra
fecha(E, p, k)           # o lado k fecha para p? (não depende de `dorme`: quem dorme continua proibido). fundo 'solto' -> False
atual(E, pid, ja=())     # CÓPIA funda de marca.ramo, já com o que `ja` (efeitos do mesmo evento) grava; {} se não há
poe_ramo(pid, m)         # ['pessoa', pid, 'marca.ramo', 'poe', m]
pm(pid, campo, v)        # ['pessoa', pid, f'marca.{campo}', 'poe', deepcopy(v)]
oc(E); poe(k, v)         # mundo.oculto e ['mundo','oculto',k,'poe',v]
ap(E, tipo, ef, texto, quem=(), onde=None)     # estado.aplica; SystemExit sobe
ap_s(...)                # o mesmo, cala e CONTA a recusa (ap_s.n, ap_s.ultimo): só na virada; a prova exige n == 0
aqui(E, a, b); alcance(E, eu, n)               # no mesmo lugar e livres; os lugares a até n estradas (regiao.saltos(E, lid, False))
livre(E, pid)            # sem luta, viagem, caça, descida, cela. (marca.duelo NÃO conta: é calendário, nunca sai)
nome_lado(E, eu, pid)    # 'da Porta' ou None, pelo que `eu` SABE (página lado/PID)
aprende(E, eu, k, t)     # a página lado/...; chave sem ponto
firmou(E, pid, d, ef, L); em_casa(E, pid, lid)
```
**Parte 2 dá** (`ramos_mundo.X`; `-> L` linhas para a tela, `-> ef` efeitos para o evento de quem chama):
```python
# o que já foi feito
conta(E, pid, c) -> int | {alvo: n}            # marca.vistos ('v:X'), marca.ramo_conta e mundo.oculto['ramos/conta/PID'], somados
fez(E, pid, k) -> (bool, 'faltam 3 noites de guarda')
soma_ef(E, pid, {contador: n | (alvo, n)}, ja=()) -> ef      # só para o jogador e para quem anda com ele
# os pontos (a parte 1 chama dentro do seu; nomes iguais ao ponto, com _)
conserto(E, pid, iid, q); obra_fechou(E, pid, iid, o) -> L; obra_largada(E, pid, o) -> L; peca_vendida(E, pid, iid, lid) -> L
luta_volta(E, S, f, pid, ja) -> ef; luta_depois(E, S) -> L; ermo_entra(E, pid, lid) -> L; coleta_rendeu(E, p, lid, bem, n, para) -> ef
bloco(E, pid, esforco, dorme) -> ef; fala_conta(E, pid, ouvinte, degrau, jeito) -> [(n, t)]; fala_depois(E, pid, ouvinte, ok, jeito) -> L
viagem_chega(E, pid) -> L; missao_fim(E, mid, pid, ja) -> ef; morte(E, pid) -> L; heranca(E, morto, h) -> ef
venda_recusa(E, pid, iid, a_quem); passiva(E, p, gancho, ctx) -> n; gente_ver(E, pid) -> L
# dever, inimigo, perda, traição, dada
comeca_ef(E, pid, ja=()) -> ef                 # o lado entrou: arma o primeiro dever (0.6) e zera faltas
quebra_ef(E, pid, k, o_que, ja=()) -> ef       # um dever `nunca` quebrado POR QUERER: conta falta
cumpre(E, pid, k, ja=()) -> (ef, L)            # o dever aberto de k foi cumprido (chamado pelo ato que o cumpre)
c_dever(E, eu, pos, op); c_cumpre(...); c_trai(...); c_dada(...); c_viu(...)      # -> texto; erro: sys.exit('... Nada mudou.')
do_mundo(E, p) -> dict(lado, par, grava=bool) | None      # PURA: o lado de quem não é o jogador
vira(E) -> L                                   # tudo o que é da parte 2 na virada, na ordem de 2.9
mesa(E) -> [texto]; dada_mesa(E) -> [texto]; mestre(E) -> L; entrada(E) -> [(tipo, ef, texto, lugar)]
```

## 0.3 Os campos
| campo | forma | dono | acaba |
|---|---|---|---|
| `marca.ramo` | D§2 mais: `par2: K ou None` (o segundo lado do traidor) · `dev: {'lado','abre','vence','xid','adiou','alvo'} ou None` (UM aberto) · `prox: {LADO: dia}` · `ult: dia` (abertura do último dever) · `seg: n` (cumpridos seguidos) · `pede: dia` (pergunta aberta sem resposta). mais `perde`, `avisos`, `troca`, `inimigo2` (2.2, 2.5, 2.6). **[muda]** sem isto o "um por vez" não se mede | as duas, sempre por `atual` + `poe_ramo` | troca, perda, morte |
| `marca.ramo_conta` | D§2 | 2 | morte |
| `marca.barril` | `{'k','n':1..3,'ate','de': LID}` (**[muda]** `de`: o laço das Águas precisa do lugar) | 1 | virada: venceu, seca, 0 |
| `marca.ramo_tem` | D§2 | 1 | 7 dias a raspa; jura cobrada |
| `marca.ramos_velhos` | `[LADO]` | 2 | nunca |
| `marca.dada` | D§10 | 2 | desceu a 0; `veste` fica |
| `peca/IID.tempera` | **`{'ess': ESS, 'n': 0, 1 ou 2, 'de': 'agua-K' ou 'fogo' ou 'calor', 'vezes': 0..2}`** **[muda]** a chave é `ess` (o D diz `e`): é a que `materiais` já lê | 1 | nunca |
| `peca/IID.ramo` | D§2, menos `tirado`: é a **string** `'defeito'` quando o que saiu foi o defeito (`materiais.dose`, 207, compara com ela); outras tiradas vão em `'sem': ['cond','encanto','sinal']` **[muda]** | 1 | nunca |
| `ramos/fogo/PID` | D§6.2, mais `nasc: dia` e `frio: 0..2` (noites sem ninguém) | 1 | apagou |
| `ramos/moldes` | D§2; a combinação vira chave por `comb(it)` = `tipo~materia~liga`, **sem ponto** | 1 | nunca |
| `ramos/desde`, `ramos/conta/PID`, `ramos/fila` `{k: dia}`, `ramos/letra/K`, `ramos/recado` `[[dia, texto, n]]` | o recado copia `ativas._recado` (1971): vale 2 dias e nunca some antes de uma MESA o mostrar | quem nomeia | curto |
| obra `o['tempera']` | `{'ess','n','de'}`, posto antes do último bloco | 1 | a obra |
| obra `o['risco']` `[chave]`, `o['parou']` bool, `o['poe']` `[chave]` (efeito escolhido) | 1 | a obra |
| luta: `f['ramo'] = {'k','fundo','usos','par2'}`; todo estado a mais em `f['ramo'][...]` e `S['ramo']` | só JSON (nunca `set`, nunca tupla como chave). Nenhuma chave solta nova em `f` | 1 | a luta |

**Três armadilhas de gravação**, as três calam ou apagam sem erro: (1) `marca.ramo.mexeu` **não aninha** (vira a chave literal `'ramo.mexeu'`): só o dict inteiro; (2) dois `poe` no mesmo campo no mesmo evento: o segundo apaga o primeiro (passe `ja` a `atual`); (3) o gravador não copia o valor em `marca`: mande `deepcopy`. Em `peca/IID`, o contrário: sempre um campo por vez, `materiais.pe(iid, 'tempera', v)`, nunca o registro inteiro (é de seis áreas).
Evento novo usa tipo que existe: o ato dele usa o do ato (`forjar`, `consertar`, `coletar`, `servico`, `habilidade`); a virada, `variedade`; a classe, **só** `classe`. Perda grave, habilidade e idade só entram nos tipos que já as aceitam: rode uma vez cada efeito na cópia e leia a recusa.

## 0.4 O dado
Na luta, `luta.D`/`luta.d20x` só dentro do `if` de quem tem o lado (sem lado, a sequência de dados é a de hoje: prova P1.1). No mundo, `estado.sorte(E,'ramos|...')` muda com o dia e o bloco; `estado.sorte_fixa` não muda. Nunca `random`. A chance dita e a rolada saem da mesma função.

## 0.5 As telas
Pergunta de tela é pura: `luta.recusa`, `obra.recusa`, `venda.recusa`, `luta.opcoes`, `gente.ver`, `do_mundo` não gravam, não rolam e não mexem em `f`/`S`. `luta.recusa` é chamada pela tela (`leitura.py:119, 491`; com `('fugir',)`) e no turno (`luta._turno`, logo depois de `_decide`); no turno a recusada vira `('espera',)`.
Recusa termina em `Nada mudou.`; comando com falta diz **o que falta e onde se arranja**. A palavra `NOME` nunca sai na tela: ponha o nome de alguém ali. Opção com `pode=True` tem de ser aceita tal qual.
MESA: a área toda até 2 linhas e 250 **bytes** (`len(t.encode())`), e nada quando nada mudou; corte como `alma.mesa` (1703).
O que a virada faz chega por `ramos/recado` (MESA) ou por caixa. Uma frase só no retorno de `virada` se perde.

## 0.6 O relógio dos deveres (a conta difícil, resolvida)
Regra única, para um ou dois lados: **entre a abertura de um dever e a do seguinte passam 14 dias ou mais**, e há no máximo um aberto. Toda abertura passa por aqui; ninguém abre dever por fora.
```python
def _dever_abre(E, pid, m, ja):                    # parte 2, uma vez por virada; m = atual(E, pid, ja)
    DEVERES = TM2.DEVERES; h = hoje(E)
    if m.get('dev') or not m.get('lado') or m.get('fundo') == 'solto' or not no_alcance(E, pid): return None
    if h - m.get('ult', -99) < 14 or not _R().livre(E, pid) or len(caixa.abertos(E)) >= 5: return None
    quer = []
    for k in [m['lado']] + ([m['par2']] if m.get('par2') else []):
        d = DEVERES[k]
        if d['t'] == 'cada' and h >= m['prox'][k] - 7: quer.append((m['prox'][k], k, None))
        if d['t'] == 'vem' and (a := d['motivo'](E, pid)): quer.append((h, k, a))       # só com motivo REAL no estado; None: não vem
    return min(quer, key=lambda x: (x[0], x[1]), default=None)        # o mais atrasado primeiro
# abriu: m['ult'] = h; m['dev'] = dict(lado=k, abre=h, vence=max(h + 7, prox), ...)
# cumpriu ou faltou: m['dev'] = None; se 'cada': m['prox'][k] = h + P(k, m);  P = 14 se remate e o prazo cheio é 28; 45 se é 91
```
- `no_alcance`: fora da cela, sem ferida grave, a até 6 dias de estrada do alvo do dever. Fora dele, a virada soma 1 a `vence` e aos `prox` (o relógio para). Viagem ou descida em curso: não abre, mas o aberto corre, salvo fora do alcance.
- `vem` é pergunta na caixa: `caixa.nova(E, de, pede, hoje+7, {'a','b','c'}, ef, 'b', 'o seu lado')`. O prazo é o **dia do calendário**. A letra só grava `ramos/letra/dever` = `{letra, dia}`; a virada e `ramos.py cumpre` leem. `a` NÃO é cumprir: marca `dev['aceitou']` e dá 7 dias para o ato. `c` uma vez (+7). `caixa.nova` devolve None quando recusa: então não grave `dev`, tente amanhã.
- `nunca`: não entra no relógio. O ato que o quebraria recusa com a pergunta pronta ("isto quebra o dever do lado: repita com `sim`"); com `sim`, faz e junta `quebra_ef`. Quebra sem escolha (preso, caído, encantado) não conta.
- Falta: 1ª, alguém com nome a diz (recado); 2ª, `m['dorme']='falta'` até cumprir; 3ª, `PERDE['falta']`. Dois cumpridos seguidos (`seg`): −1 falta. **Cada falta gera o aviso antes da seguinte poder ocorrer**; os 14 dias garantem.
- **Castigo que não paga:** faltar nunca devolve barril, prata, matéria nem prazo; `dorme` também para os ganhos do lado no mundo; o que ele fecha continua fechado.

`DEVERES` (parte 2): `{lado: dict(t, p, motivo, serve)}`. `serve(E, pid, sinal)` é chamado pelos pontos e diz se o ato o cumpre. O que vale como cumprido:
| lado | tipo·dias | cumpre quando |
|---|---|---|
| fila | cada·28 | `fila` rodada |
| aguas | cada·91 | peça Incomum+ dele muda de dono sem prata para morador do povoado da água mais usada (`nome_lamina.da`, `venda.recusa` com preço 0: use o evento, na virada) |
| fogo_so | vem | `fogo da PID`; motivo: inverno e morador vivo do lugar |
| molde_rua | vem | `molde refaz IID` ou `molde diz PID`; motivo: uma cópia que falhou |
| arraial | vem | chegar ao lugar, ou `cumpre IID[,IID]` (peças que saem); motivo: frente `guerra`/`bando`/`horda` viva a ≤2 estradas |
| ferro_partido | cada·28 | `ferro IID para PID`: arma quebrada em luta (3 blocos) vira ferramenta e vai à família; sem arma quebrada no mês, o dever pula (não falta) **[muda]** senão quem não luta perde o lado sem culpa |
| raspa | vem | `raspa` em quem chegou |
| calor_alheio | vem | chegar à casa do doente a ≤1 estrada |
| pele_inteira | cada·91 | `caca.py deixar` naquele ermo (ou `ramos.py cumpre` com o bicho à vista) |
| pano_velho | vem | `remendo devolve IID` ou `remendo diz PID` |
| cobra_jura | cada·91 | `jura PID,PID "..."` sem paga |
| porta | vem | estar no lugar quando a frente chega, ou chegar em 7 dias |
| flecha_so | vem | achar a presa marcada |
| batida | cada·28 | saída ao ermo com alguém sem `saida_junto`, e todos voltam |
| propria_pele | cada·28 | `prova ITEM`; sem nada com "?", pula |
| pele_alheia, todo_leito | vem | pagar 3 ou 2 blocos ao lado; 1 bloco e a erva |
| estaca | cada·28 | 2 blocos no ermo |
| raiz | vem | estar no ermo em 14 dias (o único com `vence` = 14) |
| fianca | vem | pagar até 60, ou o serviço, em 28 dias |
| novidade, folha_rasgada, sem_telhado, propria_conta | cada·28 | `troca ... dura`; `viu abriu_fechado`; `da metade a PID`; `compra PID` ou `viu pagou_podia`. Sem motivo no mês, pula |
| chave_casa, altar | vem·28 / 56 | a ordem dita na caixa: uma de `TM2.ORDENS` cujo alvo exista |
| selo | vem | aceitar a coisa, `sela IID` |
| os `nunca` | – | D§4 |

## 0.7 Presença
Todo comando confere, nesta ordem: lado e `ativo`; `livre`; pessoa viva, `aqui`; coisa com o dono certo e no lugar; prazo; blocos. Toda virada confere os mesmos para o **outro** (morto, longe, preso, criança quando D pede adulto: `alma._i(p) >= 20`). Um caso por estado na matriz P1.9/P2.8.

## 0.8 As linhas a pedir ao integrador (uma cada, `# (variedade)`)
Ponha-as na cópia, na sua parte, e liste no relatório.
1. `materiais.py:700` (`pede.get('rio')`): `and not _ramo_rio(E, pid)` com `ramos.barril_vale(E, pid)`: o barril serve de água corrente. (parte 1)
2. `turno.py`: nenhuma. **A resposta de `turno.pergunta` não guarda marca alheia** (`responde` só copia `cria`, `caixa`, `evolui`): por isso o comando vai escrito no texto da opção (1.2).
3. `tabelas_palavras.py`: o bloco `'ramos'` (os comandos) e nada mais. As ordens de luta não passam por lá. (parte 1)
4. `encomendas.py:_candidatos` e `tabelas_encomendas.MODELOS`/`PEDE`: um modelo só, `'lado'` (peso 1, `pede='{obra}'`), com `mais=dict(fato=LADOS[k]['obra'])`; quem pede é gente cujo `do_mundo` dá lado. **[muda]** um modelo e não 37. (parte 2)
5. `reinos_vida._paga_dever` (223): aceitar `o_que='nome'` quando `RM.paga_cidadao(E, pid)` diz que há um dever de 0.6 cumprido nos últimos 14 dias e ainda não usado. (parte 2)
6. `oficina_viva._dia_casa` (1883): `dorme = em_casa(...) or ... or ramos.vigia(E, eu)`: a mesma vigia para a Brasa que Não Morre. (parte 1)
7. `lacos_var`: nenhuma; RM lê `lacos_var.rival_de(E)`.
8. `passivas.fechada` (143-168): a chave `ramo:K` de `TP.FECHA` passa a perguntar `K in (m.get('lado'), m.get('par2')) and m.get('fundo') != 'solto'`, com `m = marca.ramo` (a função não recebe E). Hoje casa também com o lado `velho`, o `solto` e o de quem traiu. (parte 1)

## 0.9 Os números que a prova decide, e a ordem de ajuste
Mexa só nestes botões, nesta ordem, e só se a medida passar; anote a medida na tabela.
- **Segunda voz:** `TR.NAO_CABE` (1.4).
- **Praça** (meta 4/6): rodadas do duelo 2 → 1 → só vale contra quem tem até o nível dele. **Ferro Partido** (4/6): durabilidade 4/8 → 3/6 → dano ÷2 → ÷3 → o dobro do remate uma vez por luta.
- Os outros com 6: **Bainha** 20% → 15%; **Batida** 4 casas → 2; **Selo** 2 rodadas → 1; **Folha** já é 1 por dia: 1 em 4 → 1 em 3.
- **Temperador:** 1.6.

# 1. PARTE 1 · `ramos.py`

## 1.1 `classe.py`, as duas linhas
- `_degrau_ef` (522), logo abaixo da linha do `veio`: `if campo == 'classe' and G.vale(E): __import__('ramos').firmou(E, pid, d, ef, L)      # (variedade)` (fora do `if d == 1`). `classe.py` **não** importa `ganchos` e tem um `vale(E)` próprio, que é outro marco: escreva `__import__('ganchos').vale(E)` no lugar de `G.vale(E)`.
- `linha_classe` (1154), antes do `" · para ..."`: `+ (__import__('ramos').no_nome(E, pid) if campo == 'classe' else '')`, que devolve `' · das Águas'`, `' · das Águas, fundo'` ou `''`.
`_degrau_ef` só monta efeitos: `firmou` **acrescenta a `ef`** e a `L`, não chama `aplica`. Quem chama é `classe.reconhece` (244), que corre em muitos comandos: nada de caixa nem de fila ali.

## 1.2 `firmou`, a pergunta, a escolha
```python
def firmou(E, pid, d, ef, L):
    p = E['gente'][pid]; m = atual(E, pid, ef)
    if not p.get('jogador') or not (par := par_de(E, pid)): return
    if d == 2:
        if m.get('lado') and m.get('fundo') is None: abre(E, pid, 'plena', L)
        return                                                    # quem caiu da Plena e volta com remate: o remate acorda sozinho (ativo lê o degrau)
    if m.get('lado') and m['classe'] == p['classe']['chave']: return          # caiu e firmou de novo
    if m.get('lado') and m['par'] == par: ef.append(poe_ramo(pid, dict(m, classe=p['classe']['chave']))); return
    abre(E, pid, 'troca' if m.get('lado') else 'lado', L)
```
- `abre` chama `turno.pergunta(E, texto, opcoes)` direto (muda `E['turno']`, e quem chamou grava), marca `E['turno']['perguntas'][-1]['ramo'] = {...}` e **cada opção traz o comando**: `a=DAS ÁGUAS: <abre> · fecha: <fecha> · deve: <o> (cumpre-se com ramos.py escolhe aguas)`. Opção de quem não cumpriu o FEZ não entra; há sempre a última, `ainda não: fico sem lado por ora` (a pergunta pede duas). Não abra duas vezes: olhe as abertas com a marca `ramo`.
- Não use `recusa_fecha`: lado não respondido não pode travar o turno. 28 dias (`m['pede']`, gravado em `ef`) e a virada tira a pergunta do caderno; ela continua em `ver` e `escolhe`. Nunca se escolhe por ele.
- `par_de(E, pid)`: a ordem do D§3. Ficha: `classe.ficha_de(E, chave)['maes']`. `PAR_FORJA` casa por `chave[:2]` e `maes`. Cruzada: o par do caminho com mais FEZ cumprido, empate pela ordem de `tabelas_classes._forte`. O frio troca o par só com `conta('obra_apagada') >= 3` ou `obra_gelo >= 1`; antes, **nem "?"**.
- `c_escolhe LADO`: confere a classe Firmada, o par, `RM.fez`, e `passivas.fechada` ao contrário (se a passiva já existe, diz e pede `sim`; com `sim`, larga pela porta da 9, `passivas.COMANDOS['larga']`). Um evento `classe`: `poe_ramo` + `RM.comeca_ef`. Não se grava o inimigo aqui.
- Linhas do catálogo: `velho` = só obra até Rara (`cat <= 2`), sem dever nem inimigo. Fora da linha (`classe._mesma_linha` falso): a virada vê `m['classe'] != classe.chave` e manda a `ramos_velhos` sem castigo.
- **Aviso à 9:** `passivas.fechada` procura o texto do lado dentro de `str(marca.ramo)`; casa também com `velho` e `solto`. Não mexa em `TP.FECHA`: a linha 8 de 0.8 resolve.
- `plena remate|solto`: `solto` zera dever, inimigo, `dev`, `prox`, `faltas`, e `vagas` passa a dar 1. Não há volta: pede `sim`.

## 1.3 `ativo`, e o sono
`classe.apagada`, `m['dorme']` (falta, desuso, corpo, lei) ou a essência oposta a `LADOS[k]['ess']` em nível ≥ 2 numa peça em uso. Conta: `essencias.da_peca(materiais.vista(E, it))` sobre `estado.pecas(E, pid)`; nunca o item cru. Na luta isso já vem pronto: `ficha.gente` **não** grava `F['ramo']` se não está ativo. `calada` no meio da luta não acorda nem adormece o lado.
Remate exige `fundo == 'remate'` **e** `classe.degrau == 2`.

## 1.4 A segunda voz
```python
def _voz(E, it, ess, n, de, vezes=0):                      # o que se grava; n já é o teto pedido (1; 2 só no remate das Águas em Épica+)
    mat = materiais.MAT.get(it.get('materia_de')) or {}
    if it.get('cat', 0) < 1: return None                     # Comum não tem voz: recuse antes de gastar o barril
    uso = essencias.uso_da_peca(it); q = (uso, it['cat'], mat.get('essencia'), ess)
    while n and (q + (n,)) in TR.NAO_CABE: n -= 1
    return dict(ess=ess, n=n, de=de, vezes=vezes)
```
- `n=0` é legítimo: `da_peca` não a põe, o sinal da água aparece, e o defeito cai à metade se é a **mesma** essência da matéria (`materiais.dose`). A tela diz antes: "nesta peça ela só fica no sinal".
- **Por que há `NAO_CABE`:** o D diz "o que passaria não entra", e nada no motor corta soma. Na **arma** quase não passa: `essencias.poe_na_ficha` deixa falar uma voz só, a maior, e o empate é da matéria. O risco está na **veste** e no **foco** (as vozes agem juntas), na arma de matéria sem nome (a segunda é a única que fala) e no núcleo + matéria + segunda. Meça (P1.3) e escreva a tabela com a medida.
- Opostas: `no_corpo` já faz a briga. Diga antes só se ele sabe as duas páginas; senão, "?".
- Peça temperada: `segunda` da área 1 é ignorada quando há `tempera` (já no código). A área 1 não pode acordá-la depois, e a **crua** da 8 é recusada aqui (`ativas_mundo._acha_crua`).
- Cópia (rival `lacos_var._copia`, falsário da 16, `molde solta`) nasce sem `peca/IID.tempera`: o registro é por id, e a cópia tem id novo. Prove.
- Sorteio (`obra.pesos`, ordem 64): metade do puxão. Com o mapa `marcas_var.essencia_do_efeito`, `w = essencias.puxa(ess, {k: ...})[k]`, e `pesos[k] *= 1 + (w - 1) / 2` (2,0; 1,25; 0,65; 1,0), corte em 5,0 como em `elementos._pesos` (920). Riscado: 0. Se todos os que cabem ficarem 0, o `_escolhe` da 2 devolve o sorteio cheio: por isso `risca` limita à metade dos que cabem **e deixa ao menos 1**.

## 1.5 A forja, ponto a ponto
| ponto (ordem) | o que faz |
|---|---|
| `obra.recusa` (55) | uma função por lado, a primeira que recusa. Cada recusa diz a saída. `conserto` chega com `o['tipo']=='conserto'`: `fila` **não** recusa, `peca_so` recusa com obra aberta, `molde_quebrado` recusa `ramo.so_uma`. Obra que já estava aberta antes do lado (ou aberta por outro caminho) **anda até o fim** |
| `obra.ate` (70) | `aguas`, `o['tipo']=='forjar'`, `cat>=1`, sem `o['tempera']`: `min(n, o['pede'] - o['blocos'] - 1)`. A `forja_alta.ate_marco` corre antes e o menor ganha. Zero não é erro: `obra.mostra` diz "falta a água: ..." com a mais perto e `larga` como saída |
| `obra.abre` (55) | nada se cobra aqui; grava `o['ramo_d']=hoje` |
| `obra.bloco` (55) | `peca_so`: `['obra', oid, 'ramo_d', 'poe', hoje]`. O dia perdido se vê na virada: obra aberta, `hoje - ramo_d > 1` (remate: 3) → `parou=True`, risco some. Viagem conta como dia parado, e a tela diz ao sair (`viagem.recusa` não; `mesa` sim) |
| `obra.valor` (60) | só `if o.get('parou'): oficio.na_parte(c, 'processo', 'a peça parou', -4)`; o corte `PROCESSO_TETO` é da 4 |
| `obra.nasce` (60) | nada na peça: guarda em `o` o que `obra.fechou` grava. Não invente campo no item |
| `obra.fechou` (60) | com iid: `pe(iid,'tempera',_voz(...))`, `pe(iid,'ramo',...)`, memória do fogo, `ramos/moldes`, gasto do barril; depois `RM.obra_fechou`. Com iid None (perdeu): o barril gasta **1** do mesmo jeito (dito em `agua OBRA`) |
| `obra.largada` (55) | `o['volta']`: a têmpera volta ao barril; senão, perdida, e já foi dito. `peca_so`: quebra o `nunca` |

- **Efeito escolhido** (`fogo come`, `remendo`, laço `molde`): vai em `o['poe']` e entra depois da peça nascer pela porta de sempre (`['item', iid, 'efeito', 'tira', X]` e `['junta', {...}]` no mesmo evento, dentro do máximo da categoria: a função que responde se cabe é a de `oficio.efeito`, 2061; chame-a, não a copie). Se ela recusa, a peça fica com o sorteado e **nada se perde em silêncio**: a recusa é conferida ao comando, antes de comer ou desfazer.
- `retempera IID`: 6 blocos (`ato.passa`), 1 têmpera, `dur_max −ceil(max/4)`, `vezes+1` (até 2). Recuse se `dur[1] <= 4`. Peça de outro: dono presente e de acordo (pedido de D§11). Lavar: `retempera IID lava` grava `tempera=None` e guarda `ramo.lavada=vezes`, para o limite de duas continuar valendo.
- `raspa IID QUE`: blocos `4 × (cat+1)`, teste da gravação (`oficio.conta(E, pid, cat, 'encanto', lid)` e `oficio.chances`, a mesma conta que a tela da gravação mostra). Falhou: a peça perde a tentativa por 28 dias, e mais nada (dito antes). Com algo em `ramo_tem.raspa`, recusa.
- `calor IID para IID`: sem dado; a que deu recebe `pe(iid,'muda',True)` (o mesmo campo da 9 que `_como_esta` já lê como gasta) e `dur_max −metade`; a que recebe ganha `tempera` `de='calor'`. Não pega peça na mão de outro.
- `neve TIPO`: matéria `{}`, `o['ramo_neve']`. Abre pelo `oficio.forjar` com gancho `obra.materia` devolvendo `{}` só nesta obra; a peça nasce sem `materia_de`, com `tempera=dict(ess='gelo', n=nivel...)`. Derrete: virada do 1º dia da primavera, ou 3 golpes de fogo (`S['ramo']['neve'][iid]`, levado ao mundo em `luta.volta`). Peça usada na mão de alguém na hora: some **com recado**. Preço: `peca.preco` ×0,25. Exame e sinete: `classe`/`nome_lamina` não a veem se `ramo.derrete`: confira os dois caminhos ou tire a promessa.
- `peca.vendida`, `venda.recusa`: a da parte 1 primeiro (neve sem dizer o dia, condição sem ler), depois `RM.venda_recusa`.

## 1.6 A água, o fogo, e o empate dos dois (a medida c)
- **Os lugares existem** (conferido no save): `ribeira_da_nevoa` (cidade), `castro_do_sal` (vila), e os ermos `souto_das_aguas`, `penhascos_das_aguas`, `brejo_do_ferro`, `grutas_do_vento`, `charneca_dos_sinos`. A pia: `E['lugares'][lid].get('santuario')`. Num mundo de semente outra os ids podem faltar: `onde_ha(K)` devolve [] e a água sai da tela inteira. Chuva e trovoada: `ceu.terra(E, lid)`; estação: `estado.estacao(E)`; frente `seca`/`peste` viva ali tira a água (com notícia).
- `agua colhe`: 1 bloco, no lugar, hora e estação de D§6.1; em ermo, a pessoa tem de estar na saída ao ermo (`marca.caca`), por isso **este** comando não usa `livre` e sim "sem luta e sem encontro aberto". Barril que já há: a tela diz o que se joga fora e pede `sim`. Um por pessoa.
- **[muda]** Pia: um barril a cada 28 dias por santuário, e só com a opinião do sacerdote ≥ 0. O D a deixa livre, e ela fica no povoado onde o Temperador mora: a custo de 1 bloco por quinzena o lado das Águas não pagaria nada.
- Fogo: `ramos/fogo/PID` nasce na **escolha** do lado, com `nasc=hoje` e memória vazia (o que se forjou antes não entra). Virada, uma vez por dia: dormiu alguém? `vigia(E, pid)` = ele em casa, ou `quem` vivo e no lugar. Ninguém: `frio=1` e **recado no mesmo dia** ("o fogo passou a noite só"); segunda seguida: apaga, a memória se perde, `nasc` recomeça quando ele o reacender (1 bloco, sem outro castigo). Carvão: 1 por dia da carga ou do estoque da casa; falta vale como noite sem ninguém. Com a Brasa da 16 (`oficina_viva.tem_lado(E,'brasa_velha')`), só os 5 por semana dela.
- Ao sair de viagem com o fogo aceso, a saída recusa uma vez (`viagem.recusa`, 55) com os candidatos por nome: `ramos.py fogo fica PID` ou `ramos.py fogo sozinho`. Depois de dito, deixa partir. É isto que cumpre "fogo não apaga sem a pergunta".
- `fogo_so` longe de casa: só com `forja_alta.panela(E, pid)` viva; uma obra por brasa (`o['ramo_brasa']`). Sem isso, recusa e ensina `leva_brasa`.
- `come IID`: peça `cat>=2` dele, `it['dono']==pid`, feita por ele ou comprada (não roubada, não emprestada, não empenhada: `venda.recusa` tem de dar None). Some por `['item', iid, 'some']`; antes, mostra os efeitos e pede `sim`. O efeito guardado fica em `ramos/fogo.come`, vale na próxima obra da casa em 91 dias.
- Laço `aguas` (`em_casa`): True se `ativo(aguas)`, a classe é `temperador`, e há barril vivo ou `o['tempera']` da obra aberta, com `lid` = `barril.de`, ou, se `de` é ermo, um dos `vizinhos` dele que tenha `pop`. Chuva e `santuario` do próprio povoado: o próprio povoado já é a casa; chuva, nenhum.
- **A conta do empate.** Os dois perdem tempo e nenhum ganha categoria; a diferença só nasce de quantas obras fecham. Por ano, sem lado: `B` blocos de bancada. Águas: cada barril custa `1 + 2×(blocos de estrada)` e serve 3 obras, mas com obra de 5 a 8 dias e barril de 5 a 14 dias servem **2**. Fogo: 365 de carvão e as noites. O simulador (P1.5) joga a mesma política nos dois: aceitar tudo que a mão faz, viajar quando há motivo, mesma semente, mesmo dado de obra. **Ajuste nesta ordem até <15% e ambos ≤1,15 do sem lado:** (1) o prazo da Pia 28 → 21 ou 35; (2) têmperas por barril 3 → 4; (3) carvão do fogo 1 por dia → 1 a cada 2. Nunca por categoria, preço ou número de efeitos.

## 1.7 Ficha e luta
`ficha.gente` (55): `if (k := _na_luta(E, p)): F['ramo'] = dict(k=k, fundo=..., usos={}, par2=...)`, para o jogador, quem tem `marca.ramo` e quem `RM.do_mundo` lê (nível 30+, ferreiro 20+). Bicho e morto nunca; chefe que pensa só com os três do D. `ficha.peca`: `w['cond'], w['so_uma'], w['pele_de'], w['remendo']`: esse ponto **não recebe E** (`'it, w'`), logo leia de `F` em `ficha.gente` e grave em `F['ramo_pecas'] = {iid: {...}}` **[muda]** (o D a põe em `w`).
**Chave e registro:** sem `F['ramo']` em ninguém, todo gancho de luta sai na primeira linha: `if not S.get('ramo_ha'): return`; `luta.abre` o põe. Duelo (`S['duelo']`): só as recusas valem.

| lado | como se faz | armadilha |
|---|---|---|
| porta | `luta.pisou` (52): quem entrou em casa colada ao fincado (`f['ramo']['fincado']`, lado oposto, `not luta._no_ar(S, f)`) → True (para). Solta ao andar: `luta.pisou` com `S['anda']==f['nome']`. `luta.fixo` acerto +2 para `w['distancia']` ou feitiço no fincado | a 11 devolve True em `_pisou` por conta dela; `algum` já junta. Não pare bicho de 3 casas que já estava colado |
| praca | `desafiar X` grava `S['ramo']['duelo']=dict(a,b,ate=S['r']+2)`, só com `S['r']==1` e ninguém golpeado. Coragem: `luta._moral` não serve (anda o abalo): role `sum(luta.d20x()) + sum(luta.d20x()) + f['vontade_b'] + f.get('coragem', 0) + luta._fixo(S, f, 'coragem')` contra 22 (é a conta do `_moral`, sem a escada). `luta.recusa` nega golpe de terceiros enquanto dura (dos **dois** lados); tocado por fora, `luta.golpeou` o encerra | o robô aliado parado 2 rodadas: `luta.decide` lhe dá `('folego',)` ou `('espera',)`, senão a recusada vira fala repetida |
| arraial | `luta.acao`: `estados_var.racha(S, e, parte, 0)` e `S['itens'][k]['dur'][0] += 4` até o máximo; `usos` 3. Remate: `dur[0]=3` numa quebrada, e no `luta.volta` devolva a 0 | `luta._gasta` ao quebrar **troca o dict `w`** (mult, cat, efeitos): guarde `copy.deepcopy(w)` em `luta.golpeou`/`luta.abre` de cada peça dos aliados do arraial para poder repor |
| ferro_partido | ordem `na arma de X` → `ac=('ramo','ferro',X)`: chama `luta.golpe(S,f,e,w)` com `S['ramo']['ferro']=e['nome']`; `luta.dano` ÷2; `luta.golpeou` (dano>0 ou aparado: `luta.errou` não) chama `luta._gasta(S, e, arma, 4 ou 8)`. Quebrou e é gente: `luta._moral(S, e, ...)`. Motivo: `indole.motivo(S) in ('forcado','fome')` → `indole.tira(S, e, 'saiu', txt, quite=True)` | `nao_quebra` já é respeitado por `_gasta`. Sem `S['ind']`, só o medo. Punho e bicho: a ordem é recusada |
| condicao | `luta.abre` e `luta.rodada`: dentro/fora; fora, a chave da peça entra em `f.setdefault('av',{}).setdefault('calada',[])` e chama-se `armas_var.refaz(S, f)` (molde `armas_ess.py:1028-1036`; a 5 e a 6 leem essa lista em `armas_var.py:214` e `vestes.py:73`, arma ou veste). Isso cala a essência; para virar ferro comum, guarde e esvazie também `w['efeitos']` (arma) ou `F['fontes'][i]['efeitos']`. Dentro, desfaça só a **sua** entrada, lembrada em `f['ramo']['cal']` | outra área (ou a ordem `calar`) já calou a mesma peça: não a devolva |
| de_um, adro | `luta.dano` (90) devolve 0 (de_um) ou a parte; guarda em `S['ramo']['passa']=[de, para, n]`; `luta.golpeou` tira o PV do outro e chama `luta._cai` se ≤0. O golpe passado **não** passa de novo | quem corta por último vê o dano já cortado pelas outras: ordem 92 (a 9 usa 90). Em `_golpe`, o `luta.golpeou` vem **depois** do `_cai` do alvo, mas é avisado também com dano 0 (704): o corte a 0 evita a queda, e o aviso passa a ferida. Apague `S['ramo']['passa']` ao usá-lo. Dano 0 gasta 1 da arma de quem bateu: aceito |
| bainha | `luta.golpeou`: o 1º ferido vira `usos['dele']`. `luta.pilha` +0,20 nele. `luta.quebra` e `luta.recusa` (recuar, fugir) dele: fica. `luta.recusa` ao dono: `chapa`, `amarrar`, trégua da 11 (`ac[0]=='fala'`) | se todos se rendem antes, não há falta |
| cobra_jura, selo, folha | as peças do quebrador como na condição (`av.calada` + `refaz`), 2 rodadas; `luta.vai_lancar` (55) recusa o selado; `luta.lancou` guarda `S['ramo']['visto']=k`; folha: `magia.faz` com o dobro da Mana | confira a Mana **antes**: no `luta.ordem` para o que é seu, no `luta.feitico_ordem` para o lançar comum do selado: recusa na hora, e não no turno |
| flecha_so | turno de olhar: `ac=('ramo','olha',parte)`, `f['ramo']['olha']=[f['turnos_n'],parte]`; no seguinte, o ponto `luta.dado` põe `S['gv']['parte']=parte` (`S['gv']` nasce em cada golpe, 611, logo antes desse ponto: posto antes, perde-se); depois `vazio=2` conta em `luta.turno`. `luta.recusa` nega o segundo golpe do turno: marque em `luta.golpeou`/`luta.errou` | golpe livre e riposta não são "segundo golpe": só `ac` |
| batida | fora da luta o comando grava `ramos/batida`, lido em `luta.cenario` (sempre corre), que muda `x` antes de `luta.abre`; só com `S['r']==0` | casas fora da sala: corte em `S['lugar']` |
| todo_leito | `luta.alvo` (52): tira de `limpos` quem tem `k` e não golpeou, **se sobra outro**. `luta.cai`/estado: o golpe dele grava `e['ramo_salvo']`; em `luta.caiu`, `e['morte'][0]=3`, e `morto`→`caido` só se foi ele. Trégua: reuse a da 11 (`cena_fala`), não faça outra | `luta.caiu` avisa de novo quando o caído morre depois |
| propria_conta, conta_alheia | a próxima habilidade sai sem custo: devolva em `luta.lancou`/após `habilidade.faz` o fôlego e a Mana gastos (diferença antes/depois), nunca mexa no custo. O teto de cura: `luta.cura` e, fora, `marca.ramo['usos']['conta']` | soma até 20%; `luta.volta` leva ao mundo |
| pele_inteira | `luta.alvo` para `f['bicho']`: espécie igual não escolhe; outra, prefere | se só há ele, ataca |

- **Ordens** (`luta.ordem`, 36): devolvem texto ou `''`, põem `S['ordens'][f['nome']] = dict(acao='var', ac=('ramo', ...), diz=<a ordem como se digita>)`, recusam por `sys.exit`, e devolvem **None** para tudo o que não é seu, sem rolar nada. `fazer` e `chamar` não chegam ou são de outros: as do D servem como estão. Quem digita `desafiar` sem ter o lado: recusa com frase, sem gastar o turno.
- `luta.opcoes` (54): até 1 linha por personagem, `k='ramo/K'`. `luta.linha`: "fincado", "olhando". `luta.ato`: a frase do robô. `luta.esconde`: tira `o['ramo']` de quem o `eu` não conhece.
- `luta.decide` (48), o robô: só com `f['ramo']`, e None em todo o resto. A lista é a do D§12; condição de uso simples, 1 por lado.
- **Fecho na luta** (`luta.recusa`, 54): `porta` nega `('fugir',)` com um dos seus de pé; `praca` nega `('golpe', e, ...)` se `e['estado']!='pe'`, preso (`estados_var.esta`) ou surpreso. O texto vem de `LADOS[k]['fecha']`, curto.

## 1.8 O mundo dos lados (o resto da tabela D§13)
`coleta.rendeu` (estaca: conta 4 somadas em `ramos/estaca/PID`; tira da carga de quem colheu, no mesmo evento) · `ermo.acaso`/`ermo.encontro` (raiz) · `viagem.recusa`/`viagem.bloco` (estaca e raiz que fecham, só para uma pessoa ou um bando) · `bloco` (repouso) · `fala.conta` (fianca troca a opinião: soma a **diferença**, não refaz a conta) · `vagas(p, passiva)`: `1 if passiva and (marca.ramo.fundo == 'solto') else 0`. Esse ponto recebe só `p` e roda no mundo sem marco: leia só a marca.
`da8`: `ativas.ganha(E, pid, k, 'mestre', texto)` na escolha, **só** se `ativas._sem_vaga` é falso e ele ainda não a tem; senão diz que espera e `ver` oferece. Confira que `ganha` aceita a origem `mestre` e que não abre evento dentro do evento da escolha: chame depois dele.

## 1.9 Comandos
`ver [PID] · escolhe LADO [sim] · plena remate|solto [sim] · agua colhe|OBRA|retempera IID [lava] · fogo ver|OBRA ESS|come IID EFEITO|fica PID|sozinho|da PID · risca OBRA EFEITO · fila [A,B,C] · molde solta|quebra|refaz IID · molde diz PID · arraial · ferro IID para PID · condicao IID K [PID] · raspa IID QUE|poe IID · neve TIPO · calor IID para IID · remendo OBRA IID[,IID] · remendo devolve|diz · guarda PID · jura PID,PID "..." · batida LADO` e os de D§11; da parte 2: `dever cumpre trai dada viu mestre`.
- **Não crie `plena`, `dada`, `viu` duas vezes:** a tabela `COMANDOS` da parte 1 recebe `RM.COMANDOS`. `viu` e `mestre` só para o Mestre: a saída começa por "SÓ O MESTRE".
- `molde solta IID` **[muda]**: `da8`, `o['alvo']` e cópias só contam peça que o ferreiro **já faria** naquele mês (troca o tipo; não nasce peça a mais).
- **Alcance:** para cada um dos 37, um caminho de verdade: 20 das 46 do núcleo têm forja; os outros lados o jogador só os tem mudando de classe, e a gente do mundo os tem por `do_mundo`. A prova percorre os 37 com classe posta por evento `classe`, e **não** com a marca posta à mão.
- **O que não couber sai inteiro**, com a frase da tabela. Candidatos, se faltar tempo na entrega (a): o laço `brasa_na_cinza`, o remate do `calor_alheio` que tira de casa, o remate da `raspa` que tira de gente.

## 1.10 Entrada
`efeitos_entrada(E)` → `('entrada', ef, '(segredo do Mestre) ...', None)`: `ramos/desde`, `ramos/moldes` (as peças com `feito_por` dele, `est=None`), `ramos/conta/PID` só `obra_mesmo_fogo` ≤4, mais `RM.entrada(E)` (os lados dos nomes de `tabelas_segredo.RAMOS['GENTE']`, em `marca.ramo` **deles**; nome que não existe ou morreu: pula, sem erro). Nada na ficha do jogador, na prata ou no relógio.
A fila dos sinais (+9, +16, +23, +37, +44, +52) é da parte 2, 2.9. As `FRENTES`/`FALTAM` de `etapa_variedade.py` são do integrador.

## 1.11 Ordem de fazer
1 tabelas e P1.0 → 2 `atual`/`ativo`/`fecha`/`par_de`/`firmou`/`escolhe`/`ver` → 3 água, fogo, segunda voz, pontos da obra → 4 P1.3 e P1.5 cedo (decidem números) → 5 os outros pares de forja e grava → 6 luta: `aco`, `lamina`, `escudo` e P1.4 → **fim da entrega (a)** → 7 os outros pares → 8 cópia do save, matriz, porta de luta.

## 1.12 Provas (`provas_ramos.py`, ≤60 s de processador; grade longa atrás de um argumento `forca`)
| # | prova | o que tem de FALHAR sem o código |
|---|---|---|
| P1.0 | listas D§17.1 (37, 20, 46 uma vez, 9 águas de 9 essências) | tire um FEZ, repita uma classe em `NUCLEO_PAR` |
| P1.1 | **dado intacto**: mesma semente, 200 lutas `var=True` sem nenhum lado, log igual com o módulo ligado e com os ganchos dele retirados; idem 1000 obras de um Temperador sem lado | um `d20x` fora do `if` |
| P1.2 | sem o marco: `classe` firma sem pergunta, tudo cala | tire o `G.vale` |
| P1.3 | **(a) a segunda voz**: arma, veste, foco × Incomum, Rara, Épica × matéria de nome, sem nome × 9 segundas × com e sem núcleo (Épica) × sem e com `n=2` (Épica). O conjunto menos a mesma peça sem essência ≤ 3, 5, 9 (com núcleo: o maior dos dois tetos do contrato §3) + erro. Molde `provas_armas_forca.F`/`cena_ess`, mas a peça recebe `tempera` pelo comando, e a luta a lê por `estado.lutador` | zere `NAO_CABE`: tem de haver par acima. Se não houver nenhum, a tabela fica vazia, e a prova diz os três maiores |
| P1.4 | **(b) ganho de cada lado de luta**, com e sem a resposta em campo, começando por `praca` e `ferro_partido` no remate: ≤5 Firmada, ≤7 remate, `pts`±1; com a resposta, <1; traidor com dois atos ≤8. `luta.duelos(a, b, n, var=True)` com `nova(..., var=True)`; n=1000 dá erro ±1,6: use 4000 no que ficar a menos de 2 do limite. `porta`, `todo_leito`, `arraial`, `adro`, `de_um` em 3×3 | tire o botão da resposta |
| P1.5 | **(c) os dois do Temperador, 20 sementes, 365 dias**: valor das obras (preço de `peca.preco`), diferença <15%, cada um ≤1,15 do sem lado; **e a lista de aberturas de dever, nunca a menos de 14 dias** | ponha o carvão a 0; tire o `ult` |
| P1.6 | bancada: 20 mil obras por lado, categoria e número de efeitos mudam 0 (menos o dia perdido); peça com escolha ≤1,25 em preço | |
| P1.7 | promessa: todo `abre`/`fecha`/`remate` medido antes e depois; a durabilidade, os blocos e o carvão ditos são os tirados | |
| P1.8 | **cadeia inteira**: `agua colhe` → `agua OBRA` → `oficio continua` → peça no Livro → vestir → `estado.grava`/`carrega` → `ato.luta_nova` (r=0) → `agora.linhas(S)` → a voz está em `f['ess']`. Uma cadeia por lado com efeito de luta | ponha `e` no lugar de `ess` |
| P1.9 | matriz comando × (casa, longe, estrada, ermo, masmorra, preso, luta, morto) × prazo; nenhuma exceção, toda recusa com "Nada mudou" | |
| P1.10 | **cópia do save** (molde `provas_passivas_save.py`: `MOTOR10_MUNDO` temporário), personagem como é, sem prata e sem metal, 60 dias de virada + 300 comandos sorteados; `estado.valida(E)` igual ao de antes, `ap_s.n == 0`; cada frase da virada achada na MESA ou na caixa | |
| P1.11 | porta: toda opção com `pode=True` aceita tal qual; nenhuma saída com `NOME`, com lado que ele não sabe, nem com chave de `tabelas_segredo.RAMOS` | |
Testes antigos a rodar: `provas_ganchos`, `provas_veio`, `provas_classes`, `provas_materiais`, `provas_forja_alta`, `provas_passivas`, `provas_luta_cli`; os que passam de 2 minutos, em segundo plano.

# 2. PARTE 2 · `ramos_mundo.py`

## 2.1 Contar (`FEZ`)
`marca.ramo_conta` sempre inteiro (`soma_ef` com `ja`). Contador com alvo é `{alvo: n}` e `fez` compara o **maior**, não a soma (`obra_mesmo_fogo`, `colheu_ali`, `golpe_por`, `manha_para`, `bencao_ali`, `dia_ao_lado`, `tipo_igual`). "Seguidas" zera os outros alvos.
Onde nenhum ponto vê, a virada lê **só os eventos do dia** por `classe._cauda(E, desde)` (86), com o último id em `marca.ramo_conta['_ev']`; nunca `eventos.jsonl` inteiro. O `_` na frente tira-o da conta. Eventos da própria área não contam.
No dia em que um FEZ se cumpre, o comentário do `se_ve` sai uma vez (`ramos/recado`, e a vez miúda da fila). Com a lição de quem perdeu o lado, `ramo_conta[c]` recebe o que falta.
Cuidado: `v:vendas`, `v:tratamentos`, `v:gravacoes`, `v:guarda`, `v:defende` existem em `TC.VISTO_DIZ`; nenhum outro `v:`.

## 2.2 O inimigo
`INIMIGO[k]` vira função `(E, pid) -> [PID]`, pura, na ordem da linha; o primeiro grupo com alguém **vivo a até 3 estradas**, e `sorte_fixa('ramos|inimigo|PID|K')` no empate. Se `lacos_var.rival_de(E)` está no grupo, é ele. Ninguém: `inimigo=None`, e nada dele corre. `ferida` é bicho: `{'bicho': especie, 'ermo', 'parte'}`, sem `pid`: todo leitor trata os dois.
Passo: a cada 28 a 56 dias (`estado.sorte`, gravado em `d` como o dia do próximo), e só com motivo. Passo 2 usa `resposta` fora da luta, **uma vez**, e deixa recado. Passo 3 abre caixa com as três saídas; conta como ato de laço da semana: `lacos_var._semana(E)` e `_semana_ef(E)` (205-209). Morreu: `heranca` passa ao filho uma vez, no passo 0. "Trocar" por um ano: `m['troca']={'ate','o'}`; quebra → perde.

## 2.3 Ler o lado dos outros
`do_mundo(E, p)`: se tem `marca.ramo`, é ele; senão papel → par → lado, pela alma (`alma.de(E, pid)`, None se não há) e `sorte_fixa('ramos|lado|PID')`. Nível 30+, ferreiro 20+; criança e jogador, None. **Não vale na loja nem no conserto pago.** Página `lado/PID`: o nome com opinião 1+ ou ato visto; o `fecha` por pergunta, mesmo par ou erro.

## 2.4 Dois no grupo (D§7.4)
Conta os dias juntos em `ramos/par/A~B`; a discussão é caixa de duas letras com efeito de opinião por `gente.lembra`. Três calados: um vai embora pela porta de sempre do companheiro (grep `gente._trai`/`lacos_var` sobre quem sai), nunca apagando a pessoa.

## 2.5 Perder
Tudo em evento `classe`, no verbo de `estado._pessoa_classe` (1683).
- **falta**: `['pessoa',pid,'classe','apaga',dict(motivo='faltou ao lado', ate=hoje+35)]` e `m['perde']=dict(por='falta', volta=hoje+28, k=..., faz=2)`. **Armadilha:** `classe.virada` (1123) tira a classe de vez e **fecha a porta** quando `apagada.ate < hoje`. A virada desta área acende no 28º dia, 7 antes; se não correu (viagem longa pula dias?), confira `hoje >= volta` e não igualdade. E `classe.linha_classe` diz "a penitência até": correto, mas `classe.penitencia` e `voto penitencia` também acendem esta: em `m['perde']`, a virada vê a classe acesa por outro caminho e trata como volta **sem** o lado (castigo que não paga).
- **volta**: cumprir em dobro → no mesmo evento `acende` (desce um) e `degrau` (+1): a ordem importa. Se o degrau era 0, só `acende`. Não veio: `acende` sozinho, lado em `ramos_velhos`, `marca.ramo` = {}.
- **desuso**: `mexeu` compara `treino` do caminho; só corre se outro treino mudou. Avisos aos 91 e 154, com recado; `dorme` aos 182; degrau −1 aos 364 (`apaga`+`acende` no mesmo evento, único jeito de descer).
- **corpo**: `marca.sequela` (`quedas`) na parte do ofício sem `arrimo`: `dorme='corpo'`; com arrimo, acorda sozinho.
- **lei**: `reinos_leis.crime(E, pid, 'sem_registro' ou 'sem_porta', viu=[...])`. Ela já faz a primeira meia e o veto: **não escreva outra conta de grau**. Antes de entrar, o aviso da estrada é `viagem.bloco`.
- Perda sempre com dois avisos gravados em `m['avisos']`; sem eles, não perde.

## 2.6 Trair
Oferta só do inimigo nos passos 2 ou 3, de casa ou reino; uma viva; 182 dias entre duas. Caixa com nome, preço (20 a 80, da bolsa de quem compra, conferida na hora) e **vítima com nome** viva. A letra `a` só grava `ramos/letra/trai`; quem faz é `ramos.py trai sim`. Efeito: `par2` = o outro lado, `fundo=None`, `traiu={...}`, `prox` do segundo = `max(hoje + 14, prox do primeiro + 14)` (relógio de 0.6 cuida do resto), segundo inimigo em `inimigo2`; farpa por `lacos_var.farpa_ef(E, vitima, 'largou', 4)`; prata no mesmo evento das duas pontas; notícia `noticias.nova`.
No mundo: `ramos/trai` = `{quem, par, vitima, passo, d, vistos}`, 3 sinais de 14 a 21 dias, e só corre com `alma/trai` vazio e vice-versa (dois relógios juntos se atropelam). A 14 já tem o molde (`lacos_var.trai`, 1495). `mostrar-lhe a vítima`: empatia contra 26, chance dita pela mesma função.
A ferramenta: 1 em 3 pela encomenda `'lado'`.

## 2.7 As dadas
Uma viva por vez; fatos lidos dos contadores (fatos de antes da entrada valem metade, para baixo, e nunca passam da boca). Sobe **um** por fato novo, desce um a cada 91 dias sem nenhum. `rua` precisa de alguém do lugar vivo; sem ninguém, não age. `veste`: 1 bloco, em público (2+ vivos no lugar). `nega`: o ato de `nega`, conferido no estado, não a palavra. Números de luta (`ultimo`: `luta.cai`, `toque` e `na_frente`: coragem em `luta.fixo`) entram pela parte 1, que lê `RM.dada(E, pid) -> (K, passo, fez)` ao montar `F['ramo_dada']`.
Jura do Nome Calado (`dons`): nenhuma passa da boca.

## 2.8 O que não pode estragar
Nenhum texto destes contadores, `mestre()` ou segredo na tela do jogador. Prata nunca nasce: toda paga tem as duas pontas no **mesmo** evento. Ninguém nasce para isto.

## 2.9 `vira(E)`, nesta ordem, e o custo
1 letras da caixa (`ramos/letra/*`, e apaga) → 2 contadores do dia → 3 relógio dos deveres → 4 inimigo → 5 perder → 6 dadas → 7 traição → 8 `_mundo` (só quando `(hoje - desde) % 28 == 0`; raio de 3 estradas; um passo no máximo) → 9 a fila dos sinais.
A parte 1 chama a sua virada (fogo, barril, degelo, obra parada) **antes** e `RM.vira` por último. Cada bloco num `try/except SystemExit` que conta (`ap_s`): a virada do dia não pode morrer.
Fila: o texto e a ordem em `tabelas_segredo.RAMOS['FILA']`; `fila.vez(E,'ramos')`; não pode: `fila.espera_ef(E,'ramos')` **todo dia** enquanto quer; pode: `marca_ef` no mesmo evento. Um por vez, depois do dia dito; o que não tem ator vivo ou cena possível **pula e não trava** a ordem.

## 2.10 Ordem de fazer
1 tabelas e P2.0 → 2 `conta`/`fez`/`soma_ef` (a parte 1 precisa primeiro) → 3 o relógio 0.6 e P2.2 → 4 inimigo e perder → 5 dadas → **fim da entrega (a)** → 6 traição, `_mundo`, encomendas → 7 cópia do save.

## 2.11 Provas (`provas_ramos_mundo.py`, ≤60 s)
| # | prova | o que tem de FALHAR sem o código |
|---|---|---|
| P2.0 | `FEZ` dos 37; `INIMIGO` cobre todos os usados e nenhum a mais; `TRAI` com os 20 pares; `DEVERES` com os 37 | |
| P2.1 | cada contador nasce do **comando ou ponto real**, num mundo de pasta, e não da marca posta à mão | desligue o ponto |
| P2.2 | 20 sementes × 365 dias × (um lado, remate, traidor com dois): aberturas ≥14 dias entre si, nunca duas abertas, ≤13 por ano com um lado; preso ou a mais de 6 dias não falta; `vem` sem motivo: zero | tire o `ult` e o traidor quebra |
| P2.3 | nenhuma perda sem dois avisos que chegaram à MESA ou à caixa; a classe perdida por `falta` **nunca** é fechada por `classe.virada`, mesmo pulando 10 dias | ponha `ate=hoje+28` |
| P2.4 | castigo não paga: faltar, largar, perder, recusar e trair em grade, contra cumprir: nenhum rende mais em prata, peças ou atos | |
| P2.5 | inimigo sempre vivo e no raio; morre, herda uma vez ou some; oferta com vítima viva | |
| P2.6 | ano do mundo, 20 sementes: 3 a 8 lados firmados, 1 a 2 traições com 2 sinais antes, 0 a 2 perdas; dadas: 0 na rua no primeiro dia, 40% a 70% em um ano | |
| P2.7 | prata total antes = depois em cada comando | |
| P2.8 | matriz de presença do outro (morto, longe, preso, criança) para dever, inimigo, traição, dada | |
| P2.9 | cópia do save, 91 dias (passa do maior prazo curto), sem prata e sem metal: nenhuma exceção, `ap_s.n == 0`, `valida` igual, toda frase chega à tela; custo da virada <30 ms por dia fora do dia de 28 | |

# 3. O QUE CADA PARTE ESPERA DA OUTRA
- A 1 espera da 2, **primeiro**: `conta`, `fez`, `soma_ef`, `comeca_ef`, `do_mundo` (com corpo vazio já serve), `COMANDOS`. A 2 espera da 1, primeiro: `atual`, `poe_ramo`, `ativo`, `fecha`, `ap`, `ap_s`, `livre`, `aqui`, e as tabelas TR. As duas gravam esse miolo na primeira meia hora.
- A 1 chama `RM.cumpre(E, pid, k)` no fim de cada comando que cumpre dever. A 2 chama `_R().aprende` para abrir página.
- P1.5 usa o relógio da 2; P2.2 usa os lados da 1. Quem chegar antes deixa a prova pronta e diz "espera a outra".
- Mudou assinatura de 0.2: escreva no topo do seu módulo e diga no relatório.

# 4. ARMADILHAS QUE JÁ DERRUBARAM OUTRAS ÁREAS
1. Dado a mais em luta ou obra de quem não tem a coisa (P1.1). 2. A tela que grava ou rola. 3. Comando que só falha no mundo gravado: tupla vira lista, chave inteira vira texto no JSON (`{1: ...}` volta `{'1': ...}`): use chave de texto. 4. Campo recusado: a recusa é `sys.exit`, e na virada mata o dia. 5. Assinatura de outra área lida de memória: abra o `def`. 6. Estado que pede nome: `estados_var.poe(S, e, estado, rodadas, de)` quer o **nome** de quem pôs, não o lutador. 7. Medida velha: meça de novo depois que a 11 entrar; `luta.py` e a índole mudam o duelo. 8. `marca.duelo` e `oficina_propria` sempre existem no jogo real: não são "ocupado". 9. `sys.exit` dentro de ponto que não recusa. 10. Com luta aberta, só eventos `luta` e `mestre` entram: nada desta área grava no mundo no meio da luta; guarde em `S['ramo']` e leve em `luta.volta`.


## DECISÃO DO INTEGRADOR (vale por cima de tudo acima)
Aprovadas as 7 saídas das dúvidas e as linhas de 0.8 em arquivos de outras áreas. Cada linha leva # (variedade). Cada mudança marcada [muda] entra no texto da regra como mudança, para ser dita ao jogador no fim.
