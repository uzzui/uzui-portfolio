# novak · osciloscópio — página

Página única (HTML estático) que explica o osciloscópio feito para o **NVK Dub EP**:
amostragem, as leituras sweep, x–y e 3D, a separação em graves/médios/agudos,
a aproximação linear, a quantização, as formas de preenchimento e uma galeria de
estados congelados. Por [uzui](https://www.instagram.com/uzui__/).

O código do osciloscópio está no repositório `novak-osciloscopio`; as imagens em
`img/` e os vídeos em `vid/` (sem áudio) foram gerados com ele.

## Ver localmente

```sh
python3 -m http.server 8080
# abrir http://localhost:8080
```

Também abre direto pelo arquivo (`index.html`). Não há etapa de build: é HTML,
CSS e um pouco de JavaScript num arquivo só; a única coisa externa é a fonte
Archivo, do Google Fonts.

## Estrutura

- `index.html` — a página inteira
- `img/` — figuras (WebP)
- `vid/` — `hero.mp4` e `bandas.mp4`, sem áudio
- `dados/` — metadados das figuras e da galeria (de onde veio cada imagem); a página não os lê

## Publicar

Qualquer hospedagem de arquivos estáticos serve (GitHub Pages, Netlify, Cloudflare
Pages…): é só servir a pasta raiz.
