# -*- coding: utf-8 -*-
"""cancion.py -> sonido.wav, clip.wav y curvas.js. Solo numpy.

  python musica.py              sonido.wav (todo), clip.wav (solo la parte junta, para la prueba a ciegas), curvas.js
  python musica.py velocidades  clip-a.wav como está, clip-b.wav con las células al doble, clip-c.wav a la mitad
  python musica.py medir        compara el tono de sonido.wav con las curvas

Una sola fuente: cada ecuación y(x) da la curva, la fórmula escrita y el sonido.
f = 220 * 2^(y/12). Donde la ecuación no existe no hay línea ni sonido. u = pulsos desde que entró la nota.
"""
import copy, json, math, os, sys, wave
import numpy as np
sys.path.insert(0, os.getcwd())
import cancion as C

if hasattr(sys.stdout, 'reconfigure'): sys.stdout.reconfigure(encoding='utf-8')
SR, FPS = 48000, 30
PARTES = C.PARTES
INI_JUNTAS = sum(p['sola'] for p in PARTES) + C.PAUSA
PULSOS = INI_JUNTAS + C.JUNTAS
CUADROS = round(PULSOS*60*FPS/C.BPM)            # el video dura cuadros enteros; el tempo se ajusta menos de 0.3 %
PM = CUADROS*SR/FPS/PULSOS                      # muestras por pulso
dB = lambda v: 10**(v/20)


def falla(t): sys.exit('ERROR en cancion.py: ' + t)
def num(v): return ('%.3f' % v).rstrip('0').rstrip('.').replace('-', '−') if v else '0'


# ---------- las ecuaciones ----------
def digitos(p): return p['N'].replace(' ', '')
def periodo(p): return len(digitos(p))/p['paso'] if p['tipo'] == 'melodia' else p['cada']


def notas(p):
    """[(voz, entra, dura, dato, acento)] dentro de un periodo"""
    t = p['tipo']
    if t == 'melodia':
        r = []
        for i, d in enumerate(map(int, digitos(p))):
            if d == 9:
                if not r or abs(r[-1][0] + r[-1][1] - i/p['paso']) > 1e-9: falla('en N hay un 9 que no sigue a ninguna nota (cifra %d)' % (i+1))
                r[-1][1] += 1/p['paso']
            elif d: r.append([i/p['paso'], 1/p['paso'], d])
        ac = lambda a: 0 if a % C.COMPAS == 0 else -.7 if a % 1 == 0 else -1.5
        return [(v, a, d, k, ac(a)) for a, d, k in r for v in range(2 if p.get('M2') else 1)]
    if t == 'acordes': g = p.get('rasgueo', 0); return [(v, a + v*g, d - v*g, v, ac) for a, d, ac in p['celda'] for v in range(len(acordes(p)[0]))]   # rasgueo: cada cuerda entra un poco después
    if t == 'golpes': n = list(p['golpes']); return [(n.index(g), a, d, g, ac) for a, d, g, ac in p['celda']]
    if t == 'bajo': return [(0, a, d, g, ac) for a, d, g, ac in p['celda']]
    return [(0, a, d, None, ac) for a, d, ac in p['celda']]


def acordes(p): return p.get('voces') or C.ACORDES


def Y(p, x0, dato, u):
    """la ecuación de p en la nota que entró en el pulso x0"""
    t, c = p['tipo'], int(x0/C.COMPAS + 1e-6)
    if t == 'raspa': return p['a'] + p['b']*u - p['c']*((p['w1']*u + p['w2']*u*u) % 1)
    if t == 'golpes': g = p['golpes'][dato]; return g['fondo'] + g['salto']*np.exp(-g['caida']*u)
    if t == 'bajo':
        a = C.ACORDES[c % len(C.ACORDES)]
        return {1: a[0], 3: a[1], 5: a[2], 8: a[0] + 12}[dato] - p['baja'] + p['h']*np.exp(-p['q']*u)
    if t == 'acordes': a = acordes(p); return np.full(len(u), float(a[c % len(a)][dato]))
    raise KeyError(t)


def Ymel(p, v, d, u): return (p['M'], p.get('M2'))[v][d-1] - p['h']*np.exp(-p['q']*u) + p['vib']*u*np.sin(6*np.pi*u)


def suenan(p, pulsos):
    """todas las notas en [0, pulsos): (voz, x0, dura, dato, acento)"""
    per, r = periodo(p), []
    for k in range(math.ceil(pulsos/per - 1e-9)):
        for v, a, d, q, ac in notas(p):
            if k*per + a < pulsos - 1e-9: r.append((v, k*per + a, min(d, pulsos - k*per - a), q, ac))
    return sorted(r, key=lambda z: (z[1], z[0]))


def curva(p, n, u): return Ymel(p, n[0], n[3], u) if p['tipo'] == 'melodia' else Y(p, n[1], n[3], u)


# ---------- la fórmula que se lee: sale de los mismos números ----------
def formula(i, p):
    """renglones de texto; ^{} sube, _{} baja, *x* cursiva. '#N' = el número con la cifra encendida"""
    y, t = '*y*_{%d} = ' % i, p['tipo']
    lista = lambda a: '(' + ', '.join(map(num, a)) + ')'
    exp = lambda h, q: '%s*e*^{−%s*u*}' % ('' if h == 1 else num(h), num(q))
    def cuando(c):
        e, d = [z[0] for z in c], sorted({z[1] for z in c}); s = {round(b - a, 4) for a, b in zip(e, e[1:] + [e[0] + p['cada']])}
        ent = 'entra cada %s' % num(s.pop()) if len(s) == 1 and len(e) > 3 and e[0] == 0 else 'entra en ' + ', '.join(map(num, e))
        return ent + '; dura ' + (num(d[0]) if len(d) == 1 else ', '.join(num(z[1]) for z in c))
    vez = 'cada pulso' if p.get('cada') == 1 else 'cada %s pulsos' % num(p.get('cada', 0))
    if t == 'raspa':
        return [y + '%s + %s*u* − %s mod(%s*u* + %s*u*^{2}, 1)' % tuple(num(p[k]) for k in ('a', 'b', 'c', 'w1', 'w2')), cuando(p['celda']), '~' + vez + '; u desde cada raspado']
    if t == 'golpes':                                                          # un renglón por tipo de golpe; el segundo ya no repite la y
        r = []
        for k, (n, g) in enumerate(p['golpes'].items()):
            c = [z for z in p['celda'] if z[2] == n]; f = g['fondo']
            r.append('%s%s %s %s    %s' % (y if k == 0 else 'o bien  ', exp(g['salto'], g['caida']), '−' if f < 0 else '+', num(abs(f)), cuando(c)))
        return r + ['~' + vez + '; u desde cada golpe']
    if t == 'bajo':
        return [y + '*A*_{*ck*} − %s + %s' % (num(p['baja']), exp(p['h'], p['q'])), '*A* = ' + '  '.join(map(lista, C.ACORDES)),
                '*k* = %s' % ', '.join(str(z[2]) for z in p['celda']) + ';  ' + cuando(p['celda']), '~c es el compás, k la nota del acorde']
    if t == 'acordes':
        a = acordes(p); return [y + '*A*_{*c*}    ' + cuando(p['celda']), '*A* = ' + '  '.join(map(lista, a)), '~c es el compás; %d líneas, %s; ' % (len(a[0]), vez) + ('cada cuerda entra %s después' % num(p['rasgueo']) if p.get('rasgueo') else 'todas a la vez')]
    L, per = len(digitos(p)), periodo(p); x = 'mod(*x*, %s)' % num(per) if per < max(C.JUNTAS, p['sola']) else '*x*'
    paso = '' if p['paso'] == 1 else num(p['paso'])
    f = y + '*M*_{*d*} − %s + %s*u* sin(6π*u*)' % (exp(p['h'], p['q']), num(p['vib']))
    if p.get('timbre', 'acordeon') == 'acordeon': f += ' ± 0.07'
    r = [f, '*d* = ⌊*N* / 10^{%d−⌊%s%s⌋}⌋ mod 10' % (L-1, paso, x), '*M* = ' + lista(p['M']) + ('  y  ' + lista(p['M2']) if p.get('M2') else ''), '#N']
    return r + ['~0 calla, 9 sigue; u desde cada nota']


# ---------- el sonido ----------
def osc(y, arm, det=0.0, brillo=None, tope=20000, corte=4000):
    """suma de armónicos con fase continua. brillo = segundos: los altos se apagan antes"""
    f = 220*2**((y + det)/12); fase = 2*np.pi*np.r_[0, np.cumsum(f)[:-1]]/SR; t = np.arange(len(y))/SR; o = np.zeros(len(y))
    for k, a in arm.items():
        o += a*np.clip((tope - k*f)/corte, 0, 1)*np.sin(k*fase)*(np.exp(-t*max(k-1, 0)/brillo) if brillo else 1)
    return o


def borde(n, a, r):
    """entra y sale en coseno: sin chasquidos"""
    e = np.ones(n); na, nr = min(int(a*SR), n//3), min(int(r*SR), n//2)
    e[:na] = .5 - .5*np.cos(np.pi*np.arange(na)/max(na, 1)); e[n-nr:] *= .5 + .5*np.cos(np.pi*np.arange(1, nr+1)/max(nr, 1)); return e


def satura(s, d): return np.tanh(d*s)/np.tanh(d)


def s_raspa(p, n, y, t, u):
    fase = p['w1']*u + p['w2']*u*u; d = fase % 1; i = np.floor(fase).astype(int); m = len(y)
    clic = np.minimum(1, d/.03)*np.exp(-d*6)*np.clip((1-d)/.1, 0, 1); s = np.zeros(m)
    rng = np.random.RandomState(int(round(n[1] % p['cada']*60)))               # siempre igual en el mismo lugar de la célula
    for k in (.71, .85, 1, 1.13, 1.27, 1.45, 1.62, 1.85, 2.05): s += osc(y, {k: 1}, tope=8000, corte=3500)*rng.uniform(-1, 1, i[-1]+1)[i]
    env = .6 + .55*np.sin(np.pi*(u/u[-1])**1.3) if n[2] > .2 else 1.15 - .5*u/u[-1]
    s = s*clic*rng.uniform(.65, 1.15, i[-1]+1)[i]*env*borde(m, .001, .012); return s*.85, s


def s_golpes(p, n, y, t, u):
    m, q = len(y), p['golpes'][n[3]].get('cuerpo', 'cuero')
    if q == 'madera': s = .5*osc(y, {1: 1, 1.83: .5, 2.9: .25})*np.exp(-t/.022)*borde(m, .0006, .02); return s*.8, s
    if q == 'conga': s = 1.1*satura(osc(y, {1: 1, 1.59: .35, 2.14: .25, 3.1: .12}, brillo=.08)*np.exp(-t/.11), 1.3)*borde(m, .0012, .035); return s, s*.72
    s = 1.2*satura(osc(y, {1: 1, 2: .35, 3: .15}, brillo=.07)*np.exp(-t/.14), 1.8)*borde(m, .0015, .05); return s, s


def s_bajo(p, n, y, t, u):
    s = satura(osc(y, {1: 1, 2: dB(-7), 3: dB(-11), 4: dB(-18), 5: dB(-26)}), 1.3)*(.72 + .28*np.exp(-t/.2))*borde(len(y), .005, .05); return s, s


LENGUETA = {.5: .25, 1: 1, 2: .9, 3: .68, 4: .55, 5: .38, 6: .28, 7: .18, 8: .1}
def s_notas(p, n, y, t, u):
    """acordeon (dos lengüetas), cuerda (guitarra pulsada), charango, viento (sin soplo: a veces se oye como acordeón), tecla (piano eléctrico)"""
    m, v, q = len(y), n[0], p.get('timbre', 'tecla' if p['tipo'] == 'acordes' else 'acordeon'); pan = (-.35, .3, 0, .15)[v % 4] if p['tipo'] == 'acordes' else 0
    if q == 'acordeon':
        f = 220*2**(np.median(y)/12); arm = {k: a/(1 + (k*f/2500)**4) for k, a in LENGUETA.items()}; a, b = (osc(y, arm, z) for z in (.07, -.07)); z = u/u[-1]
        e = (.8 + .3*np.sin(np.pi*z**.7) if n[2] > .6 else .74 + .36*np.exp(-t/.1))*borde(m, .014, .05); iz, de = (a + .75*b)*e, (.75*a + b)*e
    elif q == 'cuerda':
        f = 220*2**(np.median(y)/12); tau = .5*(220/f)**.5
        s = osc(y, {1: 1, 2: .7, 3: .5, 4: .34, 5: .22, 6: .15, 7: .1, 8: .06}, brillo=.35, tope=9000)*np.exp(-t/tau)*borde(m, .002, .03); iz = de = s
    elif q == 'charango':                                                      # cuerda doble y brillante, que se queda sonando
        tau = .9*(220/(220*2**(np.median(y)/12)))**.35; arm = {1: 1, 2: .8, 3: .6, 4: .42, 5: .3, 6: .2, 7: .14, 8: .1}
        s = (osc(y, arm, .05, brillo=.45, tope=11000) + osc(y, arm, -.05, brillo=.45, tope=11000))*.5*np.exp(-t/tau)*borde(m, .0015, .03); iz = de = s
    elif q == 'viento': s = osc(y, {1: 1, 2: .32, 3: .16, 4: .05}, tope=7000)*(.85 + .15*np.minimum(1, t/.15))*borde(m, .03, .06); iz = de = s
    elif q == 'tecla': s = osc(y, {1: 1, 2: .5, 3: .32, 4: .18, 5: .1, 6: .05}, brillo=.3, tope=5000, corte=2500)*np.exp(-t/.18)*borde(m, .004, .04); iz = de = s
    else: falla('timbre desconocido: %s (hay acordeon, cuerda, charango, viento, tecla)' % q)
    k = .66 if p['tipo'] == 'melodia' and v else 1
    return iz*k*(1 - pan), de*k*(1 + pan)


VOZ = dict(raspa=s_raspa, golpes=s_golpes, bajo=s_bajo, acordes=s_notas, melodia=s_notas)


def pista(p, pulsos):
    o = np.zeros((round(pulsos*PM), 2))
    for n in suenan(p, pulsos):
        a = math.ceil(n[1]*PM - 1e-6); b = min(len(o), math.ceil((n[1] + n[2])*PM - 1e-6)); u = np.arange(a, b)/PM - n[1]
        iz, de = VOZ[p['tipo']](p, n, curva(p, n, u), np.arange(b-a)/SR, u); o[a:b, 0] += iz*dB(n[4]); o[a:b, 1] += de*dB(n[4])
    return o


def cuarto(s):
    """un cuarto chico: copias de la misma señal entre 7 y 180 ms"""
    rng = np.random.RandomState(7); n = len(s); w = np.zeros((int(.2*SR), 2)); t = np.arange(len(w))/SR
    for c in (0, 1): q = (rng.uniform(.007, .18, 260)*SR).astype(int); w[q, c] = rng.choice([-1, 1], 260)*np.exp(-t[q]/.045)
    w /= np.sqrt((w**2).sum(0)); L = n + len(w); f = np.fft.rfftfreq(L, 1/SR); g = (f/(f + 250))/(1 + (f/4200)**2)
    o = np.fft.irfft(np.fft.rfft(s, L, axis=0)*np.fft.rfft(w, L, axis=0)*g[:, None], L, axis=0)[:n]; fin = np.ones(n); fin[-960:] = np.linspace(1, 0, 960)
    return s + dB(-13)*o*fin[:, None]


def lufs(s):
    """sonoridad BS.1770 con FFT"""
    n = len(s); z = np.exp(-2j*np.pi*np.fft.rfftfreq(2*n, 1/SR)/SR)
    a = (1.53512485958697 - 2.69169618940638*z + 1.19839281085285*z*z)/(1 - 1.69065929318241*z + .73248077421585*z*z)*(1 - 2*z + z*z)/(1 - 1.99004745483398*z + .99007225036621*z*z)
    w = np.fft.irfft(np.fft.rfft(s, 2*n, axis=0)*a[:, None], axis=0)[:n]; c = np.r_[0, np.cumsum((w**2).sum(1))]
    i = np.arange(0, max(1, n - 19200 + 1), 4800); e = (c[np.minimum(i+19200, n)] - c[i])/19200; l = lambda v: -.691 + 10*np.log10(v + 1e-12)
    if not (l(e) > -70).any(): falla('hay un instrumento que no suena')
    e = e[l(e) > -70]; e = e[l(e) > l(e.mean()) - 10]; return l(e.mean())


def pico(s): n = len(s); S = np.fft.rfft(s, axis=0); return np.abs(np.fft.irfft(S, 4*n, axis=0)*4).max(1).reshape(n, 4).max(1)
TECHO = dB(-1.05)
def limita(s):
    g = np.minimum(1, TECHO/np.maximum(pico(s), 1e-9)); m = 192; h = np.hanning(2*m+1); h /= h.sum()
    v = np.lib.stride_tricks.sliding_window_view(np.pad(g, m, constant_values=1), 2*m+1).min(1); return np.convolve(np.pad(v, m, constant_values=1), h, 'valid')[:, None]


def compresor(s, umbral=-20, razon=4):
    c = np.r_[0, np.cumsum((s**2).mean(1))]; m = 240; i = np.arange(len(s)); niv = np.sqrt((c[np.minimum(i+m, len(s))] - c[np.maximum(i-m, 0)])/(2*m)) + 1e-6
    g = np.minimum(1, (dB(umbral)/niv)**(1 - 1/razon)); h = np.r_[np.hanning(1200)[:600], np.exp(-np.arange(2880)/960)]
    q = np.pad(g, (len(h), len(h)), mode='edge'); L = len(q) + len(h); z = np.fft.irfft(np.fft.rfft(q, L)*np.fft.rfft(h/h.sum(), L), L); return z[len(h)+600:len(h)+600+len(s)][:, None]


# volumen de cada tipo en LUFS: sola y dentro de la mezcla. En cancion.py, volumen=+2 sube ese instrumento 2 dB en la mezcla
SOLA = dict(raspa=-16, bajo=-15.5, golpes=-14.5, acordes=-16, melodia=-14.5)
JUNTA = dict(raspa=-17, bajo=-16, golpes=-17.5, acordes=-18, melodia=-14.5)


def mezcla(partes, pulsos):
    s = 0
    for p in partes: q = pista(p, pulsos); q *= dB(JUNTA[p['tipo']] + p.get('volumen', 0) - lufs(q)); s = s + (q if p['tipo'] == 'bajo' else cuarto(q))
    s *= compresor(s); s *= dB(-11 - lufs(s))
    for _ in range(6): s *= dB(-11 - lufs(s*limita(s)))
    return s*limita(s)


def graba(ruta, o):
    with wave.open(ruta, 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(np.round(o*32767).astype('<i2').tobytes())


# ---------- revisión de lo escrito ----------
def revisa():
    tipos = set(VOZ)
    if C.JUNTAS % (C.COMPAS*len(C.ACORDES)): print('AVISO: la vuelta de acordes (%d pulsos) no cabe entera en los %s del final' % (C.COMPAS*len(C.ACORDES), C.JUNTAS))
    for p in PARTES:
        n, per = p['nombre'], None
        if p['tipo'] not in tipos: falla('%s: tipo desconocido, hay %s' % (n, ', '.join(sorted(tipos))))
        if p['tipo'] == 'melodia':
            if not digitos(p).isdigit(): falla(n + ': N solo lleva cifras y espacios')
            k = max(int(d) for d in digitos(p) if d != '9')
            for m in ('M', 'M2'):
                if p.get(m) and len(p[m]) < k: falla('%s: N usa la cifra %d y %s solo tiene %d notas' % (n, k, m, len(p[m])))
        per = periodo(p)
        if C.JUNTAS % per: print('AVISO %s: su vuelta de %s pulsos no cabe entera en los %s del final' % (n, num(per), C.JUNTAS))
        if p['tipo'] in ('bajo', 'golpes', 'raspa', 'acordes'):
            fin = {}
            for v, a, d, *_ in sorted(notas(p), key=lambda z: z[1]):
                if a + d > per + 1e-9: falla('%s: el golpe en %s se sale de la célula' % (n, num(a)))
                if a < fin.get(v, 0) - 1e-9: falla('%s: el golpe en %s empieza antes de que acabe el anterior' % (n, num(a)))
                fin[v] = a + d
        if p['tipo'] == 'melodia':                                   # el que escribe no oye: avisa de los choques largos
            for v, a, d, k, _ in notas(p):
                c = C.ACORDES[int(a/C.COMPAS + 1e-6) % len(C.ACORDES)]; m = (p['M'], p.get('M2'))[v][k-1]
                if d >= 1 and any((m - z) % 12 in (1, 11) for z in c) and not any((m - z) % 12 == 0 for z in c):
                    print('AVISO %s: la nota larga del pulso %s choca a medio tono con el acorde' % (n, num(a)))


def rejilla():
    """dibuja un compás con texto: aquí se ve si la célula va a la velocidad correcta"""
    s = 60/C.BPM; n = C.COMPAS*4; print('\nUn compás, 4 casillas por pulso. Un pulso dura %.2f s:' % s); print(' '*12 + ''.join('%-4d' % (i+1) for i in range(C.COMPAS)))
    for p in PARTES:
        g = ['.']*n
        for _, a, *_ in suenan(p, C.COMPAS): g[min(n-1, int(a*4 + .3))] = 'x'
        k = len({z[1] for z in suenan(p, C.JUNTAS) if p['tipo'] != 'acordes' or z[0] == 0}); print('%-11s %s  vuelta cada %.2f s, %.1f golpes por segundo' % (p['nombre'][:11], ''.join(g), periodo(p)*s, k/(C.JUNTAS*s)))


def escribe_curvas():
    partes = []
    for i, p in enumerate(PARTES, 1):
        n = []; dx = 1/1440 if p['tipo'] == 'raspa' else 1/240
        for z in suenan(p, max(C.JUNTAS, p['sola'])):
            u = np.append(np.arange(0, z[2] - 1e-9, dx), z[2] - 1e-6); y = curva(p, z, u)
            if p['tipo'] == 'raspa': k = np.r_[True, (np.diff(y)[:-1]*np.diff(y)[1:]) < 0, True]; u, y = u[k], y[k]      # crestas y valles
            elif np.ptp(y) == 0: u, y = u[[0, -1]], y[[0, -1]]
            n.append(dict(v=z[0], x=round(z[1], 5), d=round(z[2], 5), u=[round(float(q), 5) for q in u], y=[round(float(q), 3) for q in y]))
        partes.append(dict(nombre=p['nombre'], tipo=p['tipo'], color=p['color'], sola=p['sola'], formula=formula(i, p), notas=n,
                           N=p.get('N'), paso=p.get('paso')))
    d = dict(titulo=C.TITULO, lema=C.LEMA, paleta=C.PALETA, letra=C.LETRA, letraTitulo=C.LETRA_TITULO, cuadros=CUADROS, fps=FPS, pulsos=PULSOS, pausa=C.PAUSA, juntas=C.JUNTAS, compas=C.COMPAS, partes=partes)
    open('curvas.js', 'w', encoding='utf-8').write('// lo genera musica.py\nwindow.CURVAS=' + json.dumps(d, separators=(',', ':'), ensure_ascii=False) + ';\n')


def todo():
    j = mezcla(PARTES, C.JUNTAS); graba('clip.wav', j); o = np.zeros((CUADROS*SR//FPS, 2)); x = 0
    a = round(INI_JUNTAS*PM); m = min(len(j), len(o) - a); o[a:a+m] = j[:m]
    for p in PARTES:
        q = pista(p, p['sola']); q *= dB(SOLA[p['tipo']] + 1.5 - lufs(q)); q *= limita(q); b = round(x*PM); o[b:b+len(q)] = q; x += p['sola']
    graba('sonido.wav', o); escribe_curvas(); rejilla()
    print('\n%.2f s, %d cuadros, tempo real %.2f. Total %.1f LUFS, pico %.2f dB' % (CUADROS/FPS, CUADROS, PULSOS*60*FPS/CUADROS, lufs(o), 20*np.log10(pico(o).max())))
    print('La parte final empieza en %.3f s' % (INI_JUNTAS*PM/SR))
    print('Render: node render.mjs video pagina.html final.mp4 0 %.4f sonido.wav' % (CUADROS/FPS))


def velocidades():
    """el error que no se ve en los números: la célula escrita a la mitad o al doble. La melodía no cambia; los acordes, solo si llevan ritmo=True"""
    for letra, k in (('a', 1), ('b', .5), ('c', 2)):
        q = copy.deepcopy(PARTES)
        for p in q:
            if p['tipo'] in ('raspa', 'golpes', 'bajo') or p.get('ritmo'): p['cada'] *= k; p['celda'] = [(z[0]*k, z[1]*k, *z[2:]) for z in p['celda']]
        graba('clip-%s.wav' % letra, mezcla(q, C.JUNTAS)); print('clip-%s.wav: células %s' % (letra, {1: 'como están', .5: 'al doble de rápido', 2: 'a la mitad'}[k]))


def medir():
    with wave.open('sonido.wav') as w: s = np.frombuffer(w.readframes(w.getnframes()), '<i2').reshape(-1, 2)/32767
    m = s.mean(1); x = 0; fuera = np.ones(round(INI_JUNTAS*PM), bool)
    for p in PARTES:
        ns = suenan(p, p['sola']); r = []; una = len({n[0] for n in ns}) == 1
        for n in ns:
            a, b = (x + n[1])*PM, (x + n[1] + n[2])*PM; fuera[int(a):int(b)+2] = False
            if p['tipo'] in ('raspa', 'golpes'): continue
            L = min(int((b-a)*.7), 9600); i = int((a+b)/2 - L/2); q = curva(p, n, (np.arange(i, i+L) - a)/PM); seg = m[i:i+L]*np.hanning(L); e = np.average(q, weights=np.hanning(L))
            if una:                                                  # sola: autocorrelación, buscando a +-7 semitonos
                A = np.fft.irfft(np.abs(np.fft.rfft(seg, 4*L))**2)[:L]/(np.fft.irfft(np.abs(np.fft.rfft(np.hanning(L), 4*L))**2)[:L] + 1e-9)
                l, h = (int(SR/(220*2**((e+z)/12))) for z in (7, -7)); h = min(h, L-2); k = l + np.argmax(A[l:h]); k = k + .5*(A[k-1]-A[k+1])/(A[k-1]-2*A[k]+A[k+1]); f = SR/k
            else:                                                    # varias líneas: pico del espectro a +-0.9 semitonos
                Z = 1 << 19; E = np.log(np.abs(np.fft.rfft(seg, Z)) + 1e-9); l, h = (int(220*2**((e+z)/12)/SR*Z) for z in (-.9, .9)); k = l + np.argmax(E[l:h]); f = k*SR/Z
            r.append(abs(12*np.log2(f/220) - e))
        if r: print('%s: %d notas, diferencia mediana %.3f semitonos, máxima %.3f' % (p['nombre'], len(r), np.median(r), max(r)))
        x += p['sola']
    print('fuera de las ecuaciones, antes del final: volumen máximo', np.abs(s[:len(fuera)][fuera]).max())


if __name__ == '__main__':
    revisa(); {'': todo, 'velocidades': velocidades, 'medir': medir}.get(sys.argv[1] if len(sys.argv) > 1 else '', lambda: print(__doc__))()
