#!/usr/bin/env python3
"""Divide una canción en N partes (por defecto 5) cortando en momentos naturales.

Uso:
  python3 dividir_cancion.py cancion.mp3                 # 5 partes automáticas
  python3 dividir_cancion.py cancion.mp3 --partes 4
  python3 dividir_cancion.py cancion.mp3 --cortes 0:42 1:30 2:15 3:05   # cortes manuales

Automático: parte de una división en tramos iguales y mueve cada corte (±20 %
del tramo) al punto de mayor cambio de energía/timbre, que suele coincidir con
el paso de verso a coro, puente, etc. Requiere ffmpeg y numpy.
"""
import argparse, pathlib, subprocess, sys
import numpy as np

SR = 22050
HOP = 0.25  # segundos por ventana de análisis


def cargar(ruta):
    pcm = subprocess.run(["ffmpeg", "-v", "error", "-i", str(ruta), "-ac", "1", "-ar", str(SR),
                          "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(pcm, dtype=np.float32)


def rasgos(audio):
    n = int(SR * HOP)
    marcos = audio[: len(audio) // n * n].reshape(-1, n)
    espectro = np.abs(np.fft.rfft(marcos * np.hanning(n), axis=1))
    bandas = np.array_split(espectro, 24, axis=1)
    f = np.log1p(np.stack([b.mean(axis=1) for b in bandas], axis=1))
    return (f - f.mean(0)) / (f.std(0) + 1e-9)


def novedad(f, ancho=16):
    # distancia entre los ~4 s anteriores y los ~4 s siguientes a cada punto
    nov = np.zeros(len(f))
    for i in range(ancho, len(f) - ancho):
        nov[i] = np.linalg.norm(f[i - ancho:i].mean(0) - f[i:i + ancho].mean(0))
    return nov


def cortes_auto(audio, partes):
    dur = len(audio) / SR
    nov = novedad(rasgos(audio))
    tramo = dur / partes
    cortes = []
    for k in range(1, partes):
        ideal = k * tramo
        a, b = int((ideal - 0.2 * tramo) / HOP), int((ideal + 0.2 * tramo) / HOP)
        a, b = max(a, 0), min(b, len(nov))
        cortes.append((a + int(np.argmax(nov[a:b]))) * HOP if b > a else ideal)
    return cortes, dur


def a_seg(t):
    p = [float(x) for x in t.split(":")]
    return p[0] * 60 + p[1] if len(p) == 2 else p[0]


def mmss(s):
    return f"{int(s // 60)}:{s % 60:05.2f}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("audio")
    ap.add_argument("--partes", type=int, default=5)
    ap.add_argument("--cortes", nargs="*", help="tiempos manuales mm:ss")
    ap.add_argument("--salida", default=None)
    a = ap.parse_args()

    ruta = pathlib.Path(a.audio)
    audio = cargar(ruta)
    if a.cortes:
        cortes, dur = [a_seg(c) for c in a.cortes], len(audio) / SR
    else:
        cortes, dur = cortes_auto(audio, a.partes)

    out = pathlib.Path(a.salida or ruta.with_suffix("")).with_name(ruta.stem + "_partes")
    out.mkdir(exist_ok=True)
    limites = [0.0] + cortes + [dur]
    filas = []
    for i in range(len(limites) - 1):
        ini, fin = limites[i], limites[i + 1]
        destino = out / f"parte_{i + 1}.mp3"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{ini:.3f}", "-to", f"{fin:.3f}",
                        "-i", str(ruta), "-c:a", "libmp3lame", "-q:a", "0", str(destino)], check=True)
        filas.append(f"| {i + 1} | {mmss(ini)} | {mmss(fin)} | {fin - ini:.1f} s | {destino.name} |")

    tabla = "| Parte | Inicio | Fin | Duración | Archivo |\n|---|---|---|---|---|\n" + "\n".join(filas)
    (out / "partes.md").write_text(f"# {ruta.stem} — {len(filas)} partes\n\nDuración total: {mmss(dur)}\n\n{tabla}\n")
    print(tabla)
    print(f"\nArchivos en: {out}")


if __name__ == "__main__":
    sys.exit(main())
