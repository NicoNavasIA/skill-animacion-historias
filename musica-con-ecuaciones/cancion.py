# -*- coding: utf-8 -*-
"""Lo único que cambias para otro género. Esta es la cumbia del video.
Todo va en pulsos (x) y en semitonos desde La3 (y): 0 = La3, 12 = La4, -12 = La2.
"""
TITULO = 'cumbia'                       # en pantalla: y = cumbia
LEMA = 'cada sonido es una ecuación'
BPM = 100                               # pulsos por minuto
COMPAS = 4                              # pulsos por compás
JUNTAS = 16                             # pulsos de la parte final, todas a la vez
PAUSA = 1                               # pulsos de silencio antes del final

# Un acorde por compás: (raíz, tercera, quinta). Se repiten en orden.
ACORDES = [(0, 3, 7), (5, 8, 12), (7, 11, 14), (0, 3, 7)]      # Lam, Rem, Mi, Lam

# Tus colores. fondo liso + rejilla; 'tinta' para letras y ejes.
PALETA = dict(fondo='#fbf3df', rejilla='#b4d6ea', tinta='#1d2c5e')
LETRA = 'Cambria, "STIX Two Text", "Times New Roman", serif'     # fórmulas: con cifras parejas
LETRA_TITULO = 'Georgia, serif'

# Se presentan en este orden. 'sola' = cuántos pulsos toca sin las demás.
# 'cada' = cuánto dura la célula. Cada golpe de 'celda' empieza con (entra, dura, ...) y termina con su acento en dB.
PARTES = [
    dict(nombre='güiro', tipo='raspa', color='#149447', sola=4, cada=1,
         celda=[(0, .26, 0), (.5, .12, -2), (.75, .12, -3)],
         a=46, b=8, c=8, w1=44, w2=40),          # tono medio, subida, tamaño del diente, dientes por pulso, aceleración

    dict(nombre='bajo', tipo='bajo', color='#7434c4', sola=8, cada=2,
         celda=[(0, .95, 1, 0), (1, .48, 3, -1.2), (1.5, .48, 5, -.5)],     # el tercer número es la nota del acorde: 1, 3, 5 u 8
         baja=24, h=5, q=40),                    # semitonos abajo del acorde, caída al entrar, rapidez de la caída

    dict(nombre='tambores', tipo='golpes', color='#dc2418', sola=4, cada=2,
         golpes=dict(grave=dict(fondo=-19, salto=22, caida=9, cuerpo='cuero'),
                     aro=dict(fondo=16, salto=2, caida=60, cuerpo='madera'),
                     abierto=dict(fondo=-2, salto=5, caida=22, cuerpo='conga')),
         celda=[(0, .45, 'grave', 0), (1, .14, 'aro', 0), (1.5, .22, 'abierto', -1), (1.75, .25, 'abierto', 0)]),

    dict(nombre='teclado', tipo='acordes', timbre='tecla', color='#f08200', sola=4, cada=1,
         celda=[(.525, .275, 0)],                # a contratiempo, 15 ms tarde a propósito
         voces=[(0, 3, 7), (0, 5, 8), (-1, 5, 7), (0, 3, 7)]),   # opcional: las mismas notas, acomodadas cerca. Sin esto usa ACORDES

    dict(nombre='acordeón', tipo='melodia', timbre='acordeon', color='#ee127c', sola=8, paso=2,   # paso = cifras por pulso
         N='69064690 79078765 05765313 29064329',                 # 0 calla, 9 la nota sigue, 1 a 8 = notas de M
         M=[11, 12, 14, 15, 17, 19, 20, 24],
         M2=[7, 7, 11, 12, 14, 15, 17, 20],                       # opcional: segunda voz
         h=1.5, q=12, vib=.12),                                   # entrada desde abajo, rapidez, vibrato
]
