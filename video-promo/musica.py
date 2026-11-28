"""Música de fondo original para el video (sintetizada, sin derechos de terceros).
Uso: python3 musica.py <segundos> <salida.wav>
Progresión I–V–vi–IV en Re mayor a 96 BPM: pad cálido, arpegio tipo piano, bajo,
bombo suave y shaker. Comienza solo con el pad y termina con un final sostenido."""
import sys, numpy as np, soundfile as sf

SR = 44100
DUR = float(sys.argv[1]) if len(sys.argv) > 1 else 68.0
OUT = sys.argv[2] if len(sys.argv) > 2 else 'musica.wav'
BPM = 96
BEAT = 60 / BPM
BAR = 4 * BEAT
rng = np.random.default_rng(7)
N = int(DUR * SR)
L = np.zeros(N); R = np.zeros(N)

def hz(m): return 440 * 2 ** ((m - 69) / 12)

# D, A, Bm, G  (notas MIDI)
CHORDS = [[50, 54, 57, 62], [45, 52, 57, 61], [47, 54, 59, 62], [43, 50, 55, 59]]

def tone(f, dur, harm=6, tilt=1.6, det=0.0):
    t = np.arange(int(dur * SR)) / SR
    s = np.zeros_like(t)
    for h in range(1, harm + 1):
        s += np.sin(2 * np.pi * f * h * (1 + det) * t + rng.uniform(0, 6.28)) / h ** tilt
    return s

def add(buf, start, sig, gain):
    i = int(start * SR)
    if i >= N: return
    j = min(N, i + len(sig))
    buf[i:j] += gain * sig[: j - i]

nbars = int(np.ceil(DUR / BAR))
total_bars_full = nbars - 1
for b in range(nbars):
    t0 = b * BAR
    ch = CHORDS[b % 4]
    full = 1 <= b < total_bars_full          # pad solo en el primer compás y el último
    # Pad (cada nota con dos voces desafinadas, entrada y salida suaves)
    for k, m in enumerate(ch):
        d = BAR + 0.6
        env = np.minimum(1, np.arange(int(d * SR)) / (0.5 * SR)) * np.minimum(1, (d * SR - np.arange(int(d * SR))) / (0.6 * SR))
        for det, side in ((-0.003, 'L'), (0.003, 'R')):
            s = tone(hz(m), d, harm=5, tilt=2.0, det=det) * env
            add(L if side == 'L' else R, t0, s, 0.035)
            add(R if side == 'L' else L, t0, s, 0.012)
    if b == total_bars_full:                  # acorde final sostenido
        continue
    if full:
        # Bajo: raíz en blancas
        for half in range(2):
            d = 2 * BEAT
            t = np.arange(int(d * SR)) / SR
            s = (np.sin(2 * np.pi * hz(ch[0] - 12) * t) + 0.3 * np.sin(4 * np.pi * hz(ch[0] - 12) * t)) * np.exp(-t * 1.3) * np.minimum(1, t / 0.01)
            add(L, t0 + half * d, s, 0.16); add(R, t0 + half * d, s, 0.16)
        # Arpegio tipo piano en corcheas
        pat = [0, 1, 2, 3, 2, 1, 2, 3]
        for e in range(8):
            m = ch[pat[e]] + 12
            d = 0.9
            t = np.arange(int(d * SR)) / SR
            s = tone(hz(m), d, harm=7, tilt=1.8) * np.exp(-t * 4.5) * np.minimum(1, t / 0.004)
            g = 0.05 * (1.0 if e % 2 == 0 else 0.8)
            pan = 0.65 if e % 2 == 0 else 0.35
            add(L, t0 + e * BEAT / 2, s, g * (1 - pan) * 2); add(R, t0 + e * BEAT / 2, s, g * pan * 2)
        # Bombo suave en 1 y 3
        for bt in (0, 2):
            d = 0.35
            t = np.arange(int(d * SR)) / SR
            f = 45 + 75 * np.exp(-t * 30)
            s = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 11)
            add(L, t0 + bt * BEAT, s, 0.22); add(R, t0 + bt * BEAT, s, 0.22)
        # Shaker en contratiempos
        if b >= 2:
            for e in range(8):
                d = 0.08
                n = rng.standard_normal(int(d * SR))
                n = np.diff(n, prepend=0)
                t = np.arange(len(n)) / SR
                s = n * np.exp(-t * 60)
                g = 0.022 if e % 2 else 0.01
                add(L, t0 + e * BEAT / 2, s, g * 0.8); add(R, t0 + e * BEAT / 2, s, g * 1.2)

# Reverb por convolución con ruido decreciente
def reverb(x, secs=1.8):
    ir = rng.standard_normal(int(secs * SR)) * np.exp(-np.arange(int(secs * SR)) / SR * 3.2)
    ir[: int(0.01 * SR)] = 0
    n = len(x) + len(ir)
    y = np.fft.irfft(np.fft.rfft(x, n) * np.fft.rfft(ir, n), n)[: len(x)]
    return y / np.max(np.abs(y) + 1e-9)

L2 = L + 0.22 * reverb(L) * np.max(np.abs(L))
R2 = R + 0.22 * reverb(R) * np.max(np.abs(R))
mix = np.stack([L2, R2], 1)
# Fundidos de entrada y salida
fi, fo = int(1.5 * SR), int(3.0 * SR)
mix[:fi] *= np.linspace(0, 1, fi)[:, None]
mix[-fo:] *= np.linspace(1, 0, fo)[:, None]
mix /= np.max(np.abs(mix)) / 0.89
sf.write(OUT, mix.astype(np.float32), SR)
print(OUT, round(DUR, 1), 's')
