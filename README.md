# Galeria — Beyond Residence

Galeria de imagens, plantas, vídeo, diferenciais e andamento de obra para injeção no 3DVista, hospedada no AWS S3.

- **Repositório:** https://github.com/LuizUltratour/rsf-beyond
- **S3:** `s3://skylineip/Tour Virtual/rsf/galeria-beyond/`
- **Base pública:** `https://skylineip.s3.sa-east-1.amazonaws.com/Tour+Virtual/rsf/galeria-beyond/`
- **Tema:** `#4C4A49` e branco, fundo `assets/bg.png`, botões `assets/{close,voltar,proximo}-{normal,pressed}.png`

## Estrutura

```
index.html            galeria de imagens e plantas (?mode=imagens | plantas)
video-gallery.html    vídeo (assets/VIDEO/videoplayback.mp4)
galeria-360.html      360° (aguarda panoramas)
diferenciais.html     conceito, localização, lazer, plantas e informações legais (do book)
obras.html            andamento da obra (preencher DATA e GERADO_EM a cada medição)
inject.js             loader para o 3DVista
assets/
  FACHADA E VOO/  EXTERNAS/  INTERNAS/  LIVING/  MASTERPLAN/  PLANTAS/  VIDEO/
  thumbs/   gerado (900 px)   — grade
  large/    gerado (2560 px)  — lightbox
```

O S3 diferencia maiúsculas e minúsculas: os caminhos no código precisam ser idênticos aos nomes das pastas e arquivos. Imagens e vídeo não vão para o Git (só `assets/logo.png`); ficam no S3.

## Adicionar imagem

1. Coloque o JPG na pasta correspondente em `assets/`.
2. Rode `./generate_thumbs.ps1`.
3. Acrescente uma linha em `index.html`:

```js
add('lazer', 'lz-piscinas', 'Título', 'EXTERNAS/arquivo.jpg');      // render
plant('pl-43', 'Título', 'PLANTAS/arquivo.jpg', 'Subtítulo');       // planta
render('pl-43', 'Título', 'LIVING/arquivo.jpg', 'Subtítulo');       // render dentro de Plantas
```

4. Rode `./deploy.ps1` (`-QuickHtml` atualiza só `index.html` e `inject.js`). O deploy não apaga arquivos já publicados.

## 3DVista

```js
(function(){
  var s = document.createElement('script');
  s.src = 'https://skylineip.s3.sa-east-1.amazonaws.com/Tour+Virtual/rsf/galeria-beyond/inject.js?v=' + Date.now();
  document.head.appendChild(s);
})();
```

Chamadas: `GaleriaImagens(1)`, `GaleriaPlantas(1)`, `AbrirGaleriaVideos(1)`, `AbrirDiferenciais(1)`, `Galeria360(1)`, `AbrirObras(1)` (use `0` para fechar).

## Pendências

- Panoramas 360° (`assets/360/web/` e `assets/thumbs/360/`).
- Planta tipo Bloco B 75,20 m² sem sala ampliada: não está em `assets/PLANTAS/`.
