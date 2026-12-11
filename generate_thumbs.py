"""
Alternativa multiplataforma ao generate_thumbs.ps1 (requer Python 3 + Pillow).

Espelha assets/ em dois destinos, sempre .jpg e com o mesmo caminho/caixa da origem:
    assets/thumbs/  -> grade da galeria   (máx. 900 px,  JPEG q82)
    assets/large/   -> lightbox           (máx. 2560 px, JPEG q88)

Ignora thumbs/, large/, video/, 360/, lib/, PDFs, TIFFs e arquivos de ícone/logo.
(Plantas em .tif: gere antes o .jpg correspondente — ex.: ffmpeg -i x.tif -q:v 2 x.jpg)

Uso:
    python generate_thumbs.py            # só o que falta / está desatualizado
    python generate_thumbs.py --force    # regenera tudo
"""
from PIL import Image
import os
import re
import sys

BASE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(BASE, 'assets')
TARGETS = [
    (os.path.join(ASSETS, 'thumbs'), 900, 82),
    (os.path.join(ASSETS, 'large'), 2560, 88),
]
SKIP_DIRS = {'thumbs', 'large', 'video', 'videos', '360', 'lib', 'obras'}
SKIP_NAME = re.compile(r'^(bg|close|logo|voltar|proximo)', re.I)
FORCE = '--force' in sys.argv

# Arquivos grandes (planta 6000 px etc.) não devem acionar o limite de segurança do Pillow
Image.MAX_IMAGE_PIXELS = None

made = skipped = 0
for root, dirs, files in os.walk(ASSETS):
    dirs[:] = [d for d in dirs if d.lower() not in SKIP_DIRS]
    for name in files:
        if not re.search(r'\.(jpe?g|png)$', name, re.I) or SKIP_NAME.match(name):
            continue
        src = os.path.join(root, name)
        rel = os.path.splitext(os.path.relpath(src, ASSETS))[0] + '.jpg'
        for dest_root, max_px, quality in TARGETS:
            dest = os.path.join(dest_root, rel)
            if not FORCE and os.path.exists(dest) and os.path.getmtime(dest) >= os.path.getmtime(src):
                skipped += 1
                continue
            os.makedirs(os.path.dirname(dest), exist_ok=True)
            with Image.open(src) as im:
                im.load()
                # achata sobre branco (seguro para PNG com transparência)
                if im.mode in ('RGBA', 'LA') or (im.mode == 'P' and 'transparency' in im.info):
                    im = im.convert('RGBA')
                    bg = Image.new('RGB', im.size, (255, 255, 255))
                    bg.paste(im, mask=im.split()[-1])
                    im = bg
                else:
                    im = im.convert('RGB')
                im.thumbnail((max_px, max_px), Image.LANCZOS)  # nunca amplia
                im.save(dest, 'JPEG', quality=quality, optimize=True)
            made += 1
            print(f'  {os.path.relpath(dest, ASSETS)}')

print(f'Gerados: {made} | Pulados: {skipped}')
