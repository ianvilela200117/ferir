# Tratamento de vídeos imobiliários — guia de trabalho

Pasta base: a pasta de trabalho do imóvel, que contém `ferramentas/`, `originais/fotos/` e `originais/videos/` (chame de `$B`).
Ferramentas: `python3 $B/ferramentas/videotool.py` e `python3 $B/ferramentas/fototool.py` (NÃO edite esses arquivos: outros
agentes usam ao mesmo tempo; se precisar de algo a mais, escreva um script seu na pasta do vídeo importando-os).
Originais: `$B/originais/videos/IMG_xxxx.mov` — iPhone, 4K, HEVC 10 bits **HDR (HLG)**, 30 qps, 4 a 6 s. Nunca altere os originais.
Pasta de cada vídeo: `$B/videos/IMG_xxxx/` — `job.json`, saída `IMG_xxxx_tratado.mp4` (4K) e `IMG_xxxx_tratado_1080.mp4`.
Não há IA generativa. Leia também, em `$B/ferramentas/LEIAME_FOTOS.md`, as seções **"Regra de honestidade"**, **"Aparência que
queremos"**, **"`cleanup` — regiões"** e **"`tone`"**: valem igual para vídeo (a cor do vídeo usa os mesmos parâmetros de
`tone`, menos `shadows`/`highlights`/`clarity`/`local`, que não existem em vídeo).

## O que o tratamento faz
1. **HDR → padrão (SDR, BT.709, H.264)**: o original em HDR aparece lavado ou estourado em muitos celulares, no WhatsApp e nos
   anúncios; a saída é H.264 8 bits que toca igual em todo lugar.
2. **Cor e luz** (`grade`): branco neutro, claro sem estourar, contraste e cor naturais — coerente com as fotos do mesmo imóvel.
3. **Limpeza** (`patch`): tirar objeto passageiro com remendo rastreado (só o que ficar invisível em TODOS os quadros).
4. **Estabilização** (`stabilize`): só se a medição mostrar tremida de verdade. Medido nos originais: todos entre 0,025% e 0,06%
   da largura (já lisos, o iPhone estabilizou). Estabilizar custa corte de quadro e um pouco de nitidez: **padrão desligado**;
   ligue apenas se `jitter` passar de ~0,08% da largura ou se você VIR tremida, e confirme que melhorou.
5. **Ruído e nitidez** leves (`denoise`, `sharpen`), corte de começo/fim (`trim`) se houver tranco, e exportação.

## Comandos
```
python3 $B/ferramentas/videotool.py probe VIDEO
python3 $B/ferramentas/videotool.py sheet VIDEO OUT.jpg --fps 3 --height 640     # folha de contato com o tempo
python3 $B/ferramentas/videotool.py frame VIDEO OUT.png --time 1.5              # quadro cheio (já em SDR); ou --index N
python3 $B/ferramentas/videotool.py jitter VIDEO                                # tremida (original e final)
python3 $B/ferramentas/videotool.py preview job.json OUT.jpg --times 0.5,2,3.5  # antes/depois da COR, rápido (sem renderizar)
python3 $B/ferramentas/videotool.py render job.json --stage inter               # só o intermediário (cor + estabilização)
python3 $B/ferramentas/videotool.py patchpreview job.json OUT.jpg               # limpeza no quadro de referência (antes/depois)
python3 $B/ferramentas/videotool.py render job.json [--reuse-inter]             # render final (1 a 3 min)
python3 $B/ferramentas/videotool.py compare ORIGINAL FINAL OUT.jpg --times 0.5,2,3.5
python3 $B/ferramentas/fototool.py grid QUADRO.png OUT.jpg --region x0,y0,x1,y1 --scale 1.4 --step 100   # ler coordenadas
python3 $B/ferramentas/fototool.py crop QUADRO.png x0 y0 x1 y1 OUT.jpg --scale 2                        # ver a 200%
python3 $B/ferramentas/fototool.py stats QUADRO.png [x0 y0 x1 y1]                                       # medir branco
```
Quadros de vídeo vertical têm 2160x3840; a ferramenta Read reduz na tela, então para ler coordenadas use `grid` em recortes.

## job.json
```json
{
  "input": "$B/originais/videos/IMG_5550.mov",
  "outdir": "$B/videos/IMG_5550",
  "trim": {"start": 0.0, "end": null},
  "sdr": {"npl": 100, "tonemap": "hable"},
  "grade": {"wb": {"mode": "ref", "time": 1.0, "rect": [x0, y0, x1, y1], "strength": 0.7},
            "ev": 0.0, "contrast": 0.10, "gamma": 1.0, "black": 0.0, "white": 1.0, "saturation": 1.0, "vibrance": 0.10},
  "denoise": "none",
  "stabilize": {"enable": false, "shakiness": 6, "smoothing": 12, "optzoom": 1},
  "patch": null,
  "sharpen": 0.3,
  "encode": {"crf": 18, "preset": "slow", "max_mb": 27},
  "also_1080": true
}
```
- `sdr`: `npl` maior escurece (100 é o ponto de partida; teste 100–200 olhando `preview`); `tonemap`: hable (suave), mobius,
  reinhard, clip. Escolha o que deixa os brancos limpos sem estourar e sem acinzentar.
- `grade.wb`: "none", "auto", "gains" [r,g,b] ou "ref" (retângulo sobre algo BRANCO de verdade num quadro em `time`; coordenadas
  do quadro cheio). A luz muda ao longo do movimento da câmera: confira a cor em vários tempos, não só em um.
- `grade.ev`: número em stops, ou "auto". `gamma` > 1 clareia meios-tons.
- `denoise`: "none" | "light" | "medium" (o iPhone já limpa bastante; só use se vir ruído a 200% em área lisa).
- `sharpen`: 0–0.5 (nitidez adaptativa; se aparecer contorno claro em aresta, reduza).
- `encode.max_mb`: o arquivo 4K tem que ficar abaixo de 30 MB (o padrão 27 já limita a taxa conforme a duração).
- `trim`: segundos. Use para tirar tranco no começo/fim ou algo que entra no quadro no finalzinho. Não corte mais que ~0,6 s
  de cada ponta sem necessidade.
- Borrão de movimento (câmera girando rápido) não tem conserto: não tente "afiar" isso.

### `patch` — tirar objeto do vídeo (remendo rastreado)
```json
"patch": {"ref_time": 0.5, "patches": [
  {"name": "pecinhas do nicho", "mode": "plate", "ref_time": 0.5,
   "track": {"rect": [120, 2150, 1080, 2760]},
   "cleanup": [{"op": "clone", "poly": [[258,2478],[470,2462],[470,2562],[258,2585]], "dx": 205, "dy": -22, "feather": 8}],
   "feather": 6}
]}
```
Como funciona: no quadro de referência (`ref_time`, do INTERMEDIÁRIO `inter.mkv`) você limpa a área com as mesmas operações
de `cleanup` das fotos; a ferramenta segue a superfície (`track` = região PLANA em volta do objeto, com textura, no quadro de
referência) quadro a quadro e cola a área limpa no lugar certo, igualando a luz. Só serve para objeto sobre superfície
aproximadamente plana (parede, piso, bancada, fundo de nicho).
- `mode: "plate"` (padrão): remendo fixo rastreado. `mode: "per_frame"` com `"ops": [...]`: reaplica operações a cada quadro
  com a região acompanhando o plano (use para `destain` de terra no piso: `"track"` = o piso, polígonos no quadro de referência).
- Opções: `frames` [a, b] limita os quadros; `grow`, `pad`, `feather`, `grain`, `"ecc": false` desliga o alinhamento fino.
Passo a passo: 1) `render --stage inter`; 2) `frame inter.mkv ref.png --time T` e `grid` para achar coordenadas (escolha um T
em que o objeto aparece inteiro e nítido); 3) escreva o `patch`; 4) `patchpreview` até a limpeza do quadro de referência ficar
perfeita a 200%; 5) `render --reuse-inter`; 6) veja `remendo_<nome>.jpg` (antes/depois em vários quadros) e extraia quadros do
final em vários tempos, principalmente perto de quando o objeto entra/sai do quadro e no fim do trecho rastreado (a ferramenta
imprime "rastreado nos quadros (a, b)"). **Se em algum quadro o objeto reaparece, o remendo escorrega, pisca ou fica visível,
ajuste; se não resolver, tire o remendo (objeto fica) e relate.** Um remendo ruim em vídeo é pior que o objeto.
(Já testado no IMG_5550: as duas pecinhas brancas do nicho de baixo saem bem com o exemplo acima — as coordenadas mudam em
cada vídeo e em cada tempo, meça de novo.)

## Conferência antes de entregar (faça de verdade)
1. `probe` do final: 2160x3840 (ou 3840x2160), ~30 qps, duração esperada, H.264, **menos de 30 MB**; versão 1080 existe.
2. `compare` original × final em 3–5 tempos; olhe também quadros cheios do final e recortes a 200% (parede branca, arestas).
3. `stats` num trecho branco em 2–3 tempos: branco neutro? nada estourado que não estava?
4. `jitter` do final (não pode piorar em relação ao original).
5. Se houve remendo: a folha `remendo_*.jpg` e quadros nas pontas do trecho rastreado.
