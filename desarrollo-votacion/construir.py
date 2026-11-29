"""Genera votacion-graduacion/index.html con las fotos incrustadas.
Uso: python3 desarrollo-votacion/construir.py"""
import base64, io, json, pathlib
from PIL import Image
aqui = pathlib.Path(__file__).parent
img = {}
for k in ('lc', 'sw', 'lg'):
    img[k] = []
    fotos = sorted((aqui / 'fotos').glob(f'{k}[0-9]*.jpg'), key=lambda f: int(f.stem[len(k):]))
    for f in fotos:
        im = Image.open(f).convert('RGB')
        im.thumbnail((680, 476))
        b = io.BytesIO(); im.save(b, 'JPEG', quality=62, optimize=True, progressive=True)
        img[k].append('data:image/jpeg;base64,' + base64.b64encode(b.getvalue()).decode())
# --- Comparativo: se lee tal cual del Excel del comité (comparativo.xlsx) ---
# Las tarjetas toman sus datos de aquí, y el botón MIRA MÁS DETALLES descarga este mismo archivo.
import shutil
PDF = 'Comparativo-graduacion-2027.pdf'   # lo descarga el botón MIRA MÁS DETALLES (vía descargar.php)
if (aqui / 'comparativo.pdf').is_file():
    shutil.copyfile(aqui / 'comparativo.pdf', aqui.parent / 'votacion-graduacion' / PDF)
else:
    print('AVISO: falta desarrollo-votacion/comparativo.pdf; el botón MIRA MÁS DETALLES no tendrá archivo')
cabecera = 'data:image/png;base64,' + base64.b64encode((aqui / 'cabecera.png').read_bytes()).decode()
import openpyxl
ws = openpyxl.load_workbook(aqui / 'comparativo.xlsx', data_only=True).active
COLS = {'B': 'swissotel', 'C': 'laguardia', 'D': 'candelaria'}
COLOR = {'FF3F6B4A': 'y', 'FFB04A5A': 'n', 'FF9A8A8D': 'u'}   # verde, rojo, gris del Excel

def texto(c):
    v = c.value
    if v is None:
        return ''
    if isinstance(v, (int, float)):
        f = c.number_format or ''
        if '%' in f:
            return f'{v * 100:.0f}%'
        if '$' in f:
            return '$' + f'{v:,.2f}'.replace(',', 'X').replace('.', ',').replace('X', '.')
        return f'{v:g}'
    return ' '.join(str(v).split())

def estado(c):
    col = c.font.color.rgb if c.font and c.font.color and isinstance(c.font.color.rgb, str) else ''
    return COLOR.get(col, 'i')

def fila(r):
    return {cid: [estado(ws[f'{L}{r}']), texto(ws[f'{L}{r}'])] for L, cid in COLS.items()}

det = {'titulo': texto(ws['A1']), 'subtitulo': texto(ws['A2']),
       'tasas': [f"{texto(ws[f'A{r}'])}: {texto(ws[f'B{r}'])} ({texto(ws[f'C{r}'])})" for r in (3, 4, 5) if ws[f'A{r}'].value],
       'nota': texto(ws['A12']), 'leyenda': texto(ws['A15']), 'secciones': []}
precio = {'titulo': texto(ws['A6']), 'abierta': True, 'filas': []}
r = 7
while ws[f'A{r}'].value and any(ws[f'{L}{r}'].value is not None for L in COLS):
    precio['filas'].append([texto(ws[f'A{r}']), fila(r)]); r += 1
det['secciones'].append(precio)
sec = None
for r in range(17, ws.max_row + 1):
    a = texto(ws[f'A{r}'])
    vacias = all(ws[f'{L}{r}'].value is None for L in COLS)
    if a and vacias:
        sec = {'titulo': a.rstrip('< '), 'abierta': len(det['secciones']) < 2, 'filas': []}
        det['secciones'].append(sec)
    elif a and sec is not None:
        sec['filas'].append([a, fila(r)])
det['secciones'] = [s for s in det['secciones'] if s['filas']]
etiquetas = [f[0] for s in det['secciones'] for f in s['filas']]
for requerida in ('Adulto con impuestos', 'Niño con impuestos', 'Adulto, sin impuestos', 'Impuestos que se suman',
                  'Duración', 'Menú', 'Barra libre', 'DJ'):
    assert any(e.startswith(requerida) for e in etiquetas), f'Falta en el Excel la fila que usan las tarjetas: {requerida}'
det_js = json.dumps(det, ensure_ascii=False).replace('<', '\\u003c')
print('Excel:', len(det['secciones']), 'secciones,', len(etiquetas), 'filas')
html = (aqui / 'plantilla.html').read_text(encoding='utf-8').replace('__IMAGES__', json.dumps(img)).replace('__DETALLE__', det_js).replace('__CABECERA__', cabecera)
out = aqui.parent / 'votacion-graduacion' / 'index.html'
out.write_text(html, encoding='utf-8')
print(out, round(len(html) / 1024), 'KB')
