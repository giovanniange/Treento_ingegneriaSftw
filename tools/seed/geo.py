"""Costruzione delle geometrie OSM in coordinate metriche (UTM 32N)."""
import pickle
from shapely.geometry import Polygon, LineString, Point, MultiPolygon
from shapely.ops import polygonize, linemerge, unary_union, transform
from shapely.validation import make_valid
from pyproj import Transformer

TO_M = Transformer.from_crs(4326, 32632, always_xy=True).transform
TO_LL = Transformer.from_crs(32632, 4326, always_xy=True).transform
import os
HERE = os.path.dirname(os.path.abspath(__file__))
nodes, ways, rels = pickle.load(open(os.path.join(HERE, "osm.pkl"), "rb"))

def pt(nid):
    lon, lat, _ = nodes[nid]
    return TO_M(lon, lat)

def way_coords(wid):
    refs, _ = ways[wid]
    if any(r not in nodes for r in refs):
        return None
    return [pt(r) for r in refs]

def way_polygon(wid):
    c = way_coords(wid)
    if not c or len(c) < 4 or c[0] != c[-1]:
        return None
    g = make_valid(Polygon(c))
    return g if not g.is_empty else None

def way_line(wid):
    c = way_coords(wid)
    return LineString(c) if c and len(c) >= 2 else None

def rel_polygon(rid):
    members, _ = rels[rid]
    outer, inner = [], []
    for typ, ref, role in members:
        if typ != 'way' or ref not in ways:
            continue
        ln = way_line(ref)
        if ln is None:
            continue
        (inner if role == 'inner' else outer).append(ln)
    if not outer:
        return None
    o = unary_union(list(polygonize(linemerge(outer))))
    if o.is_empty:
        return None
    if inner:
        i = unary_union(list(polygonize(linemerge(inner))))
        o = o.difference(i)
    g = make_valid(o)
    return g if not g.is_empty else None

def to_lonlat(g):
    return transform(TO_LL, g)
