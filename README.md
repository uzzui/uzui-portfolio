# uzui — portfólio

Site estático (HTML, CSS e um pouco de JavaScript, sem build). A página inicial
lista os projetos; cada projeto tem a própria pasta em `projetos/`.

```
index.html                 início: apresentação, projetos, sobre
projetos/
  osciloscopio/            01 · Osciloscópio — o esqueleto linear do som
    index.html             a página do projeto
    img/  vid/             figuras (WebP) e vídeos sem áudio
    build/                 scripts que geram img/ e vid/
    dados/                 de onde veio cada imagem (a página não usa)
```

## Ver localmente

```sh
python3 -m http.server 8080   # e abrir http://localhost:8080
```

## Acrescentar um projeto

1. Criar `projetos/<nome>/index.html` (com as imagens dentro da própria pasta).
2. No `index.html` do início, copiar o bloco `<a class="project">` do Osciloscópio
   e trocar o link, a imagem, o vídeo (opcional, toca ao passar o mouse), o número,
   o título, o ano, a frase e as técnicas.
3. Na página do projeto, deixar um link `../../` de volta ao início.

## Osciloscópio: gerar as imagens de novo

Os scripts usam o `oscilo_core` do repositório `novak-osciloscopio`, esperado na
pasta ao lado deste repositório (ou no caminho em `OSCILO_ROOT`):

```sh
cd projetos/osciloscopio/build
../../../../novak-osciloscopio/.venv/bin/python gerar.py modos quant formas exemplos hero bandas
```

## Publicar

Qualquer hospedagem de arquivos estáticos (GitHub Pages, Netlify, Cloudflare Pages):
servir a pasta raiz.
