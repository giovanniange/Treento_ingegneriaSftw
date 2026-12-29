"""Ricava lotti, zone ed elementi del seed di Treento dall'estratto OpenStreetMap del centro di Trento.

Regole del D1:
- zone candidate dalle aree verdi cartografate e dagli alberi raggruppati per via (RF-04);
- zone che non si sovrappongono, ognuna interamente in un solo lotto (RF-05);
- elementi assegnati alla zona per perimetro, con tolleranza di 2 m dal confine (RF-06, CLAR-12).

Uso: python build_zone.py   (legge osm.pkl prodotto da parse_osm.py, scrive in data/seed/)
"""
import collections
import json
import os

import numpy as np
from scipy.cluster.vq import kmeans2
import shapely
from shapely import STRtree
from shapely.geometry import MultiPoint, Point, Polygon
from shapely.ops import unary_union, voronoi_diagram
from shapely.validation import make_valid

from geo import HERE, Osm, geojson, polygonal, to_ll, to_m, xy_m

OUT = os.path.join(HERE, '..', '..', 'data', 'seed')
TOL = 2.0             # tolleranza dal confine in metri (CLAR-12)
SIMPLIFY = 0.4        # semplificazione dei perimetri in metri, fatta PRIMA di ogni controllo geometrico
N_LOTTI = 7           # lotti del servizio di manutenzione (CLAR-02)
MIN_ALBERI_VIALE = 8  # alberi minimi per formare un viale alberato
BBOX = (11.11078, 46.04697, 11.1428, 46.0796)  # area dell'estratto OSM (lon/lat)
PRIVATE_GARDEN = {'private', 'residential', 'monastery'}
STREET_TYPES = {'primary', 'secondary', 'tertiary', 'residential', 'unclassified', 'pedestrian',
                'living_street', 'service', 'footway'}

osm = Osm()

# Tutte le operazioni tra zone e lotti avvengono in lon/lat su una griglia di 1e-7 gradi (circa 1 cm): così i dati
# scritti sono esattamente quelli controllati, e zone e lotti che si toccano condividono gli stessi vertici.
GRID = 1e-7


def snap(g_m):
    return polygonal(shapely.set_precision(to_ll(g_m), GRID))


def diff(a, b):
    return polygonal(shapely.difference(a, b, grid_size=GRID))


def union(gs):
    return polygonal(shapely.union_all([g for g in gs if g is not None], grid_size=GRID))


def inter(a, b):
    return shapely.intersection(a, b, grid_size=GRID)


def margin(g, k):
    """Allarga di k celle della griglia (circa k cm). Sottraendo la geometria allargata resta una fessura di pochi
    centimetri invece di una scheggia sovrapposta dovuta agli arrotondamenti."""
    return g.buffer(k * GRID, quad_segs=1) if g is not None and not g.is_empty else Polygon()


ZONE_GAP = 4   # fessura minima tra due zone
LOT_OWN = 1    # il lotto copre le proprie zone con questo margine, così le contiene sicuramente
LOT_OTHER = 2  # e resta a questa distanza dalle zone degli altri lotti


def m2(g_ll):
    return 0.0 if g_ll is None or g_ll.is_empty else to_m(g_ll).area


def clean(g):
    """Semplifica, ripara e tiene solo le parti poligonali."""
    if g is None or g.is_empty:
        return None
    return polygonal(make_valid(g.simplify(SIMPLIFY, preserve_topology=True)))


def polys(pred):
    out = []
    for wid, (_, t) in osm.ways.items():
        if pred(t):
            g = clean(osm.way_polygon(wid))
            if g is not None and g.area > 0:
                out.append((f'way/{wid}', t, g))
    for rid, (_, t) in osm.rels.items():
        if t.get('type') == 'multipolygon' and pred(t):
            g = clean(osm.rel_polygon(rid))
            if g is not None and g.area > 0:
                out.append((f'relation/{rid}', t, g))
    return out


def public(t):
    return t.get('access') not in ('private', 'no')


# area dell'estratto: rettangolo in lon/lat (con lati densificati) portato in metri
lon0, lat0, lon1, lat1 = BBOX
edge = np.linspace(0, 1, 50)
ring = ([(lon0 + (lon1 - lon0) * s, lat0) for s in edge] + [(lon1, lat0 + (lat1 - lat0) * s) for s in edge] +
        [(lon1 - (lon1 - lon0) * s, lat1) for s in edge] + [(lon0, lat1 - (lat1 - lat0) * s) for s in edge])
FRAME = to_m(Polygon(ring))

# ---------- strade con nome (toponimi) e quartieri ----------
streets = []
for wid, (_, t) in osm.ways.items():
    if t.get('highway') in STREET_TYPES and t.get('name'):
        ln = osm.way_line(wid)
        if ln is not None:
            streets.append((t['name'], ln, t['highway']))
street_tree = STRtree([s[1] for s in streets])


def nearest_street(g, maxd=60, main_only=False):
    best = None
    for i in street_tree.query(g.buffer(maxd)):
        name, ln, hw = streets[i]
        if main_only and hw in ('service', 'footway'):
            continue
        d = ln.distance(g)
        if d <= maxd and (best is None or (d, name) < best):
            best = (d, name)
    return best[1] if best else None


places = sorted((t['name'], Point(xy_m(lo, la))) for lo, la, t in osm.nodes.values()
                if t.get('place') in ('suburb', 'quarter', 'neighbourhood') and t.get('name'))


def quartiere(g):
    c = g.centroid
    return min(places, key=lambda p: (p[1].distance(c), p[0]))[0]


# ---------- 1. zone dalle aree cartografate ----------
cand = []
for src, t, g in polys(lambda t: t.get('leisure') == 'park' and public(t)):
    if g.area >= 300:
        cand.append(('parco' if g.area >= 5000 or 'Parco' in t.get('name', '') else 'giardino', src, t, g, 0))
for src, t, g in polys(lambda t: t.get('leisure') == 'garden' and public(t) and t.get('garden:type') not in PRIVATE_GARDEN):
    if g.area >= 300:
        cand.append(('giardino', src, t, g, 1))
for src, t, g in polys(lambda t: t.get('leisure') == 'playground' and public(t)):
    if g.area >= 150:
        cand.append(('area gioco', src, t, g, 2))
for src, t, g in polys(lambda t: t.get('leisure') == 'dog_park' and public(t)):
    if g.area >= 150:
        cand.append(('area cani', src, t, g, 2))
# prati: si uniscono i poligoni a contatto, perché spesso un prato è disegnato a pezzi
grass = polys(lambda t: t.get('landuse') == 'grass' and public(t))
merged = unary_union([g.buffer(1.5) for _, _, g in grass]).buffer(-1.5)
for part in getattr(merged, 'geoms', [merged]):
    part = clean(part)
    if part is not None and part.area >= 1500:
        srcs = sorted(s for s, _, g in grass if g.intersects(part))
        cand.append(('area verde', ';'.join(srcs[:5]), {}, part, 3))

# priorità: parchi, giardini, aree gioco/cani, prati; una candidata che ricade per oltre il 30% in zone già prese
# viene scartata, altrimenti perde la parte in comune: così le zone non si sovrappongono
cand.sort(key=lambda c: (c[4], -c[3].area, c[1]))
zones, taken = [], Polygon()
for typ, src, t, g, _ in cand:
    gl = snap(g)
    if gl is None or m2(inter(gl, taken)) / m2(gl) > 0.3:
        continue
    gl = diff(gl, margin(taken, ZONE_GAP))
    if m2(gl) < 150:
        continue
    zones.append(dict(tipologia=typ, fonte=src, tags=t, ll=gl, geom=to_m(gl)))
    taken = union([taken, gl])

# ---------- 2. lotti: 7 settori dalla distribuzione delle zone e degli alberi stradali ----------
trees = sorted((nid, Point(xy_m(lo, la))) for nid, (lo, la, t) in osm.nodes.items() if t.get('natural') == 'tree')
zone_tree = STRtree([z['geom'] for z in zones])
street_trees = [(nid, p) for nid, p in trees if len(zone_tree.query(p.buffer(TOL), predicate='intersects')) == 0]

pts = np.array([[z['geom'].centroid.x, z['geom'].centroid.y] for z in zones] + [[p.x, p.y] for _, p in street_trees[::4]])
cent, _ = kmeans2(pts, N_LOTTI, minit='++', seed=7)
vor = voronoi_diagram(MultiPoint([Point(c) for c in cent]), envelope=FRAME.buffer(2000))
cells = []
for c in cent:
    cell = next(v for v in vor.geoms if v.contains(Point(c)))
    cells.append(cell)
order = sorted(range(N_LOTTI), key=lambda i: (-round(cent[i][1] / 900), cent[i][0]))  # da nord-ovest a sud-est
cells = [cells[i] for i in order]


def cell_of(g):
    if g.area > 0:
        return max(range(N_LOTTI), key=lambda i: cells[i].intersection(g).area)
    return min(range(N_LOTTI), key=lambda i: cells[i].distance(g))


for z in zones:
    z['lotto'] = cell_of(z['geom'])

# ---------- 3. viali alberati: alberi fuori dalle zone raggruppati per (via, lotto) ----------
groups = collections.defaultdict(list)
for nid, p in street_trees:
    s = nearest_street(p, 30, main_only=True)
    if s:
        groups[(s, cell_of(p))].append(p)
for (s, lot), pts_ in sorted(groups.items(), key=lambda kv: (-len(kv[1]), kv[0])):
    if len(pts_) < MIN_ALBERI_VIALE:
        continue
    gl = diff(snap(clean(unary_union([p.buffer(6, quad_segs=4) for p in pts_]))), margin(taken, ZONE_GAP))  # non invade le altre zone
    if m2(gl) < 100:
        continue
    zones.append(dict(tipologia='viale alberato', fonte=f'alberi di {s}', tags={}, ll=gl, geom=to_m(gl), lotto=lot, via=s))
    taken = union([taken, gl])

# ---------- 5. lotti coerenti con le zone ----------
# ogni lotto = (settore - tutte le zone) + le proprie zone: i lotti si toccano senza sovrapporsi
# e ciascuno contiene per intero le proprie zone, anche quelle che escono dall'area dell'estratto
all_zones = union([z['ll'] for z in zones])
area = union([snap(FRAME), all_zones])
cells_ll, prev = [], Polygon()
for c in cells:  # settori senza sovrapposizioni: ognuno perde una fessura di 2 cm verso i precedenti
    cl = diff(inter(snap(c), area), margin(prev, 2))
    cells_ll.append(cl)
    prev = union([prev, cl])
lots = []
for i in range(N_LOTTI):
    own = margin(union([z['ll'] for z in zones if z['lotto'] == i]), LOT_OWN)
    others = margin(union([z['ll'] for z in zones if z['lotto'] != i]), LOT_OTHER)
    lots.append(union([diff(cells_ll[i], others), own]))


def parts(g):
    return list(getattr(g, 'geoms', [g]))


# pulizia: un pezzo staccato di un lotto che non contiene sue zone passa al lotto vicino con cui confina di più
for _ in range(3):
    moved = False
    for i in range(N_LOTTI):
        ps = sorted(parts(lots[i]), key=lambda p: -p.area)
        own = [z['ll'] for z in zones if z['lotto'] == i]
        for p in ps[1:]:
            if any(m2(inter(p, o)) > 0.01 for o in own):
                continue
            j = min((k for k in range(N_LOTTI) if k != i),
                    key=lambda k: (round(p.distance(lots[k]) / GRID), -p.boundary.intersection(lots[k].buffer(GRID * 5)).length))
            if p.distance(lots[j]) > 10 * GRID:
                # nessun altro lotto vicino: è un ritaglio interno al lotto stesso (es. un cortile dentro un parco)
                # e si ricongiunge al resto del lotto colmando la fessura di pochi centimetri
                rest = diff(lots[i], p)
                d = p.distance(rest)
                if d <= 10 * GRID:
                    lots[i] = union([rest, p.buffer(d + GRID, quad_segs=1)])
                    moved = True
                continue
            lots[i] = diff(lots[i], p)
            lots[j] = union([lots[j], p])
            moved = True
    if not moved:
        break
# buchi minuscoli (sotto 1 m²) non coperti da altri lotti: si chiudono
for i in range(N_LOTTI):
    fixed = []
    for p in parts(lots[i]):
        holes = [h for h in p.interiors if m2(Polygon(h)) >= 1 or
                 any(m2(inter(Polygon(h), lots[k])) > 0 for k in range(N_LOTTI) if k != i)]
        fixed.append(Polygon(p.exterior, holes))
    lots[i] = union(fixed)
lots_ll = lots

# ---------- 6. nomi delle zone e dei lotti ----------
BASE = {'parco': 'Parco', 'giardino': 'Giardino', 'area gioco': 'Area gioco', 'area cani': 'Area cani', 'area verde': 'Area verde'}
names = collections.Counter()
for z in zones:
    if z['tags'].get('name'):
        n = z['tags']['name']
    elif z['tipologia'] == 'viale alberato':
        n = f"Alberata di {z['via']}"
    else:
        s = nearest_street(z['geom'], 80, main_only=True) or nearest_street(z['geom'], 150)
        n = f"{BASE[z['tipologia']]} di {s}" if s else f"{BASE[z['tipologia']]} {quartiere(z['geom'])}"
    z['nome'] = n[0].upper() + n[1:]
    names[z['nome']] += 1
seen = collections.Counter()
for z in sorted(zones, key=lambda z: (z['lotto'], -z['geom'].area)):
    if names[z['nome']] > 1:
        seen[z['nome']] += 1
        z['nome'] = f"{z['nome']} ({seen[z['nome']]})"

lot_names, used = [None] * N_LOTTI, set()
counts = {i: collections.Counter(quartiere(z['geom']) for z in zones if z['lotto'] == i) for i in range(N_LOTTI)}
for i in sorted(range(N_LOTTI), key=lambda i: (-max(counts[i].values()), i)):
    q = next(q for q, _ in sorted(counts[i].items(), key=lambda kv: (-kv[1], kv[0])) if q not in used)
    used.add(q)
    lot_names[i] = q

# ---------- 7. elementi (RF-06) ----------
GIOCHI = {'swing': 'altalena', 'slide': 'scivolo', 'seesaw': 'altalena a bilico', 'sandpit': 'sabbiera', 'springy': 'gioco a molla',
          'climbingframe': 'struttura per arrampicata', 'roundabout': 'giostra', 'structure': 'struttura combinata'}


def element_sources():
    for nid, (lo, la, t) in sorted(osm.nodes.items()):
        cat = tip = spec = None
        if t.get('natural') == 'tree':
            cat, spec = 'albero', t.get('species') or t.get('genus')
            tip = {'broadleaved': 'latifoglia', 'needleleaved': 'conifera'}.get(t.get('leaf_type'))
        elif t.get('amenity') == 'bench':
            cat, tip = 'panchina', 'panchina'
        elif t.get('leisure') == 'picnic_table':
            cat, tip = 'panchina', 'tavolo da picnic'
        elif t.get('amenity') in ('drinking_water', 'fountain'):
            cat, tip = 'fontana', 'fontanella' if t['amenity'] == 'drinking_water' else 'fontana ornamentale'
        elif t.get('playground'):
            cat, tip = 'gioco', GIOCHI.get(t['playground'], 'gioco')
        if cat:
            yield f'node/{nid}', cat, tip, spec, Point(xy_m(lo, la))
    for src, t, g in polys(lambda t: t.get('landuse') == 'flowerbed'):
        yield src, 'aiuola', 'aiuola', None, g.representative_point()


zone_tree = STRtree([z['geom'] for z in zones])
elements = []
for src, cat, tip, spec, p in element_sources():
    p_ll = shapely.set_precision(to_ll(p), GRID)
    p = to_m(p_ll)
    hit = list(zone_tree.query(p, predicate='intersects'))
    if not hit:  # (1) nessuna zona contiene l'elemento: (2) zone entro la tolleranza dal confine
        hit = [i for i in zone_tree.query(p.buffer(TOL)) if zones[i]['geom'].distance(p) <= TOL]
    if not hit:
        continue
    zi = min(hit, key=lambda i: (zones[i]['geom'].centroid.distance(p), i))  # (4) a parità, centro più vicino
    elements.append(dict(fonte=src, categoria=cat, tipologia=tip, specie=spec, zona=zi, ll=p_ll))
per_zona = collections.Counter(e['zona'] for e in elements)

# ---------- 8. scrittura ----------
DATA_ESTRATTO = '2026-11-28'
codes = {}
zone_out = []
for k, i in enumerate(sorted(range(len(zones)), key=lambda i: (zones[i]['lotto'], zones[i]['nome'])), 1):
    z = zones[i]
    codes[i] = f'Z-{k:03d}'
    rec = dict(codice=codes[i], nome=z['nome'], tipologia=z['tipologia'], lotto=f"L{z['lotto'] + 1}",
               quartiere=quartiere(z['geom']), areaM2=round(z['geom'].area), geometria=geojson(z['ll']),
               stato='grigio', storiaStati=[dict(stato='grigio', dal=DATA_ESTRATTO, motivo='dati insufficienti (CLAR-05)')],
               approvata=True, fonteOsm=z['fonte'])
    if per_zona[i] == 0:
        rec['composizioneDichiarata'] = 'prato' if z['tipologia'] in ('area verde', 'giardino', 'parco') else z['tipologia']
    zone_out.append(rec)

el_out = []
for k, e in enumerate(sorted(elements, key=lambda e: (codes[e['zona']], e['categoria'], e['fonte'])), 1):
    el_out.append(dict(codice=f'E-{k:05d}', zona=codes[e['zona']], categoria=e['categoria'], tipologia=e['tipologia'],
                       specie=e['specie'], posizione={'type': 'Point', 'coordinates': [e['ll'].x, e['ll'].y]},
                       fonteOsm=e['fonte']))

lotti = [dict(codice=f'L{i + 1}', nome=f'Lotto {i + 1} – {lot_names[i]}', geometria=geojson(lots_ll[i])) for i in range(N_LOTTI)]

os.makedirs(OUT, exist_ok=True)
for name, data in [('lotti', lotti), ('zone', zone_out), ('elementi', el_out)]:
    with open(os.path.join(OUT, f'{name}.json'), 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
# anteprima per GitHub, che mostra i file .geojson su una mappa
feats = [dict(type='Feature', geometry=l['geometria'], properties={'lotto': l['codice'], 'nome': l['nome']}) for l in lotti]
feats += [dict(type='Feature', geometry=z['geometria'],
               properties={'codice': z['codice'], 'nome': z['nome'], 'tipologia': z['tipologia'], 'lotto': z['lotto']}) for z in zone_out]
with open(os.path.join(OUT, 'anteprima.geojson'), 'w', encoding='utf-8') as f:
    json.dump(dict(type='FeatureCollection', features=feats), f, ensure_ascii=False)

print('zone', len(zone_out), dict(collections.Counter(z['tipologia'] for z in zone_out)))
print('per lotto', dict(sorted(collections.Counter(z['lotto'] for z in zone_out).items())))
print('elementi', len(el_out), dict(collections.Counter(e['categoria'] for e in el_out)))
print('lotti', [l['nome'] for l in lotti])
