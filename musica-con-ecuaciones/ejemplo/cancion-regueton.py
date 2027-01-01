# -*- coding: utf-8 -*-
"""Reguetón. Cópialo como cancion.py. Lo que significa cada número está explicado en la cumbia."""
TITULO = 'reguetón'; BPM = 95
LEMA = 'cada sonido es una ecuación'
COMPAS = 4; JUNTAS = 16; PAUSA = 1
PALETA = dict(fondo='#0f2b2b', rejilla='#1b4040', tinta='#f6ecd6'); LETRA = 'Cambria, "STIX Two Text", "Times New Roman", serif'; LETRA_TITULO = 'Georgia, serif'
ACORDES = [(0, 3, 7), (-4, 0, 3), (3, 7, 10), (-2, 2, 5)]
PARTES = [
    dict(nombre='bombo', tipo='golpes', color='#ff7a59', sola=4, cada=1, volumen=2, golpes=dict(bombo=dict(fondo=-24, salto=24, caida=14, cuerpo='cuero')), celda=[(0, .5, 'bombo', 0)]),
    dict(nombre='caja', tipo='golpes', color='#8fd6c8', sola=4, cada=2, volumen=1,
         golpes=dict(caja=dict(fondo=5, salto=10, caida=30, cuerpo='conga')), celda=[(.75, .2, 'caja', 0), (1.5, .2, 'caja', 0)]),
    dict(nombre='bajo', tipo='bajo', color='#ffb454', sola=4, cada=2, celda=[(0, .7, 1, 0), (.75, .7, 1, -1), (1.5, .45, 1, -1)], baja=24, h=3, q=40),
    dict(nombre='sinte', tipo='melodia', timbre='tecla', color='#ffe066', sola=4, paso=2, N='59059030 49049020 59059030 39029010', M=[10, 12, 14, 15, 17, 19, 22, 24], h=.5, q=30, vib=.02),
]
