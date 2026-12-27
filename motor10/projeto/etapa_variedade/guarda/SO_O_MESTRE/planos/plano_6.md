# PLANO DA ÁREA 6 · EQUIPAMENTOS

Cópia: `/tmp/claude-0/s/862519917718/scratchpad/wt/a06/motor10` (tudo abaixo é relativo a ela; nunca `/home/user/ferir/motor10`).
O QUE fazer está em `projeto/etapa_variedade/areas/06_equipamentos.md` ("D" + seção). Aqui está o COMO. Onde os dois brigam, vale este (as diferenças levam **[muda]**, com o motivo).
Segredos: só em `projeto/etapa_variedade/areas/06_SO_O_MESTRE.md` ("SM" + seção); em código, só no bloco `VESTES` de `tabelas_segredo.py:47` (hoje `{}`). Se a linha citada andou, procure o nome da função.

# 0. O QUE VALE PARA AS TRÊS PARTES

## 0.1 Quem é dono de quê
| módulo | `main`? | em MODULOS? | quem o importa |
|---|---|---|---|
| `vestes.py` (parte 1) | sim: `if __name__ == '__main__': import vestes; vestes.comando(sys.argv[1:])`, com `@G.na_tela` | já está (`ganchos.py:41`, `tabelas_mundo.py:176`) | o motor |
| `vestes_foco.py` (parte 2) | não | **não** | `vestes`, no topo |
| `vestes_coro.py` (parte 3) | não | **não** | `vestes`, no topo |

- As partes 2 e 3 **não** importam `vestes` no topo (círculo): `import vestes as V` dentro da função. `luta`, `ato`, `oficio`, `magia`, `estado` também só dentro de função. Os `@G.em` delas registram porque a parte 1 as importa no topo.
- O motor acha pelo NOME no módulo principal: `virada bloco casa vestiu pode_vestir voce mesa so_mestre retomar recusa_fecha registra`. Não batize ajudante assim nem faça `from x import mesa`. **Nenhuma função `bloco`** (há o ponto `bloco`: correria duas vezes). Nas partes 2 e 3: `linhas_mesa`, `linhas_mestre`, `dia_ef`.
- Faltam nesta cópia (import protegido, mudo até chegar): `forja_alta armas_var armas_ess elementos tabelas_elementos ativas passivas ramos cena indole oficina_viva`. Use `V.mod('nome')` = `estado.da_etapa('nome')`, que devolve módulo ou None. `tabelas_elementos` não é módulo da lista: `try/except ModuleNotFoundError` conferindo `e.name`.

## 0.2 Assinaturas fechadas (mudar uma é avisar as outras)
```python
# --- vestes (parte 1) ---
refaz(S, f)                                  # escreve f['ess']; idempotente; materiais_defeito.py:193 já a chama assim
nivel(S, f, uso, ess, alvo=None, resposta=True) -> 0..3     # A ÚNICA leitura da força. Não escreve nada
meia(S, f, uso, ess) -> 1 | .5               # peso_da_voz da matéria casada: multiplica os NÚMEROS da regra
peca(S, f, uso, ess) -> chave de S['itens'] | 'gole' | None         # a que fala: maior nível; no empate, a mais inteira
gasta(S, f, uso, ess, n, g=True)             # marca o uso (se a regra tem prazo) e cobra o [g]
gastou(S, f, uso, ess, n) -> bool
G_(S, f, alvo) -> int                        # D2.5: dano do último golpe que feriu, ou 8% do PV máx do alvo
firmeza_x(S, f, k, alvo) -> bool             # True se PEGA: 2d20 + 2 + 4×cat contra magia.firmeza. Rola: só em ação
fere(S, de, e, q, porque)                    # dano que não é golpe (0.6): teto de chefe, diz o número, S['dano_r'], cai
no_outro(S, e, q, porque)                    # anota em S['vs_cai'] o que o corte jogou em outro corpo
voz_diz(S, f, uso, ess, n)                   # a frase inteira na 1ª vez que age (abre a página na volta); depois, a curta
custa_na_luta(S, f, ess, o_que=None, quanto=1, dito=False)
custa_no_dia(E, pid, ess, o_que, quanto=1)
custas(pecas, coro=()) -> {ess: 0.5|1|2}     # quem cobra o `custa`, e quanto (0.7)
corpo(E, pid) -> dict como f['ess']          # fora da luta
na_pele(E, pid, ess, partes=None) -> 0..3    # nível vestido (partes: 'tronco','cabeça','pernas'); só para passos e dia
passa(E, pids, k) -> Passou                  # delega à parte 2
sabe(E, pid, ess, uso, n) -> bool ; ensina_ef(E, pid, ess, uso, n) -> [ef]
usado(E, iid, chave, dias) -> bool ; usa_ef(E, iid, chave, ja=()) -> [ef]
# --- vestes_foco (parte 2) ---
hora(S, f) -> (ess, 'boa'|'má'|'', frase) | None ; mana(S, f) -> {feitiço: desconto}    # não escrevem
ess_do_feitico(k) -> (ess, ...)
abre(S); turno(S, f); fecha(S)               # chamadas por vestes nos pontos de mesmo nome
VERBOS ; faz(S, f, verbo, alvos) -> bool ; opcoes(S, f) -> [dict]
na_bancada(E, pid, of, lid=None) -> {ess: (nível, iid)}
passa(E, pids, k) -> Passou ; conta_passo(E, pids, k, forte=1) -> [(pid, modo, custo, frase)]
perigo(E, lid) -> (k, forte) | None
c_lavra c_guarda c_marca c_atravessa c_caminho c_come c_entrega(E, a) -> str ; dia_ef(E, pid) ; volta_ef(E, S, f, pid, ja)
# --- vestes_coro (parte 3) ---
coro(S, f, ess=None) -> (ess, n) | None      # já com o empate, o `baixar` e a resposta da coluna
coro_fora(E, pid) -> (ess, n) | None
abre(S); turno(S, f); fecha(S); VERBOS; faz(S, f, verbo, alvos); opcoes(S, f)
coberta(E, pid) -> set(iid)                  # o que a capa cobre
tracos(E, pid, lid) -> [(n, texto)] ; conjunto(E, pid) -> chave | None
c_coro c_escuta c_corta c_cobre c_vira c_brasao c_cerca(E, a) ; dia_ef(E, pid) ; semana_ef(E) ; volta_ef(E, S, f, pid, ja)
linhas_mesa(E, pid) -> [pedaço curto] ; aviso(E, pid, iid) -> str | None ; linhas_mestre(E)
```
`VERBOS = {'fincar': dict(uso='veste', ess='terra', n=3, alvos=0, acao=1)}`; `uso='coro'` na parte 3; `alvos` 0, 1 ou 2; `acao=0` = sem gastar ação. Quem espera vizinho que ainda não chegou faz um arquivo de mentira só na sua cópia de trabalho, e **não o entrega**.

## 0.3 Os campos, o dono e o prazo
| campo | dono | prazo / forma |
|---|---|---|
| `f['ess']` | só `essencias.poe_na_ficha`, por `vestes.refaz` | refeito |
| `f['vs_uso'] = {'veste/água/3': 1}` | 1 | a luta. **[muda]** o NÍVEL entra na chave: tempo, sorte e passagem têm uso contado em dois níveis |
| `f['vs_iid'] = [[iid, chave]]` | 1 | o que a volta grava em `peca/IID.usou` |
| `f['vs_corpo'] = {'voz':…, 'gole': [[e, n]]}` | 1 em `ficha.gente`; a 4 põe o gole | a luta |
| `f['vs_baixo'] = [ess]` · `f['vs_x']`, `f['vs_x0']` (casa do turno passado e do começo deste) · `f['vs_g']` (último dano que feriu) · `f['vs_pagou'] = {ess: r}` · `f['vs_salvou']` · `f['vs_viu'] = [[uso, ess, n]]` | 1 | a luta |
| `f['vs_dia']` · `f['vs_capa'] = {id, k, esconde:[iid]}` · `f['conjunto']` · `f['corte'] = {k: iid}` | 1 escreve em `ficha.gente` com o que a 3 calcula | a luta |
| `f['vs_hora'] = {feitiço: d}`, `f['vs_pv']`, `f['vs_solta']` (suspenso, guardado, engolido), `f['vs_sombra']` | 2 | a luta |
| `f['vs_coro']` (contas do coro), `S['vs_lugar'] = [[chave, casa, raio, até, de quem]]`, `S['vs_casa'] = {'12': [chave, até, de quem]}` | 3 (a 2 também acrescenta em `vs_lugar`) | rodada `até`; quem fecha a rodada poda |
| `S['vs_cai'] = [[nome, dano, frase]]` | 1 | esvaziado em `luta.golpeou` |
| `marca.por_cima`, `.coro`, `.linha_de_casa {com, dia, usou}`, `.cercas`, `.deve_coro {e: n}` | 3 | – / 28 dias / o ato |
| `marca.vs_salvo` = dia · `marca.viu_vs` = [ess/uso] (até 12; no inimigo que escapou) | 1 | hoje / a vida |
| `marca.vs_portas` (as 2 marcas), `marca.vs_tempestade`, `marca.vs_feitico` (mente 3), `marca.vs_engoliu` | 2 | 30 dias / 30 / até trocar / o dia |
| `peca/IID.usou = {chave: dia}` | 1 (`usa_ef`); `.fechada` (sal 3), `.escondido`, `.lavou`, `.guardou`, `.segredo`, `.serve`, `.passos` (vidas do feltro) | 2 (feltro: 3) | vive com a peça |
| `peca/IID.brasao` (peça antiga) | 3 | vive com a peça |
| `mundo.oculto['vestes/moda']`, `['vestes/sabem']`, `['vestes/fila']`, `['vestes/passo/LID'] = {k, forte}`, `['vestes/fechado/LID']` | 1, 1, 1, 2, 2 | estação / – / – / – / 7 dias |

Medido nesta cópia:
- `['mundo','oculto','peca/i1.usou.veste','poe',3]` é ACEITO e grava a chave torta `'usou.veste'`. `usou` se lê, copia e põe **inteiro**, no campo `peca/IID.usou`; nunca o dict da peça (`reinos_leis.py:1459` regrava `peca/IID`).
- `peca/IID.gasto=True` **não é lido por ninguém** (`materiais._como_esta`, `materiais.py:247`). **[muda]** a peça que morre como essência leva `peca/IID.dorme = 'para sempre: …'` (o mesmo canal do âmbar): `materiais.vista` já a devolve como metal, para todas as áreas.
- Item: `corte`, `brasao`, `segunda` só entram no NASCIMENTO (`obra.nasce`, `['item','nasce']`); depois o motor recusa. `['lugar', LID, 'regra', …]` é aceito, mas a tela de outras áreas o lê (`nucleos_mundo.py:37, 377`): **[muda]** o que a entrada escreve vai em `vestes/passo/LID`; `lugar.regra` só se LÊ, se tiver `k` nosso.
- Em `ficha.gente`, `F` é o próprio dict que vai a `pessoas.ficha`: `F['salvo_dia'] = True` ali cala o Imortal, os dons e chega a `f` (visto). Escreva junto `F['vs_dia'] = True`.

## 0.4 Leis do motor que derrubaram outras áreas
1. **Dado a mais em fluxo antigo.** Na luta, `luta.D`/`luta.rola` só depois do `if` que confirma que a regra está em campo. No mundo, `estado.sorte(E,'vestes|COISA|ID')` (muda com dia e bloco) ou `sorte_fixa`. Sem essência em campo, nenhum dado e nenhuma linha.
2. **A tela não muda a luta.** `luta.fixo recusa opcoes linha lugar barra passo firmeza decide(cópia) ato esconde obra.valor obra.recusa obra.mostra obra.materia fala.conta` são perguntas, feitas várias vezes e antes de `luta.abre`. Nada de `setdefault` em `S`, `f`, `E`; leia com `.get`. Quem precisa preparar usa `G.de_lado(S, f)`.
3. **A luta é JSON.** Nada de tupla como chave, `set`, int como chave. Depois de reabrir, `(e, n)` volta `[e, n]`: compare com `x[0]`, `dict(...)`, nunca com `==` de tupla. A ação `ac` guardada em `S['ordens']` é lista.
4. **Quem entra no meio** (`luta._entra`, 211) não passa por `luta.abre`: `'ess' not in f`. `nivel` calcula numa cópia rasa (1.2), e `luta.turno` escreve.
5. `f['fontes'][i]['item']`, `f['partes'][p]['item']`, `w['item']`, `f['foco']`, `f['amuleto']` são CHAVES de `S['itens']` na luta, e o item inteiro em `ficha.peca`.
6. **`f['vs_mana']` tem dois donos** (o osso de fogueira, `materiais_mundo._fogueira`, por `f['fogd']`): 2.3.
7. **Um defeito, uma cobrança.** A matéria de nome que não é de chefe já cobra o dela (`materiais_defeito`). O `custa` daqui é da parte de chefe, do núcleo e do coro (0.7).
8. **Assinatura de outra área:** `reacoes.poe(S,e,estado,turnos,de,casas)`, `toca(S,a,e,ess,dano=,w=)`, `tira(S,e,estado,porque)`, `racha(S,e,parte,rodadas=)`, `pode_saltar(S,f,casa=None)` (None = pode), `calada(S,f,ess,uso,alvo=None)`. `poe` só em quem está de pé. Só estados da lista fechada do contrato.
9. **Referência velha:** depois de `estado.aplica`, `E['gente'][p]` é outro objeto. Dois efeitos no mesmo campo no mesmo evento: o segundo lê `ja` (copie `do_ja` do plano da 16, ou leia `reversed(ja)`).
10. **`sys.exit`** só em comando e em `luta.ordem`, antes de gastar. Nunca em `virada`, `bloco`, `viagem.*`, `luta.*` fora da ordem.
11. **Gente:** nunca nome escrito no código (Urko, Graça e Tomé se acham por papel e lugar; se não estão, o passo da fila pula). Quem é citado se confere vivo e fora de `estado.fora`.
12. **Texto:** a matéria pelo nome que a pessoa sabe (`estado.nome_bem(bem, p)`; peça: `materiais.nome_na_tela(b,p)`); evento que o jogador não viu começa com `(segredo do Mestre)`; toda perda com o número; toda chance dita antes, pela mesma função que rola. Recusa e erro não revelam o que a página fechada esconde.
13. **Medida velha:** `luta.duelos` ARREDONDA para inteiro. Meça em pares (mesma semente, com e sem a peça) e some as metades você mesmo, como `provas_nucleos.py:99`; carimbe o número com o hash das tabelas e refaça se o hash mudou.
14. Tipo de evento: ato dele `servico` (ou o verbo que já existe: `vestir`, `forjar`); mundo `variedade`; nascimento e entrada `gera`; luta aberta só aceita `luta` e `mestre`.

## 0.5 Um ponto, um dono (duas partes nunca penduram a mesma resposta)
| ponto (ordem) | dono | os outros entram por |
|---|---|---|
| `ficha.gente` (70: depois de `materiais_defeito` 30) · `ficha.peca` (50) | 1 | `coro.coberta`, `coro.conjunto`; `corte` −1 categoria |
| `luta.abre` (30), `luta.turno` (55), `luta.fecha_rodada` (55) | 1 | `foco.abre/turno/fecha`, `coro.abre/turno/fecha`, nesta ordem |
| `luta.rodada` (30: antes de o motor rolar a iniciativa) | 1 | – |
| `luta.dano` (45), `luta.cai` (70), `luta.golpeou` (45) | 1 | a 3 também pendura `luta.golpeou` (62: raio, peso, veneno, elo, manga) e `luta.dano` (46: só a Manga de Morder) |
| `luta.fixo` (50) · `luta.protecao` · `luta.pilha` · `luta.feitico` · `luta.firmeza` · `luta.cura` · `luta.passo` · `luta.agarra` | 1 a veste; 2 o foco (`feitico`, `firmeza`, `pilha`); 3 o coro (`protecao`, `feitico`, `passo`, `fixo`) | funções separadas, uma por parte e por ponto |
| `luta.vai_lancar` (veste 40, foco 42, coro 44), `luta.lancou`, `luta.feiticou` | cada uma as suas | – |
| `luta.barra`, `luta.pisou`, `luta.bateu`, `luta.dado`, `luta.errou` | 1 (terra 3, espinho 3 da veste); 2 (sal 3, espinho 3 do foco: `barra`); 3 o resto | – |
| `luta.ordem` (**35**), `luta.acao`, `luta.opcoes`, `luta.linha`, `luta.ato`, `luta.decide` (45), `luta.alvo`, `luta.acaba`, `luta.volta`, `luta.esconde` | 1 | `VERBOS`, `faz`, `opcoes`, `volta_ef` |
| `obra.valor obra.recusa obra.materia obra.abre obra.ate obra.bloco obra.pesos` | 2 | – |
| `obra.nasce`, `obra.mostra`, `obra.fechou` | 2 a ferramenta; 3 `corte`, `brasao` e "seria a terceira de…" | funções separadas |
| `viagem.recusa` | 2 (passo) e 3 (peso, gelo) | – |
| `viagem.bloco`, `ermo.entra`, `ermo.acaso`, `coleta.chance` | 2 (Luva de Fole: 2) | – |
| `viagem.chega`, `fala.conta` (**60**), `fala.depois`, `fala.recusa`, `gente.ver`, `noticia.diz`, `morte`, `passiva` | 3 | os `custa` de fala da veste (luz, sombra, silêncio, podridão 3) a 3 lê em `V.VESTE_FALA` |
| `bloco` | 1 (veste e `custa`), 2 (`dia_ef`), 3 (`dia_ef`) | um só `@G.em('bloco')`, na 1 |
| `peca.mostra`, `missao.trama`, `missao.fim`, `virada`, `mesa`, `vestiu`, `pode_vestir` | 1 | `coro.aviso`, `coro.linhas_mesa` |

**Por que `luta.ordem` 35:** `efeitos_var._ordem` (50, `efeitos_var.py:760`) dá `sys.exit` a todo `chamar X` que não conhece, e `nucleos_luta` (90) recusa por último. Antes de nós só pode haver quem devolve None. `chamar X` nosso só se X é de `VERBOS` **e** a pessoa tem a peça que o diz; senão `return None`, e a recusa do motor não entrega nada.

## 0.6 O dano que não é golpe (uma função, na parte 1)
```python
def fere(S, de, e, q, porque):
    L = _L(); q = int(q)
    if q <= 0 or e['estado'] != 'pe': return 0
    if L._chefe(e):                                   # D2.5: até 8% do PV por rodada, somado
        c = e.get('vs_ch') or [0, 0]; c = c if c[0] == S['r'] else [S['r'], 0]
        q = min(q, max(0, int(.08 * e['pvmax']) - c[1])); e['vs_ch'] = [S['r'], c[1] + q]
        if q <= 0: return 0
    e['pv'] -= q; S['dano_r'] += q / e['pvmax']; e['agressor'] = de['nome'] if de else e.get('agressor')
    L.diz(S, f"    {porque}: {q} em {e['nome']} ({max(e['pv'], 0)}/{e['pvmax']})")
    if e['pv'] <= 0: L._cai(S, e, 0)
    return q
```
Filete: `L._filete(S, e, q, rodadas, 'fogo')` (a fonte de fogo tem de ser a palavra `'fogo'`, senão a água não o apaga e o motor não o chama de queimar).

## 0.7 Quem cobra o `custa`
```python
def custas(pecas, coro=()):      # pecas: [item visto por materiais.vista]; coro: (ess, n) de quem o tem, ou ()
    import materiais as A, tabelas_materiais as TM, essencias as ES
    out = {}; meu = coro[0] if coro else None; L = [it for it in pecas if meu and any(x[0] == meu for x in ES.da_peca(it))]
    for it in pecas:
        m = TM.MATERIAL.get(it.get('materia_de')) if not it.get('gasto') else None
        if m and m.get('de') == 'chefe' and not it.get('dada'): out[m['essencia']] = max(out.get(m['essencia'], 0), A.dose(it))
        x = ES._nucleo(it) if not it.get('gasto') else None
        if x: out[x] = max(out.get(x, 0), 1)
    if meu:
        if L and all(it.get('dada') for it in L): out.pop(meu, None)
        elif L and all((it.get('trato') or {}).get('d', 1) <= .5 for it in L if not it.get('dada')): out[meu] = 1
        else: out[meu] = 2
    return {e: q for e, q in out.items() if q}
```
2 = o texto "cobra em dobro" do coro, NO LUGAR do simples (D3.5), e só a parte 3 o executa; a 1 pula a essência que tem 2. A alma do casamento já cobra o defeito da matéria dela (`materiais.alma`): não se cobra aqui de novo **[muda]**, contra D2.9. Cobrança:
```python
def custa_na_luta(S, f, ess, o_que=None, quanto=1, dito=False):
    import materiais_defeito as X
    k = quem_leva(S, f, ess)                                   # a chave da peça que cobra (custas, peça a peça)
    n = (S['itens'].get(k) or {}).get('materia_de')
    if n in X.MAT: return X.sofreu(S, f, n, o_que, quanto, k, dito)      # diz o defeito uma vez, o número toda vez, e guarda a conta
    if ess not in f.setdefault('vs_sofreu', []): f['vs_sofreu'].append(ess); _L().diz(S, f"    a peça de {f['nome']} cobra: {TV.VESTE[ess]['custa']}")
    if o_que: X.tirou(S, f, k, o_que, quanto, dito)
```
`o_que` ∈ `pv moedas mana sono cansaco cura dur` ou `'=frase'`. **Fôlego não está em `DIZ_QUE`**: use `'=tirou N de fôlego dele'` e diga a linha você mesmo. `materiais_defeito._volta` ignora `f['mat_conta']` de quem não leva matéria de nome: em `luta.volta`, `if not X._itens(S, f): for iid, o, q in f.get('mat_conta') or []: X.cobrou(E, dict(item, dono=pid), f'dur.{iid}' if o == 'dur' else o, q, dito=True)`. No dia: `X.cobrou(E, dict(E['itens']['itens'][iid], dono=pid), o_que, q)`, que já se cala para quem não é o jogador.

## 0.8 A Resposta (D2.8) e as três armadilhas de `calada`
`estados_var.py:319`. Com `alvo=None` só sobra a linha do dono e da casa. **Regra do próprio corpo** chama `nivel(..., alvo=None)`: fogo 2 e 3, gelo 1 e 3, vento 1 e 2, água 1, sal 1 e 2, vida, tempo 1 e 2, sorte 2 e 3, sangue, fome 1 e 2, mente 1 e 3, vazio, silêncio 1 e 2. Quem responde a quem bate passa `alvo=a`. Três casos fora da regra:
- **raio 2** (veste): `_CALA['raio']` olha a ARMADURA de quem bate, e a regra é da ARMA de metal: `alvo=None`, mais `estados_var._veste(a,'terra')` → calado, mais a arma de metal conferida aqui.
- **tempo 3**: `_CALA['tempo']` cala depois da 6ª rodada, e `amanhece` se pergunta com a luta acabada: `resposta=False` **[muda]**.
- **foco**: `alvo` = quem o feitiço mira; `hora` nunca passa por `calada` (a hora má já é a resposta).

## 0.9 Antes de entregar, cada parte
1. `python3 -B provas_X.py` ≤ 60 s. Em segundo plano, só as velhas tocadas: `provas_ganchos provas_feras provas_estados_var provas_reacoes provas_nucleos provas_chefes provas_materiais provas_materiais_mundo provas_luta_cli provas_magia provas_oficio provas_terras provas_ano`.
2. **Varredura de jogador:** mundo em pasta temporária (`MOTOR10_MUNDO`), `G,_ = gera.mundo(s)` (devolve TUPLA), `etapa_variedade.entra(E, frentes=('materiais', …, 'vestes'))`, e centenas de comandos reais sorteados com gravação, relógio passando do maior prazo (91 e 365 dias), nenhuma exceção, nenhum campo recusado, `estado.valida(E) == []`. Peça de essência na mão do jogador, do companheiro e do inimigo.
3. Todo verbo entre crases que a tela mostra existe: extraia por regex das telas e chame.
4. Todo nome chamado existe: `python3 -m py_compile` não basta; percorra cada função ao menos uma vez na prova.

# 1. PARTE 1 · `vestes.py`, `tabelas_vestes.py`, `provas_vestes.py`

## 1.1 `tabelas_vestes.py`
`VESTE` (as 24 `_v` de D3.1, literais) · `NUM` (os números das regras, um só lugar para a medida descer: `NUM['vento',3]=.5`…) · `VEZ`: quais níveis têm prazo · `G_`: quais gastam · `VESTE_FALA` · `VERBOS`.
```python
VEZ = {'veste': {('gelo',3):'L', ('raio',3):'L', ('água',3):'L', ('silêncio',3):'L', ('vida',3):'L', ('podridão',3):'L', ('tempo',2):'L', ('tempo',3):'V', ('sorte',1):'L', ('sorte',2):7, ('sorte',3):'L',
                 ('passagem',2):'L', ('passagem',3):28, ('vazio',2):'L', ('elo',3):'L', ('sangue',3):'L', ('fome',1):'L'}}      # 'L' luta · 'V' vida da peça · número: dias
VEZES = {('fogo',3): 3}          # três por luta, e depois a metade: NÃO desce de nível, a própria regra muda
GASTA = {(e,n), ...}             # as frases com [g] de D3.1: fogo3 gelo3 raio3 terra3 água3 sal2 som3 silêncio3 vida3 podridão3 tempo2 sorte2 sorte3 passagem2 vazio2 elo3 sangue3
VERBOS = {'relampejo':…raio3, acao 0; 'fincar':…terra3, acao 1; 'correr':…água3, 0; 'voltar':…tempo2, 0; 'sumir':…passagem2, 0 (guarda o lado); 'ligar':…elo2, alvos 1, acao 1 (0 antes da 1ª rodada); 'ler':…mente2, alvos 1, acao 0}
```
`fome 2` ("o primeiro de cada um") conta em `vs_uso['veste/fome/2/veneno']` etc.: contagem da regra, não desce o nível. As tabelas do foco e do coro entram com `VEZ['foco']`, `VEZ['coro']` nos arquivos delas; `vestes` junta ao importar.

## 1.2 O centro: escreva e prove antes do resto
```python
def refaz(S, f):
    if not S.get('var') or f.get('bicho'): return
    import essencias as ES, materiais as A, tabelas as T
    ws = [(w['item'], w) for w in (f.get('arma'), f.get('arma2')) if w and w.get('item') in S['itens']]
    if 'ess' not in f and any(w.get('ess') for _, w in ws): f['ess'] = {}; return      # prova velha que pôs w['ess'] à mão: respeita
    ks = [k for k, _ in ws] + [x.get('item') for x in f.get('fontes') or []] + [(f.get('escudo') or {}).get('item'), f.get('foco'), f.get('amuleto')]
    esc = set((f.get('vs_capa') or {}).get('esconde') or ()); L = []
    for k in dict.fromkeys(k for k in ks if isinstance(k, str) and k in S['itens']):
        it = S['itens'][k]
        if (it.get('dur') or [1])[0] <= 0 or it.get('id') in esc and it.get('id'): continue
        if it.get('nome') in (f.get('dormem') or ()) and (it['cat'] >= T.SINTONIA_DESDE or it.get('encantos')): continue
        v = A.vista(None, it, f); L.append((k, dict(v, gasto=True) if k in (f.get('arma_calada') or ()) else v))
    c = f.get('vs_corpo') or {}; cara = 1 if S['r'] and S['r'] % 2 == 0 else 0
    if 'ess' not in f and not c.get('gole') and not any(ES.da_peca(v) for _, v in L): f['ess'] = {}; f['vs_q'] = _quebradas(S, f); return
    ES.poe_na_ficha(f, L, [(k, w) for k, w in ws if any(k == x for x, _ in L)], c, cara)
    for k, w in ws:                                         # a arma quebrada saiu da lista: não toca mais nada
        if not any(k == x for x, _ in L): w['ess'] = []; w['ess_fala'] = None
    f['vs_q'] = _quebradas(S, f)

def _ess(S, f):                                             # para perguntas: nunca escreve
    if 'ess' in f: return f['ess'] or {}
    if f.get('bicho') or not S.get('var'): return {}
    g = dict(f, **{q: dict(f[q]) for q in ('arma', 'arma2') if f.get(q)}); refaz(S, g); return g.get('ess') or {}

def nivel(S, f, uso, ess, alvo=None, resposta=True):
    d = _ess(S, f); n = dict((x[0], x[1]) for x in d.get(uso) or ()).get(ess, 0)
    if not n: return 0
    k = ((d.get('de') or {}).get(f'{uso}/{ess}') or [None])[0]
    if k is None or k != 'gole' and (S['itens'].get(k, {}).get('dur') or [1])[0] <= 0: return 0
    if k != 'gole' and materiais.peso_da_voz(S['itens'][k], ess, S['r'] or 1) == 0: return 0
    e7 = mod('elementos')
    if e7 and getattr(e7, 'surdo', None) and e7.surdo(S, f['x']): return 0
    if resposta and mod('reacoes').calada(S, f, ess, uso, alvo): return 0
    if ess in (f.get('vs_baixo') or ()) and n > 1: n -= 1
    while n > 0 and gastou(S, f, uso, ess, n): n -= 1
    return n
```
- `gastou`: `VEZ` diz se há prazo; 'L' olha `f['vs_uso']`; dias e 'V' olham `f['vs_rec']` (as recargas do mundo, postas em `ficha.gente` a partir de `peca/IID.usou`) **e** `f['vs_uso']`. Regra sem prazo devolve False: a lei que vale sempre não devolve nada (D2.3).
- **O sono pelo nome** (`f['dormem']`) cala duas peças com o mesmo nome; o `if` da categoria reduz o erro. Aceito.
- **Quebrou no meio:** não há ponto para isso (`luta.quebra` é o da coragem). `_quebradas(S,f)` = lista ordenada das chaves com `dur 0`; em `luta.golpeou` e `luta.fecha_rodada`, se mudou de `f['vs_q']`, `refaz`.
- **Quando refazer:** `luta.abre` (todos), `luta.turno` (se `'ess' not in f`, ou se leva `casa-oposta`), a quebra, `baixar` (não), capa, gole, `materiais_defeito._muda` (já chama).
- **`feras._fala`** (feras.py:79) para de escrever assim que `vestes` existe: `luta.abre` nossa é ordem 30, antes de quem lê `w['ess']`.
- `corpo(E,pid)`: `f={}`; `L=[(it['id'], vista)]` das peças em uso (`estado.pecas(E,pid)`), menos `dur 0`, `coro.coberta`, e as sem sintonia (`pessoas.ficha(estado.lutador(E,pid))['dormem']` só se houver peça Épica+: é caro); `cara` 1 se `E['relogio']['bloco'] in tabelas_mundo.ESCUROS`. Guarde em `lru` por `(relogio.eventos, pid)`.

```python
def gasta(S, f, uso, ess, n, g=True):
    L = _L(); k = peca(S, f, uso, ess); ch = f'{uso}/{ess}/{n}'
    if (ess, n) in VEZ.get(uso, {}) or (ess, n) in VEZES: u = f.setdefault('vs_uso', {}); u[ch] = u.get(ch, 0) + 1
    it = S['itens'].get(k)
    if it is None: return                                   # o gole: quem o bebeu já o gastou
    if VEZ.get(uso, {}).get((ess, n)) not in (None, 'L') and it.get('id'): f.setdefault('vs_iid', []).append([it['id'], ch])
    import materiais_defeito as X; X.usou(S, f, ess); (ess == 'sorte') and X.sorte_agiu(S, f)
    if not g: return
    if any(x.get('chave') == 'nao_quebra' for x in it.get('efeitos') or []): f['fol'] = max(0, f['fol'] - (n - 1 or 1)); L.diz(S, f"    {f['nome']} paga {n - 1 or 1} de fôlego"); return
    fr = {2: .06, 3: .12}.get(n, .06) / (2 if it['tipo'] == 'armadura' else 1)      # [muda]
    era = it['dur'][0]; L._gasta_armadura(S, f, it['nome'], k, max(1, math.ceil(it['dur'][1] * fr))); X.tirou(S, f, k, 'dur', era - it['dur'][0])
```
**[muda]** a armadura paga metade do `[g]`: Épica tem 40 de durabilidade (medido, em todo tipo); a 6% com `ceil` são 3 por voz: amuleto racha em 13 lutas (D9.10 pede 8 a 14), mas a couraça, que ainda perde 1 por luta e o choque, racharia em 8 (pede mais de 20). Se a prova 10 passar com 6%, volta-se ao texto.

## 1.3 A luta, ponto por ponto (só o que é fácil errar)
- **Entrada (`luta.abre`)**: `refaz` em todos; `vs_x=f['x']`; gelo `custa` (fôlego −1; −2 com `'calor' in S['tempo']`); raio 1. Depois `foco.abre`, `coro.abre`.
- **Iniciativa** (raio 1; raio 3 "o último"): o motor soma `f['ini_mod']` depois de `luta.rodada`. Um livro só: `f['ini_mod'] -= f.pop('vs_ini', 0)`; põe `+100` na r1 (raio 1) ou `−100` na rodada seguinte ao relampejo; guarda em `f['vs_ini']`. Sem desfazer, vira permanente.
- **Turno a mais** (raio 3; coro de tempo): `S['fila'].insert(0, nome)` dentro da ação; `luta.passo` o tira e roda `_turno` inteiro. `insert` só se o nome não está já em `fila[0]`; quem joga por empréstimo não relampeja na mesma rodada (`f['vs_extra_r'] = S['r']`; D9.6).
- **vento 1**: `_peso` (luta.py:1516) = `fol_rodada` + tempo + calor da armadura. Em `luta.turno`: guarde `f['vs_fr0']` uma vez e ponha `f['fol_rodada'] = -calor` com `calor = sum(T.TEMPO[k].get('folego_armadura',0) for k in S['tempo'])` se alguma parte não é de couro, senão 0. Calou a voz: devolva `vs_fr0`.
- **vento 2** `luta.passo`: `max(passo, 3)`; lama não conta, `preso` e `enraizado` sim (`_nao_anda` já os para).
- **terra 1 e 3**: não há ponto "vai ser empurrado". `luta.pisou` com `S.get('anda') in ('', None)` e nível ≥1: devolva-o à casa (`f['x'] = de`) e diga; o chão: em `luta.golpeou`, se `e['chao']` e não estava no `luta.dano` (`S['gv']['vs_chao']`), tire. **`fincar`** = `reacoes.poe(S,f,'enraizado',99,f['nome'])` e `luta.barra` True para `nx == dono['x']`.
- **`luta.dano` (45), a ordem de D2.6 numa função só:**
```python
@G.em('luta.dano', 45)
def _dano(dano, S, a, e, w):
    if dano <= 0 or e.get('bicho') or not _ess(S, e).get('veste'): return dano
    S['gv']['vs_antes'] = [len(e['feridas']), list(e['sangra'] or []), len(e['filetes']), bool(e.get('veneno')), e['chao']]      # para desfazer em luta.golpeou
    for zera in (_passagem2, _agua3, _sorte2, _sorte3, _sal3):      # cada uma: confere, gasta, diz, e devolve True
        if zera(S, a, e, w, dano): return 0
    q = 0
    for corta in (_sorte1, _elo2, _vento3, _fome1): q += corta(S, a, e, w, dano - q)
    dano -= min(q, dano // 2)                                  # D2.6: o que não zera, somado, até metade
    return 0 if nivel(S, e, 'veste', 'peso', a) == 1 and dano < .03 * e['pvmax'] else dano
```
  "O golpe que o derrubaria" = `dano >= e['pv']`. Quem cede parte a outro corpo (elo 2, sorte 3) chama `no_outro`, e `luta.golpeou` aplica com `fere(S, a, …)`. `S['gv']['seco']` (texto) troca "o aço não passa" na linha de dano 0. `sorte 1`: `S['gv']['crit']`.
- **`luta.golpeou` roda DEPOIS** de a ferida, o filete e a queda acontecerem. gelo 1, podridão 3, sorte 1, fome 2, vida 2: desfaça comparando com `S['gv']['vs_antes']`. Ferida: `e['feridas'].pop()`; o tronco já tirou fôlego e a cabeça já atordoou: devolva `T.FERIDAS['tronco'][g]` de fôlego e zere o `atordoado` que ela pôs, se antes era 0; `preso`/`chao` da perna, idem. Marcar `vs_g`: `if dano>0: a['vs_g']=dano`.
- **`luta.cai` (70)**, ordem: gelo 3, elo 3 (procura o DONO entre os de pé do mesmo lado), sangue 3, tempo 2. (`sorte` 2 e 3 já agiram no dano; vida 3 age sobre quem JÁ caiu, e o caído não tem turno: conte em `luta.rodada`, com `estado=='caido'` e nenhum golpe nele desde a queda (`f['vs_chao_r']`, zerado em `luta.golpeou`), e levante-o com 15% do PV e `morte=[0,0]`.) Testemunha única:
```python
def _ja_salvo(e): return bool(e['fx_usos'].get('imortal') or e.get('ferro_usou') or e.get('vs_dia') or e.get('salvo_dia') or (e.get('dons') or {}).get('salvo_dia'))
```
  Ao salvar: `fx_usos['imortal']=1; e['vs_salvou']=ess`. O imortal gravado ali NÃO vai a `efeitos_gastos` (gastaria o Imortal de outra peça): a volta grava `marca.vs_salvo`. gelo 3: `f['vs_gelo']=S['r']+1`; em `luta.fecha_rodada` dessa rodada, se `pv <= .10*pvmax`, `L._cai(S,f,0)` com `fx_usos['imortal']` já posto (não salva de novo). Em duelo o motor volta antes daqui: nada a fazer.
- **sombra 3, podridão 1, `muda`**: `luta.alvo(S,f,limpos)`; devolva um elemento de `limpos` ou None. `muda` só se `ess in S['vs_mostrou'][dono]` (posto por `voz_diz` à vista do outro lado) ou em `f['viu_vs']`.
- **mente 2 `ler`**: `luta._decide(*G.de_lado(S, alvo), False)` na CÓPIA, com o dado trocado durante a chamada: `era = L.D; L.D = L.Dados(S['r'] * 1000 + alvo['x']); try: … finally: L.D = era` (sem isso, ler gasta dado de verdade). A leitura vale até o turno dele.
- **Ordem e ação:**
```python
@G.em('luta.ordem', 35)
def _ordem(S, f, txt):
    p = txt.lower().split()
    if not p: return None
    if p[0] == 'baixar': return _baixar(S, f, p[1:])                  # se a essência só fala na arma: armas_ess, se existir; senão None
    if p[0] in ('coro', 'larga', 'vira', 'oferece'): v, resto = {'coro':'coro','larga':'larga capa','vira':'vira capa','oferece':'oferece braço'}[p[0]], ' '.join(p[1:])
    elif p[0] in ('suspender', 'arriscar', 'poupar'): return vestes_foco.antes(S, f, txt)
    elif p[0] == 'chamar' and len(p) > 1: v, resto = _acha(' '.join(p[1:]))          # o verbo mais comprido que abre o texto
    else: return None
    x = TODOS.get(v)
    if not x or not _tem(S, f, x): return None                        # calado: quem fala depois recusa sem entregar nada
    al = _alvos(S, f, resto, x['alvos'])                              # ' em ', ' e '; L._quem_e(lista, nome) or sys.exit(f'não há "{nome}" de pé')
    if (q := _nega(S, f, x)): sys.exit(q)                             # página fechada: a frase é "não responde agora", sem o porquê
    if not x['acao']: return faz_ja(S, f, v, al)
    S['ordens'][f['nome']] = dict(acao='var', ac=['vs', v, al], diz=txt); return ''
```
  `luta.acao`: `if ac[0] != 'vs': return None`. Ação que custa duas: `f['var_mais'] = 1`. `chamar veste` e `chamar foco` (página fechada, D4): gastam a ação e chamam o verbo de maior nível da peça.
- **`luta.decide` (45)**: o robô propõe `('vs', verbo, alvos)` só quando a 1/L vale mais que o golpe (tabela `ROBO[verbo] = função(S,f) -> bool`), nunca `amanhece`.
- **`luta.opcoes`**: só páginas sabidas, no máximo 2, as que servem AGORA; `k='vs:'+verbo`; as desconhecidas, uma linha `?: a peça puxa para algum lado`.

## 1.4 `amanhece` (D2.7)
```python
@G.em('luta.acaba', 50)
def _acaba(S):
    if S.get('duelo'): return False
    f = next((f for f in S['L'] if f.get('controla') and f.get('id') and f['estado'] != 'morto' and nivel(S, f, 'veste', 'tempo', resposta=False) == 3), None)
    if not f: return False
    S['paradas'].append('…'); return True                   # a pergunta com o comando exato, `vestes.py amanhece IID`, e "a próxima ordem aceita o fim"
```
- O motor guarda `S['vs_fim']` e deixa `S['fim']=None` no arquivo. É esse estado que `ato.luta_larga` (ato.py:580) aceita largar; com `S['fim']` posto ela FECHA a luta e aplica tudo. O comando confere: luta aberta em `E['turno']['lutas']`, `S['fim'] is None and S.get('vs_fim')`; senão recusa.
- Depois: `marca.caca|viagem|masmorra` com `fase=='luta'` e `luta==arq` volta com `['pessoa', pid, 'marca.X', 'poe', dict(s, fase='encontro', luta=None)]` (o dict inteiro). Um evento `servico` só: a fase, `peca/IID.dorme='para sempre: …'`, `usou`, a memória, as páginas de `f['vs_viu']` e `mat_sofreu`. **Leia o arquivo da luta ANTES do `larga`.**
- Luta avulsa (sem saída): só o larga e a peça. A lembrança: `gente.lembra` não serve ao jogador; fica na HISTORIA pelo texto do evento. O −4 de "contar isso a alguém" é da cena: só na página, sem código.
- Prova contra o mundo gravado: compare o save antes da luta e depois do `amanhece`, chave a chave: mudam só a peça, a memória, o caderno, `turno.lutas`, `turno.notas` e o relógio de eventos.

## 1.5 O dia, a volta, a tela
- `luta.volta`: usos (`usa_ef`, um `poe` por peça, juntando), `vs_salvo`, páginas (`ensina_ef`, só o jogador), febre de quem mordeu (podridão 2, só gente com nome: `['pessoa', x, 'cansaco', 'soma', 1]` e `gente.lembra`; **[muda]** o motor não tem febre de gente fora de `chefes`, cuja `marca.febre` é da área 3), sangue 2 (`['ferida', pid, 'repousa', -2]`, sem índice: com índice o motor recusa negativo; vale para toda ferida aberta, e tem de vir DEPOIS dos `abre` da luta na lista `ja`), `mat_conta` (0.7).
- `bloco(E,pid,esforco,dorme)`: um `@G.em`, que devolve veste + `foco.dia_ef` + `coro.dia_ef`. **Primeira linha:** se a pessoa não tem peça com essência, corte, por_cima ou marca nossa, `return []` antes de qualquer conta (o ano do mundo: até +2 s). `['ferida', pid, 'repousa', .5, i]` para cada ferida aberta. Vida e podridão, fome (ração: `carga.comida`), sangue (7 dias sem luta: `mat.luta` já guarda o dia da última: `materiais.mm(p,'luta')`).
- `peca.mostra`: `falas = it['dur'][0] // gasto`, "mais N falas até rachar".
- `mesa(E)`: 1 linha ≤ 110 BYTES (`len(s.encode())`), nenhuma se não há o que dizer. `so_mestre` ≤ 120.
- `virada(E)`: `if not G.vale(E): return`; moda (91 dias), fila (`fila.vez(E,'vestes')`, `espera_ef`, `marca_ef`), `coro.semana_ef`, limpeza de `vestes/fechado`.
- `tabelas_palavras.py`: `'vestes': {...}` com os 17 comandos de D5, no molde da linha 37; `quem=ID` sempre vale. Palavra errada: `sys.exit` com a lista. `ato.vestir` já chama `pode_vestir` e `vestiu`.
- `pode_vestir`: máscara sob elmo, corte em parte ocupada; item com `corte` em `legua duascaras penca avental` → "isto se põe por cima: `vestes.py cobre IID`".
- `missao.trama`: `[('vs_pede', ess)]` em 1 de cada 3 pedidos de peça Rara+ (`sorte_fixa(E,'vestes|pede|'+mid)`), com a boca do `pede` e nunca o nome; `missao.fim`: um quarto a mais, da bolsa da pessoa, no mesmo evento (`min` com o que ela tem).

## 1.6 A entrada
`efeitos_entrada(E) -> [(tipo, efeitos, texto, lugar)]`; segunda vez: `[]` (olhe `vestes/moda`). Os três de D8 por papel com `sorte_fixa(E,'vestes|entrada|PAPEL')` entre vivos, não jogador, em três povoados diferentes, fora o da oficina do jogador; sem ninguém do papel, não nasce. Item: `itens.item(tipo, cat, nome, efeitos=[], …)` + `dono, uso, materia_de` em `['item','nasce', it]`, evento `gera`; respeite `estado.pecas`: quem já tem amuleto em uso não recebe outro em uso. Quem tem coro no mundo e as fibras de SM §5 e §7: lidos de `tabelas_segredo.VESTES`, texto `(segredo do Mestre)`. Passos: `foco.entrada_ef(E)`. A frente `materiais` tem de entrar antes de `vestes` (a matéria de nome).

## 1.7 Ordem
tabelas e `confere()` → `refaz nivel gasta corpo` com a prova 2 (neutro) → `luta.dano/cai/golpeou` → `fixo passo barra pisou alvo` → ordens e robô → volta, recargas, `amanhece` → `bloco`, telas, comandos → entrada e fila → medidas.

## 1.8 Provas (entre parênteses, o que cai sem o código)
1. Forma: 24 linhas, `VERBOS` das três partes sem repetição e **nenhum igual a nome chamável** de `efeitos_var.NOVOS`, `nucleos_luta.nome_ativo`, chefes (`mastigar emprestado grito`), marcas (`decreto chão espelho`) (sem isso um `chamar` responde pelo outro).
2. **Neutro, dado por dado:** 200 lutas `var=True` sem essência com `vestes` pendurado e com `ganchos` sem ele: mesmo `log`; igual em fala, viagem, coleta e obra (cai se alguém rola antes do `if`).
3. `nivel`: quebrada 0; calada 0; `baixar` −1; 1/L gasta desce um degrau; semana gasta desce; entrante sem `ess` responde sem escrever (cai o `_ess` em cópia); opostas brigam; quarta voz dorme.
4. `salva, json, corre`: parar a luta com voz gasta, capa largada, peça quebrada e `vs_fim` aberto; salvar, reabrir, seguir com o mesmo dado: `f['ess']` e `vs_uso` iguais, mesmo fim (cai com tupla).
5. Duas `salva`, e `salva`+Imortal, e `salva` ontem×hoje: uma vez por dia (cai sem `vs_salvo`).
6. Olhar não muda: `json.dumps(S)` igual antes e depois de 20 telas.
7. Ordem do corte e o teto de 50%; o dano que caiu em outro aparece no log com número.
8. `custa`: a peça de chefe cobra de verdade (`mat_conta` com linhas, a conta na MESA); a `dada` não; a matéria comum não cobra duas vezes; tirar o `custa` da conta muda a força medida: **meça a essência com e sem ele** e escreva os dois números.
9. `amanhece` (1.4), numa luta de 8 rodadas (cai sem `resposta=False`), em caça, viagem e masmorra.
10. Tetos: suspeitas veste vento 3, raio 3, passagem 2, fome 3 em duelo E na cena (tiro; surpresa; agarrão; luta longa), 300 lutas em 60 s; `grade` faz 2.000, níveis 13, 40, 100. Corpo inteiro com coro ≤ 1,6× a melhor peça.
11. Gasto (13 lutas) · o inimigo aprende · D9.9 em mundo de um ano · entrada duas vezes.

# 2. PARTE 2 · `vestes_foco.py`, `tabelas_vestes_foco.py`, `provas_vestes_foco.py`

## 2.1 Tabelas
`FOCO`, `HORA`, `FERRAMENTA`, `PASSOS_RUINS` literais de D3.2, 3.3, 3.4, 3.8 · `VEZ_FOCO` (L: gelo3 peso3 água3 sal3 som3 silêncio3 vida3 podridão3 tempo3 sorte2 espinho3 vazio3 veneno3 sangue3 fome3; dias: raio3 30, passagem3 30, sorte3 1) · `VERBOS` (`dobrar fechar marcar trocar esperar calar 'calar o lugar' guardar 'roubar a sorte de' cercar 'abrir o vazio' juntos temperar atar soltar-a-tempestade 'erguer' apagar 'devolver'`) · `LAVRA` · `ONDE_HOJE` · cópia local `_FEITICO_ESS`, `_SEM`, `_PRIMEIRA` usada SÓ se `tabelas_elementos` falta:
```python
def _t7(nome, meu):
    try: import tabelas_elementos as X
    except ModuleNotFoundError as e:
        if e.name != 'tabelas_elementos': raise
        return meu
    return getattr(X, nome, meu)
```
`FEITICO_ESS` é `{ess: 'nomes separados por espaço'}`; nomes têm hífen e acento: `confere()` exige que todos existam em `tabelas_magia.FEITICOS`.
O verbo `apagar` SEM `chamar` é do motor e dos efeitos; aqui é `chamar apagar`. `atar`, `dobrar`, `guardar`: só depois de `chamar`.

## 2.2 A hora
`hora(S,f)`: só com `V.nivel(S,f,'foco',e,resposta=False)==1` (a de cima toma o lugar: D2.3; gasta ou baixada, a hora volta). "há" = de pé, qualquer lado, `L.dist <= 6`. Escuro: `S.get('masmorra') or 'escuro' in S['tempo'] or noite` (`f['mat_dia'] is False` só existe com matéria: e em `S` não há `E`: ponha `F['vs_noite'] = E['relogio']['bloco'] in tabelas_mundo.ESCUROS` em `ficha.gente`, só em quem tem foco de essência). O que falta no motor (vento no céu, lugar bento, comeu há pouco) vem de `luta.cenario`/`ficha.gente` como booleano; sem dado, a condição é falsa, nunca exceção. Má vence boa.

## 2.3 `vs_mana` sem brigar com a lenha
```python
def poe_mana(S, f):                     # chamada em abre (todos com foco), turno (de f, ordem 55: DEPOIS da fogueira, 50) e fecha
    novo = mana(S, f)
    if not novo and not f.get('vs_hora'): return                 # quem não tem foco de essência: o campo nem nasce
    f['vs_hora'] = novo; m = {}
    for campo in ('fogd', 'vs_hora'):                            # refeito dos livros dos donos: não deixa resto
        for k, d in (f.get(campo) or {}).items(): m[k] = m.get(k, 0) + d
    f['vs_mana'] = {k: d for k, d in m.items() if d}
```
Somar e subtrair por diferença deixa resto: `_queima_lenha` (`materiais_mundo.py:2585`) grava em `vs_mana` um valor absoluto. `mana`: 1; 2 na boa; `{}` na má; para cada `k` de `f['feiticos']` com a essência, e para o pão qualquer que seja o foco. `magia.custo` já segura o mínimo de 1 e o truque. A tela lê o mesmo `vs_mana`; a frase diz "a hora se lê de novo quando a vez dele chega". sangue 1: `f['vs_pv'] = .03` (magia.py:450), e "não é forçado" pede: o motor força quando `rb` é falso → **pedir ao integrador uma linha** em magia.py:450, `forcado = forcado or not (rb or f.get('vs_pv'))      # (variedade)`.

## 2.4 O lançar
- **O feitiço que sai depois** (`suspender`, `guardar`, tempo 3 `repete`, fome 3 `cospe`, `arriscar`) é um só mecanismo. `luta.vai_lancar` devolver texto faz a ação ir e a **Mana ficar**: por isso é ali que se guarda, e quem guarda paga à mão (`magia.custo`, a durabilidade por `V.gasta`; sem Mana que chegue, recuse e nada muda). Na hora de sair:
```python
def solta(S, f, x):                     # x = f['vs_solta']: dict(k, alvo, casa, quando)
    import magia
    f['vs_soltando'] = True; f['uni_boca'] = x['k']          # magia.py:439: 'a palavra já paga': sai sem Mana, e o motor tira o campo
    try: magia.lanca(S, f, x['k'], x.get('alvo'), casa=x.get('casa'))
    finally: f.pop('uni_boca', None); f.pop('vs_soltando', None)
```
  `vai_lancar` nossa começa com `if f.get('vs_soltando'): return None`. O alvo caiu: some, com a linha que o diz.
- `arriscar`: o dado (1 em 2) rola UMA vez em `vai_lancar`, e a tela disse antes "metade das vezes". Falhou: cobre a Mana ali e devolva o texto. Dobrou: `f['vs_dobro']=k`, e `luta.lancou` chama `solta` do mesmo `k` e alvo. `luta.feitico` não serve: não vale para bênção nem barreira.
- `luta.lancou`/`feiticou` disparam também para o feitiço de dentro: `if f.get('vs_dentro'): return`.
- **Vizinho que leva parte** (vento 2, raio 2, elo 2, água 2): dano por `V.fere(S,f,x,int(dano*q),…)` em `luta.feiticou`; cura e bênção: PV pela `L._cura` com o teto do dia; bênção: copie a entrada de `e['est'][nome]` para o vizinho com o prazo dela (`copy.deepcopy`), nunca relance.
- **O pão**: em `luta.feiticou`, `if k in PAO and not f.get('vs_pao')==f['turnos_n']: reacoes.toca(S, f, e, ess, dano=dano)`. `unha-da-noite` toca `sombra`.
- espinho 2: `reacoes.poe(S, o, 'ancorado', 1, f['nome'], casas=3)` nos inimigos a 3 casas, em `turno(S,f)` e na vez deles (o estado conta o turno DELES).
- vida 3: o caído volta com `estado='pe'`, `morte=[0,0]`, PV da tabela. podridão 3: **reaproveite o `f` do morto**, não use `luta._entra`: guarde `f['vs_erguido'] = [lado, nome do dono]`, ponha `estado='pe'`, o lado do dono, `pv=pvmax//2` e `'sem vida'` em `tracos`. Quando o prazo acaba, o dono cai ou `S['fim']` se decide (`luta.fecha_rodada`), volte `lado` e `estado='morto'` ANTES de `luta.volta`: no mundo ele continua morto. Com nome, a página de crime da área 12.
- mente 2: em `luta.feitico` com `e['pv'] < e['pvmax']/3`, quem entende palavra (não bicho, não `sem vida`): Firmeza antes; falhou: dano 0 e `e['estado']='rendido'` + `L._fim(S)`.
- tempo `custa`, sorte 3 (um d20 dito antes): `luta.dado` devolve outro dict com `total` recalculado; gravado em `peca/IID.usou`, e o dia seguinte lê.

## 2.5 A ferramenta
- `na_bancada(E,pid,of,lid)`: `oficio.ferramentas(E,pid,of)` (`oficio.py:205`; `{'martelo': (iid,it)|None, 'tenaz':…}`; o jogo vale nos dois: conte uma vez), cada uma por `essencias.da_peca(materiais.vista(E,it))`; opostas −1 cada; pedra da 16 como nível 1. Só `O.FERRAMENTA_OFICIOS`.
- **`obra.valor` é pergunta**, chamada várias vezes: `oficio.na_parte(c, parte, nome, n)` e nada mais. Tetos:
```python
def soma(c, E, pid, o, parte, n, nome):
    ja = c.setdefault('vs_f', 0); n = max(-9, min(n, 3 - ja))                       # nenhuma soma passa de +3 ao total (c é da chamada: pode escrever nele)
    if parte == 'processo':
        import materiais; a, b = TE.PROCESSO_TETO; t = materiais.soma_do_trato(E, pid, o) if (o.get('peca') or {}).get('trato') else 0
        n = max(a - t, min(n, b - t))                                              # o teto é de todos juntos; a 1 já pôs a dela
    c['vs_f'] = ja + max(0, n); oficio.na_parte(c, parte, nome, n); return c
```
- "1/O": `['obra', oid, 'vs_X', 'poe', True]` (campo novo é aceito). O que muda blocos: `obra.abre` (`o['pede']`), `obra.bloco` devolve `['obra', oid, 'blocos', 'soma', 1]` a mais só se `blocos + 2 <= pede`. `obra.materia` para carvão, metade da matéria (peso 3: `ceil`), 1 a mais (fome). "O 1 do Processo não conta entre os uns" (gelo 1 e iguais) escreve em DOIS lugares, ou a tela e o dado divergem: `x['anula'] = True` na parte `processo` de `c['partes']` (é o que o dado lê, `unica_oficio.py:202`) e `u = dict(c.get('un_d') or ()); u['anula'] = tuple(sorted({*u.get('anula', ()), 'processo'})); c['un_d'] = tuple(u.items())` (é o que a chance da tela lê). **Emendar, nunca acrescentar um segundo par `'anula'`**: vira `dict` e o último apaga o primeiro. "Um dado que abriu em 1 vale 10" (raio 2) só se sabe depois de rolar: não há ponto entre o dado e a peça (**dúvida 1**).
- **Prazos:** `V.usado(E, iid, 'lavra/fogo/3', 28)`; a do tempo 3, "uma vez na vida" = sem prazo.
- **Inventário:** toda lei que move matéria faz tudo num evento só, e a prova conta antes e depois (`carga`, `estoque`, itens). `desfaz` (água 3): só peça cuja matéria se sabe: grave `peca/IID.de_que = {bem: n}` em `obra.fechou` (que tem o iid) para quem trabalha com a ferramenta; só com `dur` cheia e `uso` None.
- `c_lavra(E,a)`: diz o que gasta antes; ESSÊNCIA sem página, em obra Comum e 1 bloco: ensina o verbo. `quem trabalha` passa o tempo por `ato.passa(E, pid, n, 'servico', …)` (`ato.py:60`).
- A coluna `coleta` é da área 1: não a toque.

## 2.6 Os passos ruins
```python
class Passou(dict):                       # {pid: (modo, custo, frase)}; modo 'peça' | 'pobre' | 'limpa'
    def __bool__(self): return len(self) > 0 and all(x[0] == 'peça' for x in self.values())
```
**[muda]** a forma: `terras.py:624` faz `w = v.passa(E, pids, k)` e testa `w and w != 'pobre'`; um dict ou lista comum seria sempre verdadeiro e daria folga a todo mundo. E o `except Exception: w = 0` dela esconde erro nosso: a prova chama `terras._ajudas` e `passa` direto. As sete chaves de `tabelas_terras.VESTE` (`calor frio ouvido ar fundo mortos`) têm de existir em `PASSOS_RUINS`.
- `perigo(E,lid)`: `lugar.regra` com `k` nosso → `vestes/passo/LID` → o do céu (`ceu.nome(E,lid)`: chuva em estrada no 3º dia; calor em aberto). Um só por lugar e bloco. **None** se o lugar é dos 18 da área 13 (`terras.regra(E, lid)`) e em estrada entre povoados, salvo céu.
- Entrada (`entrada_ef`): por NOME e tipo, não por id fixo; o que não existe se pula. Vistos em `gera.mundo(5)`: `grutas_do_vento, penhascos_das_aguas, brejo_do_ferro, charneca_dos_sinos` (ermo), `mina_da_nevoa, ruinas_da_garca, ruinas_do_urso` (masmorra; as salas são `_N`), `coval_do_vento` (**aldeia**: o passo `mortos` ali só vale de noite, no ermo dela; na aldeia não cobre quem mora nem dorme).
- Cobra em `ermo.entra` e `viagem.bloco`, de quem comanda e dos que vão (`com`), por efeito aplicado ali, com cada nome e número. O anúncio antes: `viagem.recusa`/`ermo.terra` só RECUSAM da primeira vez se a pessoa não viu o preço: grave `marca.vs_visto = {LID: dia}`; na segunda ordem passa. Sem isso, a tela "diz antes" só no `caminho`.
- Morte: `ar` e `penha` param em 1 de PV; o motor mata com `pv<=0` fora da luta. Diga.
- A gente do mundo não paga custo por bloco: só a chance (D3.8, fim) no lugar onde já há dado do mundo; nenhum dado novo em `caca`/`frentes` sem pedir.

## 2.7 Ordem e provas
Ordem: tabelas → `hora/mana/poe_mana` → `solta` → linhas do foco → `na_bancada` e `obra.*` → passos → comandos → medidas.
Provas: (1) forma, `FEITICO_ESS` ⊂ `FEITICOS`, todo passo com peça e jeito pobre · (2) 300 lances: tela, robô e lance com a mesma Mana, com e sem osso de fogueira, inclusive quando a lenha não paga tudo (cai com a conta por diferença) · (3) truque de graça segue 0; nada abaixo de 1 · (4) hora boa 25% a 50%, má ≤ 30% (300 lutas do mundo) · (5) suspenso e guardado atravessam `json` (cai com tupla) e morrem com o dono · (6) nenhum feitiço de dentro dispara outro · (7) erguido volta morto ao mundo e não vira aliado vivo · (8) foco gelo 2, elo 3 (2 contra 2), tempo 3: tetos em duelo e na cena; a essência de foco com e sem o `custa` · (9) banco de 5.000 obras por linha (`grade`), 300 sem argumento: categoria ≤ +0,25, efeitos ≤ +0,4, prata ±5%, inventário igual · (10) obra.valor chamada 10 vezes = 1 vez; previa = de verdade · (11) `terras._ajudas` com um sem peça = 0, com todos = 1 (cai com dict comum) · (12) passo nunca mata, não cobra nos 18, um por bloco, `caminho` = o cobrado.

# 3. PARTE 3 · `vestes_coro.py`, `tabelas_vestes_coro.py`, `provas_vestes_coro.py`

## 3.1 Tabelas
`COROS[ess] = dict(nome, regra, dobro, resposta, quem, g, vezes=lambda n: …)`, `AVISO` (D3.6) · `CORTES` (`onde, parte, tipo='armadura'|'por_cima', material, faz, defeito, resposta, copia=bool`) · `CONJUNTOS_GENTE` na ordem de D3.9 · `DIZ` (13 linhas; `sinais=[(sinal, n, papéis, motivo)]`, com `sinal` uma chave de `SINAIS = {nome: função(vista) -> bool}`) · `VERBOS`: `coro` (ação 1 em sal, vida, tempo, fome; 0 em fogo, som, passagem, sorte, sangue, vento; luz: 1), `'larga capa'`, `'vira capa'`, `'oferece braço'`, `'soltar manga'`. Chaves de conjunto diferentes das de chefe (`come-ferro mao-leve coroa-rasa sineiro segura-teto trovao-manco bolor mae-do-brejo mestre-ontem viuva fiel rescaldo credor fiandeira`). As viradas de SM §2 e o que as roupas escondem (SM §3, §4, §6): `tabelas_segredo.VESTES`, lidas com `.get`; sem o bloco, nada acontece.

## 3.2 O coro
```python
def coro(S, f, ess=None):
    import vestes as V
    L = [(x[0], x[1]) for x in V._ess(S, f).get('coro') or ()]
    if not L: return None
    m = max(n for _, n in L); L = [x for x in L if x[1] == m]
    e, n = next((x for x in L if x[0] == f.get('vs_quer')), L[0])      # vs_quer: marca.coro, posto em ficha.gente
    if e in (f.get('vs_baixo') or ()): n -= 1
    if n <= 0 or (ess and e != ess) or _cala(S, f, e): return None     # _cala: SÓ a coluna "resposta" do coro (D2.8), não reacoes.calada
    return e, n
```
`f['ess']['coro']` já vem depois da briga e no nível da terceira (não reconte). Contas por luta em `f['vs_coro'] = {'usos': k}`; `n` se lê na hora, o usado se guarda (não guarde "restam": o coro que baixa continuaria com as contas velhas).
Computações:
- **Fogo Mandado**: o fogo mora em DOIS lugares: `e['sangra']` com `e['queimando']`, e `e['filetes']` com `x[2]=='fogo'`. Tire a entrada (com o prazo que falta) e ponha pela `L._filete(S, alvo, x[0], x[1], 'fogo')`; `reacoes.toca(S, f, alvo, 'fogo')` uma vez.
- **Casas** (gelo, espinho, cheia): `S['vs_casa'] = {str(x): [chave, até, nome]}`; `luta.pisou(S,f,de)`. "Andando 2 casas ou mais": conte em `f['vs_passos']`, zerado em `luta.turno` e somado quando `S.get('anda') == f['nome']`. `luta.pisou` é `algum`: `any()` PARA no primeiro True; não ponha efeito obrigatório atrás de outro módulo.
- **O Marco**: `pisou` → True se `abs(f['x'] - m['x']) == 1` e inimigo. **Cerca Viva**: casa ao lado do Marco não aceita sarça (D9.6), e nunca a casa ocupada.
- **Carona**: em `luta.acao`, `['vs','coro',[amigo]]`: os dois andam juntos, o amigo à mesma distância. Golpe livre: `L._anda` o dá a quem está colado; por isso NÃO a use: ande casa a casa (`L._livre`, `f['x'] += dx`, `L._pisou`), os dois, até `L._passo`.
- **Dia Emprestado**: `S['fila'].insert(0, amigo)` (ele joga outra vez, a vez normal dele fica). Dívida: `f['perde_turno']=True` nos 2 turnos seguintes: `f['vs_coro']['deve']=2`, posto em `turno(S,f)` (55, antes de o motor ler `perde_turno`, luta.py:1569). Fora da luta: `marca.deve_coro`.
- **Dobra**: `luta.dado` devolve `dict(j, crit=True)` se `j['total'] >= df`; o que decide é o `j` de verdade. `luta.errou`: `L._golpe_livre(S, alvo, 'a Dobra', quem=[…])` com `S['vs_dobra']` que faz o dado dele crítico.
- **Paga na Veia**: em `luta.dado`, `j = dict(j, total=j['total'] + (df_com - df_sem))`: some à jogada o que a guarda e o escudo dão (`L.guarda_de(S,e)[0]` e o bônus do escudo), não mexa em `df`.
- **Prato Limpo**: na luta, `it['dur'][0]=0`, `f['vs_comeu'] += [iid]` e `V.refaz`. A peça some em **`luta.depois(E,S)`** (`ato.py:550`), num evento `servico` com `['item', iid, 'some']`: em `luta.volta` (507) seria cedo, porque o fecho ainda grava `dur` nela (522) e o evento inteiro seria recusado. Peça de chefe, única ou com nome engasga (não some). A prova confere que não some antes de o fecho gravar.
- **De Mão em Mão**: arma e escudo: `S['itens']` troca de lado mas o dono é do mundo: troque o `w` (`_arma`) só até o fim da luta e desfaça em `volta`; a poção é a contagem de `f['carga']`. Não escreva `dono` por luta.
- **Ar Ralo**: em `luta.vai_lancar`: a Mana em dobro = cobre a mais ali (`f['mana'] -= custo`), e se não dá, texto; não use `vs_mana` negativo (dono 2).
- **Linha de Casa**: na luta em que os dois estão, `luta.cai` da parte 1 pergunta `coro.linha(S, e)`. Longe, o ponto `morte` só avisa DEPOIS da morte gravada. Visto: `['pessoa', x, 'estado', 'poe', 'vivo']` é aceito, mas `pv` só aceita `soma`, as peças ficaram soltas (`corpo`; a lista está em `p['morte']['vestia']`, leia antes) e a prata está em `p['morte']['prata']` e no estoque do lugar. Pendure em `morte` com **ordem 10** (antes de `alma`, `reinos_mesa`, `materiais_mundo` 50, `tramas` 60, `casos` 70), devolva tudo num evento só, e só pague quem ainda pode (**dúvida 2**).

## 3.3 Cortes e capa
- `ficha.peca(it, w)` roda para cada dict; o corte só na parte (`'rd' in w`):
```python
if it.get('corte') and 'rd' in w and w.get('cat', 0) > 0: c = w['cat']; w['rd'] *= T.RD[c - 1] / T.RD[c]; w['cat'] = c - 1      # antes da comparação de pessoas.py: a peça inteira por baixo ganha, se for melhor
```
  `ficha.peca` fala também no mundo velho (sem marco): `it.get('corte')` só existe com a etapa. Esta linha mora na parte 1 (dona do ponto), a pedido.
- `corte` entra por `obra.nasce(E,pid,o,it)` a partir de `o['corte']`, posto por `c_corta` com `['obra', oid, 'corte', 'poe', k]` (0 blocos feitos, mão 2, `cobre` de uma parte só, a certa; `duascaras` mão 4). O reforço (`bancada.cresceu`, 565) não copia `corte` nem `brasao`; o ponto resolve, sem mexer no motor: `v = E['itens']['itens'].get(o.get('reforca')) or {}` e `for k in ('corte','brasao'): if v.get(k): it.setdefault(k, v[k])`.
- Por cima: item `tipo='armadura'`, `cobre=[]` (aceito, testado), `corte`, **`uso` sempre None**: com `uso='veste'` entraria em `fontes` e cobraria o fôlego do material. `marca.por_cima=iid`; toda leitura confere `item existe e dono == pid`. `reinos_leis._capa` (1722) pede `veste=='capa'` e `uso`: a Capa de Légua não conta ali; peça a linha ao integrador.
- `coberta(E,pid)`: com `legua` ou `duascaras`, as armaduras com `set(cobre) & {'tronco','braços'}` (a cota inteira também), nunca elmo, arma, escudo, bota, amuleto. A proteção segue; dorme a essência, o coro e o brasão. `larga capa`: `f['vs_capa']=None`; `V.refaz`; custa a 1ª ação (`var_deve` se vier antes do turno).
- Manga de Morder: `luta.agarra(S,a,e)` True e `luta.dano` metade; os dois ficam `preso` por `reacoes.poe` com `casas`; `arma2` e escudo calados por `f['vs_manga']` lido em `luta.fixo`.

## 3.4 Conjuntos de gente
Por pessoa, com o que está em uso; o primeiro da tabela. `item.corpo` NÃO serve ao morto: o motor o apaga quando a peça ganha dono (`estado.py:1122`).
- `morto`: 3 iids em uso dentro de `q['morte']['vestia']` do mesmo `q` morto; sem `vestia` (save velho), a linha `ficou com o corpo de NOME` da `historia`, com NOME de um morto que existe.
- `farda`: `item.brasao` ou `peca/IID.brasao`. `mao`: `feito_por` vivo e fora de `estado.fora`. `parelhos`: mesma `feito_por` e mesmo dia na 1ª linha da `historia`. `ermo`: `de_onde`.
- `enxoval`: a última linha de troca de dono é `NOME deu a NOME` (`nome_lamina.py:305`) ou `a entregou a NOME` (`reinos_mesa.py:1185`); o nome se acha entre os vivos; dois com o mesmo nome, não conta.
- `remendado`: ponto `conserto(E,pid,iid,q)` (avisa; a peça já gravada): evento próprio `servico` com `peca/IID.remendos` +1, uma vez por dia.
Quem foi confundido, a dívida que chega (1 em 6 por semana): `sorte_fixa(E, f'vestes|morto|{pid}|{semana}')`.

## 3.5 O que a roupa diz
```python
@G.em('fala.conta', 60)
def _fala(E, pid, ouvinte, degrau, jeito):
    if not G.vale(E) or not ouvinte: return []
    L = tracos(E, pid, …)                                   # já filtrado pelo ouvinte: [(n, 'a capa limpa')]
    out = [x for x in (max(L, default=None), min(L, default=None)) if x]; out = [x for x in dict.fromkeys(out) if x[0]]      # o maior positivo e o menor negativo, um de cada
    base = sum(v for v, _ in (reinos._fala(E, pid, ouvinte, degrau, jeito) if reinos else []))      # reinos.py:400, o costume da 12: não o mude
    t = max(-3, min(3, sum(v for v, _ in out))); t = max(-4 - min(base, 0), min(4 - max(base, 0), t))
    …ajuste o último par para a soma dar t; nunca devolva um par com 0
```
`max` só se for positivo, `min` só se negativo. É pergunta (não grava). A capa esconde. Reino por `reinos.reino_de(E,lid)`; terra sem reino = Belogar. `tracos` nunca lê `eventos.jsonl`. O primeiro olhar: `viagem.chega`, com `marca.vs_olhar=(lid, assinatura da roupa)` para não repetir. `noticia.diz`: ponto `primeiro`: devolva texto só com a máscara (`n` guarda o `pid` e `vs_mascara` no ato; notícia velha: None). A guarda de portão não prende: isso é da 12.

## 3.6 Ordem e provas
Ordem: tabelas → `coro/coro_fora/_cala` → cortes, capa → coros que mudam a luta sem dado (terra, gelo, água, sal, podridão, vazio) → os de ação → os do dia → conjuntos → `DIZ` → medidas.
Provas: (1) forma, `g` existe em `ganchos.PONTOS`, chaves livres · (2) três peças: coro; com capa: sem coro e sem dobro; uma quebra na luta: cai na hora (cai sem `vs_q`) · (3) `casa-igual` conta 2; opostas; `dada`×3 sem defeito; trato 0,5 em todas: simples; dobro cobra UMA vez por pessoa e o defeito da matéria continua simples · (4) cada coro no duelo −1 a +5, na cena até +9 (vento, raio, som, vida, elo em 3×3), resposta em jogo < um terço; sombra, silêncio, mente, veneno −3 a +1; sem argumento, 5 coros por rodada de prova, `grade` os 24 · (5) pares de D9.6 ≤ +12 · (6) corte nunca protege mais que a peça inteira (6 cortes × 7 categorias × materiais); três cortes: −2 a −6 pontos; reforço não perde `corte` · (7) por cima não muda PV, fôlego nem Defesa · (8) `tracos`: um de cada sinal, −3..+3, com a 12 ±4, sobre as 13 linhas × 4 reinos; troca de roupa muda a porta · (9) peça comida sai num evento só, e não volta com `dur` · (10) coro sobrevive a `json`, com casas, contas e dívida · (11) aviso escrito ao vestir a 3ª, antes de qualquer cobrança, sem número nem nome da regra.

# 4. O QUE CADA PARTE ESPERA DAS OUTRAS
- **2 e 3 esperam da 1**: `nivel gasta peca fere firmeza_x custa_na_luta voz_diz usa_ef na_pele`, prontos e provados antes de qualquer linha delas (1.2). A 1 os entrega primeiro.
- **1 espera da 2**: `abre turno fecha VERBOS faz opcoes antes volta_ef dia_ef entrada_ef c_*`; da 3: o mesmo, mais `coberta conjunto coro aviso linhas_mesa linha`.
- **3 espera da 2**: `perigo` (Chão de Vidro, Bota de Feltro) e que `vs_mana` seja só dela. **2 espera da 3**: `coro_fora` (piora e peça dos passos), `CORTES` à mostra (`corte` em uso por `estado.pecas`, por cima por `marca.por_cima`).
- **Fora da área**: `f['arma_calada'] = [chave]` é o nome que se propõe à 5; `f['vs_corpo']['gole']` à 4; `passivas.do_corpo(p)` à 9.
- **Linhas a pedir ao integrador** (não as faça na cópia sem ele): magia.py:450 (sangue 1 não força) · reinos_leis.py:1722 (a capa por cima conta como capa) · o que as dúvidas 1 e 2 decidirem.

# 5. DÚVIDAS PARA O INTEGRADOR
1. Raio 2 da ferramenta ("um dado que abriu em 1 vale 10") pede um ponto entre o dado e a peça, que não existe. Sem ele: a parte Processo com `anula` e a página diz só isso.
2. Linha de Casa longe: desfazer a morte depois de gravada, ou só valer na luta dos dois. Enquanto não se decide: só na luta, e a página o diz.
3. Sangue 1 do foco sem forçar o lance: uma linha em magia.py:450.
4. A capa de légua conta como capa para a área 12 (reinos_leis.py:1722)?
5. `[g]` da armadura pela metade (1.2): confirmar depois da prova 10.
