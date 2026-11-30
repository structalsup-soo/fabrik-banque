# REINE DES SQUELETTES: a giant, hunched skeleton queen in royal-blue rags, bones of pale blue ice.
# Units: metres, Z up, front = -Y, the mob's left = +X. STUDS 5 -> about 18 studs to the crown's tip.
import math
import motion as M

S, TAU, PI = math.sin, math.tau, math.pi
C_ = math.cos
EASE = lambda u: u * u * (3 - 2 * u)
CL = lambda u: max(0.0, min(1.0, u))

NAME = 'ReineSquelette'
STUDS = 5.0
FPS = 60

# bone in four tones of light blue (BL lit / BM main / BS shade / BD deep), cloth in four tones of royal
# blue (RL trim / RB main / RD shade / RK deep), VO the holes, TE teeth and claw tips, ST the old blade,
# GL the eyes and the crown's gems, GH the heart behind the ribs
PALETTE = dict(
    BL='d9f0ff', BM='a3d2f7', BS='6fa3d8', BD='44699f',
    RL='4a72f2', RB='2346cf', RD='172b8c', RK='0c1552',
    VO='04061a', TE='f2fbff', ST='8090b4',
    GL='7fe9ff', GH='39c6ff')
GLOW = {'GL', 'GH'}
NOSTUD = ('BL', 'BM', 'BS', 'BD', 'VO', 'TE', 'ST', 'GL', 'GH')

MOB = dict(
    id='reine_squelette', name='REINE DES SQUELETTES', kind='boss', accent='#3f66ee',
    tag='boss squelette · 18 studs',
    weapon=['handL', 'handR'],
    voice={'matter': 'bone', 'pitch': 0.85},
    hits={'Attack': dict(win=(24, 36), shape='cone', deg=120,
                         note='les deux griffes se referment en ciseaux devant elle'),
          'Attack2': dict(win=(34, 60), shape='line', w=4.0, range=22.0,
                          note='son crâne lancé droit devant, qui mord et revient'),
          'Special': dict(win=(70, 110), shape='circle', range=15.0,
                          note='la cage thoracique ouverte, le cœur hurle tout autour')},
    moves={'Idle': "voûtée, les griffes pendantes qui se crispent, elle respire par les côtes ; une fois par boucle son crâne se casse d'un coup sur l'épaule, puis la mâchoire claque dans le vide",
           'Walk': "marche de rôdeuse, rapide, genoux hauts, les bras tenus devant elle griffes ouvertes ; le crâne tique de droite à gauche à chaque pas",
           'Run': "ruée : le buste couché en avant, les deux bras jetés en arrière, le crâne tendu gueule ouverte, les haillons à l'horizontale",
           'TurnL': "le crâne se dévisse d'abord vers la gauche, puis tout le corps le rattrape en pivotant sur le pied gauche",
           'TurnR': "le crâne se dévisse d'abord vers la droite, puis tout le corps le rattrape en pivotant sur le pied droit",
           'Attack': "elle se cambre, les bras ouverts en croix, griffes écartées, puis se jette d'un pas et referme les deux mains en ciseaux devant elle",
           'Attack2': "elle se renverse en arrière, gueule béante, puis fouette le buste : son crâne se décroche du cou, file droit devant en claquant des dents, mord, et revient se poser sur les vertèbres",
           'Special': "elle lève les griffes au ciel, tombe à genoux et les plante dans le sol ; sa cage thoracique s'ouvre comme une gueule, le cœur à nu, elle hurle la tête renversée et l'onde part tout autour",
           'Hit': "le coup lui fait faire un tour complet au crâne sur ses vertèbres, la couronne en retard ; elle recule d'un pied, les bras jetés en l'air",
           'Death': "elle se fige en hurlant, craque à la taille : le buste glisse en arrière et s'écrase sur le dos, le crâne se détache et roule sur le côté ; ses jambes restent debout seules, tremblent, puis tombent à genoux",
           'Spawn': "un tas d'os : les jambes se déplient seules, le buste tombe du ciel et s'emboîte sur le bassin, les deux bras sautent du sol jusqu'aux épaules, le crâne bondit en dernier, se visse d'un tour, et elle hurle"})
MOB['voice'] = dict(cry='rattle', matter='bone', step='heavy', weapon='claw', element='ice', rough=0.9,
                    attacks={'Attack2': 'bite', 'Special': 'blast'},
                    spawn='assemble', death='crumble', treat='cavern')   # bones that find each other; a dry rattle from the bottom of a crypt
MOB['fx'] = dict(style='bone', spawn='assemble', death='crumble')

RIG = dict(pelvis='hips', spine='spine', head='skull',
           thigh='legU.%', shin='legF.%', foot='foot.%',
           armL=('armL.U', 'armL.F'), armR=('armR.U', 'armR.F'),
           L1=0.70, L2=0.66, toe=0.36, heel=0.12, ankle=0.14, hip=0.20)
WALK = dict(stride=24, duty=0.60)
RUN = dict(stride=30, duty=0.38)

BONES = [('root', (0, 0, 0), (0, 0, 0.3), None),
         ('hips', (0, 0, 1.50), (0, 0, 1.62), 'root'),
         ('spine', (0, 0.04, 1.62), (0, 0.04, 2.55), 'hips'),
         ('ribs.L', (0.34, 0.18, 2.25), (0.34, -0.20, 2.25), 'spine'),
         ('ribs.R', (-0.34, 0.18, 2.25), (-0.34, -0.20, 2.25), 'spine'),
         ('neck', (0, 0.04, 2.58), (0, 0.04, 2.78), 'spine'),
         ('skull', (0, 0.02, 2.78), (0, 0.02, 3.20), 'neck'),
         ('jaw', (0, 0.10, 2.84), (0, -0.22, 2.66), 'skull'),
         ('crown', (0, 0, 3.24), (0, 0, 3.50), 'skull'),
         ('veil', (0, 0.30, 3.20), (0, 0.33, 2.60), 'crown'),
         ('cape', (0, 0.27, 2.52), (0, 0.30, 1.60), 'spine'),
         ('cape2', (0, 0.30, 1.60), (0, 0.32, 0.60), 'cape'),
         ('skirtF', (0, -0.19, 1.54), (0, -0.20, 0.85), 'hips'),
         ('skirtB', (0, 0.19, 1.54), (0, 0.20, 0.70), 'hips'),
         ('skirt.L', (0.32, 0, 1.54), (0.33, 0, 0.90), 'hips'),
         ('skirt.R', (-0.32, 0, 1.54), (-0.33, 0, 0.90), 'hips')]
for s, sx in (('L', 1), ('R', -1)):
    BONES += [(f'arm{s}.U', (0.52 * sx, 0.02, 2.50), (0.62 * sx, 0.02, 1.86), 'spine'),
              (f'arm{s}.F', (0.62 * sx, 0.02, 1.86), (0.66 * sx, -0.04, 1.22), f'arm{s}.U'),
              (f'hand{s}', (0.66 * sx, -0.04, 1.22), (0.66 * sx, -0.10, 0.75), f'arm{s}.F'),
              (f'tatter.{s}', (0.62 * sx, 0.09, 1.84), (0.62 * sx, 0.10, 1.40), f'arm{s}.U'),
              (f'legU.{s}', (0.20 * sx, 0, 1.50), (0.21 * sx, 0, 0.80), 'hips'),
              (f'legF.{s}', (0.21 * sx, 0, 0.80), (0.21 * sx, 0, 0.14), f'legU.{s}'),
              (f'foot.{s}', (0.21 * sx, 0, 0.14), (0.21 * sx, -0.20, 0.02), f'legF.{s}')]


def build(K):
    span, limb, box, spike, sides = K.span, K.limb, K.box, K.spike, K.sides

    def bx(y0, y1, xc, xw, z0, z1, k, b):                 # a box by its centre on x
        span(y0, y1, xc - xw, xc + xw, z0, z1, k, b)

    # ---------------- legs: bare bone, long clawed feet ----------------
    for sx, s in sides():
        u, f, ft = f'legU.{s}', f'legF.{s}', f'foot.{s}'
        X = 0.21 * sx
        limb((0.20 * sx, 0, 1.46), (X, 0, 0.84), 0.10, 0.10, 'BM', u)             # femur
        bx(-0.08, 0.08, 0.20 * sx, 0.08, 1.40, 1.52, 'BL', u)                     # its head
        bx(-0.09, 0.09, X, 0.085, 0.80, 0.90, 'BS', u)                            # its knuckle at the knee
        limb((X, -0.03, 0.80), (X, -0.02, 0.16), 0.08, 0.08, 'BM', f)             # tibia
        limb((X + 0.055 * sx, 0.05, 0.76), (X + 0.045 * sx, 0.05, 0.18), 0.045, 0.045, 'BS', f)   # fibula
        bx(-0.135, -0.07, X, 0.06, 0.74, 0.87, 'BL', f)                           # kneecap
        bx(-0.07, 0.07, X, 0.075, 0.12, 0.22, 'BS', f)                            # ankle
        bx(0.0, 0.12, X, 0.065, 0.0, 0.12, 'BS', ft)                              # heel
        bx(-0.14, 0.02, X, 0.085, 0.0, 0.10, 'BM', ft)                            # arch
        for dx in (-0.06, 0.0, 0.06):                                             # three long toes and their claws
            limb((X + dx, -0.12, 0.045), (X + dx * 1.7, -0.31, 0.04), 0.045, 0.06, 'BM', ft)
            limb((X + dx * 1.7, -0.30, 0.035), (X + dx * 1.8, -0.36, 0.03), 0.03, 0.04, 'TE', ft)
        limb((X, 0.10, 0.05), (X, 0.17, 0.035), 0.035, 0.05, 'TE', ft)            # the spur behind the heel

    # ---------------- pelvis, belt and the rags of a royal dress ----------------
    span(-0.14, 0.14, -0.30, 0.30, 1.46, 1.58, 'BM', 'hips')
    for sx in (1, -1):
        box((0.30 * sx, 0.01, 1.63), (0.10, 0.24, 0.20), 'BL', 'hips', rot=(0, -14 * sx, 0))   # the wings of the pelvis
    span(-0.155, -0.14, -0.06, 0.06, 1.47, 1.55, 'VO', 'hips')
    span(-0.17, 0.17, -0.33, 0.33, 1.555, 1.625, 'RD', 'hips')                    # belt
    span(-0.18, 0.18, -0.34, 0.34, 1.58, 1.60, 'RL', 'hips')                      # its trim
    span(-0.22, -0.17, -0.075, 0.075, 1.52, 1.66, 'BL', 'hips')                   # a small skull for a buckle
    span(-0.23, -0.22, -0.055, -0.015, 1.59, 1.63, 'VO', 'hips')
    span(-0.23, -0.22, 0.015, 0.055, 1.59, 1.63, 'VO', 'hips')
    span(-0.23, -0.22, -0.04, 0.04, 1.53, 1.55, 'VO', 'hips')

    span(-0.215, -0.185, -0.12, 0.12, 0.88, 1.56, 'RB', 'skirtF')                 # the front strip
    span(-0.215, -0.185, -0.12, -0.02, 0.72, 0.88, 'RD', 'skirtF')
    span(-0.215, -0.185, 0.03, 0.12, 0.80, 0.88, 'RD', 'skirtF')
    span(-0.228, -0.215, -0.035, 0.035, 1.00, 1.46, 'RL', 'skirtF')               # a faded band down it
    span(-0.232, -0.228, -0.06, 0.06, 1.22, 1.27, 'BM', 'skirtF')                 # a bone pinned across
    span(0.185, 0.215, -0.34, 0.34, 0.80, 1.56, 'RB', 'skirtB')                   # the back of the dress
    for i, zb in enumerate((0.55, 0.70, 0.48, 0.66, 0.52)):                       # torn to ribbons
        x0 = -0.34 + i * 0.136
        span(0.185, 0.215, x0, x0 + 0.12, zb, 0.80, 'RD' if i % 2 else 'RK', 'skirtB')
    span(0.215, 0.225, -0.20, -0.04, 1.00, 1.20, 'RK', 'skirtB')                  # a patch
    for sx, s in sides():
        b = f'skirt.{s}'
        bx(-0.185, 0.185, 0.325 * sx, 0.015, 0.98, 1.56, 'RD', b)
        bx(-0.16, -0.03, 0.325 * sx, 0.015, 0.80, 0.98, 'RK', b)
        bx(0.04, 0.16, 0.325 * sx, 0.015, 0.88, 0.98, 'RB', b)
        bx(-0.05, 0.05, 0.365 * sx, 0.045, 1.30, 1.40, 'BL', b)                   # a skull hung at the hip
        bx(-0.06, -0.05, 0.345 * sx, 0.012, 1.345, 1.375, 'VO', b)
        bx(-0.06, -0.05, 0.385 * sx, 0.012, 1.345, 1.375, 'VO', b)
        bx(-0.012, 0.012, 0.345 * sx, 0.008, 1.40, 1.555, 'BD', b)                # its cord

    # ---------------- lumbar spine, rib cage, the heart behind it ----------------
    for i in range(4):
        z = 1.63 + 0.085 * i
        bx(-0.02, 0.10, 0.0, 0.07, z, z + 0.065, 'BL' if i % 2 else 'BM', 'spine')
        bx(0.10, 0.16, 0.0, 0.025, z + 0.01, z + 0.05, 'BS', 'spine')
    span(0.10, 0.22, -0.07, 0.07, 1.97, 2.56, 'BS', 'spine')                      # the column behind the ribs
    for i in range(7):
        bx(0.22, 0.26, 0.0, 0.022, 1.99 + 0.08 * i, 2.04 + 0.08 * i, 'BL', 'spine')   # its knobs
    W = (0.30, 0.36, 0.38, 0.37, 0.33)
    YF = (-0.20, -0.24, -0.25, -0.24, -0.21)
    for i in range(5):
        z = 2.02 + 0.10 * i
        for sx, s in sides():
            w, yf, rb = W[i], YF[i], f'ribs.{s}'
            bx(0.13, 0.20, (0.07 + w) / 2 * sx, (w - 0.07) / 2, z, z + 0.055, 'BS', 'spine')      # back of the rib
            bx(yf, 0.20, (w - 0.028) * sx, 0.028, z, z + 0.055, 'BM', rb)                         # its side
            inner = 0.20 if (s == 'R' and i == 1) or (s == 'L' and i == 3) else 0.05              # two are broken
            bx(yf, yf + 0.055, (inner + w) / 2 * sx, (w - inner) / 2, z, z + 0.055, 'BL', rb)     # its front
    for sx, s in sides():
        bx(-0.285, -0.245, 0.031 * sx, 0.027, 2.10, 2.50, 'BL', f'ribs.{s}')      # half a sternum each
        bx(-0.29, -0.285, 0.031 * sx, 0.012, 2.20, 2.24, 'VO', f'ribs.{s}')
    limb((-0.27, -0.24, 2.115), (-0.22, -0.30, 2.04), 0.05, 0.05, 'BS', 'ribs.R')   # the broken rib's end, hanging
    box((0.0, -0.03, 2.27), (0.17, 0.17, 0.19), 'GH', 'spine', rot=(18, 0, 30))   # the heart
    limb((0.0, 0.0, 2.34), (0.03, 0.10, 2.52), 0.05, 0.05, 'RK', 'spine')         # what it hangs from
    limb((-0.02, 0.0, 2.20), (-0.05, 0.10, 2.04), 0.04, 0.04, 'RK', 'spine')
    span(-0.02, 0.22, -0.44, 0.44, 2.50, 2.58, 'BM', 'spine')                     # shoulder girdle
    for sx in (1, -1):
        limb((0.04 * sx, -0.17, 2.50), (0.48 * sx, -0.02, 2.56), 0.07, 0.07, 'BL', 'spine')    # collarbone
        bx(0.20, 0.25, 0.30 * sx, 0.13, 2.18, 2.50, 'BS', 'spine')                # shoulder blade
        bx(0.25, 0.26, 0.30 * sx, 0.02, 2.22, 2.40, 'BD', 'spine')                # a crack in it
        bx(-0.17, 0.21, 0.56 * sx, 0.14, 2.52, 2.65, 'RB', 'spine')               # a torn royal pauldron
        bx(-0.18, 0.22, 0.56 * sx, 0.15, 2.52, 2.55, 'RL', 'spine')
        bx(-0.18, -0.17, 0.56 * sx, 0.05, 2.57, 2.63, 'GL', 'spine')              # its gem
        spike((0.60 * sx, 0.02, 2.65), (0.55 * sx, 0, 1), 0.36, 0.10, 'BM', 'TE', 'spine')     # bone spikes through it
        spike((0.52 * sx, -0.10, 2.65), (0.15 * sx, -0.35, 1), 0.22, 0.07, 'BM', 'TE', 'spine')
        spike((0.62 * sx, 0.14, 2.65), (0.75 * sx, 0.35, 1), 0.26, 0.07, 'BS', 'TE', 'spine')
        # the queen's collar: three fins fanned out behind the neck
        limb((0.13 * sx, 0.27, 2.56), (0.28 * sx, 0.31, 3.04), 0.19, 0.045, 'RB', 'spine')
        limb((0.27 * sx, 0.27, 2.56), (0.52 * sx, 0.31, 2.94), 0.16, 0.045, 'RD', 'spine')
        limb((0.40 * sx, 0.27, 2.56), (0.70 * sx, 0.30, 2.78), 0.12, 0.045, 'RK', 'spine')
        limb((0.28 * sx, 0.31, 3.02), (0.31 * sx, 0.32, 3.12), 0.05, 0.03, 'BL', 'spine')      # bone tips on the fins
        limb((0.52 * sx, 0.31, 2.92), (0.57 * sx, 0.32, 3.00), 0.05, 0.03, 'BL', 'spine')
    # the sword someone left in her: hilt out of the chest, the point out of her back
    limb((-0.13, -0.50, 2.46), (-0.17, 0.36, 2.20), 0.10, 0.03, 'ST', 'spine')
    box((-0.13, -0.50, 2.46), (0.26, 0.045, 0.05), 'BD', 'spine', rot=(-17, 0, 0))
    limb((-0.13, -0.50, 2.46), (-0.122, -0.68, 2.515), 0.05, 0.05, 'RK', 'spine')
    box((-0.12, -0.70, 2.52), (0.08, 0.06, 0.08), 'RL', 'spine', rot=(-17, 0, 0))

    # ---------------- neck ----------------
    for i in range(3):
        z = 2.585 + 0.07 * i
        bx(-0.03, 0.11, 0.0, 0.06, z, z + 0.055, 'BM' if i % 2 else 'BL', 'neck')
        bx(0.11, 0.15, 0.0, 0.02, z + 0.01, z + 0.045, 'BS', 'neck')

    # ---------------- skull: too big, cracked, lopsided ----------------
    span(-0.22, 0.24, -0.23, 0.23, 2.94, 3.24, 'BM', 'skull')
    span(-0.19, 0.21, -0.20, 0.20, 3.24, 3.28, 'BL', 'skull')
    span(0.24, 0.29, -0.18, 0.18, 2.98, 3.20, 'BS', 'skull')
    span(-0.22, 0.06, -0.17, 0.17, 2.80, 2.94, 'BM', 'skull')                     # the upper jaw
    for sx in (1, -1):
        bx(-0.21, -0.02, 0.215 * sx, 0.04, 2.87, 2.95, 'BL', 'skull')             # cheekbone
        box((0.125 * sx, -0.245, 3.12), (0.23, 0.07, 0.07), 'BL', 'skull', rot=(0, -16 * sx, 0))   # an angry brow
    span(-0.236, -0.22, 0.03, 0.19, 2.95, 3.10, 'VO', 'skull')                    # left socket, the big one
    span(-0.236, -0.22, -0.17, -0.05, 2.97, 3.08, 'VO', 'skull')                  # right socket
    span(-0.248, -0.236, 0.085, 0.14, 3.00, 3.05, 'GL', 'skull')                  # two points of light
    span(-0.248, -0.236, -0.125, -0.085, 3.01, 3.045, 'GL', 'skull')
    span(-0.236, -0.22, -0.04, 0.04, 2.86, 2.92, 'VO', 'skull')                   # nose hole
    span(-0.236, -0.22, -0.018, 0.018, 2.92, 2.955, 'VO', 'skull')
    span(-0.232, -0.22, -0.02, 0.0, 3.14, 3.24, 'VO', 'skull')                    # the crack down the forehead
    span(-0.232, -0.22, -0.07, -0.02, 3.17, 3.19, 'VO', 'skull')
    span(-0.232, -0.22, -0.09, -0.07, 3.10, 3.19, 'VO', 'skull')
    span(-0.12, 0.06, -0.24, -0.23, 3.02, 3.15, 'VO', 'skull')                    # a hole in the temple
    span(-0.05, 0.12, 0.23, 0.24, 3.08, 3.10, 'VO', 'skull')                      # a crack on the other
    LU = (0.085, 0.04, 0.05, 0.10, 0.0, 0.06, 0.04, 0.09)
    for i, L in enumerate(LU):                                                    # upper teeth, one missing
        if L:
            x = -0.14 + 0.04 * i
            span(-0.238, -0.205, x - 0.016, x + 0.016, 2.80 - L, 2.80, 'TE', 'skull')
    span(-0.23, -0.17, -0.15, 0.15, 2.60, 2.68, 'BM', 'jaw')                      # the jaw's front
    span(-0.245, -0.23, -0.06, 0.06, 2.59, 2.64, 'BS', 'jaw')
    for sx in (1, -1):
        bx(-0.20, 0.10, 0.165 * sx, 0.03, 2.60, 2.67, 'BS', 'jaw')
        bx(0.03, 0.12, 0.165 * sx, 0.03, 2.67, 2.86, 'BS', 'jaw')
    for x, L in ((-0.12, 0.05), (-0.075, 0.03), (-0.03, 0.065), (0.02, 0.03), (0.06, 0.045), (0.105, 0.06)):
        span(-0.225, -0.195, x - 0.016, x + 0.016, 2.68, 2.68 + L, 'TE', 'jaw')

    # ---------------- crown of bone, sunk into the skull, and what is left of a veil ----------------
    span(-0.262, -0.22, -0.265, 0.265, 3.22, 3.31, 'RD', 'crown')
    span(0.24, 0.30, -0.265, 0.265, 3.22, 3.31, 'RD', 'crown')
    for sx in (1, -1):
        bx(-0.262, 0.30, 0.248 * sx, 0.018, 3.22, 3.31, 'RK', 'crown')
        bx(-0.275, -0.262, 0.15 * sx, 0.025, 3.245, 3.285, 'GL', 'crown')
    span(-0.268, -0.262, -0.265, 0.265, 3.30, 3.318, 'RL', 'crown')
    span(-0.28, -0.262, -0.04, 0.04, 3.235, 3.30, 'GL', 'crown')                  # the gem on her brow
    spike((0.0, -0.235, 3.31), (0, -0.12, 1), 0.38, 0.09, 'BM', 'TE', 'crown')
    spike((0.22, -0.22, 3.31), (0.35, -0.2, 1), 0.26, 0.07, 'BM', 'TE', 'crown')
    spike((-0.22, -0.22, 3.31), (-0.35, -0.2, 1), 0.20, 0.07, 'BS', 'TE', 'crown')
    spike((0.25, 0.03, 3.31), (0.45, 0, 1), 0.30, 0.07, 'BM', 'TE', 'crown')
    spike((-0.25, 0.03, 3.31), (-0.45, 0, 1), 0.32, 0.07, 'BM', 'TE', 'crown')
    spike((0.20, 0.27, 3.31), (0.3, 0.3, 1), 0.22, 0.07, 'BS', 'TE', 'crown')
    spike((0.0, 0.28, 3.31), (0, 0.2, 1), 0.28, 0.08, 'BM', 'TE', 'crown')
    limb((-0.20, 0.27, 3.31), (-0.23, 0.29, 3.40), 0.07, 0.07, 'BS', 'crown')     # one spike snapped off
    span(0.31, 0.335, -0.17, -0.06, 2.64, 3.22, 'RB', 'veil')
    span(0.31, 0.335, -0.045, 0.055, 2.46, 3.22, 'RD', 'veil')
    span(0.31, 0.335, 0.07, 0.17, 2.74, 3.22, 'RB', 'veil')

    # ---------------- cape in two lengths, its hem in strips ----------------
    span(0.27, 0.30, -0.46, 0.46, 1.60, 2.54, 'RB', 'cape')
    span(0.30, 0.31, -0.13, 0.13, 2.06, 2.28, 'BM', 'cape')                       # her mark: a skull, sewn on
    span(0.30, 0.31, -0.085, 0.085, 1.97, 2.06, 'BM', 'cape')
    span(0.31, 0.315, -0.09, -0.03, 2.13, 2.20, 'VO', 'cape')
    span(0.31, 0.315, 0.03, 0.09, 2.13, 2.20, 'VO', 'cape')
    for x in (-0.05, 0.0, 0.05):
        span(0.31, 0.315, x - 0.008, x + 0.008, 1.98, 2.05, 'VO', 'cape')
    span(0.30, 0.31, -0.46, 0.46, 1.60, 1.64, 'RL', 'cape')
    span(0.29, 0.32, -0.44, 0.44, 1.02, 1.60, 'RD', 'cape2')
    for i, zb in enumerate((0.66, 0.82, 0.58, 0.76, 0.54, 0.86)):
        x0 = -0.44 + i * 0.147
        span(0.29, 0.32, x0, x0 + 0.13, zb, 1.02, 'RK' if i % 2 else 'RD', 'cape2')
    span(0.32, 0.328, -0.32, -0.16, 1.18, 1.40, 'RK', 'cape2')                    # patches
    span(0.32, 0.328, 0.14, 0.30, 1.30, 1.46, 'RB', 'cape2')

    # ---------------- arms: too long, ending in claws ----------------
    for sx, s in sides():
        aU, aF, h, tt = f'arm{s}.U', f'arm{s}.F', f'hand{s}', f'tatter.{s}'
        box((0.52 * sx, 0.02, 2.48), (0.15, 0.15, 0.15), 'BL', aU)                # shoulder ball
        limb((0.52 * sx, 0.02, 2.44), (0.62 * sx, 0.02, 1.90), 0.09, 0.09, 'BM', aU)
        box((0.62 * sx, 0.02, 1.86), (0.12, 0.12, 0.12), 'BS', aU)                # elbow
        limb((0.563 * sx, 0.02, 2.22), (0.577 * sx, 0.02, 2.14), 0.115, 0.115, 'RB', aU)   # a ribbon knotted on the bone
        limb((0.60 * sx, -0.02, 1.84), (0.64 * sx, -0.07, 1.24), 0.055, 0.055, 'BM', aF)   # radius
        limb((0.65 * sx, 0.05, 1.84), (0.68 * sx, 0.0, 1.24), 0.05, 0.05, 'BS', aF)        # ulna
        limb((0.655 * sx, -0.03, 1.38), (0.66 * sx, -0.035, 1.27), 0.15, 0.13, 'RD', aF)   # a royal cuff
        limb((0.655 * sx, -0.03, 1.385), (0.656 * sx, -0.03, 1.365), 0.16, 0.14, 'RL', aF)
        bx(0.075, 0.095, 0.62 * sx, 0.06, 1.46, 1.86, 'RB', tt)                   # what is left of a sleeve
        bx(0.075, 0.095, 0.60 * sx, 0.03, 1.30, 1.46, 'RD', tt)
        box((0.66 * sx, -0.045, 1.14), (0.15, 0.07, 0.16), 'BM', h)               # palm
        for j, dx in enumerate((-0.06, -0.02, 0.02, 0.06)):                       # four claws
            L = (0.34, 0.43, 0.40, 0.30)[j]
            spike((0.66 * sx + dx, -0.05, 1.07), (dx * 1.2, -0.22, -1), L, 0.05, 'BM', 'TE', h)
        spike((0.66 * sx - 0.07 * sx, -0.06, 1.17), (-0.7 * sx, -0.6, -0.8), 0.22, 0.045, 'BS', 'TE', h)   # thumb

    # ================= detail pass: a queen dead for a very long time =================
    for sx, s in sides():
        u, f = f'legU.{s}', f'legF.{s}'
        limb((0.203 * sx, 0, 1.20), (0.205 * sx, 0, 1.12), 0.125, 0.125, 'RB', u)             # a garter of royal cloth
        bx(-0.085, -0.063, 0.205 * sx, 0.025, 0.98, 1.12, 'RD', u)                            # its loose end
        bx(-0.052, -0.05, 0.207 * sx, 0.006, 0.92, 1.06, 'VO', u)                             # a crack in the femur
        bx(-0.075, -0.07, 0.21 * sx, 0.006, 0.36, 0.58, 'VO', f)                              # and in the shin
        bx(-0.065, -0.02, 0.21 * sx, 0.05, 0.28, 0.32, 'RK', f)                               # an anklet
    for i, x in enumerate((-0.26, -0.16, 0.16, 0.26)):                                        # studs on the belt
        span(-0.185, -0.17, x - 0.02, x + 0.02, 1.57, 1.61, 'GL' if i in (1, 2) else 'BL', 'hips')
    for i in range(4):                                                                        # vertebrae show through the cape's top
        span(0.31, 0.318, -0.02, 0.02, 2.34 + i * 0.05, 2.37 + i * 0.05, 'RK', 'cape')
    for sx in (1, -1):
        bx(-0.185, -0.17, 0.50 * sx, 0.012, 2.57, 2.60, 'BL', 'spine')                        # rivets on the pauldrons
        bx(-0.185, -0.17, 0.62 * sx, 0.012, 2.57, 2.60, 'BL', 'spine')
    span(0.12, 0.20, 0.08, 0.20, 2.42, 2.50, 'RK', 'spine')                                   # dried rags caught in the ribs
    span(-0.08, 0.04, -0.34, -0.33, 2.06, 2.20, 'RD', 'ribs.R')
    limb((0.10, -0.02, 2.02), (0.16, -0.06, 1.90), 0.035, 0.035, 'RK', 'spine')               # a rag hanging inside
    span(0.06, 0.10, 0.232, 0.24, 2.96, 3.02, 'VO', 'skull')                                  # ear hole
    span(0.06, 0.10, -0.24, -0.232, 2.96, 3.02, 'VO', 'skull')
    span(-0.228, -0.22, 0.19, 0.21, 2.97, 3.06, 'BS', 'skull')                                # the socket's chipped rim
    span(-0.10, 0.10, -0.02, 0.02, 3.28, 3.292, 'VO', 'skull')                                # the crack runs over the top


# ------------------------------------------------------------------ what every clip shares

def _stand(p, k=1.0, kl=None, kr=None):
    """her shape: hunched, the skull pushed forward and looking up from under, claws held ready"""
    kl = k if kl is None else kl
    kr = k if kr is None else kr
    M.add(p, 'spine', (16 * k, 0, 0))
    M.add(p, 'neck', (14 * k, 0, 0))
    M.add(p, 'skull', (-18 * k, 0, 0))
    M.add(p, 'crown', (0, 7, 5))
    M.add(p, 'jaw', (7 * k, 0, 0))
    for s, sg, ka in (('L', -1, kl), ('R', 1, kr)):
        M.add(p, 'arm%s.U' % s, (-10 * ka, sg * 12 * ka, 0))
        M.add(p, 'arm%s.F' % s, (-34 * ka, 0, 0))
        M.add(p, 'hand%s' % s, (-16 * ka, 0, 0))
    return p


def _loose(p, f, period, amp, drag=0.0, flat=0.0, still=1.0, cape=None, veil=0.0):
    """cape, veil, rags and sleeves trail behind the body; `flat` lays the dress out when she kneels"""
    ph = TAU * f / period
    a = amp * still
    cape = flat if cape is None else cape
    M.add(p, 'cape', (-6 + a * S(ph + 1.0) + drag + 14 * cape, 0, 0.4 * a * S(ph + 0.5)))
    M.add(p, 'cape2', (1.5 * a * S(ph + 1.7) + 1.3 * drag + 62 * cape, 0, 0.7 * a * S(ph + 1.1)))
    M.add(p, 'veil', (1.6 * a * S(ph + 2.2) + drag + veil, 0, a * S(ph + 1.3)))
    M.add(p, 'skirtF', (-a * S(ph + 0.8) - 0.4 * drag - 80 * flat, 0, 0))
    M.add(p, 'skirtB', (a * S(ph + 1.5) + drag + 80 * flat, 0, 0))
    M.add(p, 'skirt.L', (0.6 * a * S(ph + 1.1), -a * (0.5 + 0.5 * S(ph + 0.4)) - 78 * flat, 0))
    M.add(p, 'skirt.R', (0.6 * a * S(ph + 2.0), a * (0.5 + 0.5 * S(ph + 1.9)) + 78 * flat, 0))
    M.add(p, 'tatter.L', (1.4 * a * S(ph + 2.6) + drag, 0, 0))
    M.add(p, 'tatter.R', (1.4 * a * S(ph + 3.1) + drag, 0, 0))
    return p


def _lean(p):
    """how far the neck's frame is nodded forward, in radians (hips + spine + neck, all about x)"""
    return math.radians(sum(p.get(b, (0, 0, 0))[0] for b in ('hips', 'spine', 'neck')))


def _in_frame(a, wy, wz):
    """a shift wanted in the world (back, up), written in a frame nodded forward by `a`"""
    return C_(a) * wy + S(a) * wz, -S(a) * wy + C_(a) * wz


KNEEL_Y, KNEEL_Z, KNEEL_P = -0.50, -0.765, 70.0     # the pelvis over her knees, shins on the ground, toes tucked

# ------------------------------------------------------------------ clips

def idle(f):                                    # 180 f = 3 s
    ph = TAU * f / 180
    s = S(ph)
    snap = M.bump(f / 180.0, 100 / 180.0, 11 / 180.0)                    # the skull cracks over onto one shoulder
    chat = M.bump(f / 180.0, 138 / 180.0, 18 / 180.0) * abs(S(TAU * f / 6))   # then the jaw rattles
    p = {'hips': (0, 0, 2 * S(ph + 0.4)),
         'spine': (2.5 * s, 0, 3 * S(ph + 0.7)),
         'neck': (2 * S(ph + 1.0), 6 * snap, 0),
         'skull': (1.5 * S(ph + 1.4), 26 * snap, 8 * S(TAU * f / 90) - 12 * snap),
         'jaw': (3 + 3 * S(TAU * f / 60) + 20 * chat, 0, 0),
         'crown': (0, 3 * S(TAU * f / 45) - 8 * snap, 0),
         'ribs.L': (0, 0, 4 + 4 * s), 'ribs.R': (0, 0, -4 - 4 * s),
         'armL.U': (3 * S(ph + 0.3), -2 * s, 0), 'armR.U': (3 * S(ph + 1.2), 2 * s, 0),
         'armL.F': (5 * S(TAU * f / 60), 0, 0), 'armR.F': (5 * S(TAU * f / 60 + 1.4), 0, 0),
         'handL': (14 * S(TAU * f / 90), 0, 0), 'handR': (14 * S(TAU * f / 90 + 1.7), 0, 0),
         'root_loc': (0.03 * s, 0, -0.06 + 0.015 * S(TAU * f / 90))}
    M.stance(p, RIG)
    _stand(p)
    return _loose(p, f, 180, 4.0)


def walk(f):                                    # 48 f = 0.8 s: a prowl, knees high
    p = M.biped(f / 48, RIG, knee_swing=66, knee_load=18, lean=6, pelvis_lean=3, sway=0.03,
                yaw=10, roll=5, arm=12, elbow=6, head_bob=3, **WALK)
    _stand(p)
    M.add(p, 'skull', (0, 7 * S(TAU * f / 24), 0))
    M.add(p, 'jaw', (5 + 5 * S(TAU * f / 12), 0, 0))
    M.add(p, 'armL.U', (-18, 0, 0))
    M.add(p, 'armR.U', (-18, 0, 0))
    M.add(p, 'handL', (16 * S(TAU * f / 24), 0, 0))
    M.add(p, 'handR', (16 * S(TAU * f / 24 + 2.0), 0, 0))
    return _loose(p, f, 48, 12.0, drag=8.0)


def run(f):                                     # 32 f = 0.53 s: thrown forward, arms streaming behind
    p = M.biped(f / 32, RIG, knee_swing=96, knee_load=20, lean=26, pelvis_lean=6, sway=0.02,
                yaw=8, roll=5, arm=8, elbow=4, flight=0.12, head_bob=3, push=38, **RUN)
    _stand(p, 0.5)
    M.add(p, 'armL.U', (64, -14, 0))
    M.add(p, 'armR.U', (64, 14, 0))
    M.add(p, 'armL.F', (10, 0, 0))
    M.add(p, 'armR.F', (10, 0, 0))
    M.add(p, 'handL', (20 * S(TAU * f / 16), 0, 0))
    M.add(p, 'handR', (20 * S(TAU * f / 16 + 1.5), 0, 0))
    M.add(p, 'skull', (-12, 0, 0))
    M.add(p, 'jaw', (26 + 6 * S(TAU * f / 16), 0, 0))
    return _loose(p, f, 32, 16.0, drag=30.0)


def _turn(f, sgn):                              # 36 f = 0.6 s: the skull goes first, the body snaps after it
    look = EASE(CL(f / 9)) * (1 - EASE(CL((f - 20) / 14)))
    u = EASE(CL((f - 8) / 22))
    hop = S(PI * CL((f - 8) / 22))
    p = {'root': (0, 0, sgn * 45 * u),
         'hips': (0, 0, -sgn * 6 * hop),
         'spine': (5 * hop, 0, sgn * 10 * look),
         'neck': (0, 0, sgn * 16 * look),
         'skull': (0, -sgn * 8 * look, sgn * 40 * look),
         'jaw': (10 * look, 0, 0),
         'armL.U': (-6 * hop, -16 * hop, 0), 'armR.U': (-6 * hop, 16 * hop, 0),
         'handL': (-14 * hop, 0, 0), 'handR': (-14 * hop, 0, 0),
         'root_loc': (sgn * 0.05 * hop, 0, -0.06 - 0.05 * hop)}
    M.stance(p, RIG, lift=(0.14 * hop if sgn < 0 else 0.0, 0.14 * hop if sgn > 0 else 0.0),
             pitch=(14 * hop if sgn < 0 else 0.0, 14 * hop if sgn > 0 else 0.0))
    _stand(p)
    return _loose(p, f, 36, 6.0 + 10 * hop, drag=-sgn * 0.0 + 6 * hop)


def turn_l(f):
    return _turn(f, 1)


def turn_r(f):
    return _turn(f, -1)


def attack(f):                                  # 64 f = 1.07 s: arms out in a cross, then both claws shut like shears
    w = EASE(CL(f / 22))
    st = EASE(CL((f - 24) / 9))
    r = EASE(CL((f - 38) / 26))
    k, h = w * (1 - st), st * (1 - r)
    shake = S(TAU * f / 5) * k
    p = {'hips': (-4 * k + 4 * h, 0, 0),
         'spine': (-24 * k + 10 * h, 0, 0),
         'neck': (-8 * k, 0, 0),
         'skull': (12 * k - 12 * h, 0, 3 * shake),
         'jaw': (28 * k + 6 * h, 0, 0),
         'ribs.L': (0, 0, 10 * k), 'ribs.R': (0, 0, -10 * k),
         'armL.U': (24 * k - 72 * h, -76 * k, -34 * h), 'armR.U': (24 * k - 72 * h, 76 * k, 34 * h),
         'armL.F': (30 * k + 18 * h, 0, 0), 'armR.F': (30 * k + 18 * h, 0, 0),
         'handL': (-24 * k + 30 * h + 4 * shake, 0, 0), 'handR': (-24 * k + 30 * h - 4 * shake, 0, 0),
         'root_loc': (0, 0.10 * k - 0.40 * h, -0.06 - 0.05 * k - 0.16 * h)}
    M.stance(p, RIG, feet=(0.42 * h, 0.0), lift=(0.08 * S(PI * st) + 0.06 * S(PI * r), 0.0),
             pitch=(0.0, 18 * h))
    _stand(p)
    return _loose(p, f, 64, 6.0 + 10 * h, drag=-10 * k + 16 * h)


THROW = 3.9                                     # metres the skull flies: 22 studs


def attack2(f):                                 # 96 f = 1.6 s: the skull is whipped off the neck, bites, comes home
    w = EASE(CL(f / 26))
    wh = EASE(CL((f - 26) / 8))
    back = EASE(CL((f - 82) / 14))
    k, hold = w * (1 - wh), wh * (1 - back)
    out = 1 - (1 - CL((f - 30) / 22.0)) ** 2                              # fast off the neck, slowing at the far end
    home = EASE(CL((f - 60) / 20.0))
    d = out * (1 - home)                                                  # 0 on the neck, 1 at the far end
    fly = CL(d / 0.08)
    p = {'hips': (-6 * k + 6 * hold, 0, 0),
         'spine': (-34 * k + 22 * hold, 0, 0),
         'neck': (-14 * k + 4 * hold, 0, 0),
         'skull': (-14 * k, 0, 0),
         'jaw': (38 * k + 6 * hold, 0, 0),
         'ribs.L': (0, 0, 8 * k), 'ribs.R': (0, 0, -8 * k),
         'armL.U': (-30 * k + 58 * hold, -30 * k - 22 * hold, 0),
         'armR.U': (-30 * k + 58 * hold, 30 * k + 22 * hold, 0),
         'armL.F': (-30 * k + 26 * hold, 0, 0), 'armR.F': (-30 * k + 26 * hold, 0, 0),
         'handL': (-20 * k, 0, 0), 'handR': (-20 * k, 0, 0),
         'root_loc': (0, 0.08 * k - 0.12 * hold, -0.06 - 0.04 * k - 0.12 * hold)}
    M.stance(p, RIG, pitch=(0.0, 10 * hold))
    _stand(p)
    a = _lean(p)
    wy = -THROW * d                                                       # where the skull is in the world
    wz = -1.75 * d + 0.35 * S(PI * d)                                     # down to a player's height
    ly, lz = _in_frame(a, wy, wz)
    p['skull_loc'] = (0.0, ly, lz)
    sk = p['skull'][0]
    p['skull'] = (sk * (1 - fly) + (8 - math.degrees(a)) * fly, 0, 14 * S(TAU * f / 8) * fly)
    p['jaw'] = (p['jaw'][0] * (1 - fly) + (6 + 32 * abs(S(TAU * f / 10))) * fly, 0, 0)
    return _loose(p, f, 96, 6.0 + 8 * hold, drag=-12 * k + 14 * hold)


def special(f):                                 # 150 f = 2.5 s: on her knees, claws in the ground, the ribs open
    up = EASE(CL(f / 22))
    dn = EASE(CL((f - 26) / 14))
    op = EASE(CL((f - 50) / 18))
    cl = EASE(CL((f - 112) / 14))
    rise = EASE(CL((f - 122) / 26))
    reach, kneel, open_ = up * (1 - dn), dn * (1 - rise), op * (1 - cl)
    sh = S(TAU * f / 6) * open_
    p = {'hips': (4 * kneel, 0, 0),
         'spine': (-16 * reach + 22 * kneel - 30 * open_, 0, 2 * sh),
         'neck': (-10 * reach - 12 * open_, 0, 0),
         'skull': (-8 * reach - 22 * open_, 0, 3 * sh),
         'jaw': (18 * reach + 36 * open_ + 4 * sh, 0, 0),
         'crown': (3 * sh, 0, 0),
         'ribs.L': (0, 0, 62 * open_ + 3 * sh), 'ribs.R': (0, 0, -62 * open_ - 3 * sh),
         'armL.U': (-150 * reach - 50 * kneel + 26 * open_, -14 * reach - 8 * kneel, 0),
         'armR.U': (-150 * reach - 50 * kneel + 26 * open_, 14 * reach + 8 * kneel, 0),
         'armL.F': (20 * reach + 6 * kneel, 0, 0), 'armR.F': (20 * reach + 6 * kneel, 0, 0),
         'handL': (-10 * reach + 30 * kneel, 0, 0), 'handR': (-10 * reach + 30 * kneel, 0, 0),
         'root_loc': (0, KNEEL_Y * kneel, -0.06 + KNEEL_Z * kneel)}
    M.stance(p, RIG, pitch=(KNEEL_P * kneel, KNEEL_P * kneel))
    _stand(p)
    return _loose(p, f, 150, 5.0 + 12 * open_, drag=8 * open_, flat=CL(1.5 * kneel))


def hit(f):                                     # 40 f = 0.67 s: the blow spins her skull a full turn on the neck
    u = EASE(CL(f / 8))
    r = EASE(CL((f - 12) / 26))
    h = u * (1 - r)
    q = CL((f - 2) / 28.0)
    turn = 360 * (1 - (1 - q) ** 3)                                       # fast, then it winds down into place
    p = {'hips': (-4 * h, 0, 5 * h),
         'spine': (-18 * h, 0, 8 * h),
         'neck': (-8 * h, 0, 0),
         'skull': (0, 10 * S(PI * q), turn),
         'crown': (0, 0, -46 * S(PI * q) * (1 - q)),
         'jaw': (30 * S(PI * q), 0, 0),
         'armL.U': (-34 * h, -34 * h, 0), 'armR.U': (-22 * h, 28 * h, 0),
         'armL.F': (-20 * h, 0, 0), 'armR.F': (-30 * h, 0, 0),
         'handL': (-30 * h, 0, 0), 'handR': (-30 * h, 0, 0),
         'root_loc': (0, 0.12 * h, -0.06 - 0.02 * h)}
    M.stance(p, RIG, feet=(0.0, -0.18 * h), lift=(0.0, 0.05 * S(PI * CL(f / 14))))
    _stand(p)
    return _loose(p, f, 40, 8.0 + 14 * h, drag=-14 * h)


REST = 0.40                                     # how high the fallen trunk's spine lies, on the cape and the blade
DROP = 1.62 - REST


def death(f):                                   # 200 f = 3.3 s: she breaks at the waist; the legs stay up alone, then kneel
    shock = EASE(CL(f / 10))
    rattle = S(TAU * f / 7) * EASE(CL((f - 14) / 8)) * (1 - EASE(CL((f - 44) / 8)))
    t = CL((f - 50) / 44.0)                                               # the trunk leaving the pelvis
    e = EASE(t)
    tl = max(0.0, (f - 94) / 60.0)                                        # seconds since it hit the ground
    bounce = abs(M.jelly(tl, 2.5, 5.0)) if f < 170 else 0.0
    lying = EASE(CL((f - 86) / 24))
    wob = S(TAU * f / 9) * EASE(CL((f - 96) / 10)) * (1 - EASE(CL((f - 126) / 10)))   # the legs, alone
    kneel = EASE(CL((f - 130) / 26))
    roll = EASE(CL((f - 96) / 50.0))                                      # the skull, off the neck and away
    rx_, ry_, rz_ = 0.03 * wob, KNEEL_Y * kneel, -0.06 * (1 - shock) + KNEEL_Z * kneel
    flail = S(PI * CL((f - 46) / 50.0))
    p = {'spine': (16 - 10 * shock * (1 - e) - 106 * e + 9 * bounce, 4 * rattle, 0),
         'neck': (14 - 14 * e, 0, 0),
         'skull': (-18 - 16 * shock * (1 - e) + 34 * e, 0, 450 * roll),
         'jaw': (7 + 34 * shock * (1 - 0.3 * lying), 0, 0),
         'crown': (0, 7, 5),
         'ribs.L': (0, 0, 12 * lying), 'ribs.R': (0, 0, -20 * lying),
         'armL.U': (-10 - 60 * flail - 4 * lying, -12 - 30 * shock * (1 - lying) - 10 * lying, 0),
         'armR.U': (-10 - 80 * flail - 2 * lying, 12 + 30 * shock * (1 - lying) + 16 * lying, 0),
         'armL.F': (-34 + 14 * lying, 0, 0), 'armR.F': (-34 + 4 * lying, 0, 0),
         'handL': (-16 - 20 * shock * (1 - lying), 0, 0), 'handR': (-16 - 20 * shock * (1 - lying), 0, 0),
         'spine_loc': (0.03 * rattle - rx_, 1.20 * e - ry_, -DROP * t * t + 0.07 * bounce - KNEEL_Z * kneel),
         'skull_loc': (0.95 * roll, -0.05 * roll - 0.13 * S(PI * roll), 0.30 * roll),
         'root_loc': (rx_, ry_, rz_)}
    M.stance(p, RIG, pitch=(KNEEL_P * kneel, KNEEL_P * kneel))
    still = (1 - EASE(CL((f - 150) / 30))) * (1 - lying)
    return _loose(p, f, 50, 5.0 + 10 * flail, flat=CL(1.5 * kneel), still=still, cape=0.0)


FALL = 9.0                                      # metres the trunk drops from: it lands on frame 81


def spawn(f):                                   # 224 f = 3.7 s: a heap of bones puts itself together
    stand = EASE(CL((f - 20) / 38))
    t = f / 60.0
    tz = max(0.0, FALL - 4.9 * t * t)                                     # the trunk, falling out of the sky
    hitg = S(PI * CL((f - 81) / 26.0)) * (1 - CL((f - 81) / 26.0))        # the legs take it
    kb = EASE(CL((f - 176) / 16))                                         # only then does she settle into her hunch
    scr = EASE(CL((f - 186) / 8)) * (1 - EASE(CL((f - 206) / 16)))        # the scream
    shake = S(TAU * f / 5) * scr
    ry_, rz_ = KNEEL_Y * (1 - stand), KNEEL_Z * (1 - stand) - 0.06 * stand - 0.50 * hitg
    p = {'spine': (-12 * scr, 0, 2 * shake),
         'neck': (-8 * scr, 0, 0),
         'ribs.L': (0, 0, 16 * scr), 'ribs.R': (0, 0, -16 * scr),
         'spine_loc': (0, 0, tz),
         'root_loc': (0, ry_, rz_)}
    M.stance(p, RIG, pitch=(KNEEL_P * (1 - stand), KNEEL_P * (1 - stand)))
    # the arms lie on the ground either side and jump to the shoulders, the left one first
    arms = {}
    for s, sx, t0 in (('L', 1, 98), ('R', -1, 116)):
        u = CL((f - t0) / 24.0)
        e = EASE(u)
        want = (1.45 * sx * (1 - e), -0.45 * (1 - e), -2.40 * (1 - e) + 1.1 * S(PI * u))
        p['arm%s.U_loc' % s] = (want[0], want[1] - ry_, want[2] - tz - rz_)
        snap = S(PI * CL((f - t0 - 24) / 12.0))                           # it swings once as it locks
        p['arm%s.U' % s] = (-18 * snap - 34 * scr, -sx * 90 * (1 - e) - sx * 44 * scr, 0)
        p['arm%s.F' % s] = (-30 * scr, 0, 0)
        p['hand%s' % s] = (-30 * scr + 6 * shake, 0, 0)
        arms[s] = EASE(CL((f - t0 - 24) / 20.0))
    # the skull waits on the floor in front, rattling, then leaps onto the neck and screws itself on
    u = CL((f - 142) / 24.0)
    e = EASE(u)
    chatter = abs(S(TAU * f / 8)) * (1 - e) * EASE(CL((f - 30) / 20))
    screw = EASE(CL((f - 166) / 16))
    want = (0.25 * (1 - e), -1.55 * (1 - e), -2.55 * (1 - e) + 1.2 * S(PI * u))
    p['skull_loc'] = (want[0], want[1] - ry_, want[2] - tz - rz_)
    p['skull'] = (-12 * chatter - 22 * scr, 0, 360 * screw - 30 * (1 - e) + 3 * shake)
    p['jaw'] = (4 * chatter + 40 * scr + 16 * S(PI * CL((f - 166) / 10.0)), 0, 0)
    p['crown'] = (0, 0, -30 * S(PI * CL((f - 166) / 22.0)))
    _stand(p, kb, kl=arms['L'] * (1 - 0.6 * scr), kr=arms['R'] * (1 - 0.6 * scr))
    return _loose(p, f, 56, 4.0 + 8 * scr + 14 * hitg, drag=-30 * CL(tz / 2.0), flat=CL(1.7 * (1 - stand)), cape=0.0, veil=80 * (1 - e))


MOB['speeds'] = {'Walk': M.studs_per_second(RIG, WALK['stride'], WALK['duty'], 48, STUDS),
                 'Run': M.studs_per_second(RIG, RUN['stride'], RUN['duty'], 32, STUDS)}
CLIPS = {'Idle': (180, idle), 'Walk': (48, walk), 'Run': (32, run),
         'TurnL': (36, turn_l), 'TurnR': (36, turn_r),
         'Attack': (64, attack), 'Attack2': (96, attack2), 'Special': (150, special),
         'Hit': (40, hit), 'Death': (200, death), 'Spawn': (224, spawn)}
