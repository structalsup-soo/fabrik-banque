# HUSK-04: an empty hazmat suit worn by the slime that ate its owner. Fast, ranged, lab-slime universe.
# Units: metres, Z up, front = -Y, the mob's left = +X. STUDS 4 -> 9.7 studs tall. Clips at 60 fps.
import math
import motion as M                          # the skill's gait engine: real steps, feet locked to the floor
S, TAU = math.sin, math.tau
C_ = math.cos
EASE = lambda u: u * u * (3 - 2 * u)
CL = lambda u: max(0.0, min(1.0, u))

NAME = 'Husk04'
STUDS = 4.0
FPS = 60

# Hazard yellow in 3 tones (YL tops / YE main / YD shade), black rubber, lab steel,
# and the slime that fills it: SL/SM solid, GL the lit slime (visor, tank core, lance mouth), GR the beacon.
PALETTE = dict(
    YE='e8c020', YL='f6dc58', YD='b8960f',
    HB='1c1c18', RL='3a3b40', TE='2a3b3f', TL='5a727a', CE='cfd6cf',
    VS='0d1816', SL='6fd43a', SM='4fae28', SD='357a1c',
    GL='9cff3a', GR='ff3a2e')
GLOW = {'GL', 'GR'}
NOSTUD = ('VS', 'TE', 'TL', 'CE', 'RL')     # visor glass, steel, reflective tape stay smooth

MOB = dict(
    id='husk', name='HUSK-04', accent='#f6dc58', tag='lab slime · 9,7 studs',
    weapon=['nozzle'],
    hits={'Attack': dict(win=(26, 58), shape='line', w=3.5, range=15, note="jet d'acide en ligne"),
          'Attack2': dict(win=(24, 36), shape='cone', deg=130, note='revers de lance'),
          'Special': dict(win=(84, 98), shape='circle', range=8.5, note='éruption par la visière')},
    # what each clip shows, in a few words: the Bestiaire prints it, and it is how a move is told
    # apart from another mob's
    moves={'Attack': 'lève la lance et crache un long jet qui tremble',
           'Attack2': 'revers de lance, de droite à gauche',
           'Hit': 'repoussé, la combinaison claque, il titube',
           'Death': 'un sursaut, un pas de travers, puis la combinaison se vide et tombe à genoux',
           'Special': 'se plie en deux, se cambre et éclate par la visière',
           'Spawn': "lâché d'en haut : chute molle, atterrissage lourd, puis il se déplie"})
MOB['voice'] = dict(cry='hiss', matter='slime', step='boot', weapon='spray', element='poison',
                    attacks={'Attack2': 'smash', 'Special': 'blast'}, pitch=0.9,
                    spawn='drop', death='gasp', treat='hollow')   # a respirator inside a suit; it is dropped in, and deflates
MOB['fx'] = dict(style='shade', spawn='drop', death='dissolve')   # gas, not sparks: slow clouds that climb

WRIST = (-0.50, -0.24, 1.02)
LANCE = (-0.535, -0.61, 0.575)              # the lance runs on in line with the forearm

BONES = [('root', (0, 0, 0), (0, 0, 0.3), None),
         ('hips', (0, 0, 0.96), (0, 0, 1.08), 'root'),
         ('spine', (0, 0, 1.06), (0, 0, 1.66), 'hips'),
         ('head', (0, -0.02, 1.72), (0, -0.02, 2.26), 'spine'),
         ('tank', (0, 0.24, 1.10), (0, 0.24, 1.62), 'spine'),
         ('armR.U', (-0.39, 0, 1.58), (-0.48, -0.04, 1.26), 'spine'),
         ('armR.F', (-0.48, -0.04, 1.26), WRIST, 'armR.U'),
         ('nozzle', WRIST, LANCE, 'armR.F'),
         ('armL.U', (0.39, 0, 1.58), (0.46, 0, 1.24), 'spine'),
         ('armL.F', (0.46, 0, 1.24), (0.48, -0.02, 0.94), 'armL.U'),
         ('gloveL', (0.48, -0.02, 0.94), (0.48, -0.02, 0.74), 'armL.F'),
         ('drip.B', (0.48, -0.02, 0.74), (0.48, -0.02, 0.56), 'gloveL'),
         ('hose.1', (0.18, 0.46, 1.56), (0.34, 0.54, 1.30), 'tank'),
         ('hose.2', (0.34, 0.54, 1.30), (0.38, 0.52, 1.02), 'hose.1'),
         ('drip.A', (0, -0.385, 1.86), (0, -0.385, 1.62), 'head')]
for s, sx in (('L', 1), ('R', -1)):
    BONES += [(f'legU.{s}', (0.175 * sx, 0, 0.94), (0.175 * sx, 0, 0.52), 'hips'),
              (f'legF.{s}', (0.175 * sx, 0, 0.52), (0.175 * sx, 0, 0.14), f'legU.{s}'),
              (f'foot.{s}', (0.175 * sx, 0, 0.14), (0.175 * sx, -0.14, 0.04), f'legF.{s}')]


def build(K):
    span, sym, sides, limb = K.span, K.sym, K.sides, K.limb

    # ---------------- legs: baggy suit over heavy rubber boots ----------------
    for sx, s in sides():
        u, f, ft = f'legU.{s}', f'legF.{s}', f'foot.{s}'
        span(-0.135, 0.135, 0.045 * sx, 0.305 * sx, 0.50, 0.96, 'YE', u)        # thigh
        span(-0.15, -0.135, 0.08 * sx, 0.27 * sx, 0.60, 0.74, 'YL', u)          # a fold catching the light
        span(0.12, 0.145, 0.065 * sx, 0.285 * sx, 0.54, 0.92, 'YD', u)          # back shade
        span(-0.125, 0.125, 0.055 * sx, 0.295 * sx, 0.14, 0.54, 'YE', f)        # shin
        span(-0.15, -0.125, 0.085 * sx, 0.265 * sx, 0.38, 0.54, 'YL', f)        # knee pad
        span(0.11, 0.135, 0.075 * sx, 0.275 * sx, 0.18, 0.50, 'YD', f)
        span(-0.135, 0.135, 0.045 * sx, 0.305 * sx, 0.12, 0.20, 'YD', f)        # cuff over the boot
        span(-0.24, 0.13, 0.035 * sx, 0.315 * sx, 0.035, 0.15, 'HB', ft)        # boot
        span(-0.30, -0.24, 0.06 * sx, 0.29 * sx, 0.035, 0.125, 'HB', ft)        # toe
        span(-0.31, 0.14, 0.03 * sx, 0.32 * sx, 0.0, 0.04, 'RL', ft)            # sole
        span(-0.15, -0.02, 0.10 * sx, 0.25 * sx, 0.15, 0.18, 'SM', ft)          # slime welling out of the boot

    # ---------------- hips and belt ----------------
    span(-0.17, 0.17, -0.33, 0.33, 0.90, 1.08, 'YE', 'hips')
    span(0.145, 0.18, -0.30, 0.30, 0.92, 1.06, 'YD', 'hips')
    span(-0.185, 0.185, -0.345, 0.345, 1.02, 1.11, 'HB', 'hips')                # belt
    span(-0.20, -0.185, -0.08, 0.08, 1.025, 1.105, 'TL', 'hips')                # buckle
    sym(-0.195, -0.185, 0.14, 0.28, 1.045, 1.085, 'CE', 'hips')                 # reflective tabs

    # ---------------- torso: broad and thick ----------------
    span(-0.20, 0.20, -0.36, 0.36, 1.08, 1.66, 'YE', 'spine')
    span(0.175, 0.215, -0.33, 0.33, 1.12, 1.62, 'YD', 'spine')                  # back
    sym(-0.17, 0.17, 0.36, 0.395, 1.14, 1.60, 'YD', 'spine')                    # flanks
    span(-0.22, -0.20, -0.28, 0.28, 1.34, 1.61, 'YL', 'spine')                  # chest plate
    span(-0.225, -0.20, -0.32, 0.32, 1.23, 1.30, 'CE', 'spine')                 # reflective band
    span(-0.23, -0.22, -0.024, 0.024, 1.12, 1.60, 'YD', 'spine')                # zipper
    span(-0.245, -0.225, -0.06, 0.06, 1.38, 1.52, 'SL', 'spine')                # ... and what forces it open
    span(-0.25, -0.23, -0.035, 0.045, 1.28, 1.40, 'SM', 'spine')
    span(-0.255, -0.22, 0.12, 0.28, 1.42, 1.57, 'TE', 'spine')                  # chest unit
    span(-0.265, -0.255, 0.16, 0.24, 1.465, 1.525, 'GR', 'spine')               # its warning lamp
    sym(-0.185, 0.185, 0.29, 0.43, 1.60, 1.725, 'YL', 'spine')                  # shoulders
    sym(-0.225, -0.20, 0.15, 0.22, 1.30, 1.66, 'HB', 'spine')                   # tank straps
    span(-0.17, 0.17, -0.20, 0.20, 1.64, 1.745, 'HB', 'spine')                  # neck seal
    span(-0.195, -0.17, -0.12, 0.09, 1.64, 1.71, 'SL', 'spine')                 # slime at the seal

    # ---------------- hood: big, one wide visor, two slanted slits of lit slime ----------------
    span(-0.33, 0.31, -0.34, 0.34, 1.745, 2.24, 'YE', 'head')
    span(-0.26, 0.24, -0.27, 0.27, 2.24, 2.33, 'YL', 'head')                    # crown
    sym(-0.27, 0.25, 0.34, 0.375, 1.82, 2.17, 'YD', 'head')                     # sides
    span(0.31, 0.345, -0.28, 0.28, 1.80, 2.19, 'YD', 'head')                    # back
    span(-0.355, -0.33, -0.295, 0.295, 1.82, 2.18, 'HB', 'head')                # visor frame
    span(-0.37, -0.355, -0.255, 0.255, 1.855, 2.145, 'VS', 'head')              # dark glass
    span(-0.382, -0.37, -0.255, 0.255, 1.855, 1.925, 'GL', 'head')              # the slime level, low
    sym(-0.382, -0.37, 0.175, 0.245, 2.035, 2.10, 'GL', 'head')                 # eyes: slits stepping down
    sym(-0.382, -0.37, 0.105, 0.175, 2.005, 2.07, 'GL', 'head')                 # towards the middle = a glare
    sym(-0.382, -0.37, 0.05, 0.105, 1.975, 2.04, 'GL', 'head')
    span(-0.34, -0.16, 0.375, 0.445, 1.80, 1.95, 'TE', 'head')                  # respirator can
    span(-0.365, -0.34, 0.385, 0.435, 1.82, 1.93, 'TL', 'head')
    span(-0.07, 0.05, -0.06, 0.06, 2.33, 2.375, 'TL', 'head')                   # beacon base
    span(-0.05, 0.03, -0.04, 0.04, 2.375, 2.44, 'GR', 'head')                   # beacon
    for dz, w, k in ((0.00, 0.055, 'SL'), (0.09, 0.04, 'SM'), (0.17, 0.055, 'SL')):   # leak under the visor
        span(-0.40, -0.365, -w, w, 1.77 - dz, 1.86 - dz, k, 'drip.A')

    # ---------------- tank: a caged core on its back ----------------
    span(0.215, 0.56, -0.265, 0.265, 1.10, 1.18, 'TE', 'tank')                  # base plate
    span(0.215, 0.56, -0.265, 0.265, 1.56, 1.64, 'TE', 'tank')                  # top plate
    for x0 in (-0.265, 0.215):
        for y0 in (0.215, 0.51):
            span(y0, y0 + 0.05, x0, x0 + 0.05, 1.18, 1.56, 'TL', 'tank')        # corner posts
    span(0.255, 0.52, -0.225, 0.225, 1.19, 1.55, 'GL', 'tank')                  # the core
    span(0.215, 0.56, -0.265, 0.265, 1.345, 1.395, 'TE', 'tank')                # mid band
    span(0.31, 0.46, -0.08, 0.08, 1.64, 1.705, 'TL', 'tank')                    # valve
    span(0.36, 0.41, -0.15, 0.15, 1.695, 1.735, 'TE', 'tank')
    limb((0.18, 0.46, 1.56), (0.34, 0.54, 1.30), 0.10, 0.10, 'RL', 'hose.1')    # torn hose
    limb((0.34, 0.54, 1.30), (0.38, 0.52, 1.02), 0.09, 0.09, 'RL', 'hose.2')
    limb((0.37, 0.525, 1.09), (0.38, 0.52, 1.00), 0.12, 0.12, 'TL', 'hose.2')
    limb((0.38, 0.52, 1.00), (0.384, 0.518, 0.92), 0.065, 0.065, 'SL', 'hose.2')

    # ---------------- right arm: holds the spray lance, in line with the forearm ----------------
    limb((-0.39, 0, 1.62), (-0.48, -0.04, 1.26), 0.215, 0.215, 'YE', 'armR.U')
    limb((-0.39, 0, 1.64), (-0.42, -0.01, 1.52), 0.245, 0.245, 'YL', 'armR.U')
    limb((-0.48, -0.04, 1.27), WRIST, 0.19, 0.19, 'YE', 'armR.F')
    limb((-0.493, -0.185, 1.085), (-0.505, -0.275, 0.98), 0.225, 0.225, 'HB', 'armR.F')   # glove gripping
    limb(WRIST, LANCE, 0.10, 0.10, 'TE', 'nozzle')                                        # the lance
    limb(WRIST, (-0.512, -0.36, 0.88), 0.16, 0.16, 'TL', 'nozzle')                        # valve block
    limb((-0.515, -0.39, 0.85), (-0.524, -0.49, 0.725), 0.135, 0.135, 'SM', 'nozzle')     # slime bottle on it
    limb((-0.527, -0.53, 0.675), LANCE, 0.15, 0.15, 'TL', 'nozzle')                       # flared mouth
    limb(LANCE, (-0.539, -0.645, 0.535), 0.10, 0.10, 'GL', 'nozzle')                      # what is coming out
    limb((-0.50, -0.20, 1.075), (-0.46, -0.02, 1.31), 0.06, 0.06, 'RL', 'nozzle')         # feed line up the arm

    # ---------------- left arm: nobody in it. The glove dangles ----------------
    limb((0.39, 0, 1.62), (0.46, 0, 1.24), 0.215, 0.215, 'YE', 'armL.U')
    limb((0.39, 0, 1.64), (0.42, 0, 1.52), 0.245, 0.245, 'YL', 'armL.U')
    limb((0.46, 0, 1.25), (0.48, -0.02, 0.94), 0.18, 0.18, 'YE', 'armL.F')
    limb((0.475, -0.015, 1.01), (0.48, -0.02, 0.93), 0.20, 0.20, 'YD', 'armL.F')
    span(-0.10, 0.06, 0.395, 0.565, 0.77, 0.94, 'HB', 'gloveL')
    for dy in (-0.07, -0.02, 0.03):
        span(dy - 0.02, dy + 0.02, 0.41, 0.55, 0.68, 0.77, 'HB', 'gloveL')                # fingers
    for dz, w, k in ((0.00, 0.05, 'SM'), (0.08, 0.036, 'SL'), (0.15, 0.05, 'SL')):        # slime from the cuff
        span(-0.075, 0.035, 0.48 - w, 0.48 + w, 0.61 - dz, 0.69 - dz, k, 'drip.B')

    # ================= detail pass: what a used suit carries =================
    for sx, s in sides():
        u, f, ft = f'legU.{s}', f'legF.{s}', f'foot.{s}'
        span(-0.08, 0.08, 0.305 * sx, 0.325 * sx, 0.62, 0.80, 'YD', u)          # cargo pocket
        span(-0.09, 0.09, 0.305 * sx, 0.332 * sx, 0.79, 0.835, 'YL', u)         # its flap
        span(-0.015, 0.015, 0.332 * sx, 0.34 * sx, 0.795, 0.825, 'TL', u)       # snap
        span(-0.14, 0.14, 0.04 * sx, 0.31 * sx, 0.495, 0.525, 'HB', f)          # knee strap
        span(-0.152, -0.14, 0.15 * sx, 0.20 * sx, 0.497, 0.523, 'TL', f)        # its buckle
        span(-0.128, -0.124, 0.168 * sx, 0.182 * sx, 0.20, 0.37, 'YD', f)       # shin seam
        span(-0.245, 0.135, 0.03 * sx, 0.32 * sx, 0.135, 0.158, 'RL', ft)       # boot collar
        span(-0.305, -0.27, 0.07 * sx, 0.28 * sx, 0.04, 0.11, 'RL', ft)         # steel toe
        span(-0.12, -0.05, 0.315 * sx, 0.33 * sx, 0.07, 0.12, 'TL', ft)         # boot buckle
        span(-0.20, -0.14, 0.315 * sx, 0.325 * sx, 0.05, 0.13, 'HB', ft)        # strap to it
    span(-0.12, 0.03, 0.345, 0.405, 0.93, 1.07, 'TE', 'hips')                   # belt pouch, left
    span(-0.125, 0.035, 0.345, 0.41, 1.045, 1.075, 'RL', 'hips')
    span(-0.07, 0.05, -0.405, -0.345, 0.95, 1.06, 'HB', 'hips')                 # sample canister, right
    span(-0.05, 0.03, -0.415, -0.405, 0.97, 1.04, 'SL', 'hips')                 # ... and what is in it
    span(0.185, 0.245, -0.13, 0.13, 0.93, 1.05, 'TE', 'hips')                   # back pouch
    span(-0.225, -0.22, -0.27, -0.11, 1.52, 1.575, 'CE', 'spine')               # name tape
    span(-0.228, -0.225, -0.25, -0.215, 1.53, 1.565, 'HB', 'spine')             # "0"
    span(-0.228, -0.225, -0.19, -0.14, 1.54, 1.555, 'HB', 'spine')              # "4"
    span(-0.228, -0.20, -0.31, -0.13, 1.115, 1.21, 'TL', 'spine')               # duct tape over a tear
    span(-0.242, -0.228, -0.27, -0.19, 1.135, 1.19, 'SL', 'spine')              # ... not holding
    span(-0.245, -0.235, 0.252, 0.268, 1.57, 1.76, 'TE', 'spine')               # radio aerial
    span(-0.205, -0.20, -0.36, 0.36, 1.155, 1.17, 'YD', 'spine')                # belly crease
    sym(-0.232, -0.225, 0.143, 0.227, 1.44, 1.49, 'TL', 'spine')                # strap buckles
    limb((-0.48, -0.04, 1.31), (-0.486, -0.075, 1.20), 0.215, 0.215, 'YL', 'armR.F')   # elbow pads
    limb((0.46, 0.0, 1.29), (0.466, -0.005, 1.18), 0.205, 0.205, 'YL', 'armL.F')
    limb((0.476, -0.016, 0.99), (0.479, -0.019, 0.955), 0.21, 0.21, 'CE', 'armL.F')    # taped empty cuff
    for bx, bz in ((0.27, 1.845), (0.27, 2.155), (-0.27, 1.845), (-0.27, 2.155)):      # visor bolts
        span(-0.366, -0.355, bx - 0.018, bx + 0.018, bz - 0.018, bz + 0.018, 'TL', 'head')
    limb((0.41, -0.24, 1.80), (0.30, -0.25, 1.67), 0.05, 0.05, 'RL', 'head')    # respirator hose
    for i, w in enumerate((0.13, 0.095, 0.06, 0.028)):                          # hazard triangle on the back of the hood
        span(0.345, 0.356, -w, w, 1.90 + i * 0.045, 1.945 + i * 0.045, 'HB', 'head')
    span(0.356, 0.362, -0.012, 0.012, 1.955, 2.03, 'YL', 'head')                # its exclamation mark
    span(0.356, 0.362, -0.012, 0.012, 1.915, 1.94, 'YL', 'head')
    span(-0.19, -0.10, -0.39, -0.375, 1.84, 2.00, 'SM', 'head')                 # slime run down the hood
    span(-0.165, -0.12, -0.39, -0.375, 1.765, 1.84, 'SL', 'head')
    span(0.30, 0.41, 0.265, 0.282, 1.42, 1.53, 'CE', 'tank')                    # pressure gauge
    span(0.345, 0.365, 0.282, 0.288, 1.445, 1.51, 'HB', 'tank')                 # its needle
    for i in range(5):                                                          # hazard stripes on the base plate
        span(0.56, 0.566, -0.215 + i * 0.094, -0.168 + i * 0.094, 1.108, 1.172, 'YE', 'tank')
    span(0.31, 0.46, -0.022, 0.022, 1.695, 1.735, 'TE', 'tank')                 # second spoke of the valve wheel
    span(0.30, 0.355, -0.30, -0.265, 1.14, 1.60, 'TL', 'tank')                  # feed pipe
    span(0.29, 0.365, -0.31, -0.255, 1.36, 1.41, 'TE', 'tank')                  # its bracket
    limb((-0.5193, -0.4435, 0.7753), (-0.521, -0.462, 0.753), 0.128, 0.128, 'TL', 'nozzle')   # hose clamp
    limb((-0.506, -0.30, 0.948), (-0.508, -0.325, 0.918), 0.185, 0.185, 'TE', 'nozzle')       # trigger housing


# ---- clips at 60 fps. rx+ nods an upright bone forward; on a hanging limb it swings the tip BACK ----
LEGS = (('L', 0.0), ('R', math.pi))


def _trail(f, period, amp, drag=0.0):
    """hose, drips, glove and tank: everything loose lags behind the body"""
    ph = TAU * f / period
    return {'tank': (-0.35 * amp * S(ph + 0.9) - drag * 0.3, 0, 0.3 * amp * S(ph + 0.4)),
            'hose.1': (amp * S(ph + 1.3) + drag, 0, 0.8 * amp * S(ph + 0.6)),
            'hose.2': (1.6 * amp * S(ph + 2.0) + drag * 1.4, 0, 1.2 * amp * S(ph + 1.4)),
            'drip.A': (1.3 * amp * S(ph + 1.7), 0, 0.9 * amp * S(ph + 0.8)),
            'drip.B': (1.5 * amp * S(ph + 2.4), 0, 1.1 * amp * S(ph + 1.1)),
            'gloveL': (1.1 * amp * S(ph + 1.9) + drag, 0, 0.8 * amp * S(ph + 0.7))}


# what the gait engine needs to know about this body
RIG = dict(pelvis='hips', spine='spine', head='head',
           thigh='legU.%', shin='legF.%', foot='foot.%',
           armL=('armL.U', 'armL.F'), armR=('armR.U', 'armR.F'),
           L1=0.42, L2=0.38, toe=0.31, heel=0.14, ankle=0.14, hip=0.175)
WALK = dict(stride=22, duty=0.64)               # what sets the pace: shared by the clip and its speed
RUN = dict(stride=30, duty=0.40)


def _planted(p, feet=(0.0, 0.0), lift=(0.0, 0.0), pitch=(0.0, 0.0)):
    """feet stay where they stand while the body moves over them; toes turned a little out"""
    M.stance(p, RIG, feet=feet, lift=lift, pitch=pitch)
    M.add(p, 'legU.L', (0, 0, 4))
    M.add(p, 'legU.R', (0, 0, -4))
    return p


def _carry(p, lance=-16.0, hunch=7.0):
    """what the engine cannot know: the lance arm stays up, the empty sleeve hangs out, it stoops"""
    M.add(p, 'armR.U', (lance, 8, 0))
    M.add(p, 'armR.F', (-6, 0, 0))
    M.add(p, 'armL.U', (0, -12, 0))
    M.add(p, 'head', (hunch, 0, 0))
    return p


def idle(f):                                    # 180 f = 3 s: slumped, swaying, a head twitch once a loop
    ph = TAU * f / 180
    s = S(ph)
    tw = S(TAU * f / 9) * EASE(CL(1 - abs(f - 120) / 14))
    p = {'hips': (2, 0, 2.5 * S(ph + 0.4)),
         'spine': (15 + 3 * s, 0, 4 * S(ph + 0.6)),
         'head': (10 - 4 * S(ph + 0.9), 0, 10 * S(TAU * f / 360) + 8 * tw),
         'armR.U': (-6 + 3 * s, 6, 0), 'armR.F': (-8 - 4 * S(ph + 0.5), 0, 0),
         'nozzle': (4 * S(ph + 1.1), 0, 0),
         'armL.U': (6 * S(ph + 0.3), -9 - 3 * s, 0), 'armL.F': (-8 + 5 * S(ph + 0.9), 0, 0),
         'root_loc': (0.02 * S(ph + 0.4), 0.008 * s, -0.022 - 0.008 * s)}
    _planted(p)
    p.update(_trail(f, 180, 8.0, drag=5.0))        # a period that divides the clip: the loop closes
    return p


def walk(f):                                    # 64 f = 1.07 s: a shamble, the right leg dragging
    p = M.biped(f / 64, RIG, knee_swing=50, knee_load=14, lean=17, pelvis_lean=4,
                sway=0.03, yaw=9, roll=6, arm=20, arm_scale=(1.4, 0.3), limp=0.35, head_bob=3, **WALK)
    _carry(p)
    p.update(_trail(f, 64, 14.0, drag=8.0))
    return p


def run(f):                                     # 40 f = 0.67 s: thrown forward, both feet leave the ground
    p = M.biped(f / 40, RIG, knee_swing=96, knee_load=20, lean=27, pelvis_lean=8, sway=0.02, yaw=12,
                roll=5, arm=38, elbow=30, arm_scale=(1.3, 0.35), flight=0.06, head_bob=4, push=42, **RUN)
    _carry(p, lance=-34.0, hunch=3.0)
    p.update(_trail(f, 40, 24.0, drag=18.0))
    return p


def _turn(f, sgn):                              # 44 f = 0.73 s: four short steps round, the head leading
    u = EASE(CL(f / 44))
    p = M.biped(f / 22, RIG, stride=7, knee_swing=44, knee_load=8, duty=0.6, lean=14, pelvis_lean=3,
                sway=0.025, yaw=4, roll=4, arm=7, arm_scale=(1.2, 0.3), head_bob=2)
    _carry(p)
    lead = S(math.pi * u)                                           # it looks where it is going first
    p['root'] = (0, 0, sgn * 46 * u)
    M.add(p, 'spine', (0, 0, sgn * 12 * lead))
    M.add(p, 'head', (0, 0, sgn * 24 * lead))
    p.update(_trail(f, 44, 16.0, drag=sgn * 6.0))
    return p


def turn_l(f):
    return _turn(f, 1)


def turn_r(f):
    return _turn(f, -1)


def attack(f):                                  # 80 f = 1.33 s: lance up, a long shaking jet, lance down
    up = EASE(CL(f / 22))                                           # raise and brace
    off = EASE(CL((f - 60) / 20))                                   # lower
    k = up * (1 - off)
    live = 1.0 if 26 <= f <= 58 else 0.0
    sh = S(TAU * f / 5) * live                                      # the recoil shudder
    p = {'hips': (-4 * k, 0, 6 * k),
         'spine': (15 - 19 * k + 1.5 * sh, 0, 12 * k),
         'head': (10 - 5 * k + 2 * sh, 0, -10 * k),
         'armR.U': (-6 - 40 * k + 2 * sh, -6 - 6 * k, 0),
         'armR.F': (-8 - 2 * k + 3 * sh, 0, 0),
         'nozzle': (-4 * k + 4 * sh, 0, 0),
         'armL.U': (-34 * k, 9 + 18 * k, 0), 'armL.F': (-8 - 44 * k, 0, 0),
         'root_loc': (0, 0.03 * k + 0.004 * sh, -0.022 - 0.05 * k)}
    step = S(math.pi * CL(f / 22)) + S(math.pi * CL((f - 60) / 20))  # the left foot is lifted to its place
    _planted(p, feet=(0.13 * k, -0.04 * k), lift=(0.05 * step, 0.0))
    p.update(_trail(f, 40, 8.0 + 14 * live, drag=-10 * k))
    return p


def attack2(f):                                 # 64 f = 1.07 s: a backhand with the lance, right to left
    w = EASE(CL(f / 22))                                            # winds up to its right
    st = EASE(CL((f - 22) / 12))                                    # the swing
    r = EASE(CL((f - 36) / 28))                                     # recovery
    wind = w * (1 - st)
    thru = st * (1 - r)
    p = {'hips': (4 * wind, 0, -14 * wind + 16 * thru),
         'spine': (15 + 6 * wind - 4 * thru, 0, -30 * wind + 36 * thru),
         'head': (10 - 4 * wind, 0, 16 * wind - 14 * thru),          # the eyes stay on the target
         'armR.U': (-6 + 26 * wind - 62 * thru, 8 + 50 * wind + 30 * thru, 0),
         'armR.F': (-8 - 30 * wind - 4 * thru, 0, 0),
         'nozzle': (-10 * wind - 16 * thru, 0, 0),
         'armL.U': (-20 * wind + 24 * thru, -9 - 20 * wind - 34 * thru, 0),
         'armL.F': (-8 - 20 * wind, 0, 0),
         'root_loc': (-0.04 * wind + 0.03 * thru, 0.04 * wind - 0.08 * thru, -0.022 - 0.05 * wind - 0.06 * thru)}
    stepped = EASE(CL((f - 16) / 12)) * (1 - EASE(CL((f - 44) / 18)))
    air = S(math.pi * CL((f - 16) / 12)) + S(math.pi * CL((f - 44) / 18))
    _planted(p, feet=(0.14 * stepped, 0.0), lift=(0.05 * air, 0.0), pitch=(0, 20 * thru))
    p.update(_trail(f, 30, 10.0 + 20 * thru, drag=-16 * wind + 30 * thru))
    return p


def hit(f):                                     # 44 f = 0.73 s: knocked back, the suit flaps, it reels
    k = EASE(f / 6) if f < 6 else max(0.0, 1 - EASE((f - 6) / 38))
    w = S(TAU * f / 12) * max(0.0, 1 - f / 44)
    p = {'hips': (-8 * k, 0, 6 * w),
         'spine': (15 - 34 * k, 0, 10 * w),
         'head': (10 - 32 * k, 0, -16 * w),
         'armR.U': (-6 + 30 * k, 6 + 30 * k, 0), 'armR.F': (-8 - 24 * k, 0, 0),      # both arms fly OUT
         'armL.U': (36 * k, -9 - 44 * k, 0), 'armL.F': (-8 - 30 * k, 0, 0),
         'root_loc': (0.012 * w, 0.09 * k, -0.022 - 0.05 * k)}
    _planted(p, pitch=(-12 * k, -7 * k))
    p.update(_trail(f, 18, 28.0 * max(0.2, 1 - f / 44), drag=20 * k))
    return p


def _collapse(c):
    """c = 0 standing, 1 = on its knees and folded over: the suit with nothing holding it up"""
    p = {'hips': (10 * c, 0, 0),
            'spine': (15 + 56 * c, 0, 6 * c),
            'head': (10 + 32 * c, 0, 14 * c),
            'armR.U': (-6 - 80 * c, 6 + 6 * c, 0), 'armR.F': (-8 - 20 * c, 0, 0),   # the lance arm is flung out ahead
            'nozzle': (-10 * c, 0, 0),
            'armL.U': (6 * c, -9 - 4 * c, 0), 'armL.F': (-8 + 4 * c, 0, 0),
            # the knees buckle forward and come down; the toes never leave their spot
            'root_loc': (0, -0.36 * c, -0.022 - 0.42 * c)}
    return _planted(p, pitch=(70 * c, 66 * c))


def death(f):                                   # 130 f = 2.17 s: a jolt, a stagger, then it simply empties
    j = EASE(f / 10) if f < 10 else max(0.0, 1 - EASE(CL((f - 10) / 22)))
    c = EASE(CL((f - 30) / 62))
    tw = S(TAU * f / 14) * max(0.0, 1 - f / 46)
    p = _collapse(c)
    p['spine'] = (p['spine'][0] - 28 * j, 0, p['spine'][2] + 10 * tw)
    p['head'] = (p['head'][0] - 30 * j, 0, p['head'][2] - 12 * tw)
    p['armL.U'] = (p['armL.U'][0] + 30 * j, p['armL.U'][1] - 34 * j, 0)      # the jolt throws both arms out
    p['armR.U'] = (p['armR.U'][0] + 22 * j, p['armR.U'][1] + 22 * j, 0)
    p.update(_trail(f, 30, 20.0 * (1 - c), drag=24 * j + 26 * c))     # what is loose is still once it is down
    return p


def spawn(f):                                   # 110 f = 1.83 s: dropped from overhead — falls limp, lands hard, unfolds
    AIR = 44                                    # frames in the air
    t = min(f, AIR) / 60.0
    z = max(0.0, 2.6 - 4.9 * t * t)             # free fall from 2.6 m: the feet touch at f 44
    limp = 1 - CL((f - AIR + 5) / 5)            # 1 while it falls, gone as it lands
    sq = EASE(CL((f - AIR) / 7))                # the landing drives it into a crouch...
    up = EASE(CL((f - 58) / 34))                # ...that it climbs out of
    c = sq * (1 - up)
    sh = S(TAU * f / 7) * EASE(CL(1 - abs(f - 98) / 10))             # it shakes itself straight
    p = {'hips': (14 * c, 0, 0),
         'spine': (15 + 30 * c - 10 * limp, 0, 6 * sh),
         'head': (10 + 16 * c - 24 * limp, 0, 10 * sh),               # thrown back by the air, down on impact
         'armR.U': (-6 - 120 * limp - 44 * c, 6 + 22 * limp + 16 * c, 0), 'armR.F': (-8 - 10 * c, 0, 0),
         'nozzle': (-34 * c, 0, 0),                                   # the lance is held clear of the floor
         'armL.U': (-150 * limp + 10 * c, -9 - 24 * limp - 20 * c, 0), 'armL.F': (-8 - 20 * limp, 0, 0),
         'root_loc': (0, 0.02 * c, z - 0.022 - 0.30 * c)}
    if f < AIR:                                 # nothing to stand on yet: the legs trail, a little bent
        for s in 'LR':
            p['legU.' + s], p['legF.' + s], p['foot.' + s] = (-10, 0, 0), (22, 0, 0), (18, 0, 0)
    else:
        _planted(p)
    p.update(_trail(f, 22, 8.0 + 20 * limp + 14 * abs(sh) + 26 * c, drag=-40 * limp + 30 * c))
    return p


def special(f):                                 # 150 f = 2.5 s: doubles over, arches back, erupts from the visor
    g = EASE(CL(f / 36))                                            # doubles over, clutching
    ar = EASE(CL((f - 36) / 44))                                    # arches back, swelling
    b = EASE(CL((f - 84) / 12))                                     # the eruption
    r = EASE(CL((f - 100) / 50))                                    # recovery
    fold = g * (1 - ar)
    arch = ar * (1 - b)
    out = b * (1 - r)
    tr = S(TAU * f / 5) * (1.0 if 66 <= f < 84 else 0.0)
    p = {'hips': (8 * fold - 10 * arch + 6 * out, 0, 3 * tr),
         'spine': (15 + 34 * fold - 38 * arch + 20 * out, 0, 4 * tr),
         'head': (10 + 26 * fold - 42 * arch + 30 * out, 0, 6 * tr),
         'armR.U': (-6 - 46 * fold + 20 * arch - 30 * out, 6 - 16 * fold + 44 * arch + 30 * out, 0),
         'armR.F': (-8 - 50 * fold + 20 * arch, 0, 0),
         'nozzle': (10 * arch, 0, 0),
         'armL.U': (-70 * fold + 26 * arch - 20 * out, -9 + 18 * fold - 50 * arch - 36 * out, 0),
         'armL.F': (-8 - 60 * fold + 10 * arch, 0, 0),
         # sinks as it folds, rises onto its toes as it swells, drops as it bursts
         'root_loc': (0, -0.03 * fold + 0.05 * arch - 0.02 * out, -0.022 - 0.09 * fold + 0.03 * arch - 0.05 * out)}
    _planted(p, pitch=(22 * arch, 22 * arch))
    p.update(_trail(f, 24, 9.0 + 12 * abs(tr) + 30 * out, drag=14 * fold - 26 * arch + 30 * out))
    return p


MOB['speeds'] = {'Walk': M.studs_per_second(RIG, WALK['stride'], WALK['duty'], 64, STUDS),
                 'Run': M.studs_per_second(RIG, RUN['stride'], RUN['duty'], 40, STUDS)}
CLIPS = {'Idle': (180, idle), 'Walk': (64, walk), 'Run': (40, run),
         'TurnL': (44, turn_l), 'TurnR': (44, turn_r),
         'Attack': (80, attack), 'Attack2': (64, attack2), 'Hit': (44, hit), 'Death': (130, death),
         'Special': (150, special), 'Spawn': (110, spawn)}
