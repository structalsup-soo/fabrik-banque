# MAMMUTOX: a mutant mammoth boss escaped from a lab. Shaggy brown, toxic green: a glowing sac on the
# hump, an open rib cage with a lit core, crystal spines, one tusk broken and regrown as crystal.
# Units: metres, Z up, front = -Y, left = +X. STUDS 4 -> 16 studs at the hump, ~27 studs nose to tail.
# A quadruped: motion.py only walks bipeds, so the four legs are solved here (legs()), each ankle
# held on its spot of the floor whatever the body does.
import math
import motion as M

S, C_, TAU = math.sin, math.cos, math.tau
EASE = lambda u: u * u * (3 - 2 * u)
CL = lambda u: max(0.0, min(1.0, u))
UP = lambda f, a, b: EASE(CL((f - a) / float(b - a)))             # 0 -> 1 between frames a and b
Z3 = (0.0, 0.0, 0.0)

NAME = 'ToxicMammoth'
STUDS = 4.0
FPS = 60

# fur in 4 tones (FL top / FM main / FD shade / FU underside), grey hide, ivory, and the mutation:
# GL glows (eyes, sac, core), TX / TD / TL are the same green without light, TU / TV sick flesh.
PALETTE = dict(
    FL='7a5338', FM='5c3c28', FD='432a1c', FU='2e1c13',
    SK='7d6c63', SD='5a4c45', IV='ece2c6', ID='c9ba90', NA='b5a686',
    GL='8dff2a', TX='58c41f', TD='2f7417', TL='c9ff86',
    TU='8f4a70', TV='6a3252', EY='120f0c', RB='d8cfb4',
    MT='565b63', ML='8b929b', HZ='e8c020')
GLOW = {'GL'}
NOSTUD = ('EY', 'IV', 'ID', 'NA', 'GL', 'MT', 'ML', 'RB', 'TL', 'HZ')

MOB = dict(
    id='toxic_mammoth', name='MAMMUTOX', accent='#8dff2a', tag='mammouth mutant · 18 studs', kind='boss',
    weapon=['tusk.L', 'tusk.R'],
    hits={'Attack': dict(win=(30, 42), shape='cone', deg=110, note='coup de défenses de bas en haut'),
          'Attack2': dict(win=(50, 58), shape='line', w=5, weapon=['trunk2', 'trunk3', 'trunk4'],
                          note='la trompe s\'abat comme un fléau'),
          'Attack3': dict(win=(50, 88), shape='line', w=4, range=36, note='jet toxique'),
          'Special': dict(win=(98, 110), shape='circle', range=26, note='onde de choc toxique')},
    moves={
        'Attack': "plante le front au ras du sol, puis arrache ses défenses vers le haut en avançant d'un pas",
        'Attack2': "dresse la trompe à la verticale au-dessus du crâne, tombe sur les genoux avant et l'abat droit devant comme un fléau",
        'Attack3': "recule sur l'arrière-train, la trompe s'enroule, puis il la tend à l'horizontale et crache un long jet toxique qui le repousse",
        'Hit': "ne recule pas : la tête part de côté, les oreilles claquent, il secoue l'échine et revient en soufflant",
        'Death': "s'écroule sur les genoux avant, la poche toxique saute de sa bosse et retombe derrière ; il se relève une dernière fois, vacille, puis s'abat sur le flanc comme un mur",
        'Special': "se ramasse, se cabre de toute sa hauteur sur les postérieurs, puis retombe : les antérieurs frappent le sol, onde toxique tout autour",
        'Spawn': "arrive en chargeant du fond, freine des antérieurs en dérapant, puis se cabre à moitié et barrit, trompe au ciel"},
    speeds={})
MOB['voice'] = dict(cry='trumpet', matter='fur', step='heavy', weapon='gore', element='poison', rough=0.8,
                    spawn='rise', death='wail', treat='doubled')   # a charge heard coming; two voices in one throat
MOB['fx'] = dict(style='beast', death='melt')                     # dust and tufts of its coat; its poison spreads when it falls

# ------------------------------------------------------------------ skeleton
BODY = (0.0, 0.1, 2.3)
HUMP = (0.0, -0.6, 3.3)
SAC = (0.48, -0.8, 4.0)
L1, L2, ANK = 0.95, 0.70, 0.25
HIPZ = L1 + L2 + ANK
FX, FY, HX, HY = 0.62, -1.05, 0.60, 1.25
TY = -2.95                                  # the trunk hangs here
RIG = dict(toe=0.48, heel=0.40, ankle=ANK)

BONES = [('root', (0, 0, 0), (0, 0, 0.4), None),
         ('body', BODY, (0, -0.6, 2.3), 'root'),
         ('hump', HUMP, (0, -0.6, 3.9), 'body'),
         ('sac', SAC, (0.48, -0.8, 4.4), 'hump'),
         ('neck', (0, -1.5, 2.85), (0, -1.8, 2.9), 'body'),
         ('head', (0, -1.8, 2.95), (0, -2.6, 2.9), 'neck'),
         ('jaw', (0, -1.95, 2.38), (0, -2.5, 2.3), 'head'),
         ('trunk1', (0, TY, 2.7), (0, TY, 2.15), 'head'),
         ('trunk2', (0, TY, 2.15), (0, TY, 1.6), 'trunk1'),
         ('trunk3', (0, TY, 1.6), (0, TY, 1.05), 'trunk2'),
         ('trunk4', (0, TY, 1.05), (0, TY, 0.5), 'trunk3'),
         ('tail1', (0, 1.85, 2.7), (0, 2.08, 2.05), 'body'),
         ('tail2', (0, 2.08, 2.05), (0, 2.12, 1.5), 'tail1')]
for s, sx in (('L', 1), ('R', -1)):
    BONES += [('ear.' + s, (0.74 * sx, -2.1, 3.3), (0.8 * sx, -1.5, 3.0), 'head'),
              ('tusk.' + s, (0.54 * sx, -2.68, 2.42), (0.78 * sx, -3.3, 1.6), 'head'),
              ('shag.' + s, (0.98 * sx, 0.1, 2.25), (0.98 * sx, 0.1, 1.5), 'body'),
              ('fU.' + s, (FX * sx, FY, HIPZ), (FX * sx, FY, L2 + ANK), 'body'),
              ('fF.' + s, (FX * sx, FY, L2 + ANK), (FX * sx, FY, ANK), 'fU.' + s),
              ('fP.' + s, (FX * sx, FY, ANK), (FX * sx, FY - 0.3, 0.1), 'fF.' + s),
              ('hU.' + s, (HX * sx, HY, HIPZ), (HX * sx, HY, L2 + ANK), 'body'),
              ('hF.' + s, (HX * sx, HY, L2 + ANK), (HX * sx, HY, ANK), 'hU.' + s),
              ('hP.' + s, (HX * sx, HY, ANK), (HX * sx, HY - 0.3, 0.1), 'hF.' + s)]

TUSK = [(0.54, -2.7, 2.4), (0.8, -3.3, 1.62), (0.82, -4.0, 1.32), (0.64, -4.6, 1.56), (0.38, -4.95, 2.15)]


# ------------------------------------------------------------------ the body
def build(K):
    span, sym, sides, limb, cyl, ramp, spike = K.span, K.sym, K.sides, K.limb, K.cyl, K.ramp, K.spike

    # ---- four pillar legs: furred thigh, bare shin, flat foot with three nails
    for pre, lx, ly in (('f', FX, FY), ('h', HX, HY)):
        for sx, s in sides():
            U, F, P = '%sU.%s' % (pre, s), '%sF.%s' % (pre, s), '%sP.%s' % (pre, s)
            x0, x1 = (lx - 0.37) * sx, (lx + 0.35) * sx
            span(ly - 0.42, ly + 0.42, x0, x1, 0.93, 2.06, 'FM', U)                       # thigh
            span(ly + 0.42, ly + 0.48, (lx - 0.26) * sx, (lx + 0.26) * sx, 1.0, 1.95, 'FD', U)   # back shade
            span(ly - 0.46, ly + 0.46, (lx - 0.40) * sx, (lx + 0.38) * sx, 0.90, 1.08, 'FD', U)  # knee fringe
            span(ly - 0.48, ly - 0.42, (lx - 0.2) * sx, (lx + 0.22) * sx, 1.25, 1.75, 'FL', U)   # front tuft
            span(ly + 0.24, ly + 0.5, (lx - 0.1) * sx, (lx + 0.16) * sx, 0.78, 0.93, 'FU', U)    # hanging lock
            span(ly - 0.34, ly + 0.34, (lx - 0.33) * sx, (lx + 0.31) * sx, 0.42, 0.97, 'SK', F)  # shin
            span(ly + 0.34, ly + 0.38, (lx - 0.22) * sx, (lx + 0.22) * sx, 0.5, 0.9, 'SD', F)
            span(ly - 0.36, ly + 0.36, (lx - 0.35) * sx, (lx + 0.33) * sx, 0.50, 0.56, 'SD', F)  # hide folds
            span(ly - 0.36, ly + 0.36, (lx - 0.35) * sx, (lx + 0.33) * sx, 0.70, 0.75, 'SD', F)
            span(ly - 0.38, ly - 0.34, (lx + 0.05) * sx, (lx + 0.12) * sx, 0.44, 0.88, 'TX', F)   # green vein
            span(ly - 0.385, ly - 0.34, (lx - 0.14) * sx, (lx + 0.05) * sx, 0.6, 0.66, 'TX', F)
            span(ly - 0.42, ly + 0.40, x0, x1, 0.0, 0.27, 'SD', P)                        # foot
            span(ly - 0.3, ly + 0.3, (lx - 0.3) * sx, (lx + 0.28) * sx, 0.27, 0.46, 'SK', P)                    # ankle
            for i in (-1, 0, 1):
                span(ly - 0.48, ly - 0.42, (lx + i * 0.23 - 0.09) * sx, (lx + i * 0.23 + 0.09) * sx, 0.0, 0.16, 'NA', P)
    span(FY - 0.37, FY + 0.37, -FX - 0.36, -FX + 0.36, 0.5, 0.63, 'MT', 'fF.R')          # broken shackle
    span(FY - 0.39, FY - 0.37, -FX - 0.1, -FX + 0.1, 0.52, 0.61, 'ML', 'fF.R')
    for i, (dy, dz) in enumerate(((0.0, 0.0), (0.05, -0.1), (0.1, -0.2))):                # its chain
        span(FY - 0.05 + dy, FY + 0.08 + dy, -FX - 0.44, -FX - 0.36, 0.44 + dz + 0.1, 0.58 + dz + 0.06, 'ML' if i % 2 else 'MT', 'fF.R')

    # ---- barrel: three slices, high at the shoulders, sloping to the rump
    span(-1.7, -0.5, -0.98, 0.98, 1.8, 3.3, 'FM', 'body')                                # chest
    span(-0.5, 0.7, -1.0, 1.0, 1.72, 3.15, 'FM', 'body')                                 # belly
    span(0.7, 1.8, -0.92, 0.92, 1.85, 2.95, 'FM', 'body')                                # hindquarters
    span(1.8, 1.96, -0.74, 0.74, 2.0, 2.8, 'FD', 'body')                                 # rump cap
    span(-1.82, -1.7, -0.78, 0.78, 1.95, 3.1, 'FD', 'body')                              # breast
    span(-1.6, 0.6, -0.72, 0.72, 1.62, 1.8, 'FU', 'body')                                # underside
    span(0.6, 1.7, -0.66, 0.66, 1.75, 1.87, 'FU', 'body')
    span(-0.45, 0.65, -0.74, 0.74, 3.15, 3.27, 'FL', 'body')                             # sunlit back
    span(0.75, 1.75, -0.66, 0.66, 2.95, 3.06, 'FL', 'body')
    ramp(0.0, 0.75, -0.62, 0.62, 3.27, 3.62, 'FM', 'body', up='front')                   # slope off the hump
    sym(-1.55, -0.6, 0.98, 1.07, 1.95, 2.95, 'FD', 'body')                               # shoulders
    sym(0.8, 1.7, 0.92, 1.0, 1.95, 2.75, 'FD', 'body')                                   # haunches
    for i in range(7):                                                                   # belly fringe
        y0 = -1.5 + i * 0.44
        span(y0, y0 + 0.36, -0.3 + 0.1 * (i % 3), 0.3 - 0.08 * (i % 2), 1.42 + 0.05 * (i % 3), 1.64, 'FU' if i % 2 else 'FD', 'body')
    for i in range(6):                                                                   # mane along the spine
        y0 = 0.72 + i * 0.19
        span(y0, y0 + 0.15, -0.16, 0.16, 3.04, 3.2 - 0.02 * i, 'FD', 'body')
    for i, (y0, x0, z0, w, h) in enumerate(((-1.4, 0.3, 2.2, 0.5, 0.5), (-0.2, -0.5, 2.9, 0.6, 0.2),
                                            (1.0, 0.2, 2.5, 0.45, 0.35), (-1.2, -0.7, 2.6, 0.35, 0.5))):
        span(y0, y0 + w, x0, x0 + 0.3, z0, z0 + h, 'FL' if i % 2 else 'FD', 'body')      # matted patches (sunk in the mass)
    # the open flank (the mob's right): dark hollow, the core lit inside, ribs across it
    span(-0.62, 0.62, -1.02, -1.0, 2.05, 2.95, 'EY', 'body')
    span(-0.7, 0.7, -1.05, -1.0, 2.95, 3.04, 'TV', 'body')                               # torn hide, top lip
    span(-0.7, 0.7, -1.05, -1.0, 1.97, 2.05, 'TV', 'body')
    span(-0.34, 0.34, -1.04, -1.02, 2.25, 2.75, 'GL', 'body')                            # the core
    for i in range(5):
        y0 = -0.56 + i * 0.26
        span(y0, y0 + 0.1, -1.08, -1.04, 2.02, 2.98, 'RB', 'body')                       # ribs
    span(-0.62, 0.62, -1.1, -1.08, 2.46, 2.54, 'RB', 'body')                             # a rib snapped across
    for y0, z0 in ((-0.66, 1.8), (-0.2, 1.72), (0.3, 1.84)):                             # what runs out of it
        span(y0, y0 + 0.12, -1.06, -1.0, z0, 1.97, 'TX', 'body')
    # sick flesh and pustules
    span(-1.35, -0.85, 1.07, 1.12, 2.5, 3.0, 'TU', 'body')
    span(-1.2, -0.95, 1.1, 1.15, 2.62, 2.86, 'TV', 'body')
    span(-0.8, -0.55, 1.07, 1.14, 2.3, 2.6, 'TU', 'body')
    span(1.2, 1.55, -0.6, -0.25, 3.06, 3.16, 'TU', 'body')
    span(1.27, 1.48, -0.53, -0.32, 3.16, 3.3, 'GL', 'body')                              # rump pustule
    span(1.0, 1.3, 1.0, 1.06, 2.2, 2.5, 'TU', 'body')
    cyl((-0.88, 1.4, 2.6), (-1.25, 1.52, 2.8), 0.045, 'ML', 'body')                      # tranquilliser darts
    cyl((-1.25, 1.52, 2.8), (-1.35, 1.55, 2.85), 0.07, 'HZ', 'body')
    cyl((-0.86, 1.0, 2.8), (-1.18, 0.96, 3.03), 0.045, 'ML', 'body')
    cyl((-1.18, 0.96, 3.03), (-1.26, 0.95, 3.09), 0.07, 'TX', 'body')
    spike((0.0, 0.45, 3.2), (0, 0.3, 1), 0.6, 0.3, 'TD', 'TL', 'body')                   # crystal spines
    spike((0.12, 1.05, 3.0), (0.1, 0.35, 1), 0.48, 0.26, 'TD', 'TL', 'body')
    spike((-0.08, 1.55, 2.98), (-0.1, 0.45, 1), 0.36, 0.2, 'TD', 'TL', 'body')
    for y0, x0, z0, L in ((-1.3, 0.4, 2.1, 0.5), (0.2, 0.7, 2.6, 0.6), (1.2, -0.75, 2.2, 0.45)):   # scars
        span(y0, y0 + L, x0, x0 + 0.05, z0, z0 + 0.05, 'SD', 'body') if abs(x0) < 0.1 else None
    span(-1.84, -1.82, -0.4, 0.45, 2.5, 2.56, 'SD', 'body')                              # scars on the breast
    span(-1.84, -1.82, -0.2, 0.3, 2.3, 2.35, 'SD', 'body')

    # ---- hump: the mutation's seat
    span(-1.6, 0.0, -0.72, 0.72, 3.3, 3.74, 'FM', 'hump')
    span(-1.38, -0.28, -0.5, 0.5, 3.74, 4.0, 'FL', 'hump')
    span(-1.66, -1.6, -0.55, 0.55, 3.3, 3.66, 'FD', 'hump')
    sym(-1.45, -0.15, 0.72, 0.79, 3.3, 3.6, 'FD', 'hump')
    for i in range(5):                                                                   # fringe hanging off the hump
        y0 = -1.5 + i * 0.3
        sym(y0, y0 + 0.24, 0.79, 0.86, 3.12 - 0.06 * (i % 2), 3.5, 'FU' if i % 2 else 'FD', 'hump')
    span(-1.08, -0.52, 0.2, 0.5, 4.0, 4.02, 'EY', 'hump')                                # the wound under the sac
    span(-1.14, -0.46, 0.14, 0.5, 4.0, 4.01, 'TV', 'hump')
    spike((-0.05, -1.05, 3.98), (0, 0.25, 1), 0.72, 0.32, 'TD', 'TL', 'hump')
    spike((-0.3, -0.55, 3.98), (-0.25, 0.3, 1), 0.52, 0.26, 'TD', 'TL', 'hump')
    spike((-0.42, -1.3, 3.72), (-0.5, -0.1, 1), 0.4, 0.22, 'TD', 'TL', 'hump')
    span(-0.5, -0.3, -0.75, -0.72, 3.4, 3.62, 'TX', 'hump')
    # the sac: comes off in the Death
    span(-1.1, -0.5, 0.2, 0.76, 4.0, 4.1, 'TD', 'sac')
    span(-1.06, -0.54, 0.24, 0.72, 4.1, 4.46, 'GL', 'sac')
    span(-0.98, -0.62, 0.32, 0.64, 4.46, 4.56, 'GL', 'sac')
    span(-1.1, -0.5, 0.42, 0.5, 4.1, 4.5, 'TD', 'sac')                                   # membrane straps
    span(-0.84, -0.76, 0.2, 0.76, 4.1, 4.5, 'TD', 'sac')

    # ---- neck and head: a tall domed skull
    F0 = -2.75                                                                           # the plane of the face
    span(-1.98, -1.5, -0.76, 0.76, 2.2, 3.5, 'FD', 'neck')
    span(-2.0, -1.55, -0.55, 0.55, 1.95, 2.2, 'FU', 'neck')                              # dewlap
    span(F0, -1.72, -0.72, 0.72, 2.3, 3.6, 'FM', 'head')
    span(F0 + 0.14, -1.76, -0.56, 0.56, 3.6, 3.98, 'FL', 'head')
    span(-2.4, -1.9, -0.34, 0.34, 3.98, 4.12, 'FD', 'head')                              # top knot
    sym(-2.6, -1.9, 0.72, 0.8, 2.45, 3.05, 'FD', 'head')                                 # cheeks
    span(F0 - 0.05, F0, -0.48, 0.48, 2.95, 3.56, 'SK', 'head')                           # bare forehead
    span(F0 - 0.13, F0, -0.72, 0.72, 3.2, 3.36, 'FD', 'head')                            # brow
    span(F0 - 0.08, F0 - 0.05, -0.06, 0.06, 2.95, 3.2, 'TX', 'head')                     # vein down the forehead
    sym(F0 - 0.06, F0, 0.3, 0.66, 2.94, 3.2, 'EY', 'head')                               # sockets
    sym(F0 - 0.08, F0 - 0.06, 0.36, 0.6, 2.99, 3.15, 'GL', 'head')                       # eyes
    span(F0 - 0.04, F0, -0.7, -0.5, 2.66, 2.86, 'EY', 'head')                            # two more, on the right
    span(F0 - 0.06, F0 - 0.04, -0.67, -0.54, 2.7, 2.82, 'GL', 'head')
    span(F0 - 0.04, F0, -0.5, -0.36, 2.54, 2.7, 'EY', 'head')
    span(F0 - 0.06, F0 - 0.04, -0.47, -0.39, 2.58, 2.67, 'GL', 'head')
    span(-2.5, -2.1, 0.8, 0.88, 3.1, 3.42, 'TU', 'head')                                 # tumour on the temple
    span(F0 - 0.34, F0, -0.36, 0.36, 2.3, 2.9, 'SK', 'head')                             # root of the trunk
    span(F0 - 0.37, F0 - 0.34, -0.36, 0.36, 2.6, 2.66, 'SD', 'head')
    sym(F0 - 0.14, -2.4, 0.36, 0.76, 2.14, 2.6, 'SD', 'head')                            # tusk sockets
    span(-2.7, -1.9, -0.34, 0.34, 2.24, 2.3, 'EY', 'head')                               # roof of the mouth
    span(-2.66, -1.95, -0.46, 0.46, 2.02, 2.24, 'FD', 'jaw')
    span(-2.72, -2.6, -0.34, 0.34, 2.06, 2.24, 'SK', 'jaw')                              # lip
    span(-2.4, -1.98, -0.28, 0.28, 1.74, 2.02, 'FU', 'jaw')                              # beard
    span(-2.7, -2.64, 0.12, 0.2, 1.76, 2.06, 'TX', 'jaw')                                # drool
    span(-2.7, -2.65, -0.24, -0.18, 1.88, 2.06, 'TX', 'jaw')

    # ---- trunk: four segments, ringed, the last one dripping
    for i, w in enumerate((0.31, 0.27, 0.23, 0.19)):
        b = 'trunk%d' % (i + 1)
        z1 = 2.72 - i * 0.55
        span(TY - w * 0.8, TY + w * 0.8, -w, w, z1 - 0.57, z1, 'SK', b)
        for dz in (0.14, 0.34):
            span(TY - w * 0.8 - 0.02, TY + w * 0.8 + 0.02, -w - 0.02, w + 0.02, z1 - dz - 0.06, z1 - dz, 'SD', b)
        span(TY - w * 0.8 - 0.03, TY - w * 0.8, -0.05, 0.03, z1 - 0.55, z1 - 0.02, 'TX', b)   # vein down the front
    span(TY - 0.19, TY + 0.19, -0.23, 0.23, 0.46, 0.56, 'SD', 'trunk4')                  # lip of the trunk
    span(TY - 0.1, TY + 0.1, -0.12, 0.12, 0.44, 0.47, 'EY', 'trunk4')
    span(TY - 0.18, TY - 0.13, -0.14, -0.06, 0.5, 0.64, 'TX', 'trunk4')

    # ---- tusks: the left one whole, the right one snapped and regrown as crystal
    for sx, s in sides():
        pts = [(x * sx, y, z) for x, y, z in TUSK]
        for i, w in enumerate((0.34, 0.3, 0.24, 0.17)):
            if s == 'R' and i > 1:
                break
            limb(pts[i], pts[i + 1], w, w, 'ID' if i == 0 else 'IV', 'tusk.' + s, extend=0.06)
        cyl((pts[1][0], pts[1][1] + 0.14, pts[1][2] + 0.06), (pts[1][0], pts[1][1] - 0.04, pts[1][2] - 0.02), 0.2, 'MT', 'tusk.' + s)   # iron band
    limb(TUSK[3], TUSK[4], 0.175, 0.175, 'TD', 'tusk.L', extend=-0.34)                   # stained tip
    spike((-0.82, -3.96, 1.34), (0.5, -1, 0.9), 0.8, 0.28, 'TX', 'TL', 'tusk.R')         # crystal where it broke
    spike((-0.82, -3.92, 1.36), (-0.6, -0.8, 0.2), 0.5, 0.2, 'TX', 'TL', 'tusk.R')
    spike((-0.8, -3.86, 1.42), (0.1, -0.3, 1), 0.42, 0.18, 'TD', 'TL', 'tusk.R')

    # ---- ears: the left tagged, the right torn (they hinge on their front edge)
    span(-2.1, -1.4, 0.74, 0.84, 2.6, 3.4, 'FD', 'ear.L')
    span(-2.0, -1.5, 0.74, 0.82, 2.34, 2.6, 'FD', 'ear.L')
    span(-2.0, -1.48, 0.84, 0.86, 2.7, 3.3, 'SK', 'ear.L')
    span(-1.66, -1.52, 0.82, 0.88, 2.38, 2.56, 'HZ', 'ear.L')                            # lab tag
    span(-2.1, -1.4, -0.84, -0.74, 2.95, 3.4, 'FD', 'ear.R')
    span(-2.1, -1.84, -0.84, -0.74, 2.5, 2.95, 'FD', 'ear.R')
    span(-2.0, -1.48, -0.86, -0.84, 3.0, 3.3, 'SK', 'ear.R')

    # ---- tail and the shag that hangs off the flanks
    limb((0, 1.88, 2.7), (0, 2.08, 2.05), 0.18, 0.18, 'FD', 'tail1')
    limb((0, 2.08, 2.07), (0, 2.12, 1.5), 0.13, 0.13, 'FD', 'tail2')
    span(2.0, 2.24, -0.12, 0.12, 1.24, 1.54, 'FU', 'tail2')
    for sx, s in sides():
        for i, L in enumerate((0.78, 0.92, 0.7, 0.96, 0.8, 0.9, 0.72, 0.6)):
            y0 = -1.46 + i * 0.4
            span(y0, y0 + 0.36, 1.0 * sx, (1.1 if i % 2 else 1.08) * sx, 2.3 - L, 2.3, 'FD' if i % 2 else 'FU', 'shag.' + s)
        span(-1.5, 1.74, 1.0 * sx, 1.13 * sx, 2.24, 2.36, 'FM', 'shag.' + s)             # the roll it hangs from


# ------------------------------------------------------------------ small matrix kit (rows), same convention as the compiler
def rot(e):
    x, y, z = (math.radians(a) for a in e)
    ci, cj, ch, si, sj, sh = C_(x), C_(y), C_(z), S(x), S(y), S(z)
    cc, cs, sc, ss = ci * ch, ci * sh, si * ch, si * sh
    return ((cj * ch, sj * sc - cs, sj * cc + ss), (cj * sh, sj * ss + cc, sj * cs - sc), (-sj, cj * si, cj * ci))


def mm(a, b):
    return tuple(tuple(a[i][0] * b[0][j] + a[i][1] * b[1][j] + a[i][2] * b[2][j] for j in range(3)) for i in range(3))


def mt(a):
    return tuple(tuple(a[j][i] for j in range(3)) for i in range(3))


def mv(a, v):
    return tuple(a[i][0] * v[0] + a[i][1] * v[1] + a[i][2] * v[2] for i in range(3))


def add3(a, b):
    return (a[0] + b[0], a[1] + b[1], a[2] + b[2])


def sub3(a, b):
    return (a[0] - b[0], a[1] - b[1], a[2] - b[2])


def to_euler(m):
    return (math.degrees(math.atan2(m[2][1], m[2][2])), math.degrees(math.asin(max(-1.0, min(1.0, -m[2][0])))),
            math.degrees(math.atan2(m[1][0], m[0][0])))


def mix(a, b, w):
    return tuple(x + (y - x) * w for x, y in zip(a, b))


def blend(p, q, w):
    return {k: mix(p.get(k, Z3), q.get(k, Z3), w) for k in set(p) | set(q)}


# ------------------------------------------------------------------ four legs that stay where they stand
LEGS = (('fL', (FX, FY, HIPZ), 'fU.L', 'fF.L', 'fP.L'), ('fR', (-FX, FY, HIPZ), 'fU.R', 'fF.R', 'fP.R'),
        ('hL', (HX, HY, HIPZ), 'hU.L', 'hF.L', 'hP.L'), ('hR', (-HX, HY, HIPZ), 'hU.R', 'hF.R', 'hP.R'))


def ik(a, h):
    """The ankle is `a` ahead of the hip and `h` below it -> (hip, knee) in degrees."""
    d = max(abs(L1 - L2) + 1e-4, min(math.hypot(a, h), (L1 + L2) * 0.9995))
    alpha = math.atan2(a, max(h, 1e-4))
    beta = math.acos(CL((L1 * L1 + d * d - L2 * L2) / (2 * L1 * d) * 0.5 + 0.5) * 2 - 1)
    gamma = math.acos(CL((L1 * L1 + L2 * L2 - d * d) / (2 * L1 * L2) * 0.5 + 0.5) * 2 - 1)
    return math.degrees(alpha + beta), 180.0 - math.degrees(gamma)


def legs(p, feet=None, free=()):
    """Bend every leg so its ankle sits on its own spot of the floor, whatever root_loc and the body
    bone do. feet = {leg: (forward, left, up, pitch)}: how far that ankle is from its spot, metres,
    and the foot's pitch (+ = toes down). Legs named in `free` are left to the caller."""
    feet = feet or {}
    R = rot(p.get('body', Z3))
    RT = mt(R)
    base = add3(p.get('root_loc', Z3), BODY)
    for k, hip, U, F, P in LEGS:
        if k in free:
            continue
        fw, sd, up, pitch = feet.get(k, (0.0, 0.0, 0.0, 0.0))
        d = mv(RT, sub3((hip[0] + sd, hip[1] - fw, ANK + up), add3(base, mv(R, sub3(hip, BODY)))))
        hp, kn = ik(-d[1], math.hypot(d[0], d[2]))
        p[U] = (-hp, math.degrees(math.atan2(-d[0], -d[2])), 0.0)
        p[F] = (kn, 0.0, 0.0)
        p[P] = to_euler(mm(mt(mm(mm(R, rot(p[U])), rot(p[F]))), rot((pitch, 0.0, 0.0))))
    return p


def toes(fw, sd, up, pitch):
    """A foot tipped onto its toes (pitch > 0) or its heel: move the ankle so the tip stays on the floor."""
    t = math.radians(abs(pitch))
    if pitch >= 0:
        return (fw + RIG['toe'] * (1 - C_(t)) + ANK * S(t), sd, up + RIG['toe'] * S(t) - ANK * (1 - C_(t)), pitch)
    return (fw - RIG['heel'] * (1 - C_(t)) - ANK * S(t), sd, up + RIG['heel'] * S(t) - ANK * (1 - C_(t)), pitch)


def trunk(p, w, side=(0, 0, 0, 0)):
    """w: each segment's pitch in the WORLD, from hanging (-90 = level and forward, -180 = straight up)."""
    prev = p.get('body', Z3)[0] + p.get('neck', Z3)[0] + p.get('head', Z3)[0]
    for i in range(4):
        p['trunk%d' % (i + 1)] = (w[i] - prev, side[i], 0.0)
        prev = w[i]


Z0 = -0.05                                  # the body rides a little low, so the knees are never locked
TR0 = (-5.0, 2.0, -8.0, -26.0)              # the trunk at rest: hanging, the tip curled forward


def dress(p, ear=(0, 0), tail=(0, 0), shag=(0, 0), hump=0.0, tr=TR0, side=(0, 0, 0, 0), jaw=2.0):
    """Everything that hangs off the body: ears (L, R: degrees open), tail (out, sideways),
    shag (L, R: degrees lifted), the hump's lag, the trunk, the jaw."""
    p['ear.L'] = (0, 0, -(16 + ear[0]))
    p['ear.R'] = (0, 0, 16 + ear[1])
    p['tail1'] = (8 + tail[0], tail[1], 0)
    p['tail2'] = (5 + 0.8 * tail[0], 1.5 * tail[1], 0)
    p['shag.L'] = (0, -shag[0], 0)
    p['shag.R'] = (0, shag[1], 0)
    p['hump'] = (hump, 0, 0)
    p['jaw'] = (jaw, 0, 0)
    trunk(p, tr, side)
    return p


def tr_mix(a, b, w):
    return tuple(x + (y - x) * w for x, y in zip(a, b))


# ------------------------------------------------------------------ idle and gaits
def idle(f):
    a = TAU * f / 240
    br = S(2 * a)
    paw = M.bump(f / 240.0, 0.62, 0.14)                   # once per loop he rakes the ground
    rake = S(TAU * f / 40)
    flap = M.bump(f / 240.0, 0.2, 0.1) * (0.5 + 0.5 * S(TAU * f / 20)) * 26
    p = {'root_loc': (0.025 * S(a), 0.0, Z0 + 0.016 * br - 0.04 * paw),
         'body': (0.5 * br + 2.5 * paw, 0.7 * S(a), 0.0),
         'neck': (1.2 * br + 7 * paw, 0.0, 2.5 * S(a)),
         'head': (1.6 * S(2 * a + 0.6) + 9 * paw, 1.5 * S(a), 4 * S(a))}
    legs(p, {'fR': toes(0.28 * paw * rake, 0.0, paw * (0.05 + 0.05 * C_(TAU * f / 40)), 22 * paw)})
    sw = 7 * S(a + 0.5)
    dress(p, ear=(flap + 3 * br, flap + 3 * br), tail=(4 * S(TAU * f / 60), 14 * S(TAU * f / 120)),
          shag=(2 + 2 * br, 2 + 2 * br), hump=1.2 * S(2 * a - 0.8),
          tr=(TR0[0] + 3 * br, TR0[1] + 5 * S(2 * a - 0.6), TR0[2] + 7 * S(2 * a - 1.2) - 20 * paw, TR0[3] + 9 * S(2 * a - 1.8) - 30 * paw),
          side=(sw, 0.7 * sw, 0.5 * sw, 0.4 * sw), jaw=2 + 2 * br + 9 * paw * (0.5 + 0.5 * rake))
    return p


def gait(ph, reach, duty, lift, phases, strike, push):
    feet = {}
    for k, o in phases.items():
        fw, up, pitch = M.foot_path(ph + o, reach, duty, lift, RIG, strike, push)
        feet[k] = (fw, 0.0, up, pitch)
    return feet


WALK = dict(reach=0.50, duty=0.72, frames=72)             # an amble: one foot at a time, left hind first
RUN = dict(reach=0.62, duty=0.45, frames=44)              # a trot: diagonals together
WALK_PH = dict(hL=0.0, fL=0.25, hR=0.5, fR=0.75)
RUN_PH = dict(fL=0.0, hR=0.04, fR=0.5, hL=0.54)


def walk(f):
    ph = f / float(WALK['frames'])
    a = TAU * ph
    p = {'root_loc': (0.05 * S(a + 0.4), 0.0, -0.11 + 0.022 * C_(2 * a)),
         'body': (0.9 * S(2 * a + 0.5), 1.6 * S(a + 0.4), 1.4 * S(a)),
         'neck': (2 + 2.2 * S(2 * a + 1.0), 0.0, -1.0 * S(a)),
         'head': (3 + 3.0 * S(2 * a + 1.6), 1.5 * S(a), -1.5 * S(a))}
    legs(p, gait(ph, WALK['reach'], WALK['duty'], 0.26, WALK_PH, 5.0, 12.0))
    sw = 9 * S(a + 1.0)
    dress(p, ear=(8 + 8 * S(2 * a + 2.0), 8 + 8 * S(2 * a + 2.4)), tail=(6 + 4 * S(2 * a), 16 * S(a + 2.0)),
          shag=(4 + 5 * S(a + 1.4), 4 - 5 * S(a + 1.4)), hump=1.8 * S(2 * a - 0.6),
          tr=(TR0[0] + 6 * S(2 * a + 2.2), TR0[1] + 8 * S(2 * a + 1.6), TR0[2] + 10 * S(2 * a + 1.0), TR0[3] + 12 * S(2 * a + 0.4)),
          side=(sw, 0.8 * sw, 0.6 * sw, 0.5 * sw), jaw=3 + 2 * S(2 * a))
    return p


def run(f):
    ph = f / float(RUN['frames'])
    a = TAU * ph
    bob = C_(2 * a - TAU * 0.45)
    p = {'root_loc': (0.0, 0.0, -0.185 - 0.05 * bob),
         'body': (2.5 + 2.2 * S(2 * a + 0.3), 1.0 * S(a), 1.2 * S(a)),
         'neck': (5 + 2.0 * S(2 * a + 1.2), 0.0, 0.0),
         'head': (6 + 3 * S(2 * a + 1.9), 0.0, -1.2 * S(a))}
    legs(p, gait(ph, RUN['reach'], RUN['duty'], 0.42, RUN_PH, 6.0, 20.0))
    dress(p, ear=(30 + 14 * S(2 * a + 2.0), 30 + 14 * S(2 * a + 2.0)), tail=(34 + 8 * S(2 * a + 1.0), 8 * S(a)),
          shag=(10 + 8 * S(2 * a + 1.0), 10 + 8 * S(2 * a + 1.0)), hump=3.5 * S(2 * a - 0.9),
          tr=(-28 + 8 * S(2 * a + 2.4), -44 + 10 * S(2 * a + 1.8), -70 + 12 * S(2 * a + 1.2), -110 + 14 * S(2 * a + 0.6)),
          jaw=8 + 4 * S(2 * a))
    return p


def turn(f, s):
    """Stamps round on the spot, the head leading. s = +1 to the left, -1 to the right."""
    ph = f / 48.0
    a = TAU * ph
    order = ('fL', 'hR', 'fR', 'hL') if s > 0 else ('fR', 'hL', 'fL', 'hR')
    feet = {}
    for i, k in enumerate(order):
        b = M.bump(ph, 0.125 + 0.25 * i, 0.13)
        feet[k] = toes(0.0, 0.0, 0.14 * b, 8 * b)
    p = {'root_loc': (0.04 * s * S(a), 0.0, Z0 - 0.02 + 0.02 * C_(2 * a)),
         'body': (0.6 * S(2 * a), 2.0 * s * S(a), 3.0 * s * S(a + 0.6)),
         'neck': (1.0, 0.0, 5 * s + 2.0 * s * S(a)),
         'head': (2 + 2 * S(2 * a + 0.8), 3 * s, 9 * s + 3.0 * s * S(a + 0.4))}
    legs(p, feet)
    dress(p, ear=(10 + 8 * S(2 * a), 10 + 8 * S(2 * a + 0.6)), tail=(5, -18 * s + 8 * S(a)),
          shag=(4 + 3 * s * S(a + 1.0), 4 - 3 * s * S(a + 1.0)), hump=1.5 * S(2 * a - 0.7),
          tr=(TR0[0], TR0[1] + 4 * S(2 * a), TR0[2] + 6 * S(2 * a - 0.6), TR0[3] + 8 * S(2 * a - 1.2)),
          side=(-10 * s + 4 * S(a), -8 * s + 4 * S(a - 0.5), -6 * s + 4 * S(a - 1.0), -4 * s + 4 * S(a - 1.5)))
    return p


# ------------------------------------------------------------------ attacks
def attack(f):
    """Gore: the brow goes down to the floor, then the tusks are torn upward with a step forward."""
    a = UP(f, 0, 26)
    b = UP(f, 28, 38)
    r = UP(f, 44, 80)
    wind, hit = a * (1 - b), b * (1 - r)
    over = S(math.pi * CL((f - 38) / 20.0)) * (1 - r)                # the head carries on past the top
    step = UP(f, 27, 37) * (1 - UP(f, 54, 76))
    air = S(math.pi * CL((f - 27) / 10.0)) + 0.6 * S(math.pi * CL((f - 54) / 22.0))
    p = {'root_loc': (0.0, 0.22 * wind - 0.5 * hit, Z0 - 0.12 * wind + 0.03 * hit),
         'body': (5 * wind - 6 * hit, 0.0, 0.0),
         'neck': (8 * wind - 14 * hit - 4 * over, 0.0, 0.0),
         'head': (10.5 * wind - 36 * hit - 8 * over, 0.0, 0.0)}
    legs(p, {'fR': (0.42 * step, 0.0, 0.2 * air, 0.0)})
    dress(p, ear=(18 * wind + 46 * hit, 18 * wind + 46 * hit), tail=(10 * wind + 30 * hit, 0),
          shag=(8 * hit, 8 * hit), hump=-4 * wind + 7 * hit - 5 * over,
          tr=tr_mix(tr_mix(TR0, (-20, -50, -80, -100), wind), (-75, -110, -140, -165), hit), jaw=2 + 6 * wind + 20 * hit)
    return p


def attack2(f):
    """Flail: the trunk stands straight up over the skull, he drops onto his front knees and it comes down."""
    a = UP(f, 0, 34)
    b = UP(f, 44, 54) ** 1.6
    r = UP(f, 64, 104)
    wind, hit = a * (1 - b), b * (1 - r)
    sway = S(TAU * f / 26.0) * wind
    stamp = UP(f, 8, 22) * (1 - UP(f, 46, 52))                       # the left forefoot hangs in the air, then stamps
    jolt = S(math.pi * CL((f - 54) / 14.0)) * (1 - r)
    p = {'root_loc': (-0.05 * wind, 0.2 * wind - 0.14 * hit, Z0 + 0.03 * wind - 0.27 * hit - 0.03 * jolt),
         'body': (-5 * wind + 12 * hit, 1.5 * sway, 0.0),
         'neck': (-9 * wind - 4 * hit, 0.0, 0.0),
         'head': (-17 * wind - 8 * hit - 3 * jolt, 0.0, 2 * sway)}
    legs(p, {'fL': toes(0.12 * stamp, 0.0, 0.26 * stamp, 14 * stamp)})
    dress(p, ear=(40 * wind + 10 * hit, 40 * wind + 10 * hit), tail=(14 * hit, 10 * sway),
          shag=(10 * jolt, 10 * jolt), hump=-3 * wind + 9 * jolt,
          tr=tr_mix(tr_mix(TR0, (-150 + 5 * sway, -176 + 8 * sway, -196 + 10 * sway, -214 + 12 * sway), wind),
                    (-20 - 4 * jolt, -36, -58, -70 + 6 * jolt), hit), jaw=2 + 16 * wind + 6 * hit)
    return p


def attack3(f):
    """Jet: he sits back, the trunk rolls up, then it goes out level and the jet shoves him backward."""
    a = UP(f, 0, 40)
    b = UP(f, 43, 50)
    r = UP(f, 88, 116)
    wind, jet = a * (1 - b), b * (1 - r)
    hold = CL((f - 50) / 38.0) * jet                                 # 0 -> 1 through the jet
    shake = S(TAU * f / 5.0) * jet
    swell = wind + 0.5 * jet * (1 - hold)
    p = {'root_loc': (0.0, 0.34 * wind - 0.2 * jet + 0.4 * hold, Z0 - 0.1 * wind - 0.14 * jet),
         'body': (-6 * wind + 3 * jet - 4 * hold + 0.5 * shake, 0.0, 0.0),
         'neck': (-8 * wind + 4 * jet + 0.8 * shake, 0.0, 0.0),
         'head': (-10 * wind + 2 * jet + 1.2 * shake, 0.0, 0.0),
         'sac_loc': (0.0, 0.0, 0.07 * swell * (1 + 0.4 * S(TAU * f / 10.0)))}
    legs(p, {'fL': (0.2 * jet, 0.0, 0.0, 0.0), 'fR': (0.2 * jet, 0.0, 0.0, 0.0)})
    dress(p, ear=(26 * wind - 4 * jet, 26 * wind - 4 * jet), tail=(8 * wind + 40 * jet, 6 * shake),
          shag=(3 * shake + 6 * jet, -3 * shake + 6 * jet), hump=-5 * wind + 6 * jet + 1.5 * shake,
          tr=tr_mix(tr_mix(TR0, (-30, -100, -180, -250), wind), (-88 + 1.5 * shake, -90 - 2 * shake, -91 + 2.5 * shake, -92 - 3 * shake), jet),
          jaw=2 + 6 * wind + 24 * jet)
    return p


TUCK = {'U': (-52.0, 0.0, 0.0), 'F': (100.0, 0.0, 0.0), 'P': (0.0, 0.0, 0.0)}


def special(f):
    """Rears to his full height on the hind legs, then comes down with everything he weighs."""
    g = UP(f, 0, 46)                                                 # gathers
    u = UP(f, 46, 74)                                                # goes up
    d = CL((f - 90) / 8.0) ** 2                                      # comes down: slow, then all at once
    r = UP(f, 112, 170)
    rear = u * (1 - d)
    crouch = g * (1 - u)
    shock = S(math.pi * CL((f - 98) / 16.0)) * (1 - UP(f, 104, 150))
    ring = M.jelly((f - 98) / 60.0, 2.2, 3.0) if f > 98 else 0.0
    tremble = S(TAU * f / 8.0) * rear * 0.6
    p = {'root_loc': (0.0, 0.1 * crouch + 0.55 * rear - 0.1 * d * (1 - r), Z0 - 0.24 * crouch + 0.36 * rear - 0.24 * shock),
         'body': (5 * crouch - 46 * rear + 5 * d * (1 - r) + tremble, 0.0, 0.0),
         'neck': (5 * crouch + 8 * rear + 3 * shock, 0.0, 0.0),
         'head': (6 * crouch + 14 * rear + 4 * shock, 0.0, 3 * tremble)}
    air = UP(f, 51, 62) * (1 - CL((f - 90) / 8.0) ** 1.5)
    kick = 14 * S(TAU * f / 22.0) * rear
    legs(p)
    for s, k in (('L', kick), ('R', -kick)):
        for b in 'UFP':
            n = 'f%s.%s' % (b, s)
            t = TUCK[b]
            p[n] = mix(p[n], (t[0] + (k if b == 'U' else -k if b == 'F' else 0), t[1], t[2]), air)
    dress(p, ear=(12 * crouch + 50 * rear + 30 * shock, 12 * crouch + 50 * rear + 30 * shock),
          tail=(46 * rear + 20 * shock, 8 * tremble), shag=(4 * rear + 26 * shock + 8 * ring, 4 * rear + 26 * shock + 8 * ring),
          hump=-6 * u * (1 - d) + 12 * shock + 6 * ring,
          tr=tr_mix(tr_mix(tr_mix(TR0, (-10, -20, -50, -90), crouch), (-140, -170, -200, -235), rear), (-40, -60, -80, -95), shock),
          jaw=2 + 8 * crouch + 24 * rear + 10 * shock)
    p['sac_loc'] = (0.0, 0.0, 0.08 * rear + 0.05 * shock)
    return p


def hit(f):
    """Does not give ground: the head is knocked aside, the ears clap, he shakes it off down the spine."""
    k = UP(f, 0, 5) * (1 - UP(f, 8, 30))
    t = max(0.0, (f - 8) / 60.0)
    shake = M.jelly(t, 3.4, 5.5) * UP(f, 8, 12)
    calm = 1 - UP(f, 34, 46)
    p = {'root_loc': (-0.05 * k, 0.07 * k, Z0 - 0.05 * k),
         'body': (-1.5 * k, 3 * k + 2 * shake * calm, -3 * k),
         'neck': (-4 * k, 0.0, 9 * k - 5 * shake * calm),
         'head': (-7 * k, 12 * k - 8 * shake * calm, 17 * k - 9 * shake * calm)}
    legs(p, {'fL': (-0.12 * k, 0.05 * k, 0.12 * S(math.pi * CL(f / 16.0)), 0.0)})
    dress(p, ear=(52 * k - 20 * shake * calm, 30 * k + 20 * shake * calm), tail=(22 * k, 16 * shake * calm),
          shag=(12 * k + 6 * shake * calm, 4 * k - 6 * shake * calm), hump=-6 * k + 5 * shake * calm,
          tr=tr_mix(TR0, (-30, -48, -60, -66), k), side=(14 * k - 16 * shake * calm, 18 * k - 14 * shake * calm,
                                                         20 * k - 12 * shake * calm, 20 * k - 10 * shake * calm),
          jaw=2 + 16 * k)
    return p


# ------------------------------------------------------------------ death
PIV = 0.97                                  # the outer edge of the left feet: what he goes over
LIFT = 0.24                                 # lying on the flank he rests on his shag, not in the floor
LYING = {'fU': (-16.0, -2.0, 0.0), 'fF': (26.0, 0.0, 0.0), 'fP': (-14.0, 0.0, 0.0),
         'hU': (12.0, -2.0, 0.0), 'hF': (30.0, 0.0, 0.0), 'hP': (-20.0, 0.0, 0.0)}


def death_body(f):
    """Everything but the sac."""
    jolt = UP(f, 0, 12) * (1 - UP(f, 16, 34))
    kneel = UP(f, 28, 56) ** 1.5 * (1 - UP(f, 98, 136))
    thud = S(math.pi * CL((f - 54) / 14.0))
    pant = S(TAU * f / 24.0) * kneel
    up = UP(f, 98, 136)
    totter = up * (1 - UP(f, 140, 150)) * S(TAU * (f - 98) / 34.0)
    fall = UP(f, 138, 176) ** 2.2
    t = max(0.0, (f - 176) / 60.0)
    phi = 90 * fall - (7 * M.jelly(t, 2.4, 6.0) if f > 176 else 0.0) * (1 - UP(f, 196, 210))
    flat = S(math.radians(min(phi, 90.0)))
    still = 1 - UP(f, 184, 212)
    slack = UP(f, 172, 204)                                          # what goes limp once he is down
    hz = Z0 + 0.1 * jolt - 0.27 * kneel - 0.02 * thud
    H = BODY[2] + hz - Z0 * UP(f, 138, 152)                            # the legs lock straight: he stands that much taller
    c, s = C_(math.radians(phi)), S(math.radians(phi))
    p = {'root_loc': (PIV * (1 - c) + H * s if fall else -0.07 * totter,
                      0.1 * jolt - 0.1 * kneel,
                      (PIV * s + H * c - BODY[2] + LIFT * flat + 0.2 * S(2 * math.radians(min(phi, 90.0)))) if fall else hz),
         'body': (-9 * jolt + 11 * kneel + 1.0 * pant, phi if fall else -3.5 * totter, 0.0),
         'neck': (-12 * jolt - 2 * kneel - 5 * up * (1 - fall), 3 * slack, 0.0),
         'head': (-18 * jolt - 7 * kneel + 2 * pant + 8 * up * (1 - fall), 5 * totter * (1 - fall) + 4 * slack, 14 * jolt + 6 * totter)}
    legs(p, {'fL': (0.0, 0.0, 0.2 * jolt, 0.0), 'fR': (0.0, 0.0, 0.26 * jolt, 0.0)})
    stiff = UP(f, 138, 152)                                          # the legs lock as he goes over
    for k, hip, U, F, P in LEGS:
        for b, n in ((U[:2], U), (F[:2], F), (P[:2], P)):
            lie = LYING[b]
            if n.endswith('R'):
                lie = (lie[0] * 0.6, lie[1] - 14.0 * slack, 0.0)      # the upper legs sag toward the floor
            p[n] = mix(mix(p[n], Z3, stiff * (1 - slack)), lie, slack) if stiff else p[n]
    lag = 10 * M.jelly(t, 1.8, 4.5) if f > 176 else 0.0
    dress(p, ear=(40 * jolt + 14 * kneel + 20 * totter - 30 * slack, 40 * jolt + 14 * kneel - 20 * totter + 26 * slack),
          tail=(26 * jolt + 10 * totter * still, 12 * totter + 0 * lag), shag=(10 * thud + 6 * fall * (1 - slack), 10 * thud + 24 * slack),
          hump=6 * thud - 4 * totter, jaw=2 + 22 * jolt + 10 * kneel + 3 * pant + 12 * slack,
          tr=tr_mix(tr_mix(tr_mix(TR0, (-110, -150, -175, -190), jolt), (-14, -34, -62, -86), kneel * (1 - 0.05 * pant)), (0, 0, 0, 0), fall),
          side=(-11 * slack - lag * still, -11 * slack - 1.4 * lag * still, -8 * slack - 1.8 * lag * still, -2 * lag * still))
    p['tail1'] = mix(p['tail1'], (4.0, -30.0, 0.0), slack)
    p['tail2'] = mix(p['tail2'], (0.0, -24.0, 0.0), slack)
    return p


def hump_world(p):
    Rb = rot(p.get('body', Z3))
    return add3(add3(p.get('root_loc', Z3), BODY), mv(Rb, sub3(HUMP, BODY))), mm(Rb, rot(p.get('hump', Z3)))


POP = 60                                    # the frame the sac tears off: just after the knees hit
AIR = 1.15                                  # seconds in the air
_P, _R = hump_world(death_body(POP))
SAC_FROM = add3(_P, mv(_R, sub3(SAC, HUMP)))
SAC_TO = (-2.7, 1.5, 0.0)                   # behind him and on his right: he falls to the left


def death(f):
    p = death_body(f)
    if f < POP:
        sw = UP(f, 30, POP)
        p['sac_loc'] = (0.0, 0.0, 0.1 * sw * (1 + 0.5 * S(TAU * f / 8.0)))
        return p
    t = min((f - POP) / 60.0, AIR)
    u = t / AIR
    vz = (SAC_TO[2] - SAC_FROM[2] + 4.9 * AIR * AIR) / AIR
    roll = 0.1 * (1 - CL((f - POP - 60 * AIR) / 22.0)) ** 2 * abs(S(TAU * (f - POP - 60 * AIR) / 22.0)) if u >= 1 else 0.0
    W = (SAC_FROM[0] + (SAC_TO[0] - SAC_FROM[0]) * u, SAC_FROM[1] + (SAC_TO[1] - SAC_FROM[1]) * u,
         SAC_FROM[2] + vz * t - 4.9 * t * t + roll)
    spin = EASE(CL(u / 0.8))
    Ph, Rh = hump_world(p)
    p['sac_loc'] = sub3(mv(mt(Rh), sub3(W, Ph)), sub3(SAC, HUMP))
    p['sac'] = to_euler(mm(mt(Rh), rot((360.0 * spin, 0.0, 90.0 * spin))))
    return p


# ------------------------------------------------------------------ spawn
RUN_M = 2 * RUN['reach'] / RUN['duty']                    # metres one run cycle covers
SKID = 40                                                  # frames he slides for
STOP = 88
SLIDE = RUN_M / RUN['frames'] * SKID / 2.0                 # metres of skid, from the run's own speed down to nothing


def spawn(f):
    """Charges in from the back, brakes on the forefeet, half rears and trumpets."""
    y = SLIDE + RUN_M / RUN['frames'] * (STOP - f) if f < STOP else SLIDE * (1 - CL((f - STOP) / float(SKID))) ** 2
    rear = UP(f, 122, 142) * (1 - UP(f, 156, 172))
    brace = UP(f, 82, 94) * (1 - UP(f, 118, 140))
    calm = UP(f, 168, 198)
    judder = S(TAU * f / 6.0) * brace * (1 - CL((f - STOP) / float(SKID)))
    land = S(math.pi * CL((f - 166) / 16.0)) * (1 - calm)
    q = {'root_loc': (0.0, 0.16 * brace + 0.3 * rear, Z0 - 0.2 * brace + 0.16 * rear + 0.01 * judder - 0.1 * land),
         'body': (-8 * brace - 24 * rear + 0.6 * judder, 0.0, 0.0),
         'neck': (-6 * brace - 2 * rear, 0.0, 0.0),
         'head': (-9 * brace + 4 * rear, 0.0, 0.0)}
    pawing = 0.12 * S(TAU * f / 18.0) * rear
    legs(q, {'fL': toes(0.46 * brace + 0.1 * rear + pawing, 0.0, 0.5 * rear, -10 * brace + 30 * rear),
             'fR': toes(0.46 * brace + 0.1 * rear - pawing, 0.0, 0.45 * rear, -10 * brace + 30 * rear)})
    dress(q, ear=(34 * brace + 46 * rear + 14 * land, 34 * brace + 46 * rear + 14 * land), tail=(30 * brace + 26 * rear, 0),
          shag=(8 * brace + 14 * land, 8 * brace + 14 * land), hump=8 * brace - 4 * rear + 7 * land,
          tr=tr_mix(tr_mix(TR0, (-50, -66, -74, -70), brace), (-128, -158, -180, -200), rear), jaw=2 + 10 * brace + 26 * rear)
    if f < 94:
        w = UP(f, 82, 94)
        q = blend(run(f), q, w)
        q['root_loc'] = add3(q['root_loc'], (0.0, 0.0, 0.09 * S(math.pi * w)))
    q['root_loc'] = (q['root_loc'][0], q['root_loc'][1] + y, q['root_loc'][2])
    return q


CLIPS = {'Idle': (240, idle), 'Walk': (WALK['frames'], walk), 'Run': (RUN['frames'], run),
         'TurnL': (48, lambda f: turn(f, 1)), 'TurnR': (48, lambda f: turn(f, -1)),
         'Attack': (80, attack), 'Attack2': (104, attack2), 'Attack3': (116, attack3),
         'Hit': (46, hit), 'Death': (230, death), 'Special': (170, special), 'Spawn': (200, spawn)}

MOB['speeds'] = {'Walk': round(2 * WALK['reach'] / WALK['duty'] * STUDS * FPS / WALK['frames'], 2),
                 'Run': round(RUN_M * STUDS * FPS / RUN['frames'], 2)}
