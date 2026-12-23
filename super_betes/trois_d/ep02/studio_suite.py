
# ------------------------------------------------------------ yeux paramétrables, tuyaux, feuilles
def m_iris(nom, iris, bord, pup=.42, blanc=(.62, .56, .50)):   # pup : taille de la pupille
    m = m_oeil(); m.name = nom; r = [n for n in m.node_tree.nodes if n.type == 'VALTORGB'][0]; E_ = r.color_ramp.elements
    for e, (p, c) in zip(E_, [(0, (.002, .002, .003)), (pup, (.002, .002, .003)), (pup + .03, tuple(x * .4 for x in iris)), ((pup + .88) / 2, iris), (.88, bord), (.94, (.006, .003, .002)), (.985, tuple(x * .72 for x in blanc)), (1, blanc)]): e.position = p; e.color = (*c, 1)
    return m
def oeil(parent, loc, rad, mat, c, lacet, teinte_p, nb=2600, long=.022):
    e = vide('orbite', parent); e.location = loc; e.rotation_euler = (0, 0, c * lacet); g = bosse('globe', (rad,) * 3, mat, e, (0, 0, 0)); LV = []
    for k in (1, -1):
        V, F = calotte(rad * 1.055); o = maille('paup', V, F, M_PAUP, e); mo = o.modifiers.new('s', 'SOLIDIFY'); mo.thickness = .012; LV.append(o)
        T3 = np.array([t for a_, b_, c_, d_ in F for t in ((a_, b_, c_), (a_, c_, d_))]); T3 = T3[np.linalg.norm(np.cross(V[T3[:, 1]] - V[T3[:, 0]], V[T3[:, 2]] - V[T3[:, 0]]), axis=1) > 1e-9]
        Piece('paup_f', V, T3, lambda P: np.tile(np.array(teinte_p), (len(P), 1)), nb, long, lambda P: np.c_[P[:, 0], np.full(len(P), .3), P[:, 2] * 0 - .6], o, chauve=lambda P: P[:, 2] < .012)
    return e, g, LV, c
def regard(O, lx, lz, haut, bas):   # haut / bas : angle d'ouverture des paupières (0 fermé .. 1 grand ouvert)
    e, g, (h, l), c = O; g.rotation_euler = (lz, 0, lx); h.rotation_euler = (.42 - 1.42 * haut, c * -.06, 0); l.rotation_euler = (math.pi + .30 + .52 * bas, 0, 0)
def bezier(P, n):   # courbe douce (Catmull-Rom) par les points P
    P = np.array(P, float); Q = np.vstack([2 * P[0] - P[1], P, 2 * P[-1] - P[-2]]); u = np.linspace(0, len(P) - 1 - 1e-6, n); i = u.astype(int); f = (u - i)[:, None]; a, b, c, d = Q[i], Q[i + 1], Q[i + 2], Q[i + 3]
    return .5 * (2 * b + (c - a) * f + (2 * a - 5 * b + 4 * c - d) * f ** 2 + (3 * b - a - 3 * c + d) * f ** 3)
def tuyau(P, ray, n=48, m=16, ecr=(1, 1), up=(0, .3, 1.)):   # tube de rayon variable ; ray = (abscisses, rayons)
    C = bezier(P, n); T = np.gradient(C, axis=0); T /= np.linalg.norm(T, axis=1, keepdims=True) + 1e-9; A = np.cross(T, np.array(up)); A /= np.linalg.norm(A, axis=1, keepdims=True) + 1e-9; B = np.cross(A, T); u = np.linspace(0, 1, n); r = np.interp(u, *ray); r[0] = r[-1] = .002; a = np.linspace(0, 2 * np.pi, m, endpoint=False)
    return (C[:, None] + r[:, None, None] * (A[:, None] * np.cos(a)[None, :, None] * ecr[0] + B[:, None] * np.sin(a)[None, :, None] * ecr[1])).reshape(-1, 3)
def f_tuyau(n=48, m=16): return [(i * m + j, i * m + (j + 1) % m, (i + 1) * m + (j + 1) % m, (i + 1) * m + j) for i in range(n - 1) for j in range(m)]
def bouge(o, V): o.data.vertices.foreach_set('co', V.ravel().astype(np.float32)); o.data.update()
def m_feuille(larg=.27, mat=None):   # feuille d'arbre ovale
    n, V, F = 9, [], []
    for i in range(n): t = i / (n - 1); w = larg * math.sin(math.pi * min(1, t * .95 + .04)) ** .75 * (1.12 - t * .5); V += [(-w, t, -.16 * t * t + .05), (0, t, -.16 * t * t), (w, t, -.16 * t * t + .05)]
    for i in range(n - 1):
        for j in range(2): a = i * 3 + j; F.append((a, a + 1, a + 4, a + 3))
    m = bpy.data.meshes.new('feuille'); m.from_pydata(V, [], F); m.polygons.foreach_set('use_smooth', [True] * len(F)); m.materials.append(mat); return m
def feuilles(mats, larg=.27): return [m_feuille(larg, m) for m in mats]
def mat_nu(m, rug): b = m.node_tree.nodes['Principled BSDF']; b.inputs['Roughness'].default_value = rug; b.inputs['Coat Weight'].default_value = 0; return m
V3 = lambda *a: np.array(a, float)

# ------------------------------------------------------------ monde, caméra, rendu
def ciel(bas=(.10, .13, .07), haut=(.86, .95, .92), force=.85):
    w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; N = w.node_tree; bg = N.nodes['Background'] if 'Background' in N.nodes else N.nodes.new('ShaderNodeBackground')
    tc = N.nodes.new('ShaderNodeTexCoord'); sx = N.nodes.new('ShaderNodeSeparateXYZ'); r = N.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position = .0; r.color_ramp.elements[0].color = (*bas, 1); r.color_ramp.elements[1].position = .55; r.color_ramp.elements[1].color = (*haut, 1)
    N.links.new(tc.outputs['Generated'], sx.inputs[0]); N.links.new(sx.outputs['Z'], r.inputs[0]); N.links.new(r.outputs[0], bg.inputs[0]); bg.inputs[1].default_value = force
    if not any(l.to_node.type == 'OUTPUT_WORLD' for l in N.links): N.links.new(bg.outputs[0], (N.nodes.get('World Output') or N.nodes.new('ShaderNodeOutputWorld')).inputs[0])
def camera(PC, voile=(1.2, 17)):
    global co
    cam = bpy.data.cameras.new('cam'); co = bpy.data.objects.new('cam', cam); col.objects.link(co); sc.camera = co
    cam.lens = PC['f']; cam.dof.use_dof = True; cam.dof.aperture_fstop = PC['f'] / 1000 / PC['d']; co.location = PC['p']; co.rotation_euler = (Vector(PC['c']) - Vector(PC['p'])).to_track_quat('-Z', 'Y').to_euler(); DP = (Vector(PC['fl']) - Vector(PC['p'])).length; cam.dof.focus_distance = DP
    for n_ in BRUMES: n_.inputs[1].default_value, n_.inputs[2].default_value = DP + voile[0], DP + voile[1]
    bpy.context.view_layer.update(); return co
def devant(u, v, dist, n, R, t, mes, rq, f):   # feuillage flou au premier plan ; u, v dans l'image (-1..1)
    w = 18 / f * dist; c0 = co.matrix_world @ Vector((u * w, v * w * 9 / 16, -dist))
    for k in range(n): o = inst(mes[rq.integers(len(mes))], c0 + Vector(rq.normal(size=3) * R * w), rq.random(3) * 6.28, t * w * (.7 + .6 * rq.random())); o.visible_shadow = False
def rendu(pose, acteurs, ombre=.45, marge=.05):   # acteurs : objets recalculés à chaque image, absents du décor
    from bpy_extras.object_utils import world_to_camera_view
    sc.render.engine = 'CYCLES'; cy = sc.cycles; cy.device = 'CPU'; cy.samples = SPP if MODE != 'decor' else int(os.environ.get('SPPD', 48)); cy.use_adaptive_sampling = True; cy.adaptive_threshold = float(os.environ.get('SEUIL', .08)); cy.adaptive_min_samples = 6; cy.use_denoising = True
    try: cy.denoiser = 'OPENIMAGEDENOISE'; cy.denoising_input_passes = 'RGB_ALBEDO_NORMAL'; cy.denoising_quality = 'BALANCED'
    except Exception as e: print('denoise', e)
    cy.max_bounces = 3; cy.diffuse_bounces = 2; cy.glossy_bounces = 2; cy.transmission_bounces = 2; cy.transparent_max_bounces = 4; cy.caustics_reflective = cy.caustics_refractive = False; cy.sample_clamp_indirect = 4
    r_ = sc.render; r_.use_persistent_data = True; r_.resolution_x, r_.resolution_y = LX, LY; r_.use_motion_blur = False; sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Medium High Contrast'; sc.view_settings.exposure = float(os.environ.get('EXPO', .25)); r_.image_settings.file_format = 'PNG'
    try: sc.cycles_curves.shape = 'RIBBONS'; sc.cycles_curves.subdivisions = 2
    except Exception as e: print(e)
    mailles = [o for o in acteurs if o.type == 'MESH' and len(o.data.vertices)]
    def zone():
        X = []
        for o in mailles:
            if o.hide_render: continue
            V = np.empty(len(o.data.vertices) * 3, np.float32); o.data.vertices.foreach_get('co', V); V = V.reshape(-1, 3)[::max(1, len(V) // 3 // 300)]; M = np.array(o.matrix_world); W = V @ M[:3, :3].T + M[:3, 3]; W = W[W[:, 2] > -1.5]; X.append(W)
        W = np.concatenate(X); g = W.copy(); g[:, 2] = 0; g[:, 0] += ombre * np.clip(W[:, 2], 0, 1.2); W = np.concatenate([W, g]); Mi = np.array(co.matrix_world.inverted()); C = W @ Mi[:3, :3].T + Mi[:3, 3]; C = C[C[:, 2] < -.5]; k = sc.camera.data.lens / 18; x = .5 + .5 * C[:, 0] / -C[:, 2] * k; y = .5 + .5 * C[:, 1] / -C[:, 2] * k * LX / LY
        e = marge * k / np.median(-C[:, 2]) * 1.6; return max(0, x.min() - e), min(1, x.max() + e), max(0, y.min() - e * 1.6), min(1, y.max() + e * 1.6)
    if MODE == 'animal': r_.use_border = r_.use_crop_to_border = True
    IM = []
    for m in LISTE.split(','): a = m.split('-'); IM += range(int(a[0]), int(a[-1]) + 1, int(a[1]) if len(a) == 3 else 1)
    for n in IM:
        f = os.path.join(OUT, f'{n:04d}.png')
        if os.path.exists(f) and 'REFAIRE' not in os.environ: continue
        t0 = time.time(); pose(n / FPS); bpy.context.view_layer.update()
        if MODE == 'decor':
            for o in acteurs: o.hide_render = True
        if MODE == 'animal':
            z = zone(); z = (round(z[0] * LX) / LX, round(z[1] * LX) / LX, round(z[2] * LY) / LY, round(z[3] * LY) / LY); r_.border_min_x, r_.border_max_x, r_.border_min_y, r_.border_max_y = z; open(f[:-3] + 'txt', 'w').write(' '.join(map(str, z)))
        t1 = time.time(); sc.render.filepath = f; bpy.ops.render.render(write_still=True); print(f'IMAGE {n} pose {t1 - t0:.1f}s rendu {time.time() - t1:.1f}s', flush=True)
