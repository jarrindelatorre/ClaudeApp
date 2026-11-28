"""Genera votacion-graduacion/index.html con las fotos incrustadas.
Uso: python3 desarrollo-votacion/construir.py"""
import base64, io, json, pathlib
from PIL import Image
aqui = pathlib.Path(__file__).parent
img = {}
for k in ('lc', 'sw', 'lg', 'vv'):
    img[k] = []
    fotos = sorted((aqui / 'fotos').glob(f'{k}[0-9]*.jpg'), key=lambda f: int(f.stem[len(k):]))
    for f in fotos:
        im = Image.open(f).convert('RGB')
        im.thumbnail((680, 476))
        b = io.BytesIO(); im.save(b, 'JPEG', quality=62, optimize=True, progressive=True)
        img[k].append('data:image/jpeg;base64,' + base64.b64encode(b.getvalue()).decode())
html = (aqui / 'plantilla.html').read_text(encoding='utf-8').replace('__IMAGES__', json.dumps(img))
out = aqui.parent / 'votacion-graduacion' / 'index.html'
out.write_text(html, encoding='utf-8')
print(out, round(len(html) / 1024), 'KB')
