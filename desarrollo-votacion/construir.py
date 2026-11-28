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
det = json.loads((aqui / 'comparativo.json').read_text(encoding='utf-8'))
ids = {'swissotel', 'laguardia', 'candelaria', 'villavieja'}
nombres = set()
for sec in det['secciones']:
    for etiqueta, celdas in sec['filas']:
        assert set(celdas) == ids, f'Fila incompleta: {etiqueta}'
        assert all(c[0] in 'ynui' and len(c) == 2 for c in celdas.values()), f'Estado inválido: {etiqueta}'
        nombres.add(etiqueta)
for requerida in ('Adulto con impuestos', 'Niño con impuestos', 'Adulto, sin impuestos', 'Impuestos que se suman',
                  'Duración', 'Menú', 'Barra libre', 'DJ'):
    assert requerida in nombres, f'Falta la fila que usan las tarjetas: {requerida}'
det.pop('_nota', None)
det_js = json.dumps(det, ensure_ascii=False).replace('<', '\\u003c')
html = (aqui / 'plantilla.html').read_text(encoding='utf-8').replace('__IMAGES__', json.dumps(img)).replace('__DETALLE__', det_js)
out = aqui.parent / 'votacion-graduacion' / 'index.html'
out.write_text(html, encoding='utf-8')
print(out, round(len(html) / 1024), 'KB')
