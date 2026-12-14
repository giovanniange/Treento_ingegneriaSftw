"""Genera gli User Flow di Treento (notazione degli Activity Diagram UML) con Graphviz.
Ogni flow è una lista di nodi e archi; l'output è in png/ e svg/, il sorgente .dot in src/."""
import os, subprocess, html, sys

STY = {
    'user':   dict(shape='box', style='rounded,filled', fillcolor='#dcebfb', color='#3a6ea5', fontcolor='#14273d'),
    'screen': dict(shape='box', style='rounded,filled', fillcolor='#fff3cf', color='#b38a1d', fontcolor='#2e2410'),
    'warn':   dict(shape='box', style='rounded,filled', fillcolor='#fbe0dc', color='#b3261e', fontcolor='#4a0f0b'),
    'ok':     dict(shape='box', style='rounded,filled', fillcolor='#dcf0e2', color='#2e7d4f', fontcolor='#123a22'),
    'dec':    dict(shape='diamond', style='filled', fillcolor='#ffffff', color='#3d4a52', fontcolor='#1d2327', margin='0.02'),
    'start':  dict(shape='point', width='0.24', color='#1d2327'),
    'end':    dict(shape='doublecircle', label='', style='filled', fillcolor='#1d2327', color='#1d2327', width='0.17', penwidth='1.4'),
    'link':   dict(shape='box', style='rounded,dashed,filled', fillcolor='#f4f4f2', color='#6f7a81', fontcolor='#3d4a52'),
    'note':   dict(shape='note', style='filled', fillcolor='#f4f4f2', color='#9aa3a8', fontcolor='#3d4a52', fontsize='11'),
}


def lab(text, fig=None):
    t = html.escape(text).replace('\n', '<br/>')
    if fig:
        t += '<br/><font point-size="10.5" color="#6f7a81"><i>%s</i></font>' % html.escape(fig)
    return '<%s>' % t


def dot(name, nodes, edges, lanes=None, rankdir='TB', extra=''):
    o = ['digraph "%s" {' % name,
         ' graph [rankdir=%s, splines=spline, nodesep=0.35, ranksep=0.32, fontname="Inter", bgcolor="white", pad=0.25, newrank=true %s];' % (rankdir, extra),
         ' node [fontname="Inter", fontsize=12.5, margin="0.16,0.07", penwidth=1.2];',
         ' edge [fontname="Inter", fontsize=11, color="#3d4a52", arrowsize=0.7, penwidth=1.1, fontcolor="#3d4a52"];']
    def node_line(n):
        nid, kind, text = n[0], n[1], n[2]
        fig = n[3] if len(n) > 3 else None
        attrs = dict(STY[kind])
        if kind not in ('start', 'end'):
            attrs['label'] = lab(text, fig)
        a = ', '.join('%s=%s' % (k, v if v.startswith('<') else '"%s"' % v) for k, v in attrs.items())
        return '  %s [%s];' % (nid, a)
    if lanes:
        in_lane = {nid for _, _, ids in lanes for nid in ids}
        for i, (lname, col, ids) in enumerate(lanes):
            o.append(' subgraph cluster_%d { label=<<b>%s</b>>; labeljust="c"; fontsize=14; style="filled"; fillcolor="%s"; color="#c9cfd3"; penwidth=1.2; margin=14;' % (i, html.escape(lname), col))
            for n in nodes:
                if n[0] in ids:
                    o.append(node_line(n))
            o.append(' }')
        for n in nodes:
            if n[0] not in in_lane:
                o.append(node_line(n))
    else:
        for n in nodes:
            o.append(node_line(n))
    outs = {e[0] for e in edges}
    for n in nodes:
        if n[1] == 'link' and n[0] not in outs:
            o.append('  %s_end [%s];' % (n[0], ', '.join('%s="%s"' % kv for kv in STY['end'].items())))
            edges = edges + [(n[0], n[0] + '_end')]
    for e in edges:
        a, b = e[0], e[1]
        g = e[2] if len(e) > 2 else None
        at = []
        if g:
            at.append('xlabel=<<font color="#1d2327">[%s]</font>>' % html.escape(g).replace('\n', '<br/>'))
        if len(e) > 3:
            at.append(e[3])
        o.append(' %s -> %s [%s];' % (a, b, ', '.join(at)))
    o.append('}')
    return '\n'.join(o)


def render(name, src):
    os.makedirs('src', exist_ok=True); os.makedirs('png', exist_ok=True); os.makedirs('svg', exist_ok=True)
    open('src/%s.dot' % name, 'w').write(src)
    subprocess.run(['dot', '-Tpng', '-Gdpi=170', 'src/%s.dot' % name, '-o', 'png/%s.png' % name], check=True)
    subprocess.run(['dot', '-Tsvg', 'src/%s.dot' % name, '-o', 'svg/%s.svg' % name], check=True)
    print('ok', name)


FLOWS = {}


def flow(name):
    def d(f):
        FLOWS[name] = f
        return f
    return d


if __name__ == '__main__':
    import gen as G
    import flows  # noqa: F401  (registra i flow in gen.FLOWS)
    only = sys.argv[1:]
    for n, f in G.FLOWS.items():
        if not only or any(o in n for o in only):
            render(n, f())
