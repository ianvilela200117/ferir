# Ferramentas de tratamento de fotos e vídeos de imóvel

Ferramentas usadas para melhorar fotos e vídeos de imóvel e tirar imperfeições passageiras
(caixas, sujeira de obra, etiquetas, terra no piso), sem inventar nem esconder nada permanente do imóvel.
Só processamento clássico de imagem (OpenCV, SciPy, ffmpeg); nenhum modelo de IA baixado.

Nenhuma foto ou vídeo de imóvel fica neste repositório (ele é público).

## Arquivos
- `fototool.py`: trata uma foto a partir de uma receita JSON (limpeza, cor e luz, verticais, nitidez) e gera antes/depois.
  `python3 fototool.py run receita.json` · outros comandos: `masks`, `grid`, `crop`, `compare`, `vcheck`, `diff`, `stats`.
- `videotool.py`: converte o vídeo HDR do iPhone para o padrão comum, aplica a mesma cor das fotos, remove objetos
  com remendo que acompanha a câmera e exporta em 4K e 1080 abaixo de 30 MB.
  `python3 videotool.py render job.json` · outros: `probe`, `sheet`, `frame`, `jitter`, `preview`, `patchpreview`, `compare`.
- `entrega.py`: monta a pasta de entrega e as folhas de conferência. `python3 entrega.py montar <destino>`.
- `LEIAME_FOTOS.md` e `LEIAME_VIDEOS.md`: o passo a passo, a regra de honestidade e o formato das receitas.

## Pasta de trabalho esperada
```
<pasta>/ferramentas/   (estes arquivos)
<pasta>/originais/fotos/*.jpg   <pasta>/originais/videos/*.mov
<pasta>/fotos/<nome>/receita.json   <pasta>/videos/<nome>/job.json
```

## Onde salvar o resultado (regra do corretor)
O tratado de cada imóvel vai numa pasta `melhorados` **dentro da pasta dos originais desse imóvel**,
nunca numa pasta `melhorados` separada:
```
D:\videos\originais\<imovel>\              (originais: não mexer)
D:\videos\originais\<imovel>\melhorados\   fotos\  antes_depois\  videos_4k\  videos_1080\
```
Exemplo: `D:\videos\originais\ataides\melhorados\`. Não sobrescrever o que já existir lá sem perguntar.

## Dependências
Python 3 com `numpy`, `opencv-contrib-python-headless`, `scipy`, `scikit-image`, `Pillow`; `ffmpeg` com `zscale`, `tonemap`, `lut3d`, `libx264`.
