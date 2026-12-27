# PLANO DA ÁREA 5, ARMAS (para três programadores)

Cópia de trabalho: `/tmp/claude-0/s/862519917718/scratchpad/wt/a05/motor10` (daqui em diante `M/`). O desenho é `M/projeto/etapa_variedade/areas/05_armas.md` (`D §n` = a seção dele). Este plano não o repete: diz onde encaixa, o que já existe, as contas difíceis e o que provar. As linhas citadas são as desta cópia (topo `e5d4c96`); quem mexer em `luta.py` procure pelo texto, não pelo número.
`tabelas_armas_var.py`, `tabelas_armas_olho.py`, `tabelas_armas_ess.py`: os dicts de D §3, §4, §5.2, §6.2 e §8 entram copiados, com as chaves de lá. Todo número de força fica no campo `n` (ou `n1/n2/n3`), e só ali a prova mexe.

## 0. O QUE EU MEDI ANTES DE ESCREVER (muda o que se promete)
Sem nada da área 5, `var=True`, nível 60, Rara, as três armaduras cruzadas, escudo em quem tem uma mão, adaga na reserva do arco e da besta (média de vitória contra as outras 11; erro de ±3,5):

| começo | punho | adaga | espada | maça | machado | martelo | lança | montante | alabarda | malho | arco | besta |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| perto | 4 | 32 | 63 | 66 | 62 | 67 | 62 | 69 | 62 | 69 | 28 | 17 |
| longe | 4 | 28 | 59 | 65 | 57 | 65 | 64 | 69 | 62 | 65 | 40 | 22 |

- **"35 a 65, como hoje" nunca valeu para as 12.** A meta velha (`provas.py` l.81-94, `REGRAS.md` l.364) é das 8 armas de guerra entre si, no começo `perto`, sem punho, adaga, arco nem besta. A meta desta área: **as 8 entre si, 35 a 65 com o jeito dos dois lados; punho, adaga, arco e besta sobem ou ficam (nunca caem mais de 2) e se julgam na `cena` deles.** Um jeito vale +4 a +10: não há número honesto que leve o punho de 4 a 35, e ninguém deve tentar.
- **A luta dura 2 a 5 rodadas** (mediana). Prazo de 3 rodadas quase nunca vence, "uma vez a cada 3 rodadas" é "uma vez". Efeito fraco: suba o número, não o prazo.
- **Uma luta custa uns 7 ms** (duelo) e mais em grupo: em 60 s cabem uns 7.000. A grade inteira (24 × 7 × 3 níveis) não cabe na prova curta: ver §6.
- **Protótipos já rodados** (`/tmp/claude-0/s/862519917718/scratchpad/armas_plano/prot.py`, `prot2.py`, `prot3.py`; servem de molde, não de código): a corda dentro do `luta.vai_lancar`, arco contra mago: 29 → 36, corta metade dos feitiços em que solta. Punho que toma, contra malho sem reserva: 0 → 4. A Cancela em 2×2 frontal: bateu 0 vezes em 200 lutas (a linha cola e fica), logo **a cena dela tem de ter quem saia do alcance ou queira passar** (três contra o par, ou arqueiro que recua). Maça que teima, maça contra maça de placa: 48 → 49. O tempo de lei: a ORDEM de andar **gruda** e a do jogador some (§4.4 tem o conserto, rodado: 289 voltas em 300 lutas, nenhuma ordem perdida). O `refaz` de §2.3 também foi rodado: fala, cala e acorda.

## 1. REGRAS QUE VALEM PARA AS TRÊS PARTES
1. **Só `armas_var` está em `ganchos.MODULOS`** (l.41) e em `tabelas_mundo.MODULOS` (l.176). Só ele usa `@G.em`. Os outros dois módulos exportam funções com o nome do ponto, e ele as chama (§2.2). Nenhum outro arquivo da área pendura nada.
2. Ponto com `S` só fala com `S['var']`; com `E`, só com o marco: o quadro já cuida. **`ficha.peca` fala sempre, também no mundo velho:** ali só se age se `it.get('tipo_fino')`. Os hooks `virada, mesa, voce, so_mestre, retomar` começam por `if not G.vale(E): return` (ou `return []`).
3. **Dado:** na luta só `luta.D`, e só dentro do `if` de quem tem a coisa e vai usá-la. Nada de `secrets`, nada de `random`. No mundo, `estado.sorte(E, 'armas_var|...')` ou `sorte_fixa`. Um dado a mais em luta que não tem a coisa quebra B0 e B2.
4. **O que é pergunta não escreve.** `luta.fixo`, `luta.barra`, `luta.recusa`, `luta.passo`, `luta.opcoes`, `luta.linha`, `luta.lugar`, `luta.ato`, `luta.firmeza` são feitos também pela tela. Nada de `setdefault`, de `av()` que cria, de `diz` nem de dado ali. Nelas leia com `f.get('av') or {}`. A tela ensaia a luta de verdade numa cópia (`leitura._copia`): por isso nada pode morar em variável de módulo.
5. **`S` é JSON.** Tupla volta lista, chave inteira volta texto. Listas, chaves de texto, `.get` sempre. O que se guarda é o NOME do lutador e a chave da peça ('p3'), nunca o objeto.
6. **Quem entra no meio** (`luta._entra`, l.210) não passa em `luta.cenario` nem em `luta.abre`: `av` nasce preguiçoso no `luta.turno`, e a conta do corpo no `luta.rodada`.
7. **`luta.caiu` (l.1080) corre ANTES do `luta.golpeou` do mesmo golpe.** O golpe que derruba nunca tem `e` de pé no `golpeou`. O que é "de quem ela derruba" vai em `caiu`.
8. **O alvo pode ter mudado** (guarda, l.540-548): use o `e` que o ponto entrega. Do `L.golpe` que você chamou, `r = L.golpe(...)` volta `None` no erro; no acerto, `r['e']` é quem levou.
9. **Quem chama `L.golpe` paga:** o motor só cobra fôlego e recarga no golpe da ação dele. Golpe da ordem: `w['folego']` e `w['recarga']`. Golpe de reação (`livre=`): gasta `reac`, sem fôlego. Use `armas_var.bate` (§2.1).
10. **`f['_uni_mais']` só durante uma ação** (dentro de `luta.acao`, ou de um golpe dela). Posto em `luta.turno` de quem perdeu o turno, sobra para o seguinte. No esforço (`f.get('_a_mais')`) a ação devolvida só golpeia.
11. **Peça do mundo só muda de campo ao nascer** (`obra.nasce`). Depois: `['mundo','oculto','peca/IID.campo','poe',v]` (use `materiais.pe(iid, campo, v)`). Pessoa: só os campos de `estado.CAMPOS` ou `marca.X`; campo inventado é recusado (`estado.py` l.972). O texto do evento o jogador lê: nada do segredo ali.
12. **Matéria:** na tela sempre `estado.nome_bem(bem, p)` ou `materiais.nome_na_tela(chave, p)`; essência que ele não conhece, "?". Parte de chefe só está em `tabelas_materiais.MATERIAL` depois de `chefes.registra(E)`: numa luta de banco ela não existe, e `materiais_defeito.sofreu` estoura com `KeyError`. Por isso o defeito genérico só usa a função de §4.2.
13. **Nunca** ponto final na chave da página, e capítulo que exista (`hab`, `ess`): `hab/jeito-malho`, `hab/tipo-sabre`, `ess/fogo@arma`.
14. **Ordem do módulo:** devolve texto, ou None se não é sua. Recusa com motivo: `sys.exit(frase)`. Chega com os acentos do escrito, a postura e ` quebra` coladas no fim, e sem artigos no começo (`laçar a arma` chega `lacar a arma`; `armar na casa 3` chega `armar casa 3`; `não atravessar` chega `nao atravessar`; `chamar água` chega com o acento). Normalize com `magia._sem_acento(txt.lower())` e tire a postura do fim. **Nenhum verbo entra em `luta._ACOES`:** todos já chegam ao ponto (testei os 21).
15. Todo comando do dia corre em mundo GRAVADO: `estado.carrega(); G.carrega();` … `estado.grava(E)`; blocos com `ato.passa(E, pid, 1, 'servico', esforco='leve', texto=..., para=False)` (molde: `materiais_mundo.py` l.1457), `estado.sem_luta(E)` e `G.primeiro('ato.tranca', E)` antes (molde: o `main` de `feras.py`). Rodapé: `if __name__ == '__main__': import armas_var as _eu; _eu.main(sys.argv[1:])`.
16. `import luta as L`, `oficio`, `estado`, `materiais` dentro da função, ou por um atalho `def _L(): import luta; return luta`. No topo entra em círculo.
17. Áreas que ainda não existem aqui: `vestes`, `elementos`, `forja_alta`, `cena`, `indole`, `ativas`, `oficina_viva`. Só por `_mod(nome)` (copie o de `feras.py`: `ModuleNotFoundError` daquele nome cala; erro dentro dele sobe).
18. Linha mudada em função que já existe: `# (variedade)`. Segredo só em `tabelas_segredo.ARMAS` (l.46) e em `regras/05_SO_O_MESTRE.md`.

## 2. O CONTRATO ENTRE AS PARTES
### 2.1 O que a parte 1 publica primeiro (o esqueleto; as outras duas começam por ele)
```python
def av(f): return f.setdefault('av', {})            # só onde se escreve; na pergunta: f.get('av') or {}
def aess(f): return av(f).setdefault('ess', {})
def peca(S, w): return S['itens'].get(w.get('item')) or {}      # it: familia, tipo_fino, feito_por, dada, materia_de, dur
def familia(S, w): return peca(S, w).get('familia') or ('punho' if w.get('nome') and not w.get('item') in S['itens'] else None)
def tipo(S, w): return peca(S, w).get('tipo_fino')
def jeito(S, f, w=None, fam=None) -> str|None       # a chave do JEITO que ele tem AGORA; a do TIPO se o tipo `perde`; None: mão < 2, peça quebrada, bicho, arma caída
def tem_tipo(S, f, chave, w=None) -> bool           # tipo fino na mão e mão >= 2
def G_(a, e): return (a.get('av') or {}).get('g') or .08 * e['pvmax']      # o G; escrito em golpeou (ordem 55), só golpe do dono, dano > 0
def bate(S, a, e, w, livre, paga=True)              # golpe fora do motor: L.golpe + fôlego e recarga, com a['estado']=='pe' e e['estado']=='pe' conferidos
def fere(S, de, e, d, frase) -> int                 # dano sem golpe: unica_luta._fere; em chefe e bicho grande, soma da rodada até 8% do PV máximo (S['av_teto'][NOME] = [rodada, já])
def cobra_dono(S, f, k, frac)                       # PV que a arma tira do dono: para em 1; diz por materiais_defeito.tirou(S, f, k, 'pv', q)
def menos_acao(S, f)                                # só em luta.turno: f['atordoado'] = max(1, f['atordoado']) (nunca passa de 1, seja quem for que já pôs)
def refaz(S, f)                                     # a conta do corpo (§2.3)
def golpe_de(it) -> 'corte'|'ponta'|'impacto'       # o do TIPO, senão o da família; para o voto, o veneno e o couro
def na_peca(E, pid, peca, op) -> peca               # lê op['tipo'] na forja
def diz1(S, f, chave, txt)                          # diz uma vez por luta (f['av']['disse'])
def viu(S, chave, quem)                             # o jeito, tipo ou nível apareceu na luta: S['av_viu'][chave] = [nomes]; vira página no luta.volta
def serve_a(E, it, p) -> bool · revista(it, guarda) -> 'recolhe'|'ferramenta'|None · quem_faz(E, ess, regiao) -> [ids]
```
Decisão: **não copiar `familia`, `tipo_fino` e `feito_por` para `w`** (D §2 mandava): lê-se `S['itens'][w['item']]`. A cópia mudaria o dict da ficha no mundo velho, e a B0 compara a luta inteira.

### 2.2 O despacho (um só gancho por ponto)
```python
def _os_tres(ponto): return [fn for m in (_eu(), _mod('armas_olho'), _mod('armas_ess')) if m and (fn := getattr(m, 'p_' + ponto, None))]
```
Cada parte escreve `p_golpeou(S, a, e, w, dano, parte)`, `p_fixo(...)` etc., com os argumentos do ponto; a que não tem a função fica calada. `armas_var` pendura e junta com a regra do ponto: soma; passa em cadeia; primeiro que não é None; algum; junta. **A ordem interna é jeito, olho, essência**, menos onde a tabela diz. Assim as três partes andam ao mesmo tempo.

| ponto (ordem) | jeito (1) | olho (2) | essência (3) |
|---|---|---|---|
| `luta.abre` (20) | `refaz` de todos | | |
| `luta.abre` (55) | `x_t`, cancela fechada | | defeitos de começo |
| `luta.rodada` (20) | `refaz` de quem é novo ou leva `casa-oposta` | | |
| `luta.rodada` (55) | | | `ini_mod` do tempo |
| `luta.turno` (55) | vencem modos, corda, malho | | tempo, prazos |
| `luta.decide` (45), `luta.alvo` (45) | | tudo (chama `p_robo` da 1 e da 3) | |
| `luta.ato` (45) | | tudo | |
| `luta.ordem` (30) | 2.1, jeitos, tipos | | `chamar`, `calar`, `baixar`, `acordar` |
| `luta.acao` (55) | `ac[0]=='av'` | `ac[0]=='av_olho'` | `ac[0]=='av_ess'` |
| `luta.fixo` (55), `luta.pilha` (55) | sim | `-2` da resposta à espada | sim |
| `luta.dado` (10) | `gv['sem_guarda']` | | |
| `luta.dado` (50) | | | sorte |
| `luta.protecao` (90) | junta os fatores das três e aplica a menor | | `p_fator` |
| `luta.dano` (70) | cortes | | |
| `luta.golpeou`, `luta.errou` (55) | sim, antes | conta o que viu | `fala`, depois |
| `luta.caiu` (55), `luta.pisou` (55), `luta.barra` (55), `luta.bateu` (55) | sim | | sim |
| `luta.vai_lancar` (65) | a corda | | vazio |
| `luta.feitico`, `luta.feiticou` (55), `luta.cura` (70) | | | sim |
| `luta.recusa` (50), `luta.opcoes`, `luta.linha`, `luta.esconde` (55) | sim | sim | sim |
| `luta.cenario` (65) | | `av_olha` | |
| `luta.volta` (55), `luta.depois` (55) | sim | assinatura | sim |

Por que estas ordens: `abre` 20 é antes de `materiais_defeito` (30) e de `feras` (50): `feras._fala` (l.77) só faz a conta das essências se `'ess' not in f`, e assim ele se cala sozinho, **sem mexer na área 3**. `golpeou` 55 é depois de `estados_var` (40, que limpa e escreve `S['rx_foi']`) e de `feras` (50, que toca o bicho): a lei 3 lê `S.get('rx_foi') == [e['nome'], ess]`. **Não chamar `reacoes.toca` nem `feras.toca` no golpe comum: as duas áreas já o fazem lendo `w['ess']`.** Só o eco do som (segundo toque) e os saltos de lei tocam de novo. `vai_lancar` 65 deixa a recusa das outras vir antes (não se gasta a flecha num feitiço que já não ia sair) e fica antes da lenha (90). `luta.ordem` 30 é antes de `efeitos_var` (50), que faz `sys.exit` em nome de `chamar` que não conhece, e de `marcas_var` (45).

### 2.3 `refaz(S, f)`
```python
def refaz(S, f):
    if (v := _mod('vestes')) and hasattr(v, 'refaz'): return v.refaz(S, f)
    if f.get('bicho'): return
    import essencias, materiais
    w = _L().arma_de(S, f); a = f.get('av') or {}; ks = []
    for k in [w.get('item'), (f.get('escudo') or {}).get('item'), *[x.get('item') for x in (f.get('partes') or {}).values() if x], *[x.get('item') for x in f.get('fontes') or []]]:
        if isinstance(k, str) and k in S['itens'] and k not in ks and (S['itens'][k].get('dur') or [1])[0] > 0: ks.append(k)
    outras = {x.get('item') for x in (f.get('arma'), f.get('arma2')) if x} - {w.get('item')}
    ps = [(k, dict(it, gasto=True) if k == w.get('item') and k in (a.get('calada') or []) else it) for k in ks if k not in outras for it in [materiais.vista(None, S['itens'][k], f)]]
    if not any(essencias.da_peca(it) for _, it in ps) and 'ess' not in f: return
    for x in (f.get('arma'), f.get('arma2')):
        if x and x.get('item') in S['itens'] and not x.get('fera_nua'): x['ess'] = []; x['ess_fala'] = None
    ws = [(w['item'], w)] if w.get('item') in S['itens'] and not w.get('fera_nua') else []
    essencias.poe_na_ficha(f, ps, ws, cara=(S['r'] + 1) % 2)      # ímpar: 0, o corpo; par: 1, a alma
```
- `outras` tira a peça da cinta. Chama-se em: abre; `rodada` (novo, ou `casa-oposta`); sacar, calar, acordar, tomar, pegar; e em `luta.turno` se `av['conta_de'] != w.get('item')` (o motor trocou de arma sozinho). Em `golpeou`/`errou`, se a peça da mão chegou a 0 de durabilidade.
- `fera_nua` (`feras._come_encanto`) fica como está até o fim. Arma de inimigo cujo `item` não está em `S['itens']` mantém o `w['ess']` que `materiais_mundo._na_mao_do_inimigo` escreveu.
- O vento da voz acerta o alcance **depois** de cada conta: guarda `w['alc0']` uma vez, escreve `w['alcance'] = alc0 + 1` quando a arma fala vento no nível 2 (a lei também o carrega só enquanto não pode falar), senão devolve `alc0`. `w['haste']` não muda (é o "sem a pena").
- `w['ess_fala']` vira lista depois de salvo: leia `e, n = w['ess_fala']`, nunca compare com tupla.

### 2.4 Os campos (dono e prazo)
| campo | dono | some quando |
|---|---|---|
| `f['av']['x_t'], ['firme']` | 1 | reescritos em `luta.turno` |
| `f['av']['modo'] = {familia: palavra}`, `['modo_t']` | 1 | fim da luta; `modo_t` = `turnos_n` da troca |
| `f['av']['dentro'] = [NOME, x, turnos_n]` (adaga) | 1 | casa muda, queda, `livrar`, fere outro |
| `f['av']['guarda_tira'] = [quanto, até a rodada]`, `['escudo_fora'] = 'chao'\|'azagaia'` | 1 | quando `S['r']` passa (999: a luta toda); `livrar`/`apanhar` |
| `f['av']['malho'] = [turnos_n, ALVO ou '']`, `['corda'] = [NOME, 'lanca'\|'anda', turnos_n]` | 1 | no próximo turno do dono |
| `f['av']['arma_em'] = casa`, `f['atv_fora']` | 1 | ao pegar |
| `f['av']['preso_ferro'] = [de quem, chave da peça, o quê]` | 1 | `livrar`; o UM ferro do corpo: escreve também `f['ferro'] = dict(de=NOME, iid=..., area='armas')` e respeita o de outra área |
| `f['av']['g'], ['gt']` | 1 | `g`: fim da luta; `gt` (golpes no turno): zera em `luta.turno` |
| `S['martelada'][CHAVE] = ['malhar', vezes]` | 1 | fim; no `volta`, `peca/IID.usou` |
| `S['av_casa'] = [[x, dono, chave, 'soleira'\|'acesa'\|'sal', até a rodada]]` | 1 cria; 3 põe `acesa` e `sal` | `luta.fecha_rodada` |
| `S['av_olha'][NOME] = [olhar, DONO]`, `f['av']['conhece'] = {DONO: grau}`, `['resp_r']` | 2 | fim da luta |
| `f['av']['ess'] = {...}` (usos, cadência, `calada`, `baixa`, `tempo`, `sorte`, `aprendeu`) | 3 | fim da luta |
| `S['gv']['fora'], ['sem_guarda'], ['calou']` | 3, 1, 3 | nasce limpo a cada golpe |
| `mundo.oculto['armas_var/morto/PID']` | 2 | 60 dias, ao escrever outra e na virada |
| `mundo.oculto['armas_var/podre/IID'] = chave do efeito` | 3 | o ponto `conserto` (parte 1) |
| `mundo.oculto['armas_var/boca/IID'] = dia`, `['armas_var/soleira/IID'] = {onde, dia}` | 1 | `aplaina`; na noite, ou ao tirar |
| `it['tipo_fino']` | 1 | nunca (só em `obra.nasce`, e nas peças novas do mundo) |

## 3. PARTE 1: `armas_var.py`, `tabelas_armas_var.py`, `provas_armas_var.py` (D §2, 3, 4, 7.1, 12)
### 3.1 As linhas no motor (só a parte 1 mexe em arquivo que já existe)
| onde | o quê |
|---|---|
| `luta.guarda_de` l.334 | o corpo de hoje calcula `(b, p)`; antes de devolver, `if S.get('var'): return armas_var.guarda(S, f, b, p)` (por `sys.modules`, como `_manso`). `guarda`: com `av['guarda_tira'] = [quanto, até a rodada]` válido, `b = max(0, b - quanto)`; com o escudo no chão ou cravado, a guarda é só o `aparo` da arma. Quanto: machado 8; martelo na 1ª no escudo, metade; na 2ª e a barba na arma, 999. É pura: não escreve. A Defesa cai junto, porque `defesa_de` chama `guarda_de`: **não repetir em `luta.fixo`** |
| `luta._golpe` l.626 | `gb, gp = guarda_de(S, e)` + `if S.get('var') and gv.get('sem_guarda'): gb = 0` (senão o malho erguido e o mangual saem "aparado", e a Aparadora e a Riposta disparam) |
| `luta._decide`, a linha `if acao == 'folego' or f['fol'] < min(custo, f['folmax']): return ('folego',)` | trocar por `if acao == 'folego' or f['fol'] < min(custo, f['folmax']) and not (S.get('var') and _teima(S, f)): ...`; e a linha de cima (a da única `sem_folego`) fica como está |
| `luta._decide`, antes da linha `if f['sem_arma'] and (not colado ...` | `if f['sem_arma'] and S.get('var') and (r := _busca(S, f)): return r` |
| `luta.py`, junto de `_rea` | `_teima` e `_busca`: atalhos que chamam `armas_var.teima/busca` se o módulo existe |
| `luta.ordem` l.~2282 (a lista da recusa final usa `_rea("ordens_da_etapa", ...)`) | somar `armas_var.ordens_da_etapa(S, f, dito)` |
| `oficio.py` l.2182 | depois do `da(...)` de `materiais`: `x = armas_var.na_peca(E, pid, x, op)` por `estado.da_etapa('armas_var')` |
| `oficio.ferramentas` l.205 | depois do laço: se `out['martelo'] is None` (ou de categoria menor), o dois ofícios: `(id, dict(it, cat=max(0, it['cat']-1), efeitos=[]))`. É cópia: quem gasta durabilidade usa o `id` |
| `tabelas_palavras._OBRA` l.11 | acrescentar `'tipo'`; e `PALAVRAS['armas_var']` com os cinco comandos |
| `mercado._feitio` l.381 | acrescentar `it.get('tipo_fino')` no fim da tupla |
| `magia_mundo.py` l.341, 806, 902 · `alquimia.py` l.289 | `T.FAMILIAS[it['familia']]['golpe']` → `armas_var.golpe_de(it)`. `mare.py` l.185 trata de tupla sem peça: fica |

### 3.2 As funções
- `p_peca(it, w)` (gancho `ficha.peca`): só com `'dado' in w and it.get('tipo_fino')`. Troca `golpe`; `w['mult'] *= n['dano']` nos que ferem menos (quebra-lâmina, soleira, dois ofícios); azagaia: `alcance=1, haste=False`; quebra-lâmina: `aparo = T.BON[cat] + 2`. A peça quebrada refaz `mult` sozinha em `luta._gasta`. **`w['atira_colado']` não vai aqui:** põe-se em `luta.abre`/`luta.turno` de quem tem o jeito da besta (depende da mão).
- **As quatro ordens de D §2.1.** `sacar`: troca `f['arma']` com `f['arma2']`, zera `recarga`, `sem_arma`, e chama `segue_mao` e `refaz`; quem empunhava a `arma2` por troca do motor (tiro colado) continua. `laçar`: `av['laco']=True`; `tomar`, dentes, raio 3 e martelo na 2ª perguntam `solta_arma(S, e)` (única porta que derruba a arma), que devolve False com laço, com `fincou`, com punho e em bicho. `largar o escudo`: `escudo_fora='chao'`; o dict do escudo não sai de `f` (o motor o lê em dez lugares).
- **Espada:** a troca escreve `f['arma']['golpe']` e guarda `av['golpe0']`: a matriz de armadura do motor lê `w['golpe']` antes de qualquer ponto. O 7/10 do pomo vai em `p_dano`; o −3 e o escudo que não apara, em `p_fixo('defesa')` até o próximo turno (`av['guarda_tira']` não serve aqui: `guarda` olha `modo` e o turno, e devolve o aparo da espada). O sabre não tem as bocas (`perde`).
- **Maça.** `teima(S, f)`: modo `teimar` (jogador) ou regra do robô, `not f['chao']`. A conta que já provei, em `golpeou` e em `errou` de golpe do dono: `falta = w['folego'] - max(0, a['fol']); if falta > 0: PV -= round(.02 * pvmax * falta) (para em 1); a['fol'] += falta`. O motor desconta o fôlego DEPOIS do golpe, e assim ele para em 0 em vez de afundar. Acerto: `p_fixo('acerto')` devolve `+T.SEM_FOLEGO` com `fol <= 0`, mais a pena do braço ferido. Quem começa o turno sem fôlego tem uma ação só (motor): é parte do preço. No modo `respirar`, nada.
- **Machado:** em `errou` com `S['gv']['aparado']`: `av(e)['guarda_tira'] = [8, S['r']]`. Até o fim do turno do dono, `av(a)['barba'] = [NOME, turnos_n]`: −4 contra qualquer outro.
- **Martelo.** Troca o dano por metade em `p_dano`; em `golpeou`, a peça é a de `ordem` (`e['partes'][parte]['item']`, `e['escudo']['item']` ou a arma): `it['dur'][0] = max(1, it['dur'][0] - ceil(.15*dur[1]))`. **Nunca `_gasta_armadura` aqui** (ela quebra). `racha` por `reacoes.racha(S, e, parte, 2)`; "até o fim da luta": `rodadas=99`. Conta por peça em `S['martelada']`. `feito_por` igual ao `id` de quem malha: começa na segunda (leia o campo da PEÇA, nunca a marca: `05_SO_O_MESTRE.md` 3).
- **Alabarda.**
```python
def fechada(S, e):
    a = e.get('av') or {}
    return e['estado'] == 'pe' and not e['chao'] and e['reac'] > 0 and a.get('firme') and a.get('x_t') == e['x'] and jeito(S, e) == 'alabarda'
p_barra: not L._no_ar(S, f) and any(e['x'] == nx and fechada(S, e) for e in L.inimigos(S, f))
p_pisou: para cada fechada(S, e) com abs(de - e['x']) <= 2 < abs(f['x'] - e['x']): e['reac'] -= 1; L.golpe(S, e, f, w, livre='a cancela'); return f['estado'] != 'pe'
luta.turno: a['firme'] = a.get('x_t') == f['x']; a['x_t'] = f['x']      # em abre: firme=True
```
  O golpe livre do recuo (`_golpe_livre`) já gastou a reação de quem estava colado: não há dois. A barra só trava quem quer a CASA dela: no corredor cheio, `_livre` devolve '' e o robô que não alcança ninguém perde o turno com `resguardo`; o robô de grau 0 faz isso no máximo uma vez, depois `decide` o manda bater ou esperar (parte 2).
- **Malho.** `p_dado` (10): se o malho cai neste golpe, `gv['sem_guarda']=True`; `p_fixo('defesa', f=alvo, w, alvo=dono)`: `-guarda_de(S, f)[0]`. Na pilha, +.60. Um turno em `av['malho'][0]`; `golpe do turno em que ergueu` é o comum. Perde-se em `golpeou` quando o dono levou 10%, e com ordem que não é atacar (confira em `luta.turno` a ordem de cima, não em `luta.ordem`: o jogador pode mudar de ideia).
- **Arco.** O código da corda (rodado):
```python
def p_vai_lancar(S, f, k, alvo):
    for a in L.inimigos(S, f):
        q = (a.get('av') or {}).get('corda')
        if not q or q[0] != f['nome'] or q[1] != 'lanca' or a['estado'] != 'pe' or a['sem_arma'] or not (w := L.arma_de(S, a))['distancia'] or not any(x[0] is f for x in L.alvos(S, a, w)): continue
        av(a).pop('corda'); pv = f['pv']; r = L.golpe(S, a, f, w, livre='a corda'); a['fol'] -= w['folego']; a['recarga'] = w['recarga']
        if r and r['e'] is f and pv - f['pv'] >= .08 * f['pvmax']: return 'a flecha chegou antes'
```
  O laço sai no primeiro que corta; duas cordas no mesmo mago gastam-se em ordem. `livre='a corda'` é golpe do dono (lei 1). Se a flecha o derruba, `return` também: o motor confere `estado` na volta. O feitiço LONGO passa pelo ponto ao começar, e não ao soltar (`magia.py` l.1260): dito na tela, a corda o pega no começo. `se anda`: em `p_pisou`, só com `S.get('anda') == f['nome']`; feriu → True (para ali).
- **Besta.** `luta.arma_de` e `luta.alvos` já leem `w['atira_colado']`. Falta o robô: atirador não comandado e colado recua (`_decide`, "o atirador se afasta de quem colou"): a parte 2 o corta em `luta.decide` com a besta carregada. Recarga com colado custa 2: em `p_turno`, com inimigo colado, `recarga > 0` e não `av['rec2']`: `f['recarga'] += 1; av['rec2'] = True`; `rec2` sai quando a recarga chega a 0. O motor gasta uma ação por ponto (`('recarrega',)`), e o ajudante tira um ponto com `carregar a besta de NOME`.
- **Tomar.** `p_acao('tomar')`: `r = bate(S, f, e, f['punho'], livre='na mão')` com `av['mudo']=True` durante o golpe (`p_dano` devolve 0); acertou `e` → `solta_arma(S, e)`; `av(e)['arma_em'] = f['x'] + 2*L.frente(f)` recuado até uma casa sem parede; `e['atv_fora']=True`. Errou: `L._golpe_livre(S, f, 'na mão errada', quem=[e])`. Frasco ou dose: tira 1 de `e['carga'][bem]` e põe em `f['carga']`, o mais caro que cura ou que ele ia beber.
```python
def busca(S, f):                       # em _decide, só com sem_arma
    c = (f.get('av') or {}).get('arma_em')
    if c is None or f['chao']: return None
    if f['x'] == c: return ('av', 'pega')          # até colado; luta.acao zera sem_arma, atv_fora, arma_em e refaz a conta
    o = S['ordens'].get(f['nome']) if f.get('controla') else None
    if f.get('arma2') or L._nao_anda(S, f) or (o and o.get('acao') not in ('atacar', 'segurar')): return None      # tem com que lutar, ou o jogador mandou outra coisa
    s = 1 if c > f['x'] else -1
    return ('anda', s, True, None) if L._livre(S, f, f['x'] + s, True) else None
```
  O motor só diz "apanha a arma" (`('pega',)`) sem inimigo colado e sem `atv_fora`: por isso a ação é nossa. **A ordem do jogador não se toca:** `atacar Rui` continua em `S['ordens']`, e ele luta de punho ou reserva até lá. Ordem `var` que já não pode (o malho no chão): `luta.acao` diz, chama `L._para(S, f, txt, so_controlado=True)`, faz `f['_uni_mais'] = 1` e devolve True: a ação volta, e a ordem de baixo age. Não há laço: `_acabou` já a tirou da fila.
- **Menor proteção** (`p_protecao`, 90): fatores da besta (.5 a 1 casa), do bico (.5 em malha, placa e casca) e da sombra 3.
```python
def protege(prot, S, a, e, w, pc):
    fs = [x for m in partes for x in (m.p_fator(S, a, e, w, pc) or ())]      # [(fator, piso ou None)]
    if not pc or not fs: return prot
    b = pc['rd'] * T.MATRIZ.get(w['golpe'], {}).get(pc['material'], 1) / (2 if S['gv']['crit'] and not L.tem(e, 'couraça') else 1)
    return max(.01, min([prot] + [max(T.NU, b / 4 if p is None else 0, b * x) for x, p in fs]))
```
  Não desfaz o produto que as áreas 2 e 3 já fizeram antes (elas partem do que chega): só garante que o nosso não multiplica.
- **Tipos.** Sabre: em `golpeou`, se `a['x'] != av(a)['x_t']` (a casa do começo do turno), `nx = e['x'] + frente`; pergunte `reacoes.pode_saltar(S, a, nx)`, `L._livre(S, a, nx, False)` e passe por `materiais_defeito.salto(S, a, nx)`; ponha `a['x']` e chame `L._pisou(S, a, de, anda=a['nome'])`. "Cercado" para o próximo aliado: `e['golpeado'].append([a['nome'], False])` já é isso, se ele ainda não está lá. Mangual: `erro >= 8` lê `S['gv']['falta']`; o golpe no aliado é `L.golpe` com `livre='a bola que volta'`, nunca recursivo (confira `gv['livre']` antes). Gola: `reacoes.poe(S, e, 'preso', 1, a['nome'])` renovado no turno do dono, ordem que gasta a ação; "cai vivo": `luta._manso` (l.1059) já é a porta da peça que não mata; some-lhe `or armas_var.manso(S, e, w)` (linha `(variedade)`), que diz True com a gola. E `e['morte'][0] = 3` já o deixa firme. O filete de fogo e o veneno passam por fora dela: é o par de D §8.
- **Forja.** `na_peca`: só `tipo == 'arma'`, chave de `TIPO` e família batendo; sem a página `hab/tipo-X`: `sys.exit("um feitio que você viu e não sabe: ?")` antes de gastar; nome que não existe: a MESMA frase (senão a recusa ensina quais existem), e atrás dela a lista dos que ele sabe. `obra.materia`: soma `mais` (metal ou madeira da categoria da obra). `obra.abre`: `o['pede'] += 1`. `obra.nasce`: `it['tipo_fino'] = o['peca']['tipo_fino']`, e `materiais._materia`/`_nasce` não se tocam. O voto da lâmina avisa antes de forjar e de vestir (`golpe_de`).
- **Comandos** (D §9), `virada` (tipo fino das peças novas do mundo, 1 em 5, por `sorte_fixa('armas_var|tipo|IID')`): só pode ser ao nascer; e `['item','nasce']` tem uns 30 autores. Num lugar só: em `estado.py` l.1077, depois da cópia, `if G.vale(E) and it.get('tipo') == 'arma': armas_var.nasce_do_mundo(E, it)` (não em peça com `obra`, `feito_por` do jogador, nem em `entrada`). É a mudança mais larga da parte: prove que com o marco e sem sorte a peça é igual.
- `efeitos_entrada(E)`: as quatro coisas de D §12, **uma por vez**: devolve só a primeira e grava `fila.marca_ef(E,'armas_var',k)`; as outras saem em `virada` com `fila.vez`. Se `fila.vez` nega, `fila.espera_ef` e nada nasce.

### 3.3 A ordem de fazer
Esqueleto de §2 (e avise as outras partes) → linhas do motor → B0/B2 iguais → os 12 jeitos, um por vez, cada um com a prova na cena → os 8 tipos na luta → a forja e o mercado → `opcoes`, `linha`, `esconde`, páginas → comandos, soleira, entrada → varredura.

### 3.4 As provas (cada uma falha sem o código; confira tirando-o uma vez)
| prova | falha sem |
|---|---|
| forma: 12 e 8 chaves, `sinal, faz, ruim, resposta, quer, robo, n, cena` cheios; todo `n` lido no código (mude-o e meça que algo muda) | número morto |
| sem marco, sem `var`, e com `var` e mão 0: `S` inteiro igual byte a byte, 200 lutas de cada, sementes fixas, contra a mesma luta com os ganchos de `armas_var` tirados de `G._REG` | gancho que rola dado ou cria `av` à toa |
| olhar não muda: `luta` jogada com `leitura.linhas` a cada parada e sem ela, mesmo resultado | pergunta que escreve |
| salvar e abrir entre rodadas (`json.loads(json.dumps(S))`) dá a mesma luta | tupla, chave inteira, objeto guardado |
| cada jeito com e sem, mesma semente, na cena: +4 a +10; no duelo comum −1 a +5; onde não serve ±1 | o jeito |
| as 8 armas de guerra entre si 35 a 65; as 4 outras não caem mais de 2 contra a tabela do §0 | o malho erguido e o martelo fortes demais |
| malho: 300 golpes de malho erguido em escudo, nenhum "aparado", nenhuma Riposta; −3 na Defesa; cai com 10% | a linha de `sem_guarda` |
| Cancela: corredor de 2 e de 3, cheio dos dois lados, 200 lutas: nenhuma passa pela casa; ninguém leva dois golpes por saída; a luta acaba (rodadas ≤ sem ela + 2) | `barra`, reação gasta |
| adaga: em três contra um, o +3 dos outros aparece no log e na chance da tela | o `ruim` |
| **arma tomada com ordem na fila:** `atacar`, `segurar`, `recuar`, `atacar` + técnica com `sempre`, `erguer o malho`, `lancar`: depois de tomada e recuperada, a fila é a mesma; ações por turno ≤ as do motor; 0 laços em 500 lutas | `busca`, `_uni_mais` |
| corda: quem perdeu o feitiço tem a mesma Mana e uma ação a menos; ≤ 1 feitiço cortado por corda; quem morre da flecha não lança | o ponto |
| proteção ≥ base/4 e nunca o produto: besta colada + racha + Perfura | ordem 90 |
| malhar nunca deixa a peça em 0; a durabilidade volta ao mundo igual | `max(1, ...)` |
| tipos: neutro −3 a +3; cena +5 a +10; cena ruim −5 a −10 | cada tipo |
| forja: `tipo=` de família errada, sem página, sem madeira; com tudo, a peça nasce com o campo e o preço da família; duas lojas não juntam sabre com espada | `_feitio` |
| a chance da tela = a frequência medida (400 dados por ordem) para tomar, sacar, gola, soleira | conta escrita duas vezes |
| soleira, mil noites: 25 ± 8 inocentes; com aviso, 5 ± 4; ninguém morre no tiro | |

## 4. PARTE 3: `armas_ess.py`, `tabelas_armas_ess.py`, `provas_armas_ess.py` (D §6, 8)
### 4.1 A porta
```python
def fala(S, a, e, w, dano, parte, ess=None):
    gv = S.get('gv') or {}
    if gv.get('extra') or (gv.get('livre') and gv['livre'] not in DO_DONO): return      # DO_DONO = ('a corda', 'o malho')
    x = ess or gv.get('fora') or w.get('ess_fala')
    if not x or w.get('fera_nua') or e.get('nucleo_oposto'): return
    k, n = x; n = max(1, n - 1) if (aess(a).get('baixa') == w.get('item') and n > 1) else n
    if liga_com_virtude(S, w): return                                   # lei 9
    if S.get('rx_foi') == [e['nome'], k]: return                        # lei 3
    if (q := reacoes.calada(S, a, k, 'arma', e)): diz1(...); viu(...); return      # lei 4
    m = nivel_que_pode(S, a, e, k, n)                                    # lei 5: desce enquanto o de cima está gasto, espera ou já ensinou aquele corpo
    if m: LEI[k](S, a, e, w, dano, parte, m, num(k, m, w['cat'])); materiais_defeito.usou(S, a, k)
```
`num`: posição na tupla pela categoria (`n1`: cat 1, 2; `n2`: 3, 4; `n3`: 5, 6, 7), valor único para todas. `LEI` é um dict de 24 funções de 3 a 10 linhas; `caiu`, `errou`, `fixo`, `pilha`, `cura` etc. têm dicts iguais. **"Nunca dois estados num golpe":** toda `reacoes.poe` da área passa por `poe1(S, ...)`, que olha e marca `S['gv']['estado']`; a parte 1 usa a mesma para a gola e a azagaia.
"De quem ela derruba" (`p_caiu`): `a = L.por_nome(S, e['agressor'])` e o golpe aberto é dele: `S.get('gv')`, sem `livre` nem `extra`, e `aess(a)['bateu'] == [S['r'], e['nome']]` posto em `p_dado`; senão o filete e o veneno contariam como golpe.

### 4.2 O defeito de verdade
Três origens, nesta ordem: matéria com nome → **já é cobrado pela área 1** (não repetir). Parte de chefe tirada (`MATERIAL[m]['de'] == 'chefe'` e `not it.get('dada')`) e essência de NÚCLEO → **é nosso**. Alma do casamento → a área 1 também já a cobra (`materiais.cobradores`). Coro daquela essência → cala. Arma calada → cala.
```python
def generico(S, f):      # [(essência, matéria ou None, dose, chave)] do que a arma da mão cobra agora
    w = L.arma_de(S, f); k = w.get('item'); it = S['itens'].get(k); out = []
    if not it or f.get('bicho') or k in ((f.get('av') or {}).get('calada') or ()): return out
    coro = {x[0] for x in (f.get('ess') or {}).get('coro') or ()}; m = it.get('materia_de'); r = MAT.get(m)
    if r and r.get('de') == 'chefe' and not it.get('dada') and materiais.cobra(it): out.append((r['essencia'], m, materiais.dose(it), k))
    x = essencias._nucleo(it)
    if x and x not in {y[0] for y in out}: out.append((x, None, 1, k))
    return [y for y in out if y[0] not in coro]
def cobrei(S, f, y, o_que, quanto):      # toda perda passa aqui
    ess, m, _, k = y
    (D_.sofreu(S, f, m, o_que, quanto, k) if m else D_.tirou(S, f, k, o_que, quanto))
```
A área 1 vê as peças pelo próprio `cobradores`: confirme, com uma peça de chefe no mundo gravado, que ela não cobra a mesma perda (o `pecas()` dela só tem regra para as matérias que conhece; o texto do defeito de chefe é o genérico). Quando o defeito é acerto, Defesa ou alcance, não há `o_que`: use `'=a tocha é você: +4 para acertar'` uma vez por luta, com o número, no instante em que valeu.

| essência | onde cobra, e o número (× dose, arredondado) |
|---|---|
| fogo | `fixo('defesa')` no escuro: devolve a pena de `T.TEMPO['escuro']` (golpe 4, tiro 8) contra quem ela pesa |
| gelo | `errou` com `gv['aparado']`, dono de qualquer dos lados: mais 1 de durabilidade da arma (`L._gasta(S, dono, w, 1)`), e `cobrei(..., 'dur', 1)` |
| raio, água | `luta.feitico` elemento raio: ×1,25. O céu e a estiagem: `magia_cena`/`ceu` só se o ponto existir |
| terra | `reacoes.pode_saltar` não tem gancho: recuse em `luta.recusa` a ação de salto e em `passagem`/sabre pergunte `prende_no_chao(S, f)`; `f['sola'] -= 6` em `abre` |
| vento | aparo −2 (`fixo('defesa')`); `luta.bateu`/`pisou` sem `S['anda']`: 1 casa a mais por `_desliza`, uma vez por empurrão |
| peso | `abre`: `f['fol'] -= 1` |
| sal, vazio, podridão | `luta.cura`: ×.80; poção e bênção ×.50; aliado colado ×.75 |
| luz, som | `C['surpresa']` do lado dele cai em `luta.cenario`; o que dorme acorda |
| sombra | sol alto (a mesma pergunta de `elementos.surdo`/`ceu`): `ess_fala` dorme |
| silêncio | `luta.recusa` do brado (`('hab', 'brado…')`, `('animar',)`), e a ordem `grupo:` do comandado, que não passa por ponto nenhum: a linha `(variedade)` vai em `luta.ordem`, no ramo `grupo`. **Não usar `f['sem_voz']`:** ele é do chumbo-mudo e cala também o feitiço |
| vida | o dia: `virada`, 7 dias sem uso nem óleo → `peca/IID.dorme` |
| tempo | `luta.turno`, `turnos_n == 3`: `menos_acao` |
| sorte | depois de crítico seu: próximo golpe −4 (`fixo('acerto')`, limpa em `p_dado`) |
| passagem | abaixo de 1/4: casa ±1 por `L.D.d(2)` |
| espinho | `abre`: 2% do PV máximo |
| elo | `caiu` de aliado colado: 5% |
| veneno | `errou` com `gv['falha']`: envenena o dono |
| sangue | `fecha_rodada` sem ferir: 1% |
| fome | da 5ª rodada, sem ferir: 1 de fôlego |
| mente | o dia: ferida grave ou morte → `ponto bloco`, sono ×.5 naquela noite, por `D_.cobrou(E, it, 'sono', q)` |

### 4.3 O que é difícil, resolvido
- **fogo 3 (casa acesa)** e **sal 3 (risco)**: `S['av_casa']`. Entrar cobra em `pisou`, ficar cobra em `fecha_rodada` (uma vez por rodada e pessoa). A acesa é a conta única da 7: com `_mod('elementos')`, chame `elementos.acende(S, x, rodadas, dono)` e não grave nada. O sal só responde em `barra`, e para `L.tem(f, 'sem vida')` ou `imaterial`.
- **gelo 2:** dois golpes no mesmo alvo: `aess(a)['par'] = [NOME, rodada]`. Se `gelado` reagir (área 2), a lei 3 já cala.
- **raio 3, larga a arma:** `solta_arma` da parte 1; a arma fica aos pés (sem `arma_em`; o `pega` do motor serve).
- **vento 3:** em `p_errou(S, a, e, w)`, `e` é o dono: só se `not gv['livre'] and not gv['extra'] and not w['distancia'] and L.dist(a, e) <= 1`; `L.golpe(S, e, a, w_e, livre='o vento', extra=True)`. O contragolpe leva `extra`: nem fala, nem chama o vento do outro. Sem laço.
- **sorte 1 e 2:** `p_dado(j, S, a, e, w, df, bon)`, com `chamou` posto: só rola de novo se `j['total'] < df and not j['crit']`: `return L.jogada(bon, L.faixa_critico(w))`. **2 em ALVO:** o dado de `a` contra o dono, se passou. **3:** guarde só `[j['total'] - bon, crit, falha]` do último dado do dono; na troca `dict(total=guardado + bon, crit=..., falha=...)`. O `bon` do ponto é tudo o que já está no total.
- **tempo 2:** em `luta.rodada`, `f['ini_mod'] -= 100` e `av['ini_volta']=100`; devolva em `luta.fecha_rodada`. `ini_mod` é da ficha: não devolver estraga a luta toda.
- **água 2, som 2 (o aparado que passa; o eco):** dano por `fere`, e só `som` chama `reacoes.toca(S, a, e, 'som', q)`.
- **silêncio 3:** marca `aess(a)['sem_som']`; os testes de coragem são do motor (`_cai`, `_moral`) logo depois de `luta.caiu`: ponha `S['av_calado'] = e['nome']` e, em `luta._moral`, **uma linha `(variedade)`** no topo que devolve se o motivo é `lider_caiu` ou `metade_caiu` e a marca vale nesta rodada. Peça-a à parte 1.
- **fome 3, podridão 3:** na luta, o efeito sai dos `efeitos` do dict de luta da vítima (`arma`, `partes`, `escudo`, `fontes`: todos os que têm o mesmo `item`), e fica guardado em `aess(a)['comeu']` / `av(e)['podre']`. Os efeitos passivos já somados na ficha (`folmax`, `def_fixa`) não se desfazem: a lista `COME` da tabela só tem os que o motor lê na hora (os de `w['efeitos']` e os que passam por `luta.efeito`). Para o mundo, só a podridão: `armas_var/podre/IID`. Na luta seguinte, `ficha.gente` marca `F['av_podre'] = {IID: chave}` (só se há) e `luta.abre` 20 tira o efeito. O ponto `conserto` apaga. Nunca apelão, e nunca o que ele não viu (fome).
- **passagem 3:** estender o alcance só para um golpe por rodada é um `decide`/ordem (`atacar NOME` a mais de 1 casa vira ação `av_ess/atravessa`), não um `w['alcance']` maior: este mudaria o golpe livre e a linha.
- **mente 1:** a parte é o `T.ONDE[D.d(10)]` de `_golpe`, depois do acerto. Escreva `S['gv']['parte']` em `p_dado` e peça à parte 1, logo depois daquela linha: `if S.get('var') and gv.get('parte'): parte = gv['parte']; pc = e['partes'].get(parte); vestida = bool(pc and inteiro(S, pc['item']))      # (variedade)`. O `D.d(10)` continua rolado: o fluxo de dados não anda.

### 4.4 `chamar tempo e ORDEM`: a ordem que não some (trecho rodado)
Achado do protótipo: `L.ordem(S, 'A: recuar')` no meio do golpe põe uma ordem que **fica**, e o `atacar` do jogador nunca volta. Só as ordens de `L.UMA_VEZ` se devolvem sozinhas.
```python
# ao chamar: valida na cópia (G.de_lado), guarda só o texto. Recusa agora o que a ORDEM recusaria.
# p_errou, golpe do dono, sem livre nem extra, primeiro golpe do turno em que vale, e not a.get('_a_mais'):
t = aess(a).pop('tempo', None)
if t and a['estado'] == 'pe' and not a['chao']:
    usa(a, 'tempo'); a['fol'] += w['folego']; a['_uni_mais'] = a.get('_uni_mais', 0) + 1       # o motor desconta o fôlego depois: fica o de antes
    if a.get('controla'):
        era = S['ordens'].get(a['nome']); L.ordem(S, f"{a['nome']}: {t}"); n = S['ordens'].get(a['nome'])
        if n is not era and not L.de_uma_vez(n):
            S['ordens'][a['nome']] = dict(acao='var', ac=['av_ess', 'agora', n['acao'], n.get('alvo')], diz=t, antes=era)      # sai uma vez; _acabou devolve `era`
    else: aess(a)['agora'] = t          # o robô: p_decide a lê primeiro
```
`agora` em `luta.acao`: `recuar` → `L._anda(S, f, -L.frente(f), recuo=True)` e `f['fol'] -= 1`; `folego` → o mesmo que o motor (1d + resguardo); `atacar X` → `bate` se alcança, senão anda; `guardar`/`segurar` → postura e resguardo. Um `L.ordem` que saia com `sys.exit` ali derrubaria a rodada: `try/except SystemExit`, e aí a ação só volta. Arco: `recarga` volta ao que era. O que era `lancar`, `fazer`, `usar`: já é de uma vez, fica como veio.

### 4.5 Jeito com essência e a soma
D §8 vira `PAR = {(jeito ou tipo, essência): função ou 'cala'}`, consultado **antes** de `LEI[k]`: um dos dois no mesmo golpe. A medida: jeito + essência ≤ teto da essência + 6; na `cena` errada ≤ +2; com a RESPOSTA, menos de um terço do ganho.
Se um par passar do teto, desce-se o `n` da essência, não o do jeito.

### 4.6 As provas
| prova | falha sem |
|---|---|
| 24 chaves iguais às de `tabelas_essencias.E`; `marca` e `quer` sem repetir; `n1/n2/n3` com 1, 2 ou 3 valores | |
| calada = a mesma arma sem essência, luta inteira igual (mesma semente) | `gasto=True` na conta |
| cada essência × nível: a cena, com e sem, mesma semente, dentro do teto da categoria (3, 5, 9, 11, 15, 20, 24) **com o defeito cobrado**; e só o defeito, 1 a 3 | `fala`, `generico` |
| parte de chefe (mundo com `chefes.registra`) e núcleo na arma: o defeito sai no log com número, a conta bate com o PV perdido, `dada` não cobra, coro cala; essência+defeito ≤ teto | `cobrei` |
| RESPOSTA posta à mão (molhado contra fogo, sem metal contra raio…): ganho < 1/3 | `calada` |
| 600 golpes de Lendária e Épica com cada jeito: no máximo um estado por golpe, no máximo uma fala, `S['rx_foi']` cala | `poe1`, lei 3 |
| vento contra vento, 300 lutas: nunca mais de n3 contragolpes por rodada e dono | `extra` |
| **tempo:** `atacar` na fila + `chamar tempo e recuar / folego / lancar K / sacar / tomar a arma de X`: a fila volta igual; fôlego igual ao de antes; uma volta por chamada; acertou, não gastou | §4.4 |
| `baixar`, guardar e gastar cedo: nenhuma das três é a melhor em todas as cenas | |
| `ini_mod`, `alcance`, `golpe`, `efeitos` voltam ao de antes no fim | devolver |
| soma: matéria + núcleo + trio + jeito ≤ 1,6 da melhor peça | |

Ordem: porta, conta do corpo e defeito → fogo, veneno, sangue, gelo, sal → as de estado → as de `chamar` → `PAR` → medidas.

## 5. PARTE 2: `armas_olho.py`, `tabelas_armas_olho.py`, `provas_armas_olho.py` (D §5, 7.2 e a coluna `robo`)
- `reconhece(S, f, a) -> 0..3`, pura: `f['maestria']` da arma na mão (`w['mao']`), `av['conhece'].get(a['nome'])`, `S['av_viu']`; bicho por `f.get('instinto')`; `cego`/`confuso` por `reacoes.esta`; escuro sem luz nem visão; `licao` do desafeto. Arma sacada no meio: `av(a)['sacou'] = chave`, e quem não é grau 3 desde sempre começa em 0. Arma calada: vale a família, nunca o sinal.
- `p_decide(S, f, pagou)`, nesta ordem, e **sempre `None` se nada serve** (o motor decide como hoje): (1) `aess['agora']`; (2) gola que segura, corda que espera; (3) a RESPOSTA, se grau ≥ 2 e `S['r'] - av.get('resp_r', -9) >= 2`; (4) `p_robo` do próprio jeito (parte 1) e da essência (parte 3); (5) o que não faz (grau 1). Escreve `av['resp_r']` só quando a ação sai (em `luta.acao`), senão a leitura e a tela a gastam. `p_robo(S, f)` devolve a tupla ou None e não escreve.
- `luta.decide` corre **antes** do fôlego, do levantar e do recuar (`_decide` l.~1390) e só em quem não é comandado: confira `f['chao']`, `f['fol']`, `f['acuado']`, `f['abalado']` antes de mandar gastar; e nunca `('golpe', e)` que `alvos` não dá.
- Resposta por jeito: o tipo fino usa a `resposta` do TIPO. Ação em `('av', 'livrar')`, `('av','lacar')`, `('anda', …)`, `('golpe', e)`, `('av','largar')`. **Machado e largar o escudo:** não gasta ação: faz-se no `p_turno` do dono do escudo, e a frase sai ali, antes da ação dele.
- A frase, `p_ato(S, f, ac)`: devolve o par (singular, plural) de `CONTRA` com `{a}`; a mesma tupla que o `decide` devolveu tem de levar o porquê: `('av', 'livrar', NOME, 'contra:adaga')`. Para `('golpe', e)` e `('anda', …)`, que são do motor, guarde `av['porque'] = [turnos_n, chave]` escrito em `decide`: `decide` não é pergunta, a leitura roda numa cópia.
- `av_olha` em `luta.cenario` (tem `E`): só `nome_lamina._rec(E, iid)['feitos']` ≥ 3, título, ou cat ≥ 4; quem mora onde `nome_lamina.chegou(E, onde, dia, lid)`. Um por pessoa. O dado é `sorte_fixa(E, f'armas_var|olha|{iid}|{NOME}')`. `medo`: `f['medo_fontes']['armas_var']`. `cobiça`: `f['cacado']` se vazio. `a mão`: `feito_por` de peça em uso é `id` de alguém do outro lado. A linha do quadro, para peça imitada, diz o que a MARCA diz (`estado.sinal`), e a conta usa `feito_por`.
- **A ferida.** `p_depois(E, S)`: para cada morto com `id`, o último golpe de essência acordada (parte 2 anota em `p_golpeou`: `e['av']['ferida'] = [ess, n, IID, familia]`, só se `ess_fala`): `mundo.oculto['armas_var/morto/PID']`. Um morto por luta basta para o teste de peso; todos os que têm `id` se gravam. `le CORPO` com `teste.rola(E, 'ler a ferida', 'Percepção', 26, mais=mão de forja)`, chance dita antes. `quem_faz`: peças vendidas no último ano (`peca.vendida`, `obras`) daquela essência; arma Incomum nunca acusa. As duas coisas de `05_SO_O_MESTRE.md` 1 e 5 leem `tabelas_segredo.ARMAS`.

| prova | falha sem |
|---|---|
| `reconhece` não muda `S` (compare o JSON antes e depois), 5.000 pares sorteados, 0 a 3, bicho 0 | |
| a resposta (grau 3 contra 0) tira de metade a todo o ganho do jeito, e nunca passa de −2 | `CONTRA` |
| toda ação devolvida é aceita pelo motor (nenhum turno perdido por tupla estranha), 1.000 lutas das 12 × 12 com grau 2 | |
| a frase sai ANTES do ato, e nomeia só o que se vê; a tela nunca diz o que a corda espera | `ato`, `esconde` |
| `resp_r`: a resposta ao mesmo dono uma vez a cada 2 rodadas; jogar com a tela aberta e fechada dá o mesmo | |
| 60 lutas do mundo gerado: jeito em 50 a 90%, resposta em 15 a 45%, fama olhada < 10%, lei chamada 0,3 a 2 vezes | |
| assinatura: grava, lê até 3 dias, some aos 60; antes do marco, nada; arma calada, nada | |
| `le` e `revista` de peça que ele não conhece: "?", e a recusa não diz a essência | |

Ordem: `reconhece` e provas → `CONTRA` com as respostas da parte 1 → `p_robo` → `av_olha` → a ferida → os segredos.

## 6. MEDIR SEM GASTAR A MÁQUINA
- Sempre em pares, com a **mesma semente** nos dois braços (`_R.seed(s)` antes de cada `luta.duelos`; molde: `mede` em `provas_materiais_mundo.py`). 400 pares dão uns ±3; diga o erro na linha e não julgue número de margem 1 com 200 lutas.
- A medida longa (`provas_armas_*.py medir N grava [CHAVE]`, em segundo plano, partida por chave) grava `medidas_armas.json` com `medidas_feras.carimba([(arquivo, marcador), …], tabelas…)` no seu próprio arquivo (copie `medidas_feras.py`, não escreva no dele). A prova curta exige que o carimbo seja o de agora e que cada número esteja na faixa: é o que pega a **medida velha**. 24 × 7 × 3 × 400 pares são umas 3 h de um processador: só `(essência × 7 categorias)` no nível 40, e 13 e 80 nas três categorias do meio de cada nível.
- Prova curta: até 60 s de processador para a área inteira (20 s cada parte).
- Provas velhas a rodar, em segundo plano, uma de cada vez: `provas_estados_var.py`, `provas_feras.py`, `provas_materiais.py`, `provas_materiais_mundo.py`, `provas_ganchos.py`, `provas_luta_cli.py`. A bateria é do integrador.

## 7. A VARREDURA (cada parte faz a sua; a 1 faz a do conjunto)
1. `pyflakes` não está instalado: confira os nomes com um script curto (`ast`: todo `Name` lido tem de estar no módulo, na função ou em `builtins`; todo `modulo.nome` importado passa por `getattr`); todo `ponto` em `ganchos.PONTOS`; assinatura conferida com `inspect.signature` das funções de fora (`reacoes.poe(S, e, estado, rodadas, de, casas=2)`, `racha(S, e, parte, rodadas=2)`, `toca(S, a, e, ess, dano=0, w=None, parte=None)`, `calada(S, f, ess, uso, alvo=None)`, `feras.toca(S, a, e, ess, nivel, meio=None)`, `L._cura(S, e, g, de, tipo, k=None, teto=None)`, `L._filete(S, e, q, rodadas, fonte, soma=True, sem_atar=False)`, `L._carga(S, e, w, fam, q, pc, vestida, extra)`, `caderno.aprende(E, pid, chave, texto)`).
2. Mundo gerado em pasta temporária (`MOTOR10_MUNDO` no scratchpad, nunca `M/mundo`), etapa posta com `frentes=('materiais','reacoes','feras','armas_var')`: 400 comandos sorteados dos cinco verbos, da forja com e sem `tipo=`, do conserto e do vestir, com certos e errados, gravando e reabrindo a cada um, e o relógio andando 70 dias (mais que os 60 da ferida). Sem exceção, `estado.valida` vazio, prata do mundo constante.
3. 300 lutas abertas por `ato.luta_nova` e fechadas por `ato.luta_fecha`, com ordens sorteadas entre TODAS as que a tela mostra: cada linha de `luta.opcoes` aceita em cópia; cada recusa diz o que falta sem dizer o que ele não sabe.
4. `grep` de emoji, de chave de matéria, de `random`, e das palavras do bloco `ARMAS` fora dos arquivos de segredo.
5. Textos: `projeto/etapa_variedade/regras/05_armas.md` (parte 1 junta), `05_SO_O_MESTRE.md` (parte 2), `05_INTEGRADOR.md` (molde: `03_INTEGRADOR.md`).

## 8. O QUE CADA PARTE ESPERA DA OUTRA
- **2 e 3 esperam da 1:** §2.1 inteiro no primeiro dia (com `_os_tres`), `solta_arma`, `poe1`, `S['av_casa']`, as ações `livrar, lacar, sacar, largar, apanhar, pega`, e as linhas do motor (também `_moral` e `gv['parte']`, que são da 3).
- **1 espera da 3:** `p_fator` (sombra), `PAR`, `ordens` de `chamar/calar/baixar/acordar`, `p_robo`, as páginas `ess/E@arma`.
- **1 e 3 esperam da 2:** `reconhece` (o `silêncio` com malho pergunta o grau), `p_decide` que chama os `p_robo`.
- Enquanto uma falta, `getattr` cala. Só a parte 1 edita arquivos que já existem; quem precisa de linha nova escreve-lhe a linha exata.
