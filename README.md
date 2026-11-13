# Modern Galeria — LIV Stay Residence

Galeria de imagens/plantas/vídeos para injeção via script no 3DVista, hospedada no AWS S3.

**Projeto:** LIV Stay Residence — Av. Mackenzie, 730 · Alphaville · Barueri/SP
**Tema:** `#12100B` (primária) · `#A27560` (secundária) · `#FFFFFF` (terciária)
**Fonte dos nomes:** `assets/BOOK_LIV_12_02_2026.pdf` (ver [NOMENCLATURA.md](NOMENCLATURA.md))

---

## URLs de produção

| Arquivo | URL |
|---------|-----|
| Galeria | `https://skylineip.s3.sa-east-1.amazonaws.com/Tour+Virtual/rsf/liv-stay-residence/ferramentas/index.html` |
| Vídeos  | `…/liv-stay-residence/ferramentas/video-gallery.html` |
| 360°    | `…/liv-stay-residence/ferramentas/galeria-360.html` |
| Diferenciais | `…/liv-stay-residence/ferramentas/diferenciais.html` |
| Obras   | `…/liv-stay-residence/ferramentas/obras.html` |
| Script  | `…/liv-stay-residence/ferramentas/inject.js` |

**S3 path:** `s3://skylineip/Tour Virtual/rsf/liv-stay-residence/ferramentas/`

---

## Estrutura de arquivos

```
├── index.html              ← galeria de imagens + plantas (auto-suficiente)
├── video-gallery.html      ← galeria de vídeos (aguarda assets/VIDEO/videoplayback.mp4)
├── galeria-360.html        ← panoramas 360° (aguarda panoramas; mostra aviso "em breve")
├── diferenciais.html       ← conceito, localização, lazer, plantas e informações legais (do book)
├── obras.html              ← andamento da obra (aguarda dados; mostra aviso)
├── inject.js               ← loader leve para injeção no 3DVista
├── deploy.ps1              ← deploy para o S3 (Windows; sync)
├── generate_thumbs.ps1     ← gerador de thumbnails/large (Windows/GDI+, sem deps)
├── generate_thumbs.py      ← idem, multiplataforma (Pillow)
├── NOMENCLATURA.md         ← mapa dos nomes originais → atuais
└── assets/
    ├── logo.png            ← logo LIV (rosé, fundo transparente)
    ├── fachada/  externas/  internas/  salao-comercial/  voo/   ← renders (JPG)
    ├── implantacao/  masterplan/  pavimentos/                   ← implantações e plantas de pavimento
    ├── plantas/<tipologia>/   ← planta (.jpg + .tif original), living e corte
    ├── decorado/35m2, 59m2/   ← plantas e livings decorados
    ├── thumbs/             ← gerado (900 px)  — grade
    ├── large/              ← gerado (2560 px) — lightbox
    └── lib/pannellum/      ← Pannellum (visualizador 360°)
```

> **Caminhos:** o S3 é case-sensitive. Todas as pastas e arquivos estão em **minúsculas, sem acento e sem espaço** — mantenha assim.
> **Novo conteúdo:** coloque o JPG na pasta certa, rode `./generate_thumbs.ps1`, acrescente uma linha em `index.html` (ver abaixo) e rode `./deploy.ps1`.
> **Plantas em TIFF:** o navegador não exibe `.tif`. Converta para `.jpg` ao lado (`ffmpeg -i planta.tif -q:v 2 planta.jpg`). Os `.tif` ficam fora do git e do S3.

---

## Categorias e submenus

Definidos em `GALLERY_CONFIG.categories` (`index.html`). Os itens são cadastrados com helpers curtos:

```js
add('lazer', 'lz-piscinas', 'Pool', 'externas/pool.jpg');                 // render
plant('pl-32', 'Planta 32 m² – Final 01', 'plantas/32m2-final-01/planta-32m2-final-01.jpg', '32,41 m² privativos · 01 vaga');  // planta
render('pl-32', 'Living 32 m²', 'plantas/32m2-final-01/living-32m2-final-01.jpg', 'Final 01');  // render dentro de Plantas
```

### Modo `imagens`

| Categoria | Submenus |
|-----------|----------|
| Fachada e Chegada | — |
| Lazer | Piscinas e Spa · Convivência · Esportes |
| Áreas Comuns | Social · Coworking · Serviços |
| Rooftop | — |

### Modo `plantas`

Os submenus viram o filtro principal: **Implantação** · **Pavimentos** · **32 m²** · **35 m²** · **59 m²** · **Duplex 59 m²** · **Duplex 64 m²** · **Duplex 112 m²** · **Decorados**.

No modo `all` (sem `?mode=`) as plantas aparecem como categoria "Plantas" com os mesmos submenus.

Um item pode ter `notice: '…'` para exibir um aviso específico no lightbox (usado no Salão Comercial Multiuso, conforme o book).

---

## Thumbnails

Todo item usa `thumb` leve (**900 px, JPEG q82**) na grade e `large` (**2560 px, q88**) no lightbox — ambos derivados automaticamente do caminho de `src`.

```powershell
./generate_thumbs.ps1          # só o que falta / desatualizado
./generate_thumbs.ps1 -Force   # regenera todos
```

> Alternativa multiplataforma: `python generate_thumbs.py` (requer Python + Pillow).

---

## Deploy AWS S3

> Requer **AWS CLI** instalado e credenciais configuradas (`aws configure`, região `sa-east-1`).

```powershell
./deploy.ps1             # sync completo + cache-control no HTML/JS
./deploy.ps1 -QuickHtml  # só index.html e inject.js
```

O sync exclui `.git`, `*.md`, `*.ps1`, `*.py`, `*.pdf`, `*.tif`, `Thumbs.db`. O `cache-control: no-cache` no HTML/JS garante que o 3DVista nunca sirva versão antiga.

---

## Integração 3DVista

### Passo 1 — Loader (JavaScript global do projeto)

```js
(function(){
  var s = document.createElement('script');
  s.src = 'https://skylineip.s3.sa-east-1.amazonaws.com/Tour+Virtual/rsf/liv-stay-residence/ferramentas/inject.js?v=' + Date.now();
  document.head.appendChild(s);
})();
```

### Passo 2 — Acionar nos hotspots/botões

```js
GaleriaImagens(1);     // abre a galeria de imagens      (0 fecha)
GaleriaPlantas(1);     // abre a galeria de plantas      (0 fecha)
AbrirGaleriaVideos(1); // abre a galeria de vídeos       (0 fecha)
AbrirDiferenciais(1);  // abre a ficha de diferenciais   (0 fecha)
Galeria360(1);         // abre a galeria 360°            (0 fecha)
AbrirObras(1);         // abre o andamento da obra       (0 fecha)
```

---

## Pendências de conteúdo (não vieram no material recebido)

| Página | O que falta | Estado atual |
|--------|-------------|--------------|
| `video-gallery.html` | vídeo em `assets/VIDEO/videoplayback.mp4` (gitignored; vai direto ao S3) | player vazio |
| `galeria-360.html` | panoramas 4096×2048 em `assets/360/web/*.jpg` + miniaturas em `assets/thumbs/360/`; preencher `SCENES` no HTML | mostra "em breve" |
| `obras.html` | dados de avanço físico: preencher `DATA` (`obras`, `evolucao`, `atividades`; formato no próprio HTML) | mostra "ainda não divulgados" |
| `index.html` | planta/implantação do **2º subsolo** e finais 35,31 m² (06/07) — constam no book, mas não há arquivo | — |

### Galeria 360° — como configurar quando os panoramas chegarem

```bash
for f in assets/360/*.png; do b=$(basename "$f" .png)
  ffmpeg -y -i "$f" -q:v 3 "assets/360/web/$b.jpg"
  ffmpeg -y -i "$f" -vf scale=480:-1 -q:v 4 "assets/thumbs/360/$b.jpg"
done
```

Edite `SCENES` (`{ id:'s01', title:'…', file:'scene-01' }`). Para posicionar as setas, abra `galeria-360.html?edit=1`, clique no ponto desejado, escolha o destino e **Adicionar seta**; ao final, **Copiar configuração** e cole em `const LINKS = {…}`.

### Andamento da obra

Painel de progresso físico: avanço acumulado, avanço no mês, real × tendência, % por atividade e gráfico dos últimos 9 meses. Preencha `DATA` e `GERADO_EM` no `<script>` de `obras.html` a cada medição; a foto usada é `assets/large/fachada/fachada.jpg`.

---

## Cores e tipografia

| Token CSS | Valor | Papel |
|-----------|-------|-------|
| `--bg` | `#12100B` | **Primária** — fundo |
| `--surface` / `--surface-2` | `#1C1913` / `#26221A` | Superfícies de card (primária +luz) |
| `--accent` | `#A27560` | **Secundária** — destaque, estado ativo, bordas, ícones |
| `--dark` (texto) | `#FFFFFF` | **Terciária** — texto e ícones |
| `--accent-ink` | `#12100B` | Texto sobre fundo `--accent` (contraste ≈ 4,8:1; branco sobre `#A27560` dá ≈ 4,0:1) |
| Fonte títulos | Cormorant Garamond | — |
| Fonte UI | Inter | — |

> Plantas técnicas têm fundo preto no próprio arquivo; o card de planta usa `#000` para não aparecer moldura.
