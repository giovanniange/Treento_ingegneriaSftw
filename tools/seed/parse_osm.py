"""Legge l'estratto OSM (XML) e salva nodi, way e relation in un file pickle per gli altri script.

Uso: python parse_osm.py <estratto.osm> <uscita.pkl>
"""
import pickle
import sys

from lxml import etree


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    src, dst = sys.argv[1], sys.argv[2]
    nodes, ways, rels = {}, {}, {}
    for _, el in etree.iterparse(src, events=('end',), tag=('node', 'way', 'relation')):
        tags = {c.get('k'): c.get('v') for c in el.findall('tag')}
        if el.tag == 'node':
            nodes[int(el.get('id'))] = (float(el.get('lon')), float(el.get('lat')), tags)
        elif el.tag == 'way':
            ways[int(el.get('id'))] = ([int(n.get('ref')) for n in el.findall('nd')], tags)
        else:
            rels[int(el.get('id'))] = ([(m.get('type'), int(m.get('ref')), m.get('role')) for m in el.findall('member')], tags)
        el.clear()
    with open(dst, 'wb') as f:
        pickle.dump((nodes, ways, rels), f)
    print(f'{len(nodes)} nodi, {len(ways)} way, {len(rels)} relation')


if __name__ == '__main__':
    main()
