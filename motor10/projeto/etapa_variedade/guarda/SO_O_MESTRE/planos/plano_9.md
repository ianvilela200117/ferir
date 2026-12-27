# PLANO DA ÁREA 9 · HABILIDADES PASSIVAS

Cópia: `/tmp/claude-0/s/862519917718/scratchpad/wt/a09/motor10` (tudo abaixo é relativo a ela; nunca `/home/user/ferir/motor10`).
O QUE fazer está em `projeto/etapa_variedade/areas/09_passivas.md` ("D" + seção), que cada programador lê inteiro. Aqui está o COMO. Onde os dois brigam, vale este: as diferenças levam **[muda]**, com o motivo.
Segredos: só em `09_SO_O_MESTRE.md` ("SM" + seção); no código, só no bloco `PASSIVAS` de `tabelas_segredo.py` (hoje `{}`). Linha citada que andou: procure o nome da função.
**Já está no código, não refaça:** `arvore.registra(E)` (chamada por `estado.da_etapa_registra`, estado.py:140, em `carrega`, `aplica` e mundo novo) · `masmorra._sente` chama `passivas.sente` · `vestes.py:304` e `:365` chamam `passivas.do_corpo(p)` · `obra.recusa` no conserto e a recusa de peça `partida` (`forja_alta.py:194`) · todos os pontos do D§8 já estão em `G.PONTOS` · `'passivas'` já está em `ganchos.MODULOS` e `tabelas_mundo.MODULOS`.

# 0. O QUE VALE PARA AS DUAS PARTES

## 0.1 Quem é dono de quê
| módulo | `main`? | em MODULOS? | quem o importa |
|---|---|---|---|
| `passivas.py`, `tabelas_passivas.py` (TP) (parte 1) | sim: `if __name__ == '__main__': import passivas; passivas.comando(sys.argv[1:])`, com `@G.na_tela` | já está | o motor |
| `passivas_renda.py`, `tabelas_passivas_renda.py` (TR) (parte 2) | não | **não** | `passivas`, no topo (`import passivas_renda as PR`) |

`passivas_renda` usa a parte 1 só por import dentro da função (`def _P(): import passivas; return passivas`): no topo daria import circular.
**Ponto de gancho: um dono por ponto.** A parte 2 pendura só `peca.revendida`. Em todo outro ponto quem pendura é a parte 1, que chama a função `PR.x` da tabela 0.2 dentro da sua. Assim nenhuma resposta sai duas vezes e a ordem é uma só. `virada`, `mesa`, `voce`, `retomar`, `so_mestre` existem **só** em `passivas.py`.

## 0.2 As assinaturas fechadas (uma parte escreve contra a outra por elas)
**Parte 1 dá** (`passivas.X`):
```python
tem(E, p, K)            # None | True (regra, combinado) | 1..3 (vida: g − z). p é a pessoa (dict). Regra dorme pela peça oposta (D§2.4)
pas(p); renda(p)        # CÓPIA funda de marca.passivas / marca.renda, com os ramos que faltam já postos ({} se não há)
poe_pas(pid, m); poe_renda(pid, m)      # um efeito: ['pessoa', pid, 'marca.passivas'|'marca.renda', 'poe', m]
oc(E); poe(k, v)        # mundo.oculto (dict) e ['mundo','oculto',k,'poe',v]
ap(E, tipo, ef, texto, quem=(), onde=None)   # estado.aplica; quem = só gente viva e com id; onde = lugar de quem age. SystemExit sobe
ap_s(...)               # o mesmo, que cala o SystemExit e devolve None: só na virada
farpa_ou(E, pid, k, peso, o_que, ja=())      # lacos_var.farpa_ef(E, pid, k, ...) com a 14 e gente viva; senão gente.lembra(E, pid, eu, o_que, −peso). Nunca as duas
fechada(p, k)           # None ou o porquê, em palavras do jogador (PORTAS, FECHA, `virou`, 28 dias). Lê regra, vida, renda, jura e ramo
oferta(E, K, de, texto, custa, fecha)        # abre a oferta na caixa (fila, 14 dias, 28 entre duas, volta em 91); a letra só anota. True se abriu
livre(E, eu)            # sem luta, viagem, caça, descida nem duelo abertos
verdade(E, lid, r)      # uma frase VERDADEIRA e conferível sobre o lugar (usada por lei_fogo, mao_poupa g2, ouvido, cadeira)
conta_prazo(E, pid, ok, ja=())               # a parte 1 conta `palavra_vale`; ok=False desce um grau
```
**Parte 2 dá** (`passivas_renda.X`; a parte 1 chama com `getattr(PR, 'x', None)` enquanto a outra não chega):
```python
COMANDOS                # {palavra: f(E, eu, pos, op) -> texto}: puxa zela acaba vira ensina deixa assunto achado mexe, e larga_k(E, eu, K)
aceita(E, eu, K, op) -> texto ; nasce(E, eu) -> [(K, de, texto, custa, fecha)]   # o que o mundo já justifica oferecer, na ordem do D§12
virada(E)               # a semana (D§5.2), as letras, os prazos; a parte 1 já conferiu G.vale(E) e chama por ÚLTIMO
bloco(E, pid, esforco, dorme) -> efs         # cadeira, dias fora, noites na oficina
primeiro_bloco(E, pid, v) -> linhas          # viagem.bloco com v['feitos'] ainda no começo: "ficam sem você: ..."
chega(E, pid) -> linhas  ; obra_abre(E, pid, o) -> int (blocos a mais) ; obra_bloco(E, pid, o) -> efs ; obra_mostra(E, pid, o) -> linhas
fogo_conta(E, pid) -> bool                   # noite ao pé do fogo conta como dia de fogo (mao_brasa)
vendida(E, pid, iid, lid) ; feito(E, iid) ; preco(v, E, lid, it) -> v
morreu(E, pid, ja) -> efs ; heranca(E, morto, h, ja) -> efs
candidatas(E, eu) -> [(peso, texto)]         # para a linha da MESA
ver(E, pid) -> linhas ; combinado_de(E, pid) -> {K: mao} ; mestre(E) -> linhas (só o Mestre)
```
`combinado_de` é da parte 2; `passivas.combinado_de = PR.combinado_de` (as outras áreas leem de `passivas`).
**Comum e no meio do caminho** (parte 1 escreve em TP, porque `arvore` lê sem carregar o resto): `TP.RENDE_K` (tupla das 10 chaves), `TP.ocupam(p)`.

## 0.3 Os campos, o dono, o prazo
| campo | forma | quem grava | acaba |
|---|---|---|---|
| `marca.passivas.regra` | `{K: {d, de, ...}}`; a mais: `fiel_balanca` `leis={princípio: lado}`, `porta=dia` · `deixa_um` `veios={'LID@NOME': dia}` · `erro_guardado` `na_parede={iid,tipo,cat,d}`, `sem_ate=dia` · `sonho_ferro` `u=dia` · `troca_palma` `praca={lid: dia}` · `suor_reza` `hoje=[dia, n]`, `mana=[dia, m]` | p1 | larga (7 dias) |
| `.vida` | `{K: {n, g, u, z, alvo}}`; `ferro_so` `tipos={tipo:n}`, `banca=n`, `fora=n` · `sono_chao` `teto=[lid, noites]` · `cicatriz` `alvo=[[causa, parte]]` | p1 | nunca (dorme) |
| `.visto` | `{K: [vezes, último dia]}` **[muda]**: o D tem só vezes; sem o dia, a mesma cena conta três vezes | p1 | ao aprender |
| `.aprende` | `{k, n, falta, de, modo}`: um treino por vez | p1 | fim, ou 91 dias sem bloco |
| `.perdeu`, `.barganhou` | `{PERDA: dia}`, dia | p1 | nunca |
| `.escolhe` | `{t:'perda', L:[3], d:dia}`: a pergunta que espera | p1 | a virada responde pela 1ª |
| `.aberta` | `[[parte, grave, dia, causa]]` | p1 | sarou |
| `.largou`, `.saindo` | `{K: dia}` | p1 | — |
| `.subiu` | dia da última subida (1 por semana) | p1 | — |
| `marca.renda` | D§5.2 à letra | p2 | — |
| `mundo.oculto['passivas/cadeiras']` | `{taverneiro: PID ou None}` | p1 na entrada, p2 depois | — |
| `['passivas/ordem']` | `{item: dia}` o que já se ofereceu | p1 | — |
| `['passivas/gente']` | `[ids]` quem já existia | p1 | — |
| `['passivas/mexe']` | `{PID: {K: [passo, dia]}}` | p2 | quebra, morte |
| `['passivas/letra/K']` | `{letra, dia, ...}` | a caixa | a virada seguinte |
| `['passivas/estrada']` | `{estrada: dia até}` o bando que já sabe da carga | p1 | 28 dias |
| `['peca/IID.partida']` | `dict(d=dia)`: a MESMA forma da área 4 | p1 | nunca |
| `['peca/IID.gasto']`, `['peca/IID.muda']` | `True` | p1 | nunca |
| luta: `f['pas']`, `f['pas_x']` e os `pas_*` | só tipo de JSON (a luta é gravada: **nunca `set` nem tupla como chave**) | p1 | a luta |

`peca/IID.campo` grava dentro do registro (é o costume da casa). Já chave cujo NOME leva ponto grava torta: as de `passivas/...` são sempre o campo inteiro.

## 0.4 As leis do motor que derrubaram outras áreas
1. Primeira linha de toda função pendurada no mundo: `if not G.vale(E): return <vazio>`. Na luta: `if not S.get('var')` e `if not f.get('pas')` **antes** de qualquer `L.D`. Quem não tem a passiva não gasta dado: é o que mantém as lutas velhas dado por dado.
2. `estado.aplica` ensaia tudo numa cópia: um efeito ruim recusa o evento inteiro com `SystemExit`; evento que nada muda devolve `None`. **Depois dele releia `E['gente'][pid]`**: o dicionário velho não vale mais. Com luta aberta só passam `luta` e `mestre`.
3. Efeito em `marca.passivas` é o campo inteiro: se dois ganchos do mesmo evento gravam, o segundo apaga o primeiro. Quem devolve `ef` num ponto com `ja` usa `atual(ja, pid)`: acha o último `['pessoa',pid,'marca.passivas','poe',m]` em `ja` e parte dele. Escreva `atual` primeiro e use em todo lugar (o mesmo para `marca.renda` e `marca.oficina_guarda`).
4. A idade só entra em evento `mestre` ou `gera` (`estado.POVO_EVENTOS`). `vencido`, `peca.*`, `obra.fechou` conforme a coluna do tipo em `ganchos.PONTOS`: leia se é `avisa`, `junta` ou `passa` antes de devolver.
5. A prata não nasce: cada saída tem uma entrada (`['estoque',lid,'prata','soma',-n]` + `['pessoa',pid,'moedas','soma',n]`), e `n` é cortado pelo que há.
6. Sorte: `estado.sorte(E,'passivas|...')` (dia e bloco) e `estado.sorte_fixa`. `random` solto, nunca. A chave leva o K e o PID.
7. A caixa não aceita duas vezes o mesmo pedido da mesma pessoa, e vence o mais velho se está cheia. A letra **só anota**; a virada cumpre dentro de `try/except SystemExit` (molde: `lacos_var._caixa` :270 e `_letras` :279, com `tipo='caixa'`).
8. Tela: toda ação com `[a]` na MESA ou no `ver` tem de existir em `COMANDOS` e em `tabelas_palavras.PALAVRAS['passivas']` (molde: linha 70, `'elementos'`). O nome de quem o jogador não conhece, a % do passo, o dia da quebra e o fato falso não aparecem em tela, recusa nem erro. Nas frases use `estado.nome_bem`, `estado.em`, `estado.de`.
9. Área que pode faltar (`ativas`, `ramos`, `cena`, `indole`, `oficina_viva`): `m = estado.da_etapa('oficina_viva')`; `getattr(m, 'f', None)`. A falta dela nunca trava combinado nem subida.
10. `G.soma('passiva', E, p, gancho, ctx)` pode chegar com `E=None`: devolva 0.

# 1. PARTE 1 · `passivas.py`, `tabelas_passivas.py`, a vaga, a entrada

## 1.1 `tabelas_passivas.py`
`REGRA` (14; os campos do cabeçalho do D§3, e `ganha={'mestre': dict(papel=(...), mao=(oficio, n), blocos=n, preco=...), 'feito': frase, 'quase': frase, 'come': ...}`), `ESSENCIA`, `VIDA` (12; mais `passado`), `PERDAS`, `PRINCIPIO`, `PORTAS` e `FECHA` (aqui e não em TR: `fechada` é da parte 1), `RENDE_K`, `vagas_passivas`, `ocupam`. Sem import de módulo do jogo.
**[muda] papéis:** não há `tropeiro`, `mascate`, `minerador` nem `bandido` em `M.PAPEIS`. Leia: mascate e tropeiro = `mercador` ou `barqueiro`; minerador = `mineiro`; mestre usurário = `escriba` ou `mercador`; mestre de lança = `guarda` ou `capitão` (ou `aventureiro` com mão de haste 6); bandido = o salteador da luta, que não tem id (ficha montada em `viagem._salteadores`: `ficha.gente` não passa por ele com `pid`; use o nível em `luta.abre`, 1.5).

## 1.2 A vaga (`arvore.py:63-131`, `habilidade.py:1526`, `estado.py:1581` e `:2730`)
```python
# arvore.py
def _TP(): import tabelas_passivas; return tabelas_passivas
def eh_passiva(k): import tabelas_habilidades as H; return H.HABILIDADES.get(k, {}).get('tipo') == 'passiva'
def _conta(p):
    hb = p.get('habilidades') if isinstance(p.get('habilidades'), dict) else {}; g = n = 0
    for k, r in hb.items():
        if isinstance(r, dict) and (r.get('classe') or PROPRIA and r.get('fora')): continue
        if PROPRIA and eh_passiva(k): n += 1
        else: g += 1
    return g, n + (_TP().ocupam(p) if PROPRIA else 0)
def vagas(p, passiva=False):
    if passiva: return _TP().vagas_passivas(p.get('nivel') or 1) + G.soma('vagas', p, True) if PROPRIA else 0
    return A.vagas_do_nivel(p.get('nivel')) + (G.soma('vagas', p, False) if PROPRIA else 0)
def habs_ocupam(p, passiva=False):
    g, n = _conta(p); v = vagas(p, True); return min(n, v) if passiva else g + max(0, n - v)
def cabe(p, novas):          # novas: chaves do catálogo, ou 'regra'/'renda' (uma por uma). None: cabe; senão o porquê
    g, n = _conta(p); a = sum(1 for k in novas if PROPRIA and (k in ('regra', 'renda') or eh_passiva(k))); g += len(novas) - a; n += a
    return None if g + max(0, n - vagas(p, True)) <= vagas(p) else ...
```
(`arvore.py` não importa `ganchos` no topo: use `__import__('ganchos')`, como já faz.) Sem o marco `_conta` = `(a conta de hoje, 0)` e `cabe` = a conta de hoje. Cuidado: o corpo velho de `habs_ocupam` não olhava `fora`; só conta com `PROPRIA`.
- `habilidade.py`: `vagas_usadas(p) = arvore.habs_ocupam(p)`; `vagas_livres(p, k=None)`: sem `k` ou `k` de golpe, `vagas − ocupam`; `k` passiva, esse número mais `vagas(p,True) − ocupam(p,True)`. `arvore.recusa` usa `cabe(p, novas)`. `estado._pessoa_hab` e `valida` já chamam a árvore: em `_pessoa_hab`, passe a `cabe`; em `valida`, a comparação `habs_ocupam > max(6, vagas)` continua certa.
- Passe `k` onde ele já existe: catalogo.py:217, classe.py:322 (o `livres` do laço desce 1 por habilidade: refaça com `cabe(p, já escolhidas + [h])`), duelo.py:274, 458, 613, evolui.py:1192, mestres.py:34, novas.py:348. Troque a frase "+1 a cada 10 níveis" em `estado.py` e `habilidade.py:2049`.
- **Medido no save (Dia 432, 215 vivos):** 35 têm passiva de catálogo fora da classe; hoje 0 passam da vaga, e com a conta nova também 0.
- `PROPRIA` é global do módulo: prova que carrega um mundo com marco e depois um sem tem de ver a conta velha voltar (`registra` roda nos dois `carrega`). `cria`/`gera` montam pessoa solta: ali `PROPRIA` é o do mundo que está sendo feito; não leia `E`.
- Textos que provas velhas fixam: provas_build.py:112, 214-228, provas_arvore.py:119-165, provas_evolui.py:471, provas_novas.py:399-407. Sem marco, a frase tem de sair igual, letra por letra.

## 1.3 Contar e subir (D§2.3, §4)
```python
def conta_dia(m, K, dia, alvo=None):   # m = pas(p) já copiado; devolve True se contou. No máximo 1 por dia
    v = m['vida'].setdefault(K, dict(n=0, g=0, u=None, z=0))
    if v.get('u') == dia: return False
    v['u'] = dia; v['n'] += 1; v['z'] and v.update(acorda=v.get('acorda', 0) + 1); return True
```
- Os ganchos do dia (bloco, luta, obra) só **contam**. **A subida, a seca e o acordar são da `virada`** (um evento `habilidade`): g sobe se `n >= passos[g]`, `dia − subiu >= 7`; entre várias prontas, a mais atrasada (maior `n/passos[g]`). Seca: `z = min(g, (dia − u) // seca)`, até 2; acorda com `acorda >= 3` (dia) ou 1 (fato). Só grava se `z` mudou.
- **[muda]** A frase da subida sai na virada (nas notas do turno e na MESA), não "no fim do ato": um ato pode ter dez blocos, e a subida no meio dele mudaria a conta de uma obra já dita na tela.
- **[muda]** O grau 1 pede `fila.vez(E,'passivas')`; se não há vez, `fila.espera_ef`, e a conta para em `passos[0]`. Depois de 28 dias esperando, sobe assim mesmo: outras áreas não podem segurar o corpo dele para sempre.
- O sinal aos 2/3 do primeiro passo: uma vez (`v['sinal']=dia`).
- Contas que descem (`mao_matou`/`mao_poupa`, `ferro_so` a cada 10 obras de outro tipo): `n = max(0, …)`; `n` abaixo do passo do grau **não** baixa `g`, menos onde o D diz (`mao_poupa` zera; `boca_tumulo` zera com `teto=1`; `palavra_vale` e `ferro_so` descem um, e `n` volta ao passo do grau novo).
- `passado` (D§4, uma vez, na primeira virada depois do marco; guarda `m['passado']=dia`; só `eu` e quem anda com ele): `min(conta, passos[0]−1)`.
- `do_corpo(p)`: pura, sem `E`; a mais antiga com `g−z == 3`, ou `m['corpo']` se escolhida. Devolve `(essência, 2)` ou `None`.

## 1.4 `da_gente(E, p)` e a regra em quem nasce
Pura, com o D§9; `F['pas']` de gente do mundo = regra gravada + `da_gente`. Memória por `(id, dia)` só dentro de uma chamada de luta: nada em global. O 1 em 25 de quem nasce com nome: não há ponto de nascimento. A entrada guarda `passivas/gente` = lista dos ids de agora (uns 2 KB, um evento); na `virada`, quem está em `E['gente']` e não nela é recém-nascido: entra na lista e, com `sorte_fixa(E,'passivas|nasce|PID')`, recebe a regra (evento `habilidade`). Sem ninguém novo, nenhum evento.

## 1.5 A luta: quem pendura onde, com a ordem
| ponto | ordem | faz | cuidado |
|---|---|---|---|
| `ficha.gente` | 80 | `F['pas']`, `F['pas_x']` (causas, voto, `ferro`=[ids de peça que servem], `sol`, `dia_claro`, `curou`, `dedos`...), e `w['pai']` / `pc['pai']`, `['para']` nas armas e partes; perda dos dedos: `F['arma2']=None`; peça `muda`: zera `efeitos` das armas e `fontes` dela | **[muda]** tudo aqui, nada em `ficha.peca`: aquele ponto não recebe `E` e roda também sem marco, e a chave a mais mudaria o arquivo da luta velha. Vestes roda em 70 e forja_alta em 95 |
| `luta.abre` | 50 | `mao_matou` g1 põe `lider_caiu`, `metade_caiu` em `testou`; `cheiro_deles` g2: `_moral(S, bicho, 'medo')`; o bando de `mao_poupa` g3 perde o último que não é líder (molde de quem foge: luta.py:1322) | é 1 vez só: aliado que entra depois não recebe |
| `luta.turno` | 12 | `f['pas_x0']=f.get('pas_x1'); f['pas_x1']=f['x']`; prazo a mais de gelo e luz; veneno de `sangue_amargo`; brado de quem perdeu a voz: tira de `f['medo_fontes']` a chave `brado:NOME` se está a mais de metade de `H.BRADO_CASAS` | |
| `luta.dano` | 90 | **anota** `pas_golpe`, a foto e quem já acertou; depois um corte só, o maior | abaixo |
| `luta.golpeou` | 48 | apaga `pas_golpe`; o terço cortado no aliado; `dor_depois`; `cicatriz` g3 | o ponto vem DEPOIS de `_cai` |
| `luta.feitico` / `luta.feiticou` | 70 / 48 | `mao_brasa` ×0,5; foto / o mesmo que acima | `k` pode ser texto livre (única que fere) |
| `luta.cai` | **48** | `ferro_primeiro` | antes do irmão (`lacos_var._entra_na_frente`, 50) e depois de `elementos_var` (45) |
| `luta.caiu` | **35** | `ferro_pai`, `barganha_chao`; e em **65** `mao_matou` g2 | antes de quem lê `morto` (40+) |
| `luta.quebra` | 45 | `rende` / `fica` | `_rendem` chama com `controla`: aí nunca devolva `fica` |
| `luta.alvo` | 45 | `cheiro_deles` 2 | devolva um ELEMENTO de `limpos` (o par inteiro) |
| `luta.cura` | 65 | `sangue_amargo`, `mao_matou` 2 | |
| `luta.fixo` | 60 | coragem, sol, olho | roda a cada conta: só leitura |
| `luta.volta` / `luta.depois` | 80 / 80 | 1.6 | |

**O golpe (os trechos onde errar é fácil):**
```python
FOTO = ('chao', 'preso', 'sem_arma', 'atordoado', 'turno_cabeca', 'fol')
@G.em('luta.dano', 90)
def _dano(dano, S, a, e, w):
    if not S.get('var') or not e.get('pas') and not a.get('pas'): return None
    P = e.get('pas') or {}; e['pas_golpe'] = dict(por=a['nome'], pai=w.get('pai'), r=S['r'], ja=e['estado'] == 'caido', causa=_causa(a, w))
    if P.get('dor_depois') or P.get('cicatriz') == 3: e['pas_foto'] = dict({k: e.get(k) for k in FOTO}, n=len(e['feridas']), sangra=copy.deepcopy(e.get('sangra')))
    v = 1; um = False
    if P.get('um_por_vez') and not w['distancia'] and not L._no_ar(S, a) and a.get('ocupa', 1) < 2:
        r = e.get('pas_perto') or [S['r'], []]; r = r if r[0] == S['r'] else [S['r'], []]
        if a['nome'] not in r[1]: r[1].append(a['nome'])
        e['pas_perto'] = r
        if len(r[1]) >= TP.UM_POR_VEZ[0] and e.get('pas_x1') in (None, e['x']) and e.get('pas_x0') in (None, e['x']): v = TP.UM_POR_VEZ[1]; um = True
    ...                                    # cicatriz, voto_velho: 1º golpe da causa (pas_usou, LISTA); o menor v vale
    if v < 1: n = dano - math.ceil(dano * v); e['pas_corte'] = n if um and v == TP.UM_POR_VEZ[1] else 0; return dano - n      # pas_corte só quando o corte que valeu foi o do `um_por_vez`
```
- **[muda] `UM_POR_VEZ = (2, 2/3)`: do SEGUNDO inimigo de perto que o acerta na rodada em diante, entra um terço a menos** (o D diz do terceiro, pela metade). Medido em protótipo, lutas pareadas, contra gente de nível 30; o ganho em pontos de vitória:
  | regra | nível 30 × 3 | nível 40 × 3 | nível 60 × 4 |
  |---|---|---|---|
  | do 3º, metade (D) | não medido | +2,0 (52 golpes de 1.462) | +2,4 |
  | do 2º, metade | não medido | +4,4 | +8,0 (passa da meta) |
  | **do 2º, um terço** | **+4,8** | **+4,2** | **+5,5** |
  Meta: +3 a +6; no um contra um, 0 nos três. São 300 a 400 lutas por linha (erro de 2 a 3 pontos): a primeira medida do programador repete com 1.200. A tela, o `custa` (o aliado colado leva o terço cortado) e a prova dizem este número.
- `luta.golpeou`: o que foi cortado entra em UM aliado colado (`L.dist <= 1`, de pé): `q['pv'] -= n; q['pv'] <= 0 and L._cai(S, q, 0)`. Sem `pas_golpe` nele: o `ferro_primeiro` do aliado não responde por isso.
- `dor_depois`: as feridas `e['feridas'][foto['n']:]` vão para `e['pas_dor']`, a foto volta, `sangra` fica. Se `foto` traz `chao=True`, fica `True`. `fol`: volte só a parte que a ferida tirou. **[muda]** se ele caiu (`estado != 'pe'`), devolva `pas_dor` a `feridas` já ali, graves.
- `cicatriz` g3: só ferida LEVE, na parte marcada, que o deixaria com mais uma: sai com a foto e com `sangra`.
- `_ferida` pode não abrir nada ou virar leve por outra área: compare o comprimento da lista, nunca suponha.
- Golpe que não passa por `luta.golpeou` (devolve, filete, sangue) chama `_cai(S, x, 0)` sem `pas_golpe`: é assim que "sangue e veneno não são golpe". Por isso `pas_golpe` **tem** de ser apagado em `luta.golpeou` e no começo de `luta.turno`.

**A queda:**
```python
@G.em('luta.cai', 48)
def _cai(S, e, dano):
    if not S.get('var') or not (e.get('pas') or {}).get('ferro_primeiro') or not e.get('pas_golpe') or e['pas_golpe']['ja']: return None
    if vestes._ja_salvo(e): return None            # o teste único do salvamento do dia; não escreva outro
    k = _peca_que_serve(S, e)                      # em S['itens'], id em pas_x['ferro'], dur[0]*2 >= dur[1], sem nao_quebra; a de MENOR categoria
    if k is None: return None
    L._gasta_armadura(S, e, S['itens'][k]['nome'], k, S['itens'][k]['dur'][0]); e['fx_usos']['imortal'] = 1; e['ferro_usou'] = 1; e['vs_salvou'] = 'ferro'
    e['pas_partiu'] = S['itens'][k]['id']; L.diz(S, ...); return True          # quem põe pv = max(1, pv) é o _cai do motor
```
  `vs_salvou` já faz `vestes.py:1272` gravar `marca.vs_salvo`: não grave de novo. Conte `S['pas_queda'][nome]` para "só uma das três por luta".
- `ferro_pai` e `barganha_chao` em `luta.caiu`: `e['estado']='caido'; e['morte']=[3,0]`. O ponto também avisa em `_fecha_rodada` (a terceira falha) e `_fecha_luta`. A linha "MORRE" já foi dita e a parada já escrita: acrescente a sua linha e troque o texto em `S['paradas']`.
- `barganha_chao`: não age com `ja` (golpe em quem já estava no chão), com `pas_fogo` (o último dano foi feitiço de elemento fogo, anotado em `luta.feitico`), com menos de 364 dias desde `barganhou`, ou com menos de três `PERDAS` possíveis (`pas_x['perdas']`, contada no mundo: `anos` não vale se a idade passaria do máximo do povo; `peca` pede peça em uso; `nome` pede alguém vivo que o queira bem).
- **Medido** (protótipo, 300 a 400 lutas): `ferro_primeiro` com a peça, 0 a +4,6; `mao_matou` g2, −0,7 a +1,4; `um_por_vez` na regra do D, `ferro_primeiro` e `mao_matou` juntas, até +6. Tudo dentro das metas (+6, +3, +10); com a regra nova de `um_por_vez`, o conjunto falta medir. No protótipo o ferro salvava sem conferir a peça: com a exigência, o número só cai.

**[muda], o que o motor não tem onde pendurar:** olho perdido: em vez de "não sofre golpe livre", ele abre a luta com uma reação a menos na primeira rodada (`f['reac']=max(0,f['reac']-1)`): `_golpe_livre` não tem ponto. `mao_matou` g3, custa: exponha `segura(E, pid) -> (ok, texto)` (Vontade contra 24, com a chance em `segura_diz`), para a área 11 chamar no `indole.destino`; na luta, nada. `olho_fundo` g2 "nunca se perde": não existe perder-se na descida; fica só o `boca`. `voto_velho` g1: tire o silêncio do que o impede SÓ para feitiço de fé, no `luta.turno` (`f['calado']`/`calado_no`, luta.py:1781, guardando o que tirou), nunca mudando `magia.py`.

## 1.6 Depois da luta
- `luta.volta` (dentro do evento da luta; as feridas do motor já foram abertas): `pas_dor` vira `['ferida',pid,'abre',parte,True]`; a causa de cada ferida nova em `aberta` (parte, dia); `peca/IID.partida`; mortos pela mão dele (`agressor` dos mortos do outro lado, gente, fora de duelo: `S.get('duelo')`); `S.get('poupou') or []` e `S.get('rendido_morto')` são da área 11 e podem ser lista ou dict: leia com tolerância (formas em lacos_var.py:1995, marcas_var.py:677). Tudo num `marca.passivas` só, partindo de `atual(ja, pid)`.
- `luta.depois` (evento próprio; a luta já fechou): quem barganhou recebe `escolhe` e a linha com as três e o comando `passivas.py perde CHAVE`. Gente do mundo: a primeira das três, na hora. `perde` e a virada chamam a mesma `_cobra(E, pid, k)`, num evento **`mestre`** (por causa da idade): `anos` = `['pessoa',pid,'idade','poe', idade + W.anos_grau5(máximo do povo)]`; `nome` = `caderno.esquece` das páginas `gente/PID@…` + `farpa_ou(..., 'ausente')`; `peca` = os dois campos de `peca/IID`.
- Verdade do poupado: `verdade(E, lid, r)`: sorteia entre (a) notícia verdadeira que o jogador não ouviu, (b) espécie e número no ermo vizinho, (c) `bando` da estrada, (d) o passo de uma frente cuja existência ele já conhece. Nunca de `tabelas_segredo`.

## 1.7 Bancada (`obra.valor`, ordem 70)
```python
x = +8 (erro na parede do mesmo tipo, mesma cat, até 91 dias) −2 (parede com OUTRO tipo) +4 (mete) −1/−2/−3 (ferro_so, outro tipo) −2/−4 (voto_velho 2/3, lâmina ou ponta) −1 (sono_chao 2, 14 noites sob o teto)
c = oficio.na_parte(c, 'processo', 'o corpo e o jeito', max(-6, min(8, x)))
```
- O corte −8 a +12 é da forja_alta (ordem 90): não corte de novo. `c['partes']` já está pronto; `na_parte` devolve `c`: devolva-o.
- `ferro_so` g1 **[muda]**: troca o número da linha `oficina` do Processo por `max(v, vida.ferro_so.banca)` (e `c['oficina']`); não conta no limite de 8 e não toca `c['teto']` (o teto é da mão e da ferramenta: mexer nele daria obra acima da mão). `banca` = a melhor `oficina(E,lid)` em obra fechada desse tipo.
- `tipo_da_obra(o)`: arma, a `familia`; armadura, `'veste/' + parte`; ferramenta, a `forma`. Uma função só, usada por `ferro_so`, `erro_guardado` e pela leitura do Livro (o item pronto tem os mesmos campos).
- `mete OBRA`: grava `m['meteu']={oid: dia}`; só com a obra aberta e antes do último bloco; a ferida leve nos braços sai em `obra.fechou`, uma vez; a obra largada apaga.
- `obra.abre`: `o['pede'] += (1 se perdeu os dedos) + PR.obra_abre(E, pid, o)`. A tela de antes (`obra.mostra`, com `o['pede']` 0) tem de dizer o mesmo número.
- `erro_guardado`: `pendura ITEM` só aceita peça dele com `o['fim']=='abaixo'`: guarde em `obra.fechou` `m['abaixo']={iid: {tipo, cat tentada, d}}` (até 6). A pendurada tem `dono` ele, sem `uso`; saiu disso (vendida, dada, em uso, roubada) = a virada e `obra.valor` a dão por acabada.

## 1.8 Estrada, bloco, mina, fala, venda
- `viagem.encontro` (80; `enc` pode chegar `False` ou `None`: `if not enc: return None`): `sai_chuva` e `cheiro_deles` g1 devolvem `False`. A chuva é a **da partida**: grave em `v` no primeiro bloco (`viagem.bloco`, `v['pas_chuva']`), e só vale se `v['com']` for só gente que a tem **[muda]**: ela esconde um homem, não uma caravana. `lei_fogo`: `enc=dict(enc, lei=True)` com `v.get('acampa')`, `tipo=='bando'`. A tela do encontro não tem ponto: a parte 1 põe a oferta de `senta` na linha da MESA e **pede ao integrador uma linha em `viagem._le`** (dúvida 1). O ponto roda sobre uma cópia e é chamado também com `feitos` 100 a 199: não aplique evento ali.
- `senta`: molde de `viagem.pagar` (:288): `v.update(fase='anda', encontro=None)`, comida da carga, `_marca(..., mais=[...])`, a frase de `verdade`, 40% de `passivas/estrada`. O bando que já sabe: `taxa ×1,5` em `viagem.encontro`.
- Não ser pego de surpresa (`cicatriz` g2, `sono_chao` g2): no ponto `passiva`, `gancho == 'surpresa'` devolve 1 (`unica_oficio.surpresa` :1634 já pergunta e já escreve a frase). `rastro` −4 no mesmo ponto. Pobreza (`voto_velho` g2): `taxa` 0 em `viagem.encontro`; prove que `pagar` com 0 passa em `aplica` (efeito que soma 0).
- `bloco` (`dorme` é `'cama'`, `'chao'` ou `None`; o evento junta: some só a DIFERENÇA para o que `corpo.bloco` já deu): chão como cama, `+(SONO_CAMA−SONO_CHAO)` = −1 no sono e −1 no cansaço; `custa` g1, +1 na cama, menos se já tem o fardo `sono_lebre`. `suor_reza`: bloco pesado de forja ou treino de peso, `['pessoa',pid,'mana','soma',2]` até 6 por dia e até a máxima, só com `p.get('mana') is not None`; e a metade que o sono e o descanso deram: `q = magia_mundo._volta(p, mx, m, esforco, dorme, tipo)`, `soma −(q − q//2)`. A prece não passa por `bloco`: compare `marca.prece_dia` com o dia e a Mana guardada em `regra.suor_reza.mana` no bloco seguinte, e desconte ali **[muda]**.
- 28 noites sob o teto: `['ferida',pid,'repousa',-0.5]` na virada, no dia em que `corpo.virada` deu 1 (confira que nenhuma ferida fica com repouso negativo).
- `coleta.rendeu` (o `soma −n` ainda não foi aplicado): o que resta = estoque − n. Veio com nome mora em `lugares[lid]['veios']`. A volta, na virada: `['lugar',lid,'veios','poe',{...}]` inteiro, até 2 e até `veios_teto`; não some ao `METAL_VOLTA` do Raro (materiais_mundo.py:791): se o geral já o devolveu, a marca acaba.
- `sente(E, pid, v)`: texto ou `''`; "respira lá dentro" só para vivo (morto e construto não respiram). g3: veio na sala a uma passagem.
- `boca`: numa descida em `fase == 'anda'`, uma vez por descida: evento `masmorra` que põe `d['sala'] = estado.boca(E, d)` e depois `masmorra.sair(E, pid)`. Assim a saída, o bloco aberto e as outras bocas seguem a regra da casa.
- `mente(E, pid, ouvinte)`: `ouvido_credor` lê dívida em `alma.de`, `alma/fiado`, `encomendas`, `deve` da `parte`. Devolve `True` só com a mentira que a 14 já marcou: nunca invente mentira.
- `troca ITEM BEM` e `fia BEM N`: a peça sai pelas mesmas travas de `mercado.vender_peca` (:506-560: chame `unica_gente.vendavel` e copie a ordem das recusas), com `ocupa_balcao`; o bem sai de `estoque` e entra em `carga`; preço de venda da loja. `fia`: `m['fiado']={lid,n,ate}`; vencido, `conta_prazo(ok=False)`.
- `julga LID a|b`: novelo em `mundo.oculto['novelo/LID']`; `alma.novelo_ef`; o princípio por `TP.PRINCIPIO`. `alma.novelos(E, lid)` dá papéis e passo.
- `palavra_vale` g1: a encomenda aberta em `marca.encomendas.L[0]` depois do grau: um evento `servico` move ⅓ de `prata` da bolsa de quem pediu e grava `dict(x, prata=resto, sinal=n)`: a entrega cobra o resto sozinha. Só o que a bolsa tem.
- `mesa(E)`: lista com UMA linha de até 230 bytes (`len(x.encode())`): a de maior peso entre as suas e `PR.candidatas`.

## 1.9 Aprender, copiar, largar, entrada
- `aprende K de=PID`: confere `cabe(p, ['regra'])`, `fechada`, essência oposta, o preço, e gasta blocos por `ato.passa` (molde: `habilidade` aprender com mestre). `copia K`: `visto[K][0] >= 3`, o dobro. Se o mestre é o seu (`lacos_var.mestre_de`), nada muda no preço: só a frase.
- `efeitos_entrada(E)` → `[(tipo, ef, texto, lugar)]`: `('entrada', ..., '(segredo do Mestre) ...', lugar)`. Copie o bloco do SM§1 para `tabelas_segredo.PASSIVAS`. Quem não existe, morreu ou é tupla: `sorte_fixa`; o próximo do mesmo papel. **A ficha do jogador não pode mudar** (`etapa_variedade.entra` recusa a entrada inteira), nem a prata, nem o relógio. Em mundo gerado nenhum desses nomes existe: a função tem de dar certo com todos ausentes.
- Ordem das ofertas (D§12): a lista vem de `PR.nasce`; a parte 1 só gere `fila`, `passivas/ordem` e os 28 dias. O save está hoje **sem marco**: nada se prova nele, só numa cópia com `entra`.

# 2. PARTE 2 · `passivas_renda.py`, `tabelas_passivas_renda.py`

## 2.1 `tabelas_passivas_renda.py`
`MAO`, `RENDE` (D§5.3), `BRACOS` (D§5.4: `frozenset` de par → chave), `FICA`, `VEM`, `ACHADO`, `QUEBRA` (`{K: dict(sinal=(s1, s2), quebra=..., a=, b=, c=)}`), `MEXE`, `ZELO`. As frases do D, com `{com}`, `{lid}`.

## 2.2 A semana (pura primeiro, depois o evento)
```python
def pct(E, K, r, dia, fora):          # fora: {K: True} do que o dobra ou corta nesta semana
    v = TR.MAO[r['mao']][1] + (dia - r['idade']) // 56 + 5 * max(0, len(r.get('licoes') or ()) - 1)
    return v * (2 if fora.get(K) == 'dobra' else .5 if fora.get(K) == 'meio' else 1)
def anda(R, ult, dia, dado, P):          # R = {K: registro}; dado(K) -> 0..99; P(K) -> %. Devolve (K, 'passo'|'quebra') ou None. PURA: é o que a prova roda 20 anos
    q = [K for K, r in R.items() if dado(K) < P(K)]
    if not q: return None
    K = min(q, key=lambda k: (R[k]['d'], k)); r = R[K]
    if r['passo'] < 2: return K, 'passo'
    return (K, 'quebra') if r.get('soube') is not None and dia - r['soube'] >= 7 and dia - (ult or -99) >= 28 else None
```
(`ult` = `marca.renda.ult`, o dia da última quebra; `dado` = `estado.sorte(E, f'passivas|passo|{K}|{eu}').randrange(100)`: role o de **todos** os combinados, sempre, ou acrescentar um mudaria a sorte dos outros.)
- **Medido** (2.000 anos por linha; três combinados), sinais e quebras no ano: folga 6,0 (4 a 8) e 1,6 · justo 8,9 (7 a 11) e 3,05 · aperto 16,5 (14 a 19) e 6,6. Com zelo em dia: 0,07, 0,3 e **3,8**. As metas do D§13.5 fecham; na prova, "aperto com zelo quebra 3 vezes" escreve-se **média de 20 sementes entre 3,0 e 4,6**.
- `soube` pode ser dia futuro: `hoje` se ele está no lugar, senão `hoje + regiao.saltos(E, onde_ele_está, so_abertas=False).get(onde, 7)`. O sinal só aparece na MESA e no `ver` quando `soube <= hoje`.
- Ordem na `virada`: (1) letras; (2) prazos do dia (ar da galeria, 28 dias); (3) se `(dia−1) % 7 == 0`: rende → passo ou mão de fora → quebra (só se `livre`), **num evento `servico`**, montado sobre uma cópia de `marca.renda`; a caixa da quebra é outro evento, depois. `oficina_propria.virada` já rodou (ela está antes em MODULOS): leia `marca.oficina_paga` de agora.
- O teto de prata: `teto=[semana, n]`; soma do que entra na bolsa dele, com `12 + nível//5` e 1% do caixa de quem paga. A semana da oficina coberta pelo inquilino não conta.
- Mão de fora: `dia − r_fora >= 28` (guarde em `marca.renda.fora`); quem: `desafeto` vivo, `lacos_var.rival_de`, frente que o mira, até 3 estradas; preferência do D§5.9. Sem ninguém, não existe.
- **Braços dados:** uma função `par(R, a, b)`; cada efeito mora onde o número mora (`pct`, `rende_K`, `quebra_K`), com a chave de `BRACOS` no comentário. Os que cruzam regra/vida perguntam `P.tem(E, p, K)`.

## 2.3 Os dez: o que o desenho deixa em aberto
| K | como fazer |
|---|---|
| `banco` | metal da `marca.oficina_guarda` (dict INTEIRO, `atual(ja)`). A peça: `pecas.obra(E, 2, cat, lid, r, teto=..., peca=...)`: `cat None` = perdeu, e o metal foi. Vendida: `mercado.paga_peca` com ele, metade para o aprendiz (dois pares de efeitos), `ocupa_balcao`. O item nasce com `feito_por` = aprendiz. `prep_ajudante`: guarde `antes` e devolva ao acabar; `quedas`, `reinos_leis` e `lacos_var` também a escrevem: se ela já não é a que você pôs, não mexa. A gente que muda de vila é gente viva (candidatos do SM§1/§2 pelo bloco do segredo), nunca nova. `treino.forja` do aprendiz + `oficio.sobe`. Com a 16 (`marca.escola`), só a mão e o passo |
| `punho` | `ensina`: a página entra no caderno do discípulo por `caderno.aprende`; o índice de quem sabe é `renda.punho.quem={pid: [págs]}`. O que chega: só página que existe para matéria do lugar DELE |
| `parte` | `peca.revendida(E, iid, lid, preco)` é `avisa`, só arma: guarde o devido em centésimos (`deve[lid] += preco * 3`, um inteiro; folga ×0,5, aperto ×2) e pague só pratas inteiras: arredondar a cada venda daria 0 nas baratas. Recebe em `chega` e, se ele mora ali, na semana |
| `fica` | `['item',iid,'dono','poe',guardião]`, `uso` None, mais `peca/IID.fica={lid, d, de}`; passe por `unica_gente.vendavel` antes. O efeito no lugar (D§5.5) sai de `fica_de(E, lid) -> (família, dobro)`, que as outras leem; nesta entrega valem: ferida (+1 na semana), comida e cama, `resiste` da frente se o campo existe, o +1 de fama. Os outros viram frase em `so_mestre` e pergunta de quem quiser ler. Guardião que morre: o próximo do papel |
| `pe_fogo` | combustível no bloco de sono (carga → guarda → compra); o repouso **na virada** por `corpo._repouso(p, pid, dias)` (também sara), até 2 por dia no total com o do motor; "não cansa" = `obra_bloco` devolve `cansaco −2` no primeiro bloco pesado do dia |
| `bigorna_rua` | `['pessoa',inq,'moedas',-5]` + `['estoque',lid,'prata',5]` + `marca.oficina_paga += 7` (a atrasada antes): confira a forma em `oficina_propria.virada` :40. Obra em casa +1 bloco por `obra_abre` |
| `cadeira` | conta a noite em `bloco` (taverna, 1 bloco à noite); o dono antigo em `passivas/cadeiras`; `VEM` por `sorte` sem o da semana passada |
| `ouvido` | o fato nasce de `fato(E, tipo, alvo, r)`, sempre verdadeiro; o falso é `troca(fato)` (outro lugar, outro número), marcado `falso: True` **só** em `marca.renda` e em `so_mestre`. Chega com `soube` |
| `meia` | sai de `lugar.coleta.BEM` até o que há; metade fica com ele no lugar (`estoque`); ferramenta: um item dele, `dur soma −1`, em 0 para. Fundo: `fundo` +1 por semana |
| `corvo` | o dono por `sorte` entre os nomeados vivos do lugar; `achados` até 6; a moeda é tirada da bolsa no dia do achado |

## 2.4 As quebras
- A caixa (`caixa.nova`, 7 dias, `padrao='c'`, efeito = `passivas/letra/K`) e o comando `acaba K a|b|c` chamam a mesma `SAI[K](E, eu, letra, r)`. No passo 2, antes da quebra, `acaba` escolhe **sem perder** o que a quebra tomaria.
- **[muda] `meia`:** a galeria tem ar para 6 blocos: a caixa de 7 dias a mataria sempre. Prazo de **1 dia**; `acaba meia a [com=PID,PID]` cava um bloco pesado por chamada (`ato.passa`), chance `15 + 5·ajudantes + 5·grau de coleta`, conta `ar`; com dois ajudantes em 5 blocos dá 76%, dentro dos 60 a 80 do D§13.8. Longe, resolve na hora: 40%.
- `parte` e as saídas `denuncia`, `banco`, `muda`, `cala`: são `RESPOSTAS` da 16. Sem ela, caminho reserva: **a** tira 2 de fama do falsário sem nome e `passo=0`; **b** 8 blocos, `deve={}` e `idade` nova; **c** a parte rende metade. Nunca crie um falsário (SM§6).
- `banco` **a** (dois nomes) sem a 16: `sem_passo_ate = hoje+364`, `historia` da peça com os dois. **b**: muda de vila (`lugar` poe), papel ferreiro, dívida.
- `pe_fogo`: chame `quedas.tira_oficina(E, eu, 'fogo')` (quedas.py:1145): ela tira a oficina, abre o prazo e o verbo de refazer (`tabelas_quedas.FOGO`, `quedas` :1226). Não escreva prazo, conta nem verbo seus; a parte 2 só decide o que se salvou (guarda, peça ou pessoa) no mesmo dia, **antes** da chamada.
- `fica` **c**: a peça segue no Livro com dono novo **vivo**, ou solta; nunca some.
- Em todas: o outro lado morto → a saída vira "acabou", sem mágoa; longe → a letra vale, sem `ir`. Herdeiro: tudo com passo 1. `morreu(E, pid)`: tira o combinado de quem tinha o morto do outro lado, no ponto `morte` (devolve `ef`, não aplica).
- "Um drama por vez": o passo do `banco` não anda com `alma/...` de aprendiz aberto (leia por `lacos_var`, D§5.8) nem com `perto` da 16.
- `mexe PID`: usa `combinado_de` (dono puro) + `passivas/mexe`; 35% de saberem por `sorte`.

## 2.5 O mundo com a mesma coisa
`combinado_de(E, pid)` é pura e barata (chamada em tela e em `mexe`, não na virada de todos). A `repara PID` da parte 1 mostra `da_gente` + `combinado_de`. As frases de reino (D§9) ficam por `estado.da_etapa('reinos')`, só texto e crime (`reinos_leis.crime`) no `ensina` a estrangeiro.

# 3. PROVAS
Molde: `provas_vestes.py` (topo: `MOTOR10_MUNDO` numa pasta temporária **antes** de importar o motor). Mundo: `gera.mundo(semente)` + `etapa_variedade.entra(E, frentes=(...,'passivas'))`. Até 60 s cada arquivo; a força completa atrás de argumento (`provas_passivas.py forca`, 1.200 por linha). A coluna da direita é o que tem de **falhar** se o código da linha for apagado: confira uma por uma, apagando.

**`provas_passivas.py`**
| nº | prova | sem o código falha |
|---|---|---|
| P1 | sem marco: `_conta`, `vagas`, `habs_ocupam`, `vagas_livres`, `cabe` = a conta velha (copiada na prova) em 300 pessoas geradas; de novo **depois** de carregar um mundo com marco e voltar | `registra` só sobe `PROPRIA` |
| P2 | com marco, na cópia do save **em pasta temporária**: ninguém que cabia deixa de caber; nível 13 com 4 golpes aprende passiva e não golpe; 3 regras + 1 combinado: o quarto ocupa golpe; as quatro cópias dizem o mesmo | uma cópia não ligada |
| P3 | sem `S['var']`, 200 lutas com e sem o módulo: log idêntico; com `var` e sem `pas`, idem; os dez combinados, idem | dado a mais |
| P4 | para as 14 e as 12: uma cena em que age, uma em que `custa` dói, uma em que `anula` anula (78 casos, por tabela) | cada linha a sua |
| P5 | `ferro_primeiro` com irmão ao lado: a peça parte e o irmão segue por gastar; com `vs_salvo` do dia, não age; sangue e veneno não o chamam; o conserto recusa | ordem 48; `pas_golpe` por apagar |
| P6 | as três da queda juntas: age uma só | `pas_queda` |
| P7 | as 6 perdas lidas de volta; com 2 restando morre; a virada responde; `anos` passa em `aplica`; a sétima morre | evento errado na idade |
| P8 | bancada: +8 e +4 param em +8; −6 embaixo; `ferro_so` g1 não muda `c['teto']`; blocos da tela = blocos da obra | limite; `obra.mostra` |
| P9 | um dia não conta duas vezes; esperar parado não conta; 364 dias de ferreiro: 3 a 5 no grau 1, 1 ou 2 no 2, 0 no 3; no máximo uma subida por semana; o `passado` nunca sobe grau sozinho | conta por bloco |
| P10 | a entrada em mundo gerado (nenhum nome do segredo existe), no save copiado e com um dono morto; a ficha do jogador e a prata iguais; `valida` vazio | nome suposto |
| P11 | luta gravada em JSON e relida no meio, com `pas_*`: mesma luta | `set` no registro |
| P12 | nada de segredo: rode toda tela e toda recusa e procure os nomes de `tabelas_segredo.PASSIVAS`, "%" de passo e "falso" | vazamento |

**`provas_passivas_renda.py`**
| nº | prova | sem o código falha |
|---|---|---|
| R1 | `anda` pura, 20 sementes, um ano, 3 combinados, por mão: médias nas faixas de 2.2; nenhuma quebra a menos de 7 dias do `soube` nem de 28 da outra | qualquer troca na regra |
| R2 | um ano no mundo, 5 sementes: `mercado.prata_do_mundo` (e `reinos.prata_total`) igual TODO dia; líquido 3 a 12 por semana no justo; nunca acima do teto; aperto ≤ 1,5 × justo | prata que nasce |
| R3 | dois lados da mesma porta impossíveis por oferta, `aceita`, herança, `vira`; `vira` uma vez; `FECHA` nos dois sentidos | um caminho sem `fechada` |
| R4 | as 30 saídas, com o outro lado vivo, morto e longe; a **c** por prazo; `acaba` no passo 2 não perde nada; `valida` vazio depois de cada uma | saída sem ramo |
| R5 | os 11 braços dados: o número muda com o par e não muda sem | par não ligado |
| R6 | `ermo` desce o que saiu; mineiro vivo com 2 ajudantes em 5 blocos: 60 a 80% | matéria do nada |
| R7 | `ouvido` no passo 0 sempre verdadeiro; o falso contradiz algo conferível e nunca é acusado na tela | |
| R8 | os 8 achados × devolver, guardar, usar; os 6 `VEM`; os 7 de `FICA` | |
| R9 | custo: um dia parado grava 0 eventos; a semana, 1 de até 1 KB; +0,01 s por dia no ano | evento diário |

**A varredura do jogador (as duas partes, antes de devolver; moldes `provas_casos.py:600-696` e `provas_elementos.py:352-379`):**
1. Nenhum nome chamado que não existe: `python3 -m pyflakes` se houver; senão compile e chame cada função pública com um mundo real.
2. Mundo em pasta temporária, com gravação: 300 comandos **de verdade** sorteados (subprocesso ou `comando([...])` com `carrega`/`grava` entre eles), com argumento certo, errado, de gente morta, de lugar longe e vazio, e o relógio andando além do maior prazo (364 dias). Zero exceção (só `SystemExit` com frase), zero "recusado", `estado.valida(E) == []` a cada 20.
3. Todo verbo que MESA, `ver`, oferta e recusa mandam digitar existe em `COMANDOS` e passa em `tabelas_palavras`.
4. Toda recusa e todo erro calam o que o jogador não sabe: a recusa de um nome inexistente e a de um que ele não conhece são a mesma frase.
5. As provas velhas que a parte toca: P1: `provas_build`, `provas_arvore`, `provas_evolui`, `provas_novas`, `provas_vestes`, `provas_ganchos` · P2: `provas_mercado`, `provas_nome`, a do coletor, `provas_quedas` se existir. Mais de 2 minutos: em segundo plano. A bateria inteira é do integrador.

# 4. A ORDEM
**Parte 1:** (1) TP e os helpers de 0.2, com `PR` em `getattr`; entregue isto cedo, a parte 2 espera por eles → (2) a vaga, P1 e P2 → (3) contar, subir, `tem`, `do_corpo` → (4) a luta, P3 a P6 e P11, e a medida de força → (5) depois da luta e perdas → (6) bancada → (7) estrada, bloco, mina, fala, venda → (8) aprender, ofertas, tela, comandos → (9) entrada, P10, P12 → (10) varredura.
**Parte 2:** (1) TR e `anda` pura, R1 (não precisa da parte 1) → (2) registro, aceitar, larga, `vira`, com os helpers da parte 1 → (3) os dez que rendem, R2 e R6 → (4) sinais, zelo, quebras, R3 e R4 → (5) `VEM`, `ACHADO`, `FICA`, `ouvido` → (6) braços dados, `mexe`, `combinado_de` → (7) varredura.
**Uma espera da outra:** a parte 2, os helpers (1) e `fechada`; enquanto não chegam, escreva contra as assinaturas de 0.2 com um duble na prova. A parte 1, `COMANDOS`, `nasce`, `virada` e `ver`; sem eles o `getattr` cala.
**Medida de força (parte 1):** molde `provas_armas_forca.py` (mesma semente nos dois lados: `secrets.randbelow` trocado). Use nível que dê base entre 40 e 70%: contra três de nível 30, o meu protótipo no nível 40 já ganha 87%, e nessa altura o ganho aparece achatado. Baixe o nível ou suba os três antes de concluir. As três medidas pedidas: `um_por_vez` contra três; `ferro_primeiro` com e sem a peça (sem: 0 exato); `mao_matou` g2; e todas juntas até +10.

# 5. O QUE FICOU EM ABERTO (para quem coordena)
1. A tela do encontro (`viagem._le`) não tem ponto: pede-se 1 linha `# (variedade)` com um `getattr(passivas,'no_encontro',None)`. Sem ela, `senta` só aparece na MESA.
2. `S['poupou']`, `S['rendido_morto']`, `vencido` e `segura` só ganham vida com a área 11: sem ela, a `mao_poupa` só conta o que `luta.volta` vê (rendidos vivos no fim).
3. As saídas da quebra da `parte` e as lições do `banco` são da 16; aqui há caminho reserva, a trocar quando ela chegar.
4. A força foi medida só em protótipo (300 a 400 lutas por linha, três das passivas): o número que fecha é o da prova. As outras de luta (`dor_depois`, `cicatriz`, `voto_velho`, `mao_brasa`, `mao_matou` g3) não foram medidas.
5. `um_por_vez` mudou de número (do segundo inimigo, um terço) para caber na meta: é regra de jogo, convém o desenho dizer o mesmo.
