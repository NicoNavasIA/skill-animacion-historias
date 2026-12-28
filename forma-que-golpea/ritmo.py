"""Primero el ritmo. Calcula en que segundo del video cae cada golpe y lo guarda en golpes.json y golpes.js.

  python ritmo.py                                   # de 1 a 440 golpes por segundo en 9 s, 1 s sostenido
  python ritmo.py --de 1 --a 440 --sube 9 --sostiene 1 --primero 0.033 --curva 1.8
  python ritmo.py --lenta 3 --factor 125 --sigue 1.5 --dur 16
                                                    # 3 s de camara lenta, 1.5 s mas de tono y el resto libre para cerrar el bucle

Cada golpe trae: t (segundo del video), u (segundo de la fisica, sin camara lenta), espera (u desde el golpe anterior) y lenta (0 o 1).
El tamano de lo que cambia se saca de "espera": velocidad constante x espera = ancho del paso."""
import argparse, json
p = argparse.ArgumentParser()
for n, v in dict(de=1.0, a=440.0, sube=9.0, sostiene=1.0, primero=1/30, curva=1.8, lenta=0.0, factor=125.0, sigue=1.0, dur=0.0).items():
    p.add_argument('--' + n, type=float, default=v)
c = p.parse_args()
fin_sube, fin_tono = c.primero + c.sube, c.primero + c.sube + c.sostiene
fin_lenta = fin_tono + c.lenta
fin = min(fin_lenta + c.sigue, c.dur or 1e9)

def por_segundo(t):                       # golpes por segundo en el tiempo de la pelota
    x = min(1, max(0, (t - c.primero) / c.sube))
    return c.de * (c.a / c.de) ** (x ** c.curva)

def a_video(u):                           # tiempo de la pelota -> segundo del video
    largo = c.lenta / c.factor            # lo que avanza la pelota durante la camara lenta
    if u <= fin_tono: return u
    if u <= fin_tono + largo: return fin_tono + (u - fin_tono) * c.factor
    return u - largo + c.lenta

golpes, u, suma, antes, paso = [], c.primero, 0.0, c.primero - 1 / c.de, 1 / 48000
def anota(u):
    global antes
    t = a_video(u)
    golpes.append(dict(t=round(t, 5), u=round(u, 6), espera=round(u - antes, 6), lenta=int(c.lenta > 0 and fin_tono < t <= fin_lenta)))
    antes = u
anota(u)
while True:
    suma += por_segundo(u) * paso; u += paso
    if a_video(u) > fin: break
    if suma >= 1: suma -= 1; anota(u)
d = dict(ajustes=vars(c), dur=round(c.dur or fin, 3), camara_lenta=[fin_tono, fin_lenta] if c.lenta else None, golpes=golpes)
json.dump(d, open('golpes.json', 'w'))
open('golpes.js', 'w').write('window.RITMO=' + json.dumps(d) + ';\n')
print(len(golpes), 'golpes; los primeros:', ' '.join(f"{g['t']:.2f}" for g in golpes[:12]))
print('el paso se encoge de 1 a', round(golpes[-1]['espera'] * c.de, 5), '| duracion', d['dur'], 's')
print(f"ultimo golpe: {golpes[-1]['t']:.2f} s; sin golpes hasta el final: {d['dur'] - golpes[-1]['t']:.2f} s")
