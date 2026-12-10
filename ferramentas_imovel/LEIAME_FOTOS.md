# Tratamento de fotos imobiliárias — guia de trabalho

Pasta base: a pasta de trabalho do imóvel, que contém `ferramentas/`, `originais/fotos/` e `originais/videos/` (chame de `$B`).
Ferramenta: `python3 $B/ferramentas/fototool.py` (NÃO edite este arquivo: outros agentes usam ao mesmo tempo. Se precisar de algo
que ele não faz, escreva um script seu dentro da pasta da foto, importando `fototool` com `sys.path.insert(0, "$B/ferramentas")`).
Originais: `$B/originais/fotos/IMG_xxxx.jpg` (1450x2576, JPEG). **Nunca altere os originais.**
Pasta de cada foto: `$B/fotos/IMG_xxxx/` — receita `receita.json`, saída `IMG_xxxx_tratada.jpg`, e suas prévias.

Não há IA generativa disponível. Tudo é feito com as operações abaixo, dirigidas por você, olhando o resultado.

## O que é o trabalho

Deixar a foto com cara de anúncio profissional de imóvel: clara, limpa, branco neutro, linhas verticais retas, nítida,
sem bagunça de obra — **sem mentir sobre o imóvel**.

### Regra de honestidade (obrigatória)
PODE tirar (é passageiro): caixas, embalagens, garrafas, panos, baldes, latas, vassoura, louça/vaso sanitário guardado solto no
chão, folhas, terra/poeira/respingos no piso, etiqueta ou adesivo de fábrica no vidro, marca de mão/sujeira de obra em parede,
manchinha de poeira, reflexo de lente (flare).
NÃO PODE mexer (é do imóvel ou do entorno): paredes, pisos, revestimentos, veios do porcelanato, louças e metais instalados,
sifão e tubulação aparente, tomadas, interruptores, **espera de ar-condicionado** (o furo/caixinha perto do teto, mesmo com fio
aparecendo: é um ponto de venda), janelas, portas, muro, cerca elétrica/concertina, vizinho, fiação da rua, vista da janela,
trinca, infiltração ou defeito estrutural. NÃO inventar nada que não existe (assento de vaso, box, móvel, grama, céu novo).
NÃO esticar/alargar cômodo. Na dúvida se é passageiro ou do imóvel: **deixe e relate** no campo de observações.

### Aparência que queremos
- Branco de teto/parede neutro (R≈G≈B, diferença até ~4 em 255 no teto), sem dominante azul, verde ou amarela. A cor real das
  paredes e pisos deve continuar reconhecível (bege continua bege, cinza-azulado claro pode ficar cinza-claro levemente frio).
- Claro e arejado, mas sem estourar: teto branco por volta de 215–240 de luminância; menos de ~1% dos pixels em 255 fora de
  lâmpada/janela; sombras abertas sem ficar "lavado" (o preto de esquadria/granito continua escuro).
- Natural: nada de HDR exagerado, halo em volta de janela/lâmpada, saturação forte, nitidez com contorno branco.
- Verticais retas (parede, porta, janela em pé). A maioria destas fotos já está quase reta (erro < 1,5°); corrija só o que existe.
- Sem faixas (banding) em teto/parede, sem emenda visível onde algo foi removido, sem padrão repetido evidente.

## Como enxergar e medir

A ferramenta Read mostra imagens; imagens grandes são reduzidas na tela, então **para ler coordenadas use sempre `grid`** num
recorte (as etiquetas do grid estão em coordenadas do ORIGINAL):

```
python3 $B/ferramentas/fototool.py grid ORIG OUT.jpg --step 100                       # visão geral
python3 $B/ferramentas/fototool.py grid ORIG OUT.jpg --region 400,1200,1300,1800 --scale 1.4 --step 50   # detalhe
python3 $B/ferramentas/fototool.py crop IMG x0 y0 x1 y1 OUT.jpg --scale 2             # ver um trecho a 200%
python3 $B/ferramentas/fototool.py masks receita.json OUT.jpg [--region ...] [--scale ..]  # confere ONDE as operações vão agir
python3 $B/ferramentas/fototool.py run receita.json                                   # gera tudo
python3 $B/ferramentas/fototool.py diff ORIG IMG_xxxx_tratada_limpa.jpg OUT.jpg       # lista as áreas que a limpeza mudou
python3 $B/ferramentas/fototool.py stats IMG [x0 y0 x1 y1]                            # médias RGB e percentis de luminância
python3 $B/ferramentas/fototool.py vcheck IMG [overlay.jpg]                           # inclinação das verticais (graus)
python3 $B/ferramentas/fototool.py compare A.jpg B.jpg OUT.jpg [--region-frac 0,0.4,1,0.8]
```

`run` grava: a saída final; `..._limpa.jpg` (só a limpeza, na geometria e cor do original — é aqui que se confere remoção, a
100%); `..._antes_depois.jpg`; `..._info.json`.
Confira sempre a 100–200% (com `crop`) cada área que você limpou, e a foto inteira no final.

## Receita (JSON)

```json
{
  "input": "$B/originais/fotos/IMG_5537.jpg",
  "output": "$B/fotos/IMG_5537/IMG_5537_tratada.jpg",
  "cleanup": [ ...operações, aplicadas em ordem, coordenadas do original... ],
  "denoise": {"eps": 0.012, "radius": 4, "chroma_eps": 0.02, "chroma_radius": 8},
  "tone": {
    "wb": {"mode": "ref", "rect": [300, 200, 900, 500], "strength": 0.85, "temp": 0, "tint": 0},
    "ev": "auto", "auto_target": 0.62,
    "shadows": 0.35, "highlights": 0.25, "clarity": 0.0,
    "contrast": 0.12, "black": 0.0, "white": 1.0, "gamma": 1.0,
    "saturation": 1.0, "vibrance": 0.12,
    "local": [ {"poly": [[...]], "feather": 40, "ev": -0.4, "temp": -6, "sat": 0.9} ]
  },
  "upright": {"mode": "auto", "strength": 1.0},
  "crop": {"shift": [0, 0], "zoom": 1.0},
  "size": [1440, 2560],
  "sharpen": {"amount": 0.45, "sigma": 1.0, "threshold": 1.5}
}
```
Substitua `$B` pelo caminho real. Todos os blocos são opcionais (têm padrão), menos `input` e `output`. Saída sempre 1440x2560.

### `cleanup` — regiões
Toda operação aceita a região como `rect` [x0,y0,x1,y1], `poly` [[x,y],...], `ellipse` [cx,cy,rx,ry], `pts` [[x,y,raio],...]
(ou no plural `rects`/`polys`/`ellipses`), mais `dilate` (px) para engordar. Inclua SEMPRE a sombra do objeto na região.

- `{"op":"inpaint","method":"membrane", região, "sample": {região}}` — **o melhor para parede, teto e piso liso**: interpola a
  cor suavemente a partir da borda usando só os pixels de `sample` (a MESMA superfície, em volta); as outras bordas ficam
  livres. Refaz canto de parede se você preencher cada parede com seu próprio polígono e seu próprio `sample`. Sem `sample`,
  usa toda a borda. Opções: `grain` (1.0 = ruído igual ao entorno), `feather`.
- `{"op":"inpaint","method":"shiftmap", região, "context": 140}` — copia pedaços do entorno; bom para textura irregular
  (pedra portuguesa, veio de mármore, granito). Em superfície lisa com degradê deixa emenda: prefira `membrane`.
  `"exclude": {região}` impede que uma área vizinha (outro objeto) sirva de fonte.
- `{"op":"inpaint","method":"telea"|"ns", região, "radius": 5}` e `{"op":"spots","pts":[[x,y,r],...]}` — manchinhas pequenas.
- `{"op":"inpaint","method":"fsr"}` (textura fina, lento), `"biharmonic"`, `"smooth"` (plano de cor ajustado ao anel).
- `{"op":"clone", região-destino, "dx": -150, "dy": 0}` — carimbo: copia para o destino o que está em destino+(dx,dy).
  `{"op":"clone","src_quad":[[x,y]x4],"dst_quad":[[x,y]x4]}` — carimbo com perspectiva (mesma ordem de cantos; serve para
  continuar rodapé, rejunte, borda de bancada, que afinam com a distância; pode espelhar invertendo a ordem dos cantos).
  Opções: `feather` (6), `match`: "plane" (padrão, iguala cor/claridade ao entorno do destino) | "mean" | "none",
  `match_exclude` {região a ignorar ao igualar}, `blend`: "feather" | "poisson".
- `{"op":"destain", "poly": [...], "toward": [1,1], "strength": 1, "luma": 0.6, "thr0": 3, "thr1": 9, "sigma": 45}` — tira
  MANCHA DE COR (terra vermelha, encardido, esverdeado) puxando a cor para a cor limpa local da superfície, preservando
  rejunte/sombra/reflexo. `toward` = direção da cor da mancha em Lab [a,b] ([1,1] avermelhado/alaranjado; [-1,1] esverdeado/
  amarelado; omita para qualquer desvio). O polígono deve conter UMA superfície só (não misture piso com parede).

Estratégia para objeto grande encostado em canto (ex.: caixas e louças no canto da sala): 1) `membrane` em cada parede
separadamente (polígono limitado pela linha do canto e pelo topo do rodapé, `sample` = a própria parede); 2) rodapé com
`clone` + `src_quad/dst_quad` a partir de um trecho limpo do mesmo rodapé; 3) piso com `membrane`/`clone` e, se um rejunte
passa por baixo, continue o rejunte com `clone` ao longo da direção dele; 4) confira a 200%.
Objeto sobre bancada na frente de revestimento com veios: `clone` de um trecho limpo vizinho do mesmo revestimento (ou
`shiftmap`), depois refaça a borda reta da bancada com `clone` ao longo da borda.
Se um objeto não sair com qualidade (ficou borrado, emenda, padrão repetido), **é melhor deixar o objeto e relatar** do que
entregar remendo visível.

### `tone`
- `wb.mode`: "ref" (um `rect` — ou `rects` — sobre algo que é BRANCO de verdade, de preferência o teto longe da lâmpada),
  "auto" (cinza médio dos pixels claros e pouco saturados; NÃO use em área externa nem onde a parede é colorida/bege),
  "gains" [r,g,b], "none". `strength` 0..1; `temp` (+ = mais quente) e `tint` (+ = mais magenta) são ajustes finos em %.
- `ev`: "auto" (leva o percentil 90 para `auto_target`) ou número em stops (+0.5 = meio ponto mais claro).
- `shadows`/`highlights` 0..1 (abre sombra / segura alta luz, localmente, sem halo), `clarity` (−0.3..0.5).
- `contrast` (curva S, 0..0.4), `black`/`white` (níveis, ex. black 0.02), `gamma` (>1 clareia meios-tons),
  `saturation`, `vibrance`, `shoulder` (0.72; menor = segura mais as altas luzes).
- `local`: ajustes por região (com `feather`): `ev`, `temp`, `tint`, `sat`, `amount`. Ex.: escurecer janela estourada,
  esfriar o amarelado de uma luminária, clarear um vão escuro.

### `upright` (verticais)
- `{"mode":"auto"}`: detecta sozinho; se a detecção for fraca ele avisa e NÃO corrige (veja a mensagem AVISO).
- `{"mode":"lines","vlines":[[x1,y1,x2,y2],...]}`: você marca 2+ arestas que deveriam estar em pé (quina de parede, batente de
  porta, lateral de janela), bem separadas na largura da foto.
- `{"mode":"manual","roll_deg":..,"pitch_deg":..}` (pitch > 0 = câmera apontada para cima), `"none"`.
- `strength` 0..1; `roll_add`/`pitch_add` ajuste fino. A correção corta um pouco das bordas (veja `crop_keep_frac` no retorno);
  se cortar demais (< 0.85), reduza `strength`.
- `crop`: `shift` [fx, fy] desloca o recorte (fração do quadro; + = direita/baixo), `zoom` > 1 fecha o quadro (use para tirar
  da borda algo que entrou sem querer, como a folha de uma porta).

### `denoise` / `sharpen`
Padrões servem para parede lisa. Em foto com muita textura fina (pedra, granito, grama) reduza `denoise.eps` para ~0.006.
`sharpen.amount` 0.3–0.6; se aparecer contorno claro em aresta, reduza.

## Conferência antes de entregar (faça de verdade)
1. Foto final inteira (Read) + `..._antes_depois.jpg`.
2. `crop --scale 2` em cada região limpa, na `..._limpa.jpg` e na final.
3. `stats` no teto/parede branca da final: R≈G≈B? luminância na faixa?
4. `vcheck` na final: inclinações perto de 0.
5. `diff` do original contra a `..._limpa.jpg`: só mudou o que você quis mudar?
