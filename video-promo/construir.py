"""Genera index.html (composición HyperFrames) del video promocional.
Todas las opciones usan el mismo diseño y la misma duración; el orden es alfabético.
Uso: python3 construir.py"""
import html, pathlib, subprocess

def dur(f):
    return round(float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f])) - 0.005, 3)

INTRO, ESC, CIERRE = 9.0, 13.0, 7.0
OPCIONES = [
    dict(id='rancho', titulo='Club Rancho San Francisco', lugar='Miravalle · Cumbayá',
         precio='$118,75', datos=['8 horas de evento', 'Menú de 4 tiempos', 'Discomóvil toda la noche'], nota=''),
    dict(id='laguardia', titulo='Quinta Laguardia', lugar='Puembo · con Carla Reyes Event Planner',
         precio='$131,10', datos=['8 horas + 1 hora de cóctel', 'Barra libre y DJ', 'Menú de 4 tiempos'],
         nota='Fotos de eventos de Carla Reyes; no necesariamente de esta sede'),
    dict(id='swissotel', titulo='Swissotel Quito', lugar='La Floresta · con Carla Reyes Event Planner',
         precio='$119,60', datos=['8 horas + 1 hora de cóctel', 'Barra libre y DJ', 'Menú de 3 tiempos'],
         nota='Fotos de eventos de Carla Reyes; no necesariamente de esta sede'),
    dict(id='villavieja', titulo='Villavieja', lugar='El Condado · hacienda y gran salón',
         precio='$109,25', datos=['9 horas de evento', 'DJ toda la noche', 'Menú de 4 tiempos'], nota=''),
]
TOTAL = INTRO + ESC * len(OPCIONES) + CIERRE
e = html.escape

escenas, audios = [], []
audios.append(f'<audio id="voz-intro" src="assets/voz/intro.wav" data-start="0.6" data-duration="{dur("assets/voz/intro.wav")}" data-volume="1"></audio>')
for i, o in enumerate(OPCIONES):
    t0 = INTRO + i * ESC
    fotos = ''.join(f'<img class="foto f{n}" src="assets/fotos/{o["id"]}{n}.jpg" alt="">' for n in range(1, 6))
    datos = ''.join(f'<li>{e(d)}</li>' for d in o['datos'])
    nota = f'<p class="nota">{e(o["nota"])}</p>' if o['nota'] else ''
    escenas.append(f'''
    <section id="esc-{o["id"]}" class="clip escena" data-start="{t0}" data-duration="{ESC}" data-track-index="1">
      <div class="marco">{fotos}</div>
      {nota}
      <div class="texto">
        <p class="num">Opción {i + 1} de {len(OPCIONES)}</p>
        <h2 class="titulo">{e(o["titulo"])}</h2>
        <p class="lugar">{e(o["lugar"])}</p>
        <div class="regla"></div>
        <p class="precio">{e(o["precio"])}</p>
        <p class="precio-sub">por adulto · impuestos incluidos</p>
        <ul class="datos">{datos}</ul>
      </div>
      <img class="marca" src="assets/portada.png" alt="">
    </section>''')
    audios.append(f'<audio id="voz-{o["id"]}" src="assets/voz/{o["id"]}.wav" data-start="{t0 + 0.8}" data-duration="{dur("assets/voz/" + o["id"] + ".wav")}" data-volume="1"></audio>')
tc = INTRO + ESC * len(OPCIONES)
audios.append(f'<audio id="voz-cierre" src="assets/voz/cierre.wav" data-start="{tc + 0.6}" data-duration="{dur("assets/voz/cierre.wav")}" data-volume="1"></audio>')
audios.append(f'<audio id="musica" src="assets/musica/fondo.wav" data-start="0" data-duration="{TOTAL}" data-volume="0.16" data-fade-in="1" data-fade-out="2.5"></audio>')

ids = [o['id'] for o in OPCIONES]
doc = f'''<!doctype html>
<html lang="es">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=1920, height=1080">
<script src="assets/lib/gsap.min.js"></script>
<style>
@font-face{{font-family:"Montserrat";font-weight:500;src:url("assets/fonts/montserrat-latin-500-normal.woff2") format("woff2")}}
@font-face{{font-family:"Montserrat";font-weight:700;src:url("assets/fonts/montserrat-latin-700-normal.woff2") format("woff2")}}
@font-face{{font-family:"Montserrat";font-weight:800;src:url("assets/fonts/montserrat-latin-800-normal.woff2") format("woff2")}}
:root{{--rojo:#a12b2e;--oro:#d9984b;--oro-texto:#b3742a;--tinta:#1d1d22;--gris:#5b5d66;--fondo:#ffffff}}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1920px;height:1080px;overflow:hidden;background:var(--fondo)}}
#root{{position:relative;width:1920px;height:1080px;font-family:"Montserrat",sans-serif;color:var(--tinta);background:var(--fondo)}}
.clip{{position:absolute;inset:0}}
/* Portada */
#portada .cover{{position:absolute;left:192px;top:150px;width:1536px}}
#portada .sub{{position:absolute;left:0;right:0;top:850px;text-align:center;font-size:44px;font-weight:700;color:var(--rojo)}}
#portada .sub b{{color:var(--oro-texto);font-weight:800}}
/* Escenas */
.marco{{position:absolute;left:110px;top:130px;width:1080px;height:729px;overflow:hidden;border-radius:18px;background:#eee}}
.foto{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:0}}
.nota{{position:absolute;left:110px;top:876px;width:1080px;font-size:28px;font-weight:500;color:var(--gris)}}
.texto{{position:absolute;left:1260px;top:130px;width:580px}}
.num{{font-size:28px;font-weight:800;letter-spacing:.12em;text-transform:uppercase;color:var(--oro-texto)}}
.titulo{{margin-top:14px;font-size:70px;line-height:1.02;font-weight:800;letter-spacing:-.02em;color:var(--rojo)}}
.lugar{{margin-top:18px;font-size:30px;line-height:1.3;font-weight:500;color:var(--gris)}}
.regla{{margin-top:30px;width:580px;height:8px;background:var(--oro);transform-origin:left center}}
.precio{{margin-top:26px;font-size:124px;line-height:1;font-weight:800;letter-spacing:-.03em;color:var(--oro-texto)}}
.precio-sub{{margin-top:10px;font-size:28px;font-weight:700;color:var(--rojo)}}
.datos{{margin-top:34px;list-style:none;display:grid;gap:14px;font-size:30px;font-weight:500}}
.datos li{{padding-left:30px;position:relative}}
.datos li::before{{content:"";position:absolute;left:0;top:13px;width:14px;height:14px;border-radius:50%;background:var(--oro)}}
.marca{{position:absolute;right:80px;top:930px;width:330px}}
/* Cierre */
#cierre .cover{{position:absolute;left:480px;top:90px;width:960px}}
#cierre .vota{{position:absolute;left:0;right:0;top:560px;text-align:center;font-size:52px;font-weight:700;color:var(--tinta)}}
#cierre .url{{position:absolute;left:0;right:0;top:650px;text-align:center;font-size:96px;font-weight:800;letter-spacing:-.02em;color:var(--rojo)}}
#cierre .familia{{position:absolute;left:0;right:0;top:800px;text-align:center;font-size:46px;font-weight:800;color:var(--oro-texto)}}
</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1920" data-height="1080">
  <section id="portada" class="clip" data-start="0" data-duration="{INTRO}" data-track-index="1">
    <img class="cover" src="assets/portada.png" alt="Alliance Academy International · Seniors 2027 · Seniors Party Locations">
    <p class="sub">Conoce las <b>4 opciones</b> para la fiesta de graduación</p>
  </section>
  {''.join(escenas)}
  <section id="cierre" class="clip" data-start="{tc}" data-duration="{CIERRE}" data-track-index="1">
    <img class="cover" src="assets/portada.png" alt="">
    <p class="vota">Revisa los detalles y vota en</p>
    <p class="url">jarrindelatorre.com/aai</p>
    <p class="familia">Un voto por familia</p>
  </section>
  {''.join(audios)}
</div>
<script>
const tl = gsap.timeline({{ paused: true }});
const INTRO = {INTRO}, ESC = {ESC}, TC = {tc};
// Portada
tl.fromTo("#portada .cover", {{ scale: 1 }}, {{ scale: 1.06, duration: INTRO, ease: "none" }}, 0);
tl.fromTo("#portada .sub", {{ y: 0 }}, {{ y: -14, duration: 5.6, ease: "none", immediateRender: false }}, 2.4);
tl.fromTo("#portada .sub", {{ opacity: 0, y: 30 }}, {{ opacity: 1, y: 0, duration: 0.8, ease: "power2.out" }}, 1.6);
tl.to("#portada .cover, #portada .sub", {{ opacity: 0, duration: 0.5, ease: "power1.in" }}, INTRO - 0.6);
// Opciones: mismo guion de movimiento para todas
{ids!r}.forEach((id, i) => {{
  const t0 = INTRO + i * ESC, s = "#esc-" + id + " ";
  tl.fromTo(s + ".marco", {{ opacity: 0, x: -60 }}, {{ opacity: 1, x: 0, duration: 0.8, ease: "power3.out" }}, t0 + 0.1);
  for (let n = 1; n <= 5; n++) {{
    const a = t0 + 0.1 + (n - 1) * 2.5;
    tl.fromTo(s + ".f" + n, {{ opacity: n === 1 ? 1 : 0, scale: 1.0 }}, {{ opacity: 1, duration: n === 1 ? 0.01 : 0.6, ease: "none" }}, a);
    tl.fromTo(s + ".f" + n, {{ scale: 1.0 }}, {{ scale: 1.09, duration: 3.2, ease: "none", immediateRender: false }}, a);
    if (n < 5) tl.to(s + ".f" + n, {{ opacity: 0, duration: 0.6, ease: "none" }}, a + 2.5);
  }}
  tl.fromTo(s + ".num", {{ opacity: 0, x: 40 }}, {{ opacity: 1, x: 0, duration: 0.5, ease: "power2.out" }}, t0 + 0.35);
  tl.fromTo(s + ".titulo", {{ opacity: 0, x: 40 }}, {{ opacity: 1, x: 0, duration: 0.6, ease: "power2.out" }}, t0 + 0.5);
  tl.fromTo(s + ".lugar", {{ opacity: 0, x: 40 }}, {{ opacity: 1, x: 0, duration: 0.5, ease: "power2.out" }}, t0 + 0.7);
  tl.fromTo(s + ".regla", {{ scaleX: 0 }}, {{ scaleX: 1, duration: 0.7, ease: "power2.inOut" }}, t0 + 0.9);
  tl.fromTo(s + ".precio", {{ opacity: 0, y: 30 }}, {{ opacity: 1, y: 0, duration: 0.6, ease: "back.out(1.6)" }}, t0 + 1.2);
  tl.fromTo(s + ".precio-sub", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.4 }}, t0 + 1.5);
  tl.fromTo(s + ".datos li", {{ opacity: 0, y: 16 }}, {{ opacity: 1, y: 0, duration: 0.45, stagger: 0.25, ease: "power2.out" }}, t0 + 2.0);
  if (document.querySelector(s + ".nota")) tl.fromTo(s + ".nota", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.4 }}, t0 + 1.0);
  tl.fromTo(s + ".marca", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.5 }}, t0 + 0.4);
  tl.fromTo(s + ".precio", {{ scale: 1 }}, {{ scale: 1.06, duration: 0.35, yoyo: true, repeat: 1, ease: "power1.inOut", transformOrigin: "left center", immediateRender: false }}, t0 + 8.2);
  tl.to([s + ".marco", s + ".texto", s + ".nota", s + ".marca"].filter(q => document.querySelector(q)).join(", "), {{ opacity: 0, duration: 0.45, ease: "power1.in" }}, t0 + ESC - 0.5);
}});
// Cierre
tl.fromTo("#cierre .cover", {{ opacity: 0, y: -20 }}, {{ opacity: 1, y: 0, duration: 0.8, ease: "power3.out" }}, TC + 0.1);
tl.fromTo("#cierre .vota", {{ opacity: 0, y: 20 }}, {{ opacity: 1, y: 0, duration: 0.6 }}, TC + 0.6);
tl.fromTo("#cierre .url", {{ opacity: 0, scale: 0.92 }}, {{ opacity: 1, scale: 1, duration: 0.7, ease: "back.out(1.5)" }}, TC + 1.0);
tl.fromTo("#cierre .familia", {{ opacity: 0, y: 20 }}, {{ opacity: 1, y: 0, duration: 0.6 }}, TC + 1.6);
window.__timelines = window.__timelines || {{}};
window.__timelines["main"] = tl;
tl.seek(0);
</script>
</body>
</html>
'''
pathlib.Path(__file__).with_name('index.html').write_text(doc, encoding='utf-8')
print('index.html', TOTAL, 's')
