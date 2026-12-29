"""Geometrie OSM in coordinate metriche (UTM 32N, EPSG:32632) e conversione in GeoJSON WGS84."""
import os
import pickle

import numpy as np

from pyproj import Transformer
from shapely import transform as shp_transform
from shapely.geometry import LineString, Polygon, mapping
from shapely.geometry.polygon import orient
from shapely.ops import linemerge, polygonize, unary_union
from shapely.validation import make_valid

HERE = os.path.dirname(os.path.abspath(__file__))
_TO_M = Transformer.from_crs(4326, 32632, always_xy=True)
_TO_LL = Transformer.from_crs(32632, 4326, always_xy=True)


def to_m(g):
    return shp_transform(g, lambda c: np.column_stack(_TO_M.transform(c[:, 0], c[:, 1])))


def to_ll(g):
    return shp_transform(g, lambda c: np.column_stack(_TO_LL.transform(c[:, 0], c[:, 1])))


def xy_m(lon, lat):
    return _TO_M.transform(lon, lat)


def polygonal(g):
    """Solo le parti poligonali di una geometria (make_valid e difference possono produrre linee e punti)."""
    if g is None or g.is_empty:
        return None
    if g.geom_type in ('Polygon', 'MultiPolygon'):
        return g
    if g.geom_type == 'GeometryCollection':
        parts = [p for p in g.geoms if p.geom_type in ('Polygon', 'MultiPolygon')]
        return unary_union(parts) if parts else None
    return None


class Osm:
    def __init__(self, pkl=None):
        with open(pkl or os.path.join(HERE, 'osm.pkl'), 'rb') as f:
            self.nodes, self.ways, self.rels = pickle.load(f)

    def _coords(self, wid):
        refs, _ = self.ways[wid]
        if any(r not in self.nodes for r in refs):
            return None
        return [xy_m(self.nodes[r][0], self.nodes[r][1]) for r in refs]

    def way_polygon(self, wid):
        c = self._coords(wid)
        if not c or len(c) < 4 or c[0] != c[-1]:
            return None
        return polygonal(make_valid(Polygon(c)))

    def way_line(self, wid):
        c = self._coords(wid)
        return LineString(c) if c and len(c) >= 2 else None

    def rel_polygon(self, rid):
        members, _ = self.rels[rid]
        outer, inner = [], []
        for typ, ref, role in members:
            if typ != 'way' or ref not in self.ways:
                continue
            ln = self.way_line(ref)
            if ln is not None:
                (inner if role == 'inner' else outer).append(ln)
        if not outer:
            return None
        g = unary_union(list(polygonize(linemerge(outer))))
        if inner:
            g = g.difference(unary_union(list(polygonize(linemerge(inner)))))
        return polygonal(make_valid(g))


def round_ll(g, nd=7):
    """Arrotonda le coordinate WGS84 a nd decimali (circa 1 cm) e ripara la geometria se l'arrotondamento la rompe."""
    for _ in range(3):
        g = shp_transform(g, lambda c: c.round(nd))
        if g.is_valid:
            return g
        g = polygonal(make_valid(g))
    raise ValueError('geometria non riparabile dopo l\'arrotondamento')


def geojson(g_ll):
    """GeoJSON di un poligono già arrotondato: anelli esterni antiorari, senza vertici ripetuti consecutivi."""
    parts = [orient(p) for p in getattr(g_ll, 'geoms', [g_ll])]
    m = mapping(parts[0] if len(parts) == 1 else unary_union(parts))

    def ring(r):
        out = []
        for c in r:
            c = [round(c[0], 7), round(c[1], 7)]
            if not out or out[-1] != c:
                out.append(c)
        return out
    if m['type'] == 'Polygon':
        return {'type': 'Polygon', 'coordinates': [ring(r) for r in m['coordinates']]}
    return {'type': 'MultiPolygon', 'coordinates': [[ring(r) for r in p] for p in m['coordinates']]}
