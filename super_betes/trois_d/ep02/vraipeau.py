# Peau réaliste commune à tous les animaux : marbrures, pores, brillance irrégulière, attachés à la position au repos
from studio import *
def repos(o, V, tube=None):   # le grain suit la peau quand elle bouge ; tube = (rangs, points par rang) pour un tube encore sans forme
    V = np.asarray(V, float)
    if tube: n, m = tube; u = np.repeat(np.linspace(0, 1, n), m); a = np.tile(np.linspace(0, 2 * np.pi, m, endpoint=False), n); V = np.c_[.07 * np.cos(a), 2.4 * u, .07 * np.sin(a)]
    a = o.data.attributes.new('repos', 'FLOAT_VECTOR', 'POINT'); a.data.foreach_set('vector', V.ravel().astype(np.float32)); return o
def realiste(m, taches=5., fin=38., pores=140., contraste=.30, relief=.35, creux=0., rug=None):   # vraie peau : marbrures à plusieurs échelles, pores, brillance irrégulière
    n = m.node_tree; L = n.links.new; N = n.nodes.new; b = n.nodes['Principled BSDF']; at = [x for x in n.nodes if x.type == 'ATTRIBUTE'][0]; r = N('ShaderNodeAttribute'); r.attribute_name = 'repos'
    def bruit_(ech, det, rg=.62): t = N('ShaderNodeTexNoise'); t.inputs['Scale'].default_value = ech; t.inputs['Detail'].default_value = det; t.inputs['Roughness'].default_value = rg; L(r.outputs['Vector'], t.inputs['Vector']); return t.outputs[0]
    def plage(s, a, b_, c, d): p = N('ShaderNodeMapRange'); [setattr(p.inputs[i], 'default_value', v) for i, v in ((1, a), (2, b_), (3, c), (4, d))]; L(s, p.inputs[0]); return p.outputs[0]
    def op(o, a, b_): p = N('ShaderNodeMath'); p.operation = o; L(a, p.inputs[0]); (L(b_, p.inputs[1]) if hasattr(b_, 'links') else setattr(p.inputs[1], 'default_value', b_)); return p.outputs[0]
    n1, n2 = bruit_(taches, 7), bruit_(fin, 5); v = N('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value = pores; L(r.outputs['Vector'], v.inputs['Vector']); k = op('MULTIPLY', plage(n1, .32, .68, 1 - contraste, 1 + contraste * .8), plage(n2, .30, .70, 1 - contraste * .7, 1 + contraste * .5)); k = op('MULTIPLY', k, plage(v.outputs['Distance'], 0, .7, 1.08, .86)); mu = N('ShaderNodeVectorMath'); mu.operation = 'SCALE'; L(at.outputs['Color'], mu.inputs[0]); L(k, mu.inputs['Scale'])
    for l in [l for l in n.links if l.from_node == at and l.to_node != mu]: q = l.to_socket; n.links.remove(l); L(mu.outputs[0], q)
    h = op('ADD', op('MULTIPLY', v.outputs['Distance'], -.55 if not creux else .55), op('MULTIPLY', n2, .9)); bp = N('ShaderNodeBump'); bp.inputs['Strength'].default_value = relief; bp.inputs['Distance'].default_value = .012; L(h, bp.inputs['Height']); L(bp.outputs[0], b.inputs['Normal']); rg = rug or b.inputs['Roughness'].default_value; L(plage(n2, .3, .7, rg - .13, min(rg + .16, .98)), b.inputs['Roughness']); return m
