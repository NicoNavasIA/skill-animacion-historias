// Saca mapas reales de Natural Earth (dominio público) y mide países, distancias y áreas.
//   node mapa.mjs lista
//   node mapa.mjs medir "Chile" "Suiza"
//   node mapa.mjs distancia -9.139 38.722 37.617 55.755
//   node mapa.mjs parecido 192533 km2        qué países miden casi eso (km2 es área, km es largo)
//   node mapa.mjs datos datos.js --paises "Chile,México" --caja "-30,20,75,75"
// Los nombres van en español o en inglés, con acentos o sin ellos. --islas deja también las islas a más de 1500 km de la parte principal.
import fs from 'node:fs'; import {createRequire} from 'node:module';
const req = createRequire(import.meta.url), {feature} = await import('topojson-client');
const lee = f => JSON.parse(fs.readFileSync(req.resolve('world-atlas/' + f), 'utf8'));
const R = 6371.0088, r = Math.PI / 180;
const C = lee('countries-50m.json'), F = feature(C, C.objects.countries).features;
const km = (a, b) => { const s = Math.sin((b[1] - a[1]) * r / 2) ** 2 + Math.cos(a[1] * r) * Math.cos(b[1] * r) * Math.sin((b[0] - a[0]) * r / 2) ** 2; return 2 * R * Math.asin(Math.sqrt(s)); };
const anillo = g => { let s = 0; for (let i = 0; i < g.length - 1; i++) { let d = g[i + 1][0] - g[i][0]; if (d > 180) d -= 360; if (d < -180) d += 360; s += d * r * (2 + Math.sin(g[i][1] * r) + Math.sin(g[i + 1][1] * r)); } return Math.abs(s * R * R / 2); };
const area = p => anillo(p[0]) - p.slice(1).reduce((s, h) => s + anillo(h), 0);
// En la Antártida el primer anillo es un punto en el polo y la costa viene después: se usa el más grande
const lista = g => (g.type === 'Polygon' ? [g.coordinates] : g.coordinates).map(p => p.slice(1).some(h => anillo(h) > anillo(p[0])) ? [p.reduce((a, b) => anillo(b) > anillo(a) ? b : a)] : p);
// Código numérico de world-atlas y código de dos letras, para tener los nombres en español
const ISO = Object.fromEntries('004AF008AL010AQ012DZ016AS020AD024AO028AG031AZ032AR036AU040AT044BS048BH050BD051AM052BB056BE060BM064BT068BO070BA072BW076BR084BZ086IO090SB092VG096BN100BG104MM108BI112BY116KH120CM124CA132CV136KY140CF144LK148TD152CL156CN158TW170CO174KM178CG180CD184CK188CR191HR192CU196CY203CZ204BJ208DK212DM214DO218EC222SV226GQ231ET232ER233EE234FO238FK239GS242FJ246FI248AX250FR258PF260TF262DJ266GA268GE270GM275PS276DD288GH296KI300GR304GL308GD316GU320GT324GN328GY332HT334HM336VA340HN344HK348HU352IS356IN360ID364IR368IQ372IE376IL380IT384CI388JM392JP398KZ400JO404KE408KP410KR414KW417KG418LA422LB426LS428LV430LR434LY438LI440LT442LU446MO450MG454MW458MY462MV466ML470MT478MR480MU484MX492MC496MN498MD499ME500MS504MA508MZ512OM516NA520NR524NP528NL531AN533AW534SX540NC548NH554NZ558NI562NE566NG570NU574NF578NO580MP583FM584MH585PW586PK591PA598PG600PY604PE608PH612PN616PL620PT624GW626TL630PR634QA642RO643RU646RW652BL654SH659KN660AI662LC663MF666PM670VC674SM678ST682SA686SN688CS690SC694SL702SG703SK704VD705SI706SO710ZA716RH724ES728SS729SD732EH740SR748SZ752SE756CH760SY762TJ764TH768TG776TO780TT784AE788TN792TR795TM796TC800UG804UA807MK818EG826GB831GG832JE833IM834TZ840US850VI854BF858UY860UZ862VE876WF882WS887YD894ZM'.match(/.{5}/g).map(x => [x.slice(0, 3), x.slice(3)]));
const ES = new Intl.DisplayNames(['es-MX'], { type: 'region' }), OTROS = { eeuu: 'US', usa: 'US', holanda: 'NL', birmania: 'MM', 'hong kong': 'HK', macao: 'MO', palestina: 'PS', vaticano: 'VA', congo: 'CG', 'costa de marfil': 'CI', inglaterra: 'GB' };
const limpio = s => s.normalize('NFD').replace(/[\u0300-\u036f.]/g, '').replace(/’/g, "'").toLowerCase().trim();
const codigo = f => f.properties.name.startsWith('Ashmore') ? undefined : ISO[f.id], enEs = f => codigo(f) ? ES.of(codigo(f)) : f.properties.name;
// Un contorno que cruza el meridiano 180 salta de 180 a -180: se desenrolla. Si da la vuelta al polo, se cierra por el polo.
function abre(h) { let k = 0; const o = h.map((q, i) => { if (i) { const d = q[0] - h[i - 1][0]; if (d > 180) k -= 360; if (d < -180) k += 360; } return [q[0] + k, q[1]]; }); if (k) { const y = o[0][1] < 0 ? -90 : 90; o.push([o[o.length - 1][0], y], [o[0][0], y], o[0]); } return o; }
const args = process.argv.slice(2), islas = args.includes('--islas');
const op = (n, d) => { const i = args.indexOf(n); return i < 0 ? d : args[i + 1]; };
function pais(n) {
  const b = limpio(n), f = F.find(x => limpio(x.properties.name) === b || limpio(enEs(x)) === b || (OTROS[b] && codigo(x) === OTROS[b]));
  if (!f) { const p = F.filter(x => [x.properties.name, enEs(x)].some(y => limpio(y).includes(b.slice(0, 4)))).slice(0, 8).map(enEs); throw new Error(`No encuentro "${n}".${p.length ? ' ¿Es ' + p.join(', ') + '?' : ''} Mira la lista: node mapa.mjs lista`); }
  return partes(f);
}
function partes(f) {
  const P = lista(f.geometry); if (islas) return P;
  const g = P.reduce((a, b) => area(b) > area(a) ? b : a);
  return P.filter(p => p === g || p[0].some(q => g[0].some(w => km(q, w) < 1500)));
}
function largo(P, tope = 1500) { let m = 0, par; const T = P.flatMap(p => p[0]), n = Math.max(1, Math.ceil(T.length / tope)), S = T.filter((_, i) => i % n === 0); for (const p of [0, 1]) { const A = p ? T.filter(q => km(q, par[0]) < 60) : S, B = p ? T.filter(q => km(q, par[1]) < 60) : S; for (const a of A) for (const b of B) { const d = km(a, b); if (d > m) { m = d; par = [a, b]; } } } return { m, par }; }
const [modo, ...v] = args;
try {
  if (modo === 'lista') console.log(F.map(f => enEs(f) + (enEs(f) === f.properties.name ? '' : ' = ' + f.properties.name)).sort((a, b) => a.localeCompare(b, 'es')).join('\n'));
  else if (modo === 'medir') for (const n of v.filter(x => !x.startsWith('--'))) { const P = pais(n), l = largo(P); console.log(`${n}: ${Math.round(P.reduce((s, p) => s + area(p), 0)).toLocaleString('es-MX')} km², de punta a punta ${Math.round(l.m)} km, entre [${l.par[0].map(x => x.toFixed(3))}] y [${l.par[1].map(x => x.toFixed(3))}]`); }
  else if (modo === 'distancia') console.log(Math.round(km([+v[0], +v[1]], [+v[2], +v[3]])), 'km');
  else if (modo === 'parecido') {
    const n = +String(v[0]).replace(/[.,\s](?=\d{3}(\D|$))/g, ''), u = (v[1] || 'km2').replace('²', '2'); if (!(n > 0) || !['km', 'km2'].includes(u)) throw new Error('Escribe el número y la unidad: node mapa.mjs parecido 192533 km2');
    const T = F.map(f => { const P = partes(f), x = u === 'km' ? largo(P, 400).m : P.reduce((s, p) => s + area(p), 0); return { f, x, d: x / n - 1 }; }).sort((a, b) => Math.abs(a.d) - Math.abs(b.d)).slice(0, 8);
    for (const { f, x, d } of T) console.log(`${enEs(f)}: ${Math.round(x).toLocaleString('es-MX')} ${u === 'km' ? 'km' : 'km²'} (${d > 0 ? '+' : ''}${(d * 100).toFixed(1)} %)`);
  }
  else if (modo === 'datos') {
    const [x0, y0, x1, y1] = op('--caja', '-180,-90,180,90').split(',').map(Number), L = lee('land-50m.json'), T = feature(L, L.objects.land);
    const corta = P => P.map(p => p.map(h => abre(h).map(q => [+q[0].toFixed(3), +q[1].toFixed(3)])));
    const tierra = (T.features || [T]).flatMap(f => lista(f.geometry)).filter(p => p[0].some(q => q[0] > x0 && q[0] < x1 && q[1] > y0 && q[1] < y1));
    const paises = Object.fromEntries(op('--paises', '').split(',').filter(Boolean).map(n => [n.trim(), corta(pais(n))]));
    fs.writeFileSync(v[0], 'window.DATOS=' + JSON.stringify({ paises, tierra: corta(tierra) }) + ';\n'); console.log(v[0], Math.round(fs.statSync(v[0]).size / 1000), 'KB,', Object.keys(paises).join(', ') || 'sin países');
  } else console.log(fs.readFileSync(new URL(import.meta.url), 'utf8').split('\n').slice(0, 8).join('\n'));
} catch (e) { console.error(e.message); process.exit(1); }
