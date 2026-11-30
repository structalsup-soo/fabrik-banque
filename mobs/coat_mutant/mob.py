# MUTANT AU MANTEAU: a hunched, stitched-together thing in a huge black coat. One swollen clawed arm,
# one starved arm with dagger fingers, two writhing tendrils out of its hump, a jaw that never closes.
# Units: metres, Z up, front = -Y, the mob's left = +X. STUDS 4 -> about 10.5 studs at the skull. 60 fps.
import math
import motion as M
S, TAU = math.sin, math.tau
EASE = lambda u: u * u * (3 - 2 * u)
CL = lambda u: max(0.0, min(1.0, u))

NAME = 'CoatMutant'
STUDS = 4.0
FPS = 60

# Coat: CK main / CL folds / CD deep. LN = the crimson lining. Skin: SK / SD shade / SL light.
# FL / FD raw flesh. BN / BD bone. CW / CT claw and its dark tip. MT / MD metal. GL = the only glow.
PALETTE = dict(
    CK='17171c', CL='2a2a33', CD='0b0b0e', LN='6a1424', LD='41101b',
    SK='8f9276', SD='666b55', SL='b5b794', FL='a02e3c', FD='6a1a28',
    BN='d9d3bb', BD='a39d85', CW='e8e2cc', CT='2b2320',
    MT='5a5d64', MD='2e3035', EY='0b0607', GL='ff3a22')
GLOW = {'GL'}
NOSTUD = ('BN', 'BD', 'CW', 'CT', 'MT', 'MD', 'EY')

MOB = dict(
    id='coat_mutant', name='Mutant au Manteau', accent='#ff3a22', tag='mutant · 10,5 studs',
    weapon=['handR', 'fingR'],
    hits={'Attack': dict(win=(30, 44), shape='cone', deg=150, weapon=['handR', 'fingR', 'armR.F'],
                         note='coup de griffes en arc'),
          'Attack2': dict(win=(30, 42), shape='line', w=3.0, weapon=['handL', 'fingL'],
                          note='estoc des griffes-dagues'),
          'Special': dict(win=(82, 102), shape='circle', range=9.5, note='hurlement qui déchire')})
MOB['voice'] = dict(cry='growl', matter='flesh', step='boot', weapon='claw', rough=0.9,
                    spawn='shriek', death='shriek', treat='broken')   # a torn throat that stutters, and screams at both ends
MOB['fx'] = dict(style='beast', death='crumble')

# ------------------------------------------------------------------ skeleton
BONES = [('root', (0, 0, 0), (0, 0, 0.3), None),
         ('hips', (0, 0, 1.30), (0, 0, 1.45), 'root'),
         ('spine', (0, 0, 1.40), (0, -0.08, 1.85), 'hips'),
         ('chest', (0, -0.08, 1.85), (0, -0.20, 2.20), 'spine'),
         ('head', (0, -0.34, 2.20), (0, -0.50, 2.55), 'chest'),
         ('jaw', (0, -0.38, 2.27), (0, -0.80, 2.20), 'head'),
         ('armR.U', (-0.52, -0.10, 2.10), (-0.62, -0.14, 1.40), 'chest'),
         ('armR.F', (-0.62, -0.14, 1.40), (-0.66, -0.30, 0.94), 'armR.U'),
         ('handR', (-0.66, -0.30, 0.94), (-0.66, -0.34, 0.66), 'armR.F'),
         ('fingR', (-0.66, -0.34, 0.70), (-0.66, -0.36, 0.40), 'handR'),
         ('armL.U', (0.46, -0.10, 2.10), (0.52, -0.14, 1.50), 'chest'),
         ('armL.F', (0.52, -0.14, 1.50), (0.54, -0.28, 1.12), 'armL.U'),
         ('handL', (0.54, -0.28, 1.12), (0.54, -0.32, 0.92), 'armL.F'),
         ('fingL', (0.54, -0.32, 0.96), (0.54, -0.36, 0.60), 'handL')]
for s, sx in (('L', 1), ('R', -1)):
    BONES += [(f'legU.{s}', (0.20 * sx, 0, 1.28), (0.20 * sx, 0, 0.68), 'hips'),
              (f'legF.{s}', (0.20 * sx, 0, 0.68), (0.20 * sx, 0, 0.12), f'legU.{s}'),
              (f'foot.{s}', (0.20 * sx, 0, 0.12), (0.20 * sx, -0.30, 0.04), f'legF.{s}'),
              (f'coatF.{s}', (0.28 * sx, -0.40, 1.46), (0.28 * sx, -0.40, 0.95), 'hips'),
              (f'coatH.{s}', (0.28 * sx, -0.40, 0.95), (0.28 * sx, -0.40, 0.40), f'coatF.{s}'),
              (f'coatS.{s}', (0.43 * sx, 0.0, 1.44), (0.43 * sx, 0.0, 0.60), 'hips')]
BONES += [('coatB.1', (0, 0.20, 1.44), (0, 0.22, 1.00), 'hips'),
          ('coatB.2', (0, 0.22, 1.00), (0, 0.24, 0.62), 'coatB.1'),
          ('coatB.3', (0, 0.24, 0.62), (0, 0.26, 0.20), 'coatB.2')]
TEND = {}
for s, sx in (('L', 1), ('R', -1)):
    P = [(0.20 * sx, 0.30, 2.14), (0.36 * sx, 0.58, 2.22), (0.50 * sx, 0.84, 2.06), (0.52 * sx, 1.06, 1.78)]
    TEND[s] = P
    prev = 'chest'
    for k in range(3):
        BONES.append((f'tend.{s}.{k + 1}', P[k], P[k + 1], prev))
        prev = f'tend.{s}.{k + 1}'


def build(K):
    span, sym, sides, limb = K.span, K.sym, K.sides, K.limb

    def claw(a, b, w, bone, bend=(0, 0, 0), key='CW', tip='CT'):
        """a curved claw: three tapering segments from a to b, curling by `bend`"""
        pts = [tuple(a[i] + (b[i] - a[i]) * t + bend[i] * t * t for i in range(3)) for t in (0, 0.42, 0.76, 1.0)]
        for i, ww in enumerate((w, w * 0.78, w * 0.52)):
            limb(pts[i], pts[i + 1], ww, ww, tip if i == 2 else key, bone)

    # ---------------- legs: starved grey flesh, rag wraps, iron braces, clawed feet ----------------
    for sx, s in sides():
        u, f, ft = f'legU.{s}', f'legF.{s}', f'foot.{s}'
        span(-0.10, 0.10, 0.11 * sx, 0.29 * sx, 0.66, 1.30, 'SK', u)
        span(0.08, 0.11, 0.13 * sx, 0.27 * sx, 0.70, 1.26, 'SD', u)
        span(-0.11, -0.10, 0.15 * sx, 0.24 * sx, 0.88, 1.00, 'FL', u)               # an open sore
        span(-0.085, 0.085, 0.135 * sx, 0.265 * sx, 0.14, 0.68, 'SK', f)
        span(0.065, 0.09, 0.145 * sx, 0.255 * sx, 0.18, 0.64, 'SD', f)
        span(-0.115, -0.085, 0.16 * sx, 0.24 * sx, 0.60, 0.74, 'BN', f)             # knee bone
        claw((0.20 * sx, -0.11, 0.70), (0.20 * sx, -0.30, 0.82), 0.07, f, key='BN', tip='BD')   # knee spur
        span(-0.10, 0.10, 0.125 * sx, 0.275 * sx, 0.40, 0.47, 'LN', f)             # rag wraps
        span(-0.10, 0.10, 0.125 * sx, 0.275 * sx, 0.29, 0.34, 'LD', f)
        span(-0.098, 0.098, 0.12 * sx, 0.28 * sx, 0.52, 0.57, 'MD', f)             # iron brace
        for dx in (0.15, 0.25):
            span(-0.108, -0.098, dx * sx - 0.012 * sx, dx * sx + 0.012 * sx, 0.535, 0.555, 'MT', f)
        span(-0.10, 0.10, 0.125 * sx, 0.275 * sx, 0.12, 0.19, 'MD', f)             # ankle ring
        span(-0.22, 0.10, 0.12 * sx, 0.28 * sx, 0.03, 0.14, 'SD', ft)
        span(-0.20, 0.12, 0.115 * sx, 0.285 * sx, 0.0, 0.03, 'CT', ft)
        for dx in (-0.075, 0.0, 0.075):
            claw((0.20 * sx + dx, -0.22, 0.075), (0.20 * sx + dx, -0.46, 0.04), 0.07, ft)
        claw((0.20 * sx, 0.09, 0.09), (0.20 * sx, 0.25, 0.17), 0.07, ft)             # heel spur

    # ---------------- pelvis, belly, belt ----------------
    span(-0.17, 0.17, -0.27, 0.27, 1.14, 1.42, 'CD', 'hips')
    span(-0.20, 0.15, -0.28, 0.28, 1.40, 1.84, 'CK', 'spine')
    span(0.15, 0.17, -0.25, 0.25, 1.44, 1.80, 'CL', 'spine')
    span(-0.225, -0.20, -0.10, 0.10, 1.48, 1.74, 'SK', 'spine')                      # bare belly in the gap
    for z in (1.52, 1.58, 1.64, 1.70):                                                # crude stitches
        span(-0.236, -0.225, -0.085, 0.085, z, z + 0.012, 'EY', 'spine')
    for x in (-0.06, -0.02, 0.02, 0.06):
        span(-0.236, -0.225, x - 0.005, x + 0.005, 1.50, 1.73, 'EY', 'spine')
    span(-0.245, -0.225, 0.02, 0.09, 1.54, 1.62, 'FL', 'spine')                      # wound seeping through
    span(-0.25, 0.17, -0.31, 0.31, 1.40, 1.48, 'MD', 'spine')                        # belt
    span(-0.275, -0.25, -0.075, 0.075, 1.41, 1.47, 'MT', 'spine')                    # buckle
    for x in (-0.25, -0.20, -0.15, 0.15, 0.20, 0.25):
        span(-0.262, -0.25, x - 0.012, x + 0.012, 1.425, 1.455, 'MT', 'spine')

    # ---------------- chest: open coat, caged ribs, the glowing core ----------------
    span(-0.42, 0.10, -0.38, 0.38, 1.74, 2.16, 'CK', 'chest')
    span(0.10, 0.13, -0.34, 0.34, 1.78, 2.12, 'CL', 'chest')
    span(0.10, 0.34, -0.26, 0.26, 1.96, 2.40, 'CK', 'chest')                         # the hump
    span(0.12, 0.30, -0.22, 0.22, 2.40, 2.45, 'CL', 'chest')
    span(0.34, 0.37, -0.13, 0.11, 2.08, 2.32, 'FL', 'chest')                         # coat torn on the hump
    span(0.34, 0.36, -0.13, 0.11, 2.08, 2.32, 'FD', 'chest')
    for z, dx in ((2.12, -0.05), (2.20, 0.0), (2.28, 0.04)):                          # vertebrae through the tear
        claw((dx, 0.34, z), (dx, 0.52, z + 0.14), 0.10, 'chest', key='BN', tip='BD')
    sym(-0.47, -0.42, 0.14, 0.37, 1.76, 2.16, 'CL', 'chest')                          # lapels
    sym(-0.48, -0.47, 0.14, 0.19, 1.78, 2.14, 'LN', 'chest')
    span(-0.46, -0.42, -0.14, 0.14, 1.84, 2.12, 'EY', 'chest')                       # the cavity floor
    span(-0.475, -0.46, -0.065, 0.065, 1.93, 2.04, 'GL', 'chest')                    # the core
    for z in (1.86, 1.93, 2.00, 2.07):                                                # ribs
        span(-0.53, -0.47, -0.145, 0.145, z, z + 0.036, 'BN', 'chest')
    span(-0.54, -0.47, -0.02, 0.02, 1.84, 2.11, 'BD', 'chest')                       # sternum
    for dx in (-0.13, 0.13):
        span(-0.50, -0.46, dx - 0.02, dx + 0.02, 1.84, 2.11, 'BD', 'chest')
    sym(-0.24, 0.14, 0.30, 0.62, 2.12, 2.24, 'CL', 'chest')                          # epaulettes
    sym(-0.20, 0.10, 0.34, 0.60, 2.24, 2.27, 'CK', 'chest')
    for sx, s in sides():                                                              # torn coat points on the shoulders
        claw((0.44 * sx, -0.06, 2.24), (0.58 * sx, -0.02, 2.62), 0.14, 'chest', key='CL', tip='CK')
        claw((0.54 * sx, 0.02, 2.22), (0.78 * sx, 0.12, 2.46), 0.11, 'chest', key='CL', tip='CK')
    span(0.0, 0.14, -0.34, 0.34, 2.14, 2.50, 'CK', 'chest')                          # tall collar
    sym(-0.36, 0.10, 0.28, 0.37, 2.14, 2.50, 'CL', 'chest')
    sym(-0.45, -0.34, 0.28, 0.37, 2.14, 2.36, 'CK', 'chest')
    sym(-0.30, 0.04, 0.255, 0.28, 2.15, 2.46, 'LN', 'chest')
    limb((0.36, -0.455, 2.15), (-0.26, -0.455, 1.50), 0.08, 0.03, 'MD', 'chest')     # bandolier
    for i in range(5):
        t = 0.12 + i * 0.17
        x, z = 0.36 - 0.62 * t, 2.15 - 0.65 * t
        span(-0.50, -0.46, x - 0.025, x + 0.025, z - 0.05, z + 0.04, 'FL' if i % 2 else 'LN', 'chest')
        span(-0.505, -0.50, x - 0.012, x + 0.012, z + 0.04, z + 0.07, 'MT', 'chest')
    span(-0.43, -0.42, 0.22, 0.34, 1.80, 1.90, 'CK', 'chest')                        # patch
    span(-0.435, -0.43, 0.215, 0.345, 1.80, 1.81, 'EY', 'chest')
    span(-0.435, -0.43, 0.215, 0.225, 1.80, 1.90, 'EY', 'chest')
    for z in (1.80, 1.88):
        span(-0.435, -0.43, 0.30, 0.34, z, z + 0.014, 'MT', 'chest')

    # ---------------- head: long skull, three eyes, a jaw that hangs ----------------
    span(-0.40, -0.20, -0.09, 0.09, 2.12, 2.34, 'SD', 'head')                        # neck
    span(-0.46, -0.30, -0.04, 0.04, 2.14, 2.32, 'FL', 'head')
    span(-0.68, -0.30, -0.20, 0.20, 2.24, 2.54, 'SK', 'head')
    span(-0.52, -0.30, -0.18, 0.18, 2.54, 2.62, 'SD', 'head')
    span(-0.72, -0.66, -0.22, 0.22, 2.44, 2.50, 'SD', 'head')                         # brow
    sym(-0.70, -0.60, 0.20, 0.24, 2.28, 2.40, 'SL', 'head')                           # cheek bones
    span(-0.695, -0.68, 0.02, 0.20, 2.33, 2.47, 'EY', 'head')                         # left socket (big)
    span(-0.71, -0.695, 0.10, 0.185, 2.395, 2.455, 'GL', 'head')
    span(-0.71, -0.695, 0.035, 0.10, 2.36, 2.42, 'GL', 'head')
    span(-0.695, -0.68, -0.16, -0.06, 2.37, 2.45, 'EY', 'head')                       # right socket (small)
    span(-0.71, -0.695, -0.14, -0.075, 2.395, 2.43, 'GL', 'head')
    span(-0.535, -0.52, -0.12, -0.05, 2.57, 2.60, 'GL', 'head')                       # third eye, forehead
    span(-0.70, -0.68, -0.03, 0.03, 2.28, 2.34, 'EY', 'head')                         # nose slit
    span(-0.92, -0.68, -0.13, 0.13, 2.22, 2.34, 'SK', 'head')                         # snout
    span(-0.94, -0.92, -0.10, 0.10, 2.23, 2.33, 'SD', 'head')
    span(-0.92, -0.70, -0.12, 0.12, 2.205, 2.225, 'EY', 'head')                       # lip line
    for y in (-0.86, -0.78, -0.71):                                                   # upper teeth
        sym(y - 0.02, y + 0.02, 0.08, 0.12, 2.12, 2.21, 'BN', 'head')
    sym(-0.92, -0.88, 0.05, 0.09, 2.02, 2.21, 'BN', 'head')                           # fangs
    for z in (2.46, 2.52, 2.58):                                                      # face stitches
        span(-0.62, -0.50, -0.215, -0.20, z, z + 0.014, 'EY', 'head')
    span(-0.585, -0.575, -0.215, -0.20, 2.44, 2.60, 'EY', 'head')
    span(-0.32, -0.30, 0.0, 0.17, 2.40, 2.50, 'FL', 'head')
    # lower jaw
    span(-0.88, -0.40, -0.11, 0.11, 2.10, 2.20, 'SK', 'jaw')
    span(-0.88, -0.40, -0.10, 0.10, 2.06, 2.10, 'SD', 'jaw')
    span(-0.82, -0.46, -0.04, 0.04, 2.20, 2.235, 'FL', 'jaw')                         # tongue
    for y in (-0.84, -0.74, -0.64, -0.54):
        sym(y - 0.02, y + 0.02, 0.07, 0.105, 2.20, 2.29 if y < -0.7 else 2.26, 'BN', 'jaw')
    sym(-0.88, -0.84, 0.06, 0.10, 2.20, 2.37, 'BN', 'jaw')                            # underbite tusks
    # horns: one great twisted antler, one broken stump
    pts = [(0.14, -0.42, 2.58), (0.24, -0.38, 2.76), (0.30, -0.46, 2.92), (0.22, -0.60, 3.02)]
    for i, w in enumerate((0.13, 0.10, 0.075)):
        limb(pts[i], pts[i + 1], w, w, 'BN' if i < 2 else 'BD', 'head')
    claw((0.26, -0.40, 2.78), (0.46, -0.30, 2.96), 0.07, 'head', key='BN', tip='BD')
    claw((0.30, -0.46, 2.92), (0.34, -0.66, 3.10), 0.06, 'head', key='BN', tip='BD')
    limb((-0.12, -0.44, 2.58), (-0.16, -0.42, 2.72), 0.12, 0.12, 'BN', 'head')
    span(-0.50, -0.38, -0.21, -0.11, 2.72, 2.76, 'FL', 'head')                         # snapped end

    # ---------------- tendrils from the hump ----------------
    for sx, s in sides():
        P = TEND[s]
        for k, w in enumerate((0.13, 0.10, 0.075)):
            b = f'tend.{s}.{k + 1}'
            limb(P[k], P[k + 1], w, w, 'FD', b)
            a2 = (P[k][0], P[k][1], P[k][2] + w * 0.55)
            c2 = (P[k + 1][0], P[k + 1][1], P[k + 1][2] + w * 0.5)
            limb(a2, c2, 0.045, 0.045, 'FL', b)
        claw(P[3], (P[3][0] - 0.04 * sx, P[3][1] + 0.12, P[3][2] - 0.22), 0.10, 'tend.%s.3' % s,
             bend=(0, 0.10, 0.0), key='BN', tip='BD')

    # ---------------- right arm: the swollen one ----------------
    limb((-0.52, -0.10, 2.12), (-0.62, -0.14, 1.52), 0.40, 0.40, 'CK', 'armR.U')             # sleeve
    limb((-0.615, -0.14, 1.56), (-0.62, -0.14, 1.50), 0.44, 0.44, 'LN', 'armR.U')            # torn cuff
    limb((-0.62, -0.14, 1.50), (-0.64, -0.16, 1.36), 0.33, 0.33, 'SK', 'armR.U')
    limb((-0.63, -0.15, 1.44), (-0.64, -0.17, 1.35), 0.39, 0.39, 'FL', 'armR.U')             # swollen elbow
    claw((-0.66, -0.06, 1.44), (-0.70, 0.26, 1.54), 0.10, 'armR.U', key='BN', tip='BD')
    limb((-0.62, -0.14, 1.40), (-0.66, -0.30, 0.98), 0.40, 0.40, 'SK', 'armR.F')

    def cx(z):
        return -0.62 - 0.04 * (1.40 - z) / 0.46

    def cy(z):
        return -0.14 - 0.16 * (1.40 - z) / 0.46
    for dx, z0, z1 in ((0.07, 1.32, 1.04), (-0.08, 1.30, 1.06)):                             # veins
        limb((cx(z0) + dx, cy(z0) - 0.215, z0), (cx(z1) + dx, cy(z1) - 0.215, z1), 0.05, 0.04, 'FL', 'armR.F')
    for z, dz in ((1.26, 0.10), (1.14, 0.12), (1.03, 0.12)):                                   # bone blades
        claw((cx(z) - 0.20, cy(z), z), (cx(z) - 0.44, cy(z) + 0.14, z - dz), 0.09, 'armR.F', key='BN', tip='BD')
    limb((-0.655, -0.28, 1.00), (-0.66, -0.30, 0.94), 0.45, 0.45, 'MD', 'armR.F')           # bracer
    for dx in (-0.12, 0.0, 0.12):
        span(-0.55, -0.52, -0.66 + dx - 0.015, -0.66 + dx + 0.015, 0.945, 0.995, 'MT', 'armR.F')
    span(-0.42, -0.16, -0.84, -0.48, 0.64, 0.92, 'SK', 'handR')                              # palm
    span(-0.44, -0.42, -0.84, -0.48, 0.82, 0.90, 'SD', 'handR')
    for x in (-0.80, -0.71, -0.62, -0.53):
        span(-0.47, -0.42, x - 0.025, x + 0.025, 0.86, 0.92, 'BN', 'handR')               # knuckle studs
    limb((-0.50, -0.30, 0.82), (-0.46, -0.44, 0.72), 0.11, 0.11, 'SD', 'handR')            # thumb
    claw((-0.46, -0.44, 0.72), (-0.44, -0.62, 0.58), 0.09, 'handR', bend=(0, -0.06, -0.06))
    for x in (-0.80, -0.71, -0.62, -0.53):
        limb((x, -0.30, 0.72), (x, -0.33, 0.54), 0.075, 0.09, 'SD', 'fingR')
        claw((x, -0.33, 0.54), (x, -0.42, 0.37), 0.085, 'fingR', bend=(0, -0.10, 0))

    # ---------------- left arm: starved, with dagger fingers ----------------
    limb((0.46, -0.10, 2.12), (0.52, -0.14, 1.52), 0.26, 0.26, 'CK', 'armL.U')
    limb((0.51, -0.14, 1.56), (0.52, -0.14, 1.50), 0.30, 0.30, 'LN', 'armL.U')
    limb((0.52, -0.14, 1.52), (0.52, -0.145, 1.46), 0.13, 0.13, 'SK', 'armL.U')
    claw((0.58, -0.10, 1.50), (0.62, 0.14, 1.58), 0.07, 'armL.U', key='BN', tip='BD')
    limb((0.52, -0.14, 1.50), (0.54, -0.28, 1.14), 0.13, 0.13, 'SK', 'armL.F')
    limb((0.52, -0.145, 1.50), (0.525, -0.17, 1.30), 0.23, 0.23, 'CK', 'armL.F')            # sleeve remnant
    for dx, ln in ((-0.07, 0.10), (0.0, 0.18), (0.07, 0.07)):                                  # its rags
        span(-0.20, -0.16, 0.52 + dx - 0.03, 0.52 + dx + 0.03, 1.30 - ln, 1.31, 'CK', 'armL.F')
    limb((0.54, -0.27, 1.18), (0.54, -0.28, 1.11), 0.19, 0.19, 'MD', 'armL.F')
    span(-0.34, -0.22, 0.47, 0.61, 0.90, 1.08, 'SD', 'handL')
    for x in (0.49, 0.54, 0.59):
        span(-0.37, -0.34, x - 0.015, x + 0.015, 1.02, 1.06, 'BN', 'handL')
    for x in (0.49, 0.54, 0.59):
        limb((x, -0.28, 0.96), (x, -0.30, 0.76), 0.05, 0.05, 'SK', 'fingL')
        claw((x, -0.30, 0.76), (x, -0.36, 0.40), 0.055, 'fingL', bend=(0, -0.14, 0))

    # ---------------- the coat: panels, a ragged hem, crimson lining ----------------
    HEMS = {'L': (0.52, 0.40, 0.58), 'R': (0.58, 0.42, 0.50)}
    for sx, s in sides():
        xs = (0.12, 0.227, 0.333, 0.44)
        span(-0.43, -0.37, 0.12 * sx, 0.44 * sx, 0.95, 1.46, 'CK', f'coatF.{s}')
        span(-0.44, -0.36, 0.10 * sx, 0.135 * sx, 0.95, 1.46, 'LN', f'coatF.{s}')
        span(-0.44, -0.36, 0.10 * sx, 0.135 * sx, 0.55, 0.95, 'LN', f'coatH.{s}')
        for i in range(3):
            x0, x1 = xs[i] * sx, xs[i + 1] * sx
            hem = HEMS[s][i]
            span(-0.43, -0.37, x0, x1, hem, 0.95, 'CK' if i != 1 else 'CL', f'coatH.{s}')
            span(-0.435, -0.365, x0, x1, hem, hem + 0.045, 'LN', f'coatH.{s}')              # lining shows at the hem
            mid = (x0 + x1) / 2
            span(-0.42, -0.38, mid - 0.035 * sx, mid + 0.035 * sx, hem - 0.10, hem, 'CK', f'coatH.{s}')   # points
        span(-0.435, -0.365, 0.30 * sx, 0.40 * sx, 0.62, 0.84, 'CD', f'coatH.{s}')          # pocket
        span(-0.44, -0.435, 0.30 * sx, 0.40 * sx, 0.80, 0.84, 'CL', f'coatH.{s}')
        span(-0.445, -0.44, 0.34 * sx, 0.36 * sx, 0.805, 0.835, 'MT', f'coatH.{s}')
        for z in (1.06, 1.20, 1.34):
            span(-0.445, -0.43, 0.15 * sx - 0.02 * sx, 0.15 * sx + 0.02 * sx, z, z + 0.04, 'MT', f'coatF.{s}')   # buttons
        span(-0.20, 0.18, 0.40 * sx, 0.46 * sx, 0.95, 1.44, 'CK', f'coatS.{s}')           # side flaps
        span(-0.20, 0.18, 0.40 * sx, 0.46 * sx, 0.55, 0.95, 'CK', f'coatS.{s}')
        span(-0.22, 0.20, 0.395 * sx, 0.405 * sx, 0.55, 0.60, 'LN', f'coatS.{s}')
        span(-0.20, 0.0, 0.46 * sx, 0.49 * sx, 0.55, 0.70, 'CL', f'coatS.{s}')
    span(0.16, 0.24, -0.44, 0.44, 1.00, 1.44, 'CK', 'coatB.1')
    span(0.155, 0.245, -0.03, 0.03, 1.05, 1.40, 'CL', 'coatB.1')                           # back seam
    span(0.20, 0.28, -0.44, 0.44, 0.62, 1.00, 'CK', 'coatB.2')
    span(0.195, 0.285, -0.03, 0.03, 0.66, 0.98, 'CL', 'coatB.2')
    span(0.15, 0.20, -0.44, 0.44, 0.62, 0.70, 'LN', 'coatB.2')
    for i, (x0, x1, hem) in enumerate(((-0.44, -0.15, 0.44), (-0.15, 0.15, 0.36), (0.15, 0.44, 0.46))):
        span(0.23, 0.31, x0, x1, hem, 0.62, 'CK' if i != 1 else 'CL', 'coatB.3')
        span(0.225, 0.315, x0, x1, hem, hem + 0.05, 'LN', 'coatB.3')
        mid = (x0 + x1) / 2
        span(0.24, 0.30, mid - 0.05, mid + 0.05, hem - 0.10, hem, 'CK', 'coatB.3')
    span(0.31, 0.32, -0.30, -0.18, 0.50, 0.58, 'CD', 'coatB.3')                            # a mended tear
    span(0.315, 0.32, -0.30, -0.18, 0.54, 0.55, 'EY', 'coatB.3')


# ------------------------------------------------------------------ motion
RIG = dict(pelvis='hips', spine='spine', head='head',
           thigh='legU.%', shin='legF.%', foot='foot.%',
           armL=('armL.U', 'armL.F'), armR=('armR.U', 'armR.F'),
           L1=0.60, L2=0.56, toe=0.46, heel=0.14, ankle=0.12, hip=0.20)
WALK = dict(stride=24, duty=0.62)
RUN = dict(stride=30, duty=0.40)


def add(p, bone, v):
    o = p.get(bone, (0.0, 0.0, 0.0))
    p[bone] = (o[0] + v[0], o[1] + v[1], o[2] + v[2])
    return p


def _coat(p, ph, amp=1.0, drag=0.0, flare=0.0):
    """the coat follows the legs and lags the body: front flaps, hems, side flaps, a three-part tail"""
    a = TAU * ph
    for sx, s in ((1, 'L'), (-1, 'R')):
        th = p.get(f'legU.{s}', (0, 0, 0))[0]
        push = 0.85 * min(th, 0.0) + 0.30 * max(th, 0.0)
        o = 0.0 if s == 'L' else 1.3
        add(p, f'coatF.{s}', (push + 0.4 * drag + 2.5 * amp * S(a + o), -sx * flare * 0.8, 0))
        add(p, f'coatH.{s}', (0.45 * push + 0.7 * drag + 5.0 * amp * S(a + o + 1.0), -sx * flare * 0.6, 3 * amp * S(a + o + 2)))
        add(p, f'coatS.{s}', (0.3 * push + 0.5 * drag + 2 * amp * S(a + o + 0.5), -sx * (flare * 1.2 + 4 * amp * S(a + o + 1.4)), 0))
    for k, b in enumerate(('coatB.1', 'coatB.2', 'coatB.3')):
        add(p, b, (drag * (0.7 + 0.35 * k) + flare * 0.5 + amp * (3 + 3.5 * k) * S(a - 0.9 * k),
                   0, amp * (2 + 3 * k) * S(a - 0.7 * k + 1.0)))
    return p


def _tend(p, f, period, amp, lift=0.0, spread=0.0, ph0=0.0):
    ph = TAU * f / period + ph0
    for sx, s in ((1, 'L'), (-1, 'R')):
        o = 0.0 if s == 'L' else 2.1
        for k in (1, 2, 3):
            p[f'tend.{s}.{k}'] = (lift * (1.0 if k == 1 else 0.55) + amp * (0.8 + 0.5 * k) * S(ph - 0.8 * k + o),
                                  0,
                                  -sx * spread * (1.0 if k == 1 else 0.6) + amp * (0.7 + 0.6 * k) * S(ph - 0.9 * k + o + 1.2))
    return p


def _planted(p, feet=(0.0, 0.0), lift=(0.0, 0.0), pitch=(0.0, 0.0)):
    M.stance(p, RIG, feet=feet, lift=lift, pitch=pitch)
    return p


def idle(f):                                    # 180 f: hunched breathing, a head snap, fingers that cannot keep still
    ph = TAU * f / 180
    s = S(ph)
    tw1 = S(TAU * f / 7) * EASE(CL(1 - abs(f - 62) / 9))
    tw2 = S(TAU * f / 6) * EASE(CL(1 - abs(f - 138) / 8))
    chat = S(TAU * f / 5) * EASE(CL(1 - abs(f - 108) / 16))
    fid = lambda o: S(TAU * f / 22 + o)
    p = {'hips': (2, 0, 2 * S(ph + 0.4)),
         'spine': (12 + 2.5 * s, 0, 3 * S(ph + 0.6)),
         'chest': (8 + 3 * S(ph + 0.9), 0, 5 * S(ph + 1.2)),
         'head': (4 - 4 * S(ph + 1.1) + 6 * tw1, 0, 12 * S(TAU * f / 360) + 22 * tw1 - 26 * tw2),
         'jaw': (10 + 5 * S(2 * ph + 0.5) + 22 * abs(chat), 0, 0),
         'armR.U': (-3 + 2 * s, 9 + 2 * s, 0), 'armR.F': (-10 - 3 * S(ph + 0.5), 0, 0),
         'handR': (4 * S(ph + 1.0), 0, 0), 'fingR': (-14 + 8 * fid(0.0), 0, 0),
         'armL.U': (4 * S(ph + 0.3), -10 - 2 * s, 0), 'armL.F': (-14 + 5 * S(ph + 0.9), 0, 0),
         'handL': (6 * S(ph + 1.4), 0, 0), 'fingL': (-10 + 14 * fid(1.5) * (0.5 + 0.5 * S(ph * 2)), 0, 0),
         'root_loc': (0.02 * S(ph + 0.4), 0.01 * s, -0.07 - 0.01 * s)}
    _planted(p)
    _coat(p, ph * 2, amp=1.0)
    _tend(p, f, 150, 6.0, lift=6.0, spread=8.0)
    return p


def walk(f):                                    # 64 f: a lurching, dragging gait, the big arm swinging low
    ph = f / 64
    p = M.biped(ph, RIG, knee_swing=52, knee_load=16, lean=12, pelvis_lean=5,
                sway=0.04, yaw=10, roll=7, arm=18, arm_scale=(1.2, 0.5), limp=0.30, head_bob=4, **WALK)
    add(p, 'chest', (9, 0, 0))
    add(p, 'head', (4 + 4 * S(TAU * ph * 2), 0, 8 * S(TAU * ph + 0.6)))
    add(p, 'jaw', (12 + 8 * S(TAU * ph * 2 + 1), 0, 0))
    add(p, 'armR.U', (0, 9, 0))
    add(p, 'armL.U', (0, -10, 0))
    add(p, 'fingR', (-12 + 6 * S(TAU * ph * 2), 0, 0))
    add(p, 'fingL', (-10 + 10 * S(TAU * ph * 3), 0, 0))
    _coat(p, ph, amp=1.4, drag=6.0)
    _tend(p, f, 64, 9.0, lift=8.0, spread=8.0)
    return p


def run(f):                                     # 40 f: thrown forward on all its weight, claws trailing
    ph = f / 40
    p = M.biped(ph, RIG, knee_swing=96, knee_load=20, lean=22, pelvis_lean=8, sway=0.02, yaw=12,
                roll=5, arm=34, elbow=30, arm_scale=(1.3, 0.6), flight=0.06, head_bob=4, push=42, **RUN)
    add(p, 'chest', (12, 0, 0))
    add(p, 'head', (-10, 0, 6 * S(TAU * ph)))
    add(p, 'jaw', (30 + 8 * S(TAU * ph * 2), 0, 0))
    add(p, 'armR.U', (0, 18, 0))
    add(p, 'armL.U', (0, -16, 0))
    add(p, 'fingR', (-20, 0, 0))
    add(p, 'fingL', (-18, 0, 0))
    _coat(p, ph, amp=2.0, drag=26.0, flare=6.0)
    _tend(p, f, 40, 10.0, lift=30.0, spread=14.0)
    return p


def _turn(f, sgn):                              # 44 f: short stamping steps, head and tendrils leading
    u = EASE(CL(f / 44))
    p = M.biped(f / 22, RIG, stride=8, knee_swing=44, knee_load=8, duty=0.6, lean=10, pelvis_lean=3,
                sway=0.025, yaw=4, roll=4, arm=7, arm_scale=(1.2, 0.5), head_bob=2)
    add(p, 'chest', (9, 0, 0))
    add(p, 'armR.U', (0, 9, 0))
    add(p, 'armL.U', (0, -10, 0))
    add(p, 'fingR', (-12, 0, 0))
    add(p, 'fingL', (-10, 0, 0))
    lead = S(math.pi * u)
    p['root'] = (0, 0, sgn * 46 * u)
    add(p, 'spine', (0, 0, sgn * 12 * lead))
    add(p, 'head', (0, 0, sgn * 26 * lead))
    add(p, 'jaw', (14, 0, 0))
    _coat(p, f / 44, amp=1.2, drag=sgn * 4.0, flare=8 * lead)
    _tend(p, f, 44, 9.0, lift=10.0, spread=10.0 + 14 * lead)
    return p


def turn_l(f):
    return _turn(f, 1)


def turn_r(f):
    return _turn(f, -1)


def attack(f):                                  # 76 f: the great arm hauled up and back, then torn down across
    a = EASE(CL(f / 28))
    b = EASE(CL((f - 28) / 10))
    r = EASE(CL((f - 40) / 34))
    wind = a * (1 - b)
    hit = b * (1 - r)
    k = b * (1 - r)
    shake = S(TAU * f / 4) * (1.0 if 18 <= f < 28 else 0.0)
    p = {'hips': (3 * wind, 0, -10 * wind + 12 * hit),
         'spine': (12 - 10 * wind + 14 * hit, 0, -26 * wind + 30 * hit),
         'chest': (8 - 14 * wind + 22 * hit, 0, -14 * wind + 18 * hit),
         'head': (4 + 12 * hit, 0, 18 * wind - 24 * hit + 2 * shake),
         'jaw': (10 + 34 * wind + 30 * hit, 0, 0),
         'armR.U': (10 + 26 * wind - 92 * hit + 2 * shake, 9 + 72 * wind - 56 * hit, 0),
         'armR.F': (-10 - 52 * wind + 40 * hit, 0, 0),
         'handR': (0, 0, 0),
         'fingR': (-14 + 38 * wind - 40 * hit, 0, 0),
         'armL.U': (4 - 20 * wind + 34 * hit, -10 - 16 * wind - 10 * hit, 0),
         'armL.F': (-14 - 26 * wind, 0, 0), 'handL': (0, 0, 0), 'fingL': (-10 - 20 * hit, 0, 0),
         'root_loc': (0, 0.05 * wind - 0.30 * k, -0.07 - 0.07 * wind - 0.10 * k)}
    st = EASE(CL((f - 20) / 14)) * (1 - EASE(CL((f - 52) / 20)))
    air = S(math.pi * CL((f - 20) / 14)) + S(math.pi * CL((f - 52) / 20))
    _planted(p, feet=(0.30 * st, 0.0), lift=(0.07 * air, 0.0), pitch=(0, 18 * k))
    _coat(p, f / 38, amp=0.8, drag=-18 * wind + 36 * hit, flare=10 * hit)
    _tend(p, f, 34, 7.0, lift=-10 * wind + 36 * hit, spread=10 + 20 * hit)
    return p


def attack2(f):                                 # 70 f: coil like a spring, then drive the dagger fingers straight out
    a = EASE(CL(f / 26))
    b = EASE(CL((f - 26) / 9))
    r = EASE(CL((f - 38) / 32))
    coil = a * (1 - b)
    st = b * (1 - r)
    quiver = S(TAU * f / 4) * (1.0 if 16 <= f < 26 else 0.0)
    p = {'hips': (-2 * coil, 0, 10 * coil - 12 * st),
         'spine': (12 - 18 * coil + 20 * st, 0, 28 * coil - 26 * st),
         'chest': (8 - 12 * coil + 22 * st, 0, 16 * coil - 20 * st),
         'head': (4 - 6 * coil + 8 * st, 0, -20 * coil + 26 * st + 2 * quiver),
         'jaw': (10 + 20 * coil + 52 * st, 0, 0),
         'armL.U': (4 + 44 * coil - 98 * st + 2 * quiver, -10 - 18 * coil + 8 * st, 0),
         'armL.F': (-14 - 40 * coil + 12 * st, 0, 0),
         'handL': (0, 0, 0), 'fingL': (-10 + 40 * coil + 10 * st, 0, 0),
         'armR.U': (10 - 24 * coil + 40 * st, 9 + 10 * coil + 24 * st, 0),
         'armR.F': (-10 - 20 * coil, 0, 0), 'fingR': (-14 - 20 * st, 0, 0),
         'root_loc': (0, 0.06 * coil - 0.42 * st, -0.07 - 0.07 * coil - 0.10 * st)}
    stp = EASE(CL((f - 22) / 14)) * (1 - EASE(CL((f - 52) / 20)))
    air = S(math.pi * CL((f - 22) / 14)) + S(math.pi * CL((f - 52) / 20))
    _planted(p, feet=(0.0, 0.40 * stp), lift=(0.0, 0.07 * air), pitch=(14 * st, 0))
    _coat(p, f / 35, amp=0.8, drag=-14 * coil + 40 * st, flare=6 * st)
    _tend(p, f, 30, 6.0, lift=-8 * coil + 30 * st, spread=8 + 18 * st)
    return p


def hit(f):                                     # 44 f: thrown off balance, jaw wrenched open, arms flung out
    k = EASE(f / 6) if f < 6 else max(0.0, 1 - EASE((f - 6) / 38))
    w = S(TAU * f / 12) * max(0.0, 1 - f / 44)
    p = {'hips': (-8 * k, 0, 6 * w),
         'spine': (12 - 26 * k, 0, 10 * w),
         'chest': (8 - 20 * k, 0, -8 * w),
         'head': (4 - 36 * k, 0, -18 * w),
         'jaw': (10 + 42 * k, 0, 0),
         'armR.U': (10 + 26 * k, 9 + 34 * k, 0), 'armR.F': (-10 - 20 * k, 0, 0), 'fingR': (-14 + 40 * k, 0, 0),
         'armL.U': (4 + 30 * k, -10 - 40 * k, 0), 'armL.F': (-14 - 26 * k, 0, 0), 'fingL': (-10 + 40 * k, 0, 0),
         'root_loc': (0.012 * w, 0.10 * k, -0.07 - 0.05 * k)}
    _planted(p, pitch=(-10 * k, -6 * k))
    _coat(p, f / 18, amp=1.0 + 2 * k, drag=24 * k, flare=14 * k)
    _tend(p, f, 18, 12.0 * max(0.2, 1 - f / 44), lift=34 * k, spread=20 * k)
    return p


def _collapse(c):
    """c = 0 standing hunched, 1 = knees down, folded over its great arm"""
    p = {'hips': (8 * c, 0, 0),
         'spine': (12 + 36 * c, 0, 6 * c),
         'chest': (8 + 12 * c, 0, 8 * c),
         'head': (4 + 24 * c, 0, 20 * c),
         'jaw': (10 + 38 * c, 0, 0),
         'armR.U': (10 - 64 * c, 9 + 12 * c, 0), 'armR.F': (-10 - 80 * c, 0, 0), 'fingR': (-14 - 16 * c, 0, 0),
         'armL.U': (4 - 54 * c, -10 - 14 * c, 0), 'armL.F': (-14 - 60 * c, 0, 0), 'fingL': (-10 + 10 * c, 0, 0),
         'coatS.L': (0, -34 * c, 0), 'coatS.R': (0, 34 * c, 0),
         'root_loc': (0, -0.40 * c, -0.07 - 0.50 * c)}
    return _planted(p, pitch=(70 * c, 66 * c))


def death(f):                                   # 130 f: convulses, the legs go, it sags over its arm, the tendrils die last
    j = EASE(f / 10) if f < 10 else max(0.0, 1 - EASE(CL((f - 10) / 24)))
    c = EASE(CL((f - 34) / 64))
    tw = S(TAU * f / 14) * max(0.0, 1 - f / 52)
    p = _collapse(c)
    p['spine'] = (p['spine'][0] - 24 * j, 0, p['spine'][2] + 12 * tw)
    p['head'] = (p['head'][0] - 34 * j, 0, p['head'][2] - 14 * tw)
    p['jaw'] = (p['jaw'][0] + 30 * j, 0, 0)
    p['armL.U'] = (p['armL.U'][0] + 24 * j, p['armL.U'][1] - 36 * j, 0)
    p['armR.U'] = (p['armR.U'][0] + 20 * j, p['armR.U'][1] + 30 * j, 0)
    _coat(p, f / 30, amp=1.4 * (1 - 0.8 * c), drag=20 * j + 30 * c, flare=10 * j)
    _tend(p, f, 22, 10.0 * (1 - 0.85 * CL((f - 30) / 80)), lift=30 * j - 20 * c, spread=14 * j)
    return p


def spawn(f):                                   # 100 f: dragged up out of a crouch, thrashing, then the first shriek
    c = 1 - EASE(CL((f - 12) / 58))
    sh = S(TAU * f / 7) * EASE(CL(1 - abs(f - 74) / 16))
    st = EASE(CL((f - 66) / 12)) * (1 - EASE(CL((f - 88) / 12)))
    p = _collapse(c)
    p['spine'] = (p['spine'][0] - 18 * st, 0, p['spine'][2] + 8 * sh)
    p['head'] = (p['head'][0] - 40 * st, 0, p['head'][2] + 14 * sh)
    p['jaw'] = (p['jaw'][0] + 40 * st, 0, 0)
    p['armL.U'] = (p['armL.U'][0], p['armL.U'][1] - 26 * st, 0)
    p['armR.U'] = (p['armR.U'][0], p['armR.U'][1] + 26 * st, 0)
    _coat(p, f / 26, amp=1.0 + abs(sh), drag=22 * c, flare=14 * st)
    _tend(p, f, 16, 8.0 + 8 * abs(sh), lift=20 * st, spread=16 * st)
    return p


def special(f):                                 # 150 f: folds in on itself, arches back, the jaw unhinges and it howls
    g = EASE(CL(f / 34))
    ar = EASE(CL((f - 34) / 46))
    b = EASE(CL((f - 82) / 10))
    r = EASE(CL((f - 100) / 46))
    fold = g * (1 - ar)
    arch = ar * (1 - b)
    out = b * (1 - r)
    tr = S(TAU * f / 5) * (1.0 if 60 <= f < 82 else 0.0)
    p = {'hips': (8 * fold - 8 * arch + 4 * out, 0, 3 * tr),
         'spine': (12 + 34 * fold - 40 * arch + 10 * out, 0, 4 * tr),
         'chest': (8 + 20 * fold - 36 * arch + 14 * out, 0, 3 * tr),
         'head': (4 + 30 * fold - 52 * arch + 20 * out, 0, 6 * tr),
         'jaw': (10 + 10 * fold + 20 * arch + 52 * out, 0, 0),
         'armR.U': (10 - 40 * fold + 10 * arch - 20 * out, 9 - 6 * fold + 54 * arch + 20 * out, 0),
         'armR.F': (-10 - 40 * fold + 10 * arch, 0, 0), 'fingR': (-14 + 30 * arch - 20 * fold, 0, 0),
         'armL.U': (4 - 50 * fold + 10 * arch - 12 * out, -10 + 10 * fold - 56 * arch - 20 * out, 0),
         'armL.F': (-14 - 40 * fold + 10 * arch, 0, 0), 'fingL': (-10 + 40 * arch - 20 * fold, 0, 0),
         'root_loc': (0, -0.03 * fold + 0.05 * arch, -0.07 - 0.14 * fold + 0.06 * arch - 0.06 * out)}
    _planted(p, pitch=(20 * arch, 20 * arch))
    _coat(p, f / 24, amp=1.0 + 2 * abs(tr) + 2 * out, drag=10 * fold - 16 * arch + 20 * out, flare=34 * (arch + out))
    _tend(p, f, 20, 7.0 + 6 * abs(tr) + 10 * out, lift=-10 * fold + 40 * arch + 20 * out,
          spread=40 * arch + 30 * out)
    return p


MOB['speeds'] = {'Walk': M.studs_per_second(RIG, WALK['stride'], WALK['duty'], 64, STUDS),
                 'Run': M.studs_per_second(RIG, RUN['stride'], RUN['duty'], 40, STUDS)}
CLIPS = {'Idle': (180, idle), 'Walk': (64, walk), 'Run': (40, run),
         'TurnL': (44, turn_l), 'TurnR': (44, turn_r),
         'Attack': (76, attack), 'Attack2': (70, attack2), 'Hit': (44, hit), 'Death': (130, death),
         'Special': (150, special), 'Spawn': (100, spawn)}
