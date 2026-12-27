# PLANO DA ÁREA 16 · OFICINA, MARCA, LEGADO E ECONOMIA

Cópia: `/tmp/claude-0/s/862519917718/scratchpad/wt/a16/motor10` (tudo abaixo é relativo a ela; nunca `/home/user/ferir/motor10`).
O QUE fazer está em `projeto/etapa_variedade/areas/16_oficina.md` ("D" + seção). Aqui está o COMO. Onde os dois brigam, vale este (as diferenças levam **[muda]**, com o motivo).
Segredos: só em `projeto/etapa_variedade/areas/16_SO_O_MESTRE.md` ("SM" + seção). As linhas de número foram conferidas no código; se a linha andou, procure o nome da função.

# 0. O QUE VALE PARA AS TRÊS PARTES

## 0.1 Quem é dono de quê
| módulo | tem `main`? | está em MODULOS? | quem o importa |
|---|---|---|---|
| `oficina_viva.py` (parte 1) | sim; faz `import oficina_viva; oficina_viva.comando(sys.argv[1:])` | já está (`tabelas_mundo.py:175`, `ganchos.MODULOS`) | o motor |
| `marca_viva.py` (parte 2) | **não** | **não** | `oficina_viva`, no topo do arquivo |
| `legado.py` (parte 3) | **não** | **não** | `oficina_viva`, no topo do arquivo |

`marca_viva` e `legado` **não** importam `oficina_viva` no topo (círculo): dentro da função, `import oficina_viva as O`. Um importa o outro também só dentro de função. Os `@G.em` deles só registram porque a parte 1 os importa no topo.

Funções que o motor acha pelo NOME no módulo principal: `virada, bloco, mesa, voce, so_mestre, retomar, recusa_fecha, casa, vestiu, pode_vestir, registra`. Não batize ajudante com esses nomes, nem faça `from x import mesa`. O comando `casa ...` chama `c_casa(E, a)`. Nas partes 2 e 3 use `linhas_mesa`, `linhas_voce`, `linhas_mestre`.

**Um só dono para cada coisa compartilhada, sempre a parte 1:** a `virada`, a abertura de porta (caixa), o `resolve`, os comandos, a tela. As partes 2 e 3 devolvem **efeitos** ou **linhas**; só aplicam evento onde este plano diz.

## 0.2 O que cada parte expõe (assinaturas fechadas; mudar uma é avisar as outras duas)
```python
# --- oficina_viva (parte 1) ---
oc(E) -> dict                                   # E['mundo'].get('oculto') or {}
poe(k, v) -> ['mundo','oculto',k,'poe',v]       # k pode ser 'peca/IID.fatos'
marca(E, pid, k, v) -> ['pessoa',pid,'marca.'+k,'poe',v]
ox(E, pid=None) -> dict | None                  # marca.oficina_x, ou None (= nível 1 sem canto)
nivel(E, pid=None) -> int                       # 0 sem oficina própria (ou emprestada); 1 sem oficina_x
tem_lado(E, lado, pid=None) -> bool             # canto instalado E não calado hoje
porta_livre(E) -> bool
abre(E, k, area, de, pede, prazo, opcoes, padrao, reg, motivo='', mais=()) -> xid | None   # area: 'volta'|'dilema'|'visita'|'passa'
vem_ef(E, dia, k, dados) -> [efeito]            # agenda o que chega depois (oficina/dilema.vem)
sinal_de(E, iid); nas_arcas(E); carroca(E,pid,lid); manso(S,e,w); sem_cuidado(E,iid); pedra(E,pid,lid); aprendiz(E,pid); poe_no_banco(E,pid,motivo)   # o motor e as outras áreas chamam estes NOMES aqui; o corpo pode morar na 2 ou na 3
# --- marca_viva (parte 2) ---
candidata(E) -> dict | None                     # {'area':'volta'|'dilema','k':..,'peso':..,'dados':..}: a melhor pronta HOJE; não aplica, não rola
abre_porta(E, cand) -> xid | None               # monta o texto e chama O.abre
resolve(E, area, reg, letra) -> [linhas]        # volta e dilema; aplica o seu evento
fato_ef(E, iid, k, onde, quem, contra=None, ja=()) -> [ef]
dizer_ef(E, lid, chave, n, ja=()) -> [ef];  dizer(E, lid) -> chave | None      # o que manda (força >= 2)
costura(E,iid) -> dia|None;  sabe(E,iid,pid) -> bool;  sinal(E,iid) -> 'sinal'|'segundo'|'nenhum'|None
mes(E) -> [ef]                                  # 28 dias: dizeres que caem, falsário, quebrador, costura achada
dia(E) -> [ef]                                  # barato: só o que tem data para hoje
vem(E, k, dados) -> ([ef], [linhas])            # o que chega de volta e dilema
c_sinal(E,a) c_olha(E,a) c_imitador(E,a) c_entrega(E,a) c_confessa(E,a) c_marca(E,a) -> str
entrada(E) -> [ef]; linhas_mesa(E); linhas_voce(E); linhas_mestre(E)
# --- legado (parte 3) ---
viu_ef(E, ATO, ja=()) -> [ef]                   # soma em oficina/viu/EU e no `viu` de cada aprendiz em casa
candidata(E) -> dict | None                     # só 'passa' (o dia, D15.4)
abre_porta(E, cand); resolve(E, reg, letra) -> [linhas]
semana(E) -> [ef]; mes(E) -> [ef]; ano(E) -> [ef]; dia(E) -> [ef]; vem(E,k,dados)
linha(E, pid) -> dict | None;  poe_ef(E, pid, motivo) -> [ef];  tem_licao(E, k) -> bool
ditado(E, pid) -> (chave, texto) | None;  sono(E, lid) -> float
c_licao c_solta c_porta c_escola c_publica c_cuida c_escreve c_conta c_testa (E,a) -> str
entrada(E); linhas_mesa(E); linhas_voce(E); linhas_mestre(E)
```
Enquanto as outras partes não chegam: crie o arquivo vizinho com estas funções vazias (`return []`/`None`) só na sua cópia de trabalho, e **não o entregue**.

## 0.3 Os campos, o dono e o prazo
| campo | escreve | prazo / tamanho |
|---|---|---|
| `peca/IID.sinal .costura .sabem .fatos .nao_mata .era` | 2 | vive com a peça; `fatos` 6, `sabem` 8 |
| `peca/IID.cuidado` | 3 | renova a cada 182 dias |
| `peca/IID.usou` `.rol` | não é nosso (`.usou`: a 5 e a 8 leem; a 2 põe; `reinos_leis.py:1459` regrava `peca/IID` inteiro) | por isso: **sempre** o campo, nunca o dict |
| `falsa/IID`, `oficina/praca/LID`, `oficina/imitador`, `oficina/quebrador`, `oficina/quebra_ano`, `oficina/segundo` | 2 | praça some com força 0; imitador e quebrador com `fim` são trocados pelo seguinte |
| `oficina/volta`, `oficina/dilema`, `oficina/visita` | `aberta/aberto`: a 1 (no `abre` e no `resolve`); `fim`: a 1, com a letra que a dona resolveu; `vem`: por `vem_ef` | `fim` 20, `vem` até 12 |
| `oficina/ritmo` | 1 | `agenda` esvazia-se sozinha |
| `oficina/viu/PID`, `oficina/linha/PID`, `oficina/assinou/IID`, `oficina/vento`, `legado` | 3 | vento tem `ate`; `legado[PID].linhas` 8 |
| `marca.oficina_x` | 1 (o `gente` também: a 3 pede por `O.posto_ef(E,pid,posto|None)`) | – |
| `marca.escola`, `.arca`, `.livro`, `.testa` | 3 | `fora` 12 |

Toda leitura para e refaz depois de cada `estado.aplica`: o dict antigo morreu. Dentro de um evento com vários efeitos no MESMO campo, o segundo tem de ler o `ja`:
```python
def do_ja(E, ja, cam, padrao):          # em marca_viva; as três usam. cam = 'peca/i0001.fatos'
    for f in reversed(list(ja)):
        if f[:3] == ['mundo','oculto',cam] and f[3] == 'poe': return copy.deepcopy(f[4])
    k, _, s = cam.partition('.'); v = (E['mundo'].get('oculto') or {}).get(k)
    if s: v = (v or {}).get(s)
    return copy.deepcopy(v) if v is not None else copy.deepcopy(padrao)
```

## 0.4 Leis do motor que derrubaram outras áreas
1. **Dado a mais em fluxo antigo.** Todo acaso do mundo é `estado.sorte(E, 'oficina|COISA|ID')` (muda com dia e bloco) ou `estado.sorte_fixa` (o que uma coisa É). Nunca peça número a um `random` recebido de outro. Na luta, `luta.D` só depois do `if` que confirma que a coisa está em campo. Dado do jogador: `teste.rola/rola_cem(E, o_que, chance, quem=, oculto=)`.
2. **A tela não muda nada.** `mesa, voce, *_mostra, luta.opcoes, obra.mostra, obra.recusa, obra.valor, fala.conta, luta.fixo` são perguntas: chamadas várias vezes, e com `previa=True`. Não gravam, não rolam, não fazem `setdefault` em `S`, `f` ou `E`.
3. **Referência velha.** Depois de `estado.aplica`, `E['gente'][p]` é outro objeto.
4. **`sys.exit`:** nos comandos é a recusa, com frase, ANTES de gastar. Em `virada`, `resolve` da virada e pontos do dia, nunca: envolva `estado.aplica` numa função `_ap_mole(E, ...)` que captura `SystemExit`, guarda a nota só em `so_mestre` e segue. A prova conta as vezes em que ela capturou: tem de dar 0.
5. **Campo recusado.** Pessoa: só `marca.X` inteiro (só o primeiro ponto separa). Chave de `oculto`: sem ponto no nome. Item: campo novo só no nascimento (ponto `obra.nasce`); depois, lista fechada: o que é nosso mora em `peca/IID`. `papel, casa, pais, rival` só em evento `gera` ou `mestre`. Laço só da lista fechada (`aprendiz`, `mestre`, `amigo`, `inimigo`...). Tipo de evento só de `M.EVENTOS`: ato dele `servico` (ou o do verbo que já existe); mundo, `variedade`; `lugar.oficina`, `mestre`.
6. **Prata.** Toda saída tem a entrada no mesmo evento. Se a bolsa não dá, a conta não acontece pela metade. `fama` nunca desce abaixo de 0: some `-min(n, fama)`.
7. **Texto.** Evento cujo texto conta o que o jogador não sabe começa com `(segredo do Mestre)`. O `pede` e o `motivo` da caixa aparecem na MESA, e o rótulo da letra padrão também ("calar vale ..."): sem nome interno da volta, sem culpa, sem o que `z` faz. Todo dano que o DIA traz diz, na nota do dia: o que levou, quanto, e o que fazer.
8. **Gente.** Nunca um nome escrito no código. Quem é citado confere-se vivo, e fora de `estado.fora` se vai fazer algo; criança só no posto e no dilema que a pedem. `alma/arma/IID` guarda **nomes**, não ids.
9. **Área que falta** (1, 4 a 11): `estado.da_etapa('nome')` e `getattr(m, 'f', None)`. Faltou: a linha some e a letra que depende dela não aparece. As 2, 3, 12, 13, 14 e 15 ESTÃO aqui: ligue de verdade.
10. Primeira linha de tudo que recebe `E`: `if not G.vale(E): return` (ou `[]`). Pontos só com `S`: `if not S.get('ov'): return`.
11. Toda linha posta ou mudada DENTRO de função que já existia leva `# (variedade)`.
12. Texto de comando citado em livro ou `.py` é rodado pela AC7 (`provas_acertos.py`) com argumento torto: tem de sair limpo e estar em `tabelas_palavras.PALAVRAS['oficina_viva']` (a parte 1 escreve a entrada inteira, com as palavras das três).
13. O save é relido do disco: `oficina_x.canto` e `.gente` dependem da ORDEM do dict (o último canto cai primeiro). O `estado.grava` mantém a ordem; nunca use `sorted` ao regravá-los. Chave de dict vira texto no JSON: nada de chave número. Tupla vira lista: compare com `list()`.

## 0.5 O que se muda em arquivo que já existe
| onde | quem | mudança |
|---|---|---|
| `oficina_propria.py`, `virada`, logo depois de `if not lid or ... hoje < ate: return` | 1 | `v = estado.da_etapa('oficina_viva') if estado.G.vale(E) else None` · `if v and v.paga_semana(E): return` |
| o mesmo, no fim do ramo `elif hoje - ate >= PERDE` | 1 | depois do `aplica`: `__import__('ganchos').avisa('queda.oficina', E, eu, lid, 'calote')` (o contrato manda; hoje ninguém avisa, e `quedas.py:1149` fica esperando) |
| o mesmo, `mesa` | 1 | com `oficina_x`: nome do nível, a semana de `O.custo_semana(E)['total']`, e no atraso "desce para o nível N−1 no Dia X" no lugar de "perde-se". Sem `oficina_x`, texto igual, letra por letra |
| `nome_lamina.py:243`, `_compra` | 1 | `n = 0` vira `n = _vendas_do_balcao(E)`: `v = estado.da_etapa('oficina_viva') if estado.G.vale(E) else None; return v.vendeu_na_semana(E) if v else 0`. Os sorteios antes e depois não mudam de lugar |
| `quedas.py:778` (`Q.VISITA['oficina']` = 5) | 1 | o visitante paga `oficina_viva.semana(E)`; sem `oficina_x` é 5 (só a casa: as bocas ficam) |
| `reinos_leis._penhor_teto` (~752), ramo `oficina` | 1 | com `O.tem_lado(E,'pedra_viva',pid)`, teto 500 |
| `noticias.py:56`, `nome_lamina.py:583`, `reinos_mesa.py:806` e `933` | – | já leem `estado.sinal`: nada a mudar, só provar (parte 2, prova 2) |
| `tabelas_segredo.py:206` | 1 | `OFICINA = {}` recebe os literais de SM §1 e as chances fixas de SM §6 e §8, **sem** os comentários de lá. Quem lê: `getattr(__import__('tabelas_segredo'),'OFICINA',None) or {}` |
| `tabelas_palavras.py`, fim | 1 | `PALAVRAS['oficina_viva'] = dict(...)` |

Já prontos, só faltam as funções: `estado.py:146-167`, `luta.py:706` e `1059`, `oficio.py:161` e `1688`, `unica_oficio.py:188`, `encomendas.py:343`, `cria.herda` (`G.junta('heranca')`), `mercado.py:166`.

## 0.6 Um ponto, um dono
| ponto | 1 | 2 | 3 |
|---|---|---|---|
| `peca.feito`, `luta.fixo`, `luta.ordem`, `luta.acao`, `luta.opcoes`, `luta.dano`, `conserto`, `peca.mostra`, `peca.preco`, `passiva` | | x | |
| `luta.cenario` | porta da casa (sino, mastim, vigia) | `S['ov']` | |
| `luta.volta` | | fatos | |
| `luta.depois` | | reconheceu a peça | ato `mata` |
| `morte` | **só a 1** pendura, e chama nesta ordem `marca_viva.morreu(E,pid)`, `legado.morreu(E,pid)` | | |
| `heranca` | junta `oficina_x` | punção (promessa) | testamento, livro, arca, gente |
| `obra.valor`, `obra.recusa`, `obra.mostra` | **só a 1** (soma com teto; pergunta a `legado.soma_obra(E,pid,o)`) | | |
| `obra.nasce` | | | `jeito`, `refaz` |
| `obra.fechou` | mão velha | linha do sinal | primeira obra, `refaz` |
| `peca.vendida` | loja que lembra | `vendeu_600`, obra dada | ato `cala` |
| `viagem.chega` | **só a 1**: junta `marca_viva.chegou(E,pid)` + `legado.chegou(E,pid)`, no máximo 2 linhas | | |
| `fala.conta` | | o dizer | o ditado |
| `materia.preco` | | | **só a 3**, `ordem=90` |
| `frente.contra` | | | obras públicas |
| `bloco` | x | | |
| `gente.ver` | | falsário, quebrador, quem traz | aprendiz |

## 0.7 As provas que vêm primeiro (as três partes; a parte 1 monta)
Molde: `provas_tramas.py` (cabeçalho com as metas escritas ANTES; pasta temporária em `MOTOR10_MUNDO` antes de importar `estado`; `secrets` trocado por `Random` de semente; mundo picado em bytes para clonar; `estado.da_etapa_registra(E)` depois de abrir). Mundo: `gera.mundo(1)[0]` → `cria.nasce(E,'humano',2,'fio','Prova')` → `peso.entrada(E)` → `etapa_variedade.entra(E, frentes=('reinos','terras','alma','tramas','oficina_viva'))`.
- **Neutro.** Dois clones, um sem o marco e um com o marco e SEM `oficina_x`, os dois com `oficina_propria` e uma obra aberta: iguais em `oficio.valor` (dict inteiro), paga da semana, dia da perda (28 dias), linhas de `oficina_propria.mesa`, `nome_lamina._compra` (mesmos compradores em 26 semanas), e uma luta de semente fixa sem peça dele. Cai se: alguém pôs dado em fluxo velho; `obra.valor` soma sem nível; o nível desce sem `oficina_x`. A única diferença aceita na perda é o `marca.sem_oficina` que a 15 cria.
- **Ritmo.** 20 sementes × 364 dias, com a fila comum ligada e DUAS áreas de mentira pedindo vez (`fila.espera_ef(E,'x')` todo dia, `marca_ef` quando `vez`), e a caixa com 0 a 4 pedidos alheios. Imprime voltas, dilemas, visitas, e o DIA em que saiu cada item da agenda. Metas: 5 a 12, 5 a 9, 2 a 8; nunca duas portas em 7 dias; nunca com 5 na caixa; todo item da agenda sai em até 60 dias depois da data dele. **Se não bater, conte o que saiu e mude só a tabela `RITMO`; não mexa em `fila.py`.**
- **Prata.** `reinos.prata_total(E)` (ela já soma `estado.nas_arcas`; as partes do comprador e o fiado são promessa, não prata) igual antes e depois de CADA comando e de cada dia: arca, fiado, casa vendida em três partes, obra pública paga pelo lugar, escola, selo. E o ano do balcão de 1,1 a 1,4 vez o da loja da vila (0.8).

## 0.8 Contas já feitas (medidas nesta cópia)
- **Bancada.** O maior ganho na chance da Épica (teto 3): +4 na soma dá 11,9 pontos; +5, 14,8; +6, 17,7; +7, 20,6. **[muda]** A meta "até 15 pontos, contados o martelo e a última obra" só fecha com um teto na área inteira: **em obra de categoria 3 ou mais, tudo o que a 16 soma vale no máximo +5; nas menores, +7.** (Única, teto 4: +5 dá 14,8.)
- **Quem compra.** No mundo novo, `nome_lamina.compradores` acha de 0 a 3 pessoas para uma Comum ou Incomum: sozinho, o balcão não vende. Já gente a até 2 estradas com a prata na bolsa há: Comum (30) barato 126 a 174, justo 105 a 157, caro 95 a 145; Incomum (180) barato 37 a 65, justo 22 a 39, caro 14 a 24; Rara (1.080) barato 1 a 4, justo e caro 0. Daí a regra da parte 1 (1.6). Rara no balcão quase não sai: é da encomenda e do nobre; a tela diz "hoje ninguém daqui tem essa prata".
- **O ano do balcão**, 26 peças, uma rolagem por semana, sobra vendida na loja da vila (0,40 do valor, 0,35 com o ponto a menos): justo 13 vendas × 0,75 + 13 × 0,35 = 14,3 contra 10,4 → 1,37; barato 23,4 × 0,50 + 2,6 × 0,35 = 12,6 → 1,21; caro 5,2 × 1,00 + 20,8 × 0,35 = 12,5 → 1,20. Descontados o selo (5%) ou o caixeiro (10%), segue entre 1,1 e 1,4. Se a prova der fora, o que se ajusta é a chance da semana, não o preço.
- **O sono** no mundo novo é 1,19 a 1,23 em toda parte: dormir (3) e secar (0,1) são exceção, e a prova tem de PÔR a prata para vê-los.

## 0.9 Antes de entregar, cada parte
Rode a sua parte como o jogador a rodaria: mundo gravado em pasta temporária; de 300 a 500 comandos REAIS ao acaso (certos e tortos), cada um carregando e gravando o estado como o `main` faz; o relógio andando entre eles, até passar do prazo mais longo que você grava (parte 1: 200 dias; parte 2: 280; parte 3: 400). No fim: nenhuma exceção, nenhum campo recusado, `estado.valida(E)` vazio, `_ap_mole` sem captura, prata igual. Junte todo `` `verbo` `` que a tela imprimiu e rode cada um: nenhum pode cair em "palavra desconhecida". Junte toda recusa e procure nela os nomes internos (0.4 n. 7).
Depois, em segundo plano e só estes: `provas_ganchos`, `provas_acertos`, `provas_nome`, `provas_oficio`, `provas_mercado`, `provas_quedas`, `provas_reinos_leis`, `provas_lacos_var`, `provas_luta_cli`, e `git diff --stat` sem nada em `mundo/`. Regras escritas em `projeto/etapa_variedade/regras/16_oficina_viva.md`, `16_marca.md`, `16_legado.md`, e o que é do Mestre em `..._SO_O_MESTRE.md`. As cinco perguntas do contrato, respondidas no topo de cada `tabelas_*.py`.
Orçamento da área: 0,015 s por dia, 1 KB por dia (2 no pior), 2 eventos por semana, 240 bytes de MESA (a parte 1 corta: 1 linha dela, 1 da marca ou do legado, a mais urgente), provas das três juntas até 60 s.

# 1. PARTE 1 · `oficina_viva.py`, `tabelas_oficina_viva.py`, `provas_oficina_viva.py`

## 1.1 Tabelas
Copie de D10 a D14: `NIVEL`, `CANTO`, `POSTO` (D12), `VISITAS` (D13, com peso, condição e rótulo das letras), `LOJA = {'barato':(.50,.45),'justo':(.75,.25),'caro':(1.0,.10)}`, e
`RITMO = dict(porta=7, caixa=5, volta=21, dilema=35, visita=28, mesma_volta=182, prazo=dict(volta=14, dilema=7, visita=5, passa=7), padrao=dict(volta='z', dilema='z', visita='c', passa='b'), cede=14)`, `QUEDA=14`, `SOMA=dict(alta=5, baixa=7, desde=3)`, `LADO_DE={lado:canto}` calculado. `AGENDA` = D23 (dias +5 a +60, com a chave de cada passo).

## 1.2 O ritmo (o centro: escreva e prove antes do resto)
```python
def _r(E): return copy.deepcopy(oc(E).get('oficina/ritmo') or {})
def _aberta(E, a): return (oc(E).get('oficina/' + {'passa':'visita'}.get(a, a)) or {}).get('aberto' if a == 'dilema' else 'aberta')
def porta_livre(E):
    import caixa; d = _dia(E); r = _r(E)
    return d - r.get('ult', -999) >= 7 and len(caixa.abertos(E)) < 5 and not _na_rua(E)      # _na_rua: estado.fora, viagem, masmorra, cela
def _pode(E, a):
    d = _dia(E); r = _r(E)
    return not _aberta(E, a) and (a not in ('volta','dilema') or d - r.get(a, -999) >= RITMO[a]) and (a != 'dilema' or not _encomenda_aberta(E))

def _portas(E):                                          # uma vez por dia, na virada, DEPOIS do resolve
    if not porta_livre(E): return []
    C = [c for c in (legado.candidata(E), marca_viva.candidata(E), _visita(E)) if c and _pode(E, c['area'])]
    for c in sorted(C, key=lambda c: ORDEM.index(c['area'])):      # ORDEM = passa, volta, dilema, visita
        dono = {'passa': legado, 'visita': None}.get(c['area'], marca_viva)
        if (dono.abre_porta(E, c) if dono else _abre_visita(E, c)): return [...]
    return []

def abre(E, k, area, de, pede, prazo, opcoes, padrao, reg, motivo='', mais=()):
    d = _dia(E); r = _r(E); prim = k not in (r.get('ja') or []) and _na_agenda(r, k); ef = []
    if prim:                                             # a PRIMEIRA vez de cada coisa da agenda passa pela fila comum
        if not fila.vez(E, 'oficina_viva'):
            e = fila.espera_ef(E, 'oficina_viva')
            if e: _ap_mole(E, 'variedade', e, '(segredo do Mestre) a oficina espera a vez')
            return None
        ef += fila.marca_ef(E, 'oficina_viva', k)
    xid = f"cx{((E['mundo'].get('seq') or {}).get('caixa') or 0) + 1:04d}"      # o mesmo id que caixa.nova vai dar: vale porque com menos de 5 abertos ninguém vence antes
    r.update(ult=d, **{area: d}); r['agenda'] = [x for x in r.get('agenda') or [] if x[1] != k]; r['ja'] = (r.get('ja') or []) + ([k] if prim else [])
    ef += [poe('oficina/ritmo', r), _poe_aberta(E, area, dict(reg, xid=xid, k=k, dia=d, eu=estado.eu(E)))] + list(mais)
    return caixa.nova(E, de, pede, d + prazo, opcoes, {l: [] for l in opcoes}, padrao, motivo=motivo, mais=ef)
```
- Tudo entra no evento da caixa: se `caixa.nova` devolve None, nada se gravou. O `mais` já existe para isso.
- `_na_agenda` tem de saber que a agenda guarda FAMÍLIAS de passo (`volta_boa`, `volta_pesada`, `dilema`, `falsa`, `quebrador`, `vento`...), e a dona da candidata diz qual (`cand['passo']`).
- Passo da agenda que não é porta (frase, peça falsa, vento): miúda (`fila.vez(E,'oficina_viva',miuda=True)`).
- `cede`: `encomendas` comum também ocupa. Se um dilema está pronto há 14 dias e só a encomenda comum o segura, espera mais; não fecha a encomenda. Meça no Ritmo.

## 1.3 O `resolve` único
```python
def resolve(E, xid=None):                                # devolve linhas. Virada: todas; comando: a que ele respondeu
    out = []
    for a in ('volta','dilema','visita'):
        reg = _aberta(E, a)
        if not reg or (xid and reg['xid'] != xid): continue
        cx = (E['mundo'].get('caixa') or {}).get(reg['xid']); fim = cx.get('fim') if cx else PADRAO[a]
        if fim is None: continue
        if reg.get('eu') != estado.eu(E): _fecha(E, a, reg, None); continue      # morreu quem ouviu: fecha sem efeito (caixa.do_morto marca o padrão)
        if not _vem_ainda(E, reg): _fecha(E, a, reg, None); out.append('não veio mais'); continue
        _fecha(E, a, reg, fim)                           # ANTES do efeito: se algo parar no meio, a porta não se resolve duas vezes
        out += legado.resolve(E, reg, fim) if reg['k'] == 'passa' else _res_visita(E, reg, fim) if a == 'visita' else marca_viva.resolve(E, a, reg, fim)
    return out
```
`c_responde(E, a)`: confere o xid (tem de ser nosso), a letra e se o ato CABE (prata, lugar, blocos: `marca_viva.falta(E, reg, letra)` → frase ou None) **antes** de `caixa.responde`; depois `resolve(E, xid)`. Letra vinda de `caixa.py` ou do prazo, na virada: se não cabe mais, vale a letra padrão e a nota diz por quê. Dilema: o sim NÃO fecha a porta, passa a `aberto.letra='a'|'b'` com `ate`; `_fecha` do dilema só na recusa, na entrega ou no prazo (a 2 decide, devolvendo `reg` novo por `_poe_aberta`).

## 1.4 A virada
Ordem: `resolve` → `vem` vencidos (`[dia,k,dados]` com `dia <= hoje`: `marca_viva.vem` ou `legado.vem` pela letra inicial de `k`: `v:`,`d:` marca; `p:` legado; `c:` casa) → `dia` das duas → se `(hoje-1) % 7 == 0`: a semana (1.5 bocas, 1.6 loja, `legado.semana`), **num evento só** → se `(hoje-1) % 28 == 3`: `mes` das duas, num evento só → no 1º dia do inverno: `legado.ano` → `_portas`. Saída barata: sem oficina, sem obra dele no mundo e sem porta aberta, sair depois do `resolve` (guarde `nome_lamina.obras(E)` só no dia da semana: varre todos os itens).
As linhas do dia vão para `E['turno'].setdefault('notas', []).append(...)`, como `estado.grava` faz; se o jogador não tinha como saber (não está lá, ninguém contou), não vão.

## 1.5 A semana, num evento só
```python
def custo_semana(E, pid=None):                           # {'total','casa','credor','pao','paga':{pid:n},'carvao','L':[...]}; a tela e a cobrança usam ESTA
def semana(E, pid=None): x = ox(E, pid); return T.NIVEL[x['nivel']]['semana'] if x and not _m(E,pid).get('emprestada') else 5
def paga_semana(E):                                      # chamada por oficina_propria.virada; False = a regra de hoje
    eu = estado.eu(E); x = ox(E)
    if not x: return False
    m = _m(E, eu); ate = m['oficina_paga']; hoje = _dia(E); c = custo_semana(E); bolsa = E['gente'][eu]['moedas']; k = (hoje - ate) // 7 + 1
    fixo = c['casa'] + c['credor']
    if bolsa >= fixo:
        n = k if c['total'] == 0 else min(k, bolsa // c['total']); so = n == 0      # n semanas INTEIRAS; se nem uma cabe, paga-se uma só da casa
        ef = _casa_ef(E, c, 1 if so else n) + ([] if so else _bocas_ef(E, c, n)) + _deve_ef(E, x, so)      # cada −bolsa com o +dela: lugar, cofre, pessoa
        ef.append(['pessoa', eu, 'marca.oficina_paga', 'poe', ate + 7 * (1 if so else n)])
        estado.aplica(E, 'servico', ef, ...); return True      # `_deve_ef` devolve UM poe de oficina_x (as bocas por pagar, e a que foi embora)
    if hoje - ate >= 14 and x['nivel'] > 1: desce(E, 'atraso'); return True      # nivel −1, último canto e última boca saem, oficina_paga = ate + 14
    return x['nivel'] > 1                                # nível 1: devolve False e a regra dos 28 dias corre como hoje
```
- **Divisão por zero:** com o penhor executado, a semana da casa pode ser 0 (abaixo). Trate antes de dividir.
- **Penhor `oficina` executado** (`marca.nos[n]['casa']` verdadeiro): `reinos_leis._nos_virada` JÁ tira 15 por semana e abate a dívida. A nossa parte é só `max(0, semana − 15)`, que vai ao cofre da casa credora (`reinos.cofre_ef`), e `casa` fica 0. Cobrar o maior por inteiro seria cobrar duas vezes.
- Boca sem paga por 2 semanas vai embora e diz quanto lhe devem: `oficina_x.deve = {pid: semanas}` (campo nosso, novo).
- A semana cobrada em atraso não paga duas vezes a boca: `n` semanas, `n` pagas.
- Nível 1 com `oficina_x` e SEM prata: `return False` e `oficina_propria` segue com `SEMANA`=5; por isso as bocas têm de já ter saído quando se chega ali.
- Marca `emprestada` (`quedas.py:1419`): `oficina_propria` aponta para a casa de outro; `nivel` devolve 0, `semana` 5, nenhum canto vale, `casa sobe` recusa.
- **Queda:** `desce(E, por)` devolve o que saiu, e a nota diz: "a casa desce a NOME: saiu o CANTO, PESSOA foi embora; faltavam N de prata".
- `queda.oficina` (toda porta): a 1 guarda `oficina_x` em `marca.oficina_x_perdida` por 182 dias; `quedas._volta_ef` só devolve `oficina_propria`: ao vê-la de volta (`dia`), repõe com nível −1. Sem isso, quem recuperasse a casa a teria perdido.

## 1.6 Subir, cantos, gente, loja
- `c_casa`: `sobe [N]`: molde de `oficina_propria.ergue` (paga e abre `oficina_x.obra={k:'nivel',feitos,blocos}`, `ato.passa(..., esforco='pesado', mais=lambda i: ...)`, fecha no último). `mais` recebe `i` a partir de 0 e regrava `oficina_x` INTEIRO: releia-o dentro da função. Antes de pagar, a tela diz o que muda aqui: `max(0, NIVEL.banca − banca do lugar)`. `FEITO` de cada nível é função pura `feito(E, n) -> (bool, quanto falta)`: 2 = 5 registros em `oculto.lamina` com `como='comprada'`, ou vendas em `historia`; 3 = obra dele cat ≥ 2 e boca há 28 dias; 4 = cat ≥ 3 ou `legado` diz Treinado; 5 = `oficina/visita.fim` com `passa`/`a`, ou cat ≥ 4.
- **Pedra (nível 5) sem a área 1:** `getattr(tabelas_materiais,'MATERIAL')` ausente → `sobe` recusa ANTES da prata: "falta quem conheça pedra que aguente: ninguém daqui sabe nomeá-la". `pedra(E,pid,lid)` → a matéria, só se `lid` é o da casa. O sussurro é da 6: não some nada.
- Canto: um lado por canto; trocar paga de novo. `calado[lado]` = dia em que volta, ou `True` (até ele consertar). Cada um dos 12 tem uma função `tem_lado` no lugar em que age; faça a tabela `ONDE_AGE = {lado: 'função ou ponto'}` e a prova confere que nenhum está vazio.
- Fogo e bigorna: `+2` só se o preparo daquela linha NÃO alcança hoje (`oficio.preparos(...)` com o índice None ou abaixo da obra) e o total de preparos fica ≤ `O.PREPARO_MAX` (8).
```python
@G.em('obra.valor')
def _valor(c, E, pid, o):                                # chamado para QUALQUER ferreiro e com previa=True: nada de gravar
    if o.get('oficio','forja') not in ('forja','couro'): return None
    lid = o.get('lugar') or E['gente'][pid]['lugar']; L = legado.soma_obra(E, pid, o)      # [(parte, nome, n)]: martelo herdado, última obra do morto
    if ox(E, pid) and nivel(E, pid) and _m(E,pid).get('oficina_propria') == lid:
        b = oficio.banca(E, lid, o.get('oficio','forja')) or 0; g = T.NIVEL[nivel(E,pid)]['banca'] - b
        if g > 0: L.insert(0, ('processo', 'a sua oficina', g))
        L += _preparos_da_casa(E, pid, lid, o, c)        # brasa_velha, pedra_viva
    sobra = T.SOMA['alta' if c['cat'] >= T.SOMA['desde'] else 'baixa']
    for parte, nome, n in L:
        n = min(n, sobra); sobra -= n
        if n > 0: oficio.na_parte(c, parte, nome, n)
    return c
```
A unidade confere: `oficio.partes_da_obra` (577) soma o nível da bancada CRU (0 a 4) ao `processo`, e cada preparo que alcança soma `O.PREPARO_CADA` (2).
- Postos: conferir idade, papel, porta própria, afeto; laço `aprendiz` é da 3. `mao_velha` em `obra.fechou`: só com `o['fim']=='perdeu'`, 91 dias; devolve metade da matéria QUE `o['volta']` ainda não devolveu, e põe `o['velha']=True` (decisão: as outras áreas leem). `oficial`: `pecas.obra(E, pid, cat, lid, r)` com `r` nosso; peça nasce como em `nome_lamina`/`pecas` (`teto_efeitos`, `efeitos_livres`, `cheios_livres`), depois `oficio.escolhe_sozinho`.
- **O balcão** (`c_casa vende/tira`, rolagem na semana). A parede é a peça com `dono=eu` guardada na casa; não muda de dono até vender, e sai da parede se ele a veste ou leva.
```python
def comprador(E, iid, preco):                            # [(pid)] em ordem; serve à tela ("quem viria") e à rolagem
    it = ...; vivos = quem mora a até 2 estradas, adulto, vivo, não fora, não companheiro, moedas >= preco, sem farpa contra ele
    if it['tipo']=='arma': A = [k do nome_lamina.compradores com moedas >= preco]      # preco do BALCÃO, não o da loja: refaça o filtro da bolsa
    B = [k de vivos cuja melhor peça daquele tipo tem cat < it['cat'], ou que não tem nenhuma]      # é daqui que vem quase todo freguês (0.8)
    barato: lavrador, guarda, aventureiro primeiro; caro: senhor, mercador, mestre, aventureiro de nível alto primeiro
```
  Semana: `r = estado.sorte(E,'oficina|loja')`; escolhe UMA peça entre as que têm comprador (`r.choice` da lista ordenada por id) e rola a chance do preço dela; vendeu: `item dono poe k` (e `nome_lamina._veste` se for arma), moedas dos dois lados, `historia junta` no texto de venda, registro `lamina` como em `_compra`, `ritmo.vendeu=dia`, `G.junta('peca.vendida', E, eu, iid, lid)`. `vendeu_na_semana(E)` = 1 se `hoje − ritmo.vendeu <= 7`. Com ele em casa: não vende na hora; pergunta na tela (`oficina_x.fregues=[iid,pid,preço,dia]`, vale 7 dias, `casa vende sim|nao`), e calar vende. Não é caixa, não gasta porta.
  Fiado: `fiado[pid]=[iid, falta]`; por semana `n = min(falta, max(1, ceil(preço/12)), moedas dele)`, no evento da semana; quem morre devendo: `item dono poe eu` se a peça ainda está com o corpo ou solta ali.
  "A loja que lembra": `peca.preco` é da 2: exponha `loja_lembra(E, lid) -> 5|0` (balcão aberto ali e venda dele naquela loja há menos de 28 dias) e ela desconta.
- **Casa de fora:** `filial={lid,pid}`; a segunda rolagem usa a mesma trava de 1 venda por semana.
- **Comprador da casa** (visita): `total = 2*(300 + prata paga em níveis e cantos)`: some em `oficina_x.pagou` a cada pagamento (campo nosso). Vendeu: três `vem` (`c:parte`) de 28 em 28 dias com `n = total//3` e o resto na primeira; no dia, se a bolsa de quem compra não tem `n`: a casa volta com o que tinha (guardado nos dados do `vem`), e nada se devolve. O comprador só se apresenta se a bolsa dele já tem a primeira parte.
- Visitas: `mes`: `estado.sorte(E,'oficina|visita').random()*100 < olho` → candidata que espera a porta por até 14 dias; depois, passa. Só tipos com condição cheia (D13) e gente viva; sem ninguém que sirva, não há visita (não invente gente). Rastro do ladrão: Percepção 24 por `teste.rola`, chance dita antes.
- `carroca(E,pid,lid)`: canto `bigorna_carro`, não calado, e `oficina_x.armada == lid` (campo nosso; 1 bloco para armar, desarma ao viajar). `nas_arcas(E)`: soma `marca.arca.prata` de TODA pessoa, viva ou morta (percorra `E['gente']`; barato). `sem_cuidado`, `aprendiz`, `poe_no_banco`: uma linha que chama a 3. `sinal_de`, `manso`: a 2.

## 1.7 Pontos
`luta.cenario` (só se `C` diz que a luta é na porta da casa: `C.get('casa')==pid`, que a visita de ladrão põe) · `obra.*` · `obra.fechou` · `peca.vendida` · `viagem.chega` · `morte` · `heranca` (o herdeiro recebe `oficina_x` com nível −1, `max(1,...)`, `oficina_paga`+28, `obra=None`; `oficina_propria` do morto vai junto, só se o herdeiro não tem outra) · `bloco` (`fole_burro`: o primeiro bloco pesado do dia nesta bancada custa como leve: devolva o efeito que compensa a diferença, no mesmo evento).

## 1.8 Entrada (`efeitos_entrada(E)` → `[(tipo, ef, texto, lugar)]`)
Um evento `entrada` só com `mundo.oculto`: os literais de `tabelas_segredo.OFICINA` (só os ids que existem e vivem), `oficina/ritmo` com a agenda em dias ABSOLUTOS, `marca_viva.entrada(E)`, `legado.entrada(E)`. Texto `(segredo do Mestre) ...`. Mundo novo sem obra dele: agenda igual, sem fatos. `prata_nova` não existe (0). Guarde `oficina/desde` = dia da entrada: o cuidado do ano só conta peça nascida depois.

## 1.9 Traps próprias
`oficina_propria.virada` corre ANTES da nossa no mesmo dia (ordem de MODULOS), e a da caixa também: a letra vencida hoje já está em `fim` quando chegamos · mundo com `oficina_obra` aberta (18 blocos) não tem casa ainda: `casa sobe` recusa · cativo, preso ou no mar: a semana corre, a porta não · dois personagens (herdeiro novo): tudo por `estado.eu(E)` na hora, nunca guardado em módulo · `E['_q_quem']` é da 15.

## 1.10 Ordem
tabelas → `oc/poe/ox/nivel/semana` + os cinco remendos → prova Neutro → ritmo, `abre`, `resolve`, com a 2 e a 3 vazias e uma candidata de mentira → `paga_semana`/`desce` → níveis e cantos → `obra.valor` → postos → loja → visitas → comandos, palavras, tela → entrada → varredura.

## 1.11 Provas (entre parênteses, o que cai sem o código)
1. Neutro (0.7). 2. `abre` com a fila ocupada não grava nada e a mesma candidata volta amanhã (perde-se a primeira volta). 3. Duas candidatas no mesmo dia: uma abre, a outra 7 dias depois (duas portas). 4. `resolve` por comando, por `caixa.py`, por prazo e depois de `cria.herda`: uma vez cada, e nada no último (efeito duplo; o herdeiro paga pelo morto). 5. Semana nos 5 níveis com 0 a 7 bocas, atraso de 14, 28 e 90 dias: nível, canto e boca que saem, na ordem; `oficina_paga` anda 14 (cai tudo num dia só). 6. Penhor executado: a bolsa perde `max(15, semana)` por semana, não a soma (cobrança dupla). 7. `queda.oficina` avisada uma vez por calote (a 15 não abre volta). 8. Cada um dos 12 cantos: posto, cobrado, calado, trocado, e a diferença medida com e sem (canto de enfeite). 9. `obra.valor`: nível 5 com brasa e pedra na capital e na vila, mais martelo e última obra, nunca passa de +5 em Épica; chance da mesa = a do dado (`oficio.dist_valor` da mesma conta) (o teto). 10. Balcão: 20 sementes × 1 ano × 3 preços contra a loja; nunca mais de `N.COMPRA_SEMANA` compras do mundo na semana, somadas (a trava). 11. Fiado e casa em 3 partes, com o devedor morto e com o comprador sem bolsa: prata do mundo igual (some ou nasce prata). 12. Visitas: taxa a ±3 pontos do `olho` em 200 meses; as 7, nas 3 letras e no prazo. 13. Ritmo e Prata (0.7). 14. MESA ≤ 240 bytes com tudo aberto; tempo por dia. 15. A varredura (0.9), com 400 comandos.

# 2. PARTE 2 · `marca_viva.py`, `tabelas_marca_viva.py`, `provas_marca_viva.py`

## 2.1 Tabelas
Copie de D5, D6, D8 e D9: `FATOS, DIZERES, VESTIGIOS, CARAS, RESPOSTAS, VOLTAS, DILEMAS`. Os textos longos do desenho são para VOCÊ: o que a tela imprime vai em campos novos, curtos, `porta` (o que se vê de quem está à porta, sem causa) e `rotulo={letra: texto com o preço}`. Acrescente `DIZER_AFINA = {chave do dizer: chaves de DILEMAS}` (×2) e `NUM = dict(fatos=6, cai=56, fama=10, fora=3, entre=91, peca=14, olha=(25,15,95), costura=6, segundo=12, quebra=28, pote=(7,.02), falso_voce=91)`.

## 2.2 Fatos e dizeres
`fato_ef` lê `do_ja(E, ja, f'peca/{iid}.fatos', [])`, junta `dict(k,dia,onde,quem,contra)`, guarda os 6 últimos; não repete o mesmo `k` da mesma peça no mesmo dia. Só obra do personagem ou de um anterior (`nome_lamina.obras`/`mestre`).
`dizer_ef` escreve só onde o nome chegou (`nome_lamina.nome_em(E, eu, lid)`, ou a peça está lá). Força 1 a 5. **Quando um fato vira dizer:** na hora, no lugar do fato (`onde`), pelo `nasce` de cada dizer; em lugar vizinho, só quando a notícia chega: em `mes`, pergunte `nome_lamina.chegou(E, onde, dia, lid)`. Guarde `visto` = dia do último fato; `mes` tira 1 se `hoje − visto >= 56`.
- `passiva`, gancho `venda`: `return DIZERES[k]['parte']/100` só se `ctx` traz peça DELE com sinal `'sinal'` naquele lugar; o negativo já desconta por fora do maior (contrato do ponto). `peca.preco`: −5 pontos para sinal raspado e `oficina_viva.loja_lembra`. Confira a assinatura do `ctx` no chamador em `mercado.py` antes.
- `fala.conta`: ±6 com quem o dizer abre ou fecha; texto "aqui dizem que ...". Um número só, o do dizer que manda.
- Pontos que gravam fato: `peca.feito` (`salvou` se `que` conta que voltou por pouco e a peça é armadura ou escudo; senão nada), `luta.volta` (por lutador com id: PV ≤ 1/4 e vivo; peça tomada; dur 0), `morreu` (obra dele matou: `alma/arma/IID` guarda NOME: ache o id por nome e lugar, e se houver dois, não grave), `peca.vendida` (preço na última linha de `historia`: `re.search(r'por (\d+) de prata', ...)`; ausente, sem fato), `conserto` (o ponto não diz quem é o dono de verdade nem se foi pago: por isso **`conserto_contado` só nasce no caminho da volta e do comando `casa conserta IID de=PID`**, nunca do ponto; o ponto serve só para a costura fechada).
- `armou_dois`: uma vez por 28 dias em `mes`, lendo `reinos/armas`.

## 2.3 O sinal e `olha`
`c_sinal`: `poe` (1 bloco), `tira`, `costura` (só antes de sair da mão dele pela primeira vez: sem registro em `oculto.lamina`), `segundo "NOME"` (8), `muda` (8), `herda`/`nova` (herdeiro, uma vez, enquanto `oficina/herda` estiver aberto). Peça dele, na mão, com bancada (`oficio.banca_dele`). `ato.passa(E, eu, n, 'servico', esforco='leve', mais=lambda i: ef if i == n-1 else [])`: o efeito só no último bloco; parou no meio, nada feito, e a tela o diz.
A linha do sinal ao fechar a obra: **não é caixa**: `obra.fechou` devolve "saiu com o seu sinal | sem sinal. `oficina_viva.py sinal IID tira|poe|costura` muda isso antes de ela sair da sua mão". Calar = como saiu do martelo. (Isso gasta zero porta e não prende a obra.)
`sinal_de(E,iid)`: `s = peca/IID.sinal`: `'sinal'` → o `feito_por`; `'segundo'`/`'nenhum'` → o texto; None → None (aí `estado.sinal` cai no sinete). Falsa: `'sinal'` nela diz `falsa.imita`.
`c_olha`: chance = `100 if costura else min(95, 25+15*mao)`, dita na tela ANTES (com a conta), por `teste.rola_cem`. A tela do "?" é a mesma para falsa e para obra dele sem costura: nada de "não é sua, talvez". Uma vez por peça (`peca/IID.olhou=[pid]`), duas com aprendiz na casa.

## 2.4 A luta (só com `S['ov']`)
```python
@G.em('luta.cenario')
def _cenario(E, S, C):                                   # S['itens'][chave] é o dict da peça; w['item'] é a CHAVE ('p3'), não a peça
    ov = {}
    for k, it in S['itens'].items():
        r = oc(E).get(f"peca/{it.get('id')}") or {}
        x = {c: r[c] for c in ('costura','nao_mata','sabem') if r.get(c)}
        if it.get('feito_por'): x['de'] = it['feito_por']
        if x.keys() - {'de'} or x.get('de') == estado.eu(E): ov[k] = x      # chave da luta: vale em qualquer mão
    if ov: S['ov'] = ov
```
**[muda]** O desenho escreve `w['item']['id']`; na luta `w['item']` é texto. Dicts simples: a luta é salva em JSON (nada de set nem tupla como chave).
- `luta.fixo`: `return 2 if qual == 'defesa' and w and alvo is ... and (S['ov'].get(w['item']) or {}).get('de') == f.get('id')`. `w` pode ser None e o bicho tem `armas_corpo` sem dono.
- `manso(S, e, w)`: `n = ((S.get('ov') or {}).get(w.get('item')) or {}).get('nao_mata')`; falso se não há, se `'sem vida' in e['tracos']` ou se `e['estado'] != 'pe'`; `'meia'` → `luta.D.d(4) != 1`, e só aí rola.
- **`chamar costura em ALVO`**, `@G.em('luta.ordem', ordem=20)`: tem de vir ANTES de `efeitos_var` (50), que faz `sys.exit` em todo `chamar X` que não conhece.
```python
@G.em('luta.ordem', ordem=20)
def _ordem(S, f, txt):
    p = raso(txt).split()
    if p[:2] != ['chamar','costura']: return None        # não é nosso: calar, nunca sair
    if not S.get('ov'): sys.exit('não há aqui obra cuja costura você conheça')
    e, k = _alvo(S, f, resto) ...                        # colado, de pé, com peça de costura que f CONHECE: S['ov'][k]['de']==f['id'] ou f['id'] in sabem
    if (S.get('martelada') or {}).get(k): sys.exit('essa peça já levou a martelada desta luta')
    S['ordens'][f['nome']] = dict(acao='var', ac=['ov_costura', e['nome'], k], diz=f"chama a costura de {e['nome']}"); return ''
@G.em('luta.acao')
def _acao(S, f, ac):
    if ac[0] != 'ov_costura': return False
    e = L.por_nome(S, ac[1]); w = L.arma_de(S, f)
    if not e or e['estado'] != 'pe' or L.dist(f, e) > 1: L._para(S, f, 'a costura não está ao alcance', so_controlado=True); return True
    f['golpeou_t'] = True; f['ov_meia'] = 1
    try: r = L.golpe(S, f, e, w, extra='costura')        # extra: não puxa segundo golpe, varredura nem ceifadora
    finally: f.pop('ov_meia', None)
    if r and r['acertou'] and r['e'] is e: _abre(S, e, ac[2]); S.setdefault('martelada', {})[ac[2]] = 'costura'      # só a que ACERTA fecha as outras duas
    return True
@G.em('luta.dano')
def _meia(d, S, a, e, w): return d // 2 if a.get('ov_meia') else None
def _abre(S, e, k):                                      # os efeitos daquela peça calam até o fim da luta, e o dado desce
    for w in [e['arma'], e['arma2']]:
        if w and w['item'] == k: w['efeitos'] = {}; n, l = w['dado'].split('d'); w['dado'] = f"{n}d{DESCE.get(int(l), int(l))}"      # DESCE = {12:10, 10:8, 8:6, 6:4, 20:12}
    for s in e['fontes']:
        if s['item'] == k: s['efeitos'] = {}
    for pt in e['partes'].values():
        if pt['item'] == k: pt['rd'] = pt['rd'] / 2
```
  `w['efeitos']` fica `{}` e nunca some: `luta.py` faz `w['efeitos'].get(...)`. O mesmo dict pode estar em `f['arma']` e em `fontes`: não divida `rd` duas vezes (guarde `id()` do que já viu). **Efeito novo** (áreas 2, 4, 5) pode ter sido copiado no `luta.abre` para `f['fxv']`, `f['comb']`, `f['nuc']`: para o nosso alcance, chame de novo `efeitos_var.fontes(S,e,k)` na prova e confira que calou; se alguma copiou, tire a chave daquela peça ali, e diga no relatório qual.
- O inimigo que está em `sabem` faz igual: `luta.decide` só se `f['id'] in sabem` e colado, 1 vez.
- `luta.opcoes`: `dict(k='ov:costura', nome='a costura', ordem=f"chamar costura em {alvo}", faz=..., preco='1 ação', pode=.., porque=..)`; só depois que ele CONHECE a costura. `nucleos_luta._ordem` lista as opções que começam por `chamar`: a nossa aparece lá sozinha.
- `luta.volta` grava `peca/IID.usou = {'dia','como'}` da martelada (campo comum com a 5 e a 8).

## 2.5 Falsário e quebrador
Um por vez; candidatos por função pura (ferreiro vivo, mão 2 até a dele, não rival, não desafeto, não os que `oficina/fora` lista; preferido de `oficina/quer` se vivo). Nascer, em `mes`: dizer 3 ou fama 10, 3 peças com sinal fora da mão dele, 91 dias do fim do outro, e `passo` da agenda já saído. A peça falsa: a cada 14 dias (`imitador.prox`, visto em `dia`), pelo caminho normal: tira `metal` do estoque de lá e a prata da bolsa DELE (mesmo evento), `itens.item(..., feito_por=o falsário)`, vai à prateleira; `falsa/IID` no mesmo evento. Nunca `it['sinete']` falso. A `falha` rola UMA vez, no primeiro `peca.feito` ou `luta.volta` de quem a usa (`falsa.rolou=dia`), por `estado.sorte`.
`selo_falso` e fase 5: `reinos.crime(E, eu, 'selo_falso', ...)` aplica o próprio evento e devolve linhas: chame-o FORA do seu `aplica`. `denuncia`/`praca`/`banco` (`legado.poe_ef`)/`parte`: na cidade dele, com a letra que `RESPOSTAS` permite naquela fase.
Quebrador: lê `alma/arma/IID` e a farpa `mao_armada` (`lacos_var.farpas`); compra com a própria bolsa pela prateleira (`mercado.preco_peca_em`), e quebra (`item dur poe 0`) no mesmo evento da compra. Pote: `min(ceil(prata do lugar × 0,02), falta)`. `quebra_ano`: nunca nasce com o ano gravado; vivo, regrava na virada do ano. Tirar a farpa pela 14 → `fim`: pergunte em `mes`, não por aviso.
Antes de narrar qualquer porta que SM lista como de trama, `tramas.marca_vista(E, fonte)`; não escreva `tramas/marca`.

## 2.6 Voltas e dilemas
`candidata`: para cada fato aberto (não usado: `fato['usado']` ao abrir), `peso ÷ max(1, idade em meses)`; condição por `COND[k](E, iid, fato) -> dados | None`; mesma chave não em 182 dias (lê `volta.fim`); `traz` vivo, com `sabe`, a até 3 estradas; se longe, **[muda]** a porta só abre quando ele chega: guarde `volta.vindo=dict(k,iid,quem,dia)` com 1 a 7 dias (`sorte_fixa`), e a pessoa não muda de `lugar`. `sem sinal`: quem não `sabe` não vem.
`contra` não é caixa: acontece na luta (`luta.depois` a conta). A lista das 14 fica completa, com 13 na caixa.
`resolve`: tabela `RES = {(k, letra): função(E, reg) -> (ef, linhas)}` com as 13×4 + 14×4; a prova exige que nenhuma falte. Regras comuns: o conserto que ele faz de graça em peça de outro **não** passa por `oficio.consertar` (exige `dono`): efeitos próprios `['item',iid,'dur','soma',n]`, matéria da carga e `ato.passa`; farpa só por `lacos_var.tira_farpa_ef/farpa_ef/grato_ef`, e nunca com `gente.lembra` do mesmo peso junto (a 14 já grava a memória, e memória ≤ −3 com certos textos vira farpa sozinha na virada); farpa contra terceiro é `gente.lembra`. "Troca por outra igual" sem obra na mão: a letra não aparece.
Dilema: `candidata` pelas pessoas que podem pedir de verdade (molde: `encomendas._candidatos`), ×2 pelo dizer; `paga = min(ceil(x * encomendas._valor(q)), int(0.6*bolsa))`, dita na porta; fixe em `aberto` tudo o que `sorte_fixa('oficina|dilema|XID')` decide, na hora de abrir. Aceito: a MESA diz o prazo, a peça, e as PALAVRAS da bigorna **sem** o efeito secreto (só o que ele faz com o martelo). `c_entrega IID como=PALAVRA`: confere `encomendas.serve` no molde do pedido, a palavra, o lugar; um evento: `item dono`, `historia`, moedas dos dois, `fama`, `gente.lembra`, `vem_ef(...)`. Palavra diferente da dita à porta: `legado.viu_ef(E,'cala')`. Letras que recusam: `viu_ef('recusa')`. Prazo vencido depois do sim: `gente.lembra(-3)`, como hoje.
`vem`: uma função por chave; quem devia aparecer morreu: a frase de "nunca se soube", e nada mais.

## 2.7 Ordem e provas
Ordem: tabelas → `fato_ef/dizer_ef/do_ja` → `sinal`, `olha` → luta → falsa e quebrador → voltas → dilemas → `vem` → tela → varredura.
1. Dois fatos no mesmo evento ficam os dois (sem `ja`, o segundo apaga o primeiro). 2. Os 5 gestos, e o que `estado.sinal`, `noticias.sinete` e a loja leem depois de cada um. 3. `olha`: chance da tela = taxa medida em 2.000 rolagens, a ±2; a tela do erro igual nas duas peças (vaza a falsa). 4. Luta sem peça dele: dado por dado igual com e sem o módulo (dado a mais). 5. `luta.duelos(var=True)`: conhecer a obra 2 a 4 pontos; costura 4 a 9 contra Rara, até 15 contra Épica, nunca mais que os efeitos dela valem; `nao_mata` 0 ±1. 6. `chamar costura` com efeito novo da 2 em campo não sai com erro, e `chamar NOME` da 2 segue valendo (a ordem 20). 7. Luta salva, relida e continuada no meio com `S['ov']` e `martelada`. 8. `manso`: nenhum morto por peça que não mata em 500 lutas; com `meia`, 25% ±4; sem vida se desfaz. 9. Falsário: 2 anos, 20 sementes: 0 a 2; prata igual; a peça falsa some do estoque de matéria; a falha rola uma vez. 10. Quebrador e pote: prata igual; nunca no ano gravado. 11. Toda `(k, letra)` das duas tabelas: normal, dono morto, peça sumida, bolsa vazia, área vizinha ausente (`estado.da_etapa` trocado por None): sem erro, prata igual, e `a`, `b`, `c` com efeitos diferentes entre si. 12. Cada `vem`, na data, com e sem a pessoa. 13. Todo texto impresso contra a lista do que não se diz (`cara`, vestígio não visto, motivo da `quebrada`, `vem`, culpa). 14. Tudo sem sinal: as voltas de culpa caem 80%. 15. Renda do ano com e sem dizer: até 8%. 16. Varredura (0.9).

# 3. PARTE 3 · `legado.py`, `tabelas_legado.py`, `provas_legado.py`

## 3.1 Tabelas
`ATOS` (D15.1), `SONHO_DE` e `SONHOS` (D15.2; as 36 chaves da alma, cada uma uma vez), `LICOES` (D15.3), `DIA` (D15.4), `LEIS` e `PUBLICA` (D16), `VENTOS` (D17.3), `LEI_DA_TERRA` (D18.1), `NUM = dict(blocos_semana=8, por_bloco=2, licao=6, max_licoes=5, perto=14, dia=.04, segredo=.02, fama=10, cuidado=182, sono=(3,.1), vento=(.6,1.8), viu=5, ouve=20)`.

## 3.2 Aprendizes
Vagas `{1:1,2:1,3:2,4:3,5:3}`. `linha(E,pid)`; quem está em casa = `L` sem `fora`. A mão sobe por `['pessoa',pid,'treino.forja','soma',n]` e depois `oficio.sobe(E,pid,'forja')` (aplica evento próprio: chame FORA do evento da semana, e só se um limiar foi cruzado). `sobe` já aplica o talento: não multiplique outra vez. Ritmo medido no motor: Iniciante 50 blocos, Treinado 150, Mestre 375: a 8 por semana, 6,25 e 18,75 semanas; com lições, 15 a 18. Sem a área 9 (não está aqui): 8 por semana e 1 Comum por semana por `pecas.obra` (2 de `metal:0` da carga ou do lugar, pagos).
Sonho: `alma.de(E,pid)`; `nao_quer` no segredo vence; sem alma, `sorte_fixa('oficina|sonho|PID')`. O "?" sai quando o sinal já apareceu 2 vezes.
`viu_ef(E, ATO, ja)`: soma em `oficina/viu/EU` e regrava `marca.escola` UMA vez por evento (leia o `ja`: o mesmo evento pode trazer outro `marca.escola`, e o segundo `poe` apaga o primeiro). Quem chama: 1 (venda, fiado, porta dos fundos, recusa), 2 (dilemas, voltas), 3 (`luta.depois` = `mata`, obra refeita, `peca.vendida` sem sinal = `cala`).
`conduta(E,pid)`: o ato mais visto, com 5 ou mais ao todo; empate, o mais recente (`viu` guarda também `ult`). Só quem abriu porta age no mundo, em `semana`, uma ação por semana para TODOS juntos (custo).
**O dia** (`candidata`):
```python
def chance_dia(E, x):                                    # a mesma conta para a virada e para SÓ O MESTRE
    p = ...; mm = mao(eu); m = mao(p)
    if 'nome' not in x['licoes'] or m < 4 or x['perto'] < 3: return 0
    if x.get('obra') and cat(x['obra']) > maior_do_mestre(E): return 1.0
    return .04 if m >= mm else 0
```
`perto` anda 1 com ≥ 14 dias entre dois, uma frase cada; um drama por vez: `x.get('drama')` ∈ {passo (9), traicao (14), perto}. Rola uma vez por semana, por `sorte('oficina|dia|PID')`; pronto, espera a porta (`x['pronto']=dia`) sem rolar outra vez.
`resolve` a, b, c, d como D15.4. `c`: o preço oculto NÃO sai na tela ("ninguém mais sabe"); `oficina/assinou/IID`; 2% por semana, certo com a fama do outro em 10. `d`: duas obras de verdade: `oficio.valor` de cada um, mesma matéria, rolagem pelo caminho do motor, dado do jogador por `teste`. `fama` nunca abaixo de 0. `porta PID LID`: `papel`→`ferreiro` só em evento `gera` ou `mestre`, com `lugar.oficina` no mesmo.
Escola: `funda` (o lugar paga até metade se dorme), 30 blocos pesados em `marca.escola_obra`, turma a cada 182 dias só de gente viva do save (sem gente, sem turma, e a tela diz), preço −5% por seis formados, até 15%, só nas peças Comum e Incomum **da região**, pelo ponto `peca.preco`: peça à 2 que pergunte `legado.escola_preco(E, lid, it) -> fator` (o ponto é dela).

## 3.3 Obra pública
`PUBLICA[k]['muda']` liga-se a um campo que o motor JÁ lê: `poco` → `['lugar',lid,'produz.comida','poe', v*1.08]` (arredonde a 4 casas; a população reescala o campo depois: não refaça por semana), e a frente por `frente.contra` (+2); `portao` → `['lugar',lid,'resiste','poe', n+1]` (`frentes.py:225` o soma); `forja_povo` → `lugar.oficina` +1 até 2, evento `mestre`; `balanca` → no teto do `materia.preco` (0,6 a 1,7 da base); `muro` → `lacos_var` (acerto pelo meio da farpa) e `gente.lembra`; `ponte` → a estrada é um lugar (`tipo` 'estrada', `ponta`, `longe` em blocos, `fechada`; `regiao.grafo`, 34): `['lugar',eid,'longe','poe',max(1, longe−1)]` (com `longe` 1, a obra não aparece na lista), e em `dia`, se `fechada` nessa estrada, `['lugar',eid,'fechada','poe',None]` com nota; a guerra dali, `frente.contra` −1. Registro `oficina/publica/LID = {k,dia,de,perde}` (campo nosso). Prata: onde dorme, o lugar paga 70%, `['estoque',lid,'prata','soma',-n]`, e o que ele recebe (6 por bloco) sai DESSES 70%; o resto dos 70% à gente de ofício de lá, com nome; a parte dele vai ao estoque. Tudo num evento ao abrir; blocos depois.

## 3.4 Economia
```python
def sono(E, lid): l = E['lugares'][lid]; return (l.get('estoque') or {}).get('prata', 0) / (4 * max(1, l.get('pop') or 1))
@G.em('materia.preco', ordem=90)                         # depois da 12 (50), da 15 (60 e 70)
def _preco(preco, E, lid, bem):
    v = _vento(E, lid, bem)                              # 1.0 sem vento
    base = C.base(bem)
    if not preco or not base or (v == 1.0 and not _balanca(E, lid)): return None
    f = _fator_12(E, lid, bem)                           # o MESMO produto que reinos._preco usa: exponha em reinos.py `fator_de(E,lid,bem)` tirando o miolo de `_preco` (# (variedade)), sem mudar conta
    x = v if abs(v - 1) > abs(f - 1) else f              # vale só o mais longe de 1, nunca os dois
    preco = preco / f * min(1.8, max(.6, x))
    if _balanca(E, lid): preco = min(1.7*base, max(.6*base, preco))
    return preco
```
`mercado.py:222` chama o ponto por unidade: a conta tem de ser proporcional ao `preco` (o min/max da balança é a única exceção, e é por unidade mesmo). Não chame `mercado.preco` aqui dentro: é laço. Ventos: nascem em `mes`, dois no mundo, um por lugar, `ate` sempre gravado; o preço na tela, o motivo não. `sucata`, `moda`, `fome_de_ferro` mexem em arma pelo `peca.preco` da 2 (`legado.vento_peca(E,lid,it) -> fator`). A resposta aos ventos é comando, não caixa.
Cuidado: `sem_cuidado(E,iid)`: cat ≥ 3, com essência (`essencias.da_peca`), `it['dia'] >= oficina/desde` (nascida depois da entrada), em uso, e `hoje − max(it dia, peca/IID.cuidado) > 182`. É chamada em luta e em tela: O(1), sem varrer. `c_cuida`: matéria da carga e `cat` blocos. Avise 14 dias antes, na tela da peça.
Fogo Novo: 1º dia do inverno (`M.ANO`, `M.ESTACAO`, `estado.estacao`), 40 ao lugar, só se ele o faz (`casa cuida fogo`): sem resposta, nada.

## 3.5 Legado
`c_testa oficina|livro|martelo PID` (1 bloco e uma testemunha viva no lugar) → `marca.testa`. `c_escreve`: 4 páginas por bloco → `marca.livro` = chaves; `c_conta PID`: `arca.sabem`, e `caderno.aprende(E,pid,f'lugar/{lid}@arca',...)`.
`heranca(E, morto, herdeiro)`, **só efeitos** (nada de `aplica`: o evento é o de `cria.herda`, e ainda corre com o `jogador` no morto): páginas escritas (`caderno.aprende(E, herdeiro, chave, texto)`, uma por página: o `estado` aceita `marca.caderno.CHAVE`, `estado.py:946`; NUNCA `poe` de `marca.caderno` inteiro, que apagaria o que as outras áreas põem no mesmo evento), arca (página só se ele está em `sabem`; se ninguém sabe, `oficina/arca/LID` guarda e **`nas_arcas` a conta**), livro, martelo (`item dono`), `oficina/linha/HERDEIRO`, folha do mapa só se foi escrita. Sem testamento: `LEI_DA_TERRA[reino_de]`; ninguém que sirva, o herdeiro. A punção é escolha do herdeiro depois: grave `oficina/herda = {de:morto, para:h}`.
`morreu(E,pid)`: se é o personagem, escreve `legado[pid]` (nome, ano, 8 linhas, ditado, fora, obras). Feito em `morte` e não em `heranca`: quem morre sem herdeiro também entra (`cria.py reabre` não chama `heranca`). Uma vez: `if pid in legado: return`.
`ditado(E,pid)`: D18.2; `fala.conta` ±2, só para quem não é de casa.
`soma_obra(E,pid,o)`: martelo herdado (`('tecnica','o martelo de NOME',5)`, primeira obra) e última obra do morto (`('processo', ..., 5)`, 182 dias, mesmo tipo e categoria): a PARTE 1 corta pelo teto. Gasta-se em `obra.fechou`, não em `obra.valor`.

## 3.6 Ordem e provas
Ordem: tabelas → `viu_ef` e linhas → semana e lições → o dia → arca, livro, testamento, `heranca`, `morreu` → cuidado → ventos → escola → obras → varredura.
1. `SONHO_DE`: 36 chaves, sem sobra nem falta (a chave que a 14 tem e nós não). 2. Dois atos no mesmo evento contam os dois. 3. Aprendiz comum a Treinado em 15 a 22 semanas; prodígio na metade; negado para (o talento contado em dobro). 4. O dia: 20 sementes; nunca sem os três sinais; 1 a 2 anos com mestre de mão 6; as quatro letras até o fim; silêncio = `b`. 5. `c` revelada em metade até 35 semanas, e certa com fama 10. 6. `passo`, traição e `perto` nunca juntos. 7. Cada um dos seis atos por comando de verdade, e uma diferença medida em 52 semanas. 8. Herança: com e sem testamento, parente e estranho, duas mortes seguidas, com páginas da 14 e da 15 no mesmo evento: nenhuma some; `caderno.soma_total` igual ao esperado (o `poe` que apaga). 9. Arca não contada: nenhuma tela do herdeiro a cita, e a prata do mundo a conta. 10. Morto sem herdeiro: `legado` escrito, `cria.py reabre` anda. 11. Ventos × 12 × 15 em 200 pares: produto nosso com a 12 entre 0,6 e 1,8; sem vento, preço igual ao de hoje, bit a bit. 12. Escola nas 8 leis; preço nunca cai mais de 15%. 13. As seis obras: a prata igual, o campo mudou, e só ele. 14. Cuidado: peça de antes da entrada nunca emudece; a nova, no dia 183. 15. Sono: prata posta à mão, 2,9 e 3,1. 16. Varredura até 400 dias.

# 4. O QUE CADA PARTE ESPERA DAS OUTRAS
- **A 1 espera** da 2 e da 3 as funções de 0.2, sem `sys.exit` fora de `c_*`, com efeitos que o `aplica` aceite de uma vez.
- **A 2 espera** da 1: `abre` e `resolve` como em 1.2 e 1.3 (nunca chama `caixa.nova` nem escreve `aberta`), `vem_ef`, `loja_lembra`; da 3: `viu_ef`, `poe_ef`, `escola_preco`, `vento_peca`, e a lista `L` para "aprendiz na casa".
- **A 3 espera** da 1: `posto_ef`, `nivel`, `abre`, `oficina/desde`; da 2: `sinal`, `dizer_ef`, `fato_ef`, `do_ja`.
- Junção (a parte 1 faz): as três no lugar, `provas_oficina_viva.py` inteira, Neutro, Ritmo, Prata, a varredura de 0.9 com os comandos das três misturados.
