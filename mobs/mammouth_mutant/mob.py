# MAMMOUTH MUTANT: a war mammoth rotted by toxic waste. One tusk regrew as green crystal, cysts
# glow on its back, two stinger tendrils sprout from its shoulders. Boss, ~16 studs at the hump.
# Units: metres, Z up, front = -Y, the mob's left = +X. STUDS 4. Clips at 60 fps.
import math
import motion as M
S, C_, TAU, PI = math.sin, math.cos, math.tau, math.pi
EASE = lambda u: u * u * (3 - 2 * u)
CL = lambda u: max(0.0, min(1.0, u))

NAME = 'MammouthMutant'
STUDS = 4.0
FPS = 60

# Fur: one brown in four tones (FL tops / FM main / FD shade / FU underside). Sick grey hide.
# Ivory. Toxic green: GL lit (cysts, crystal tip, mouth), EY eyes, GM/GD slime, CR/CL crystal.
PALETTE = dict(
    FL='8f6038', FM='6b4329', FD='4a2d1c', FU='301d10',
    SK='625a68', SD='433c49', IV='ece2c4', ID='c2b48c', NL='d6ceb4',
    GL='7dff2a', EY='d4ff3a', GM='4fc41e', GD='2b7a16', CR='37d24a', CL='b9ff86',
    MD='2a1216', RD='7c2b3a', BK='14110e', WD='7a5a34', IR='5d6166')
GLOW = {'GL', 'EY'}
NOSTUD = ('IV', 'ID', 'NL', 'CR', 'CL', 'EY', 'BK', 'IR', 'GL')

MOB = dict(
    id='mammouth_mutant', name='Mammouth Mutant', accent='#7dff2a', kind='boss',
    tag='boss mutant toxique · 16 studs',
    weapon=['tusk.L', 'tusk.R'],
    hits={'Attack': dict(win=(30, 44), shape='cone', deg=130, note='fauchage des défenses, de droite à gauche'),
          'Attack2': dict(win=(40, 70), shape='line', w=5, range=26, note='jet de boue toxique par la trompe'),
          'Special': dict(win=(96, 106), shape='circle', range=15, note='onde toxique : il retombe des deux antérieurs')},
    moves={
        'Idle': "souffle lourd, la trompe pend et se balance ; une fois par boucle il gratte deux fois le sol de l'antérieur droit, tête basse",
        'Walk': "amble à quatre temps, une patte après l'autre, la bosse et les kystes arrivent en retard",
        'Run': "charge au trot, tête basse, défenses en avant, trompe relevée, queue dressée",
        'TurnL': "pivote sur place en levant les quatre pattes l'une après l'autre, la tête part la première",
        'TurnR': "pivote sur place en levant les quatre pattes l'une après l'autre, la tête part la première",
        'Attack': "arme la tête basse sur sa droite, puis fauche tout le devant de ses défenses, de droite à gauche ; la trompe part à l'opposé",
        'Attack2': "se cale en arrière, tend la trompe à l'horizontale comme un canon et crache un long jet toxique qui le fait reculer par à-coups",
        'Special': "se cabre debout sur les postérieurs, bat l'air des antérieurs, puis retombe de tout son poids : onde toxique tout autour",
        'Hit': "la tête est chassée sur sa droite, un antérieur recule, il s'ébroue et souffle par la trompe",
        'Death': "titube en arrière, l'arrière-train lâche : il s'assoit lourdement, lève la trompe pour un dernier barrissement faible, puis les antérieurs cèdent ; il s'abat à plat ventre, la défense de cristal casse net sur le sol et vole au loin, les tentacules retombent l'un après l'autre",
        'Spawn': "sort de terre : la trompe dressée et les défenses percent d'abord, il hisse l'avant-train, arrache ses postérieurs du sol, puis s'ébroue de tout le corps",
        'Enrage': "martèle le sol d'un antérieur puis de l'autre, secoue la tête et barrit : les tentacules se dressent, les kystes gonflent"},
    sinks=['Spawn'])
MOB['voice'] = dict(cry='trumpet', matter='fur', step='heavy', weapon='gore', element='poison', pitch=0.85,
                    spawn='burst', death='echo', treat='cavern')   # it comes up through the ground; a last call that keeps coming back
MOB['fx'] = dict(style='rock', spawn='burst', death='crumble')

# ------------------------------------------------------------------ skeleton
BODYP = (0.0, 0.9, 2.2)                       # the trunk pivots near the hips: it can rear up
HEADP = (0.0, -1.35, 2.75)
T0, T1, T2, T3, T4 = (0, -2.2, 2.5), (0, -2.5, 1.9), (0, -2.6, 1.3), (0, -2.55, 0.8), (0, -2.45, 0.42)
TUSKP = {'L': (0.38, -2.05, 2.2), 'R': (-0.38, -2.05, 2.2)}
ANK = 0.22
LEGS = {'FL': (0.62, -0.95, 2.05, 0.93, 0.90), 'FR': (-0.62, -0.95, 2.05, 0.93, 0.90),
        'HL': (0.58, 1.15, 1.95, 0.88, 0.85), 'HR': (-0.58, 1.15, 1.95, 0.88, 0.85)}
FOOT = dict(toe=0.30, heel=0.26, ankle=ANK)
TRUNK = ('trunk.1', 'trunk.2', 'trunk.3', 'trunk.4')

BONES = [('root', (0, 0, 0), (0, 0, 0.3), None),
         ('body', BODYP, (0, 0.9, 2.8), 'root'),
         ('hump', (0, -0.4, 3.15), (0, -0.4, 3.8), 'body'),
         ('head', HEADP, (0, -2.0, 2.7), 'body'),
         ('jaw', (0, -1.55, 2.15), (0, -2.05, 2.05), 'head'),
         ('trunk.1', T0, T1, 'head'), ('trunk.2', T1, T2, 'trunk.1'),
         ('trunk.3', T2, T3, 'trunk.2'), ('trunk.4', T3, T4, 'trunk.3'),
         ('tusk.L', TUSKP['L'], (0.62, -2.6, 1.55), 'head'),
         ('tusk.R', TUSKP['R'], (-0.62, -2.6, 1.55), 'head'),
         ('ear.L', (0.55, -1.6, 3.0), (0.6, -1.2, 2.8), 'head'),
         ('ear.R', (-0.55, -1.6, 3.0), (-0.6, -1.2, 2.8), 'head'),
         ('tail.1', (0, 1.8, 2.45), (0, 2.0, 1.85), 'body'),
         ('tail.2', (0, 2.0, 1.85), (0, 2.05, 1.3), 'tail.1'),
         ('cyst.A', (0.40, -0.25, 3.55), (0.5, -0.25, 3.9), 'hump'),
         ('cyst.B', (-0.60, 0.65, 2.9), (-0.7, 0.65, 3.2), 'body'),
         ('cyst.C', (0.50, 1.35, 2.7), (0.55, 1.35, 3.0), 'body'),
         ('whip.L1', (0.52, -1.0, 3.0), (0.78, -1.05, 3.7), 'body'),
         ('whip.L2', (0.78, -1.05, 3.7), (0.88, -1.3, 4.3), 'whip.L1'),
         ('whip.R1', (-0.52, -1.0, 3.0), (-0.78, -1.05, 3.7), 'body'),
         ('whip.R2', (-0.78, -1.05, 3.7), (-0.88, -1.3, 4.3), 'whip.R1'),
         ('fur.L', (0.93, -0.3, 1.8), (0.95, -0.3, 1.1), 'body'),
         ('fur.R', (-0.93, -0.3, 1.8), (-0.95, -0.3, 1.1), 'body')]
for _n, (_x, _y, _z, _l1, _l2) in LEGS.items():
    BONES += [('legU.' + _n, (_x, _y, _z), (_x, _y, _z - _l1), 'body'),
              ('legF.' + _n, (_x, _y, _z - _l1), (_x, _y, ANK), 'legU.' + _n),
              ('foot.' + _n, (_x, _y, ANK), (_x, _y - 0.2, 0.05), 'legF.' + _n)]


def build(K):
    span, sym, limb, box = K.span, K.sym, K.limb, K.box

    # ---------------- legs: shaggy columns on round grey feet ----------------
    for n, (x, y, z, l1, l2) in LEGS.items():
        sx = 1 if x > 0 else -1
        front = n[0] == 'F'
        u, f, ft = 'legU.' + n, 'legF.' + n, 'foot.' + n
        kz = z - l1
        w = 0.27 if front else 0.29
        span(y - 0.30, y + 0.30, x - w, x + w, kz - 0.04, z + 0.12, 'FM', u)             # upper leg
        span(y + 0.30, y + 0.34, x - w + 0.04, x + w - 0.04, kz + 0.05, z, 'FD', u)      # shade behind
        span(y - 0.34, y - 0.30, x - w + 0.06, x + w - 0.06, kz + 0.25, z - 0.2, 'FL', u)
        for i, dl in enumerate((0.0, 0.10, 0.04)):                                       # shag over the knee
            x0 = x - w + i * (2 * w / 3)
            span(y - 0.33, y + 0.33, x0, x0 + 2 * w / 3, kz - 0.16 - dl, kz + 0.02, 'FD', u)
        span(y - 0.25, y + 0.25, x - 0.23, x + 0.23, ANK - 0.02, kz + 0.06, 'FM', f)     # lower leg
        span(y + 0.25, y + 0.29, x - 0.19, x + 0.19, ANK + 0.05, kz, 'FD', f)
        span(y - 0.29, y - 0.25, x - 0.17, x + 0.17, ANK + 0.2, kz - 0.1, 'FL', f)
        span(y - 0.28, y + 0.28, x - 0.26, x + 0.26, ANK + 0.02, ANK + 0.22, 'FU', f)    # fetlock fringe
        span(y - 0.30, y + 0.26, x - 0.28, x + 0.28, 0.0, 0.30, 'SK', ft)                # foot
        span(y - 0.33, y + 0.29, x - 0.25, x + 0.25, 0.0, 0.14, 'SD', ft)                # sole rim
        for i in (-1, 0, 1):                                                             # three nails
            span(y - 0.36, y - 0.33, x + i * 0.17 - 0.06, x + i * 0.17 + 0.06, 0.0, 0.13, 'NL', ft)
        if n == 'FR':                                                                    # the sick leg
            span(y - 0.345, y - 0.30, x - 0.05, x + 0.03, kz + 0.1, z - 0.25, 'GM', u)
            span(y - 0.345, y - 0.30, x + 0.03, x + 0.16, kz + 0.45, kz + 0.53, 'GM', u)
            span(y - 0.38, y - 0.30, x - 0.2, x - 0.02, kz - 0.02, kz + 0.2, 'GL', u)    # a cyst on the knee
            span(y - 0.295, y - 0.25, x - 0.02, x + 0.05, ANK + 0.3, kz - 0.05, 'GM', f)
        if n == 'HL':                                                                    # a broken shackle
            span(y - 0.275, y + 0.275, x - 0.255, x + 0.255, ANK + 0.24, ANK + 0.36, 'IR', f)
            span(y - 0.33, y - 0.275, x + 0.02, x + 0.12, ANK + 0.12, ANK + 0.3, 'IR', f)
            span(y - 0.36, y - 0.3, x + 0.0, x + 0.14, ANK + 0.04, ANK + 0.14, 'IR', f)

    # ---------------- the trunk of the body: high shoulders, sloping rump ----------------
    slabs = ((1.15, 1.80, 0.70, 1.60, 2.70), (0.35, 1.15, 0.84, 1.50, 2.90),
             (-0.85, 0.35, 0.92, 1.42, 3.15), (-1.45, -0.85, 0.80, 1.60, 3.05))
    for y0, y1, hw, z0, z1 in slabs:
        span(y0, y1, -hw, hw, z0, z1, 'FM', 'body')
        span(y0 + 0.05, y1 - 0.05, -hw + 0.14, hw - 0.14, z1, z1 + 0.07, 'FL', 'body')   # light on top
        span(y0 + 0.05, y1 - 0.05, -hw + 0.12, hw - 0.12, z0 - 0.09, z0, 'FU', 'body')   # dark belly
        n = max(2, int(round((y1 - y0) / 0.22)))
        for i in range(n):                                                               # shag hanging off the belly line
            a, b = y0 + (y1 - y0) * i / n, y0 + (y1 - y0) * (i + 1) / n
            dl = (0.16, 0.30, 0.08, 0.24, 0.12)[i % 5]
            sym(a, b, hw - 0.03, hw + 0.035, z0 - dl, z0 + 0.34, 'FD', 'body')
        for i in range(n):                                                               # a second, lighter row higher up
            a, b = y0 + (y1 - y0) * i / n, y0 + (y1 - y0) * (i + 1) / n
            dl = (0.10, 0.02, 0.16, 0.06)[i % 4]
            sym(a, b, hw - 0.02, hw + 0.03, z1 - 0.62 - dl, z1 - 0.3, 'FL', 'body')
    span(1.80, 1.86, -0.6, 0.6, 1.75, 2.6, 'FD', 'body')                                 # rump
    span(-1.6, -1.3, -0.62, 0.62, 2.0, 3.0, 'FD', 'body')                                # neck ruff
    for i in range(6):                                                                   # mane under the neck
        x0 = -0.6 + i * 0.2
        span(-1.52, -1.3, x0, x0 + 0.2, 1.72 - (0.2, 0.05, 0.28, 0.1, 0.24, 0.02)[i], 2.0, 'FU', 'body')

    # the wound on the left flank: ribs showing, something lit behind them
    span(-0.55, 0.20, 0.915, 0.94, 1.95, 2.62, 'MD', 'body')
    span(-0.45, 0.10, 0.93, 0.955, 2.05, 2.52, 'GL', 'body')
    span(-0.58, 0.23, 0.93, 0.97, 2.62, 2.70, 'RD', 'body')
    span(-0.58, 0.23, 0.93, 0.97, 1.88, 1.95, 'RD', 'body')
    for i in range(4):
        y0 = -0.47 + i * 0.165
        span(y0, y0 + 0.075, 0.95, 1.0, 1.98, 2.6, 'ID', 'body')
    # green veins on the right flank
    span(-0.7, -0.62, -0.955, -0.92, 2.0, 2.9, 'GM', 'body')
    span(-0.62, -0.2, -0.955, -0.92, 2.42, 2.5, 'GM', 'body')
    span(-0.28, -0.2, -0.955, -0.92, 1.9, 2.42, 'GM', 'body')
    span(0.5, 0.57, -0.875, -0.84, 2.0, 2.75, 'GD', 'body')
    # crystal growing along the spine
    for (y, x, L, w, d) in ((0.5, 0.05, 0.62, 0.26, (0.1, 0.25, 1)), (0.85, -0.12, 0.46, 0.2, (-0.2, 0.3, 1)),
                            (1.25, 0.06, 0.5, 0.22, (0.1, 0.45, 1)), (1.6, -0.05, 0.34, 0.16, (0, 0.6, 1))):
        K.spike((x, y, 2.9 if y < 1.15 else 2.7), d, L, w, 'CR', 'CL', 'body')
    # hunters' spears broken off in its back
    for (a, b) in (((-0.3, 0.2, 3.1), (-0.75, 0.55, 3.9)), ((0.3, 0.95, 2.85), (0.62, 1.3, 3.55)),
                   ((-0.2, 1.5, 2.65), (-0.3, 1.95, 3.2))):
        K.cyl(a, b, 0.045, 'WD', 'body')
        m = tuple(a[i] + (b[i] - a[i]) * 0.8 for i in range(3))
        K.cyl(m, tuple(a[i] + (b[i] - a[i]) * 0.9 for i in range(3)), 0.065, 'IR', 'body')
    # a torn harness strap with a ring
    span(-0.2, -0.05, -0.935, 0.935, 1.40, 3.17, 'FU', 'body')
    sym(-0.24, -0.01, 0.935, 0.975, 2.75, 2.95, 'IR', 'body')

    # ---------------- hump ----------------
    span(-1.2, 0.2, -0.62, 0.62, 3.1, 3.6, 'FM', 'hump')
    span(-0.98, -0.08, -0.44, 0.44, 3.6, 3.88, 'FL', 'hump')
    span(-0.8, -0.3, -0.26, 0.26, 3.88, 4.0, 'FL', 'hump')
    for i in range(6):
        a = -1.2 + i * 0.233
        sym(a, a + 0.233, 0.6, 0.66, 2.98 - (0.05, 0.16, 0.0, 0.12, 0.2, 0.06)[i], 3.5, 'FD', 'hump')
    span(0.2, 0.26, -0.5, 0.5, 3.0, 3.5, 'FD', 'hump')
    K.spike((-0.15, -0.55, 3.95), (-0.15, 0.2, 1), 0.8, 0.3, 'CR', 'CL', 'hump')
    K.spike((0.12, -0.2, 3.85), (0.25, 0.4, 1), 0.55, 0.22, 'CR', 'CL', 'hump')
    K.spike((-0.3, -0.9, 3.85), (-0.4, -0.3, 1), 0.42, 0.18, 'CR', 'CL', 'hump')

    # ---------------- cysts: lit sacs held in strips of hide ----------------
    for bone, (cx, cy, cz), s in (('cyst.A', (0.52, -0.25, 3.78), 0.46), ('cyst.B', (-0.68, 0.65, 3.02), 0.40),
                                  ('cyst.C', (0.52, 1.35, 2.86), 0.32)):
        h = s / 2
        span(cy - h, cy + h, cx - h, cx + h, cz - h, cz + h, 'GL', bone)
        span(cy - h - 0.03, cy + h + 0.03, cx - 0.05, cx + 0.05, cz - h - 0.02, cz + h + 0.03, 'GD', bone)
        span(cy - 0.05, cy + 0.05, cx - h - 0.03, cx + h + 0.03, cz - h - 0.02, cz + h + 0.03, 'GD', bone)
        span(cy - h - 0.06, cy + h + 0.06, cx - h - 0.06, cx + h + 0.06, cz - h - 0.08, cz - h + 0.06, 'SD', bone)
        span(cy + h - 0.08, cy + h + 0.1, cx - h - 0.1, cx - h + 0.1, cz - h, cz - h + 0.2, 'GM', bone)

    # ---------------- tendrils with stingers ----------------
    for sx, s in K.sides():
        a, b, c = (0.52 * sx, -1.0, 3.0), (0.78 * sx, -1.05, 3.7), (0.88 * sx, -1.3, 4.3)
        limb(a, b, 0.2, 0.2, 'SK', 'whip.%s1' % s)
        limb((0.52 * sx, -1.0, 2.95), (0.6 * sx, -1.02, 3.2), 0.28, 0.28, 'SD', 'whip.%s1' % s)
        limb(b, c, 0.15, 0.15, 'SK', 'whip.%s2' % s)
        limb((0.80 * sx, -1.1, 3.82), (0.83 * sx, -1.17, 3.99), 0.19, 0.19, 'GM', 'whip.%s2' % s)
        K.spike(c, (0.15 * sx, -0.6, 0.7), 0.42, 0.2, 'CR', 'CL', 'whip.%s2' % s)
        box((0.88 * sx, -1.3, 4.3), (0.22, 0.22, 0.22), 'GL', 'whip.%s2' % s)

    # ---------------- flank curtains of fur (they sway) ----------------
    for sx, s in K.sides():
        for i in range(7):
            a = -0.82 + i * 0.165
            ln = (0.62, 0.86, 0.5, 0.78, 0.92, 0.58, 0.72)[i]
            x0, x1 = (0.925 * sx, 0.985 * sx)
            span(a, a + 0.165, x0, x1, 1.82 - ln, 1.82, 'FU' if i % 2 else 'FD', 'fur.' + s)

    # ---------------- head: high dome, small furious eyes, a third one that should not be there ----------------
    span(-2.15, -1.30, -0.55, 0.55, 2.15, 3.20, 'FM', 'head')
    span(-2.05, -1.42, -0.44, 0.44, 3.20, 3.50, 'FM', 'head')
    span(-1.95, -1.52, -0.3, 0.3, 3.50, 3.66, 'FL', 'head')
    span(-1.85, -1.65, -0.14, 0.14, 3.66, 3.80, 'FL', 'head')
    span(-2.19, -2.15, -0.42, 0.42, 2.28, 2.92, 'SK', 'head')                            # bare face
    span(-2.24, -2.15, -0.52, 0.52, 2.92, 3.06, 'FD', 'head')                            # brow
    for i, (xa, xb, dz) in enumerate(((0.36, 0.5, 0.0), (0.22, 0.36, -0.05), (0.1, 0.22, -0.1))):   # a glare
        sym(-2.25, -2.19, xa, xb, 2.86 + dz, 2.94 + dz, 'FD', 'head')
    sym(-2.215, -2.19, 0.2, 0.46, 2.66, 2.84, 'BK', 'head')
    sym(-2.235, -2.215, 0.25, 0.42, 2.70, 2.80, 'EY', 'head')
    span(-2.09, -2.05, -0.26, 0.08, 3.22, 3.44, 'BK', 'head')                            # third eye
    span(-2.115, -2.09, -0.2, 0.02, 3.26, 3.40, 'EY', 'head')
    span(-2.1, -2.05, -0.3, -0.26, 3.2, 3.46, 'RD', 'head')
    span(-2.1, -2.05, 0.08, 0.12, 3.2, 3.46, 'RD', 'head')
    span(-2.2, -2.15, -0.5, -0.42, 2.3, 2.9, 'GM', 'head')                               # a vein down the face
    span(-2.2, -2.15, -0.42, -0.3, 2.42, 2.5, 'GM', 'head')
    for i in range(4):                                                                   # cheek shag
        a = -2.0 + i * 0.16
        sym(a, a + 0.16, 0.55, 0.62, 2.1 - (0.1, 0.25, 0.05, 0.2)[i], 2.85, 'FD', 'head')
    span(-1.34, -1.26, -0.5, 0.5, 2.3, 3.1, 'FD', 'head')
    span(-2.32, -2.15, -0.3, 0.3, 2.25, 2.72, 'SK', 'head')                              # root of the trunk
    span(-2.34, -2.32, -0.22, 0.22, 2.5, 2.56, 'SD', 'head')
    sym(-2.27, -1.95, 0.25, 0.53, 2.04, 2.36, 'SD', 'head')                              # tusk sockets
    span(-2.0, -1.55, -0.24, 0.24, 2.10, 2.16, 'GL', 'head')                             # the glow in its mouth
    # jaw
    span(-2.08, -1.5, -0.3, 0.3, 1.9, 2.1, 'FD', 'jaw')
    span(-2.12, -2.08, -0.24, 0.24, 1.94, 2.1, 'SK', 'jaw')
    span(-2.0, -1.6, -0.2, 0.2, 1.8, 1.9, 'FU', 'jaw')
    for (xa, ln) in ((-0.2, 0.3), (0.08, 0.2), (0.2, 0.36)):                             # drool
        span(-2.1, -2.04, xa, xa + 0.07, 1.94 - ln, 1.96, 'GM', 'jaw')

    # ears: the right one torn
    span(-1.62, -1.02, 0.55, 0.63, 2.5, 3.08, 'FD', 'ear.L')
    span(-1.55, -1.1, 0.63, 0.66, 2.6, 2.98, 'SK', 'ear.L')
    span(-1.5, -1.02, 0.55, 0.62, 2.36, 2.5, 'FD', 'ear.L')
    span(-1.62, -1.02, -0.63, -0.55, 2.74, 3.08, 'FD', 'ear.R')
    span(-1.62, -1.38, -0.63, -0.55, 2.45, 2.74, 'FD', 'ear.R')
    span(-1.2, -1.02, -0.63, -0.55, 2.56, 2.74, 'FD', 'ear.R')
    span(-1.55, -1.1, -0.66, -0.63, 2.8, 2.98, 'SK', 'ear.R')

    # ---------------- trunk: four links, the last one spits ----------------
    for bone, a, b, w in (('trunk.1', T0, T1, 0.50), ('trunk.2', T1, T2, 0.42), ('trunk.3', T2, T3, 0.34),
                          ('trunk.4', T3, T4, 0.27)):
        limb(a, b, w, w, 'SK', bone)
        m = tuple(a[i] + (b[i] - a[i]) * 0.5 for i in range(3))
        e = tuple(a[i] + (b[i] - a[i]) * 0.62 for i in range(3))
        limb(m, e, w + 0.05, w + 0.05, 'SD', bone)                                        # a ring of folded hide
    limb((0, -2.54, 1.02), (0, -2.52, 0.86), 0.39, 0.39, 'GM', 'trunk.3')                 # slime it sneezed
    limb((0, -2.47, 0.5), T4, 0.31, 0.31, 'SD', 'trunk.4')
    limb(T4, (0, -2.44, 0.37), 0.19, 0.19, 'GL', 'trunk.4')                               # the lit nostril

    # ---------------- tusks: the left one ivory, the right one snapped and regrown in crystal ----------------
    for sx, s in K.sides():
        pts = [(0.38 * sx, -2.05, 2.2), (0.62 * sx, -2.6, 1.55), (0.74 * sx, -3.25, 1.32),
               (0.62 * sx, -3.85, 1.62), (0.42 * sx, -4.2, 2.2)]
        wid = (0.27, 0.23, 0.18, 0.13)
        keys = ('IV', 'IV', 'IV', 'ID') if s == 'L' else ('IV', 'CR', 'CR', 'CL')
        for i in range(4):
            limb(pts[i], pts[i + 1], wid[i], wid[i], keys[i], 'tusk.' + s, extend=0.06)
        if s == 'L':
            limb((0.50 * sx, -2.33, 1.87), (0.54 * sx, -2.42, 1.77), 0.31, 0.31, 'IR', 'tusk.L')   # an old iron band
            limb((0.70 * sx, -3.0, 1.41), (0.72 * sx, -3.1, 1.37), 0.25, 0.25, 'ID', 'tusk.L')
        else:
            limb((0.59 * sx, -2.52, 1.64), (0.64 * sx, -2.66, 1.52), 0.3, 0.3, 'GL', 'tusk.R')     # the break, lit
            K.spike((0.66 * sx, -2.8, 1.55), (-0.5, -0.2, 1), 0.3, 0.12, 'CR', 'CL', 'tusk.R')
            K.spike((0.72 * sx, -3.3, 1.4), (-0.3, 0.2, 1), 0.26, 0.1, 'CR', 'CL', 'tusk.R')

    # ---------------- tail ----------------
    limb((0, 1.8, 2.45), (0, 2.0, 1.85), 0.17, 0.17, 'FD', 'tail.1')
    limb((0, 2.0, 1.85), (0, 2.05, 1.3), 0.12, 0.12, 'FD', 'tail.2')
    span(1.94, 2.16, -0.11, 0.11, 1.08, 1.34, 'FU', 'tail.2')
    span(1.98, 2.12, -0.07, 0.07, 0.96, 1.08, 'FU', 'tail.2')


# ------------------------------------------------------------------ four legs that keep their feet
def ik(a, h, l1, l2):
    """Two-bone leg: ankle `a` ahead of the hip and `h` below it -> (hip, knee) degrees."""
    d = max(abs(l1 - l2) + 1e-4, min(math.hypot(a, h), (l1 + l2) * 0.9995))
    alpha = math.atan2(a, max(h, 1e-4))
    beta = math.acos(CL((l1 * l1 + d * d - l2 * l2) / (2 * l1 * d) * 0.5 + 0.5) * 2 - 1)
    gamma = math.acos(CL((l1 * l1 + l2 * l2 - d * d) / (2 * l1 * l2) * 0.5 + 0.5) * 2 - 1)
    return math.degrees(alpha + beta), 180.0 - math.degrees(gamma)


def solve(p, feet=None, y_world=True):
    """Bend the four legs so each ankle stays on its spot whatever root_loc and the body's pitch do.
    feet: {leg: (metres forward of its rest spot, metres off the ground, pitch)}."""
    feet = feet or {}
    x, y, z = p.get('root_loc', (0.0, 0.0, 0.0))
    if not y_world:
        y = 0.0
    b = p.get('body', (0.0, 0.0, 0.0))
    th = math.radians(b[0])
    for leg, (hx, hy, hz, l1, l2) in LEGS.items():
        vy, vz = hy - BODYP[1], hz - BODYP[2]
        wy = y + BODYP[1] + vy * C_(th) - vz * S(th)
        wz = z + BODYP[2] + vy * S(th) + vz * C_(th)
        fwd, up, pitch = feet.get(leg, (0.0, 0.0, 0.0))
        hip, knee = ik(wy - (hy - fwd), wz - (ANK + up), l1, l2)
        roll = math.degrees(math.asin(max(-0.5, min(0.5, x / (l1 + l2)))))
        p['legU.' + leg] = (-hip - b[0], roll - b[1], -b[2])
        p['legF.' + leg] = (knee, 0, 0)
        p['foot.' + leg] = (pitch + hip - knee, -roll, 0)
    return p


def ambient(p, w, k=1.0, trunk=1.0):
    """What never stops: the trunk hangs and sways, ears, tail, tendrils, cysts, fur. w loops."""
    for i, b in enumerate(TRUNK):
        M.add(p, b, (k * trunk * (2 + 1.5 * i) * S(w - 0.7 * i), k * trunk * (1.5 + 1.6 * i) * S(w - 0.7 * i + 1.4), 0))
    M.add(p, 'ear.L', (0, 0, -k * (6 + 6 * S(2 * w + 0.4))))
    M.add(p, 'ear.R', (0, 0, k * (6 + 6 * S(2 * w + 0.9))))
    M.add(p, 'tail.1', (k * 6 * S(w + 0.5), k * 10 * S(w), 0))
    M.add(p, 'tail.2', (k * 8 * S(w - 0.4), k * 14 * S(w - 0.8), 0))
    for b, ph, a in (('whip.L1', 0.0, 7), ('whip.L2', -0.9, 12), ('whip.R1', 2.1, 7), ('whip.R2', 1.2, 12)):
        M.add(p, b, (k * a * S(w + ph), k * a * 0.7 * S(2 * w + ph + 1.0), 0))
    M.add(p, 'hump', (k * 1.2 * S(w - 0.8), 0, 0))
    for b, ph in (('cyst.A', 0.0), ('cyst.B', 2.0), ('cyst.C', 4.0)):
        M.add(p, b, (k * 3 * S(2 * w + ph), k * 3 * S(w + ph), 0))
        p[b + '_loc'] = (0, 0, k * 0.025 * S(2 * w + ph))
    M.add(p, 'fur.L', (0, -k * (2 + 2 * S(w + 1.0)), 0))
    M.add(p, 'fur.R', (0, k * (2 + 2 * S(w + 2.0)), 0))
    M.add(p, 'jaw', (k * 2 * (1 + S(w - 0.5)), 0, 0))
    return p


def curl(p, a1, a2=None, a3=None, a4=None):
    """Bend the trunk: + curls it back under the chin, - raises it forward and up."""
    a2 = a1 if a2 is None else a2
    a3 = a2 if a3 is None else a3
    a4 = a3 if a4 is None else a4
    for b, a in zip(TRUNK, (a1, a2, a3, a4)):
        M.add(p, b, (a, 0, 0))


def mix(p, q, k):
    out = {}
    for key in set(p) | set(q):
        a, b = p.get(key, (0.0, 0.0, 0.0)), q.get(key, (0.0, 0.0, 0.0))
        out[key] = tuple(a[i] + (b[i] - a[i]) * k for i in range(3))
    return out


REST_Z = -0.03


def idle(f):                                    # 240 f = 4 s: two breaths; it paws the ground once
    w = TAU * f / 240
    br = S(2 * w)
    g = EASE(CL((f - 118) / 20)) * (1 - EASE(CL((f - 204) / 26)))        # head down while it paws
    p = {'root_loc': (0, 0, REST_Z - 0.02 * br - 0.03 * g), 'body': (0.6 * br + 1.5 * g, 0, 0),
         'head': (2 + 1.5 * S(2 * w - 0.6) + 11 * g, 0, 3 * S(w) - 9 * g), 'hump': (0.8 * S(2 * w - 1.0), 0, 0)}
    feet = {}
    if 130 <= f < 210:
        q = ((f - 130) / 40.0) % 1.0
        if q < 0.5:
            feet['FR'] = (0.42 * EASE(q / 0.5), 0.24 * S(PI * q / 0.5), -10 * S(PI * q / 0.5))
        else:
            feet['FR'] = (0.42 * (1 - EASE((q - 0.5) / 0.5)), 0.0, 0.0)
    curl(p, 10 * g, 8 * g, 4 * g, 0)
    ambient(p, w, 1.0 + 0.6 * g)
    M.add(p, 'ear.L', (0, 0, -14 * g * (0.5 + 0.5 * S(TAU * f / 20))))
    M.add(p, 'ear.R', (0, 0, 14 * g * (0.5 + 0.5 * S(TAU * f / 20))))
    return solve(p, feet)


WALK = dict(reach=0.50, duty=0.70, frames=72)
RUN = dict(reach=0.68, duty=0.42, frames=40)


def _gait(ph, order, g, lift, drop, bob, pitch):
    p = {'root_loc': (0.03 * S(TAU * ph) if g is WALK else 0.0, 0, -drop + bob * S(2 * TAU * ph + 0.6)),
         'body': (pitch + 1.2 * S(2 * TAU * ph), 0, 0)}
    feet = {leg: M.foot_path(ph + off, g['reach'], g['duty'], lift, FOOT, 6.0, 16.0) for leg, off in order.items()}
    return p, feet


def walk(f):                                    # 72 f: lateral sequence, one foot after the other
    ph = f / 72.0
    w = TAU * ph
    p, feet = _gait(ph, dict(HL=0.0, FL=0.25, HR=0.5, FR=0.75), WALK, 0.24, 0.10, 0.025, 1.0)
    p['head'] = (5 + 4 * S(2 * w - 0.9), 0, 3 * S(w))
    p['hump'] = (2.5 * S(2 * w - 1.6), 0, 0)
    ambient(p, w, 1.6)
    return solve(p, feet)


def _run(f):
    ph = f / 40.0
    w = TAU * ph
    p, feet = _gait(ph, dict(HL=0.0, FR=0.0, HR=0.5, FL=0.5), RUN, 0.42, 0.24, 0.06, 3.0)
    p['head'] = (13 + 4 * S(2 * w - 0.8), 0, 0)
    p['hump'] = (5 * S(2 * w - 1.7), 0, 0)
    curl(p, -34 + 5 * S(2 * w), -26, -30, -30)                                   # trunk rolled up out of the way
    ambient(p, w, 1.3, trunk=0.4)
    M.add(p, 'tail.1', (62, 0, 0))
    M.add(p, 'tail.2', (22 + 10 * S(2 * w), 0, 0))
    M.add(p, 'ear.L', (0, 0, -22))
    M.add(p, 'ear.R', (0, 0, 22))
    M.add(p, 'whip.L1', (-22, 0, 0))
    M.add(p, 'whip.R1', (-22, 0, 0))
    M.add(p, 'whip.L2', (-26, 0, 0))
    M.add(p, 'whip.R2', (-26, 0, 0))
    return p, feet


def run(f):                                     # 40 f: a trot, diagonals together, head low
    p, feet = _run(f)
    return solve(p, feet)


def _turn(f, sg):                               # 48 f: each foot lifts once, the head goes first
    u = EASE(CL(f / 48.0))
    lead = S(PI * u)
    p = {'root': (0, 0, sg * 46 * u), 'root_loc': (0, 0, REST_Z - 0.05 * lead),
         'head': (2 + 3 * lead, -sg * 4 * lead, sg * 16 * lead)}
    seq = ('FL', 'HR', 'FR', 'HL') if sg > 0 else ('FR', 'HL', 'FL', 'HR')
    feet = {}
    for i, leg in enumerate(seq):
        c = (9 + i * 9.5) / 48.0
        feet[leg] = (0.0, 0.2 * M.bump(f / 48.0, c, 6.5 / 48.0) if 0 < f < 48 else 0.0, 0.0)
    for i, b in enumerate(TRUNK):
        M.add(p, b, (0, -sg * (5 + 3 * i) * lead, 0))                            # the trunk is left behind
    M.add(p, 'tail.1', (0, sg * 14 * lead, 0))
    ambient(p, TAU * f / 48.0)
    return solve(p, feet)


def turn_l(f):
    return _turn(f, 1)


def turn_r(f):
    return _turn(f, -1)


def attack(f):                                  # 84 f: head cocked to its right, tusks scythed across to its left
    a = EASE(CL(f / 28.0))
    b = EASE(CL((f - 30) / 12.0))
    r = EASE(CL((f - 50) / 34.0))
    wind, hit = a * (1 - b), b * (1 - r)
    yaw = hit - wind                                                             # -1 cocked right ... +1 swept left
    low = a * (1 - r)
    over = M.jelly((f - 42) / 60.0, 1.8, 3.5) if f > 42 else 0.0
    p = {'root_loc': (0.16 * yaw, 0.12 * wind - 0.22 * hit, REST_Z - 0.14 * low),
         'body': (3 * low, 0, 0),
         'head': (2 + 9 * low, 9 * yaw, 36 * yaw + 5 * over * (1 - r)), 'jaw': (12 * hit, 0, 0),
         'hump': (0, -7 * yaw, 0)}
    for i, b_ in enumerate(TRUNK):                                               # the trunk is thrown the other way
        M.add(p, b_, (10 * low, -(12 + 7 * i) * yaw - 8 * over, 0))
    lift = 0.2 * S(PI * b) * (1 if f < 43 else 0) + 0.14 * S(PI * CL((f - 58) / 20.0))
    feet = {'FL': (0.18 * hit, lift, 0)}
    ambient(p, TAU * f / 84.0)
    for b_, sx in (('whip.L1', 1), ('whip.R1', -1), ('whip.L2', 1), ('whip.R2', -1)):
        M.add(p, b_, (0, -20 * yaw, 0))
    M.add(p, 'ear.L', (0, 0, -24 * hit))
    M.add(p, 'ear.R', (0, 0, 24 * wind))
    M.add(p, 'tail.1', (0, -26 * yaw, 0))
    M.add(p, 'fur.L', (0, -9 * max(0.0, yaw), 0))
    M.add(p, 'fur.R', (0, 9 * max(0.0, -yaw), 0))
    return solve(p, feet)


def attack2(f):                                 # 100 f: braces, trunk level like a gun, a long shaking jet
    a = EASE(CL(f / 32.0))
    r = EASE(CL((f - 74) / 26.0))
    k = a * (1 - r)
    live = 1.0 if 40 <= f <= 70 else 0.0
    sh = S(TAU * f / 6.0) * live
    kick = max(0.0, S(TAU * (f - 40) / 10.0)) * live
    p = {'root_loc': (0, 0.24 * k + 0.06 * kick, REST_Z - 0.12 * k),
         'body': (-3.5 * k + 0.5 * sh, 0, 0),
         'head': (2 - 15 * k + 1.5 * sh, 0, 0), 'jaw': (11 * k, 0, 0),
         'hump': (4 * kick, 0, 0)}
    curl(p, -58 * k, -24 * k + 2 * sh, -9 * k + 3 * sh, 3 * k + 4 * sh)
    st = 0.14 * S(PI * a) + 0.12 * S(PI * r)
    feet = {'FL': (0.2 * k, st, 0), 'FR': (0.2 * k, st, 0)}
    ambient(p, TAU * f / 100.0, 1.0, trunk=1 - k)
    for b in ('cyst.A', 'cyst.B', 'cyst.C'):
        p[b + '_loc'] = (0, 0, p[b + '_loc'][2] + 0.07 * kick)
    M.add(p, 'ear.L', (0, 0, -20 * k))
    M.add(p, 'ear.R', (0, 0, 20 * k))
    M.add(p, 'tail.1', (30 * k, 0, 0))
    return solve(p, feet)


def special(f):                                 # 160 f: rears up on its hind legs, paws, drops its whole weight
    a = EASE(CL(f / 34.0))
    s = CL((f - 84) / 12.0) ** 2
    r = EASE(CL((f - 104) / 56.0))
    rear, shock = a * (1 - s), s * (1 - r)
    jolt = M.jelly((f - 96) / 60.0, 2.4, 3.2) if f > 96 else 0.0
    p = {'root_loc': (0, 0.3 * rear - 0.1 * shock, REST_Z - 0.08 * rear - 0.22 * shock),
         'body': (-46 * rear + 6 * shock, 0, 0),
         'head': (2 - 18 * rear + 14 * shock, 0, 0), 'jaw': (18 * rear, 0, 0),
         'hump': (7 * rear - 10 * jolt, 0, 0)}
    curl(p, -52 * rear + 22 * shock, -34 * rear + 16 * shock, -24 * rear + 10 * shock, -14 * rear)
    paw = S(TAU * f / 20.0) * rear
    feet = {'FL': (-0.26 * rear + 0.24 * paw, 1.78 * rear + 0.14 * paw, 30 * rear),
            'FR': (-0.26 * rear - 0.24 * paw, 1.78 * rear - 0.14 * paw, 30 * rear)}
    ambient(p, TAU * f / 160.0)
    for b in ('whip.L1', 'whip.R1', 'whip.L2', 'whip.R2'):
        M.add(p, b, (-16 * rear + 44 * shock, 0, 0))
    for b in ('cyst.A', 'cyst.B', 'cyst.C'):
        p[b + '_loc'] = (0, 0, p[b + '_loc'][2] + 0.14 * max(0.0, jolt))
    M.add(p, 'ear.L', (0, 0, -30 * rear))
    M.add(p, 'ear.R', (0, 0, 30 * rear))
    M.add(p, 'tail.1', (40 * rear, 0, 0))
    M.add(p, 'fur.L', (0, -14 * max(0.0, jolt), 0))
    M.add(p, 'fur.R', (0, 14 * max(0.0, jolt), 0))
    return solve(p, feet)


def hit(f):                                     # 48 f: the head is knocked aside, it backs a foot and snorts
    j = EASE(CL(f / 6.0))
    r = EASE(CL((f - 10) / 38.0))
    k = j * (1 - r)
    wob = M.jelly((f - 6) / 60.0, 2.2, 3.0) if f > 6 else 0.0
    sn = M.bump(f / 48.0, 28 / 48.0, 9 / 48.0)
    p = {'root_loc': (0.05 * k, 0.2 * k, REST_Z - 0.07 * k), 'body': (-3 * k, 2 * k, 0),
         'head': (2 - 7 * k + 6 * sn, 9 * k, -22 * k + 6 * wob), 'hump': (-6 * wob, 0, 0)}
    for i, b in enumerate(TRUNK):
        M.add(p, b, (-16 * sn * (1 if i < 2 else 0.4), (10 + 5 * i) * k + 6 * wob, 0))
    feet = {'FL': (-0.2 * k, 0.14 * S(PI * CL(f / 10.0)) + 0.12 * S(PI * CL((f - 30) / 14.0)), 0)}
    ambient(p, TAU * f / 48.0)
    M.add(p, 'ear.L', (0, 0, -26 * k))
    M.add(p, 'ear.R', (0, 0, 26 * k))
    M.add(p, 'fur.L', (0, -10 * wob, 0))
    M.add(p, 'fur.R', (0, -10 * wob, 0))
    return solve(p, feet)


def enrage(f):                                  # 130 f: two stomps, then it shakes its head and trumpets
    def stomp(c):
        return 0.45 * EASE(CL((f - (c - 16)) / 14.0)) * (1 - CL((f - c) / 3.0))
    ul, ur = stomp(24), stomp(48)
    q = max(0.0, M.jelly((f - 27) / 60.0, 3, 5)) * (f > 27) + max(0.0, M.jelly((f - 51) / 60.0, 3, 5)) * (f > 51)
    tr = EASE(CL((f - 52) / 14.0)) * (1 - EASE(CL((f - 100) / 28.0)))
    p = {'root_loc': (0.06 * (ur - ul), 0, REST_Z - 0.05 * q - 0.05 * tr),
         'body': (-3 * tr, 4 * (ul - ur), 0),
         'head': (2 + 10 * (ul + ur) - 30 * tr, 0, 17 * S(TAU * f / 12.0) * tr), 'jaw': (20 * tr, 0, 0),
         'hump': (-8 * q, 0, 0)}
    curl(p, -70 * tr, -44 * tr, -30 * tr, -20 * tr)
    feet = {'FL': (0.1 * ul, ul, 0), 'FR': (0.1 * ur, ur, 0)}
    ambient(p, TAU * f / 130.0, 1 + 1.5 * tr, trunk=1 - tr)
    vib = S(TAU * f / 5.0) * tr
    for b, sx in (('whip.L1', 1), ('whip.R1', -1), ('whip.L2', 1), ('whip.R2', -1)):
        M.add(p, b, (-10 * tr + 3 * vib, sx * 10 * tr, 0))
    for b, sx in (('cyst.A', 1), ('cyst.B', -1), ('cyst.C', 1)):
        p[b + '_loc'] = (0.05 * sx * tr, 0, p[b + '_loc'][2] + 0.08 * tr + 0.02 * vib)
    M.add(p, 'ear.L', (0, 0, -34 * tr))
    M.add(p, 'ear.R', (0, 0, 34 * tr))
    M.add(p, 'tail.1', (50 * tr, 0, 0))
    return solve(p, feet)


def spawn(f):                                   # 210 f: out of the ground, trunk and tusks first, then it shakes itself
    r1 = EASE(CL(f / 54.0))                                                      # the trunk and the tusks break the surface
    r2 = EASE(CL((f - 50) / 46.0))                                               # the front half heaves out
    r3 = EASE(CL((f - 100) / 52.0))                                              # the hindquarters are hauled up
    sk = EASE(CL((f - 152) / 10.0)) * (1 - EASE(CL((f - 176) / 30.0)))           # it shakes the muck off
    wag = S(TAU * (f - 152) / 11.0) * sk
    zr = -4.4 + 1.5 * r1 + 1.9 * r2 + (1.0 + REST_Z) * r3
    tilt = -30 * r1 * (1 - r3) - 6 * r2 * (1 - r3)
    heave = S(PI * CL((f - 50) / 46.0))
    p = {'root_loc': (0, 0.45 * (1 - r3), zr), 'body': (tilt, 5 * wag, 0),
         'head': (2 - 30 * (1 - r2) - 8 * heave, 0, 9 * wag), 'jaw': (16 * heave + 8 * sk, 0, 0),
         'hump': (6 * heave - 7 * wag, 0, 0)}
    reach = (1 - r2)                                                             # the trunk held straight up like a snorkel
    curl(p, -66 * reach - 20 * heave, -46 * reach - 10 * heave, -26 * reach, -12 * reach)
    plant = EASE(CL((f - 58) / 34.0))
    under = min(0.0, zr - REST_Z)
    step = (CL((f - 62) / 22.0), CL((f - 74) / 22.0))
    feet = {'FL': (0.3 * EASE(step[0]) * (1 - r3), under * (1 - plant) + 0.45 * S(PI * step[0]), 0),
            'FR': (0.3 * EASE(step[1]) * (1 - r3), under * (1 - plant) + 0.45 * S(PI * step[1]), 0),
            'HL': (0, under, 0), 'HR': (0, under, 0)}
    ambient(p, TAU * (f - 210) / 105.0, 1.0 + 1.6 * sk, trunk=r3)
    M.add(p, 'ear.L', (0, 0, -30 * abs(wag) - 16 * heave))
    M.add(p, 'ear.R', (0, 0, 30 * abs(wag) + 16 * heave))
    M.add(p, 'fur.L', (0, -16 * max(0.0, wag), 0))
    M.add(p, 'fur.R', (0, 16 * max(0.0, -wag), 0))
    for i, b in enumerate(TRUNK):
        M.add(p, b, (0, -(8 + 5 * i) * wag, 0))
    for b in ('whip.L1', 'whip.R1', 'whip.L2', 'whip.R2'):
        M.add(p, b, (30 * (1 - r2) - 12 * heave, -12 * wag, 0))                  # folded forward while it digs out
    for b in ('cyst.A', 'cyst.B', 'cyst.C'):
        p[b + '_loc'] = (0, 0, p[b + '_loc'][2] + 0.05 * abs(wag))
    return solve(p, feet)


# ---- small matrix kit, for the tusk that leaves the head in the death
def E(deg):
    x, y, z = (math.radians(a) for a in deg)
    ci, cj, ch, si, sj, sh = C_(x), C_(y), C_(z), S(x), S(y), S(z)
    return ((cj * ch, sj * si * ch - ci * sh, sj * ci * ch + si * sh),
            (cj * sh, sj * si * sh + ci * ch, sj * ci * sh - si * ch),
            (-sj, cj * si, cj * ci))


def mm(a, b):
    return tuple(tuple(sum(a[i][k] * b[k][j] for k in range(3)) for j in range(3)) for i in range(3))


def mv(a, v):
    return tuple(sum(a[i][k] * v[k] for k in range(3)) for i in range(3))


def tr(a):
    return tuple(tuple(a[j][i] for j in range(3)) for i in range(3))


def angles(m):
    y = -math.asin(max(-1.0, min(1.0, m[2][0])))
    return (math.degrees(math.atan2(m[2][1], m[2][2])), math.degrees(y), math.degrees(math.atan2(m[1][0], m[0][0])))


def head_world(p):
    rl = p.get('root_loc', (0, 0, 0))
    pb = tuple(BODYP[i] + rl[i] for i in range(3))
    db = E(p.get('body', (0, 0, 0)))
    off = mv(db, tuple(HEADP[i] - BODYP[i] for i in range(3)))
    return mm(db, E(p.get('head', (0, 0, 0)))), tuple(pb[i] + off[i] for i in range(3))


SNAP = 142                                      # the frame the crystal tusk breaks
FLY = 0.75                                      # seconds it spends in the air
TUSK_REST = 0.50                                # height of its pivot once it lies on the floor
LIE = 0.93                                       # how far the body comes down to lie on its belly


def _death_body(f):
    st = EASE(CL(f / 26.0)) * (1 - EASE(CL((f - 30) / 30.0)))                    # it staggers back
    sit = EASE(CL((f - 30) / 40.0))                                              # the hindquarters give way
    hold = EASE(CL((f - 76) / 20.0)) * (1 - EASE(CL((f - 108) / 16.0)))          # one last, weak trumpet
    drop = CL((f - 114) / 28.0) ** 2                                             # the forelegs go: it falls on its chest
    lie = EASE(CL((f - 142) / 50.0))                                             # and settles
    still = 1 - EASE(CL((f - 120) / 60.0))
    jolt = M.jelly((f - SNAP) / 60.0, 2.4, 3.6) if f > SNAP else 0.0
    thud = M.jelly((f - 70) / 60.0, 2.4, 3.6) if f > 70 else 0.0
    up = sit * (1 - drop)                                                        # sitting: rump down, chest up
    p = {'root_loc': (0.05 * S(TAU * f / 20.0) * st, 0.3 * st + 0.25 * sit - 0.2 * drop,
                      REST_Z - 0.6 * up - (LIE + REST_Z) * drop + 0.04 * max(0.0, jolt)),
         'body': (-21 * up + 2 * drop, 0, 0),
         'head': (2 - 10 * st + 12 * up * (1 - hold) - 16 * hold - 7 * drop + 4 * max(0.0, jolt) * (1 - lie),
                  9 * lie, 7 * S(TAU * f / 13.0) * st + 5 * lie),
         'jaw': (16 * hold + 10 * lie, 0, 0), 'hump': (-8 * thud * (1 - drop) - 9 * jolt, 0, 0)}
    curl(p, -60 * hold - 6 * drop, -40 * hold - 36 * drop, -22 * hold - 42 * drop, -10 * hold - 10 * drop)
    for i, b in enumerate(TRUNK):
        M.add(p, b, (0, 5 * i * lie, 0))
    tuck = 0.1 * drop                                                            # a folded shin lies on its side, not in the floor
    feet = {'FL': (-0.25 * drop, 0.12 * S(PI * CL(f / 24.0)) + tuck, 0), 'FR': (-0.25 * drop, 0.12 * S(PI * CL((f - 10) / 24.0)) + tuck, 0),
            'HL': (0.3 * sit, 0.06 * drop, 0), 'HR': (0.3 * sit, 0.06 * drop, 0)}
    ambient(p, TAU * f / 220.0 * 3, still, trunk=still * (1 - drop))
    for b, d in (('whip.L1', 0), ('whip.R1', 14), ('whip.L2', 0), ('whip.R2', 14)):   # the tendrils fall one after the other
        fall = EASE(CL((f - 146 - d) / 30.0))
        M.add(p, b, (-10 * st + (38 if b[-1] == '1' else 30) * fall, 0, 0))
    M.add(p, 'ear.L', (0, 0, -26 * st + 6 * lie))
    M.add(p, 'ear.R', (0, 0, 26 * st - 6 * lie))
    M.add(p, 'tail.1', (58 * up + 44 * drop, 9 * lie, 0))                      # it ends lying out behind
    M.add(p, 'tail.2', (30 * up + 34 * drop, 0, 0))
    M.add(p, 'fur.L', (0, -12 * max(0.0, jolt) - 40 * drop, 0))                  # the fur spreads on the ground
    M.add(p, 'fur.R', (0, 12 * max(0.0, jolt) + 40 * drop, 0))
    return solve(p, feet)


def _snap():
    d, ph = head_world(_death_body(SNAP))
    w0 = tuple(ph[i] + mv(d, tuple(TUSKP['R'][j] - HEADP[j] for j in range(3)))[i] for i in range(3))
    return w0, angles(d)


SNAP_AT = None


def death(f):                                   # 220 f: sits down, a last trumpet, falls on its chest, the tusk snaps
    p = _death_body(f)
    if f <= SNAP:
        return p
    w0, a0 = SNAP_AT
    t = min((f - SNAP) / 60.0, FLY)
    u = t / FLY
    vz = (TUSK_REST - w0[2] + 4.9 * FLY * FLY) / FLY
    slide = EASE(CL((f - SNAP - FLY * 60) / 20.0)) * 0.25
    w = (w0[0] - 1.7 * u - 0.5 * slide, w0[1] - 0.9 * u - 0.3 * slide, w0[2] + vz * t - 4.9 * t * t)
    a1 = (0.0, -90.0, 500.0 + 40 * slide)
    rw = E(tuple(a0[i] + (a1[i] - a0[i]) * u for i in range(3))) if u < 1 else E(a1)
    d, ph = head_world(p)
    dt = tr(d)
    loc = mv(dt, tuple(w[i] - ph[i] for i in range(3)))
    p['tusk.R_loc'] = tuple(loc[i] - (TUSKP['R'][i] - HEADP[i]) for i in range(3))
    p['tusk.R'] = angles(mm(dt, rw))
    return p


SNAP_AT = _snap()

CLIPS = {'Idle': (240, idle), 'Walk': (72, walk), 'Run': (40, run), 'TurnL': (48, turn_l), 'TurnR': (48, turn_r),
         'Attack': (84, attack), 'Attack2': (100, attack2), 'Special': (160, special), 'Hit': (48, hit),
         'Death': (220, death), 'Spawn': (210, spawn), 'Enrage': (130, enrage)}

MOB['speeds'] = {'Walk': round(2 * WALK['reach'] / WALK['duty'] * STUDS * FPS / WALK['frames'], 2),
                 'Run': round(2 * RUN['reach'] / RUN['duty'] * STUDS * FPS / RUN['frames'], 2)}
