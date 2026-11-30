# GATE COLOSSUS: a giant iron sentinel that stands in a doorway and never lets anyone through.
# Units: metres, Z up, front = -Y, the mob's left = +X. STUDS 4 -> 11 studs tall. Clips at 60 fps.
import math
import motion as M

S, TAU, PI = math.sin, math.tau, math.pi
C_ = math.cos
EASE = lambda u: u * u * (3 - 2 * u)
CL = lambda u: max(0.0, min(1.0, u))

NAME = 'GateColossus'
STUDS = 4.0
FPS = 60

# iron in three tones (IRL lit / IRM main / IRD shade), black leather, bronze trim in three tones,
# chain, dark red horsehair and cloth; GE the eyes behind the visor, GC the sigil and the shield's rune
PALETTE = dict(
    IRL='7d838e', IRM='4f545e', IRD='2a2e36', BK='141519',
    BR='d9a441', BRL='f5cf74', BRD='8e6420',
    CH='9aa1ab', RD='5e1717', RDD='3a0c0c', VS='0a090b',
    GE='ff6418', GC='ffb13a')
GLOW = {'GE', 'GC'}
NOSTUD = ('VS', 'CH', 'GE', 'GC')

MOB = dict(
    id='gate_colossus', name='GATE COLOSSUS', kind='mob', accent='#e0a84a',
    tag='gardien de porte colosse · 11 studs',
    weapon=['pole'],
    hits={'Attack': dict(win=(30, 54), shape='line', w=5.0, range=7.0,
                         note='balayage de la hallebarde en travers du passage'),
          'Attack2': dict(win=(40, 54), shape='line', w=4.0, range=9.0,
                          note="onde de choc du bouclier qui file droit devant"),
          'Special': dict(win=(70, 110), shape='circle', range=9.0,
                          note='le heaume s\'ouvre, la visière crache un anneau de feu')},
    moves={'Idle': "jambes écartées, il respire par les épaules ; de temps en temps il lève la hallebarde d'un coup sec et la laisse retomber, comme on frappe à une porte",
           'Walk': "marche lourde, large comme la porte, chaque pas s'enfonce ; le bouclier avance en premier et le plumet tremble",
           'Run': "charge basse, le bouclier pris en bélier, la hallebarde couchée devant lui",
           'TurnL': "il pivote sur place en retenant le bouclier, le corps entier suit la hallebarde",
           'TurnR': "il pivote sur place, la hallebarde tendue en barrière, les épaules en avant",
           'Attack': "la hallebarde monte derrière l'épaule droite, puis il la fauche à hauteur de ventre de droite à gauche",
           'Attack2': "le bras du bouclier se dresse au-dessus de la tête, puis le bouclier s'abat à plat devant lui et la terre répond",
           'Special': "le heaume se fend en deux, la tête tourne lentement de gauche à droite et un anneau de feu sort de la visière",
           'Hit': "le bouclier se lève d'instinct, la tête claque en arrière, le plumet fouette et il recule d'un pas",
           'Death': "il tient son poste une seconde, le heaume tombe et roule sur le sol, puis les genoux cèdent et il se plie en avant sur le bouclier",
           'Spawn': "lâché du haut de la porte : il tombe raide les bras écartés, s'écrase à genoux, puis se relève lourdement en levant le bouclier"})
MOB['voice'] = dict(cry='bellow', matter='metal', step='clank', weapon='smash', element='fire',
                    spawn='drop', death='fall', treat='hollow')   # dropped from the top of the gate; a voice shut inside a helm
MOB['fx'] = dict(style='spark', spawn='drop', death='soul')      # iron on stone; when it falls the fire leaves the armour

RIG = dict(pelvis='hips', spine='spine', head='head',
           thigh='legU.%', shin='legF.%', foot='foot.%',
           armL=('armL.U', 'armL.F'), armR=('armR.U', 'armR.F'),
           L1=0.50, L2=0.42, toe=0.36, heel=0.16, ankle=0.13, hip=0.26)
WALK = dict(stride=18, duty=0.66)
RUN = dict(stride=26, duty=0.42)

BONES = [('root', (0, 0, 0), (0, 0, 0.3), None),
         ('hips', (0, 0, 1.05), (0, 0, 1.16), 'root'),
         ('spine', (0, 0, 1.12), (0, 0, 2.05), 'hips'),
         ('head', (0, 0, 2.10), (0, 0, 2.20), 'spine'),
         ('helm', (0, 0, 2.20), (0, 0, 2.75), 'head'),
         ('plume', (0, 0.10, 2.72), (0, 0.20, 2.95), 'helm'),
         ('cape', (0, 0.20, 2.00), (0, 0.24, 1.30), 'spine'),
         ('cape2', (0, 0.24, 1.30), (0, 0.26, 0.50), 'cape'),
         ('chain.L', (0.40, -0.24, 1.94), (0.40, -0.24, 1.40), 'spine'),
         ('chain.R', (-0.40, -0.24, 1.94), (-0.40, -0.24, 1.40), 'spine'),
         ('armL.U', (0.46, 0, 2.00), (0.60, 0, 1.55), 'spine'),
         ('armL.F', (0.60, 0, 1.55), (0.66, -0.04, 1.00), 'armL.U'),
         ('shield', (0.66, -0.04, 1.00), (0.66, -0.04, 0.60), 'armL.F'),
         ('armR.U', (-0.46, 0, 2.00), (-0.60, 0, 1.55), 'spine'),
         ('armR.F', (-0.60, 0, 1.55), (-0.66, -0.10, 1.00), 'armR.U'),
         ('pole', (-0.66, -0.10, 1.00), (-0.66, -0.10, 2.90), 'armR.F')]
for s, sx in (('L', 1), ('R', -1)):
    BONES += [(f'legU.{s}', (0.26 * sx, 0, 1.05), (0.28 * sx, 0, 0.55), 'hips'),
              (f'legF.{s}', (0.28 * sx, 0, 0.55), (0.28 * sx, 0, 0.13), f'legU.{s}'),
              (f'foot.{s}', (0.28 * sx, 0, 0.13), (0.28 * sx, -0.20, 0.02), f'legF.{s}')]


def build(K):
    span, limb, sides = K.span, K.limb, K.sides

    def bx(y0, y1, xc, xw, z0, z1, k, b):                 # a box by its centre on x
        span(y0, y1, xc - xw, xc + xw, z0, z1, k, b)

    # ---------------- legs: iron greaves over black boots, planted wide ----------------
    for sx, s in sides():
        u, f, ft = f'legU.{s}', f'legF.{s}', f'foot.{s}'
        X = 0.26 * sx
        bx(-0.16, 0.16, X, 0.13, 0.55, 1.05, 'IRM', u)                    # thigh
        bx(-0.20, -0.16, X, 0.10, 0.62, 0.98, 'IRL', u)                   # thigh plate
        bx(-0.17, 0.17, X + 0.02 * sx, 0.12, 0.92, 1.01, 'IRD', u)        # cuisse ridge
        bx(-0.14, 0.14, 0.28 * sx, 0.12, 0.13, 0.55, 'IRD', f)            # shin
        bx(-0.16, -0.12, 0.28 * sx, 0.10, 0.16, 0.46, 'IRM', f)           # greave
        bx(-0.21, -0.14, 0.28 * sx, 0.12, 0.40, 0.60, 'BR', f)            # knee guard
        bx(-0.225, -0.21, 0.28 * sx, 0.07, 0.44, 0.56, 'BRL', f)          # knee boss
        bx(-0.22, 0.12, 0.28 * sx, 0.13, 0.02, 0.13, 'BK', ft)            # boot
        bx(-0.27, -0.20, 0.28 * sx, 0.11, 0.02, 0.10, 'IRM', ft)          # iron toe
        bx(-0.28, 0.14, 0.28 * sx, 0.14, 0.0, 0.02, 'BK', ft)             # sole
        bx(-0.10, -0.02, 0.28 * sx, 0.075, 0.03, 0.11, 'BRD', ft)         # boot buckle
        bx(-0.14, -0.12, 0.28 * sx, 0.10, 0.16, 0.22, 'BK', f)            # strap under the knee

    # ---------------- hips, belt and the hanging faulds ----------------
    span(-0.30, 0.30, -0.36, 0.36, 1.00, 1.16, 'IRM', 'hips')
    span(0.26, 0.30, -0.34, 0.34, 1.02, 1.14, 'IRD', 'hips')
    span(-0.33, -0.30, -0.36, 0.36, 1.02, 1.08, 'BK', 'hips')             # belt
    span(-0.335, -0.30, -0.06, 0.06, 1.03, 1.07, 'BR', 'hips')            # belt buckle
    span(-0.34, -0.32, -0.02, 0.02, 1.04, 1.06, 'GC', 'hips')             # its lit centre
    for i, x in enumerate((-0.28, -0.14, 0.0, 0.14, 0.28)):               # faulds, cloth and iron
        span(-0.33, -0.30, x - 0.05, x + 0.05, 0.78, 1.00, 'RD' if i % 2 == 0 else 'IRD', 'hips')
        span(-0.335, -0.325, x - 0.05, x + 0.05, 0.76, 0.79, 'BR', 'hips')  # hem stud line

    # ---------------- torso: a broad iron cuirass, a sigil on the chest ----------------
    span(-0.22, 0.22, -0.42, 0.42, 1.12, 1.95, 'IRM', 'spine')
    span(0.20, 0.24, -0.40, 0.40, 1.15, 1.92, 'IRD', 'spine')             # back
    span(-0.25, -0.22, -0.30, 0.30, 1.24, 1.86, 'IRL', 'spine')           # chest plate
    span(-0.275, -0.25, -0.16, -0.13, 1.40, 1.66, 'BR', 'spine')          # sigil ring
    span(-0.275, -0.25, 0.13, 0.16, 1.40, 1.66, 'BR', 'spine')
    span(-0.275, -0.25, -0.16, 0.16, 1.63, 1.66, 'BR', 'spine')
    span(-0.275, -0.25, -0.16, 0.16, 1.40, 1.43, 'BR', 'spine')
    span(-0.28, -0.255, -0.05, 0.05, 1.47, 1.59, 'GC', 'spine')           # the lit bar in it
    for z in (1.16, 1.28):                                                # bronze bands
        span(-0.235, -0.215, -0.40, 0.40, z, z + 0.03, 'BR', 'spine')
    for x in (-0.20, -0.10, 0.10, 0.20):                                  # rivets
        for z in (1.30, 1.80):
            span(-0.262, -0.25, x - 0.02, x + 0.02, z - 0.02, z + 0.02, 'BR', 'spine')
    span(-0.20, 0.20, -0.21, 0.21, 1.94, 2.10, 'IRD', 'spine')            # gorget
    span(-0.22, -0.20, -0.20, 0.20, 1.95, 2.08, 'BK', 'spine')            # its leather edge
    span(-0.23, -0.21, -0.37, -0.12, 1.50, 1.56, 'BK', 'spine')           # belt strap, left
    span(-0.23, -0.21, 0.12, 0.37, 1.50, 1.56, 'BK', 'spine')            # belt strap, right
    for sx in (1, -1):                                                     # pauldrons, spiked
        xc = 0.50 * sx
        bx(-0.30, 0.30, xc, 0.14, 1.84, 2.06, 'IRM', 'spine')
        bx(-0.28, 0.28, xc, 0.12, 1.74, 1.84, 'IRD', 'spine')
        span(-0.31, 0.31, xc - 0.14, xc + 0.14, 2.04, 2.07, 'BR', 'spine')
        limb((xc - 0.04 * sx, -0.18, 2.04), (xc + 0.00 * sx, -0.22, 2.36), 0.07, 0.07, 'BRL', 'spine')
        limb((xc, 0.0, 2.04), (xc + 0.04 * sx, 0.0, 2.42), 0.08, 0.08, 'BRL', 'spine')
        limb((xc - 0.04 * sx, 0.18, 2.04), (xc + 0.00 * sx, 0.22, 2.32), 0.07, 0.07, 'BRL', 'spine')

    # ---------------- chains that hang from the shoulders to the belt ----------------
    for sx, s in ((1, 'L'), (-1, 'R')):
        for i in range(7):
            z = 1.92 - 0.09 * i
            limb((0.40 * sx, -0.24, z), (0.40 * sx, -0.24, z - 0.075), 0.035, 0.035, 'CH', f'chain.{s}')

    # ---------------- head: a great horned helm, one visor slot, two eyes of fire ----------------
    span(-0.20, 0.20, -0.20, 0.20, 2.22, 2.62, 'IRM', 'helm')
    span(0.18, 0.21, -0.18, 0.18, 2.25, 2.60, 'IRD', 'helm')              # back of the helm
    span(-0.17, 0.17, -0.17, 0.17, 2.60, 2.70, 'IRL', 'helm')             # crown
    span(-0.23, -0.20, -0.22, 0.22, 2.42, 2.60, 'IRL', 'helm')            # brow
    span(-0.235, -0.20, -0.17, 0.17, 2.34, 2.40, 'VS', 'helm')            # visor slot
    bx(-0.245, -0.235, -0.09, 0.05, 2.355, 2.385, 'GE', 'helm')           # eyes
    bx(-0.245, -0.235, 0.09, 0.05, 2.355, 2.385, 'GE', 'helm')
    span(-0.22, -0.18, -0.19, 0.19, 2.22, 2.30, 'BK', 'helm')             # chin guard
    span(-0.03, 0.03, -0.02, 0.02, 2.70, 2.80, 'BR', 'helm')              # crest ridge
    span(-0.23, -0.20, -0.20, 0.20, 2.30, 2.34, 'BR', 'helm')             # trim under the slot
    for sx in (1, -1):
        limb((0.19 * sx, -0.04, 2.50), (0.36 * sx, -0.02, 2.74), 0.06, 0.06, 'BRL', 'helm')
        limb((0.36 * sx, -0.02, 2.74), (0.42 * sx, 0.0, 2.92), 0.035, 0.035, 'BRL', 'helm')
    span(-0.07, 0.07, -0.07, 0.07, 2.20, 2.24, 'IRD', 'head')             # neck, under the helm
    span(-0.11, 0.11, -0.11, 0.11, 2.07, 2.22, 'BK', 'head')              # neck roll
    limb((0.0, 0.10, 2.72), (0.0, 0.16, 2.92), 0.05, 0.14, 'RD', 'plume')  # horsehair crest
    limb((0.0, 0.16, 2.80), (0.0, 0.22, 2.94), 0.04, 0.10, 'RDD', 'plume')

    # ---------------- cape: a dark red cloth hanging from the shoulders to the knees ----------------
    span(0.20, 0.25, -0.36, 0.36, 1.30, 2.00, 'RD', 'cape')
    span(0.21, 0.24, -0.33, 0.33, 0.50, 1.30, 'RDD', 'cape2')
    span(0.265, 0.29, -0.34, 0.34, 0.50, 0.56, 'BR', 'cape2')             # hem trim
    span(0.255, 0.265, -0.20, -0.06, 0.90, 1.10, 'RDD', 'cape2')          # a torn strip

    # ---------------- left arm: the great shield, its rune lit ----------------
    limb((0.46, 0, 1.97), (0.60, 0, 1.55), 0.20, 0.20, 'IRM', 'armL.U')
    limb((0.46, 0, 1.97), (0.60, 0, 1.55), 0.23, 0.23, 'IRD', 'armL.U')
    limb((0.60, 0, 1.55), (0.66, -0.04, 1.02), 0.17, 0.17, 'IRM', 'armL.F')
    limb((0.60, -0.01, 1.52), (0.60, -0.02, 1.44), 0.22, 0.22, 'IRL', 'armL.F')   # elbow cop
    limb((0.66, -0.04, 1.10), (0.66, -0.04, 1.00), 0.22, 0.22, 'BK', 'armL.F')    # gauntlet
    span(-0.31, -0.22, 0.52, 0.92, 0.10, 1.52, 'IRM', 'shield')          # the shield's face
    span(-0.33, -0.22, 0.52, 0.92, 1.49, 1.52, 'BR', 'shield')           # rim
    span(-0.33, -0.22, 0.52, 0.92, 0.10, 0.13, 'BR', 'shield')
    span(-0.33, -0.22, 0.52, 0.55, 0.10, 1.52, 'BR', 'shield')
    span(-0.33, -0.22, 0.89, 0.92, 0.10, 1.52, 'BR', 'shield')
    span(-0.33, -0.31, 0.54, 0.90, 0.35, 0.38, 'IRL', 'shield')          # ribs
    span(-0.33, -0.31, 0.54, 0.90, 1.30, 1.33, 'IRL', 'shield')
    span(-0.36, -0.31, 0.66, 0.78, 0.75, 0.87, 'BRL', 'shield')          # boss
    span(-0.345, -0.31, 0.70, 0.74, 1.00, 1.40, 'GC', 'shield')          # the rune, a lit bar
    span(-0.345, -0.31, 0.62, 0.82, 1.18, 1.21, 'GC', 'shield')          # and its crossbar
    span(-0.335, -0.31, 0.56, 0.62, 0.16, 0.30, 'BRD', 'shield')         # rivets along the foot
    span(-0.335, -0.31, 0.82, 0.88, 0.16, 0.30, 'BRD', 'shield')

    # ---------------- right arm: the halberd held upright, the ferrule on the floor ----------------
    limb((-0.46, 0, 1.97), (-0.60, 0, 1.55), 0.20, 0.20, 'IRM', 'armR.U')
    limb((-0.46, 0, 1.97), (-0.60, 0, 1.55), 0.23, 0.23, 'IRD', 'armR.U')
    limb((-0.60, 0, 1.55), (-0.66, -0.10, 1.02), 0.17, 0.17, 'IRM', 'armR.F')
    limb((-0.60, -0.01, 1.52), (-0.60, -0.02, 1.44), 0.22, 0.22, 'IRL', 'armR.F')  # elbow cop
    limb((-0.66, -0.10, 1.10), (-0.66, -0.10, 1.00), 0.22, 0.22, 'BK', 'armR.F')   # gauntlet
    limb((-0.66, -0.10, 0.10), (-0.66, -0.10, 2.90), 0.035, 0.035, 'BRD', 'pole')  # shaft
    limb((-0.66, -0.10, 0.10), (-0.66, -0.10, 0.20), 0.05, 0.05, 'BR', 'pole')     # butt cap
    limb((-0.66, -0.10, 0.95), (-0.66, -0.10, 1.06), 0.05, 0.05, 'BK', 'pole')     # grip wraps
    limb((-0.66, -0.10, 2.90), (-0.66, -0.10, 3.10), 0.03, 0.03, 'BRL', 'pole')    # spike
    span(-0.50, -0.12, -0.70, -0.64, 2.45, 2.92, 'IRL', 'pole')                    # axe blade
    span(-0.52, -0.48, -0.70, -0.64, 2.50, 2.88, 'BRL', 'pole')                    # its edge
    span(-0.12, -0.08, -0.70, -0.64, 2.60, 2.80, 'IRL', 'pole')                    # the back hook
    span(-0.13, -0.07, -0.70, -0.62, 2.42, 2.46, 'BR', 'pole')                     # collar

    # ================= detail pass: what has stood at this door for a long time =================
    for sx, s in sides():
        u, f, ft = f'legU.{s}', f'legF.{s}', f'foot.{s}'
        span(-0.08, 0.08, 0.305 * sx, 0.325 * sx, 0.62, 0.80, 'IRD', u)            # cargo pocket
        span(-0.09, 0.09, 0.305 * sx, 0.332 * sx, 0.79, 0.835, 'IRL', u)           # its flap
        span(-0.015, 0.015, 0.332 * sx, 0.34 * sx, 0.795, 0.825, 'BR', u)          # its buckle
        span(-0.14, 0.14, 0.04 * sx, 0.31 * sx, 0.495, 0.525, 'BK', f)             # knee strap
        span(-0.152, -0.14, 0.15 * sx, 0.20 * sx, 0.497, 0.523, 'BRD', f)          # strap buckle
        span(-0.245, 0.135, 0.03 * sx, 0.32 * sx, 0.135, 0.158, 'IRM', ft)         # boot collar
        span(-0.305, -0.27, 0.07 * sx, 0.28 * sx, 0.04, 0.11, 'IRL', ft)           # steel toe
    for i in range(6):                                                              # links at the hem of the faulds
        span(-0.35, -0.335, -0.30 + i * 0.12, -0.25 + i * 0.12, 0.74, 0.77, 'CH', 'hips')
    for i, w in enumerate((0.13, 0.095, 0.06, 0.028)):                              # a sign on the cape: the gate's mark
        span(0.285, 0.29, -w, w, 1.90 + i * 0.045, 1.945 + i * 0.045, 'BR', 'cape')
    for k in range(6):                                                              # studs on the cuirass flank
        for sx in (1, -1):
            span(-0.04, 0.04, (0.39 + 0.0) * sx - 0.02, (0.39 + 0.0) * sx + 0.02, 1.20 + k * 0.10, 1.23 + k * 0.10,
                 'BRL', 'spine')
    for x in (-0.30, -0.18, 0.18, 0.30):                                            # rivets on the chains' clasps
        span(-0.245, -0.235, x - 0.02, x + 0.02, 1.52, 1.55, 'BRL', 'spine')
    span(-0.30, -0.26, -0.035, 0.035, 1.955, 2.07, 'BRL', 'helm')                   # its forehead band
    for i in range(3):                                                              # the spiked fringe at the helm's back
        limb((-0.10 + 0.10 * i, 0.22, 2.56), (-0.10 + 0.10 * i, 0.26, 2.70), 0.025, 0.025, 'BRD', 'helm')
    span(-0.25, -0.236, -0.10, 0.10, 1.13, 1.17, 'GC', 'hips')                      # the glow at the belt's edge


def _planted(p, feet=(0.0, 0.0), lift=(0.0, 0.0), pitch=(0.0, 0.0)):
    """the feet stay where they stand while the body moves over them"""
    M.stance(p, RIG, feet=feet, lift=lift, pitch=pitch)
    return p


def _carry(p, shield=-20.0, pole=6.0, hunch=6.0):
    """what the engine cannot know: the shield arm held out, the halberd arm trailing, the head set low"""
    M.add(p, 'armL.U', (shield, -6, 0))
    M.add(p, 'armL.F', (-10, 0, 0))
    M.add(p, 'armR.U', (pole, 0, 0))
    M.add(p, 'head', (hunch, 0, 0))
    return p


def _loose(f, period, amp, drag=0.0):
    """the cape, the chains and the horsehair lag behind the body and loop with the clip"""
    ph = TAU * f / period
    return {'cape': (amp * S(ph + 1.0) + drag, 0, 0.5 * amp * S(ph + 0.5)),
            'cape2': (1.5 * amp * S(ph + 1.6) + drag * 1.3, 0, 0.8 * amp * S(ph + 1.0)),
            'chain.L': (amp * S(ph + 2.0), 0, 0.6 * amp * S(ph + 1.2)),
            'chain.R': (amp * S(ph + 2.4), 0, -0.6 * amp * S(ph + 1.6)),
            'plume': (1.8 * amp * S(ph + 1.8) + drag, 0, 0.9 * amp * S(ph + 1.1))}


# ------------------------------------------------------------------ clips

def idle(f):                                    # 180 f = 3 s: breathing through the shoulders, one tap of the halberd
    ph = TAU * f / 180
    s = S(ph)
    tap = S(PI * CL((f - 118) / 16)) if 118 <= f <= 134 else 0.0          # the butt lifts, then comes down on the floor
    p = {'hips': (1.0 * s, 0, 1.5 * S(ph + 0.4)),
         'spine': (4 + 2.2 * s, 0, 3 * S(ph + 0.6)),
         'head': (-2 + 1.2 * S(ph + 1.0), 0, 6 * S(TAU * f / 360)),
         'helm': (0, 0, 2 * S(ph + 0.8)),
         'armR.U': (-4 + 2 * S(ph + 0.3), 0, 0),
         'armR.F': (-6, 0, 0),
         'pole': (-10 * tap, 0, 0),
         'armL.U': (-3 + 1.5 * S(ph + 0.9), -8, 0),
         'armL.F': (-10 + 2 * S(ph + 0.2), 0, 0),
         'shield': (2 * S(ph + 1.4), 0, 0),
         'root_loc': (0, 0.008 * s, 0.006 * s)}
    _planted(p)
    p.update(_loose(f, 180, 4.0))
    return p


def walk(f):                                    # 64 f = 1.07 s: a wide, heavy step, every stride set in the stone
    p = M.biped(f / 64, RIG, knee_swing=46, knee_load=12, lean=9, pelvis_lean=3, sway=0.04,
                yaw=8, roll=5, arm=10, elbow=10, arm_scale=(1.0, 0.4), head_bob=2, **WALK)
    _carry(p, pole=0.0)
    p.update(_loose(f, 64, 10.0))
    return p


def run(f):                                     # 40 f = 0.67 s: a charge, the shield taking the lead
    p = M.biped(f / 40, RIG, knee_swing=80, knee_load=18, lean=24, pelvis_lean=6, sway=0.02,
                yaw=8, roll=5, arm=36, elbow=20, arm_scale=(1.2, 0.5), flight=0.05, head_bob=3,
                push=38, **RUN)
    _carry(p, shield=-55.0, pole=-30.0, hunch=3.0)
    M.add(p, 'pole', (62, 0, 0))                # the halberd couched forward, like a ram
    p.update(_loose(f, 40, 22.0, drag=10.0))
    return p


def _turn(f, sgn):                              # 44 f = 0.73 s: short heavy steps, the whole body yawing round
    u = EASE(CL(f / 44))
    p = M.biped(f / 22, RIG, stride=8, knee_swing=40, knee_load=8, duty=0.6, lean=10, pelvis_lean=3,
                sway=0.02, yaw=4, roll=4, arm=6, arm_scale=(1.0, 0.4), head_bob=1)
    _carry(p, pole=0.0)
    lead = S(PI * u)
    p['root'] = (0, 0, sgn * 44 * u)
    M.add(p, 'spine', (0, 0, sgn * 10 * lead))
    M.add(p, 'head', (0, 0, sgn * 16 * lead))
    M.add(p, 'armL.U', (0, 0, -sgn * 8 * lead))
    p.update(_loose(f, 44, 14.0, drag=sgn * 4.0))
    return p


def turn_l(f):
    return _turn(f, 1)


def turn_r(f):
    return _turn(f, -1)


def attack(f):                                  # 76 f = 1.27 s: halberd back over the shoulder, a flat sweep across the gate
    wind = EASE(CL(f / 26))                                              # the blade goes back
    strike = EASE(CL((f - 30) / 14))                                     # across, right to left
    rec = EASE(CL((f - 50) / 22))
    k = wind * (1 - strike)
    sw = strike * (1 - rec)
    live = 1.0 if 30 <= f <= 54 else 0.0
    sh = S(TAU * f / 6) * live
    p = {'hips': (-3 * k, 0, -12 * k + 16 * sw),
         'spine': (6 + 8 * k - 8 * sw, 0, -20 * k + 26 * sw),
         'head': (2 - 4 * k + 2 * sh, 0, -10 * k + 10 * sw),
         'armR.U': (60 * k - 70 * sw, 0, 40 * sw),
         'armR.F': (-6 - 30 * sw, 0, 0),
         'pole': (-14 * k + 10 * sh, 0, 0),
         'armL.U': (-8 * k, -10, 0),
         'armL.F': (-12, 0, 0),
         'root_loc': (0, 0.02 * k, -0.02 - 0.03 * k)}
    _planted(p, feet=(0.06 * k, -0.03 * k))
    p.update(_loose(f, 76, 8.0 + 14 * live, drag=-6 * k))
    return p


def attack2(f):                                 # 64 f = 1.07 s: the shield raised over the head, slammed flat before him
    raise_ = EASE(CL(f / 24))
    slam = EASE(CL((f - 24) / 10))
    rec = EASE(CL((f - 40) / 22))
    up = raise_ * (1 - slam)
    down = slam * (1 - rec)
    shake = S(TAU * f / 6) * (1.0 if 34 <= f <= 50 else 0.0)
    p = {'hips': (4 * up - 6 * down, 0, 0),
         'spine': (8 + 12 * up - 18 * down, 0, 0),
         'head': (-4 * up + 8 * down, 0, 0),
         'armL.U': (-160 * up - 60 * down, -4 * up, 0),
         'armL.F': (-18 * up - 40 * down, 0, 0),
         'shield': (0, 0, 0),
         'armR.U': (6 * up, 0, 0),
         'pole': (-6 * up + 4 * shake, 0, 0),
         'root_loc': (0, -0.05 * down, -0.02 * up - 0.02 * down)}
    _planted(p, feet=(0.0, -0.05 * down), lift=(0.02 * up, 0.0))
    p.update(_loose(f, 64, 6.0 + 16 * down))
    return p


def special(f):                                 # 150 f = 2.5 s: the helm splits, the head turns and a ring of fire comes out
    open_ = EASE(CL(f / 24)) * (1 - EASE(CL((f - 130) / 16)))                    # the visor opens and closes
    turn = (f - 40) / 80.0 if 40 <= f <= 120 else (1.0 if f > 120 else 0.0)
    scan = S(PI * CL(turn)) * 0.0 + 1.0 * EASE(CL(turn)) * (1 - EASE(CL((f - 122) / 22)))
    head_yaw = 80 * scan * S(TAU * f / 150) * 0.0 + 80 * (EASE(CL((f - 40) / 40)) - EASE(CL((f - 110) / 30)))
    fire = 1.0 if 70 <= f <= 110 else 0.0
    p = {'hips': (-6 * open_, 0, 0),
         'spine': (10 + 6 * open_, 0, 0),
         'head': (-10 * open_ + 2 * S(TAU * f / 150), 0, head_yaw),
         'helm': (-8 * open_, 0, 0),
         'armL.U': (-70 * open_, -20 * open_, 0), 'armL.F': (-12, 0, 0),
         'armR.U': (-50 * open_, 20 * open_, 0), 'armR.F': (-6, 0, 0),
         'pole': (-8 * open_ + 4 * S(TAU * f / 20) * fire, 0, 0),
         'root_loc': (0, 0.02 * open_, -0.03 * open_)}
    _planted(p, feet=(0.0, 0.0), pitch=(0.0, 4 * open_))
    p.update(_loose(f, 150, 6.0 + 12 * fire, drag=4 * open_))
    return p


def hit(f):                                     # 44 f = 0.73 s: the shield comes up, the head snaps back, one step back
    u = EASE(CL(f / 10))
    r = EASE(CL((f - 10) / 30))
    h = u * (1 - r)
    p = {'hips': (-3 * h, 0, 4 * h),
         'spine': (-12 * h, 0, 6 * h),
         'head': (-22 * h, 0, 6 * h),
         'helm': (-6 * h, 0, 0),
         'armL.U': (-42 * h, -6 * h, 0), 'armL.F': (-30 * h, 0, 0),
         'armR.U': (8 * h, 0, 0),
         'pole': (-12 * h, 0, 0),
         'root_loc': (0, 0.05 * h, 0)}
    _planted(p)
    p.update(_loose(f, 44, 12.0 + 20 * h, drag=-10 * h))
    return p


def death(f):                                   # 130 f = 2.17 s: it holds its post, the helm rolls off, then it kneels, leaning on the halberd
    jolt = S(TAU * f / 5) * (1.0 if f < 24 else 0.0)                     # a shudder, then it holds
    fall = EASE(CL((f - 56) / 24))                                       # the knees give
    fold = EASE(CL((f - 74) / 30))                                       # the upper body leans onto the halberd
    rest = EASE(CL((f - 104) / 16))
    helm_u = CL((f - 30) / 46.0)                                         # 0 at the moment it leaves the head
    helm_t = helm_u * 0.773                                              # seconds in the air: it lands at 0.2 m
    helm_z = 1.2 * helm_t - 4.9 * helm_t * helm_t                        # metres above the head's rest height
    root_z = -0.25 * fall
    root_y = -0.05 * fold
    p = {'hips': (2 * jolt, 0, 0),
         'spine': (-4 * jolt + 10 * fold, 0, 0),
         'head': (-6 * CL(f / 30) * (1 - fold) + 6 * fold, 0, 0),
         'armL.U': (-10 - 30 * fold, -4, 0), 'armL.F': (-18 - 20 * fold, 0, 0),
         'armR.U': (-14 - 24 * fold, 0, 0), 'armR.F': (-6 - 12 * fold, 0, 0),
         'pole': (-40 * fold + 3 * jolt, 0, 0),
         # the helm is a child of the head: it is placed so that its WORLD spot stays where it landed
         'helm_loc': (0.6 * helm_u, -0.6 * helm_u - root_y, helm_z - root_z + 0.4 * fold),
         'root_loc': (0, root_y, root_z)}
    _planted(p, feet=(0.0, 0.0), pitch=(0.0, 40 * fall))
    p.update(_loose(f, 130, 2.0 * (1 - rest) + 2.0 * fold))
    return p


def spawn(f):                                   # 110 f = 1.83 s: dropped from the top of the gate, lands on its knees, stands
    t_land = 38
    if f < t_land:                              # a free fall from 2 m, limbs loose and flung
        z = 2.0 * (1 - (f / t_land) ** 2)
        p = {'hips': (-6, 0, 0), 'spine': (-8, 0, 0), 'head': (10, 0, 0),
             'armL.U': (-70, -20, 0), 'armR.U': (-60, 20, 0), 'armL.F': (-20, 0, 0),
             'armR.F': (-20, 0, 0), 'pole': (30, 0, 0), 'shield': (10, 0, 0),
             'root_loc': (0, 0, z)}
        p.update(_loose(f, 110, 16.0))
        return p
    land = (f - t_land) / 14.0
    comp = S(PI * CL(land)) if land < 1 else 0.0                         # the landing folds the knees a little
    stand = EASE(CL((f - 60) / 36))                                       # then it rises
    p = {'hips': (8 * comp, 0, 0),
         'spine': (16 * comp - 10 * stand + 4 * (1 - stand), 0, 0),
         'head': (-10 * comp, 0, 0),
         'armL.U': (-70 * (1 - stand) - 50 * stand * (1 - EASE(CL((f - 90) / 16))), 0, 0),
         'armL.F': (-20 + 10 * stand, 0, 0),
         'armR.U': (-12 * (1 - stand), 0, 0),
         'pole': (8 * comp, 0, 0),
         'root_loc': (0, 0, -0.07 * comp)}
    _planted(p, feet=(0.0, 0.0))
    p.update(_loose(f, 110, 6.0 * (1 - stand) + 4.0))
    return p


MOB['speeds'] = {'Walk': M.studs_per_second(RIG, WALK['stride'], WALK['duty'], 64, STUDS),
                 'Run': M.studs_per_second(RIG, RUN['stride'], RUN['duty'], 40, STUDS)}
CLIPS = {'Idle': (180, idle), 'Walk': (64, walk), 'Run': (40, run),
         'TurnL': (44, turn_l), 'TurnR': (44, turn_r),
         'Attack': (76, attack), 'Attack2': (64, attack2), 'Special': (150, special),
         'Hit': (44, hit), 'Death': (130, death), 'Spawn': (110, spawn)}
