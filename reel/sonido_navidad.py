"""Sintetiza el audio del gancho navideño: cajita de música original + brindis de copas,
y un ambiente de viento suave para la parte documental. Uso: python3 reel/sonido_navidad.py <dir_salida>"""
import sys, numpy as np, soundfile as sf
SR = 44100
out = sys.argv[1]

def bell(freq, dur=1.6, amp=0.25):
    t = np.arange(int(dur * SR)) / SR
    partials = [(1, 1.0), (2.76, 0.45), (5.40, 0.25), (8.93, 0.12)]
    s = sum(a * np.sin(2 * np.pi * freq * m * t) * np.exp(-t * (3 + m)) for m, a in partials)
    return amp * s * np.minimum(1, t / 0.004)

# Melodía original de cajita de música (G mayor), ~4.6 s
notes = [(0.00, 'D6'), (0.30, 'B5'), (0.60, 'G5'), (0.90, 'B5'), (1.20, 'D6'), (1.50, 'G6'),
         (1.95, 'F#6'), (2.25, 'D6'), (2.55, 'A5'), (2.85, 'D6'), (3.15, 'E6'), (3.45, 'D6'),
         (3.75, 'B5'), (4.05, 'G5'), (4.35, 'B5')]
NOTE = {'G5': 783.99, 'A5': 880.0, 'B5': 987.77, 'D6': 1174.66, 'E6': 1318.51, 'F#6': 1479.98, 'G6': 1567.98}
box = np.zeros(int(6 * SR))
for t0, n in notes:
    b = bell(NOTE[n]); i = int(t0 * SR); box[i:i + len(b)] += b[:len(box) - i]
    lo = bell(NOTE[n] / 2, 1.2, 0.08); box[i:i + len(lo)] += lo[:len(box) - i]
# reverberación sencilla
for d, g in [(0.071, .35), (0.113, .28), (0.167, .2), (0.241, .14)]:
    k = int(d * SR); box[k:] += g * box[:-k]
# brindis (clink) en 3.7 s
t = np.arange(int(1.5 * SR)) / SR
clink = sum(a * np.sin(2 * np.pi * f * t) * np.exp(-t * dcy) for f, a, dcy in
            [(2637, .5, 6), (4186, .35, 9), (5274, .25, 12), (6644, .15, 15)])
clink *= np.minimum(1, t / 0.001) * 0.35
i = int(3.7 * SR); box[i:i + len(clink)] += clink
box = box[:int(4.6 * SR)]                                  # corte seco en 4.6 s
box /= np.max(np.abs(box)) / 0.7
sf.write(f"{out}/navidad.wav", np.stack([box, box], 1), SR)

# viento suave (ruido marrón filtrado con ráfagas lentas), 30 s
rng = np.random.default_rng(3)
n = int(30 * SR)
w = np.cumsum(rng.standard_normal(n)); w -= np.convolve(w, np.ones(4000) / 4000, 'same')
w /= np.max(np.abs(w))
gust = 0.6 + 0.4 * np.sin(2 * np.pi * np.arange(n) / SR / 7.3) * np.sin(2 * np.pi * np.arange(n) / SR / 3.1)
wl = w * gust * 0.5
wr = np.roll(wl, 900)
sf.write(f"{out}/viento.wav", np.stack([wl, wr], 1), SR)
print("ok")
