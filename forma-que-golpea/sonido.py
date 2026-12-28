"""golpes.json -> sonido.wav (48 kHz, estereo). Solo numpy.   python sonido.py
Un solo golpe corto, repetido en los segundos exactos. La nota no se agrega: aparece sola cuando los golpes se juntan."""
import json, wave
import numpy as np
SR = 48000; d = json.load(open('golpes.json')); N = int(d['dur'] * SR); y = np.zeros(N)
MATERIAL = dict(piedra=((523, .55, .020), (1180, .50, .012), (1905, .34, .0085), (3120, .26, .0055)),
                madera=((310, .80, .030), (690, .50, .016), (1240, .25, .009)),
                metal=((880, .50, .060), (2210, .45, .045), (3870, .30, .030)),
                agua=((560, .85, .034), (1130, .30, .016), (2350, .16, .006)))
LENTA = dict(piedra=((640, .5, .030), (2350, .5, .020), (4180, .4, .013)),
             madera=((520, .7, .035), (1240, .5, .020), (2600, .2, .010)),
             metal=((880, .5, .090), (2210, .5, .060), (5200, .3, .040)),
             agua=((760, .9, .040), (1530, .35, .020), (3100, .15, .008)))
QUE = 'piedra'                                                                                 # cambia el material aqui: piedra, madera, metal o agua

def parciales(s, m):
    tono = s + 5 * s * s if QUE == 'agua' else s                                               # la gota sube de tono al caer
    return sum(a * np.sin(2 * np.pi * f * tono) * np.exp(-s / q) for f, a, q in m) * (1 - np.exp(-s / .00015))
def grave(s): return np.sin(2 * np.pi * (88 * s + 1.26 * (1 - np.exp(-s / .018)))) * np.exp(-s / .075)
def pon(t, onda, largo, fuerza):
    i = int(np.ceil(t * SR)); n = int(largo * SR); k = np.arange(i, i + n)
    np.add.at(y, k % N, fuerza * onda(k / SR - t))                                             # % N: la cola cierra el bucle

for g in d['golpes']:
    f = 1 / g['espera']
    if g['lenta']:                                                                             # camara lenta: cada golpe se oye otra vez
        pon(g['t'], lambda s: parciales(s, LENTA[QUE]), .15, .75); continue
    junto = 1 / np.sqrt(1 + (f / 14) ** .64)                                                   # mas juntos, mas suave cada uno
    pon(g['t'], lambda s: parciales(s, MATERIAL[QUE]), .12, .62 * junto)
    if f < 90: pon(g['t'], grave, .40, .80 * junto / (1 + (f / 13) ** 1.5))                    # el grave se retira para no hacer barro
y = np.tanh(y * 1.2); y *= .89 / np.abs(y).max()
with wave.open('sonido.wav', 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.repeat(y[:, None], 2, 1) * 32767).astype('<i2').tobytes())
a = d['ajustes']; t0 = a['primero'] + a['sube']; x = y[int(t0 * SR):int((t0 + a['sostiene']) * SR)]
if len(x) > SR // 4:
    F = np.abs(np.fft.rfft(x * np.hanning(len(x)), SR * 4)); b = F[int(a['a'] * 4) - 12:int(a['a'] * 4) + 13]
    print('nota esperada', a['a'], 'Hz; medida', (int(a['a'] * 4) - 12 + b.argmax()) / 4, 'Hz')
print('listo: sonido.wav', d['dur'], 's')
