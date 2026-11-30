# DRAGON PRISME: a mythic rainbow dragon standing on its hind legs like a raptor. Red horned head, a
# long orange neck, yellow chest with a prismatic heart, green trunk, cyan hips, a tail that runs from
# blue to violet to a pink crystal fan, wings whose membrane is a rainbow, and a ring of crystals that
# turns behind its shoulders. Boss, about 19 studs to the horns.
# Units: metres, Z up, front = -Y, the mob's left = +X. STUDS 4.5. Clips at 60 fps.
import math
import motion as M

S, C_, TAU, PI = math.sin, math.cos, math.tau, math.pi
EASE = lambda u: u * u * (3 - 2 * u)
CL = lambda u: max(0.0, min(1.0, u))

NAME = 'DragonPrisme'
STUDS = 4.5
FPS = 60

# the rainbow runs from the head to the tail tip: each hue has a main tone (1) and a shade (2).
# BE/BS the belly plates, HO/HG ivory and gold (horns, claws, jewels), VO the dark of the mouth,
# TE teeth, GE the eyes, GC the heart in the chest, GH/GK/GM the crystals of the ring and the tail.
PALETTE = dict(
    R1='ff3b4e', R2='b81d3a', O1='ff8a1f', O2='c4580f', Y1='ffd92e', Y2='c99a12',
    G1='3fd65a', G2='1f8f3d', C1='22d3e6', C2='128a9e', B1='3a6bff', B2='2340b8',
    V1='a04dff', V2='6226b3', P1='ff5fc8', P2='b82d8a',
    BE='fff1c9', BS='e0b96a', HO='fffbe8', HG='ffd24a', VO='1a0b2e', TE='ffffff',
    GE='fff6a0', GC='ff9df0', GH='a8fff4', GK='ffe36b', GM='ff7af0')
GLOW = {'GE', 'GC', 'GH', 'GK', 'GM'}
NOSTUD = ('BE', 'BS', 'HO', 'HG', 'VO', 'TE', 'GE', 'GC', 'GH', 'GK', 'GM')

MOB = dict(
    id='dragon_prisme', name='DRAGON PRISME', kind='boss', accent='#ff5fc8',
    tag='dragon mythique arc-en-ciel · 20 studs',
    weapon=['head', 'jaw'],
    hits={},
    moves={
        'Idle': "campé sur ses pattes arrière, ailes à demi repliées, la couronne de cristaux tourne dans son dos ; sa tête part par à-coups d'oiseau à gauche puis à droite, la queue fouette, et une fois par boucle il claque des mâchoires en frissonnant des ailes",
        'Walk': "trot de rapace, nerveux : le cou pompe d'avant en arrière à chaque pas, la queue tendue fait balancier, les ailes rebondissent",
        'Run': "sprint ventre à terre : le cou et la tête tendus comme une lance, les ailes rabattues en flèche, la queue raide derrière lui",
        'TurnL': "la queue claque d'abord à droite, les ailes s'entrouvrent, puis il saute des deux pattes et retombe tourné à gauche",
        'TurnR': "la queue claque d'abord à gauche, les ailes s'entrouvrent, puis il saute des deux pattes et retombe tourné à droite",
        'Attack': "le cou se replie en S au-dessus des épaules, la gueule s'ouvre, puis il frappe comme un serpent : la tête plonge droit devant jusqu'au sol et les mâchoires claquent",
        'Attack2': "il se cabre, ailes grandes ouvertes, la tête au ciel et le cœur qui gonfle ; puis le cou se tend à l'horizontale, gueule béante, et il crache un souffle arc-en-ciel droit devant en balayant un peu, le recul le fait trembler",
        'Special': "il s'accroupit, bat des ailes une fois et s'arrache du sol ; suspendu, il se roule en boule, puis pique et s'écrase sur ses pattes, les deux ailes plaquées au sol : l'onde part tout autour",
        'Hit': "la tête est chassée sur sa droite, les ailes se lèvent d'instinct comme un bouclier, il recule d'un bloc ; puis il revient en claquant des mâchoires vers celui qui l'a touché",
        'Death': "il se cabre de toute sa hauteur et rugit au ciel ; une aile lâche, puis l'autre, les genoux cèdent et il s'abat à plat ventre, le cou fouette le sol en dernier, la queue retombe ; sa couronne de cristaux reste suspendue une seconde, puis tombe à son tour et se couche devant lui",
        'Spawn': "il descend du ciel en spirale, penché dans le virage, ailes grandes ouvertes, un tour et quart autour de son poste ; il se cabre pour freiner, se pose pattes en avant, replie les ailes, puis déploie tout et rugit",
    })
# a roar with a second voice under it; it comes through a door of light and goes out like broken glass
MOB['voice'] = dict(cry='roar', matter='scale', step='paw', weapon='bite', element='light', rough=0.45, pitch=1.08,
                    attacks={'Attack2': 'spray', 'Special': 'blast'},
                    spawn='portal', death='shatter', treat='doubled')
MOB['fx'] = dict(style='arcane', spawn='portal', death='explode')   # stars and thin rings; it ends in a burst of colours
MOB['lights'] = ['GE', 'GC', 'halo']

RIG = dict(pelvis='hips', spine='spine', head='head',
           thigh='legU.%', shin='legF.%', foot='foot.%',
           armL=('armL.U', 'armL.F'), armR=('armR.U', 'armR.F'),
           L1=0.75, L2=0.70, toe=0.50, heel=0.16, ankle=0.16, hip=0.50)
WALK = dict(stride=24, duty=0.60)
RUN = dict(stride=30, duty=0.38)

HIPZ = 1.61
TAILP = [(0, 0.45, 1.78), (0, 1.05, 1.62), (0, 1.65, 1.45), (0, 2.20, 1.30), (0, 2.70, 1.18), (0, 3.20, 1.10)]
TAIL = ['tail1', 'tail2', 'tail3', 'tail4', 'tail5']
SH, EL, WR, TP = (0.40, -0.55, 2.85), (1.25, -0.25, 3.55), (2.25, -0.35, 3.30), (3.00, -0.05, 2.45)
HALO = (0.0, 0.42, 3.15)                    # the centre of the ring of crystals
HALO_R = 1.05

BONES = [('root', (0, 0, 0), (0, 0, 0.3), None),
         ('hips', (0, 0, HIPZ), (0, 0, 1.80), 'root'),
         ('spine', (0, -0.15, 1.75), (0, -0.55, 2.35), 'hips'),
         ('chest', (0, -0.60, 2.30), (0, -0.75, 2.75), 'spine'),
         ('neck1', (0, -0.85, 2.75), (0, -1.10, 3.15), 'chest'),
         ('neck2', (0, -1.10, 3.15), (0, -1.25, 3.50), 'neck1'),
         ('head', (0, -1.25, 3.50), (0, -1.25, 3.80), 'neck2'),
         ('jaw', (0, -1.15, 3.44), (0, -2.10, 3.38), 'head'),
         ('crest', (0, -1.02, 3.72), (0, -0.70, 3.98), 'head'),
         ('barbel.L', (0.22, -2.15, 3.50), (0.45, -1.90, 3.00), 'head'),
         ('barbel.R', (-0.22, -2.15, 3.50), (-0.45, -1.90, 3.00), 'head'),
         ('halo', HALO, (0, 0.80, 3.15), 'chest')]
for i, b in enumerate(TAIL):
    BONES.append((b, TAILP[i], TAILP[i + 1], TAIL[i - 1] if i else 'hips'))
for s, sx in (('L', 1), ('R', -1)):
    m = lambda q: (q[0] * sx, q[1], q[2])
    BONES += [(f'wing{s}.U', m(SH), m(EL), 'chest'),
              (f'wing{s}.F', m(EL), m(WR), f'wing{s}.U'),
              (f'wing{s}.T', m(WR), m(TP), f'wing{s}.F'),
              (f'arm{s}.U', (0.52 * sx, -0.82, 2.38), (0.58 * sx, -0.88, 1.98), 'chest'),
              (f'arm{s}.F', (0.58 * sx, -0.88, 1.98), (0.58 * sx, -1.20, 1.72), f'arm{s}.U'),
              (f'legU.{s}', (0.50 * sx, 0, HIPZ), (0.50 * sx, 0, 0.86), 'hips'),
              (f'legF.{s}', (0.50 * sx, 0, 0.86), (0.50 * sx, 0, 0.16), f'legU.{s}'),
              (f'foot.{s}', (0.50 * sx, 0, 0.16), (0.50 * sx, -0.30, 0.02), f'legF.{s}')]


def _lerp(a, b, u):
    return tuple(a[i] + (b[i] - a[i]) * u for i in range(3))


def _wing_line(x):
    """the wing's arm at this distance from the spine: (y, z)"""
    pts = (SH, EL, WR, TP)
    for a, b in zip(pts, pts[1:]):
        if x <= b[0] or b is TP:
            u = CL((x - a[0]) / (b[0] - a[0]))
            return a[1] + (b[1] - a[1]) * u, a[2] + (b[2] - a[2]) * u


def _wing_hem(x):
    """the lower edge of the membrane"""
    pts = ((0.45, 2.20), (1.25, 2.02), (2.25, 2.15), (3.0, 2.40))
    for a, b in zip(pts, pts[1:]):
        if x <= b[0] or b is pts[-1]:
            u = CL((x - a[0]) / (b[0] - a[0]))
            return a[1] + (b[1] - a[1]) * u


def build(K):
    span, limb, box, spike, sides = K.span, K.limb, K.box, K.spike, K.sides

    def bx(y0, y1, xc, xw, z0, z1, k, b):                 # a box by its centre on x
        span(y0, y1, xc - xw, xc + xw, z0, z1, k, b)

    # ---------------- legs: cyan thighs, blue shins, violet feet with ivory claws ----------------
    for sx, s in sides():
        u, f, ft = f'legU.{s}', f'legF.{s}', f'foot.{s}'
        X = 0.50 * sx
        limb((X, 0.02, 1.70), (X, 0, 0.90), 0.34, 0.52, 'C1', u)                  # thigh
        bx(-0.22, 0.28, X + 0.15 * sx, 0.05, 1.20, 1.74, 'C2', u)                 # its outer muscle
        bx(-0.16, 0.14, X + 0.21 * sx, 0.02, 1.34, 1.62, 'G1', u)                 # a green scale plate on it
        bx(-0.21, 0.19, X, 0.19, 0.80, 0.94, 'B2', u)                             # knee
        spike((X, -0.20, 0.90), (0, -1, 0.35), 0.26, 0.10, 'HO', 'HG', u)         # knee spur
        limb((X, 0, 0.86), (X, 0.02, 0.20), 0.28, 0.36, 'B1', f)                  # shin
        bx(-0.195, -0.18, X, 0.08, 0.36, 0.74, 'C1', f)                           # a lighter ridge down the shin
        bx(-0.185, 0.22, X, 0.16, 0.24, 0.34, 'HG', f)                             # a gold anklet
        bx(-0.20, -0.185, X, 0.04, 0.26, 0.32, 'GM', f)                           # its stone
        bx(-0.30, 0.16, X, 0.16, 0.0, 0.14, 'V1', ft)                             # the foot
        bx(-0.24, 0.10, X, 0.12, 0.14, 0.18, 'V2', ft)
        for dx in (-0.11, 0.0, 0.11):                                             # three toes and their claws
            bx(-0.40, -0.28, X + dx, 0.045, 0.0, 0.10, 'V2', ft)
            spike((X + dx, -0.39, 0.055), (dx * 0.6, -1, 0), 0.14, 0.08, 'HO', 'HG', ft)
        spike((X, 0.15, 0.06), (0, 1, 0.1), 0.12, 0.08, 'HO', 'HG', ft)           # the spur behind the heel

    # ---------------- hips (cyan), trunk (green), chest (yellow) ----------------
    span(-0.34, 0.52, -0.36, 0.36, 1.40, 2.02, 'C1', 'hips')
    span(-0.30, 0.46, -0.30, 0.30, 2.02, 2.10, 'C2', 'hips')
    span(-0.30, 0.48, -0.26, 0.26, 1.34, 1.40, 'BE', 'hips')                      # the belly plates begin
    span(0.08, 0.48, -0.20, 0.20, 1.30, 1.34, 'BS', 'hips')
    span(-0.90, -0.20, -0.48, 0.48, 1.58, 2.42, 'G1', 'spine')
    span(-0.86, -0.26, -0.40, 0.40, 2.42, 2.52, 'G2', 'spine')
    span(-0.50, -0.20, -0.42, 0.42, 1.48, 1.58, 'G2', 'spine')
    span(-0.94, -0.50, -0.34, 0.34, 1.52, 1.58, 'BE', 'spine')
    span(-0.96, -0.90, -0.34, 0.34, 1.58, 1.84, 'BS', 'spine')
    span(-0.96, -0.90, -0.34, 0.34, 1.86, 2.10, 'BE', 'spine')
    span(-1.08, -0.46, -0.52, 0.52, 2.06, 2.86, 'Y1', 'chest')
    span(-1.00, -0.50, -0.44, 0.44, 2.86, 2.96, 'Y2', 'chest')
    span(-1.14, -1.08, -0.36, 0.36, 2.08, 2.30, 'BE', 'chest')                    # breast plates
    span(-1.14, -1.08, -0.38, 0.38, 2.66, 2.84, 'BE', 'chest')
    for sx in (1, -1):
        bx(-1.14, -1.08, 0.28 * sx, 0.10, 2.32, 2.64, 'BS', 'chest')
        bx(-1.00, -0.50, 0.54 * sx, 0.03, 2.30, 2.80, 'O1', 'chest')              # the shoulder turns orange
        box((0.46 * sx, -0.55, 2.90), (0.36, 0.44, 0.30), 'O1', 'chest')          # where the wing is rooted
        bx(-0.72, -0.40, 0.46 * sx, 0.12, 3.05, 3.11, 'O2', 'chest')
    # the prismatic heart, set in gold
    span(-1.17, -1.08, -0.18, 0.18, 2.32, 2.64, 'HG', 'chest')
    span(-1.20, -1.17, -0.13, 0.13, 2.37, 2.59, 'GC', 'chest')
    box((0, -1.215, 2.48), (0.12, 0.03, 0.12), 'TE', 'chest', rot=(0, 45, 0))    # the spark in it

    # ---------------- neck (orange to red), a gold collar ----------------
    limb((0, -0.78, 2.66), (0, -1.10, 3.16), 0.50, 0.48, 'O1', 'neck1')
    limb((0, -1.02, 2.56), (0, -1.31, 3.02), 0.30, 0.07, 'BE', 'neck1')           # throat plates
    limb((0, -0.86, 2.80), (0, -0.90, 2.87), 0.58, 0.56, 'HG', 'neck1')           # the collar
    box((0, -1.17, 2.72), (0.14, 0.05, 0.14), 'GH', 'neck1', rot=(-32, 45, 0))    # its stone
    limb((0, -1.10, 3.12), (0, -1.25, 3.52), 0.42, 0.42, 'O2', 'neck2')
    limb((0, -1.31, 3.02), (0, -1.45, 3.40), 0.24, 0.06, 'BS', 'neck2')
    for sx in (1, -1):
        bx(-1.12, -0.96, 0.255 * sx, 0.012, 2.92, 3.04, 'Y1', 'neck1')            # loose scales
        bx(-1.26, -1.14, 0.215 * sx, 0.012, 3.26, 3.36, 'R1', 'neck2')

    # ---------------- head: red, long jaws, ivory horns ----------------
    span(-1.70, -1.00, -0.30, 0.30, 3.44, 3.82, 'R1', 'head')
    span(-1.62, -1.05, -0.22, 0.22, 3.82, 3.88, 'P1', 'head')
    span(-2.25, -1.70, -0.22, 0.22, 3.44, 3.70, 'R1', 'head')                     # the snout
    span(-2.25, -2.04, -0.17, 0.17, 3.70, 3.76, 'R2', 'head')
    span(-2.04, -1.70, -0.10, 0.10, 3.70, 3.74, 'P1', 'head')
    spike((0, -2.12, 3.76), (0, -0.3, 1), 0.26, 0.10, 'HO', 'HG', 'head')         # nose horn
    for sx in (1, -1):
        bx(-2.265, -2.25, 0.10 * sx, 0.04, 3.60, 3.66, 'VO', 'head')              # nostril
        bx(-1.62, -1.42, 0.31 * sx, 0.012, 3.61, 3.74, 'GE', 'head')              # the eye
        bx(-1.545, -1.505, 0.325 * sx, 0.006, 3.62, 3.73, 'VO', 'head')           # its slit
        bx(-1.70, -1.36, 0.31 * sx, 0.05, 3.74, 3.81, 'R2', 'head')               # brow
        bx(-1.716, -1.70, 0.26 * sx, 0.035, 3.72, 3.79, 'GE', 'head')             # the eye seen from the front
        bx(-1.36, -1.04, 0.31 * sx, 0.02, 3.48, 3.66, 'O1', 'head')               # cheek plate
        spike((0.19 * sx, -1.08, 3.84), (0.30 * sx, 0.9, 0.72), 0.85, 0.16, 'HO', 'HG', 'head')   # the great horns
        spike((0.31 * sx, -1.14, 3.60), (0.85 * sx, 0.6, 0.25), 0.46, 0.11, 'HO', 'HG', 'head')   # cheek horns
        spike((0.30 * sx, -1.30, 3.48), (0.8 * sx, 0.2, -0.5), 0.24, 0.08, 'HO', 'HG', 'head')
        bx(-0.80, -0.74, 0.39 * sx, 0.085, 4.02, 4.07, 'HG', 'head')              # a gold ring on each horn
        for i in range(5):                                                        # upper teeth
            y = -2.22 + 0.105 * i
            bx(y, y + 0.05, 0.20 * sx, 0.02, 3.35 - (0.07 if i == 1 else 0.0), 3.44, 'TE', 'head')
    span(-2.255, -2.235, -0.13, -0.08, 3.32, 3.44, 'TE', 'head')                  # two fangs at the front
    span(-2.255, -2.235, 0.08, 0.13, 3.32, 3.44, 'TE', 'head')
    span(-2.16, -1.12, -0.17, 0.17, 3.42, 3.44, 'VO', 'head')                     # the roof of the mouth
    span(-2.18, -1.10, -0.19, 0.19, 3.30, 3.40, 'R2', 'jaw')
    span(-2.10, -1.20, -0.14, 0.14, 3.27, 3.30, 'BE', 'jaw')
    span(-2.00, -1.25, -0.08, 0.08, 3.40, 3.42, 'P1', 'jaw')                      # tongue
    spike((0, -1.60, 3.27), (0, 0.6, -1), 0.13, 0.08, 'HO', 'HG', 'jaw')          # chin spike
    for sx in (1, -1):
        for i in range(4):
            y = -2.14 + 0.12 * i
            bx(y, y + 0.05, 0.155 * sx, 0.02, 3.40, 3.47, 'TE', 'jaw')
        limb((0.22 * sx, -2.15, 3.50), (0.42 * sx, -2.06, 3.20), 0.05, 0.05, 'HG', f'barbel.{"L" if sx > 0 else "R"}')
        limb((0.42 * sx, -2.06, 3.20), (0.50 * sx, -1.88, 2.92), 0.04, 0.04, 'HG', f'barbel.{"L" if sx > 0 else "R"}')
        box((0.50 * sx, -1.87, 2.89), (0.08, 0.08, 0.08), 'GK', f'barbel.{"L" if sx > 0 else "R"}')
    for i, k in zip((-2, -1, 0, 1, 2), ('G1', 'B1', 'P1', 'V1', 'C1')):            # the frill behind the skull
        limb((0.09 * i, -1.02, 3.70), (0.24 * i, -0.60, 3.98 - 0.07 * abs(i)), 0.11, 0.05, k, 'crest')
        box((0.24 * i, -0.59, 3.99 - 0.07 * abs(i)), (0.06, 0.06, 0.06), 'HO', 'crest')

    # ---------------- tail: blue, violet, pink, a crystal fan at the tip ----------------
    TW = (0.58, 0.48, 0.38, 0.28, 0.20)
    TK = (('C2', 'B1'), ('B1', 'B2'), ('V1', 'B2'), ('V1', 'V2'), ('P1', 'V2'))
    for i, b in enumerate(TAIL):
        a, c = TAILP[i], TAILP[i + 1]
        limb(a, c, TW[i], TW[i] * 0.9, TK[i][0], b)
        limb((0, a[1] + 0.02, a[2] - TW[i] * 0.46), (0, c[1] - 0.04, c[2] - TW[i] * 0.44), TW[i] * 0.6, 0.04, 'BE' if i % 2 else 'BS', b)
        mid = _lerp(a, c, 0.5)
        limb(_lerp(a, c, 0.42), _lerp(a, c, 0.58), TW[i] + 0.03, TW[i] * 0.9 + 0.03, TK[i][1], b)      # a darker band
    tip = TAILP[5]
    limb(tip, (0, tip[1] + 0.50, tip[2] + 0.05), 0.07, 0.42, 'GM', 'tail5')       # the fan: a blade of crystal on edge
    limb((0, tip[1] - 0.05, tip[2] + 0.12), (0, tip[1] + 0.34, tip[2] + 0.36), 0.06, 0.16, 'P1', 'tail5')
    limb((0, tip[1] - 0.05, tip[2] - 0.10), (0, tip[1] + 0.34, tip[2] - 0.26), 0.06, 0.16, 'P2', 'tail5')
    box((0, tip[1] - 0.02, tip[2]), (0.24, 0.10, 0.24), 'HG', 'tail5')            # its gold socket

    # ---------------- the dorsal plates: one colour further along the rainbow than what carries them ----------------
    def plate(y, z, k, b, h=0.22, L=0.20):
        span(y, y + L, -0.035, 0.035, z, z + h, k, b)
        span(y + L * 0.55, y + L, -0.03, 0.03, z + h, z + h * 1.4, 'HO', b)
    plate(-1.02, 3.10, 'R1', 'neck1'); plate(-0.86, 2.96, 'R1', 'neck1', 0.26)
    plate(-1.16, 3.44, 'P1', 'neck2', 0.18, 0.16)
    plate(-0.82, 2.96, 'O1', 'chest', 0.26, 0.24); plate(-0.58, 2.96, 'O1', 'chest', 0.22)
    plate(-0.72, 2.52, 'Y1', 'spine', 0.30, 0.24); plate(-0.44, 2.52, 'Y1', 'spine', 0.26)
    plate(-0.16, 2.10, 'G1', 'hips', 0.30, 0.24); plate(0.12, 2.10, 'G1', 'hips', 0.26)
    for i, b in enumerate(TAIL[:4]):
        a, c = TAILP[i], TAILP[i + 1]
        for u_ in (0.12, 0.60):
            q = _lerp(a, c, u_)
            plate(q[1], q[2] + TW[i] * 0.42, ('C1', 'C1', 'B1', 'V1')[i], b, 0.20 - 0.03 * i, 0.18)

    # ---------------- wings: violet arms, a rainbow for a membrane ----------------
    BAND = ('R1', 'O1', 'Y1', 'G1', 'C1', 'B1', 'V1', 'P1')
    HEM = ('R2', 'O2', 'Y2', 'G2', 'C2', 'B2', 'V2', 'P2')
    for sx, s in sides():
        wu, wf, wt = f'wing{s}.U', f'wing{s}.F', f'wing{s}.T'
        m = lambda q: (q[0] * sx, q[1], q[2])
        limb(m(SH), m(EL), 0.18, 0.18, 'V2', wu)
        limb(m(EL), m(WR), 0.15, 0.15, 'V2', wf)
        limb(m(WR), m(TP), 0.11, 0.11, 'V1', wt)
        box(m(EL), (0.24, 0.24, 0.24), 'V1', wu)                                  # elbow knuckle
        box(m(WR), (0.20, 0.20, 0.20), 'V1', wf)
        spike(m((1.25, -0.25, 3.66)), (0.1 * sx, 0, 1), 0.30, 0.10, 'HO', 'HG', wu)        # elbow horn
        spike(m((2.25, -0.40, 3.38)), (0.25 * sx, -0.7, 0.7), 0.40, 0.11, 'HO', 'HG', wf)  # the wrist claw
        spike(m((3.00, -0.05, 2.45)), (0.5 * sx, 0, -1), 0.22, 0.08, 'HO', 'HG', wt)       # the tip
        W = (3.0 - 0.45) / 8
        for i in range(8):
            x0, x1 = 0.45 + W * i, 0.45 + W * (i + 1)
            xc = (x0 + x1) / 2
            y, top = _wing_line(xc)
            hem = _wing_hem(xc)
            bone = wu if xc < 1.25 else wf if xc < 2.25 else wt
            cut = hem + (top - hem) * 0.24
            xa, xb = sorted((x0 * sx, x1 * sx))
            span(y - 0.005, y + 0.045, xa, xb, cut, top - 0.03, BAND[i], bone)
            span(y - 0.005, y + 0.045, xa + 0.03, xb - 0.03, hem, cut, HEM[i], bone)       # the scalloped hem
        for xr, zb, bone in ((1.25, 2.04, wu), (1.93, 2.12, wf), (2.57, 2.26, wt)):          # the fingers through it
            y, top = _wing_line(xr)
            limb((xr * sx, y - 0.03, top), ((xr - 0.02) * sx, y - 0.03, zb), 0.06, 0.05, 'V2', bone)

    # ---------------- arms: small, yellow to orange, three claws ----------------
    for sx, s in sides():
        aU, aF = f'arm{s}.U', f'arm{s}.F'
        limb((0.52 * sx, -0.82, 2.42), (0.58 * sx, -0.88, 1.98), 0.17, 0.19, 'Y2', aU)
        box((0.58 * sx, -0.88, 1.98), (0.19, 0.19, 0.19), 'O1', aU)
        limb((0.58 * sx, -0.88, 1.98), (0.58 * sx, -1.16, 1.76), 0.14, 0.15, 'O1', aF)
        box((0.58 * sx, -1.20, 1.72), (0.20, 0.14, 0.16), 'O2', aF)
        for dx in (-0.07, 0.0, 0.07):
            spike((0.58 * sx + dx, -1.26, 1.70), (dx, -0.8, -0.7), 0.22, 0.06, 'HO', 'HG', aF)
        limb((0.58 * sx, -1.00, 1.93), (0.58 * sx, -1.04, 1.90), 0.17, 0.18, 'HG', aF)     # a bracelet

    # ---------------- the ring of crystals behind its shoulders ----------------
    for i in range(7):
        a = TAU * i / 7
        cx, cz = HALO[0] + HALO_R * S(a), HALO[2] + HALO_R * C_(a)
        deg = math.degrees(a)
        box((cx, HALO[1], cz), (0.17, 0.10, 0.50), ('GH', 'GK', 'GM')[i % 3], 'halo', rot=(0, deg, 0))
        box((HALO[0] + (HALO_R - 0.30) * S(a), HALO[1], HALO[2] + (HALO_R - 0.30) * C_(a)),
            (0.11, 0.08, 0.14), 'HG', 'halo', rot=(0, deg, 0))


# ------------------------------------------------------------------ what every clip shares

def _stand(p, k=1.0, fold=1.0, arms=1.0):
    """its shape: the neck in an S, the head looking down its nose, the wings half folded back"""
    M.add(p, 'neck1', (-10 * k, 0, 0))
    M.add(p, 'neck2', (2 * k, 0, 0))
    M.add(p, 'head', (14 * k, 0, 0))
    M.add(p, 'jaw', (5 * k, 0, 0))
    M.add(p, 'tail1', (6 * k, 0, 0))
    for s, sg in (('L', 1), ('R', -1)):
        M.add(p, 'wing%s.U' % s, (0, -14 * sg * fold, 24 * sg * fold))
        M.add(p, 'wing%s.F' % s, (0, 14 * sg * fold, 30 * sg * fold))
        M.add(p, 'wing%s.T' % s, (0, 20 * sg * fold, 20 * sg * fold))
        M.add(p, 'arm%s.U' % s, (-14 * arms, 0, 0))
        M.add(p, 'arm%s.F' % s, (-22 * arms, 0, 0))
    return p


def _tail(p, f, period, amp, lift=0.0, side=0.0, phase=0.0, still=1.0):
    """a wave that runs down the tail, wider toward the tip"""
    for i, b in enumerate(TAIL):
        w = amp * still * (0.5 + 0.28 * i) * S(TAU * f / period - 0.75 * i + phase)
        M.add(p, b, (lift * (0.6 + 0.2 * i), 0, w + side * (0.5 + 0.25 * i)))
    return p


def _soft(p, f, period, amp, flare=0.0, still=1.0):
    """the frill, the barbels and the wing tips trail behind what carries them"""
    ph = TAU * f / period
    a = amp * still
    M.add(p, 'crest', (-24 * flare + a * S(ph + 1.2), 0, 0.6 * a * S(ph + 0.4)))
    M.add(p, 'barbel.L', (1.5 * a * S(ph + 2.0), -a * S(ph + 0.9), 0))
    M.add(p, 'barbel.R', (1.5 * a * S(ph + 2.6), a * S(ph + 1.5), 0))
    M.add(p, 'wingL.T', (0, 0.8 * a * S(ph + 1.9), 0))
    M.add(p, 'wingR.T', (0, -0.8 * a * S(ph + 1.9), 0))
    return p


def _wings(p, up=0.0, back=0.0, tip=0.0):
    """both wings together: `up` lifts them at the shoulder, `back` sweeps them, `tip` curls the hand"""
    for s, sg in (('L', 1), ('R', -1)):
        M.add(p, 'wing%s.U' % s, (0, -up * sg, back * sg))
        M.add(p, 'wing%s.F' % s, (0, -0.5 * up * sg + tip * sg, 0.6 * back * sg))
        M.add(p, 'wing%s.T' % s, (0, 1.4 * tip * sg, 0.4 * back * sg))
    return p


# ------------------------------------------------------------------ clips

def idle(f):                                    # 180 f = 3 s
    ph = TAU * f / 180
    s = S(ph)
    u = f / 180.0
    dl = M.bump(u, 0.20, 0.07)                                   # the head darts left...
    dr = M.bump(u, 0.46, 0.07)                                   # ...then right
    snap = M.bump(u, 0.78, 0.07)                                 # then it snaps at the air and shivers
    chat = snap * abs(S(TAU * f / 10))
    shiver = snap * S(TAU * f / 6)
    look = 26 * dl - 26 * dr
    p = {'hips': (0, 0, 1.5 * S(ph + 0.5)),
         'spine': (2 * s, 0, 0.25 * look),
         'chest': (2.5 * S(ph + 0.4), 0, 0),
         'neck1': (2 * S(ph + 0.9) - 6 * snap, 0, 0.5 * look),
         'neck2': (2 * S(ph + 1.3) - 5 * snap, 0, 0.5 * look),
         'head': (1.5 * S(ph + 1.7) + 6 * snap, -0.3 * look, 0.6 * look),
         'jaw': (2 + 2 * S(TAU * f / 90) + 24 * chat, 0, 0),
         'armL.F': (6 * S(TAU * f / 90), 0, 0), 'armR.F': (6 * S(TAU * f / 90 + 1.6), 0, 0),
         'halo': (0, 360.0 * f / 180, 0),
         'root_loc': (0.02 * s, 0, -0.07 + 0.02 * S(TAU * f / 90))}
    M.stance(p, RIG)
    _stand(p)
    _wings(p, up=3 * S(ph + 0.6) + 7 * shiver, back=2 * s, tip=3 * S(TAU * f / 90) + 4 * shiver)
    _tail(p, f, 90, 9.0)
    return _soft(p, f, 90, 4.0, flare=snap)



def walk(f):                                    # 48 f = 0.8 s: a raptor's trot, the neck pumping
    ph = TAU * f / 24
    p = M.biped(f / 48, RIG, knee_swing=72, knee_load=20, lean=3, pelvis_lean=2, sway=0.03,
                yaw=8, roll=4, arm=10, elbow=8, head_bob=0, **WALK)
    _stand(p)
    pump = S(ph + 0.8)
    M.add(p, 'neck1', (7 * pump, 0, 0))
    M.add(p, 'neck2', (5 * pump, 0, 0))
    M.add(p, 'head', (-12 * pump, 0, 0))
    M.add(p, 'jaw', (3 + 3 * S(ph), 0, 0))
    M.add(p, 'chest', (2 * S(ph + 0.3), 0, 0))
    M.add(p, 'halo', (0, 360.0 * f / 48, 0))
    _wings(p, up=5 * S(ph + 1.4), back=4, tip=6 * S(ph + 2.2))
    _tail(p, f, 48, 10.0, lift=2.0, phase=1.0)
    return _soft(p, f, 24, 7.0)


def run(f):                                     # 30 f = 0.5 s: flat out, a lance of a neck, wings swept like an arrow
    ph = TAU * f / 15
    p = M.biped(f / 30, RIG, knee_swing=100, knee_load=22, lean=16, pelvis_lean=8, sway=0.02,
                yaw=7, roll=4, arm=5, elbow=4, flight=0.14, head_bob=0, push=38, **RUN)
    _stand(p, 0.2, fold=1.0)
    M.add(p, 'chest', (8, 0, 0))
    M.add(p, 'neck1', (20 + 3 * S(ph), 0, 0))
    M.add(p, 'neck2', (14, 0, 0))
    M.add(p, 'head', (-26 - 3 * S(ph), 0, 0))
    M.add(p, 'jaw', (16 + 5 * S(ph + 0.5), 0, 0))
    M.add(p, 'armL.U', (30, 0, 0))
    M.add(p, 'armR.U', (30, 0, 0))
    M.add(p, 'halo', (0, 720.0 * f / 30, 0))
    _wings(p, up=-6 + 4 * S(ph + 1.0), back=30, tip=10 + 5 * S(ph + 2.0))
    _tail(p, f, 30, 5.0, lift=3.5, phase=0.6)
    return _soft(p, f, 15, 9.0, flare=-0.6)


def _turn(f, sgn):                              # 36 f = 0.6 s: the tail cracks the other way, then a two-footed hop
    crack = EASE(CL(f / 8)) * (1 - EASE(CL((f - 12) / 16)))
    u = EASE(CL((f - 9) / 18))
    hop = S(PI * CL((f - 9) / 18))
    land = M.bump(f / 36.0, 30 / 36.0, 5 / 36.0)
    p = {'root': (0, 0, sgn * 45 * u),
         'hips': (4 * hop - 3 * land, 0, 0),
         'spine': (-4 * crack + 5 * land, 0, sgn * 8 * hop),
         'neck1': (0, 0, sgn * 14 * hop),
         'head': (0, 0, sgn * 16 * hop),
         'jaw': (8 * hop, 0, 0),
         'halo': (0, sgn * 360.0 * f / 36, 0),
         'root_loc': (0, 0, -0.07 - 0.10 * crack + 0.20 * hop - 0.08 * land)}
    M.stance(p, RIG, lift=(0.26 * hop, 0.26 * hop), pitch=(22 * hop, 22 * hop))
    _stand(p)
    _wings(p, up=20 * hop - 6 * land, back=-10 * hop, tip=-8 * hop)
    _tail(p, f, 36, 4.0, side=sgn * (26 * crack - 14 * hop), lift=3 * hop)
    return _soft(p, f, 36, 5.0 + 6 * hop)


def turn_l(f):
    return _turn(f, 1)


def turn_r(f):
    return _turn(f, -1)


def attack(f):                                  # 60 f = 1 s: the neck coils in an S, then strikes like a snake
    w = EASE(CL(f / 20))
    st = EASE(CL((f - 21) / 8))
    r = EASE(CL((f - 36) / 24))
    k, h = w * (1 - st), st * (1 - r)
    gape = w * (1 - EASE(CL((f - 27) / 3)))                # open through the wind-up, shut on the target
    p = {'hips': (-5 * k + 10 * h, 0, 0),
         'spine': (-10 * k + 22 * h, 0, 0),
         'chest': (-6 * k + 12 * h, 0, 0),
         'neck1': (-26 * k + 40 * h, 0, 0),
         'neck2': (-22 * k + 26 * h, 0, 0),
         'head': (36 * k - 84 * h, 0, 3 * S(TAU * f / 5) * k),
         'jaw': (36 * gape + 8 * h * abs(S(TAU * f / 9)), 0, 0),
         'armL.U': (-30 * h, 0, 0), 'armR.U': (-30 * h, 0, 0),
         'halo': (0, 360.0 * EASE(f / 60.0), 0),
         'root_loc': (0, 0.12 * k - 0.42 * h, -0.07 - 0.04 * k - 0.22 * h)}
    M.stance(p, RIG, feet=(0.36 * h, 0.0), lift=(0.10 * S(PI * st) + 0.06 * S(PI * r), 0.0), pitch=(0.0, 16 * h))
    _stand(p)
    _wings(p, up=26 * k - 8 * h, back=-10 * k + 26 * h, tip=-6 * k + 10 * h)
    _tail(p, f, 60, 5.0, lift=-2 * k + 7 * h, phase=0.4)
    return _soft(p, f, 30, 4.0 + 8 * h, flare=k - 0.5 * h)


def attack2(f):                                 # 110 f = 1.83 s: rears up, then a level neck and the rainbow breath
    w = EASE(CL(f / 32))
    th = EASE(CL((f - 34) / 9))
    r = EASE(CL((f - 84) / 24))
    k, hold = w * (1 - th), th * (1 - r)
    sweep = 9 * S(TAU * (f - 44) / 40.0) * hold
    shake = S(TAU * f / 4) * hold
    p = {'hips': (-8 * k + 4 * hold, 0, 0),
         'spine': (-14 * k + 12 * hold + 0.8 * shake, 0, 0.3 * sweep),
         'chest': (-10 * k + 10 * hold, 0, 0),
         'neck1': (-18 * k + 34 * hold, 0, 0.7 * sweep),
         'neck2': (-14 * k + 22 * hold, 0, 0),
         'head': (-34 * k - 80 * hold, 0, 0.5 * sweep),
         'jaw': (4 * k + 46 * hold + 3 * shake, 0, 0),
         'armL.U': (-40 * k, -20 * k, 0), 'armR.U': (-40 * k, 20 * k, 0),
         'halo': (0, 1080.0 * EASE(f / 110.0), 0),
         'root_loc': (0, 0.10 * k + 0.16 * hold, -0.07 + 0.05 * k - 0.14 * hold + 0.006 * shake)}
    M.stance(p, RIG, pitch=(-8 * hold, -8 * hold))
    _stand(p, fold=1 - 1.15 * k - 0.4 * hold)
    _wings(p, up=30 * k + 8 * hold + 2 * shake, back=12 * hold, tip=-10 * k + 3 * shake)
    _tail(p, f, 55, 5.0 + 4 * hold, lift=7 * k - 3 * hold, phase=0.9)
    return _soft(p, f, 22, 4.0 + 9 * hold, flare=0.5 * k + hold)


def special(f):                                 # 150 f = 2.5 s: one wingbeat off the ground, a ball in the air, the dive
    c = EASE(CL(f / 32)) * (1 - EASE(CL((f - 34) / 6)))               # the crouch
    up = 1 - (1 - CL((f - 36) / 30.0)) ** 2                           # thrown up, slowing
    dive = CL((f - 84) / 10.0) ** 2                                   # then down, faster and faster
    H = 1.75 * up * (1 - dive) + 0.05 * S(TAU * f / 18) * up * (1 - dive)
    air = CL(H / 0.5)
    ball = EASE(CL((f - 50) / 16)) * (1 - EASE(CL((f - 82) / 10)))
    sq = EASE(CL((f - 92) / 4)) * (1 - EASE(CL((f - 104) / 40)))      # the landing: in 4 frames, out in 40
    beat = EASE(CL((f - 34) / 8)) * (1 - EASE(CL((f - 46) / 16)))     # the wingbeat that lifts it
    trail = EASE(CL((f - 82) / 6)) * (1 - EASE(CL((f - 91) / 3)))     # wings thrown up by the dive
    roar = EASE(CL((f - 94) / 6)) * (1 - EASE(CL((f - 118) / 26)))
    p = {'hips': (6 * c + 10 * ball + 4 * sq, 0, 0),
         'spine': (10 * c + 20 * ball + 10 * sq, 0, 0),
         'chest': (6 * c + 14 * ball + 4 * sq, 0, 0),
         'neck1': (-10 * c + 30 * ball + 26 * roar, 0, 0),
         'neck2': (-8 * c + 30 * ball + 10 * roar, 0, 0),
         'head': (14 * c + 22 * ball - 62 * roar, 0, 4 * S(TAU * f / 6) * roar),
         'jaw': (30 * roar + 6 * beat, 0, 0),
         'armL.U': (-30 * ball - 40 * sq, 0, 0), 'armR.U': (-30 * ball - 40 * sq, 0, 0),
         'halo': (0, 1440.0 * EASE(f / 150.0), 0),
         'root_loc': (0, -0.10 * sq, -0.07 - 0.42 * c + H - 0.34 * sq)}
    M.stance(p, RIG, lift=(H + 0.34 * air, H + 0.34 * air), pitch=(34 * air, 34 * air))
    _stand(p, fold=1 - c - beat - trail - sq)
    _wings(p, up=38 * c - 46 * beat + 30 * ball + 48 * trail - 30 * sq, back=-8 * c + 30 * ball - 22 * sq,
           tip=-12 * c + 16 * beat + 20 * ball + 8 * sq)
    _tail(p, f, 75, 5.0, lift=5 * c - 12 * ball + 6 * sq, phase=0.3)
    return _soft(p, f, 30, 4.0 + 8 * roar + 6 * air, flare=roar)


def hit(f):                                     # 44 f = 0.73 s: the head knocked aside, wings up like a shield, a snarl back
    a = EASE(CL(f / 6))
    r = EASE(CL((f - 10) / 26))
    k = a * (1 - r)
    snarl = M.bump(f / 44.0, 0.64, 0.17)
    bite = snarl * abs(S(TAU * f / 8))
    p = {'spine': (-8 * k, 0, -8 * k),
         'chest': (-5 * k, 0, 0),
         'neck1': (-16 * k + 8 * snarl, 0, -34 * k + 12 * snarl),
         'neck2': (-10 * k + 6 * snarl, 0, -20 * k),
         'head': (10 * k - 10 * snarl, 14 * k, -16 * k + 12 * snarl),
         'jaw': (10 * k + 30 * bite, 0, 0),
         'armL.U': (-24 * k, -16 * k, 0), 'armR.U': (-24 * k, 16 * k, 0),
         'halo': (0, -360.0 * EASE(f / 44.0), 6 * S(TAU * f / 11) * k),
         'root_loc': (0.05 * k, 0.24 * k, -0.07 - 0.07 * k)}
    M.stance(p, RIG, pitch=(-10 * k, -10 * k))
    _stand(p, fold=1 - 0.7 * k)
    _wings(p, up=36 * k, back=-18 * k, tip=-14 * k)
    _tail(p, f, 44, 5.0 + 8 * k, side=22 * k, lift=4 * k)
    return _soft(p, f, 22, 5.0 + 9 * k, flare=snarl)


PIV = {'hips': (0.0, HIPZ), 'spine': (-0.15, 1.75), 'chest': (-0.60, 2.30)}


def _carried(p, q):
    """where the chest carries a point (y, z) of the rest pose, in the world, and how far it is nodded
    (hips, spine and chest only ever nod here, so two dimensions are enough)"""
    y, z = q
    A = 0.0
    for b in ('chest', 'spine', 'hips'):
        a = math.radians(p.get(b, (0, 0, 0))[0])
        py, pz = PIV[b]
        dy, dz = y - py, z - pz
        y, z = py + dy * C_(a) - dz * S(a), pz + dy * S(a) + dz * C_(a)
        A += a
    r = p.get('root_loc', (0, 0, 0))
    return y + r[1], z + r[2], A


def _halo_at(p, x, wy, wz, tilt):
    """put the ring of crystals at a spot in the WORLD, nodded by `tilt` degrees, whatever the body does"""
    y, z, A = _carried(p, (HALO[1], HALO[2]))
    dy, dz = wy - y, wz - z
    spin = p.get('halo', (0, 0, 0))[1]
    p['halo'] = (tilt - math.degrees(A), spin, 0)
    p['halo_loc'] = (x, C_(A) * dy + S(A) * dz, -S(A) * dy + C_(A) * dz)
    return p


def _death_body(f):
    rr = EASE(CL(f / 28))                                   # rears to its full height
    kn = EASE(CL((f - 98) / 10))                            # the knees give
    dn = CL((f - 100) / 22.0) ** 2                          # and it comes down, faster and faster
    bn = M.bump(f / 230.0, 129 / 230.0, 7 / 230.0)          # one bounce
    up = rr * (1 - kn)
    shake = S(TAU * f / 5) * up
    p = {'hips': (-10 * up + 10 * dn, 0, 0),
         'spine': (-14 * up + 30 * dn - 3 * bn, 0, 0),
         'chest': (-8 * up + 20 * dn, 0, 0),
         'root_loc': (0, 0.06 * up, -0.07 * (1 - dn) + 0.05 * up - 0.94 * dn + 0.07 * bn)}
    return p, up, dn, bn, shake


_P98 = _death_body(98)[0]
HANG = _carried(_P98, (HALO[1], HALO[2]))                   # where the ring is when the body lets go of it
LAND = (1.80, -2.45, 0.10)                                  # where it ends, flat, in front of him on his left


def death(f):                                   # 230 f = 3.83 s
    p, up, dn, bn, shake = _death_body(f)
    nd = CL((f - 110) / 22.0) ** 2                          # the neck comes down after the body, like a whip
    nb = M.bump(f / 230.0, 139 / 230.0, 7 / 230.0)
    wl = EASE(CL((f - 56) / 14))                            # the left wing lets go
    wr = EASE(CL((f - 78) / 14))                            # then the right
    last = M.bump(f / 230.0, 176 / 230.0, 16 / 230.0)       # a last breath lifts the head a little
    still = 1 - EASE(CL((f - 150) / 50))
    roar = up * (1 - 0.6 * wr)
    p.update({
        'neck1': (-14 * up + 40 * nd - 6 * nb - 5 * last, 0, -8 * wl * (1 - dn) + 5 * wr * (1 - dn)),
        'neck2': (-10 * up + 10 * nd - 6 * last, 0, 0),
        'head': (-40 * roar - 112 * nd + 10 * nb + 4 * last, 0, 3 * shake + 9 * nd),
        'jaw': (38 * roar + 3 * shake + 5 * last, 0, 0),
        'armL.U': (-30 * up - 20 * dn, -18 * up - 75 * dn, 0), 'armR.U': (-30 * up - 20 * dn, 18 * up + 75 * dn, 0),
        'armL.F': (90 * dn, 0, 0), 'armR.F': (90 * dn, 0, 0),
        'halo': (0, 360.0 * EASE(CL(f / 140.0)), 0)})
    M.stance(p, RIG, pitch=(-6 * up, -6 * up))
    _stand(p, arms=1 - dn)
    # each wing: wide open and high while it roars, then it hangs, then it is draped on the ground
    for s, sg, wk in (('L', 1, wl), ('R', -1, wr)):
        op = up * (1 - wk)                                  # open
        lp = wk                                             # limp
        M.add(p, 'wing%s.U' % s, (0, sg * (-16 * op + 52 * lp + 2 * shake * (1 - wk)), sg * (-24 * op + 16 * lp)))
        M.add(p, 'wing%s.F' % s, (0, sg * (-14 * op + 26 * lp), sg * (-30 * op + 4 * lp)))
        M.add(p, 'wing%s.T' % s, (0, sg * (-20 * op + 12 * lp), sg * (-20 * op)))
    # the tail: up as a counterweight, then it comes down last and curls to one side
    td = CL((f - 124) / 24.0) ** 2
    for i, b in enumerate(TAIL):
        M.add(p, b, ((4 * up - 4 * dn) * (1 - td) + (-16, 0, 0, 1, 2)[i] * td,
                     70 * td if i == 4 else 0,
                     6 * S(TAU * f / 40 - 0.7 * i) * (0.5 + 0.25 * i) * still * (1 - td) + 9 * td))
    _soft(p, f, 30, 6.0 * still + 4 * up, flare=up - 0.4 * dn, still=1.0 if f < 150 else still)
    M.add(p, 'barbel.L', (70 * nd, -14 * nd, 0))             # the barbels end up laid along the jaw
    M.add(p, 'barbel.R', (70 * nd, 14 * nd, 0))
    # the ring: carried until the knees give, then it hangs where it was, then it falls and lies down
    if f >= 98:
        g = CL((f - 158) / 24.0)
        fall = g * g
        mv = EASE(g)
        hov = 0.04 * S(TAU * (f - 98) / 30.0) * (1 - CL((f - 150) / 8.0))
        clink = 0.05 * M.bump(f / 230.0, 188 / 230.0, 5 / 230.0)
        _halo_at(p, LAND[0] * mv, HANG[0] + (LAND[1] - HANG[0]) * mv,
                 HANG[1] + hov + (LAND[2] - HANG[1]) * fall + clink,
                 math.degrees(HANG[2]) + (90 - math.degrees(HANG[2])) * EASE(CL((f - 160) / 22.0)))
    return p


def spawn(f):                                   # 200 f = 3.33 s: comes down out of the sky in a spiral round its spot
    e = 1 - (1 - CL(f / 104.0)) ** 1.6                      # along the spiral, slowing as it tightens
    fly = 1 - e
    phi = -450.0 * fly                                      # its heading: a turn and a quarter to the left, ending face on
    th = math.radians(phi - 180.0)                          # where it is on the circle
    R = 2.6 * fly ** 0.8
    H = 3.0 * fly ** 1.15
    air = CL(H / 0.4)
    glide = 1 - EASE(CL((f - 74) / 16))
    brake = EASE(CL((f - 78) / 14)) * (1 - EASE(CL((f - 106) / 16)))
    sq = EASE(CL((f - 103) / 5)) * (1 - EASE(CL((f - 110) / 34)))
    roar = EASE(CL((f - 132) / 10)) * (1 - EASE(CL((f - 170) / 26)))
    shake = S(TAU * f / 5) * roar
    beat = S(TAU * f / 36) * glide
    p = {'root': (0, 16 * glide * air, phi),                # banked into the turn
         'hips': (10 * glide - 12 * brake + 6 * sq - 6 * roar, 0, 0),
         'spine': (14 * glide - 12 * brake + 10 * sq - 8 * roar, 0, 0),
         'chest': (8 * glide - 8 * brake - 6 * roar, 0, 0),
         'neck1': (20 * glide - 12 * brake + 24 * roar, 0, 10 * glide),
         'neck2': (12 * glide + 12 * roar, 0, 8 * glide),
         'head': (-58 * glide + 26 * brake - 44 * roar, 0, 8 * glide + 3 * shake),
         'jaw': (8 * glide + 40 * roar + 3 * shake, 0, 0),
         'armL.U': (30 * glide - 40 * brake, 0, 0), 'armR.U': (30 * glide - 40 * brake, 0, 0),
         'halo': (0, 1440.0 * EASE(f / 200.0), 0),
         'root_loc': (0, 0, -0.07 * (1 - air) + H - 0.30 * sq)}
    M.stance(p, RIG, feet=(0.30 * brake * air, 0.30 * brake * air),
             lift=(H + 0.34 * glide * air, H + 0.34 * glide * air),
             pitch=(34 * glide * air - 14 * brake * air, 34 * glide * air - 14 * brake * air))
    z = p['root_loc'][2]
    p['root_loc'] = (R * C_(th), R * S(th), z)              # the legs were solved on the spot; now put it on the spiral
    _stand(p, fold=1 - 1.25 * (1 - EASE(CL((f - 108) / 22))) - 1.1 * roar)
    _wings(p, up=12 * beat + 40 * brake + 24 * roar + 2 * shake, back=-18 * brake, tip=7 * beat - 14 * brake - 8 * roar)
    _tail(p, f, 50, 6.0, lift=3 * glide + 7 * brake + 5 * roar, side=-14 * glide, phase=0.2,
          still=1 - 0.6 * EASE(CL((f - 180) / 20)))
    return _soft(p, f, 25, 5.0 + 8 * roar + 5 * air, flare=roar + brake)


CLIPS = {'Idle': (180, idle), 'Walk': (48, walk), 'Run': (30, run), 'TurnL': (36, turn_l), 'TurnR': (36, turn_r),
         'Attack': (60, attack), 'Attack2': (110, attack2), 'Special': (150, special), 'Hit': (44, hit),
         'Death': (230, death), 'Spawn': (200, spawn)}
MOB['hits'] = {
    'Attack': dict(win=(23, 31), shape='cone', deg=70, note='morsure en frappe de serpent, droit devant'),
    'Attack2': dict(win=(44, 84), shape='line', w=6.0, range=45.0, weapon=['jaw'],
                    note="souffle arc-en-ciel, en ligne, qui balaie un peu"),
    'Special': dict(win=(93, 106), shape='circle', range=26.0, weapon=['wingL.T', 'wingR.T'],
                    note="il retombe du ciel, les ailes plaquées au sol : onde tout autour")}
MOB['shout'] = {'Special': 98, 'Death': 40, 'Spawn': 150}
MOB['speeds'] = {'Walk': M.studs_per_second(RIG, WALK['stride'], WALK['duty'], 48, STUDS),
                 'Run': M.studs_per_second(RIG, RUN['stride'], RUN['duty'], 30, STUDS)}
