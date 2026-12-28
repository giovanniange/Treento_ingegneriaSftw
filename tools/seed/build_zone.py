"""Ricava lotti, zone ed elementi del seed di Treento dall'estratto OpenStreetMap del centro di Trento.

Segue le regole del D1: zone candidate dalle aree verdi cartografate e dagli alberi raggruppati per via (RF-04),
ogni zona in un solo lotto (RF-05), assegnazione degli elementi per perimetro con tolleranza di 2 m (RF-06, CLAR-12).
"""
import sys, json, math, collections
import os
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', '..', 'data', 'seed')
sys.path.insert(0, HERE)
from geo import nodes, ways, rels, way_polygon, way_line, rel_polygon, to_lonlat, TO_M
from shapely.geometry import Point, MultiPoint, Polygon, box, mapping
from shapely.ops import unary_union, voronoi_diagram, nearest_points
from shapely.geometry.polygon import orient
from shapely.validation import make_valid
from shapely import STRtree
import numpy as np
from scipy.cluster.vq import kmeans2

TOL = 2.0  # tolleranza dal confine (CLAR-12)

def polys(pred):
    out = []
    for wid, (refs, t) in ways.items():
        if pred(t):
            g = way_polygon(wid)
            if g is not None and g.area > 0:
                out.append((f'way/{wid}', t, g))
    for rid, (m, t) in rels.items():
        if t.get('type') == 'multipolygon' and pred(t):
            g = rel_polygon(rid)
            if g is not None and g.area > 0:
                out.append((f'relation/{rid}', t, g))
    return out

PRIVATE_GARDEN = {'private', 'residential', 'monastery'}

# ---------- strade con nome (per i toponimi) ----------
STREET_TYPES = {'primary', 'secondary', 'tertiary', 'residential', 'unclassified', 'pedestrian', 'living_street', 'service', 'footway'}
streets = []
for wid, (refs, t) in ways.items():
    if t.get('highway') in STREET_TYPES and t.get('name'):
        ln = way_line(wid)
        if ln is not None:
            streets.append((t['name'], ln, t['highway']))
street_tree = STRtree([s[1] for s in streets])

def nearest_street(g, maxd=60, main_only=False):
    idx = street_tree.query(g.buffer(maxd))
    best = None
    for i in idx:
        name, ln, hw = streets[i]
        if main_only and hw in ('service', 'footway'):
            continue
        d = ln.distance(g)
        if d <= maxd and (best is None or d < best[0]):
            best = (d, name)
    return best[1] if best else None

# ---------- quartieri ----------
places = [(t['name'], Point(TO_M(lo, la))) for _, (lo, la, t) in nodes.items() if t.get('place') in ('suburb', 'quarter', 'neighbourhood') and t.get('name')]
def quartiere(g):
    c = g.centroid
    return min(places, key=lambda p: p[1].distance(c))[0]

# ---------- 1. zone da aree cartografate ----------
cand = []
for src, t, g in polys(lambda t: t.get('leisure') == 'park'):
    if g.area >= 300:
        cand.append(('parco' if g.area >= 5000 or 'Parco' in t.get('name', '') else 'giardino', src, t, g, 0))
for src, t, g in polys(lambda t: t.get('leisure') == 'garden'):
    if t.get('access') == 'private' or t.get('garden:type') in PRIVATE_GARDEN:
        continue
    if g.area >= 300:
        cand.append(('giardino', src, t, g, 1))
for src, t, g in polys(lambda t: t.get('leisure') == 'playground'):
    if g.area >= 150 and t.get('access') != 'private':
        cand.append(('area gioco', src, t, g, 2))
for src, t, g in polys(lambda t: t.get('leisure') == 'dog_park'):
    if g.area >= 150:
        cand.append(('area cani', src, t, g, 2))
# prati: si uniscono i poligoni a contatto (spesso un prato è disegnato a pezzi)
grass = polys(lambda t: t.get('landuse') == 'grass' and t.get('access') != 'private')
gu = unary_union([g.buffer(1.5) for _, _, g in grass]).buffer(-1.5)
for part in getattr(gu, 'geoms', [gu]):
    if part.area >= 1500:
        srcs = [s for s, _, g in grass if g.intersects(part)]
        cand.append(('area verde', ';'.join(srcs[:5]), {}, part, 3))
for src, t, g in polys(lambda t: t.get('landuse') == 'flowerbed'):
    if g.area >= 150:
        cand.append(('aiuola', src, t, g, 4))

# priorità: parchi e giardini prima; una candidata che ricade per oltre il 30% in una zona già presa viene scartata
cand.sort(key=lambda c: (c[4], -c[3].area))
zones = []
taken = None
for typ, src, t, g, pr in cand:
    g = make_valid(g)
    if taken is not None:
        ov = g.intersection(taken).area / g.area
        if ov > 0.3:
            continue
        g = make_valid(g.difference(taken))
        if g.area < 150:
            continue
    zones.append(dict(tipologia=typ, fonte=src, tags=t, geom=g))
    taken = g if taken is None else unary_union([taken, g])

# ---------- 2. alberi stradali raggruppati per via ----------
tree_nodes = [(nid, Point(TO_M(lo, la)), t) for nid, (lo, la, t) in nodes.items() if t.get('natural') == 'tree']
zone_tree = STRtree([z['geom'] for z in zones])
street_trees = []
for nid, p, t in tree_nodes:
    if len(zone_tree.query(p.buffer(TOL), predicate='intersects')) == 0:
        street_trees.append((nid, p, t))

# ---------- 3. lotti: 7 settori dai centri delle zone e degli alberi ----------
pts = np.array([[z['geom'].centroid.x, z['geom'].centroid.y] for z in zones] + [[p.x, p.y] for _, p, _ in street_trees[::4]])
np.random.seed(7)
cent, lab = kmeans2(pts, 7, minit='++', seed=7)
bbox_ll = (11.11078, 46.04697, 11.1428, 46.0796)
x0, y0 = TO_M(bbox_ll[0], bbox_ll[1]); x1, y1 = TO_M(bbox_ll[2], bbox_ll[3])
frame = box(x0, y0, x1, y1)
vor = voronoi_diagram(MultiPoint([Point(c) for c in cent]), envelope=frame.buffer(500))
cells = []
for c in cent:
    for cell in vor.geoms:
        if cell.contains(Point(c)):
            cells.append(cell.intersection(frame)); break
# numerazione da nord-ovest a sud-est
order = sorted(range(7), key=lambda i: (-round(cent[i][1] / 900), cent[i][0]))
cells = [cells[i] for i in order]

def cell_of(g):
    return max(range(7), key=lambda i: cells[i].intersection(g).area if g.area > 0 else -cells[i].distance(g))

for z in zones:
    z['lotto'] = cell_of(z['geom'])

# viali: alberi per (via, lotto)
groups = collections.defaultdict(list)
for nid, p, t in street_trees:
    s = nearest_street(p, 30, main_only=True)
    if s:
        groups[(s, cell_of(p.buffer(0.5)))].append((nid, p, t))
for (s, lot), trees in groups.items():
    if len(trees) < 8:
        continue
    g = unary_union([p.buffer(6, quad_segs=4) for _, p, _ in trees])
    zones.append(dict(tipologia='viale alberato', fonte=f'alberi di {s}', tags={}, geom=g, lotto=lot, via=s))

# lotti coerenti: settore + zone proprie - zone degli altri lotti
lots = []
for i in range(7):
    own = unary_union([z['geom'] for z in zones if z['lotto'] == i])
    oth = unary_union([z['geom'] for z in zones if z['lotto'] != i])
    lots.append(make_valid(unary_union([cells[i], own]).difference(oth.difference(own))).intersection(frame.buffer(30)))

# ---------- 4. nomi delle zone ----------
used = collections.Counter()
for z in zones:
    t = z['tags']
    if t.get('name'):
        n = t['name']
    elif z['tipologia'] == 'viale alberato':
        n = f"Alberata di {z['via']}"
    else:
        s = nearest_street(z['geom'], 80, main_only=True) or nearest_street(z['geom'], 150)
        base = {'parco': 'Parco', 'giardino': 'Giardino', 'area gioco': 'Area gioco', 'area cani': 'Area cani',
                'area verde': 'Area verde', 'aiuola': 'Aiuola'}[z['tipologia']]
        n = f"{base} di {s}" if s else f"{base} {quartiere(z['geom'])}"
    n = n[0].upper() + n[1:]
    used[n] += 1
    z['nome'] = n
dup = collections.Counter()
for z in zones:
    if used[z['nome']] > 1:
        dup[z['nome']] += 1
        z['nome'] = f"{z['nome']} ({dup[z['nome']]})"

# ---------- 5. elementi ----------
def elem_nodes():
    for nid, (lo, la, t) in nodes.items():
        cat = tip = spec = None
        if t.get('natural') == 'tree':
            cat = 'albero'
            spec = t.get('species') or t.get('genus')
            tip = {'broadleaved': 'latifoglia', 'needleleaved': 'conifera'}.get(t.get('leaf_type'))
        elif t.get('amenity') == 'bench':
            cat, tip = 'panchina', 'panchina'
        elif t.get('leisure') == 'picnic_table':
            cat, tip = 'panchina', 'tavolo da picnic'
        elif t.get('amenity') in ('drinking_water', 'fountain'):
            cat, tip = 'fontana', 'fontanella' if t.get('amenity') == 'drinking_water' else 'fontana ornamentale'
        elif t.get('playground'):
            cat, tip = 'gioco', {'swing': 'altalena', 'slide': 'scivolo', 'seesaw': 'altalena a bilico', 'sandpit': 'sabbiera',
                                 'springy': 'gioco a molla', 'climbingframe': 'struttura per arrampicata', 'roundabout': 'giostra',
                                 'structure': 'struttura combinata'}.get(t['playground'], 'gioco')
        if cat:
            yield f'node/{nid}', cat, tip, spec, Point(TO_M(lo, la))
    for src, t, g in polys(lambda t: t.get('landuse') == 'flowerbed'):
        yield src, 'aiuola', 'aiuola', None, g.representative_point()

zone_tree = STRtree([z['geom'] for z in zones])
elements = []
for src, cat, tip, spec, p in elem_nodes():
    hit = list(zone_tree.query(p, predicate='intersects'))
    if not hit:
        hit = list(zone_tree.query(p.buffer(TOL), predicate='intersects'))
    if not hit:
        continue
    zi = min(hit, key=lambda i: zones[i]['geom'].centroid.distance(p))
    elements.append(dict(fonte=src, categoria=cat, tipologia=tip, specie=spec, zona=zi, p=p))
zone_elems = collections.Counter(e['zona'] for e in elements)
keep = [i for i, z in enumerate(zones) if z['tipologia'] != 'aiuola' or zone_elems[i] > 0 or z['geom'].area >= 300]

# ---------- 6. scrittura ----------
def gj(g, simplify=0.4):
    g = make_valid(g.simplify(simplify, preserve_topology=True))
    g = to_lonlat(g)
    if g.geom_type == 'GeometryCollection':
        g = unary_union([x for x in g.geoms if x.geom_type in ('Polygon', 'MultiPolygon')])
    parts = [orient(p) for p in getattr(g, 'geoms', [g]) if p.area > 0]
    m = mapping(parts[0] if len(parts) == 1 else unary_union(parts))
    def rnd(c):
        return [round(c[0], 7), round(c[1], 7)]
    def ring(r):
        out = []
        for c in r:
            c = rnd(c)
            if not out or out[-1] != c:
                out.append(c)
        return out
    def poly(rings):
        rs = [ring(r) for r in rings]
        return [r for r in rs if len(r) >= 4]
    if m['type'] == 'Polygon':
        out = {'type': 'Polygon', 'coordinates': poly(m['coordinates'])}
    else:
        out = {'type': 'MultiPolygon', 'coordinates': [p for p in (poly(q) for q in m['coordinates']) if p]}
    from shapely.geometry import shape
    sh = shape(out)
    if not sh.is_valid:  # l'arrotondamento a 7 decimali può rompere un anello: si ripara e si ripete
        fixed = make_valid(sh)
        if fixed.geom_type == 'GeometryCollection':
            fixed = unary_union([x for x in fixed.geoms if x.geom_type in ('Polygon', 'MultiPolygon')])
        return gj_ll(fixed)
    return out

def gj_ll(g):
    from shapely.ops import transform
    from geo import TO_M as _tm
    return gj(transform(_tm, g), 0)

# nome del lotto: il quartiere con più zone, senza ripetere quelli già usati
lot_names, usedq = [None] * 7, set()
counts = {i: collections.Counter(quartiere(z['geom']) for z in zones if z['lotto'] == i) for i in range(7)}
for i in sorted(range(7), key=lambda i: -max(counts[i].values())):
    q = next(q for q, _ in counts[i].most_common() if q not in usedq)
    usedq.add(q); lot_names[i] = q
lotti = [dict(codice=f'L{i+1}', nome=f'Lotto {i+1} – {lot_names[i]}', geometria=gj(lots[i], 1.0)) for i in range(7)]

newidx = {}
zone_out = []
by_lot = sorted(keep, key=lambda i: (zones[i]['lotto'], zones[i]['nome']))
for k, i in enumerate(by_lot, 1):
    z = zones[i]
    newidx[i] = f'Z-{k:03d}'
    rec = dict(codice=newidx[i], nome=z['nome'], tipologia=z['tipologia'], lotto=f"L{z['lotto']+1}",
               quartiere=quartiere(z['geom']), areaM2=round(z['geom'].area), geometria=gj(z['geom']),
               stato='grigio', approvata=True, fonteOsm=z['fonte'])
    if zone_elems[i] == 0:
        rec['composizioneDichiarata'] = 'prato' if z['tipologia'] in ('area verde', 'giardino', 'parco') else z['tipologia']
    zone_out.append(rec)

el_out = []
for k, e in enumerate(sorted([e for e in elements if e['zona'] in newidx], key=lambda e: (newidx[e['zona']], e['categoria'], e['fonte'])), 1):
    ll = to_lonlat(e['p'])
    el_out.append(dict(codice=f'E-{k:05d}', zona=newidx[e['zona']], categoria=e['categoria'], tipologia=e['tipologia'],
                       specie=e['specie'], posizione={'type': 'Point', 'coordinates': [round(ll.x, 7), round(ll.y, 7)]},
                       fonteOsm=e['fonte']))

os.makedirs(OUT, exist_ok=True)
for name, data in [('lotti', lotti), ('zone', zone_out), ('elementi', el_out)]:
    json.dump(data, open(os.path.join(OUT, f'{name}.json'), 'w'), ensure_ascii=False, indent=1)
# anteprima per GitHub, che mostra i file .geojson su una mappa
feats = [dict(type='Feature', geometry=l['geometria'], properties={'lotto': l['codice'], 'nome': l['nome'], 'stroke': '#555555', 'fill-opacity': 0.05}) for l in lotti]
feats += [dict(type='Feature', geometry=z['geometria'], properties={'codice': z['codice'], 'nome': z['nome'], 'tipologia': z['tipologia'], 'lotto': z['lotto'],
           'fill': '#7fbc41' if z['tipologia'] == 'viale alberato' else '#1b7837', 'stroke-width': 0.5}) for z in zone_out]
json.dump(dict(type='FeatureCollection', features=feats), open(os.path.join(OUT, 'anteprima.geojson'), 'w'), ensure_ascii=False)
print('zone', len(zone_out), collections.Counter(z['tipologia'] for z in zone_out))
print('per lotto', collections.Counter(z['lotto'] for z in zone_out))
print('elementi', len(el_out), collections.Counter(e['categoria'] for e in el_out))
print('lotti', [l['nome'] for l in lotti])
print('alberi stradali', len(street_trees))
