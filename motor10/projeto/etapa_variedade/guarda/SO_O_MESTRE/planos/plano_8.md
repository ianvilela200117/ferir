# PLANO DA ÁREA 8, HABILIDADES ATIVAS (para dois programadores)

Cópia de trabalho: `/tmp/claude-0/s/862519917718/scratchpad/wt/a08/motor10` (`M/`). O desenho é `M/projeto/etapa_variedade/areas/08_ativas.md` (`D §n`); não o repito. As linhas citadas são as desta cópia; em `luta.py`, `oficio.py` e `estado.py` procure pelo texto, não pelo número.
Os dicts de D §3, §4, §5, §9 e §10 entram copiados em `tabelas_ativas.py` (LUTAR, ERRO, VERBO, PAGA, PRECO, ATR, RESPOSTA, QUEM) e `tabelas_ativas_mundo.py` (FORJAR, COLETAR, VIAJAR, FALAR, DEIXAS). Os textos de tela saem de lá; a prova só mexe nos números.

## 0. O QUE FOI MEDIDO E CONFERIDO ANTES (muda o que se promete)
- **Protótipo da conta** (`/tmp/claude-0/s/862519917718/scratchpad/a08_plano/prot.py`, `r2.py`, `r3.py`; molde, não código): 3 contra 3, nível 50, quem conta é o da frente, n = 120 a 250 (erro de ±3 a ±4,5 pontos: serve de rumo, não de nota).
  - Se a conta morre quando sobram menos de 3 em pé: chega ao três em 25 a 36%. **Abrindo só com 3 em pé e seguindo com quantos sobrarem (como D manda: "vale a metade"): 46%.** Está na meta de 40 a 65. Use esta.
  - Conta que não dá nada: 45% de vitória contra 49 sem ela. **O preço das três ações é de uns 4 a 5 pontos**, e o prêmio do Adepto (+3 e 16%) só o devolve (49%). Contra quem se guarda, sem o Bater no Dois, perde. Logo: a metade sozinha dá perto de 0, e quem paga o par é `bate_dois`. Se faltar força, suba `dano`, não `acerto` (o teto de +8 do acerto corta).
- **A luta dura 5 rodadas em grupo e 2 a 5 em duelo.** Prazo de 3 rodadas quase nunca vence.
- **Tempo:** duelo ~7 ms; 3 contra 3 ~80 a 150 ms; 5 contra 5 ~160 a 200 ms (máquina dividida). Os "4.000 por ponto" de D §15.2 **não cabem em 60 s** em grupo: na prova curta, 60 a 150 lutas por cena com a mesma semente nos dois lados e folga de ±10; a medida séria vai em `provas_ativas.py longa` (segundo plano, resultado em arquivo no seu rascunho, colado no relatório).
- **Já feito pelo integrador, não refazer:** `'ativas'` em `ganchos.MODULOS` (l.41) e `tabelas_mundo.MODULOS` (l.177); `corda` em `BENS` e `BENS_VAR`; origem `criada` (`Cr`, teto 3); `f['var_mais']` / `f['var_deve']` (`luta._turno`); `f['atv_fora']` (`luta._decide`: não apanha a arma que está num corpo); `c['un_d']` relido em `oficio.valor`. Só a vaga da 9 falta (§3.2).
- Pontos que **não** existem: `encomenda.serve`, `feira.dia`, `luta.reage`, `luta.surpresa`, fim de turno. Não peça nenhum: há saída para todos abaixo.

## 1. REGRAS QUE VALEM PARA AS DUAS PARTES
1. **Só `ativas` usa `@G.em`.** `ativas_mundo` exporta `p_ponto(...)` e `ativas` o chama (§2.2). `ativas_mundo` importa `ativas` por `_A()` dentro da função (no topo fecha círculo). O mesmo com `luta`, `oficio`, `estado`, `caca`.
2. Ponto com `S` só fala com `S['var']`; com `E`, com o marco. **`ficha.peca`, `vagas` e `passiva` falam também no mundo velho e com `E` None:** saia calado se não há `peca/IID`, `fora` ou `marca.ativas`. `virada, mesa, voce, so_mestre, retomar` começam por `if not G.vale(E): return` (ou `return []`).
3. **Dado.** Na luta só `luta.D`, só dentro do `if` de quem tem a coisa e a está usando. No mundo: `teste.rola` (o dado do jogador), `estado.sorte(E,'ativas|...')` ou `sorte_fixa`. Nunca `random`. Nunca um dado a mais em fluxo antigo: a luta sem ninguém da área tem de ser igual dado por dado.
4. **Pergunta não escreve:** `luta.fixo, barra, recusa, passo, opcoes, linha, lugar, ato, firmeza, pilha, dano, protecao`. Nelas leia `(f.get('atv') or {})`; nada de `atv(f)`, `diz`, dado. A tela joga a luta numa cópia (`leitura._copia`): nada em variável de módulo.
5. `S` é JSON: listas e texto; guarde o NOME do lutador e a chave da peça, nunca o objeto; chave de dict sempre texto.
6. `luta.caiu` corre ANTES do `luta.golpeou` do golpe que mata; no `golpeou`, `e` pode já estar caído. Quem entra no meio (`luta._entra`) não passou em `luta.abre`: tudo nasce preguiçoso.
7. **`luta.recusa` e as recusas da ordem:** `sys.exit(frase)` antes do dado, sem dizer o que ele não sabe (`_nome_visto`, §3.1). A palavra que não é daqui devolve None.
8. **Golpe fora do motor:** `armas_var.bate(S,a,e,w,livre='o dois')` (paga fôlego e recarga; None se errou ou não pôde). **Dano sem golpe:** `efeitos_var.solta(S,f,e,d,txt)` (teto de 3/4 do PV, 1/3 em chefe). `G(a,e) = armas_var.G_(a,e)`. Estado só por `reacoes.poe/tira`. `aberto`: o campo de hoje, `e['aberto'] = S['r']`.
9. **Campo recusado:** pessoa só leva `marca.X` e os campos de `estado.CAMPOS`; peça que já nasceu só muda por `['mundo','oculto','peca/IID.campo','poe',v]` (`materiais.pe`); obra: `['obra', oid, 'atv', 'poe', {...}]` é livre, `materia` só com bens que existem, `quem` e `tipo` nunca mudam. `None` apaga.
10. **`marca.ativas` se grava inteira.** Dois `poe` dela no mesmo evento: o segundo apaga o primeiro. Um gesto pega `a = A.minha(p)` (cópia funda), mexe nela, e grava **uma vez** (§2.1). `forja_alta.acende_ef(..., ja=ef)` e `forja_saga` também escrevem ali (`brasa`): preserve toda chave que não conhece, e passe `ja=ef` a eles.
11. **Mundo gravado:** o comando faz `E = estado.carrega(); G.carrega()`, `G.vale(E)` ou `sys.exit`, `estado.sem_luta(E)`, `G.primeiro('ato.tranca', E)`, e só no fim `estado.grava(E); print(t)`. Molde: `feras.main` (l.1640). Rodapé: `if __name__ == '__main__': __import__('ativas').main()`. Evento com luta aberta e evento da `virada` com marca de habilidade são recusados: na virada, nada de `CT.usou`.
12. **Quem não tem nome:** loja, bando e vizinho anônimo não estão em `E['gente']`. Tudo que pede `ouvinte`, `dono` ou `memoria` confere antes; `fala.conta` e `fala.depois` chegam com `ouvinte=None` na loja.
13. Matéria na tela: `estado.nome_bem(bem, p)` e `materiais_mundo._tela(E,k,p)`; veio que ele não conhece: `materiais_mundo._sinal(k)`. Essência que ele não conhece: "?".
14. Página do caderno: `caderno.aprende(E,pid,'hab/K',texto)`; sem ponto final na chave; `hab/mao@PID`, `hab/resp@K`.
15. Texto de evento o jogador lê. O que é do Mestre começa por `(segredo do Mestre)` e não traz conteúdo; os nomes de D-SO_O_MESTRE §1 só em `tabelas_segredo.ATIVAS['fixas']` (o dict vazio está na l.128).
16. Medida velha: não confie em número de D §15 nem em nota de outra área; compare **com e sem** na mesma semente, no mesmo processo.
17. `estado.da_etapa_registra(E)` toda vez que a prova troca de mundo em memória; senão as 40 (e as criadas de outro mundo) ficam no catálogo errado.

## 2. O CONTRATO ENTRE AS PARTES
### 2.1 O que `ativas.py` (parte 1) publica primeiro: o esqueleto
Entregue isto antes do resto; a parte 2 começa por ele, e até lá trabalha com cópia do trecho.
```python
def _mod(nome)                                  # importação protegida: copie de feras.py (só cala ModuleNotFoundError daquele nome)
def leva(p) -> int                              # min(7, 3 + min(nivel,100)//25)
def grau(E, p, k) -> int|None                   # p['habilidades'][k]['grau']; de quem não é o jogador e não tem registro: da_gente(E, pid).get(k)
def pronta(p, k) -> bool                        # de golpe: sempre; `fora`: k em marca.ativas.pronta
def num(k, campo, g) -> int                     # H.num(k, campo, g)
def minha(p) -> dict                            # deepcopy(marca.ativas or {}); nunca devolve o objeto do mundo
def grava_ef(pid, a) -> [efeito]                # [['pessoa', pid, 'marca.ativas', 'poe', limpa(a)]]; limpa tira lista e dict vazios
def tem_deixa(E, a, t, onde=None, alvo=None) -> dict|None      # na cabeça; vencida não conta (d['ate'] é estado.agora em BLOCOS, para todas)
def poe_deixa(E, a, t, onde, alvo, ate)         # escreve em `a`; a 4ª apaga a mais velha (índice 0)
def gasta_deixa(a, d)                           # tira de `a`
def no_chao(E, lid, t, alvo=None) -> (chave, dict)|None        # mundo.oculto['ativas/chao']; chave 'LID@t@ALVO'
def chao_ef(E, muda={chave: dict|None}, ja=()) -> [efeito]     # regrava o dict inteiro (até 40: sai o de menor `ate`); ja: compõe com o do mesmo evento
def da_gente(E, pid) -> {k: grau}               # pura
def viu(E, pid, k, o='faz'|'defeito'|'resposta'|'se_ve') -> [efeito]    # a página hab/K, cumulativa; [] se já sabia
def sofreu(E, pid, k, a, de=None)               # soma em `a['sofreu']`, uma por dia por k
def conta_g(E, pid, k, alvo, op) / usa(...)     # o motor do gesto (§2.3)
def gasta_blocos(E, pid, n, esforco, texto, uso) -> (ok, linhas)       # §2.3
def essencia_em_uso(E, p, ess) -> nome|None     # peça em uso com a essência OPOSTA (D §7: contra +4)
```
A chave do chão leva o tipo (`LID@ceva@lobo`): a de D (`LID@ALVO`) faria ceva e tapado do mesmo alvo se apagarem.

### 2.2 O despacho
```python
def _os_dois(ponto): return [fn for m in (sys.modules[__name__], _mod('ativas_mundo')) if m and (fn := getattr(m, 'p_' + ponto, None))]
```
Um só `@G.em` por ponto, que junta pela regra dele. Colunas: quem responde o quê. **Dois nunca penduram a mesma resposta.**

| ponto (ordem) | parte 1, `ativas` | parte 2, `ativas_mundo` |
|---|---|---|
| `luta.ordem` (29) | as 12 de lutar, `avisa`, `corta`, `rebite` | `têmpera`, `panela` |
| `luta.opcoes`, `luta.acao`, `luta.linha`, `luta.ato`, `luta.esconde` (50) | as dela | as dela |
| `luta.decide` (30) | cobra, depois prepara; urso tira o ferro | a crua do rival bebe |
| `luta.turno` (45), `luta.fecha_rodada` (45) | conta, dois, canta, ferro, `quente` | `aberto` da têmpera |
| `luta.golpeou`, `errou`, `pisou`, `lancou`, `feiticou`, `caiu` (45) | tudo o que é da luta | feitiço que caiu no dono da crua (`feiticou`), alvo da crua morto (`caiu`) |
| `luta.fixo`, `luta.pilha`, `luta.dano` (45) | três, dois, onde quebra, mal lido, Eu Disse | crua −10% (`dano`), `contra` (`dano` e `feitico`) |
| `luta.feitico`, `luta.protecao` (45) | Eu Disse lança | crua; `contra` |
| `ficha.gente` (60) | `F['atv_tem']`, `F['atv_balde']` | `F['atv_panela']`, `F['atv_crua']` |
| `ficha.peca` (60) | `w['feito_por']` | `w['atv_contra']`, `w['atv_crua']` |
| `luta.volta`, `luta.depois` (45) | balde, corda, arma ida, durabilidade, marcas | brasa, a crua sorteia |
| `obra.*`, `peca.mostra` (58) | faísca na obra (`valor`: −3 na Técnica; `fechou`) | tudo o mais |
| `coleta.*`, `ermo.*`, `viagem.*`, `noticia.diz`, `passiva`, `bloco` | verbos das criadas (`viagem.encontro`, ordem 80) | tudo o mais (ordem 60) |
| `fala.conta`, `fala.depois` (65) | faísca | tudo o mais; teto de +6 da área |
| `vagas` | §3.2 | |
| `heranca`, `morte` | herança | testemunha morta, bicho vivo |
| `virada`, `mesa`, `voce`, `retomar`, `so_mestre` | junta as duas; escreve | `vira(E)`, `mesa_(E)`, `voce_(E,p)` |

`forja_alta` fecha a soma do Processo no 90 e a base no 1; ficamos no 58, com tudo na Matéria e na Técnica. `obra.nasce`: 58 é depois de matéria (40), chefe (45), núcleo (50) e antes de forja_alta (90).

### 2.3 O motor do gesto (parte 1) e o registro da parte 2
A parte 2 entrega `GESTOS = {k: (conta, faz)}` para as 26 que são gesto de fora (as 6 de forjar sem ordem de luta mais `leva_brasa`, 8, 6, 6; `poe_obra` e `testemunha` incluídas) e nada mais. `ativas.usa`:
```python
def usa(E, pid, k, ws, op, vai):
    p = E['gente'][pid]; g = grau(E, p, k); a = minha(p); h = H.HABILIDADES[k]
    if g is None: sys.exit(NAO_SABE)                       # a MESMA frase para chave que não existe e para a que ele não tem: não confirma que existe
    if not pronta(p, k): sys.exit(...)                     # "está guardada: troca-se ao dormir em casa"
    if (a.get('dia') or {}).get(k) == dia(E) and not h.get('sem_dia'): sys.exit(...)
    conta, faz = _GESTOS()[k]
    c = conta(E, pid, g, ws, op, a)                        # PURA. dict(alvo, onde, atr|None, contra, mais, parcelas=[(nome,n)], blocos, esforco, uso, gasta=[efeitos], linhas=[...], dureza) ou dict(nao='porquê')
    if c.get('nao'): sys.exit(c['nao'][:1].upper() + c['nao'][1:] + '. Nada mudou.')
    if (x := essencia_em_uso(E, p, h['ess'])) and c.get('atr'): c['contra'] += 4; c['parcelas'].append((f'{x} puxa para o outro lado', -4))
    if not vai: return tela(E, p, k, c)                    # chance por T.chance_teste(c['contra'] - c['mais'] - T.bonus(at) - corpo.pena(...), at): a mesma do dado
    ok, L = gasta_blocos(E, pid, c['blocos'], ...)         # o custo de matéria (c['gasta']) sai no evento do gesto; os blocos, antes
    if not ok: return '\n'.join(L)                         # caiu, morreu, luta abriu: o gesto não se faz e nada mais se gasta
    r = teste.rola(E, h['nome'], c['atr'], c['contra'], mais=c['mais'], quem=pid, oculto=k in ('le_agua','diz_errado','segue_cava')) if c.get('atr') else None
    feia = bool(r) and not r['passou'] and (r['contra'] - r['total'] >= 10 or sum(d[0] == 1 for d in r['dados'][:2]) == 2)
    a = minha(E['gente'][pid]); a.setdefault('dia', {})[k] = dia(E)      # RELER depois dos blocos: a brasa e a deixa podem ter mudado neles
    ef, linhas = faz(E, pid, g, c, r, feia, a)             # mexe em `a`; não aplica evento, salvo o que diz §4
    estado.aplica(E, 'habilidade', c['gasta'] + ef + grava_ef(pid, a) + viu(...), onde=estado.onde(E, pid), quem=[pid] + [q for q in c.get('quem', ()) if q in E['gente']], texto=c['texto'])
    if r: CT.usou(E, pid, k, chance, r['passou'], c['como'], onde=...)   # marca e subida; aplica evento próprio: por último
```
- **`oculto=True`:** o texto do evento, a tela e a `linhas` de falha feia são os do acerto. Não chame `CT.usou` com "falhou" visível nem `viu(...,'defeito')` nesse caso.
- `mais = talento.mao_no(p, cam) + (g se a linha diz "g soma")`; `contra` não passa por `T.cd`.
- `gasta_blocos`: em saída aberta (`s = caca.saida(p)`): `s['fase'] == 'procura'` e `s['restam'] >= n`, senão recusa; `ato.passa(E,pid,n,'coletar',esforco=...,com=s['com'],uso='coleta')`, e depois `caca._marca(E,pid,dict(caca.saida(p), restam=s['restam']-n), texto, tipo='coletar')` (molde: `feras.procura_toca`). Na estrada (`marca.viagem`, fase `anda`): `ato.passa` ali mesmo. Fora disso: `ato.passa(...,'servico')`. Ermo sem saída aberta não se alcança: "é lá que se faz: `caca.py sair`".
- **Encontro que o gesto chama** (`bate_escuta`, `ceva` feia, `tira_vivo` feia, `espera_curva` com bicho): **depois** do evento do gesto, `R = caca._encontro(E, pid, dict(especie, n, viu='bicho'|'caçador', margem=0, escuro=...), L)`; "a luta abre colado": em seguida `caca.atacar(E, pid, 'colado')` se `'colado' in caca.posicao(enc)[0]`. `n` nunca acima de `caca.bichos_de(E,lid)[especie]`; sem bicho nenhum, a linha diz que o mato se calou.

### 2.4 Campos, donos e prazos
| Campo | Dono | Prazo |
|---|---|---|
| `habilidades.K.fora` | gravador (§3.2) | sempre |
| `marca.ativas.{deixa,dia,pronta,sofreu,criadas,faisca,balde,quer}` | 1 | deixa: `ate`; `dia` limpa o que passou de 91 dias; faísca 60; balde até usar |
| `marca.ativas.{dito,paginas,usou_em}` | 2 | `paginas.mao` 182 dias depois de saberem; `usou_em` (`{K@PID ou K@LID: dia}`: uma por pessoa, estação) limpa em 91 |
| `marca.ativas.brasa` | 2, a 4 também escreve | `ate`; come carvão |
| `mundo.oculto['ativas/chao']`, `['ativas/tosa']` | 2 | `ate`; 28 dias |
| `mundo.oculto['ativas/volta']` = lista `{quem,tipo,dia,...}` (paga do mato, notícia paga, levanta e vai, homem da estrada falsa) | 2 | cumpre na virada do dia e sai |
| `mundo.oculto['ativas/vista']` = `{K criada: {n, copia, costume:[reino]}}` | 1 | fica |
| `mundo.oculto['peca/IID'].{crua,contra,bebeu}` | 2 | crua `ate`; os outros ficam |
| `peca/IID.usou` | a 5 lê, 1 escreve | dia |
| `o['atv']` = `{ouviu:[[parte,n]], esfria:parte, sobra, cresce, crua, contra, brasa}` | 2 | a obra |
| estrada `marcos={de,dia}` | 2 (`['lugar', est, 'marcos', 'poe', ...]`) | até arrancarem |
| `f['atv']`, `S['atv']`, `F['atv_*']` | 1 (menos `crua`, `panela`, `contra`: 2) | a luta |
| `mundo.oculto['oficina/quebra_ano']` | 2 e a 16 | o ano |

Confira `estado.valida(E) == []` depois de cada campo novo: `lugar.marcos` e `obra.atv` são livres no gravador de hoje, `pessoa.X` fora de `marca` não é.

## 3. PARTE 1: `ativas.py`, `tabelas_ativas.py`, `provas_ativas.py`
### 3.1 Registro das 40 (`registra(E)`)
**Decisão: entram por `registra(E)`, não pelo fim de `tabelas_habilidades`** (a regra do quadro, `ganchos.py` l.20; e sem marco o catálogo, a HB17 e a HB18 velhas ficam iguais). Molde: `evolui.poe/tira/registra` (l.848 a 885). Para cada k das 40 e das criadas do mundo:
```python
H.HABILIDADES[k] = dict(nome=.., campo=.., tipo='ativa', ritmo=.., custo=.., caminho=cam, teto=.., origens=(...), armas=.., ordem=.., g=G_DICT, medido=None, mede='m', cena=.., faz=.., atv=True, fora=bool)
HB.NOMES[k] = nome; H.APELIDOS[liso(nome sem artigo)] = k
```
- `H.num` lê `h['g'][campo][grau]`: a `g` que no desenho é tupla vira `g=dict(g=(...))`. `nome` leva artigo ("o Balde", "a Corda", "o Contar até Três").
- **Não** pôr em `H.LUTA, H.DE_LUTA, H.ACESAS, H.DECLARADAS, H.ARTES, HB.ARTES_*`: são fotografias e listas sorteadas; o motor passaria a executá-las.
- `H.TC.DIZ.setdefault(campo, (texto, unidade))` para todo nome de campo novo (`corta, volta, casas, rodadas, dur, teste, cada, sobra, max`), senão a tela da subida estoura.
- Tira o que não é deste mundo: `for k in [k for k,h in H.HABILIDADES.items() if h.get('atv') and k not in quer]`. `registra` corre mais de uma vez e com `G.BANCO` (mundo vazio): `(E.get('gente') or {})`.
- `origens` das portas: mestre `Me`; feito, sofrer, quase `E`; herança `Lg`; livro `Lv`; criada `Cr` e `Me`. 
- `mestres.antigas()` (`mestres.py` l.15) enumera tudo que tem `Me`: acrescente `and not h.get('atv')  # (variedade)`. Os outros que enumeram o catálogo (`habilidade.ver` l.2082, `evolui.nome_ruim`, `duelo.py` l.275 e 608) ficam como estão; `habilidade.ver` mostraria as 40 a quem não as viu: se a prova V3 (§6) acusar, a mesma linha ali.
- `tem_golpe(f, k)`: `(f.get('hab') or {}).get(k)`, senão `(f.get('atv_tem') or {}).get(k)`. **Nunca escreva `f['hab']` de quem não o tem:** liga `S['hab']` e muda a luta.

### 3.2 As duas vagas (o que falta fora da área, três linhas marcadas `# (variedade)`)
1. `estado._pessoa_hab`, na recusa por vaga (`if kind != 'classe' and _arv.habs_ocupam(p) >= _arv.vagas(p)`): acrescentar `and not H.HABILIDADES[k].get('fora')`.
2. Logo depois de `if kind == 'classe': reg['classe'] = True`: `if H.HABILIDADES[k].get('fora'): reg['fora'] = True`. O registro é montado ali campo por campo: `fora` mandado no efeito se perde.
3. `mestres.antigas` (acima).
A conta que pula `fora` é da 9 (`arvore.habs_ocupam` l.72, `habilidade.vagas_usadas` l.1526). Até ela chegar, este calço, que se cala sozinho:
```python
_SONDA = {'habilidades': {'x': {'fora': True}}}
def p_vagas(p, passiva):
    import arvore
    if passiva or arvore.habs_ocupam(_SONDA) == 0: return 0                       # a 9 já pula
    return sum(1 for r in (p.get('habilidades') or {}).values() if isinstance(r, dict) and r.get('fora') and not r.get('classe'))
```
`leva A,B,C`: só com `fora`, no máximo `leva(p)`, guarda o pedido em `a['quer']`; vale no `p_bloco` com `dorme == 'cama'` (cama paga, ou a casa: `porta.lar(E, pid)`; no chão, não). A nova entra em `pronta` se há vaga.
**Ganhar** uma: `['pessoa', pid, 'habilidade', 'aprende', dict(chave=k, origem='estalo'|'mestre:PID'|'legado:PID'|'livro:IID'|'criada')]`. De golpe com as vagas cheias: recusa antes dos blocos, com a frase de hoje.

### 3.3 LUTAR
**Normalizar a ordem:** `t = magia._sem_acento(txt.lower())`; tire `chamar `, a postura e ` quebra` do fim; separe ` em `. O alvo: `L.por_nome`. `cobranca`, `tempera` chegam com ou sem acento.
**Pôr a ordem:** `S['ordens'][f['nome']] = dict(acao='var', ac=['atv', k, ALVO, extra], diz=...)`. Posta pelo jogador, o motor guarda a de antes; **posta por `luta.turno` (a conta), copie à mão a `era`** em `antes`, como `elementos_var` faz, ou a ordem do jogador some. `extra` é texto ou None. Ordem de 0 ações devolve o texto e **não toca** em `S['ordens']`: escreve `atv(f)` (isto não é tela: a ordem é ato).
**Ação que já não cabe** (o alvo caiu): `armas_var._volta_acao(S, f, txt)`; duas recusas no turno viram espera.
**Marcas:** `HB._usa(f, k)` ao cumprir; a volta da luta faz o resto (`HB.volta`), só para quem tem o registro.

**A CONTA: uma por lado, `S['atv']['conta'] = {'A': c, 'B': c}`; o mesmo para `tres`.**
```python
c = {'de': NOME, 'lado': 'A', 'n': 1, 'r': S['r'], 'g': grau, 'dois': None, 'guarda': [nomes]}      # n: 1, 2, 3
tres = {'lado', 'de', 't': turnos_n de quem contou ao dizer TRÊS, 'g', 'meia': bool, 'gastou': [nomes]}    # S['atv']['tres']
```
- Abre: ordem ou robô, com **3 em pé no lado** (ele e 2). Segue com quantos sobrarem; `meia` se no TRÊS há menos de 2 aliados em pé.
- `turno` de quem conta, com `c['r'] == S['r']-1`: repõe a ordem `['atv','conta_tres',None,None]`. A ação `conta` faz `n += 1; r = S['r']`. O TRÊS guarda `tres[lado]` e apaga `conta[lado]`.
- Perde-se: em `caiu`, `pisou` (de quem conta, por querer ou não), `golpeou` que o derrubou, `EV.esta(S, f, 'calado')` (EV = `estados_var`, EF = `efeitos_var`, RE = `reacoes`, A5 = `armas_var`); e em `fecha_rodada`, se `c['r'] < S['r']`. Uma função só: `_perde_conta(S, porque)`.
- `tres` vale do TRÊS até o começo do turno seguinte de quem contou (`turno`: `f['nome'] == tres['de'] and f['turnos_n'] > tres['t']` apaga). Quem é do lado, a até 5 casas, e não está em `gastou`: +acerto (`fixo`), +dano% (`pilha`), e gasta em `golpeou` E em `errou`. "O alvo não reage": em `luta.dado` (é ato, não pergunta: só corre no golpe de verdade), quando o golpe é dos que valem o três, `e['reac'] = 0`, e devolva `j` como veio. Fica 0 até o próximo turno dele.
- Quem se guarda (`c['guarda']`, sorteado **uma vez** quando a conta chega ao DOIS, com `luta.D`, só do lado contrário): índole `couro_velho`, `cao`, `conta_certa` (`(f.get('indole') or {})`, da 11) sempre; resto da gente 6 em 10; bicho e fúria nunca; o jogador e os seus nunca (quem decide é ele). Efeito: +2 defesa e −2 acerto em `fixo`, do DOIS até o três cair ou a conta se perder.
- Conta de B: na ação que faz n=2, `L._para(S, X, 'bate o pé: dois')`, com X = o primeiro `controla` em pé do lado A. **Sempre, em todo DOIS.** `_para` só fala por quem é de A. No UM não pára (só aparece no quadro): duas paradas por conta arrastam.
**BATER NO DOIS.** Ordem de graça `chamar dois em NOME`, aceita só com uma conta (de qualquer lado) em n==2: escreve `c['dois'] = dict(de, alvo, com=[avisados])`. Os golpes saem no **próximo `luta.turno`, seja de quem for** (`p_turno`, primeira coisa), nunca dentro da ordem nem de pergunta: apaga aquela conta (a do lado em que o DOIS foi dito) antes de bater (senão o golpe reentra), põe `atv['bate_d']=S['r']` em quem bate, `e['aberto']=S['r']` no alvo escolhido, e `armas_var.bate` para ele e até 2 avisados com alvo ao alcance. Paga o fôlego 2 de quem ordenou. O alvo aberto sai de `c['guarda']`.
  O robô: em `decide` não dá (não é o turno dele); quem tem `bate_dois` e vê o DOIS contrário arma `c['dois']` no `turno` de qualquer um, se `(f['atv'].get('usos') or {}).get('bate_dois') is None`.
  `avisa`: só na rodada 1; `S['atv']['avisados'][de] = [até 2 nomes]`.
**CANTAR.** `atv(e)['cantado'] = dict(por, qual, t, fez=[])`, com `t = e['turnos_n'] + 1` (o próximo turno dele). **Se a leitura já mostra ao jogador a intenção desse turno, canta-se o seguinte: `+ 2`.** O número é o do turno dele, não o da rodada. Durante o turno `t`: `golpeou`/`errou` de `e` → 'bate'; `pisou` com `S.get('anda') == e['nome']` → 'anda'; `lancou`, frasco ou arma de distância → 'lança'. **Golpe de reação não conta:** confira `S['atv'].get('vez') == e['nome']` (escrito em `turno`). Julga-se no primeiro acontecimento que bate; o erro, e o 'guarda', no `turno` seguinte de qualquer um ou no `fecha_rodada`, o que vier antes. Leitura: `atv(f)['leu'] = {NOME: n}`, morre se `e` troca de arma (compare `L.arma_de(S,e)['item']` guardado). Errou: `atv(e)['mal_lido'] = f['nome']`, +3 no próximo golpe dele em `f`.
  5 ou mais iguais (mesmo `molde`/espécie): recusa. `confuso` e bicho enfurecido: erro certo.
**EU DISSE** corta em `luta.dano`, que é **pergunta**: ali só se lê (`atv(f)['disse']` armado, leitura > 0, `f['reac'] > 0`, e `qual == 'bate'` cantado e batendo). Quem gasta a leitura e a reação e devolve `volta%` é o `golpeou` seguinte, pela mesma condição (função pura `_diz_vale(S, f, e)` usada nos dois). Lança: idem em `feitico`/`feiticou`. Anda: `pisou` devolve True quando a casa nova encosta em `f`. Guarda: `fixo` tira a guarda contra o seu próximo golpe (+2 seu).
**CORDA.** `S['atv']['corda'] = [[A, B, g]]` (três: `[[A, B, C, g]]`). `pisou` (algum): inimigo que passa de fora para dentro do intervalo aberto entre os dois: True, uma vez por rodada por pessoa; membro que se afastaria além de g: puxa o outro uma casa (`habilidade._desliza(S, f, dx, casas)`, se `habilidade._move(S, a, e)`, que só diz se ele pode ser movido) ou True. Raio: `feiticou` com elemento raio em um: metade em outro por `solta`, com a guarda `S['atv']['raio_c']` para não voltar. `recolhe`: `f2['x']` = casa ao lado de `f`, **uma** chamada de `G.avisa('luta.pisou', S, f2, de)` no fim, sem golpe livre; varre os que estavam entre (Agilidade contra Força, `luta.D`). `corta`: de todos, `D.d(20)+acerto >= 12`, colado a uma casa da linha.
  Gasta 1 `corda` só se foi cortada (`p_volta` de quem a levou). Pede `carga.corda >= 1`: em `ficha.gente`, `F['atv_corda']`.
**TÊMPERA.** `quente`: `atv(e)['quente'] = S['r']`, anotado em três lugares: `feiticou` (elemento fogo), `golpeou` (se `EV._fogo(e)`: `queimando` ou filete de fogo) e `fecha_rodada` (quem ainda arde). **`reacoes.poe(...,'encharcado')` apaga o fogo:** o balde anota `quente` ANTES de molhar, se ardia. O balde não chama `toca`. ÓLEO: `atv(e)['oleo']=1`; o próximo fogo ganha +1 rodada no filete.
```python
def _choque(S, f, e):                                  # ação de 2: f['var_mais'] = 1
    if not (S['r'] - atv0(e).get('quente', -9) <= 2 and EV.esta(S, e, 'encharcado')): return A5._volta_acao(S, f, ...)
    RE.tira(S, e, 'encharcado')                         # ANTES do golpe: nenhuma reação o gasta
    atv(f)['golpe'] = dict(k='choque_tempera', em=e['nome'], g=g)      # pilha e golpeou o leem; apague depois do bate, acerte ou erre
    A5.bate(S, f, e, L.arma_de(S, f), livre='o choque'); atv(f).pop('golpe', None)
```
  `golpeou` com `golpe.k == choque`: `EV.racha(S, e, parte, 3)` e `S['itens'][iid]['dur'][0] -= g%` do máximo, no fim da luta (`atv['dur']`), por `p_volta` do **dono da peça** (só peça que está no Livro). O alvo em `golpeou` pode ser outro (guarda): use o `e` do ponto. O mesmo molde `atv(f)['golpe']` serve a `deixa_ferro`, `sei_onde` e `cobra_junto`.
**FERRO.** Só um por corpo: recuse se `e.get('ferro')` ou `e` já tem dentes, bico ou haste. Ao ferir (`dano > 0`, `e` em pé, arma do Livro de `f`, não martelo): `e['ferro'] = dict(de=f['nome'], iid=w['item'], area='ativas')`, `f['sem_arma']=True`, `f['atv_fora']=True`. Não use `armas_var._ferro`: a de lá deixa `livrar` soltar sem o preço. **`livrar`** é palavra da 5, que só trata o `preso_ferro` dela: capture-a em `p_ordem` (29, antes do 30) **só se** `(f.get('ferro') or {}).get('area') == 'ativas'`, e no robô idem (`decide`, 30). Preço 15% de G do dono do ferro, por `solta`; a arma fica com quem tirou (`atv['fica'] = iid`).
  `lento` renovado no `turno` de `e`; `pesado` g rodadas, uma vez. Arrancar: `solta` com dano% de G do dono do ferro, `sangue` 2, tira os dois estados.
  Fim da luta: `e` caiu ou o campo é dos seus: a arma volta (nada a fazer: ela é do Livro e tem dono). `e` fugiu ou saiu com ela: `p_volta` de `f`, `['item', iid, 'dono', 'poe', id de e]` se ele tem nome; senão `['item', iid, 'dono', 'poe', None]`, `['item', iid, 'onde', 'poe', LID]` (o ermo ou a estrada da luta) **sem** `solto`, que a deixaria no chão para qualquer um, e `materiais.pe(iid, 'levou', {de, onde, dia})`: é o fio para achá-la. Os três no evento da luta, nesta ordem, e só se `ja` ainda não mexeu no dono.
**MAL.** `toma_mal`: `ESTADO` por nome de tela; mova só a linha do estado (`q = e['rx'][k]`; prazo que falta = `q[0] - e['turnos_n']`): `RE.tira(S, e, k)` e `RE.poe(S, f, k, falta, f['nome'])`; filete: tire de um e `L._filete` no outro. Molde: `efeitos_var._passa_agua` (l.651). `poe` devolve False se o corpo é imune: então o mal volta ao dono.
**COBRAR TUDO.** Conta de estados **antes** do golpe: na ação, tire `lista = EF.males(S, e)` (chaves de `rx` ruins, `est` ruins, fogo, sangue, veneno; sem o `lento` nem o `pesado` do ferro) e guarde em `atv(f)['golpe']['tinha']`. No `golpeou`: `n = min(3, len(tinha))`, chefe `n/3`; `RE.tira(S, e, 'ruim')` e `solta(S, f, e, n*cada%*G)`. `G_` ali já pode ser o golpe de agora: guarde o G na ação também.
**EU SEI ONDE QUEBRA (`rebite`).** Precisa de `hab/mao@FEITO_POR` no caderno; em `ficha.gente` leve `F['atv_maos'] = [pids]` (na luta não há `E`). Alvo: `S['itens'][pc['item']]['feito_por']`. O `'onde'` texto de D estoura a área 5, que lê `S['martelada'][iid]` como `[que, vezes, rodada]`; e lá qualquer entrada pune a ARMA (`_fixo`) e `vezes >= 2` desliga o ESCUDO (`guarda`). Por isso:
  - armadura: `S.setdefault('martelada', {})[iid] = ['onde', 2, -1]` (Malhar depois só come durabilidade: fechado); recuse se já há entrada;
  - escudo e arma: só marca nossa, `S['atv']['onde'][iid] = S['r']`, e a recusa vale contra as duas marcas. Malhar depois ainda cabe ali, como primeira vez. O `peca/IID.usou` destas quem escreve é a nossa `p_volta` (a da 5 só vê a dela), só para peça cujo dono é o `pid` da vez.
  No golpe: `dano` ×0,5, `fixo` +acerto; armadura e escudo `racha` 2; arma: `w['dado']` desce um degrau (na cópia da luta, uma vez).
**O robô** (`p_decide`, só quem não tem ordem): (1) cobra: ferro arrancável colado, `choque` possível, 2 estados e `cobra_junto`; (2) prepara, só se há aliado em pé com o par: conta, balde, ferro; (3) None. Nenhum dado aqui: "tem ou não tem" vem de `atv_tem`, sorteado em `ficha.gente` com `sorte_fixa(E, f'ativa|{dia}|{lugar}|{nome}')`. "No máximo 2 por bando": `ficha.gente` só vê um; corte em `abre` (fica com os 2 primeiros por ordem de nome) sem dado. A companheira (`controla` falso, com registro) usa o que sabe pelo mesmo caminho.
**Esconde e ato:** a intenção `('atv', ...)` do inimigo aparece como o gesto de `se_ve` (`luta.ato`); o nome da habilidade nunca. Em `esconde`, apague da cópia `cantado.qual` do inimigo, `dois`, `avisados` do outro lado, `atv_tem`.
**Opções:** até 2, só o que sai AGORA, mais a que falta metade (`pode=False, porque='falta: ele estar quente'`) só se ele sabe a habilidade.

### 3.4 Portas
- `da_gente(E,pid)`: sem memória nenhuma (a conta é barata, e chave por `id(E)` já enganou outra área). Mão 4: `sorte_fixa(E, f'ativas|gente|{pid}|{cam}')`, uma; mão 6: duas, nunca de um par (`h['par']`, que pode ser tupla). `SEG.ATIVAS['fixas'].get(pid)` por cima. Chaves da tabela que não estão em `E['gente']` (mundo de teste) se calam; morto: o próximo do mesmo papel, por `sorte_fixa`.
- `aprende K de=PID`: mestre presente (`estado.presente`), `k in da_gente`, sem as três portas fechadas de D §7. De golpe: a estima e o salário de `HB.ensino_conta` (l.1608), 10 blocos (forte 20). De fora: 6, e o que cobra é cena: a linha diz o que ele quer, e o Mestre confirma com `op pago=1`. Blocos por `ato.passa(E,pid,1,'habilidade',esforco='pesado',mais=...,com=(mestre,),uso='estudo')`, progresso em `a['estudo']={k,de,n}`: pára e retoma. "Juntos": um só; o segundo apaga o primeiro, e a tela avisa antes.
- `feito`: cada `porta['feito']` vira uma linha em `FEITOS = {k: fn(E, pid, ev) -> bool}` lida nos pontos que já temos (`luta.depois`, `obra.fechou`, `coleta.depois`, `viagem.chega`, `fala.depois`). A oferta entra em `a['oferta']={k,dia}` e pergunta **uma vez**; "não" adormece 91 dias. Porta que nenhum ponto vê (por exemplo, "recusar dinheiro de que precisava") fica só `mestre`/`sofrer`, e o relatório lista quais.
- `sofrer`: `sofreu(...)` com 2 abre; 6 blocos sozinho. `quase`: em `luta.depois`, `pv == 1`.
- `heranca`: 28 dias de convívio: `gente` com memória dos dois ou `marca.andou` junto; devolve a oferta, não a habilidade.
- Entrada: `efeitos_entrada(E)` → `[('entrada', efeitos, '(segredo do Mestre) a etapa põe as ativas', lugar)]`, com `['mundo','oculto','entrada/ativas','poe',dia]` e as páginas `se_ve`. **Nada na ficha de ninguém.** Sinais: `fila.vez(E,'ativas')`; o evento do sinal leva `fila.marca_ef(E,'ativas',k)`; sem vez, `fila.espera_ef`. A ordem e os dias: `SEG.ATIVAS['entrada']`, copiada de D-SO_O_MESTRE §7. O nome da frente em `etapa_variedade.FRENTES` é do integrador.

### 3.5 Criar a sua
`faisca MOMENTO VERBO "gesto"`: `a['faisca'] = dict(m, v, gesto, feitas=[[dia, lid]], armada=True, erro=None, desde)`. O próximo teste do momento a consome: coletar `coleta.chance` (−3) e `coleta.rendeu`/`coleta.depois`; falar `fala.conta` (−3) e `fala.depois`; obra `obra.valor` (−3 na Técnica) e `obra.fechou` (`o['fim'] == 'acertou'`); rastro, fuga e andar escondido pelo `teste.rolou(r, E)`: leia `r['o_que']` e a margem. **O contra +3 vira −3 na soma**, que é o que os pontos aceitam, na tela e no dado. Consome com o resultado, nunca na conta da tela.
`fecha "Nome" paga=A,B resposta=R [cobra=DEIXA]`: valida com `criada_nao(E, p, d) -> porquê|None`, pura; é a mesma que a prova percorre. Nome: `H.chave(nome)` não pode achar nada já existente (nem apelido). `jeito_{pid}_{n}`; a definição inteira mora em `a['criadas']` e `registra` a lê de lá em **todas** as pessoas (o aluno guarda só a habilidade, o autor guarda a definição; se o autor morre, a marca dele continua no mundo).
As combinações legais: os pares (verbo, momento) que D §9 permite × listas `paga` (multiconjuntos que somam 5 ou mais, até 5 itens, sem `bloco` em `apressa`) × 6 respostas: enumere com `itertools.combinations_with_replacement`; cabe em 1 s.
Cobrança: `for x in paga: soma += PAGA[x]; ...` até `soma >= PRECO[medida]`. Defeito em branco: `erro=None`, tela "?"; a primeira falha escreve a linha seguinte (`4→9→99→99 em dobro`).
`usa` das criadas passa pelo mesmo motor de §2.3, com `conta` e `faz` genéricos por verbo (9 funções). `desvia` e `antecede` armam `a['arma']={verbo, ate}` e agem em `viagem.encontro` (80) e `ermo.encontro`.
Cópia e costume: na `virada` do primeiro dia do mês, a partir de `ativas/vista`.

### 3.6 Tela e comandos
`ativas.py` sem palavra: `GOLPES n de m · O QUE VALE SEMPRE · O QUE LEVO n de m`, as sabidas, as de `se_ve` visto com "?". Em `tabelas_palavras.PALAVRAS['ativas']` (forma: `{cmd: (livres, fixas, ops, uso)}`, molde `forja_alta`, l.27): `ver, usa, leva, aprende, faisca, fecha, solta, balde, corda, aceita, recusa`, com `vai` nas fixas de `usa`, e `quem, de, com, para, paga, resposta, cobra` nas opções. Esquecer uma opção ali faz o comando falhar só pela linha de comando, nunca na prova que chama a função: **a prova chama `ativas.main([...])`.**
`balde água|óleo`: lugar com forja, poço ou rio; `a['balde']`. `corda`: 1 pano e 1 couro:0, 1 bloco, `carga.corda` +1.

## 4. PARTE 2: `ativas_mundo.py`, `tabelas_ativas_mundo.py`, `provas_ativas_mundo.py`
### 4.1 FORJAR
**A obra:** `o = oficio._obra(E, pid, oid)`, `o['tipo'] == 'forjar'`, `o['oficio'] in O.VALOR_OFICIOS`, sem `o.get('oo')`, sem `o.get('dados')`. Gesto em obra: um bloco com `ato.passa` no lugar da obra, **sem** somar `obra.blocos`. "Antes do último martelo": `o['blocos'] < o['pede']`; os "blocos feitos" de `ouve_ferro`: `o['blocos'] >= o['pede'] - 1`, porque no último bloco `continua` remata sozinha.
**ouve_ferro.** Role a cadeia **agora** com o gerador do jogo: `teste.rola_parte(E, 'ouvir o ferro', x)`, com `x` = a parte de `oficio.valor(...)['partes']` (se `x['duas']`, duas cadeias, fica a maior). Grave `o['atv']['ouviu'] = [[parte, sum(cadeia)]]` e `esfria` = a outra. Em `obra.valor`:
```python
def p_obra_valor(c, E, pid, o):
    z = o.get('atv') or {}; import oficio
    ou = [(q, n) for q, n in z.get('ouviu') or []]
    if ou:
        fx = dict(c.get('un_d') or ()); ja = dict(fx.get('fixo') or ())                      # o que a única já fixou manda
        fx['fixo'] = tuple(sorted({**dict(ou), **ja}.items())); c['un_d'] = tuple(fx.items())
        oficio.na_parte(c, z['esfria'], 'o ferro esfriou', -2) if z.get('esfria') else None
    if z.get('sobra'): oficio.na_parte(c, 'materia', 'só o ferro bom', z['sobra'])
    if z.get('cresce'): c['teto'] = max(c['teto'], min(3, c['teto'] + 1, O.teto(o['cat'] + 1, c['maestria'], c['ferramenta_cat'])))   # O = tabelas_oficio
    return c
```
  Só isto. **Não ponha `x['caiu']`** (CONTRATO l.104): a conta da tela não sabe dele. Consequência aceita: o dado ouvido que abriu em 1 ou 20 vale o número, e não conta como dado especial. A tela diz. `un_d` tem de ser tupla de tuplas (é chave de memória); do mundo gravado volta lista: refaça as tuplas, como acima. Com `o.get('ouvido')` (a única que já mostrou o ferro), só a parte que ela não mostrou.
  Prova da média: a parte sem 1 nem 20 especiais, −2 na outra: < 1 ponto fora os −2 (é o preço). Metal que não fala (1) e lugar barulhento: "?" e gasta a vez.
**muda_forma CORTA.** `mat0 = sum(oficio.materia_de(o['peca']).values())`; peça nova = `oficio.molde(tipo, cat, familia=.., material=.., cobre=..)`, mesmo `tipo` (arma: pela lista fixa `CORTA = {'montante':('espada','adaga'), 'espada':('adaga',), 'alabarda':('machado','lança'), 'malho':('martelo','maça'), ...}` em `tabelas_ativas_mundo`, conferida contra `MATERIA_ARMA` na prova: só entra quem gasta menos matéria do mesmo bem); armadura: `cobre` menor. `sobra = min(max, (mat0 - mat1) * sobra_g)`. Efeito: `['obra', oid, 'peca', 'poe', nova]`, com `materia_de`, `trato` e `nome próprio` copiados da velha; `o['materia']` não muda; `pede` não muda. Marca de encomenda: se `o.get('fregues')` (4), diga que o freguês quer a outra.
  **CRESCE.** Só com ouvido ≥ 15, `cat < 2` ou (`cat == 2` com matéria de nome Rara e mão), nunca núcleo. Gasta 1 de matéria `cat+1` da carga, `pede +3` (`['obra',oid,'pede','soma',3]`), `o['atv']['cresce']=1`. Grave também `o['atv']['alvo'] = o['cat'] + 1`. O castigo ("não chegou: nasce DUAS abaixo") não tem ponto no motor: faz-se em `obra.nasce`, `if z.get('cresce') and it['cat'] < z['alvo']: alvo = max(0, z['alvo'] - 2)`. O `it` já vem pronto: **não troque só `it['cat']`**. Refaça os números, só se `alvo < it['cat']`: `novo = itens.item(it['tipo'], alvo, None, dono=..., feito_por=..., dia=..., **forma)`, copie dele `cat, nome, dur` e os campos de número, corte `efeitos_livres` a `O.efeitos_max(alvo)` e `cheios_livres` a isso, `teto_efeitos` idem. A frase do motor já foi composta com a categoria velha: diga a nova em `obra.fechou` ("cresceu e não fechou: nasce X"). `o['cat']` não muda (é a da matéria).
**nasce_cru / forja_contra** em `obra.nasce` (58), só em arma, armadura, escudo com `it['cat'] >= 1`:
```python
    n = it.get('efeitos_livres') or 0
    if n < 1: o['atv_nada'] = True; return                      # nasce comum; a linha sai no obra.fechou
    it['efeitos_livres'] = n - 1
    if it.get('cheios_livres', 0) > n - 1: it['cheios_livres'] = n - 1
    for k in ('efeitos_livres', 'cheios_livres'):
        if not it.get(k): it.pop(k, None)
```
  A peça ainda não tem `iid`: `crua={ate, k_grau}` ou `contra={x, n}` se escreve em `obra.fechou` por `materiais.pe(iid, 'crua', {...})`. **A ordem importa:** o sorteio dos outros efeitos (`_escolhe_ao_nascer`) corre **antes** do `fechou` (`oficio.py` l.1290, arma e armadura também): quem corta só no `fechou` chega tarde. Por isso o corte é no `nasce`. No jeito velho (sem sorteio, o jogador escolhe depois) vale igual.
  A que bebeu devolve o efeito: evento `[['item', iid, 'efeitos_livres', 'soma', 1], pe(iid,'bebeu',{'ess','g','de'}), pe(iid,'crua',None)]` e, **depois de aplicado**, `oficio.sorteia(E, iid, dono)` com `o=None`. `p_obra_pesos(pesos, E, o, it)`: ache o `iid` por identidade (`next(i for i,x in itens if x is it)`), leia `peca/IID.bebeu`, multiplique por g os efeitos cuja `TE.EFEITOS[k].get('ess')` é a da essência e zere a oposta. **Só enquanto `bebeu.vale`** (apague depois do sorteio), senão puxa todo sorteio futuro. Se zerar tudo, `_tira` já volta ao acaso. O dado de `sorteia` é `sorteio|iid|n`: a crua e a comum tiram do mesmo fio; a prova de "mesmo total de efeitos" compara `len(efeitos) + livres`.
  Uma peça leva `crua` OU `contra` OU a `contra_nucleo` (3): a `conta` do gesto olha as três. `muda_forma` e apuro respondido (`o.get('apuros')` com letra) se excluem; com núcleo, não.
**Forjar Contra na luta:** `ficha.peca(it, w)` não recebe `E` e não acha `mundo.oculto`. Use `ficha.gente(E, p, F)`, que percorre `F['arma'], F['arma2'], F['escudo'], F['partes']` e põe `atv_contra=[x, n]` no lutador (`F['atv_contra'] = [[x, n], ...]`). O mesmo para a crua (`F['atv_crua'] = [iid]`). Assim o `ficha.peca` da parte 2 fica vazio. Não há ponto que cale um efeito qualquer: cale o que passa por `luta.dano`, `luta.feitico` e `luta.golpeou` (dano do efeito ou essência daquele golpe volta a zero, n vezes; gasta no `golpeou`). O que não passa por eles (estado posto por `EV.poe`) se desfaz no `golpeou` com `RE.tira` **se o alvo não o tinha antes**. Diga no relatório os efeitos que ficam de fora.
**têmpera** (`chamar têmpera em NOME`): 2 ações, `f['aberto'] = S['r'] + 1`. Fonte, na ordem: alvo arde, gelado, sangra, veneno (essência correspondente), essência da espécie (`nucleos.essencia_de`/`e.get('essencia')`), chefe. Feitiço que caiu nele nesta rodada: `atv(f)['caiu_f']`, escrito em `feiticou`. Guarda `S['atv']['bebeu'][iid] = {ess, g, de}`; o sorteio é em `luta.depois` (pode aplicar evento), nunca em `volta`.
**Brasa:** uma, `marca.ativas.brasa = {fogo, ate, de, come:'dia'}`. `colhe` usa `forja_alta.acende_ef(E, pid, fogo, dias, ja=[grava_ef...])`: **não** grave duas vezes. O carvão por dia: em `vira`, com o molde de `forja_saga.vira` (l.1015), que já cobra os fogos `velho` e `fera`: **cobre só os outros**, e só com `brasa.get('atv')`. Sem carvão, apaga. Fogo de nome não leva `atv` e dura o que a área dele diz. `acende OBRA`: `['obra', oid, 'sem_banca', 'poe', True]` e `['obra', oid, 'lugar', 'poe', onde ele está]` bastam para `continua` andar ali (`oficio.py` l.1116). A oficina do lugar novo entra na conta como 0 (`c['oficina']`); some no Processo a metade da de casa, guardada em `o['atv']['brasa'] = {of: nível}`, só enquanto `c['oficina'] == 0`.
**quebra_ler:** peça inteira, sua, `feito_por` outro, `cat >= 1`, sem núcleo (`it.get('nucleo_de')` vazio), não vestida, não prometida (4), não ligada (único/laço). `['item', iid, 'some']`; volta `ceil(metade)` por `carga`. Matéria de nome só volta se a peça tem `materia_de`.

### 4.2 COLETAR
- Lista de veios: `materiais_mundo.veios_de(E,lid)` (nome) e `caca.coleta_de(E,lid)` (sem nome). `bate_escuta` grava as páginas por `materiais_mundo._pagina_lugar`, só dos que não viu e não são `tapado` (os tapados respondem "oco": devolva **a mesma frase**; o Mestre vê a nota).
- **`arranca_uma` é gesto próprio, com um teste só:** não passe por `coletar`. Veio de nome: `N = materiais_mundo.numero(E,pid,com,lid,k,escoras)`, `contra = N['contra'] + max(0, g - escoras)`, `mais = N['mais']`, blocos `blocos_de(...)`, `pode_tirar` antes. Acerto: `[['lugar',lid,'veios.'+k,'soma',-2], ['pessoa',pid,'carga.'+bem,'soma',2]] + materiais_mundo._cru_ef(E,pid,k,2) + terras.tirou_ef(E,k) + _anda_noticia(...)`. Falha: −2 no veio, nada na carga. Sem nome: `caca.coleta_contra`, `['lugar',lid,'coleta.BEM','soma',-2]`. Assim `coleta.chance` e `coleta.rendeu` **não são usados por ela** (D §11 dizia que sim): pendurar ali faria o +g valer para o coletor mandado (`contrato.py` l.277) e cobraria a segunda unidade duas vezes. "Boca fecha 20 dias": `ativas/chao['LID@fechada@K']`, lido em `ermo.entra`; para recusar o `coletar` de quem for, `coleta.chance` devolve −99 naquele bem. Planta e viva: recusa.
- `tapa_boca`: `chao['LID@tapado@K'] = {t, de, dia, ate}`. Some da notícia (`noticia.diz`: devolva texto sem o lugar; None = a de sempre), da cobiça e da escolha do rival e do coletor: só pelo que temos, `coleta.chance` = −99 para quem não é o dono (`p` da conta; o coletor mandado é outro `p`). O que não se consegue calar por ponto vai ao relatório.
- `le_agua`: candidatos = ermos a até g passos por `vizinhos`, com veio `cat >= 2`; sorteio por `sorte_fixa(E, f'ativas|agua|{lid}|{estação}|{ano}')`: a mesma água responde o mesmo. A deixa rumo guarda o alvo **certo ou errado** igual; a tela não difere.
- `ceva`: `chao['LID@ceva@ESPÉCIE']`, `ate`. Quem cobra: `ermo.certo` (do dia+2 ao fim) devolve `dict(especie, n, viu='caçador', margem=0, escuro)` e marca `gasta` no `coleta.depois`/`ermo.encontro` (o `certo` é pergunta: não escreve). Ceva alheia vale igual.
- `tira_vivo`: ermo com ceva da espécie; `tosa['LID@ESP']` = lista de dias, limpa além de 28; recusa se `len >= bichos_de(E,lid)[esp]`. Matéria: uma das partes de `tabelas_materiais`/`feras` que crescem de novo, por lista fechada `CRESCE = {espécie ou grupo: bem}` (pelo, presa caída, peçonha, pena). É a única matéria que nasce: até 1 por cabeça por 28 dias.
- `paga_mato`: `['item', iid, 'some']` (ou dono None, com `onde` do ermo **sem** `solto`), e `ativas/volta`. Valor devolvido sai do próprio veio, `soma -n`.

### 4.3 VIAJAR
- **`viagem.encontro` só é chamado quando já há encontro** (`viagem.encontro_var` l.126): troca ou tira, nunca cria. Quem tem de aparecer (`espera_curva`) nasce do gesto: com `boato`, o desafeto pronto (`desafeto._espera(E)`, `desafeto._encontro(E,pid,v,d)`) ou um bando montado como em `viagem.py` l.151; na estrada precisa de viagem aberta. Grave por `viagem._marca(E,pid,dict(v,fase='encontro',encontro=enc),texto)`. Sem viagem, com ceva ou isca no ermo: `caca._encontro`.
- `diz_errado`: deixa boato na estrada **dita**, e em `viagem.encontro` da estrada de verdade: se `encontro.get('desafeto')` ou bando de cobiça, `False` (feia: troca `viu='eles'` e a tela não diz). O desafeto tirado continua `pronto`. Quem não havia: a tela é a mesma.
- `passiva` gancho `'encontro'` (via `unica_gente.acaso`): a chance é multiplicada por `1 − valor` (`unica_oficio.acaso` l.1136): **+1 zera, −1 dobra**, e vale no ermo e na estrada (`ctx['onde']`). O gancho é "o maior": com passiva boa de classe por cima, o nosso −1 some. É pergunta, `E` pode ser None.
- `dois_fogos`: arma antes de `acampar`; vale a noite: `v['acampa']` em `viagem.encontro`; `viu='nós'`. "Não tira cansaço": `p_bloco` devolve `['pessoa', pid, 'cansaco', 'soma', +x]` no mesmo tanto que o sono tirou (leia `corpo.bloco`), nunca acima do que havia.
- `troca_rastro`, `paga_noticia`: as consequências vão a `ativas/volta` com dia, quem (com nome, da estrada: `sorte`), e cumprem na `virada`. Prata muda de mão, não some (`moedas` de um, `estoque` da estrada).
- `crava_marco`: `['lugar', est, 'marcos', 'poe', {de, dia}]`. "Neblina e noite não somam bloco" não tem chão: nesta versão `viagem.anda` leva sempre `v['longe']` blocos, com qualquer tempo. Faça a fuga +g (ponto `manha.mais`) e a notícia, e **não escreva na tela a parte que nada faz** (dúvida ao integrador).

### 4.4 FALAR
`fala.conta` junta pares `(n, texto)`; some tudo da área e corte em ±6 com um só par de sobra: `max(-6, min(6, s))`. É **pergunta** (a tela chama várias vezes): quem gasta é `fala.depois(E, pid, ouvinte, ganhou, jeito)`. `ouvinte None` (loja): só `não` e `silêncio` com o lojista de nome (`fala.mercador(E,lid)`). `alma` já soma e corta o dela: não releia opinião.
- `cala_espera` 'mostra o preço do ganha com um preço': `fala.conta_pedido` já o calcula; use-o, sem dado novo.
- `pede_muito` rola o pedido grande pelo `fala.pede` de verdade, com o degrau +2, e lê o fim em `fala.depois`; não refaça a conta.
- `levanta_vai`: `estado.sorte(E, ...)` na hora, guardado em `ativas/volta` com `ok`; a tela não diz.
- `verdade_troca` 3: `alma._pista(E, eu, pid, 'esconde', ja)` se há a 14; senão a linha pede ao Mestre (`E['turno']['notas']`).
- `testemunha` devida a papel: `gente.lembra` nos dois; quem falta à palavra: o que a 14 tiver, por `_mod('lacos_var')`.
- `cala_espera` usa Vontade passiva dele: `T.bonus(...)//2`; criança e luto: recusa por `alma.crianca`.

### 4.5 O mundo usando (`vira(E)`)
Uma vez por dia, barata (30 ms no máximo): cumpre `ativas/volta` do dia; limpa `chao` e `tosa` vencidos; crua vencida (`efeitos_livres +1` e sorteio liso; de quem for); de 7 em 7 dias, até 3 pessoas. O rival que quebra: a cada 91 dias, `oficina/quebra_ano`, bolsa dele paga a loja (`moedas` −, `estoque.prata` +), peça `some`; exceções em `SEG.ATIVAS`. Bicho vivo da crua: olhe `bichos_de` do ermo guardado.
Quem é **morto, preso ou longe** não age. Nada disto cria pessoa: se falta candidato, não acontece.

## 5. A ORDEM DE FAZER
1. (P1) `tabelas_ativas.py`, `registra`, §3.2, esqueleto de §2.1 a §2.3, `main` com `ver`. Entrega à P2: é o que a destrava.
2. (P2, junto) `tabelas_ativas_mundo.py`; `conta` das 26 (puras), depois `faz`.
3. (P1) par 1 e trio da têmpera, com banco; medir; ferro, corda, mal; canta e disse; robô.
4. (P2) forja (crua, ouve, muda), coleta, viagem, fala, `vira`.
5. (P1) portas, criar, entrada, sinais. (P2) encadeamentos de D §7, mundo.
6. As duas: a varredura (§6.3), os textos `regras/08_ativas.md` e `regras/08_ativas_SO_O_MESTRE.md`, D-SO_O_MESTRE no bloco de `tabelas_segredo`.

**A 1 espera da 2:** `GESTOS`, `p_*`, `vira`, `mesa_`, `voce_`, `F['atv_crua']` vazio quando não há. **A 2 espera da 1:** §2.1, `S['atv']` criado por `atv_s(S)`, `quente`, `usa`. Falta de uma nunca derruba a outra: `_mod` cala.
**De fora:** a 4 respeita `o['atv'].crua/contra` (não troca o sorteio) e `brasa.atv`; a 5, `ferro.area='ativas'` e a martelada de 3; a 9, a vaga; a 10, 11, 14 e 16 por `_mod`.

## 6. AS PROVAS (cada uma com o que tem de falhar sem o código)
Em 60 s, as duas juntas. `provas_ativas.py` (P1), `provas_ativas_mundo.py` (P2), semente fixa; `longa` à parte. Mutação obrigatória: ao lado de cada prova, desligue a linha e veja-a falhar.

### 6.1 Parte 1
| | Prova | Falha se |
|---|---|---|
| V1 | luta sem ninguém da área: JSON final igual com o módulo carregado e com ele fora, 200 lutas; sem marco, idem, e `H.HABILIDADES` igual | algum gancho rola ou escreve |
| V2 | 40 chaves, sem colisão com `HB.NOMES`; `H.num` lê todo campo nos 6 graus; cada uma com `defeito, resposta, quer, se_ve, porta`; toda deixa tem quem arme e quem cobre | falta campo |
| V3 | vagas: com as quatro de golpe cheias, a de fora entra e a de golpe é recusada; `estado.valida` vazia; `da_gente` nunca dá o par; nem `habilidade.py` nem `mestres` mostram as 40 a quem não viu | sem as 2 linhas do gravador |
| V4 | conta: 3x3, 60 lutas: abre, avança, se perde por empurrão, calado e queda; chega ao três entre 35 e 70%; **todo DOIS de B pára a luta**, e nenhum UM pára; ordem do jogador volta depois do três | `era` não copiada |
| V5 | **A conta e o Bater no Dois (medir primeiro):** quantas chegam ao três; quanto o três e o dois valem, com inimigo que se guarda e com bicho, mesma semente, com e sem; `bate_dois` contra bicho = 0 (±4); **parada no DOIS em 100% das contas de B que chegam lá**; paradas por luta ≤ 2 a mais; rodadas medianas não crescem mais de 1 | trocar o prêmio por zero não muda a medida |
| V6 | `S` vira JSON e volta no meio de cada estado (conta 1, 2, `tres`, cantado, corda, ferro, quente, `golpe`), e a luta segue igual | tupla ou objeto guardado |
| V7 | choque: sem `quente` e sem `encharcado`, recusa; com os dois, a peça racha acerte onde acertar; balde em quem arde anota `quente` | `poe` antes de anotar |
| V8 | ferro: `livrar` cobra 15% de G; a arma em corpo que fugiu troca de dono no `estado.volta`; sem arma ele não a "apanha"; corpo com dentes recusa | `atv_fora` |
| V9 | `rebite` numa peça e Malhar depois (e o contrário): nenhum erro, a segunda recusada, escudo segue inteiro | martelada de 1 ou 2 campos |
| V10 | **Par e trio na cena deles (medir primeiro):** metade que prepara −4 a +3 sozinha; nenhum par passa de 15 no Grão-Mestre; **`deixa_ferro` + `cobra_junto` numa pessoa só** não passa de 15 | os números de D no Grão-Mestre dobrados ainda passam |
| V11 | cobra_junto: conta os estados de antes do golpe; o `lento` do ferro fora; chefe por três | contagem feita depois do golpe |
| V12 | criar: todas as combinações legais; `criada_nao` recusa as outras; carregar, gravar, carregar dá a mesma ficha; mundo B não vê a criada do mundo A | `registra` não tira |
| V13 | robô: em 60 lutas de bando com `QUEM`, preparo em 15 a 35%, no máximo 2 por bando; o canto do inimigo avisa antes da ordem | corte de `abre` desligado |
| V14 | faísca: o −3 aparece na conta e no dado; consultar a conta não a consome | gasto posto em `obra.valor` |
### 6.2 Parte 2
| | Prova | Falha se |
|---|---|---|
| W1 | **Forja (medir primeiro), 5.000 obras por ponto com `dist_valor` onde dá (é exata: use-a em vez de sortear):** ouvir sozinho muda a média < 1 além dos −2; CORTA sobe a chance de 6 a 12 pontos; **CORTA + ouvir + `+8` posto à mão na Matéria: Épica ≤ 45%**; CRESCE entre −5 e +5% em prata | `sobra` sem teto; castigo do CRESCE desligado |
| W2 | crua: `len(efeitos)+livres` da crua que bebeu = da comum, nas mesmas 500 obras; o que sai é da essência em 45 a 70%, da oposta nunca; depois de beber, `bebeu.vale` some | corte fora do `nasce` |
| W3 | obra aberta antes, com `ouviu` gravado e relido do disco: a mesma chance (lista volta tupla) | `un_d` de lista: `TypeError` |
| W4 | cada gesto em mundo gravado, por `ativas.main(['usa',...])` com e sem `vai`: sem `vai`, nada muda no arquivo; com `vai`, o mundo valida | palavra que falta em `PALAVRAS` |
| W5 | matéria, prata e peças do mundo antes e depois de 1.000 usos: iguais (fora `tira_vivo`, contada à parte ≤ cabeças) | `soma` do lugar esquecida |
| W6 | `arranca_uma` do Iniciante perde matéria em média num veio Épico sem escora; com 2 escoras não fecha a boca | falha que não tira do veio |
| W7 | veio tapado: `bate_escuta` responde a mesma frase de um ermo sem veio; `diz_errado` diz o mesmo com e sem caçador, certo e errado | segredo na tela |
| W8 | os 7 encadeamentos de D §7, de ponta a ponta, em mundo de teste | deixa que ninguém gasta |
| W9 | `viagem.encontro`: isca, boato e conhecido trocam o encontro; `False` tira; sem deixa, dict idêntico | devolver None no lugar de `False` |
| W10 | fala: teto ±6; `ouvinte=None` em todos; `pede_muito` + `levanta_vai` não baixam o preço mais de 50% | teto da área tirado |
| W11 | brasa: a da saga não come duas vezes; `marca.ativas` com chave desconhecida a conserva | dois `poe` no mesmo evento |
| W12 | ano simulado (80 dias na curta): `vira` ≤ 0,03 s por dia, save +1 KB por dia, deixas vencidas somem, `estado.valida` vazia | limpeza desligada |
### 6.3 A varredura das duas (antes de devolver)
Mundo de teste gravado em `MOTOR10_MUNDO` dentro do seu rascunho. 400 comandos **reais** ao acaso (`ativas.main`, `caca`, `oficio`, `viagem`, `fala` misturados), gravando e lendo a cada um, com o relógio andando 200 dias (o maior prazo é 182): nenhuma exceção fora de `SystemExit`, nenhuma frase de campo recusado, `estado.valida == []` a cada 20. Todo verbo que a tela manda digitar (extraia por `` `...` `` das saídas) existe e não responde "comando desconhecido". E as recusas: num mundo em que ele não sabe nada, percorra as 40 em `ver`, `usa`, `aprende` e veja que todas dão a mesma frase, sem nome, sem número.
Provas velhas a rodar, em segundo plano: `provas_ganchos.py`, `provas_habilidades.py` (HB17, HB18), `provas_armas_var.py`, `provas_estados_var.py`, `provas_oficio.py`, `provas_forja_alta.py`.
