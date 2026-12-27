# PLANO DA ÁREA 4 · OFÍCIOS

Cópia: `/tmp/claude-0/s/862519917718/scratchpad/wt/a04/motor10` (tudo abaixo é relativo a ela; nunca `/home/user/ferir/motor10`).
O QUE fazer está em `projeto/etapa_variedade/areas/04_oficios.md` ("D" + seção). Aqui está o COMO. Onde os dois brigam, vale este: as diferenças levam **[muda]**, com o motivo.
Segredos: só em `areas/04_SO_O_MESTRE.md` ("SM" + seção). Nunca copiar para comentário, evento, notícia ou nome de comando; o código dele vai para `tabelas_segredo.py:45` (`OFICIOS = {}`), e só para lá.
As linhas de número foram conferidas no HEAD `e5d4c96`; se a linha andou, procure o nome da função.
**[testado]** = rodado hoje num protótipo fora da cópia (`provas_oficio.py` inteiro sobre ele: 57 de 57).

# 0. O QUE VALE PARA AS TRÊS PARTES

## 0.1 Quem é dono de quê
| módulo | tem `main`? | está em MODULOS? | quem o importa |
|---|---|---|---|
| `forja_alta.py` + `tabelas_forja_alta.py` (parte 1) | sim | já está (`ganchos.MODULOS` l.41; `tabelas_mundo.MODULOS` l.175) | o motor |
| `forja_saga.py` + `tabelas_forja_saga.py` (parte 2) | **não** | **não** | `forja_alta`, no topo |
| `forja_outros.py` + `tabelas_forja_outros.py` (parte 3) | **não** | **não** | `forja_alta`, no topo |

- As partes 2 e 3 não importam `forja_alta` no topo (círculo): dentro da função, `import forja_alta as FA`. Entre si, também só dentro de função. É o `import` do topo da parte 1 que registra os `@G.em` delas.
- O motor acha pelo NOME, no principal: `virada, bloco, mesa, voce, so_mestre, retomar, registra, pode_vestir`. Ajudante nenhum leva esses nomes. Nas partes 2 e 3 use `linhas_mesa, linhas_voce, linhas_mestre, linhas_retomar`.
- **Um só dono, sempre a parte 1:** `virada`, `mesa`, `voce`, `retomar`, `so_mestre`, `efeitos_entrada`, `pode_vestir`, `main`, `tem`, `fala_do_golpe` (a porta; o corpo é da 3), `muda_iid`, `destino`, a panela, o rumo das peças, e a escada `oo_remata`. As partes 2 e 3 devolvem **efeitos** ou **linhas**; só aplicam evento onde este plano diz.
- **Ordem nos pontos** (nunca duas iguais no mesmo ponto): parte 1 = a da tabela 1.2; parte 2 = a da parte 1 + 1; parte 3 = a da parte 1 + 2. Num ponto `primeiro` (`obra.recusa`, `venda.recusa`, `ato.tranca`, `queda.decide`, `viagem.recusa`), cada parte só responde pelo que é seu: parte 1 `o['tipo']=='forjar'` e `'conserto'`; parte 2 `o.get('oo')=='saga'`; parte 3 os outros `oo`.

## 0.2 Assinaturas fechadas (mudar uma é avisar as outras duas)
```python
# --- forja_alta (parte 1) ---
oc(E) -> dict                                   # E['mundo'].get('oculto') or {}
poe(k, v) -> ['mundo','oculto',k,'poe',v]       # k pode ser 'peca/IID.campo'
pm(E, iid) -> dict                              # peca/IID (cópia), {} se não há
do_ja(E, ja, cam, padrao)                       # o valor já com os efeitos do mesmo evento (0.4, item 5)
ap_mole(E, tipo, ef, onde, quem, texto) -> bool # aplica na virada sem derrubar o dia; conta em ap_mole.caiu
opostos(a, b) -> bool; familia(ess) -> str      # de tabelas_essencias
parcela(E, cat, peca, w=None) -> (materia, nucleo)
muda_iid(E, velho, novo, ja=(), fora=('laco',)) -> efeitos
destino(E, o, it, nome) -> (efeitos, frase)
teto_conserto(E, iid, mat=None) -> int
tem(w_ou_it, fogo) -> bool                      # it['mitica']['fogo'] ou o campo 'fa_fogo' do dict de luta
panela(E, pid) -> dict | None                   # marca.ativas.brasa viva
acende_ef(E, pid, fogo, dias, ja=()) -> efeitos # grava marca.ativas INTEIRA, com brasa=dict(da ficha, fogo=K, ate=DIA)
oo_remata(E, o, fecha=False) -> dict            # {'saga': forja_saga.remata}.get(oo, forja_outros.remata)
fala_do_golpe(S, f, w) -> (ess, n) | None       # chama forja_outros.do_golpe
ensina_pg(E, pid, cap, k, t) -> efeitos         # página do caderno, sem ponto na chave
# --- forja_saga (parte 2) ---
saga(E, pid) -> dict | None ; c_saga(E, a) -> str ; remata(E, o, fecha) -> dict(fim,item,rolagem,sai,texto)
conta(E, pid, o) -> c                           # c['saga']=dict(nasce,muda,menor,solta)
vira(E) -> [linhas]                             # chamada pela virada da parte 1
gasto(E, 'fogo'|'lugar', K) -> iid | None ; desfaz(E, pid, iid) -> str
morreu(E, pid) -> efeitos ; linhas_*(E)
# --- forja_outros (parte 3) ---
remata(E, o, fecha) -> dict ; do_golpe(S, f, w) -> (ess, n) | None
corpo_gole(E, pid) -> [(ess, n)] ; mao2(E, iid) -> dict | None
c_manda(E,a) c_da(E,a) c_combina(E,a) c_quebra(E,a) c_abre(E,a) c_faz(E,a) -> str
vira(E) ; morreu(E, pid) ; linhas_*(E) ; entrada_ef(E) -> [(tipo, ef, texto, lugar)]
```

## 0.3 Campos, dono e prazo
| campo | dono | morre quando |
|---|---|---|
| obra: `apuro=dict(k,n[,quem])`, `apuros=[[k,letra]]`, `fecha_ja`, `espera_ate`, `pediu`, `assenta` | 1 | com a obra. **Sempre objeto novo**: nunca `o['apuros'].append` |
| item, só ao nascer: `trato assenta defeito_de mitica` (`materia_de liga liga_de nucleo_*` já são da 1 e da 3) | 1; `mitica` 2 | com a peça |
| `peca/IID.` `trinca viram ninguem leve duas_maos` (cada um `{'d':dia,...}`) `fala1`(essência) `falha` `atos` `atos_d` `viradas=[dias]` `apelido` `antes` `muda_ate` | 1 | com a peça; os de dia, no dia |
| `peca/IID.mitica` (só o que mudou depois) | 2 (a 2ª área já o lê: `marcas_var.mitica` 830) | desfeita |
| `peca/IID.mao2`, `peca/IID.com` (PID), `peca/IID.partida` | 3; `partida` 1 | tirada; entregue; nunca |
| `falha/OID` | 1 | `fim_`, ou a 4ª da mesma pessoa, ou a 61ª do mundo (a mais velha) |
| `jeito/MAT` na ficha de páginas; `forja_alta/jeitos` (número; a 12 já o lê) | 1 | nunca |
| `marca.oo` | 3 | gasto; dict vazio vira `None` |
| `marca.mao_perdida`, `marca.anos_a_mais` (o segundo já é da 1: soma, nunca `poe` cego) | 2 | nunca |
| `saga/PID`, `mitica/fogo/K`, `mitica/lugar/K`, `oficina/teto/LID`, `SAGA/mundo` (a do rival) | 2 | fim; desfazer; nunca; fim |
| `oficio/PID` (ferramenta dada), `pedido/N`, `borra/N` | 3 | 7 dias depois de tomada; entregue; 14+7 dias |

`marca.X` só aceita `X` inteiro (nada de `marca.oo.flechas`): monta-se o dict todo. No `oculto` só o PRIMEIRO ponto separa: `peca/i0001.mao2` sim, `peca/i0001.mao2.est` não. **Nunca** `poe` o `peca/IID` inteiro (só `muda_iid` pode): 1, 2, 3 e 12 guardam campos lá.

## 0.4 As leis do motor que já derrubaram outras áreas
1. **Dado a mais em fluxo antigo.** Nada de `teste.rola`, `luta.D` nem `estado.sorte` em caminho que já existia, nem para calcular tela. Escolha fechada: `estado.sorte_fixa(E,'forja_alta|...')`. Na virada: `estado.sorte(E,'forja_alta|...')`, e uma vez por chave e dia. Dado do jogador: `teste.rola`. Na luta: `luta.D`, só com `S.get('var')` e só quando a coisa existe.
2. **A tela não muda a conta.** `obra.mostra, peca.mostra, luta.opcoes, mesa, voce, so_mestre` não gravam nem põem campo em `S`/`f`/`w`. `ver` duas vezes, mesmo JSON.
3. **Referência velha.** Depois de `estado.aplica`, `p`, `o`, `it` guardados antes são outros objetos: ler de novo pelo id.
4. **`sys.exit`** só em comando e antes de gastar. Em gancho de `virada`, `bloco`, `morte`, `luta.*` ele mata o dia: ali é `ap_mole`, e a prova exige `ap_mole.caiu == 0`.
5. **Dois efeitos no mesmo evento.** Quem lê do mundo o que o mesmo evento já mudou, apaga. Use `do_ja`:
```python
def do_ja(E, ja, cam, padrao):   # cam = 'peca/i0001.atos' ou 'falha/o0003'
    for f in reversed(list(ja)):
        if f[:3] == ['mundo','oculto',cam] and f[3] == 'poe': return copy.deepcopy(f[4])
    k, _, s = cam.partition('.'); v = (E['mundo'].get('oculto') or {}).get(k)
    if s: v = (v or {}).get(s)
    return copy.deepcopy(v) if v is not None else copy.deepcopy(padrao)
```
6. **Campo recusado.** Peça nascida só aceita a lista de `estado` (dono, uso, onde, nome, dur, dur_max, historia, efeito...). `materia_de, liga, trato, nucleo_*, assenta, mitica` só no `['item','nasce',it]`: quem quer mudá-los faz peça nova (`muda_iid`).
7. **Prata** sai e entra no mesmo evento, de bolsa que existe (`min(pede, tem)`). A prova soma pessoas + lojas + caixas antes e depois.
8. **Texto do que o jogador não sabe** começa por `(segredo do Mestre)`; o tipo `variedade` é só do mundo que anda sozinho (o que o jogador faz: `forjar`, `servico`, `investigar`...: copie `feras.tipo_do_ato`, l.917).
9. **Gente e lugar do save nunca no código** (fora `tabelas_segredo.py` e `efeitos_entrada`). Id que não existe naquele mundo: a linha se cala.
10. **Todo custo se diz com número**: no dia `materiais_defeito.cobrou(E, peca, o_que, quanto, dito)` l.28; na luta `sofreu` l.165 e `tirou` l.173. Matéria sempre por `estado.nome_bem(bem, p)`.
11. Primeira linha de `virada/mesa/voce/so_mestre/retomar/registra` e de todo comando: `if not G.vale(E): return` (comando: `sys.exit` curto). `main` com `@G.na_tela`; `G.tela_inteira()` é a 1ª linha do `if __name__`.
12. **JSON:** chave de dict vira texto, tupla vira lista. Gravar já como lista; comparar `d['1']`, não `d[1]`.
13. **Todo comando citado numa tela existe** e aguenta argumento torto: a AC7 de `provas_acertos.py` o roda. Id inexistente, número negativo, texto vazio: frase e "Nada mudou.", nunca traceback.
14. Linha posta em função que já existe leva `# (variedade)` no fim.
15. **Id que vai nascer:** `f"i{E['itens']['seq']+1:04d}"`, contando quantos `nasce` vêm antes no MESMO evento.
16. Área ausente (5 `armas_var`, 6 `vestes`, 7 `elementos`, 8 `ativas`, 9 `passivas`, 10 `ramos`, 16 `oficina_viva`): `m = estado.da_etapa('vestes'); f = getattr(m, 'passa', None)`; sem ela, a coisa fica calada e a tela diz "ninguém daqui sabe" (nunca "não existe ainda").

## 0.5 O que muda em arquivo que já existe
| onde | parte | mudança |
|---|---|---|
| `tabelas_oficio.py:285` `pede_nucleo` | 1 | trecho em 1.3 |
| `oficio.py` 587 e 638 (`partes_da_obra`, `valor`) | 1 | `forja_alta.parcela` |
| `oficio.py` 865-878 `_nucleo` | 1 | menor (só porta da matéria) e maior; sem ID nunca escolhe, com o marco |
| `oficio.py` 926 `pede` (935), 1046, 1048 `forjar` | 1 | `pede_nucleo(cat,E)`; `assenta` no registro; as linhas novas |
| `oficio.py` 1246, 1260 e 1414-1450 (os dois remates) | 1 | `destino` no lugar do `some` |
| `oficio.py` ~1276 | 1 | texto "e núcleo X" só se a porta foi a do bicho |
| `oficio.py` 1497 `larga` | 1 | com dados caídos, `frio` e `na-mao` devolvem o núcleo |
| `oficio.py` 1523 `consertar` | 1 | `teto_conserto`; mão da Mítica (1.8) |
| `oficio.py` 2169 `main` | 1 | `escolhe, falha, jeito`; em `peca(i)`, `forja_alta.na_peca(E,pid,x,op)` **no lugar** de `materiais.na_peca` (ela chama a da 1 por dentro) |
| `tabelas_palavras.py` | 1 (de uma vez, para as três) | `_OBRA` + `assenta tipo vara com`; `escolhe falha jeito`; `PALAVRAS['forja_alta']` inteiro (1.9) |
| `caderno.py:12` CAPITULOS | 1 | `apuro falha jeito fogo mao` (acrescentar só o que falta) |
| `bancada.py:565` `cresceu` | 1 | `muda_iid` (1.7) |
| `bancada.py` 466 `grava_pedra`; `encanto.py` 87, 120; `alquimia.py` 83, 102 | 1 | "núcleo **ou** 1 de matéria de nome" da Épica em diante (1.3) |
| `rivais.py` 517 e `unica_oficio.py` 907 | 1 | mão ≥ 8 usa a matéria da carga; `carcaca_unica` grava `nucleo_de` |
| `materiais_mundo.py:913` | 1 | `and nucleo` na recusa "da Épica para cima" (hoje a liga de casamento sem núcleo é recusada; D §3.1 a quer). O texto fica igual: `provas_materiais_mundo.py` ~981 o procura |
| `materiais.py` `_tr` 629 | 1 | uma linha: `if s == 'meu': x = peca.get('meu') or {}` (1.6). `na_peca` l.611 já aceita `trato=meu` com a página `jeito/MAT` |
| `materiais.py` `_como_esta` 248 | 3 | uma linha: o Avesso (3.6) |
| `estados_var.py` `_toques` 513 | 3 | pergunta `forja_alta.fala_do_golpe(S,a,w)` antes de `w['ess']` |
| `cozinha.py` 12 `_gasta`, 29 `qual`; `encomendas.py:195` `serve`; `ato.py:393` `luta_nova`; `duelo.py:481` `abre` | 3 | 3.7 e 3.5 |
| `tabelas_segredo.py:45` | 1 | o dict de SM §1, inteiro |
| `estado.py` | ninguém | nada. Campo que faltar se pede ao integrador |

**[muda] D §9 item 3 não se faz.** A saga é obra `outro` com conta própria (2.4): `FORJA_ATE`, `VALOR_CD`, `VALOR_CD_ACIMA`, `MAO_DA_OBRA`, `blocos`, os três `L=len-1` e o `+1` ficam como estão. Motivo: nada daquilo precisa mudar para a Mítica nascer **[testado]**: a peça de cat 6 nasce, passa em `estado.valida`, aparece no `ver`, vai ao `estado.lutador`; e a escada de hoje fica intacta sem prova. De graça: Lendária nunca nasce 6, loja e robô nunca pedem 6.

Campos de `peca/IID` que já são da área 1 e **já têm leitor** em `materiais._como_esta` (l.248-280): `alma_dorme`=dia (a liga cala até lá), `dorme`=dia (a peça é só metal até lá), `forro`=verdade (defeito pela metade), `calma=[dia|None, 0|1]`, `dobro`. Usem-se esses; não inventar outro nome.

## 0.6 O que o crítico mandou medir primeiro
| | já medido hoje | o que a prova guarda |
|---|---|---|
| **(a) as duas portas** | a soma e as chances saem **idênticas** (folga 0) pelas duas portas em 4 ferreiros (somas 152/174/214/263). Sem o marco, `provas_oficio` 57/57 | F1, F2 (parte 1) |
| **(b) os apuros** | com os números de 1.5: a saída mais escolhida, em qualquer dos três robôs, fica em 70% ou menos; tirar antes dá a MESMA chance do degrau de baixo e custa o dobro dos blocos; o teto do Processo corta trato+apuro+passiva juntos | F3, F4, F5 (parte 1) |
| **(c) o corpo inteiro** | a lei das três vozes aguenta gole, arma e veste (ver 3.3). A FORÇA não se mede ainda: os verbos de arma e de veste são das áreas 5 e 6, ausentes | O1 a O3 (parte 3) |

# 1. PARTE 1 · `forja_alta.py`, `tabelas_forja_alta.py`, `provas_forja_alta.py`

## 1.1 Tabelas
Copiar do desenho, literais: `APUROS` (com as mudanças de 1.5), `ASSENTA`, `NA_BANCADA`, `CEDE`, `FALHAS`. Mais: `MARCOS={2:(.5,),3:(.34,.67),4:(.34,.67),5:(.25,.5,.75)}`, `VALOR_NOME={3:60,4:80,5:100}`, `PRESSA=-2`, `DEGRAU=20`, `FORA=('a fornalha apagada',)`, `RUMOS` (a tabela do §5 em dict: `quando, faz, defeito, resposta`), `VIRADA={3:3,4:5,5:8}`, `VIDAS={3:1,4:2,5:3}`, `ENTRE=91`, `FALHAS_VIVAS=3`, `FALHAS_TETO=60`. Imports do arquivo de tabelas: só outras tabelas.

## 1.2 Onde se liga
| ponto | ordem | função | faz |
|---|---|---|---|
| `obra.recusa` | 40 | `_recusa(E,pid,o)` | `conserto`/`ajustar`: só `partida` e Mítica (1.8), senão None **na 1ª linha**. `forjar`: apuro aberto; `espera_ate`; `na-mao` sem a pessoa presente no último terço; `ele_pede` por pagar; sem porta nenhuma (nunca se `o.get('previa')`, nem com `carcaca_unica` em `o['un']`); núcleo menor sem matéria de nome; núcleo com `casa-vizinha/distante/oposta`; bigorna oposta (`falha/OID` `bigorna` naquele lugar) |
| `obra.valor` | 1, 55, 90 | `_base`, `_apuros`, `_corte` | 1.4 |
| `obra.pesos` | 40 | (à escolha) | bigorna que lembra: ×2 no efeito da essência, 0 no da oposta |
| `obra.nasce` | 90 | `_nasce` | `trato`, `assenta`, frases dos apuros em `it['historia']`; peça <3 perde os campos do núcleo |
| `obra.fechou` | 90 | `_fechou` | `oo`: sai na 1ª linha. Senão, na ordem: marcas dos apuros em `peca/IID`; `falha`; freguês; jeito ("há um terceiro") |
| `obra.mostra` | 40 | (à escolha) | duas portas com "Você tem: ..."; "obra longa: vai perguntar N vezes"; o apuro aberto com as duas saídas **e a chance depois de cada uma** (`oficio.valor` sobre uma cópia da obra) |
| `obra.bloco` | 40 | (à escolha) | `NA_BANCADA` (só as que têm número) |
| `peca.mostra` | 40 | (à escolha) | falha, marcas que `pid` sabe, apelido, "ela espera por você" |
| `venda.recusa` | 40 | (à escolha) | `peca/IID.com` de outro; peça prometida ao freguês do sinal |
| `peca.revendida`, `conserto`, `peca.feito` | 40 | (à escolha) | `trinca` calada; `tardia` que se perde; atos |
| `luta.depois` | 95 | (à escolha) | atos, apelido, a pergunta do `ultimo` |
| `luta.caiu` | 95 | (à escolha) | `ultimo` (1.7) |
| `queda.decide` | 95 | (à escolha) | a mesma pergunta na estrada |
| `ficha.peca` | 40 | (à escolha) | `fria`, `separadas`, `torta`, `trinca`, `fa_fogo` |
| `luta.golpeou` | 95 | (à escolha) | núcleo a frio que se solta (`luta.D`, só se a peça tem `assenta=='frio'` **e** o golpe foi crítico) |
| `morte`, `heranca` | 95 | (à escolha) | falhas do morto, `herda`, `muda_ate` do `na-mao`; chama `forja_saga.morreu` e `forja_outros.morreu` |
| `bloco` | 95 | (à escolha) | panela que come; `fugiu` perto |
| `fala.conta`, `noticia.diz` | 95 | (à escolha) | boatos do §7 |

`obra.recusa` responde a três perguntas diferentes (abrir, continuar, conserto): cada ramo olha `o['tipo']`, `o['blocos']` e `o.get('previa')`.

## 1.3 As duas portas: trechos prontos [testado]
```python
# tabelas_oficio.py:285     (sem E, ou sem o marco: como hoje)
def pede_nucleo(cat, E=None): return cat > (5 if E is not None and __import__('ganchos').vale(E) else M.MATERIA_ATE)      # (variedade)
def aceita_nucleo(cat): return cat > M.MATERIA_ATE      # (variedade)
# oficio.py:587 (partes_da_obra)
import forja_alta; vmat, vnuc = forja_alta.parcela(E, cat, peca, w)      # (variedade)
dela = dict(materia=[('matéria', vmat), ('núcleo', vnuc)] + prep.get('materia', []), ...
# oficio.py:638 (valor): c['materia'], c['nucleo'] = a mesma chamada
# oficio.py:1046 e 1048 (forjar)
nid = _nucleo(E, pid, cat, nucleo) if (O.pede_nucleo(cat, E) or nucleo) and not (A and A.get('sem_nucleo')) else None
reg = dict(..., nucleo=nid, **({'assenta': peca['assenta']} if peca.get('assenta') and nid else {}))
# oficio.py:872 (_nucleo)
if it['cat'] != cat and not (G.vale(E) and it['cat'] >= max(3, cat - 1)): sys.exit(...)      # o texto de hoje
# oficio.py:1246 (_remata_valor) e o par em _remata_forja
nef, ndiz = __import__('forja_alta').destino(E, o, it, nuc) if nid else ([], ''); ef += nef      # no lugar de ef.append(['item', nid, 'some'])
#   e, no texto da perda (1260 e 1450), `ndiz` no lugar de (f' e some {nuc}' if nuc else '')

def parcela(E, cat, peca, w=None):      # forja_alta
    m = O.VALOR_MATERIA[min(cat, len(O.VALOR_MATERIA)-1)]; n = O.VALOR_NUCLEO.get(cat, 0) if not w or w.get('nucleo') is None else w['nucleo']
    if cat >= 3 and G.vale(E) and (peca or {}).get('materia_de'): return VALOR_NOME[min(cat, 5)], 0
    return m, n
def do_fogo(peca): return bool(peca.get('nucleo')) and (peca.get('assenta') or 'no-fogo') == 'no-fogo'
```
- **[muda §3.1] O PROCESSO conta Afinidade e Sabedoria nas DUAS portas** (e no `frio`): `atributos_da_parte` não muda. Com os atributos da Rara (Vigor), o Mestre do mundo iria de 27,3% para 45,3% pela porta da matéria, e a folga pedida é 1 ponto.
- `peca['nucleo']=ID` se escreve em `na_peca`: a prévia (`pede`) e a obra leem o mesmo dict e dão a mesma chance. Tudo o que se diz ao abrir vai em `peca`: `materia_de trato liga alma nucleo assenta com_nucleo tipo_fino meu`.
- Com o marco, `_nucleo` só é chamado se `nucleo=` foi dito: nunca escolhe sozinho. Núcleo na mão e não dito: uma linha avisa.
- `na_peca(E,pid,x,op)`: confere e guarda `nucleo assenta tipo`; se `assenta=na-mao`, `com=` é de quem vai usar → `peca['com_nucleo']`, e só segue para `materiais.na_peca` se o `pede` do trato também quer gente; `trato=meu` põe `peca['meu']` (1.6); depois `return materiais.na_peca(E,pid,x,op2)`.
- **Foco e amuleto** (`_remata_forja`, Teste de Passar): `mais += min(3, max(-2, soma_do_corte // 4))`, no mesmo lugar onde `conta` é lida por `pede` e pelo remate. As duas portas abrem; a CD não muda.
- **Leva, gravação, runa, pedra, Épica+:** `forja_alta.essencia_alta(E, pid, cat, nucleo, materia, onde) -> (nid, efeitos, extra)`: com `nucleo=`, como hoje; com `materia=NOME`, 1 unidade de cat igual (erva ou peçonha na leva); sem nenhum, `sys.exit` com "Você tem: ...". Chamada só com o marco; entra em `encanto.py:87` e `:120`, `bancada.py:466`, `alquimia.py:102`. As opções `materia nucleo` entram nas palavras desses comandos.
- **O mundo:** `rivais._r_forja` fica na porta do bicho; se `ma >= 8` e o ferreiro tem na `carga` matéria de nome de cat igual em quantia, `it['materia_de']=`, a carga sai no mesmo evento, e o núcleo entra junto. Sem dado novo.

## 1.4 O teto do Processo [testado]
```python
@G.em('obra.valor', 1)
def _base(c, E, pid, o):
    x = next(y for y in c['partes'] if y['parte'] == 'processo'); c['fa_base'] = len(x['mais']); pc = o.get('peca') or {}
    if o['cat'] >= 3 and pc.get('materia_de') and not do_fogo(pc): c['teto'] = min(c['teto'], o['cat'])      # ACIMA DO FERRO pede núcleo no fogo
    return c
@G.em('obra.valor', 55)
def _apuros(c, E, pid, o):
    for nome, n in somas(E, o): oficio.na_parte(c, 'processo', nome, n)
    if o.get('fecha_ja'): c['teto'] = max(0, c['teto'] - 1); oficio.na_parte(c, 'materia', 'saiu do fogo antes', -DEGRAU)
    return c
@G.em('obra.valor', 90)
def _corte(c, E, pid, o):
    x = next(y for y in c['partes'] if y['parte'] == 'processo'); L = x['mais'][c.pop('fa_base'):]
    s = sum(n for k, n in L if k not in FORA); a, b = TE.PROCESSO_TETO; q = max(a, min(b, s)) - s; c['fa_extra'] = s + q
    if q: oficio.na_parte(c, 'processo', 'mais fogo não ajuda: já está no ponto' if q < 0 else 'pior que isto não fica', q)
    return c
```
`fa_base` marca onde acaba o que a conta de hoje já tinha (mão, oficina, preparo, povo): tudo o que vier depois, de qualquer área, está sob o teto. Conta conferida: trato 8 + apuros 10 = 18, corte −6; três apuros de −3 e nada mais, corte +1. As parcelas que as **únicas** põem no Processo entram antes do ponto, e ficam de fora do teto (dúvida D5).

## 1.5 Os apuros
```python
def marcos(o): return [m for m in dict.fromkeys(math.ceil(f*o['pede']) for f in MARCOS.get(o['cat'], ())) if 0 < m < o['pede']]
def para(o): pc = o.get('peca') or {}; return o.get('tipo') == 'forjar' and not o.get('oo') and (o['cat'] >= 3 or bool(pc.get('materia_de') or pc.get('liga') or o.get('nucleo')))
def prox(o): L = marcos(o); i = len(o.get('apuros') or []); return L[i] if i < len(L) else None      # pelo que já se respondeu, não pelos blocos: o `pede` cresce no meio
def ate_marco(E, o, n):      # oficio.continua l.1112 já chama
    if not para(o) or o.get('fecha_ja'): return n
    m = prox(o); return n if m is None else max(0, min(n, m - o['blocos']))
def chegou(E, pid, oid):     # l.1118 já chama, depois do ato.passa
    o = E['itens']['obras'][oid]
    if para(o) and prox(o) is not None and o['blocos'] >= prox(o) and not o.get('apuro') and (k := qual(E, oid, o)): estado.aplica(E, 'forjar', [['obra', oid, 'apuro', 'poe', dict(k=k, n=o['blocos'])]], quem=[pid], texto=...)
```
- **Não** procurar "o primeiro marco maior que `blocos`": apuro que gasta blocos aumenta o `pede`, o mesmo marco anda para a frente e pergunta duas vezes. Por isso `prox`. (O protótipo testado usava a forma simples, com apuros que não gastavam blocos; `prox` foi conferida só por simulação, 20.000 obras com `pede` crescendo: nunca trava, nunca repete, nunca pula. No motor de verdade, é a prova F6.) O último marco é `len(apuros) == len(marcos(o)) - 1`.
- **Qual:** candidatos por `cabe`, fora os de `o['apuros']`, na ordem da tabela; `estado.sorte_fixa(E, f'forja_alta|apuro|{oid}|{n}')` por peso. Nenhum: grava `['-','-']` em `apuros` e segue. Com núcleo (menos o `dado`) o 1º é `ele_pede`. Leia SM §2.1 antes de fechar a função.
- Gente (`fregues`, `quatro_maos`): o PID escolhido vai em `apuro['quem']`, para a tela e a resposta falarem da mesma pessoa. Morreu ou saiu antes da resposta: a saída `a` some, com uma linha.
- `escolhe OBRA a|b|pressa`: calcula tudo, confere o que se paga (matéria, prata, corpo), **depois** aplica UM evento com `['obra',oid,'apuros','poe', velhos+[[k,letra]]]`, `['obra',oid,'apuro','poe',None]`, os custos, e as frases. `blocos`: `['obra',oid,'pede','soma',max(1,ceil(x*pede0))]`. `espera`: `espera_ate`=dia+n. `noite`: `ato.passa` até a alvorada.
- `somas(E,o)` lê `apuros` e a tabela; a `pancada` sai de `sorte_fixa(E,f'forja_alta|pancada|{oid}')` (e a tela só diz "quase sempre").
- `ele_pede` a: `o['pediu']=True` (a 3 já o lê, `nucleos.py:299`) só quando o `quer` foi cumprido; prazo 7 dias em `apuro['ate']`; o que se cumpre lê-se do CONTADOR da 3 (`nucleos.atende_v`), menos os três de `CEDE`. b ou pressa: `nucleo/NID.humor='em fúria'`.
- **Armadilha:** `poe` em `nucleo/NID.humor` de núcleo ainda sem registro cria um dict só com `humor`, e a virada da 3 deixa de batizá-lo (falta `dia`, `dono`). Sem registro, grave inteiro: `poe('nucleo/'+nid, dict(humor='em fúria', dia=hoje, dono=dono))`.

**[muda §3.3] Os números** (com os do desenho, três apuros passavam de 80% numa saída só):
| apuro | a | b |
|---|---|---|
| trinca | `blocos=.03, comum=2`; **`dur=+.10`** | `soma=3`, marca |
| passou_da_cor | carvão 4×cat, `blocos=.03` | ferida leve; `soma=2` |
| tempo_virou | cobiça 1, notícia; `soma=2` | `blocos=.03, cansaco=2` |
| suor | `espera=4`; `soma=4` | como está (`dorme`=hoje+30; `forro='suor'`) |
| nao_pegaram | `alma=1`; `soma=3` | `blocos=.04`; `alma_dorme`=hoje+60 |
| ja_e_boa | `fecha_ja` | `soma=0` |
| faltou_ferro, pancada, fregues, quatro_maos, quem_fala, ele_pede | como no desenho | |
| a pressa | **−2** (não −3) | |

Medido, 200 obras variadas por apuro, % de `a` nos robôs `categoria`/`custo`/`meio`: trinca 48/64/54 · passou 43/57/47 · tempo 70/54/66 · suor 52/44/50 · faltou 34/34/34 · pancada 38/38/38 · quatro_maos 58/48/53 · nao_pegaram 68/66/68 · ja_e_boa 32/69/44.
**O robô da prova** (sem isto a medida não quer dizer nada): escolhe a saída de maior `Δchance × W − custo × C`, com (W,C) = (1.25,.85), (.7,1.15), (1,1); 200 obras sorteadas entre 4 perfis de ferreiro × cat 3-5 × trato 0/0/4/6/10 × outros 0/0/3/5 × uso ou venda × pressa .6/1/1.6 × luta marcada em 35%, só as de chance entre 5 e 99%. Custo em fração da obra: ferida leve .22 com luta, .05 sem; cansaço .012 por ponto; comum .01 por unidade; espera .6×dias/blocos×pressa (+.05 se pressa>1); opinião .03; trinca .14 no uso, .05 na venda; `viram` .12/.02; `ninguem` .03/0 (e vale .10 no uso); `leve` .02/.07; dormir .12 com luta, .02 sem; meio defeito −.10/−.05; `quatro_maos` .10 na venda, .06; alma .15; blocos `max(1,ceil(x·B))/B×pressa`.

**[muda §3.3] `ja_e_boa`:** a parcela da matéria passa à do degrau de baixo (−20) e o teto desce 1. Com a parcela inteira, tirar antes renderia MAIS por bloco que o degrau direto (Mestre do mundo, Única→Épica: ,0148 contra ,0101 por bloco; Mestre de build, Lendária→Única: ,0023 contra ,0010), que é o que o crítico proíbe. Assim a chance é igual à do degrau direto (98,6% e 98,6% na Rara do Mestre de build), e o custo em blocos é o dobro (18 contra 9; 55 contra 27; 183 contra 81). Efeitos [testado]: `['obra',oid,'pede','poe',o['blocos']], ['obra',oid,'fecha_ja','poe',True]`, e logo `oficio.continua(E,pid,oid,0)`, que remata. A 3.8 não corre com `fecha_ja`. "85% ou mais" (D §13) só vale para quem já teria 85% direto.
**Quanto a soma do Processo muda a chance** (o que a tela vai mostrar): Mestre do mundo, Épica: −6 16,4 · −3 21,3 · 0 27,3 · +4 37,0 · +6 42,5 · +8 48,2 · +12 60,1. A meta "até 20 pontos acima" (D §13) cabe até +8; o teto +12 dá +33 (dúvida D3).

## 1.6 Destino do núcleo, assentar, jeito, falhas
```python
def destino(E, o, it, nome):      # [testado: 4 combinações de porta e assento × 3 resultados]
    nid = o.get('nucleo'); nu = E['itens']['itens'].get(nid)
    if not nu: return [], ''
    if not G.vale(E): return [['item', nid, 'some']], f' e some {nome}'      # sem o marco, letra por letra o de hoje
    j = o.get('assenta') or 'no-fogo'; sai = it['cat'] if it else None
    if sai is not None and sai >= 3: return [['item', nid, 'some']], ''
    if j == 'frio': return [], f'; {nome} não chegou a entrar, e fica na mão'
    if j == 'na-mao': return furia_ef(E, nid), f'; {nome} volta à mão, em fúria'
    if sai is not None and (o.get('peca') or {}).get('materia_de'): return furia_ef(E, nid), f'; {nome} não cabe numa peça assim: volta à mão, em fúria'
    return [['item', nid, 'some']], f' e some {nome}'      # as falhas `fria` (saiu) e `fugiu` (perdeu) contam para onde ele foi
```
- `it` é None também quando o **reforço** não pega (o remate zera `it` antes): o núcleo no fogo some, como hoje; frio e na-mao voltam.
- `_nasce` (90): se `it['cat'] < 3`, `pop` de `nucleo_de nucleo_cat nucleo_essencia nucleo_humor assenta`: a área 3 os grava em ordem 50 mesmo em peça Rara. Senão `it['assenta'] = o['assenta'] or 'no-fogo'` (só com núcleo) e `nucleo_cat=min(cat do núcleo, cat da peça)`. `na-mao`: `muda_ate` só quando muda de dono.
- `na-mao` no último terço (`blocos >= 2*pede//3`): a pessoa vai no `com=` do `ato.passa`; ela tem de estar no lugar.
- **O terceiro jeito.** Página `jeito/MAT` (caderno, com o nome dado); o conteúdo da mistura vai em `peca['meu'] = dict(pede=…, custa=…, da=…)`, montado em `na_peca` a partir da página: `pede` = união (dois valores diferentes da mesma chave = impossível: a tela avisa ao escrever, com o par que briga); `custa` = soma dos números, lista dos textos; `da` = os dois bens escolhidos (`soma` = a maior) mais todos os males. O que ele já fez fica em `forja_alta/fez.PID|MAT = ['a','b']` (`oculto`, gravado em `_fechou` quando a peça nasce com `trato` a ou b): não se conta pelas peças do Livro, que somem. Cada jeito escrito soma 1 em `forja_alta/jeitos` (a 12 já o lê).
- **Falhas.** `falha(E, o, fim, dados)`: só se `para(o)`, não `fecha_ja`, não `o.get('velha')`, `fim in ('abaixo','perdeu')`. `dados` = `o['dados']` do `o2`, a rolagem: `dados['partes'][i]['dado'][0] == 1` é "tal parte em 1" (o dado calado, `fixo`, não conta). Percorre em ordem; a 1ª cuja causa bate passa por `estado.sorte_fixa(E,f'forja_alta|falha|{oid}|{k}').random() < p`. `abaixo` → `peca/IID.falha=K` (com dados próprios em `peca/IID.falha_x`); `perdeu` → `falha/OID`.
  - `separadas`: a segunda peça nasce em evento próprio, com `dur` metade; a primeira já existe: `['item',iid,'dur_max','soma',-n]`. A essência de cada uma precisa de campo de nascença: use `muda_iid` na primeira, no mesmo evento.
  - `fugiu`: `['lugar',ermo,f'bichos.{esp}','soma',1]`; morto (o `luta.depois` com `falha/OID.lid`), devolve UM núcleo da mesma `de` e `cat`. Se a luta já deu núcleo por ali (a 3 dá), não devolve outro.
  - `torta`: o dono certo nunca aparece em tela, nem em `peca.mostra` do Mestre jogador (SM §10 última linha; é prova).
  - `tardia`: no dia, `muda_iid` para a peça de categoria acima, com `bancada.cresceu`.
  - `clarao`: o fogo da oficina "desce uma categoria": some `('processo','o telhado foi',-1)` em `obra.valor` 55 naquele lugar, fora do corte (`FORA`), até `conserta`.
  - teto: a 4ª viva da pessoa varre a mais velha; a 61ª do mundo, idem. Virada percorre só chaves `falha/`.

## 1.7 As peças que mudam de rumo e o IID novo
`muda_iid` [testado: `valida` vazio, nenhuma referência ao velho senão em `antes`]:
```python
NASCENCA = ('materia_de','liga','liga_de','nucleo_de','nucleo_cat','nucleo_essencia','nucleo_humor','trato','assenta','defeito_de','mitica','ligado','tom','promessa','jeito','viva','segunda')
def _troca(x, a, b):      # todo `a` (inteiro, ou como o último pedaço de 'raiz/ID') vira `b`; e se mudou
    if isinstance(x, str): return (b, True) if x == a else (x[:-len(a)] + b, True) if x.endswith('/' + a) else (x, False)
    if isinstance(x, (list, tuple)): L = [_troca(y, a, b) for y in x]; return [y for y, _ in L], any(m for _, m in L)
    if isinstance(x, dict): L = [(_troca(k, a, b), _troca(v, a, b)) for k, v in x.items()]; return {k[0]: v[0] for k, v in L}, any(k[1] or v[1] for k, v in L)
    return x, False
def muda_iid(E, velho, novo, ja=(), fora=('laco',)):
    ef = []; feito = {tuple(map(str, f[:3])) for f in ja if len(f) > 2}; oc = E['mundo'].get('oculto') or {}
    for k in sorted(oc):
        if k == 'peca/' + velho: continue
        k2, a = _troca(k, velho, novo); v2, b = _troca(oc[k], velho, novo)
        if a: ef += [['mundo','oculto',k,'poe',None], ['mundo','oculto',k2,'poe',v2]]
        elif b: ef.append(['mundo','oculto',k,'poe',v2])
    ef += [['mundo','oculto','peca/'+velho,'poe',None], ['mundo','oculto','peca/'+novo,'poe',dict(_troca(copy.deepcopy(oc.get('peca/'+velho) or {}), velho, novo)[0], antes=velho)]]
    for q, p in E['gente'].items():
        for k, v in (p.get('marca') or {}).items():
            if k in fora or ('pessoa', q, 'marca.' + k) in feito: continue
            v2, m = _troca(v, velho, novo)
            if m: ef.append(['pessoa', q, 'marca.' + k, 'poe', v2])
    return ef
```
- Quem chama copia antes os campos de `NASCENCA` do velho para o novo, tira o `id`, e põe no MESMO evento: `[['item','nasce',it], ['item',velho,'some']] + muda_iid(...)`. `laco` fica de fora porque `bancada.cresceu` já o grava; nos rumos (que não passam por `cresceu`), `fora=()`.
- Em `bancada.cresceu`: `for k in NASCENCA` com a regra de D §3.9 (matéria igual ou nova; oposta recusa ANTES, em `oficio.forjar` com `reforca=`), e `+ muda_iid(E, velho['id'], novo)` no retorno, **só com o marco**. Os dois chamadores (`_remata_valor` l.1229, `reforca_foco` l.595) já põem o `some`.
- `P.morte.vestia` (a lista do que o morto vestia) não se toca: é retrato.
- `corrompe`: `materia_de=None, liga='virada', liga_de=[oposta]`; `essencias.da_peca` já devolve `(oposta, nível, 'liga')` [testado]. Peça só com núcleo (sem matéria): a oposta da essência do núcleo, e o núcleo fica. O que havia antes: `peca/NOVO.virou = {campos velhos}`, para o `redime`.
- `virada` das peças do mundo: `estado.sorte(E,'forja_alta|rumo|estação')`, 1 por estação, no dia 1 dela.
- **`ultimo`**, `luta.caiu` 95: só se `S.get('var')`, o caído está com `estado=='morto'` ou `'caido'` por golpe mortal, `not e.get('segurou')` nem outro salvamento agiu (a marca de cada um: ver `unica_luta` 931, `marcas_var` 457), o dono da peça (ele, ou alguém colado, do mesmo lado) tem laço ≥ 2 com uma Épica+ em uso, e não gastou `marca`. Faz `e['estado']='caido'; e['morte']=[3,0]; e['sangra']=None; e['fa_ultimo']=iid`. A pergunta sai em `luta.depois` (ou `queda.decide`) e fica em `forja_alta/ultimo = dict(pid,iid,dia)`; `ultimo sim|nao` responde; passou o dia sem resposta: `sim` se o caído é quem pergunta, `nao` se é outro. Gente do mundo: SM §10. **Não** levanta ninguém em duelo (`S.get('duelo')`: lá ninguém morre).
- `cresce IID [RUMO]`: sem rumo, a lista dos abertos com o preço de cada um.

## 1.8 Conserto
`teto_conserto(E,iid,mat)`: sem `materia_de`, `dur[1]`; com ela e sem 1 unidade na carga, `ceil(.75*dur[1])`; `partida`, 0. Em `oficio.consertar`, logo depois de `gasto`: `gasto = max(0, min(gasto, teto - it['dur'][0]))`, com a frase do que falta e quanto; a unidade sai no 1º bloco que passa do limite, também no pago. **Mítica:** hoje `consertar` recusa ("pede mão de quem ainda não existe") e o pago cobra 83.981 de prata [medido]: em `obra.recusa` tipo `conserto`, `pago` com cat 6 recusa sempre; à mão, `pede_mao = 8 if cat == 6 and G.vale(E) else ...` e o fogo de origem na panela (`forja_saga.pode_consertar(E,pid,it)`); a do fogo `velho` nunca perde durabilidade. `O.CONSERTO_MATERIA` e a chave saem de `_materia_conserto`: conferir que aceita cat 6.

## 1.9 Tela e comandos
`main(a)` de `forja_alta`: `saga cresce ultimo manda da combina quebra abre faz ver`; delega com `forja_saga.c_saga(E,a[1:])`, `forja_outros.c_*`. `oficio.py escolhe|falha|jeito` chamam `forja_alta.c_escolhe|c_falha|c_jeito`. Em `tabelas_palavras.PALAVRAS['forja_alta']`: `saga=(TEXTO,(),('paga','quem'),…)`, `cresce=(2,…)`, `ultimo=(1,('sim','nao'),…)`, `manda=(TEXTO,(),('mat','prazo','olho','marca','para','quando','oque'),…)`, `da=(TEXTO,…)`, `combina=(TEXTO,…)`, `quebra=(0,…)`, `abre=(TEXTO,…)`, `faz=(TEXTO,(),('mat','em','quando','oque','feitico'),…)`. **Verbo do desenho que faltava:** `faz COISA [IID] mat=MAT` (como se abre um avesso, um gole, uma runa de umbral): sem ele nada da §6 começa, a não ser mandando fazer.
`mesa(E)`: uma linha, até 250 **bytes** (`len(s.encode())`), na ordem do §7; corta por pedaço inteiro.
`virada(E)`: `ap_mole` em volta de cada pedaço: falhas → `forja_saga.vira` → `forja_outros.vira` → rumos do mundo → ferreiro do mundo que falha (a cada 28 dias; máx. 4/ano na região) → fila. Sem falha, saga, pedido ou borra vivos: sai em menos de 0,01 s (não varrer `itens` todo dia: o rumo, 1 vez por estação; a falha do mundo, a cada 28 dias).

## 1.10 A entrada
`efeitos_entrada(E) -> [(tipo, ef, texto, lugar)]`: registros de SM §1 (`MITICAS_ENTRADA`, `GASTOS_ENTRADA`, atos com `ATOS_TETO`, sempre um a menos que a virada), manias fixas. Tipo `variedade`, textos com `(segredo do Mestre)`. **Id que o mundo não tem: pula** (mundo de `gera.mundo`). Nada em `estado.eu(E)`, nem prata, nem item na mão dele: `etapa_variedade.entra` recusa. Os 9 itens da fila vão na `virada`: `if fila.vez(E,'oficios'): ... + fila.marca_ef(E,'oficios',k)`, senão `fila.espera_ef(E,'oficios')`; o 9º só depois do caso da 3 e nunca antes do Dia 488. `forja_alta/fila` guarda o que já saiu.

## 1.11 Ordem de fazer
1. `tabelas_forja_alta`, 1.3, 1.4, `provas` F1-F2 e **`provas_oficio.py` inteiro** (2 min, em segundo plano). Nada mais antes de isto passar.
2. Apuros (1.5) com F3-F6. 3. Destino, assentar, jeito, falhas (1.6). 4. `muda_iid`, `cresceu`, conserto, rumos (1.7, 1.8). 5. Tela, palavras, entrada, virada, varredura.
Publique cedo as assinaturas de 0.2 (com corpo mínimo): as partes 2 e 3 dependem de `poe, pm, do_ja, ap_mole, acende_ef, panela, muda_iid, oo_remata`.

## 1.12 Provas (`provas_forja_alta.py`, até 60 s; molde do topo: `provas_chefes.py` 1-75; `MOTOR10_MUNDO` no scratchpad ANTES dos imports)
| | prova | sem o código, falha porque |
|---|---|---|
| F1 | duas portas: 4 perfis de `provas_oficio.ferreiro_de` × cat 3-5: `valor(peca com materia_de)` sem trato = `valor` pela porta do bicho, em `chances`, folga .01 | sem `parcela`, a matéria vale 40 |
| F2 | sem o marco: `forjar`→`continua`→remate de 12 obras com `secrets` semeado: JSON do mundo e textos iguais aos gravados do HEAD (gerar o gabarito com `git show HEAD:motor10/oficio.py` numa pasta do scratchpad) | qualquer dado a mais |
| F3 | os três robôs, 200 obras por apuro: nenhuma saída acima de 70% | números do desenho dão 80% e mais |
| F4 | `ja_e_boa`: chance ≤ a do degrau direto +1 ponto; por bloco, menor | sem o −20 |
| F5 | trato 8 + apuros 10 + `Mão de Brasa` de mentira (gancho de prova em ordem 60) = +12; três negativos = −8; a linha do corte aparece | sem `_corte` |
| F6 | `n` nunca pula marco: 50 obras com `continua` de N sorteado e apuro que gasta blocos; o apuro nunca repete; responder duas vezes recusa | sem o contador por `len(apuros)` |
| F7 | a obra não anda com apuro aberto, e a prévia não o inventa | |
| F8 | destino: a tabela §3.6 inteira por `estado.aplica`, `valida` vazio, nunca dois do mesmo núcleo | `some` de hoje |
| F9 | prévia = obra: `pede` e a chance do 1º remate iguais, com matéria, com núcleo, com os dois | `nucleo` fora de `peca` |
| F10 | falhas, 2.000 obras altas falhadas: 45 a 65% deixam coisa; nenhuma acima de 25% (o `fugiu` incluso só nas com núcleo) | |
| F11 | `muda_iid`: reforço, corrompe, redime, tardia: nenhum id velho em `json.dumps(E)` fora de `antes`, `historia`, `turno` e `morte.vestia`; laço vivo | sem ele, `peca/VELHO` órfão |
| F12 | `ultimo`: morreria → caído e firme; com outro salvamento, não pergunta; em duelo, nada; `S['var']` falso, luta byte a byte igual | |
| F13 | tela: `ver, pede, mesa, voce, so_mestre, retomar, peca.mostra` duas vezes → JSON do mundo igual; MESA ≤ 250 bytes; nenhuma palavra de SM §10 (última linha) nem de `tabelas_segredo.OFICIOS` em nenhuma saída | |
| F14 | entrada: `etapa_variedade.entra(E)` em 5 sementes; `valida` vazio; nada na ficha do jogador | |
| F15 | virada: 60 falhas vivas, ≤ 0,01 s; `ap_mole.caiu == 0` em 400 dias | |
| F16 | **a varredura** (molde: `provas_materiais_mundo.varre` l.778): pasta temporária, gravação e releitura do disco de verdade, 260+ comandos sorteados de `oficio.py` e `forja_alta.py` (certos e tortos), dias saltando +1,+1,+1,+30,+1 até passar de 450 (o maior prazo é o da `tardia`), sem exceção que não seja `SystemExit`, sem campo recusado, `valida` vazio, prata do mundo igual, todo verbo citado na tela existe, nenhuma chave interna nem segredo em recusa | |
Testes antigos a rodar depois: `provas_oficio, provas_talento, provas_materiais_mundo, provas_nucleos, provas_marcas_var, provas_acertos` (os longos em segundo plano).

## 1.13 Espera das outras
Da parte 2: `vira, morreu, linhas_*, c_saga, remata, pode_consertar`. Da 3: `vira, morreu, linhas_*, c_*, remata, do_golpe, corpo_gole, entrada_ef`. Enquanto não chegam: `try: import forja_saga except ModuleNotFoundError as e: (só se e.name for ele)`; a prova da parte 1 passa sem as outras duas.

# 2. PARTE 2 · `forja_saga.py`, `tabelas_forja_saga.py`, `provas_forja_saga.py`

## 2.1 Tabelas
Copiar do desenho: `PORTAS` (4.1), `SABERES` (4.2), `PRECOS` (4.3), `PALAVRAS` (4.4), `FOGOS` (4.5), `FORJAS` (4.6), `VIGILIAS` (4.7), `PRESENCA_DE` (4.8), `RUMOR` (4.10). Números: `CD=390, BLOCOS=63, VIGILIA=9, TETO=68, MAO=6, MAO_CHEIA=8, PENA_MAO=-12, PRECO=12, CASA=(10,4,-6), SABER=dict(mestre=14,peca=10,erro=8,nucleo=12), CUSTA=2, MUDA=15, MENOR=40, CADA_RIVAL=91, ENTRE_SAGAS=5*364`. O ano do jogo é `tabelas_mundo.ANO`: use-o, não 364.

## 2.2 A obra da saga é `outro` [muda §9.3; testado ponta a ponta]
```python
reg = dict(quem=pid, lugar=lid, tipo='outro', oo='saga', nome='a Mítica', sem_banca=True, oficio=of, peca=dict(molde da peça, cat 5, materia_de=MAT), cat=5, blocos=0, pede=63,
           materia={bem: n}, nucleo=NID, saga_mais=[[parte, nome, n], ...], vig=[], perdidas=[])
estado.aplica(E, 'forjar', [custos] + [['obra','abre',reg]], ...)
```
`oficio.continua` já a aceita (l.1095, 1107, 1141); `sem_banca=True` a deixa andar fora de oficina; `estado.valida` vazio. A matéria sai da carga ao acender (a quantia é `oficio.materia_da_obra` da peça de cat 5). Só `materiais.nega` recusa `SO_SAGA` (l.199), e ele não é chamado aqui: a saga é o único caminho de `ferro-mãe` e `cerne-verde`.
**As vigílias** [testado: para em 9, 18, 27, 36, 45, 54, 62 e fecha]:
```python
@G.em('obra.ate', 41)
def _ate(n, E, pid, o):
    if o.get('oo') != 'saga': return n
    k = len(o.get('vig') or []); alvo = 9*(k+1) if k < 6 else 62 if k == 6 else 63      # a 7ª pergunta ANTES do último bloco: no 63 os dados caem sozinhos
    return max(0, min(n, alvo - o['blocos']))
@G.em('obra.bloco', 41)
def _bloco(E, pid, o, i): return [['obra', o['id'], 'ult', 'poe', estado.agora(E) + 1]] if o.get('oo') == 'saga' else []
```
`obra.recusa` 41: com `blocos == alvo` e sem resposta, "a vigília pergunta: `forja_alta.py saga vigia a|b`"; lugar ou fogo já gasto; a `lei` do lugar (rocha: vento, chuva ou neve por `ceu.nome`; caldeiras: dois na tenaz); mão < 6; fogo morto. `saga vigia a|b` grava `['obra',oid,'vig','poe', velhos+[[k,letra]]]` num evento só, com o custo.
- Vigília perdida: em `bloco` 41 (que corre para cada pessoa em cena, também na estrada): se há obra acesa, `estado.agora(E) - o['ult'] > 2`, a vigília está começada (`blocos % 9`) e `o.get('guarda')` não é gente viva e presente, junta `k` a `perdidas` (uma vez por vigília). Duas seguidas: `o['forca']='menor'`, `pede`=`blocos`, e o remate sai no próximo `continua` **ou** na `virada` (`oficio.remata(E,oid)`, dentro de proteção de `SystemExit`: o ferreiro pode estar morto).
- **Em casa** (vigílias 1 e 2, oficina nível 4 da 16; sem a 16, não se oferece): a obra abre com `lugar`=casa; antes da 3ª, `['obra',oid,'lugar','poe',LID]` [testado: aceita].
- `larga` na saga acesa: matéria perdida, núcleo volta, fogo gasto, lugar não. Sem dados caídos.

## 2.3 A soma
| parcela | parte | n |
|---|---|---|
| fogo | processo | 10, +4 família da matéria igual à do fogo, −6 oposta |
| lugar | processo | 10, +4 família do **núcleo**, −6 oposta |
| mão 6 ou 7 | processo | −12 |
| saber | tecnica | 14 / 10 / 8 / 12 / 0 |
| preço | materia | 12 (some se não pago: não acende sem ele) |
| vigílias | o quarto dado (`acaso` ou `paciencia`) | 2 por saída que custa, 0 na outra e na perdida |

Matéria conta 100 (`parcela` da parte 1 com `materia_de`, cat 5): o núcleo não soma. Teto +68, somando o que já veio de fora no Processo (`c['fa_extra']`, da parte 1).

## 2.4 A conta e o dado [testado: a conta exata e 3.000 rolagens de verdade batem]
```python
def acumulada(quarto='acaso'):      # {(soma dos 4 dados, dois 1?, três 1?): p}, a mesma tabela que a rolagem segue; guardar em _AC
    tot = {}
    for (uns, prima), g in oficio._acumula(quarto, None, False, ()).items():
        a = [sum(x) for x in zip(*g.values())]; ant = 0.0
        for i, v in enumerate(a): k = (i, uns >= O.UNS_CAI, uns >= O.UNS_PERDE); tot[k] = tot.get(k, 0) + v - ant; ant = v
    return tot
def fim(total, uns):
    if uns >= O.UNS_PERDE: return 'solta'
    f = CD - total
    if f <= 0: return 'muda' if uns >= O.UNS_CAI else 'nasce'
    return 'muda' if f <= MUDA else 'menor' if f <= MENOR else 'solta'
def conta(E, pid, o):
    c = oficio.valor(E, pid, 5, o['oficio'], o['lugar'], o.get('quarto') or 'acaso', None, o['peca'])
    if c.get('corte'):      # o teto da Lendária não é daqui: desfazer, senão os +68 somem
        t = next(x for x in c['partes'] if x['parte'] == 'tecnica'); t['mais'] = [m for m in t['mais'] if m[0] != 'o teto da Lendária']; t['soma'] += c['corte']; c['soma'] += c['corte']; c['corte'] = 0
    sobra = TETO - max(0, c.get('fa_extra') or 0)
    for parte, nome, n in o.get('saga_mais') or []:
        n = min(n, max(0, sobra)) if n > 0 else n; sobra -= max(0, n); oficio.na_parte(c, parte, nome, n); c['soma'] += n
    q = {}
    for (i, cai, perde), p in acumulada(o.get('quarto') or 'acaso').items(): k = fim(c['soma'] + i, 3 if perde else 2 if cai else 0); q[k] = q.get(k, 0) + p
    c['saga'] = q; return c
# no remate: r = teste.rola_partes(E, 'a Mítica', c['partes'], CD, quem=pid, dom=c['oculto']); uns = unica_oficio.le(r)[0]; f = o.get('forca') or fim(r['total'], uns)
```
Chance exata (nasce/muda/menor/solta %): +292 0,3/1/15/84 · +320 5,3/16/64/14 · +324 7,8/22/63/8 · **+343 39,7/41,8/18,4/0,1** · +360 85,3/14/0,6/0. Todas as metas do D §4.7 e §13 cumpridas sem mexer em nada.
**[muda] A saga recusa `capricho` e única dita** (com capricho, +343 vai a 50,6%). `paciencia` pode: 38,7%.
Dois dados em 1 com soma bastante: `muda`; três: `solta` (o par do que a Lei do Valor já faz com a obra de hoje).

## 2.5 O que nasce
Numa `ef` só: `['obra',oid,'fecha'], ['item','nasce',it], ['item',nid,'some'], ['mundo','oculto','mitica/fogo/K','poe',dict(iid=NOVO,dia=hoje)]`, o par em `mitica/lugar/K`, a panela vazia, `saga/PID.estado='fim'`. **O valor é dict com `dia`**: `terras.py:92` e `899` já leem `mitica/lugar/caldeiras` assim.
- `nasce`/`muda`: `itens.item(tipo, 6 ou 5, nome, ...)` com `materia_de`, `nucleo_de`, `nucleo_essencia` (copiar do núcleo se houver), `nucleo_cat=6` (na `muda`, 5), `nucleo_humor`, `assenta='no-fogo'`, `mitica=dict(...)`. `muda` é cat 5 com `mitica.muda=True`: `marcas_var.presencas_da` só fala em cat ≥ 6. Quando acorda (sem dado), a categoria muda: peça nova pelo `muda_iid`, com `mitica.muda` fora.
- Ordem dentro do remate: montar `it`; `G.avisa('obra.nasce', E, pid, o, it)` (a 1 e a 3 escrevem os campos delas); **depois** `it['nucleo_cat']=6` por cima; efeitos: `it['efeitos_livres']=5` e deixar `oficio` sortear como faz com qualquer peça (`da` ocupa a sexta vaga). O `fim` devolvido: `acertou` se nasce, `abaixo` se muda, menor ou solta (nas três há peça); `sai`=categoria.
- `menor`: cat 5, sem `mitica`. `solta`: cat 4, sem núcleo; o núcleo some e entra 1 da espécie, uma categoria acima, em `bichos` do ermo mais perto; `saga/PID.pago=True`, e o preço da próxima não se cobra.
- Presença: `PRESENCA_DE[ess]`; matéria e núcleo iguais → `inteira`; fogo oposto à matéria **ou** lugar oposto ao núcleo → `partida` (as duas); senão ele escolhe (`uma`). `modo` da `partida` vence o da `inteira`.
- `da` e `nega`: `ficha.peca` 41 põe `w['fa_fogo']=K`. `raio`: em `luta.abre`, `f['ini_mod'] += 100`, e tira em `luta.fecha_rodada` da rodada 1. `velho`: `luta.py:1953` só poupa quem tem `nao_quebra` na peça da luta; confira em `estado.lutador` (2580) que ela é cópia e acrescente ali, nunca no Livro. `dragao`: `w['efeitos']['medo']` do mesmo jeito (l.801 já o lê). `frio` ao meio-dia e `raio` debaixo de teto: a peça cai de categoria só na ficha, em `luta.cenario`. Nada disto conta como efeito sorteado.
- Venda: `venda.recusa` 41 para cat 6, `ferro-mãe` e `cerne-verde`.
- SM §1 manda uma Mítica que já existe no save ganhar `peca/IID.mitica` na entrada: tudo o que lê `mitica` passa por `marcas_var.mitica(E,it)`, nunca por `it['mitica']`; campo `None` aparece "?".

## 2.6 As portas
`saga/PID` se grava inteiro só pela saga; `do_ja` quando duas portas abrem no mesmo evento. `saga porta K VALOR` confere **na hora** e outra vez ao acender (o que se perdeu no meio fecha a porta com uma linha).
| porta | confere |
|---|---|
| materia | carga ≥ a quantia, `MATERIAL[n]['cat'] >= 5`; ou parte `de: chefe` de cat 5 |
| nucleo | item `nucleo` dele, cat ≥ 4, ou de chefe com cat ≥ 3 (`nucleos.especie_de`, `_reg(E,iid).get('k')`); fora de obra aberta. Para a prova, `nucleos_mundo.dado_ef(E,pid,k,cat,'promessa')` faz um |
| fogo | `FA.panela(E,pid)` com `fogo==K` e `ate >= dia`; ou, no lugar, `fera`: `chefes.fogo(E,pid)` verdadeiro |
| lugar | `forja_saga.onde(E,K)`: `caldeiras`: `terras.regra(E, lid)=='caldeiras'` (sem a 13: "não se conhece lugar assim"); `rocha`→`penhascos_das_aguas`; `sinos`→`charneca_dos_sinos`; `cratera` pelo `terras.lugar(E,'cratera')`, e a `lei` dele `[tipo,pid]`; `trancada`: SM §4 |
| saber | `mestre` PID (SM §6), 28 blocos contados em `portas.saber.v`; `peca` IID (3 blocos); `erro`; `nucleo` (14 noites: contar em `bloco` com `dorme`) |
| preco | as três de maior peso, na ordem da tabela em empate; pesos sempre recalculados na hora de mostrar, e **congelados** em `portas.preco.v` ao acender |
| palavra | uma das cinco; `calada` não serve nos `sinos` |

Pesos: `anos` pelo povo (`tabelas_mundo`, a vida do povo, e `marca.anos_a_mais`); `mao` = min(10, maior de maestria e ofício + 2); `nome` = fama ÷ 10; `casa` = 2×nível (só com a 16); `saber` = mão + 1; `quem` = maior laço ÷ 10, só gente viva; `obra` = 2×cat da melhor peça `feito_por` ele, dele, cat ≥ 4. Peso 0 não entra. Prova S5: 500 fichas.
**Os fogos** (parte 1 guarda a panela; esta parte diz como se pega): `saga fogo K [ATO]`. A brasa da 12: `marca.reinos.brasa611` com pregos pagos vale por `velho` (a panela é a dela: não duplicar; `acende_ef` só copia quando ele escolhe levar à saga). `raio` e `frio` usam `teste.rola` (Agilidade 32; Vontade 28/30/32). A chance se diz antes. Um fogo que morre na estrada fecha a porta e diz.
`mitica/fogo/K` e `mitica/lugar/K` gastos: `gasto(E, tipo, K)`. **O quadro só o conta quando a porta é aberta.**

## 2.7 Rumor, rival, desfazer
- Testemunha = gente viva no lugar que não é da companhia dele, na hora em que a porta abre. Matéria em caixa de `chumbo-mudo`: não conta. `saga/PID.rumor` 0..7; `degraus=[1,2,...]` já acontecidos (um evento cada, nunca duas vezes, nem se o rumor cai e sobe); `rumor_d` para o −1 a cada 60 dias.
- Degrau 4: `caixa.nova(E, de, pede, 14, {'a','b','c'}, efeitos, 'c')`; `None` (sem lugar na caixa) = fica para o dia seguinte. A fila de novidades não se usa aqui: a saga é ele quem abre.
- Rival: `SAGA/mundo = dict(quem, d, portas, fim)`; escolha por SM §1 `RIVAL`; `estado.sorte(E,'SAGA|rival|porta')` só nos dias múltiplos de 91 desde a abertura; os freios do D §4.10. Nasce peça de verdade no Livro (prata nenhuma), com `mitica.quem=PID` dele; nunca dois fogos nem dois lugares. `saga rival junta`: o saber `mestre`.
- `saga desfaz IID`: no lugar `mitica.lugar`, com o fogo `mitica.fogo` na panela, 9 blocos (`ato.passa`), dono de acordo ou morto: `['item',iid,'some']`, `peca/IID` e as duas chaves `None`, o núcleo volta como item novo com o humor dele, `quem` esquecido lembra, `lugar.historia`. Prova S7.
- Morte do dono: `morreu(E,pid)` → o herdeiro de bancada recebe `saga/HERDEIRO` sem `saber`, `preco`, `palavra`; a obra acesa fecha `menor` se há quem a remate, senão larga.
- `desperta_ef` pelas chaves de SM §1. **Não some +15 à mão:** `nucleos._obra_fechou` já pula quem tem `mitica`; o de nascer é o `nasce/IID` da 3.

## 2.8 Ordem de fazer
1. tabelas, 2.4, prova S1. 2. a obra (2.2), S2-S3. 3. portas, fogos, lugares. 4. o que nasce, `da`/`nega`, presença. 5. rumor, rival, desfazer, morte. 6. varredura.

## 2.9 Provas (`provas_forja_saga.py`, até 60 s)
| | prova | sem o código, falha porque |
|---|---|---|
| S1 | 20.000 rolagens por linha de 2.4 contra a conta exata: 1 ponto; metas do D §13 | o corte da Lendária comeria os +68 |
| S2 | obra ponta a ponta com `continua(None)`: para em 9…62, recusa sem resposta, responde duas vezes recusa, nasce, `valida` vazio | sem `obra.ate` cai no 63 sem a 7ª |
| S3 | Lendária comum, 20.000 com `forjar`: nunca 6; `len(O.VALOR_CD)==6`, `O.FORJA_ATE==5` | |
| S4 | as 24×24 essências: presença e modo sempre; `partida` vence `inteira` | |
| S5 | 500 fichas: 3 preços com peso > 0 (ou os que houver); a pessoa mostrada vive | |
| S6 | 7 preços × efeito: o que se perde está perdido no evento, e se diz com número | |
| S7 | nascer, vender (recusa), tentar o mesmo fogo e o mesmo lugar (recusa), desfazer, tentar de novo (pode); nenhuma chave órfã | |
| S8 | 200 mundos × 60 anos só com `vira` (chamar o dia a dia da função, não o motor): no máximo 5 novas, média 0 a 2, sem fogo ou lugar repetido, nunca a menos de 5 anos | |
| S9 | vigília perdida: 1 dá 0; 2 seguidas dão `menor`; dono morto no meio não derruba o dia (`ap_mole.caiu==0`) | |
| S10 | quadro, `mesa` e recusas não dizem: a 6ª porta de outro, quem é o `mestre`, como se abre a `trancada`, fogo ou lugar gasto antes da porta | |
| S11 | `raio` 1ª rodada, `velho` sem perder durabilidade, `dragao` com medo uma vez por inimigo; `S['var']` falso, nada | |
| S12 | varredura (F16) só com verbos da saga, certos e tortos, com o tempo passando de 5 anos em saltos | |

A força da Mítica (1.000 duelos, D §13) depende da 5 e da 6: medir com o que há e **relatar**, sem ajustar número.

## 2.10 Espera das outras
Da parte 1: `panela, acende_ef, muda_iid, parcela, c['fa_extra'], tem`, a escada `oo_remata`, o `import` no topo, e as palavras. À parte 3: nada.

# 3. PARTE 3 · `forja_outros.py`, `tabelas_forja_outros.py`, `provas_forja_outros.py`

## 3.1 Tabelas
Copiar do desenho: `OUTROS, CABO, ARCA, FUMO, UMBRAL, QUANDO, O_QUE, FARNEL, MANIA` e a tabela do §6.5 (`DADA`). O texto `regra` é o que a tela diz; a conta mora em função, não na frase. Acrescente a `OUTROS[k]`: `blocos` (número, fração de B ou None), `leva` (dict de bens), `pede` (`oficina|botica|runas|fogo|nada`), para que `abre` seja uma função só.

## 3.2 Um caminho só para as 22
```python
faz(E, pid, k, iid=None, mat=None, so_conta=False, **op) -> str      # forja_alta.py faz COISA [IID] mat=MAT [quando=N oque=N] [conta]
#  1 confere (essência que pega, mão mínima, uma mao2 por peça, peça quebrada, limites de marca.oo)   2 diz chance e custo   3 obra.recusa   4 abre
reg = dict(quem=pid, lugar=lid, tipo='outro', oo=k, nome=OUTROS[k]['nome'], oficio=OF, cat=cat, blocos=0, pede=B, materia={bem:n}, nucleo=None, item=iid, op=dict(...), sem_banca=...)
remata(E, o, fecha) -> dict(fim, item, rolagem, texto)      # fim: 'acertou' | 'abaixo' (saiu no nível 1) | 'perdeu'
```
- O teste é `oficio.conta(E,pid,cat,OF,lid)` e `teste.rola(...)` **com a mesma soma**; `oficio.chances(soma, contra)` para a tela. `soma` do trato: um quarto (até +3), a regra do Teste de Passar (parte 1, 1.3).
- `OF` da madeira: o maior entre `forja` e `coleta` (`oficio.mao`); `coleta` não é ofício de bancada: passe `oficio='forja'` à `conta` e some a diferença das mãos com nome ("a mão do mato").
- Falhou por 1 a 4: nível 1; o que já era nível 1 devolve metade da matéria (para cima). Por 5+: matéria some, `['item',iid,'dur','soma',-min(5, dur-1)]`. Por 5 a 9 numa runa: `letra_errada` pergunta (fica em `forja_alta/letra.PID`, 1 dia; sem resposta, raspa).
- Nada aqui para em apuro nem falha (`oo`). A cozinha não rola e não abre obra: `ato.passa` 1 bloco.
- **Peça a trabalhar que está em uso ou some no meio:** a obra confere `item` a cada `continua` (`obra.recusa` 42: dono mudou, vendida, quebrada, `com` de outro).

## 3.3 As vozes e o corpo inteiro (medida (c))
Já conferido com `essencias.no_corpo`, sem mudar nada nele: arma fogo 1 + gole gelo 1 → os dois calam; gole gelo 2 → a arma cala e o gole fica em 1; gole fogo 2 → arma 1, corpo 2; som → nada muda. O gole ocupa voz e a quarta dorme.
- **Gole:** `marca.oo.bebeu = dict(ess, n, dia, bloco)`; vale até o fim da luta em que foi bebido, ou da próxima se bebido fora (no mesmo dia). `corpo_gole(E,pid)`. Hoje quem monta a ficha é `feras.py:85` (só se não há `vestes`), e **não passa `corpo`**. Sem tocar na 3: `ficha.gente` 42 só grava `F['fa_gole']=corpo_gole(E,pid)`; em `luta.abre`, `ordem=28` (`feras.py:492` está na padrão, depois), para quem tem `fa_gole` e sem `vestes`, repita as três linhas de `feras._fala` (l.80-84) e chame `essencias.poe_na_ficha(f, pecas, ws, corpo=dict(gole=f['fa_gole']))`: `feras` sai na 1ª linha porque `'ess' in f`. (Não adianta fazê-lo em `ficha.gente`: os dicts das armas ainda não nasceram.) Bebido na luta (`beber gole de X`): a mesma chamada sobre `f`, no momento da AÇÃO, nunca ao olhar. Com a 6: ela é quem lê `corpo_gole`.
- **O golpe:** uma essência só. `do_golpe(S,f,w)`: flecha de nome (`f['fa_flecha']`, posta pela ação e tirada depois de UM golpe) antes de bainha (`f['fa_bainha']`), senão None. `estados_var._toques` l.513: `v = forja_alta.fala_do_golpe(S, a, w)`; com `v`, a lista de essências do golpe é `[v[0]]` **no lugar** de `w['ess']`; o resto da função fica. Nada escreve em `w`: `w` é o mesmo dict nos golpes seguintes. Arco de gelo com flecha de fogo: só fogo toca.
- **O teto 1,6** se mede quando a 5 e a 6 existirem. Hoje a prova mede com dublês nível 2 (`+x%` do contrato) e guarda a chave `MAX_FLECHAS=3`: acima de 1,6, vira 2.

## 3.4 Na luta
Verbos por `luta.ordem` 42, no molde de `materiais_mundo._ordem_liga` (l.2426): `S['ordens'][f['nome']]=dict(acao='var', ac=[...], diz='...')`, e a frase de volta; a execução em `luta.acao` 42 por `ac[0]`; o robô em `luta.decide` 42; a tela em `luta.opcoes` 42.
`beber gole de E` · `atirar flecha de M em X` · `bater o tambor` · `abrir odre [em X]` · `dar N toques`. **[muda §8]** Não é preciso mexer em `_ACOES`: `luta.ordem` é perguntado antes, também nos verbos do motor. Devolver None em tudo o que não é seu (`atirar` com frasco, `beber` com poção).
- O que a luta gasta vai em `f['fa_gasto']=[...]` e sai em `luta.volta` 42 (`marca.oo` inteira, com `do_ja`): nunca `estado.aplica` no meio da luta.
- Tambor: `luta._moral(S, e, 'medo', cd=26+4*cat)` por bicho; `em S['fa_tambor']` 1 vez por luta. Odre de neblina: `estados_var.nevoa(S, x, 2, 3)`. Calor: `estados_var.tira(S,e,'gelado')`. Chuva: `estados_var.poe(S,e,'encharcado',...)`.
- `espera`: cada `QUANDO` tem um ponto: ferida `luta.golpeou` · cair e derrubar `luta.caiu` · feitiço `luta.lancou` · mudar de mão: no dia · nome dito: `fala.depois` · sem ninguém a 6 casas `luta.turno` · chover `luta.rodada`. Solta uma vez e grava `est.gasta` em `luta.volta`.
- Bainha: `S['fa_bainha']` se decide em `luta.cenario` (E ainda existe): quem não armou tocaia, não vigiava, não lutou no mesmo bloco, e dormiu com ela.
- Gente armada (≥ nível 30): `sorte_fixa` em `ficha.gente`, só `S['var']`; nada de item novo: as flechas são `F['fa_flechas']`.

## 3.5 Mandar fazer
`pedido/N = dict(de, a, k, iid, mat, cat, dia, prazo, olho, marca, para, resta, mania_viu)`; `peca/IID.com=PID`; a peça continua do dono, com `uso=None`.
- **Preço** = B × `M.SALARIO[O.jornal_grau(oficio.mao(p, OF))]` + matéria comum; `já` ×1,5; `sua` ×1,25. Metade agora (`moedas` dele → dela, mesmo evento). A chance dita é a do teste da virada, com −4/+4/+2/+4/+6/−4 já dentro.
- **Dia** = hoje + `ceil(B/2)` + `sorte_fixa(E,'forja_alta|fila|N').randint(0,6)`. O dado: `estado.sorte(E,f'forja_alta|pedido|{N}')`, uma vez, na virada do dia.
- `com` barra em toda parte: `venda.recusa` (parte 1), `encomendas.serve` (linha), vestir (`forja_alta.pode_vestir(E,pid,iid)`: `ato.vestir` l.326 já pergunta a todo módulo que tenha esse nome; as que estão em uso saem com `uso=None` ao entregar), roubo e despojo (a peça não está com ele: tirar da lista em `despojo`), e morte: dono morto → o herdeiro fica dono, o pedido segue; artesão morto → a peça fica com a casa dele, `pedido.fim='morreu'`, buscar é 1 bloco.
- Um ladrão no lugar do artesão leva a peça de verdade: `com` some, `dono` muda.
- `sem_volta`: `sorte_fixa(E,f'forja_alta|volta|{N}')` 1/20, Rara+ 1/10, nunca com `olho=fica`. 28 dias.
- Manias: `MANIA_FIXA` de SM §1 vence; senão `sorte_fixa`. `mao/PID` abre a página.
- Pedido do mundo: 1 por semana, por `estado.sorte`, sem prata nova.

## 3.6 As que mexem na leitura da peça
- **Avesso:** `peca/IID.mao2=dict(k='avesso', ess, op=True|False, ...)`. Uma linha em `materiais._como_esta`, depois de `forro`: `if (a := r.get('mao2')) and a.get('k') == 'avesso' and a.get('op') and not a.get('molhado'): out['d'] = 0; out['cat'] = {6:4,5:4,4:2,3:2}.get(it['cat'], 0)` (é o mesmo degrau de `murcha`: um nível de voz a menos; na de nível 1, 0). IGUAL: `luta.quebra`/durabilidade 0 não a cala, e o defeito vale 2, em `ficha.peca`.
- **Vara:** `peca/`… não há peça ainda: `forja_alta/vara.ID=dict(pid,lid,mat,cat,lua,d)`; `vara=ID` entra em `peca['vara']` ao forjar o arco, e a bandeja (madeira) sai do registro, não da carga (`obra.materia` 42 desconta).
- **Cabo:** em `ficha.gente`/`luta.*` por essência. O −1 no acerto das 3 primeiras lutas em `luta.fixo` 42, com `est.lutas`.
- **Umbral:** guarda-se no lugar: `mundo.oculto['umbral/LID']=[dict(porta,ess,mat,por,dia,pano)]`; quem passa: `ermo.entra`, `sala.entra`, `viagem.chega`. Não se prende gente do save na entrada.
- **Arca:** `arca/ID=dict(lid,ess,dono,dono2,cabe=[...])`; o que está dentro sai da carga ou fica `onde=LID, solto`: usar só campo que `estado` aceita.

## 3.7 Cozinha e trégua
`cozinha._gasta`: aceitar matéria de nome **só** se `leva` a pede pela chave exata; a ordem "da mais baixa que houver" nunca a toca. `qual` conhece `caca tregua vazia farnel`. O farnel vale por `marca.oo.farnel_hoje=[ess,dia]`; `vestes.passa` (6) o lê: calado até lá.
Trégua: `tregua/N=dict(lid, quem=[...], ate=alvorada)`; **[muda §8]** não use `ato.tranca`: ele só recebe `E`, não sabe que ato é, e trancaria o jogo inteiro. A barragem é uma linha em `ato.luta_nova` (`ato.py:393`), depois de ler o cenário e antes de gravar: `if G.vale(E) and (nao := forja_outros.tregua_nega(E, C)): sys.exit(nao)`, e a mesma em `duelo.abre` (l.481). `S['tregua']` já é da 1 (`aço-de-trégua`): outro nome. `quebra` abre com surpresa, `veneno` e notícia.

## 3.8 O mundo com as mesmas mãos
Borra: `borra/N=dict(lid, ess, dia)`; o povoado de baixo = vizinho por estrada de `lid` com `rio` (se o campo não existe naquele mundo: nada); aos 14 dias, 7 dias de efeito, com notícia. Terceiro jarro: `['pessoa',q,'pv','soma',-ceil(.15*pvmax)]`, nunca abaixo de 1.
`oficio/PID` (6.5): `tomada=dia` desfaz em 7. Tambor no ermo e odre na estrada: `viagem.bloco` e `ermo.entra` 42.
A fila da entrada: os itens 1, 3, 5, 6, 8 são desta parte: `entrada_ef(E)` e `novidade(E,k) -> efeitos|None`; quem chama é a `virada` da 1.

## 3.9 Ordem de fazer
1. tabelas, `faz`, `remata`, `mao2`, `marca.oo` (O4-O6). 2. gole, flecha, bainha, `_toques` (O1-O3, **antes** do resto da luta). 3. mandar fazer (O7-O8). 4. avesso, cabo, vara, arca, umbral, irmãs, espera. 5. cozinha, trégua, borra, ferramenta dada. 6. gente armada, mundo, varredura.

## 3.10 Provas (`provas_forja_outros.py`, até 60 s)
| | prova | sem o código, falha porque |
|---|---|---|
| O1 | gole nas quatro combinações de 3.3 e com quatro vozes: a ficha sai igual à de `no_corpo` | `feras` não passa `corpo` |
| O2 | arco de essência A, flecha da oposta, bainha de outra, na mesma pessoa: por golpe, UMA essência nos toques; o golpe seguinte volta a ser do arco; `w` igual antes e depois | `_toques` lê `w['ess']` |
| O3 | corpo com gole, 3 flechas e segunda mão, dublês de nível 2: ≤ 1,6 vez a melhor peça; senão `MAX_FLECHAS=2` | |
| O4 | cada uma das 22 abre, falha por 1-4, por 5+, e acerta: `estado.aplica` de verdade, `valida` vazio, limites 12/4/2/1 | |
| O5 | a chance dita = a frequência em 5.000 testes, folga 2 | |
| O6 | nada rende: preço das saídas ≤ matéria × 1,5; prata do mundo igual; nenhum ciclo de comprar, fazer, vender lucra | |
| O7 | a peça `com` outro: a loja recusa, a encomenda recusa, o ladrão leva, o dono morre, o artesão morre, `consertar` recusa: sempre há dono e paradeiro | |
| O8 | 300 pedidos: cada mania 6 a 14%; `sem_volta` 5% (±2); toda peça tem paradeiro 28 dias depois | |
| O9 | avesso: em luta neutra não sobe; na cena do defeito, +3 a +8 pontos | |
| O10 | tambor: 25 a 45% dos lobos saem, gente 0; odre: nenhum lado passa de +5; `espera` solta em 40 a 70% | |
| O11 | trégua: só abre por `quebra`; o resto do jogo segue | |
| O12 | luta com `S['var']` falso, e luta com marco sem nada desta parte: byte a byte igual (`luta.D` semeado) | dado a mais |
| O13 | olhar `luta.opcoes` e o quadro 10 vezes não muda `S` | |
| O14 | varredura: 260 comandos (`faz, manda, da, combina, quebra, abre`, e luta com os cinco verbos), certos e tortos, dias até passar de 91 (arca) e de 84 (vara), as exigências de F16 | |
A vantagem em pontos de bainha, flecha, gole e espera (D §13) só se mede com `ARMA_ESS` e `VESTE`: escrever a prova com `if` da área presente, e dizer "não medido" em vez de passar calada.
Testes antigos: `provas_estados_var, provas_materiais, provas_bancada, provas_magia, provas_acertos`.

## 3.11 Espera das outras
Da parte 1: `poe, pm, do_ja, ap_mole`, a escada `oo_remata`, `fala_do_golpe`, a `virada`, as palavras, a lista `na_peca` com `vara`. À parte 1: tudo de 0.2. À 2: nada.
Sem a 5: bainha e flecha só tocam (reação da 2), sem verbo. Sem a 6: gole pela ficha de `feras`; farnel e máscara, calados. Sem a 7: `elementos.ess` calado (runa com feitiço usa o elemento da magia). Os seis bens de `FORJA_EL` (D §10): `faz` aceita `k` da tabela da 7 quando ela existir.

# 4. O QUE FICA PARA O INTEGRADOR DECIDIR (até lá, vale o que está escrito acima)
- **D1.** Afinidade e Sabedoria no Processo também pela porta da matéria (1.3), contra o desenho.
- **D2.** `ja_e_boa` com a parcela da matéria do degrau de baixo (1.5), contra o desenho.
- **D3.** Os números novos dos apuros e a pressa em −2; e o teto +12 do contrato deixa trato e apuro subirem a Épica até 33 pontos, mais que os "20" da meta: ou a meta passa a valer até +8, ou o teto comum desce.
- **D4.** Uma linha em arquivo de outra área: `materiais_mundo.py:913`, `materiais.py` 248 e 629 (área 1), `estados_var.py:513` (área 2), `ato.py:393`, `duelo.py:481`. Os programadores põem; a prova de cada dona tem de seguir passando.
- **D5.** As parcelas que as únicas põem no Processo ficam fora do teto comum.
- **D6.** A Mítica com conta própria (2.2), sem o item 3 do D §9; e sem `capricho` nem única dita.
- **D7.** A força (gole, flecha, bainha, `espera`, a Mítica em duelo) só se mede com as áreas 5 e 6: quem as juntar roda outra vez O3, O9, O10 e os duelos da saga.
