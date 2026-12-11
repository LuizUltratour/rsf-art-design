# Galeria — DUO Stay Residence

Galeria de imagens, plantas, vídeo, diferenciais e andamento de obra para injeção no 3DVista, hospedada no AWS S3.

- **Repositório:** https://github.com/LuizUltratour/rsf-duo
- **S3:** `s3://skylineip/Tour Virtual/rsf/galeria-duo/`
- **Base pública:** `https://skylineip.s3.sa-east-1.amazonaws.com/Tour+Virtual/rsf/galeria-duo/`
- **Tema:** azul-marinho com gradiente neon, fundo `assets/bg.png`, botões `assets/{close,voltar,proximo}-{normal,pressed}.png`

## Estrutura

```
index.html            galeria de imagens e plantas (?mode=imagens | plantas)
video-gallery.html    vídeo (assets/VIDEO/videoplayback.mp4)
galeria-360.html      360° (aguarda panoramas)
diferenciais.html     conceito, localização, lazer, plantas e informações legais (do book)
obras.html            andamento da obra (preencher DATA e GERADO_EM a cada medição)
inject.js             loader para o 3DVista
assets/
  EXTERNAS/  INTERNAS/  FACHADA E PORTARIA/  IMPLANTAÇÃO/  MASTERPLAN/  PLANTAS E LIVINGS/  VIDEO/   originais
  thumbs/   gerado (900 px)   — grade
  large/    gerado (2560 px)  — lightbox
```

O S3 diferencia maiúsculas e minúsculas: os caminhos no código precisam ser idênticos aos nomes das pastas e arquivos. Imagens e vídeo não vão para o Git (só `assets/logo.png`); ficam no S3.

## Adicionar imagem

1. Coloque o original em `assets/` (EXTERNAS, INTERNAS, FACHADA E PORTARIA, IMPLANTAÇÃO, MASTERPLAN ou PLANTAS E LIVINGS).
2. Rode `./generate_thumbs.ps1`. Ele grava em `thumbs/` e `large/` nas pastas padrão (FACHADA E VOO, EXTERNAS, INTERNAS, LIVING, MASTERPLAN, PLANTAS). Subpastas `ANTERIORES` são ignoradas.
3. Acrescente uma linha em `index.html` usando o caminho padrão:

```js
add('lazer', 'lz-piscinas', 'Título', 'EXTERNAS/arquivo.jpg');
plant('pl-31', 'Título', 'PLANTAS/arquivo.jpg');       // planta humanizada
render('pl-31', 'Título', 'LIVING/arquivo.jpg', '31 m²'); // perspectiva, no mesmo submenu
```

4. Rode `./deploy.ps1` (`-QuickHtml` atualiza só `index.html` e `inject.js`). O deploy não apaga arquivos já publicados.

## 3DVista

```js
(function(){
  var s = document.createElement('script');
  s.src = 'https://skylineip.s3.sa-east-1.amazonaws.com/Tour+Virtual/rsf/galeria-duo/inject.js?v=' + Date.now();
  document.head.appendChild(s);
})();
```

Chamadas: `GaleriaImagens(1)`, `GaleriaPlantas(1)`, `AbrirGaleriaVideos(1)`, `AbrirDiferenciais(1)`, `Galeria360(1)`, `AbrirObras(1)` (use `0` para fechar).

## Pendências

- Panoramas 360° (`assets/360/web/` e `assets/thumbs/360/`).
- Andamento da obra: sem medições do DUO (`obras.html` mostra aviso).
- Diferenciais: faltam localização, conceito e informações legais (incorporadora, registro, site).
- Masterplan: o original tem "SUBSTITUIR" no nome.
