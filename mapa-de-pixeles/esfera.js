// Gira países sobre la esfera sin deformarlos y después los aplana.
// En el html: <script src="esfera.js"></script>. En Node: import('./esfera.js') y usa globalThis.ESFERA.
(function (raiz) {
  const RADIO = 6371, GRADO = Math.PI / 180;                       // km, radianes
  const punto = (a, b) => a[0]*b[0] + a[1]*b[1] + a[2]*b[2];
  const cruz = (a, b) => [a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0]];
  const unidad = a => { const n = Math.hypot(...a); return a.map(v => v / n); };
  const combina = (a, x, b, y, c, z) => [0, 1, 2].map(i => a[i]*x + b[i]*y + c[i]*z);
  /** [lon, lat] en grados -> vector 3D de largo 1 */
  const vector = ([lon, lat]) => { const f = lat*GRADO, l = lon*GRADO; return [Math.cos(f)*Math.cos(l), Math.cos(f)*Math.sin(l), Math.sin(f)]; };
  /** km entre dos vectores, por la superficie */
  const distancia = (a, b) => RADIO * Math.atan2(Math.hypot(...cruz(a, b)), punto(a, b));
  /** Marco de una línea: de dónde sale, hacia dónde va y qué queda a su izquierda */
  const marco = (inicio, destino) => { const eje = unidad(cruz(inicio, destino)); return { inicio, rumbo: cruz(eje, inicio), eje }; };
  /** Lleva un punto del marco A al marco B. Es un giro rígido: ninguna distancia cambia. */
  const girar = (A, B, p) => combina(B.inicio, punto(p, A.inicio), B.rumbo, punto(p, A.rumbo), B.eje, punto(p, A.eje));
  /** km a lo largo de la línea y km hacia su izquierda; deRuta hace el camino contrario */
  const aRuta = (m, p) => ({ largo: RADIO*Math.atan2(punto(p, m.rumbo), punto(p, m.inicio)), lado: RADIO*Math.asin(punto(p, m.eje)) });
  const deRuta = (m, largo, lado = 0) => { const a = largo/RADIO, c = lado/RADIO; return combina(m.inicio, Math.cos(c)*Math.cos(a), m.rumbo, Math.cos(c)*Math.sin(a), m.eje, Math.sin(c)); };
  /** Mapa plano con distancias correctas desde el centro. ida: vector -> píxel. vuelta: píxel -> vector. */
  function proyeccion(centro, [px, py], pxPorKm) {
    const este = unidad(cruz([0, 0, 1], centro)), norte = cruz(centro, este);
    return {
      ida(p) { const x = punto(p, este), y = punto(p, norte), s = Math.hypot(x, y), k = s < 1e-12 ? 0 : RADIO*pxPorKm*Math.atan2(s, punto(p, centro))/s; return [px + x*k, py - y*k]; },
      vuelta([u, v]) { const x = u - px, y = py - v, d = Math.hypot(x, y) || 1e-9, a = d/(RADIO*pxPorKm); return combina(centro, Math.cos(a), este, Math.sin(a)*x/d, norte, Math.sin(a)*y/d); },
    };
  }
  /** Puntas de un país: la más al norte y la más al sur, o la más al oeste y la más al este con eje = 'ancho' */
  function puntas(poligonos, eje = 'alto') { const i = eje === 'ancho' ? 0 : 1, C = poligonos.flatMap(p => p[0]); const a = C.reduce((m, q) => q[i] > m[i] ? q : m), b = C.reduce((m, q) => q[i] < m[i] ? q : m); return i ? [vector(a), vector(b)] : [vector(b), vector(a)]; }
  const cajas = new WeakMap();                                      // caja de cada contorno, para descartar rápido
  const caja = g => { let c = cajas.get(g); if (!c) { c = [Infinity, Infinity, -Infinity, -Infinity]; for (const [x, y] of g) { if (x < c[0]) c[0] = x; if (y < c[1]) c[1] = y; if (x > c[2]) c[2] = x; if (y > c[3]) c[3] = y; } cajas.set(g, c); } return c; };
  /** ¿El punto [lon, lat] cae dentro del país o de la tierra? Para decidir de qué es cada celda. Prueba también lon + 360 y lon - 360, por los contornos que cruzan el meridiano 180. */
  function dentro([x, y], poligonos) {
    const enAnillo = g => { const [x0, y0, x1, y1] = caja(g); if (y < y0 || y > y1 || ![x, x + 360, x - 360].some(v => v >= x0 && v <= x1)) return false; let a = false, b = false, c = false; for (let i = 0, j = g.length - 1; i < g.length; j = i++) { const [xi, yi] = g[i], [xj, yj] = g[j]; if ((yi > y) !== (yj > y)) { const k = (xj - xi)*(y - yi)/(yj - yi) + xi; if (x < k) a = !a; if (x + 360 < k) b = !b; if (x - 360 < k) c = !c; } } return a || b || c; };
    return poligonos.some(p => enAnillo(p[0]) && !p.slice(1).some(enAnillo));
  }
  const lonLat = v => [Math.atan2(v[1], v[0])/GRADO, Math.asin(Math.max(-1, Math.min(1, v[2])))/GRADO];
  raiz.ESFERA = { RADIO, vector, lonLat, distancia, marco, girar, aRuta, deRuta, proyeccion, puntas, dentro };
})(typeof window === 'undefined' ? globalThis : window);
