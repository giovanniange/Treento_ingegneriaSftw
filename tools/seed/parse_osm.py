"""Legge l'estratto OSM e salva nodi, way e relation in un pickle."""
import sys, pickle
from lxml import etree
nodes, ways, rels = {}, {}, {}
for ev, el in etree.iterparse(sys.argv[1], events=('end',), tag=('node','way','relation')):
    t = {c.get('k'): c.get('v') for c in el.findall('tag')}
    if el.tag == 'node':
        nodes[int(el.get('id'))] = (float(el.get('lon')), float(el.get('lat')), t)
    elif el.tag == 'way':
        ways[int(el.get('id'))] = ([int(n.get('ref')) for n in el.findall('nd')], t)
    else:
        rels[int(el.get('id'))] = ([(m.get('type'), int(m.get('ref')), m.get('role')) for m in el.findall('member')], t)
    el.clear()
pickle.dump((nodes, ways, rels), open(sys.argv[2], 'wb'))
print(len(nodes), len(ways), len(rels))
