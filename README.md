# Galeria — Square Design Residence

Galeria de imagens, plantas, vídeo, diferenciais e andamento de obra para injeção no 3DVista, hospedada no AWS S3.

- **Repositório:** https://github.com/LuizUltratour/rsf-square
- **S3:** `s3://skylineip/Tour Virtual/rsf/galeria-square/`
- **Base pública:** `https://skylineip.s3.sa-east-1.amazonaws.com/Tour+Virtual/rsf/galeria-square/`
- **Tema:** grafite (`#161819`) e branco, fundo `assets/bg.png`, logo `assets/logo.png`, botões `assets/{close,voltar,proximo}-{normal,pressed}.png`

## Estrutura

```
index.html            galeria de imagens e plantas (?mode=imagens | plantas)
video-gallery.html    vídeo (assets/VIDEO/videoplayback.mp4)
galeria-360.html      360° (aguarda panoramas)
diferenciais.html     lazer, serviços e metragens
obras.html            andamento da obra (atualizar DATA e GERADO_EM a cada medição)
inject.js             loader para o 3DVista
assets/
  EXTERNAS/  INTERNAS/  LIVINGS/  MASTERPLAN/  PLANTAS/  VIDEO/  obras/   originais (A4/ = versões menores)
  thumbs/   gerado (900 px)   — grade
  large/    gerado (2560 px)  — lightbox
```

O S3 diferencia maiúsculas e minúsculas: os caminhos no código precisam ser idênticos aos nomes das pastas e arquivos. Imagens e vídeo não vão para o Git (só `assets/logo.png`); ficam no S3.

## Plantas

Submenus: Implantação · 94 m² Final 3 · 94 m² Final 6 · 118 m² · 121 m² · Decorados. Em cada metragem: planta humanizada, perspectiva (living do decorado, quando existe: 94 e 121) e planta ampliada.

## Adicionar imagem

1. Coloque o original em `assets/` (EXTERNAS, INTERNAS, LIVINGS, MASTERPLAN ou PLANTAS).
2. Rode `./generate_thumbs.ps1`. Ele grava em `thumbs/` e `large/` (LIVINGS vira LIVING; PLANTAS/IMPLANTAÇÕES e TIPOS_DECORADOS viram PLANTAS). Pastas `A4` são ignoradas, exceto `Decorado_01_A4`.
3. Acrescente uma linha em `index.html`:

```js
add('lazer', 'lz-piscinas', 'Título', 'EXTERNAS/arquivo.jpg');
plant('pl-88', 'Título', 'PLANTAS/arquivo.jpg');       // planta humanizada
render('pl-88', 'Título', 'LIVING/arquivo.jpg', '88 m²'); // perspectiva, no mesmo submenu
```

4. Rode `./deploy.ps1` (`-QuickHtml` atualiza só `index.html` e `inject.js`). O deploy não apaga arquivos já publicados.

## 3DVista

```js
(function(){
  var s = document.createElement('script');
  s.src = 'https://skylineip.s3.sa-east-1.amazonaws.com/Tour+Virtual/rsf/galeria-square/inject.js?v=' + Date.now();
  document.head.appendChild(s);
})();
```

Chamadas: `GaleriaImagens(1)`, `GaleriaPlantas(1)`, `AbrirGaleriaVideos(1)`, `AbrirDiferenciais(1)`, `Galeria360(1)`, `AbrirObras(1)` (use `0` para fechar).

## Pendências

- Panoramas 360° (`assets/360/web/` e `assets/thumbs/360/`).
- Andamento da obra: sem medição do Square ainda (`DATA` vazio em `obras.html`).
- Masterplan: sem arquivo em `assets/` (item removido de Implantação).
