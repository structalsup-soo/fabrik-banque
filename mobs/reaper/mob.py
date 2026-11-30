# Hollow Reaper: chibi Halloween scarecrow boss, box rig (copied from the skill's penguin.py and edited).
# Units: metres, Z up, front = -Y, left = +X. STUDS 4 -> the model stands 8 studs tall.
import math
import motion as M                          # the skill's gait engine: real steps, feet locked to the floor
S, TAU = math.sin, math.tau
C_ = math.cos
EASE = lambda u: u * u * (3 - 2 * u)
CL = lambda u: max(0.0, min(1.0, u))

NAME = 'HollowReaper'
STUDS = 4.0
FPS = 60                                    # the first clips were written at 30 fps and are replayed at half step

# Violet hat in 4 tones (HV main / HD shade / HB band / HR band edge), burlap kept DARKER than the straw
# so the tufts read, near-black jacket, olive shirt, one saturated accent: GL = the ember (Neon in Studio).
PALETTE = dict(
    HV='6b57a8', HD='4a3a78', HB='8e2a3a', HR='64182a', BR='e8b24e',
    JT='a87a44', JD='8a6134', ST='e2c07c', SD='b28f45',
    JK='1c1b24', J2='343240', OL='5e6d38', OD='46532a',
    PT='4f3a2b', PD='3a2a1f', RP='9a8259', BO='bdb7a8',
    BL='dfe3e6', BD='a8b0b6', HN='c2525f', BZ='9e2b33',
    PK='ff9b33', PO='e0761f', PH='ffb860', SG='5a7a33',
    GL='ffd24a', EY='15100c', WH='e8e4da')
GLOW = {'GL'}                               # -> Material.Neon in Roblox
NOSTUD = ('EY', 'IR', 'WH', 'SH', 'PU', 'BR', 'BL', 'BD')   # eyes, fangs, brass, steel blade stay smooth
HEAD = None                                 # chibi proportions are built in, not scaled

# identity card: what the Bestiaire shows and how the mob fights (zones always face front)
MOB = dict(
    id='reaper', name='Hollow Reaper', accent='#ffd24a', tag='épouvantail · 7,8 studs',
    weapon=['blade', 'scythe'],
    hits={'Attack': dict(win=(22, 30), shape='cone', deg=150, note='fauchage large'),
          'Attack2': dict(win=(23, 33), shape='line', w=3, note='estoc de la pointe'),
          'Special': dict(win=(96, 104), shape='cone', deg=95, note='abattage devant lui')},
    moves={'Attack': 'arme la faux, la claque en travers, se replace',
           'Attack2': 'se ramasse, plante le crochet à plat devant lui et le ramène',
           'Hit': 'gros recul, la paille frémit, il se replace',
           'Death': 'un sursaut, il titube, les genoux lâchent : il pend comme un pantin aux fils coupés',
           'Special': "rassemble, lève la faux au-dessus de la tête, charge et l'abat"})
MOB['voice'] = dict(cry='creak', matter='straw', step='wood', weapon='slash', rough=0.8,
                    spawn='gust', death='gasp', treat='hollow')   # a dry frame that creaks, wind in the straw, a blade that sings
MOB['fx'] = dict(style='leaf', death='dissolve')                    # straw flies off it; it comes apart on the wind

LEVER = 0.84                                # metres from a lantern to the pivot behind it

# hips carry the torso and the legs, so the pelvis can swing while the lanterns stay on the root;
# legs bend at the knee (leg = thigh, shin, foot)
BONES = [('root', (0, 0, 0), (0, 0, 0.36), None),
         ('hips', (0, 0, 0.56), (0, 0, 0.62), 'root'),
         ('torso', (0, 0, 0.56), (0, 0, 0.98), 'hips'),
         ('head', (0, 0, 1.02), (0, 0, 1.46), 'torso'),
         ('hat', (0, 0, 1.44), (0, 0, 1.86), 'head'),
         ('skirt', (0, 0, 0.60), (0, 0, 0.40), 'torso')]
for s, sx in (('L', 1), ('R', -1)):
    BONES += [(f'arm.{s}', (0.28 * sx, 0, 0.93), (0.44 * sx, 0, 0.64), 'torso'),
              (f'hand.{s}', (0.44 * sx, 0, 0.60), (0.50 * sx, 0, 0.44), f'arm.{s}'),
              (f'leg.{s}', (0.14 * sx, 0, 0.56), (0.14 * sx, 0, 0.34), 'hips'),
              (f'shin.{s}', (0.14 * sx, 0, 0.34), (0.14 * sx, 0, 0.14), f'leg.{s}'),
              (f'foot.{s}', (0.14 * sx, 0, 0.14), (0.14 * sx, -0.12, 0.07), f'shin.{s}')]
BONES += [('scythe', (0.42, 0.04, 0.38), (0.66, -0.13, 1.56), 'hand.L'),
          ('blade', (0.695, -0.17, 1.60), (0.49, -0.90, 1.28), 'scythe'),
          # the lanterns sit on a lever each: tipping it lifts them, so they can hop and never sink
          ('hop.L', (0.50, -0.34 + LEVER, 0), (0.50, -0.34 + LEVER, 0.16), 'root'),
          ('hop.R', (-0.54, -0.28 + LEVER, 0), (-0.54, -0.28 + LEVER, 0.16), 'root'),
          ('pumpkin.L', (0.50, -0.34, 0), (0.50, -0.34, 0.30), 'hop.L'),
          ('pumpkin.R', (-0.54, -0.28, 0), (-0.54, -0.28, 0.32), 'hop.R')]


def build(K):
    span, sym, sides, limb, cyl, ramp = K.span, K.sym, K.sides, K.limb, K.cyl, K.ramp

    # ---------------- legs + bound boots (left bare between skirt and boot so the silhouette reads) ----------
    for sx, s in sides():
        lb, sb, fb = f'leg.{s}', f'shin.{s}', f'foot.{s}'
        span(-0.08, 0.08, 0.065 * sx, 0.215 * sx, 0.33, 0.56, 'PT', lb)         # thigh
        span(0.06, 0.08, 0.075 * sx, 0.205 * sx, 0.35, 0.54, 'PD', lb)          # back shade
        span(-0.092, -0.08, 0.085 * sx, 0.195 * sx, 0.35, 0.43, 'JD', lb)       # knee patch, sewn on
        span(-0.096, -0.092, 0.10 * sx, 0.18 * sx, 0.385, 0.395, 'ST', lb)      # its stitch
        span(-0.078, 0.078, 0.067 * sx, 0.213 * sx, 0.14, 0.35, 'PT', sb)       # shin
        span(0.058, 0.078, 0.077 * sx, 0.203 * sx, 0.16, 0.33, 'PD', sb)
        span(-0.085, 0.085, 0.06 * sx, 0.22 * sx, 0.20, 0.245, 'RP', sb)        # calf wraps
        span(-0.085, 0.085, 0.06 * sx, 0.22 * sx, 0.285, 0.325, 'RP', sb)
        span(-0.10, 0.09, 0.05 * sx, 0.23 * sx, 0.135, 0.165, 'ST', sb)         # straw stuffed into the boot top
        span(-0.085, 0.07, 0.045 * sx, 0.235 * sx, 0.165, 0.185, 'SD', sb)
        span(-0.13, -0.075, 0.24 * sx, 0.252 * sx, 0.05, 0.095, 'BR', fb)       # boot buckle
        span(-0.17, 0.09, 0.04 * sx, 0.24 * sx, 0.03, 0.14, 'BO', fb)           # bound foot
        span(-0.215, -0.17, 0.065 * sx, 0.215 * sx, 0.045, 0.125, 'BO', fb)     # toe cap
        span(-0.225, 0.10, 0.03 * sx, 0.25 * sx, 0.0, 0.032, 'PD', fb)          # dark sole
        span(-0.18, 0.095, 0.035 * sx, 0.245 * sx, 0.078, 0.10, 'JD', fb)       # binding lines
        span(-0.18, 0.095, 0.035 * sx, 0.245 * sx, 0.04, 0.058, 'JD', fb)

    # ---------------- skirt: belt + hanging straw-grass fringe over the thighs ----------------
    span(-0.16, 0.16, -0.275, 0.275, 0.52, 0.60, 'PT', 'skirt')                 # belt
    span(-0.17, -0.16, -0.255, 0.255, 0.53, 0.59, 'PD', 'skirt')
    for i, L in enumerate((0.175, 0.225, 0.19, 0.23, 0.185, 0.215)):            # front fringe
        x0 = -0.26 + i * 0.0875
        span(-0.185, -0.12, x0, x0 + 0.077, 0.60 - L, 0.605, 'OD' if i % 2 else 'OL', 'skirt')
    for i, L in enumerate((0.165, 0.205, 0.17, 0.20)):                          # back fringe
        x0 = -0.24 + i * 0.12
        span(0.12, 0.185, x0, x0 + 0.102, 0.60 - L, 0.605, 'OL' if i % 2 else 'OD', 'skirt')
    for sx, s in sides():                                                       # side fringe
        for i, L in enumerate((0.18, 0.215)):
            y0 = -0.11 + i * 0.11
            span(y0, y0 + 0.10, 0.225 * sx, 0.29 * sx, 0.60 - L, 0.605, 'OL', 'skirt')
    span(-0.19, -0.145, -0.04, 0.005, 0.355, 0.50, 'ST', 'skirt')               # straw strands in the fringe
    span(-0.19, -0.145, 0.155, 0.20, 0.37, 0.50, 'ST', 'skirt')
    sym(-0.175, 0.12, 0.275, 0.315, 0.455, 0.60, 'JK', 'skirt')                 # torn jacket tails

    # ---------------- torso: torn jacket over olive shirt ----------------
    span(-0.14, 0.14, -0.26, 0.26, 0.56, 0.98, 'JK', 'torso')                   # jacket core
    span(0.14, 0.175, -0.24, 0.24, 0.59, 0.95, 'J2', 'torso')                   # back panel
    sym(-0.14, 0.105, 0.26, 0.295, 0.61, 0.93, 'JK', 'torso')                   # side steps
    span(-0.175, -0.14, -0.105, 0.105, 0.585, 0.945, 'OL', 'torso')             # shirt panel (front)
    span(-0.182, -0.175, -0.08, 0.08, 0.60, 0.93, 'OD', 'torso')
    sym(-0.185, -0.14, 0.105, 0.26, 0.565, 0.965, 'J2', 'torso')                # lapels
    span(-0.20, -0.185, 0.125, 0.23, 0.735, 0.855, 'EY', 'torso')               # tear: dark hollow
    span(-0.207, -0.20, 0.145, 0.212, 0.755, 0.84, 'JT', 'torso')               # burlap showing through
    span(-0.214, -0.207, 0.164, 0.194, 0.775, 0.818, 'GL', 'torso')             # ChestEmber (Neon)
    span(-0.145, 0.145, -0.245, 0.245, 0.98, 1.005, 'J2', 'torso')              # shoulder cap
    span(-0.155, 0.155, -0.185, 0.185, 0.995, 1.045, 'RP', 'torso')             # rope collar
    for dx in (-0.135, -0.045, 0.045, 0.135):                                   # rope twists
        span(-0.16, -0.155, dx - 0.014, dx + 0.014, 0.995, 1.045, 'SD', 'torso')
    sym(-0.11, 0.07, 0.16, 0.28, 1.03, 1.085, 'ST', 'torso')                    # straw out of the collar
    sym(-0.07, 0.09, 0.195, 0.30, 0.99, 1.04, 'SD', 'torso')

    # ---------------- arms: angled limbs so he reaches out to the shaft ----------------
    limb((0.275, 0.0, 0.94), (0.445, 0.0, 0.635), 0.175, 0.175, 'JK', 'arm.L')
    limb((-0.275, 0.0, 0.94), (-0.405, 0.0, 0.615), 0.175, 0.175, 'JK', 'arm.R')
    limb((0.415, 0.0, 0.70), (0.455, 0.0, 0.60), 0.19, 0.19, 'J2', 'arm.L')     # cuffs bridge sleeve to fist
    limb((-0.385, 0.0, 0.685), (-0.415, 0.0, 0.585), 0.19, 0.19, 'J2', 'arm.R')
    span(-0.08, 0.08, 0.405, 0.545, 0.435, 0.56, 'JT', 'hand.L')                # burlap fists
    span(-0.08, 0.08, -0.505, -0.365, 0.415, 0.54, 'JT', 'hand.R')
    span(-0.09, -0.08, 0.43, 0.525, 0.46, 0.535, 'JD', 'hand.L')                # knuckles
    span(-0.09, -0.08, -0.48, -0.385, 0.44, 0.515, 'JD', 'hand.R')
    span(-0.112, -0.08, 0.43, 0.505, 0.45, 0.545, 'JT', 'hand.L')               # fingers wrapping the shaft
    span(-0.09, -0.08, -0.485, -0.395, 0.425, 0.49, 'GL', 'hand.R')             # HandEmber (Neon)
    span(-0.06, 0.02, -0.475, -0.405, 0.315, 0.40, 'BZ', 'hand.R')              # blood running off the hand

    # ---------------- head: burlap sack, one ember eye, stitched grin ----------------
    span(-0.235, 0.235, -0.235, 0.235, 1.04, 1.13, 'JT', 'head')                # narrow jaw
    span(-0.26, 0.26, -0.26, 0.26, 1.13, 1.48, 'JT', 'head')                    # skull core
    sym(-0.22, 0.22, 0.26, 0.295, 1.18, 1.42, 'JD', 'head')                     # cheek steps
    span(0.26, 0.30, -0.22, 0.22, 1.14, 1.44, 'JD', 'head')                     # back of head
    span(-0.26, 0.26, -0.26, 0.26, 1.42, 1.48, 'JD', 'head')                    # brim shadow band
    span(-0.22, 0.22, -0.22, 0.22, 1.48, 1.51, 'JD', 'head')                    # crown under the hat
    # sockets: two big steps per eye, outer corner high -> angry slant
    sym(-0.285, -0.26, 0.06, 0.175, 1.19, 1.31, 'EY', 'head')
    sym(-0.285, -0.26, 0.175, 0.262, 1.235, 1.36, 'EY', 'head')
    sym(-0.292, -0.26, 0.05, 0.27, 1.162, 1.192, 'JD', 'head')                  # cheek ridge: gives the socket a floor
    # the right socket is lit: ONE flat ember block, no core, no glint; corner notched for the slant
    span(-0.30, -0.285, -0.248, -0.08, 1.222, 1.332, 'GL', 'head')
    span(-0.307, -0.30, -0.14, -0.08, 1.222, 1.27, 'EY', 'head')
    # grin: a dark plate with burlap teeth biting in from both edges, two fangs proud of it
    span(-0.278, -0.26, -0.215, 0.215, 1.04, 1.165, 'EY', 'head')
    for i in range(5):                                                          # upper teeth
        x0 = -0.205 + i * 0.086
        span(-0.288, -0.278, x0, x0 + 0.05, 1.115, 1.168, 'JT', 'head')
    for i in range(4):                                                          # lower teeth
        x0 = -0.162 + i * 0.086
        span(-0.288, -0.278, x0, x0 + 0.05, 1.037, 1.086, 'JT', 'head')
    span(-0.30, -0.288, -0.118, -0.062, 1.09, 1.152, 'WH', 'head')              # fangs
    span(-0.30, -0.288, 0.052, 0.108, 1.055, 1.115, 'WH', 'head')
    for sx in (1, -1):                                                          # stitch ticks on the cheeks
        for dz in (1.055, 1.10, 1.145):
            span(-0.292, -0.278, 0.232 * sx, 0.26 * sx, dz, dz + 0.03, 'EY', 'head')
    for sx, s in sides():                                                       # straw: thin strands, sides and back only
        for dy, z0, x1, k in ((-0.01, 1.215, 0.45, 'ST'), (0.05, 1.145, 0.48, 'SD'),
                              (0.11, 1.185, 0.44, 'ST'), (0.08, 1.075, 0.46, 'SD'),
                              (0.16, 1.12, 0.40, 'ST'), (0.20, 1.04, 0.37, 'SD')):
            span(dy, dy + 0.042, 0.295 * sx, x1 * sx, z0, z0 + 0.032, k, 'head')

    # ---------------- hat: narrow stepped cone, octagon brim, one flap down one flicked up ----------
    for y0, y1, x0, x1 in ((-0.43, 0.43, -0.31, 0.31), (-0.31, 0.31, -0.43, 0.43),
                           (-0.39, 0.39, -0.39, 0.39)):
        span(y0, y1, x0, x1, 1.44, 1.52, 'HV', 'hat')                           # brim top
        span(y0, y1, x0, x1, 1.405, 1.44, 'HD', 'hat')                          # brim underside
    ramp(-0.17, 0.17, 0.43, 0.58, 1.30, 1.52, 'HV', 'hat', up='left')           # left flap droops
    ramp(-0.17, 0.17, -0.58, -0.43, 1.52, 1.66, 'HV', 'hat', up='left')         # right flap flicks up
    span(-0.17, 0.17, -0.58, -0.43, 1.475, 1.52, 'HD', 'hat')                   # ... over a slab so it has body
    ramp(0.43, 0.59, -0.15, 0.15, 1.345, 1.52, 'HD', 'hat', up='front')         # back flap droops
    for y0, y1, x0, x1 in ((-0.235, 0.235, -0.185, 0.185), (-0.185, 0.185, -0.235, 0.235),
                           (-0.215, 0.215, -0.215, 0.215)):
        span(y0, y1, x0, x1, 1.52, 1.60, 'HB', 'hat')                           # crimson band (octagon)
        span(y0, y1, x0, x1, 1.52, 1.538, 'HR', 'hat')
    span(-0.256, -0.235, -0.09, 0.09, 1.527, 1.595, 'BR', 'hat')                # brass buckle
    span(-0.265, -0.256, -0.04, 0.04, 1.542, 1.58, 'EY', 'hat')
    for z0, z1, w in ((1.60, 1.655, 0.185), (1.655, 1.71, 0.16), (1.71, 1.765, 0.135),
                      (1.765, 1.815, 0.11), (1.815, 1.865, 0.088)):             # tall narrow cone
        span(-w, w, -w, w, z0, z1, 'HV', 'hat')
    span(-0.16, -0.02, -0.068, 0.068, 1.855, 1.915, 'HV', 'hat')                # tip bends forward
    span(-0.265, -0.13, -0.055, 0.055, 1.895, 1.955, 'HD', 'hat')
    span(-0.35, -0.25, -0.044, 0.044, 1.875, 1.935, 'HD', 'hat')                # and curls down

    # ---------------- scythe: shaft through the fist, chunky hooked blade with a lit edge ----------
    a, b = (0.42, 0.07, 0.08), (0.70, -0.16, 1.62)
    cyl(a, b, 0.035, 'HN', 'scythe')
    cyl((0.4702, 0.0314, 0.3515), (0.4926, 0.0130, 0.4746), 0.042, 'BZ', 'scythe')   # bound grip
    cyl((0.6608, -0.1271, 1.4123), (0.6832, -0.1455, 1.5354), 0.040, 'BZ', 'scythe')  # blood-soaked collar
    p = [(0.695, -0.17, 1.60), (0.64, -0.41, 1.68), (0.57, -0.64, 1.63),
         (0.52, -0.81, 1.48), (0.49, -0.90, 1.28)]
    for i, (w, d, k) in enumerate(((0.110, 0.055, 'BL'), (0.100, 0.050, 'BL'),
                                   (0.082, 0.042, 'BL'), (0.055, 0.032, 'BD'))):
        limb(p[i], p[i + 1], w, d, k, 'blade')
    g = [(0.695, -0.225, 1.65), (0.64, -0.465, 1.73), (0.57, -0.695, 1.68), (0.52, -0.865, 1.53)]
    for i, (w, d) in enumerate(((0.038, 0.022), (0.034, 0.020), (0.028, 0.017))):
        limb(g[i], g[i + 1], w, d, 'GL', 'blade')                               # ScytheEdge (Neon)
    limb((0.64, -0.355, 1.655), (0.57, -0.585, 1.605), 0.052, 0.038, 'BZ', 'blade')

    # ---------------- the two lit jack-o-lanterns ----------------
    def lantern(cx, cy, bone, rows, stem_up):
        wide = max(r for r, _, _ in rows)
        top = rows[-1][2]
        for r, z0, z1 in rows:
            span(cy - r, cy + r, cx - r, cx + r, z0, z1, 'PK', bone)
        rt = rows[-1][0]
        span(cy - rt, cy + rt, cx - rt, cx + rt, top - 0.013, top, 'PH', bone)   # lit top ring
        for sx in (1, -1):                                                       # carved ribs, proud on the sides
            span(cy - wide * 0.6, cy + wide * 0.6, cx + wide * sx, cx + (wide + 0.013) * sx,
                 rows[1][1], rows[-2][2], 'PO', bone)
        span(cy - 0.034, cy + 0.034, cx - 0.034, cx + 0.034, top, top + stem_up, 'SG', bone)
        span(cy - 0.07, cy - 0.015, cx + 0.022, cx + 0.078, top + stem_up - 0.024,
             top + stem_up + 0.024, 'SG', bone)                                  # curled stem
        fy, zc = cy - wide, (rows[0][1] + top) / 2
        span(fy - 0.016, fy, cx - 0.112, cx - 0.036, zc + 0.012, zc + 0.078, 'GL', bone)   # eyes
        span(fy - 0.016, fy, cx + 0.036, cx + 0.112, zc + 0.012, zc + 0.078, 'GL', bone)
        span(fy - 0.016, fy, cx - 0.122, cx - 0.052, zc - 0.075, zc - 0.025, 'GL', bone)   # jagged mouth
        span(fy - 0.016, fy, cx - 0.036, cx + 0.036, zc - 0.095, zc - 0.035, 'GL', bone)
        span(fy - 0.016, fy, cx + 0.052, cx + 0.122, zc - 0.075, zc - 0.025, 'GL', bone)

    lantern(0.50, -0.34, 'pumpkin.L',
            [(0.085, 0.0, 0.035), (0.115, 0.035, 0.075), (0.138, 0.075, 0.12), (0.15, 0.12, 0.175),
             (0.138, 0.175, 0.215), (0.112, 0.215, 0.25), (0.075, 0.25, 0.272)], 0.055)
    lantern(-0.54, -0.28, 'pumpkin.R',
            [(0.07, 0.0, 0.035), (0.098, 0.035, 0.085), (0.118, 0.085, 0.145), (0.125, 0.145, 0.215),
             (0.115, 0.215, 0.265), (0.095, 0.265, 0.30), (0.062, 0.30, 0.325)], 0.05)

    # ================= detail pass: a scarecrow is made of mends =================
    # jacket: brass buttons, a sewn patch, a rope belt with its knot, the back seam
    for bz in (0.63, 0.73, 0.83):
        span(-0.197, -0.185, -0.152, -0.117, bz, bz + 0.036, 'BR', 'torso')
    span(-0.193, -0.185, -0.238, -0.168, 0.84, 0.93, 'JD', 'torso')             # chest patch
    span(-0.197, -0.193, -0.232, -0.222, 0.85, 0.92, 'ST', 'torso')             # its stitches
    span(-0.197, -0.193, -0.184, -0.174, 0.85, 0.92, 'ST', 'torso')
    span(-0.19, 0.15, -0.268, 0.268, 0.60, 0.635, 'RP', 'torso')                # rope belt
    span(-0.215, -0.19, 0.02, 0.095, 0.585, 0.65, 'RP', 'torso')                # knot
    span(-0.208, -0.19, 0.04, 0.072, 0.49, 0.585, 'SD', 'torso')                # its frayed end
    span(0.175, 0.181, -0.009, 0.009, 0.60, 0.95, 'JK', 'torso')                # back seam
    span(0.175, 0.183, -0.13, -0.03, 0.70, 0.82, 'JD', 'torso')                 # back patch
    limb((-0.325, 0.0, 0.81), (-0.352, 0.0, 0.745), 0.188, 0.188, 'JD', 'arm.R')   # sleeve mended at the elbow
    span(-0.06, 0.06, 0.42, 0.53, 0.56, 0.592, 'ST', 'hand.L')                  # straw at the cuffs
    span(-0.06, 0.06, -0.49, -0.38, 0.54, 0.572, 'ST', 'hand.R')
    # face: a stitched nose, a forehead patch, straw bangs under the brim
    span(-0.272, -0.26, -0.032, 0.032, 1.238, 1.258, 'EY', 'head')
    span(-0.272, -0.26, -0.011, 0.011, 1.216, 1.28, 'EY', 'head')
    span(-0.268, -0.26, 0.03, 0.13, 1.368, 1.418, 'JD', 'head')
    span(-0.272, -0.268, 0.035, 0.045, 1.375, 1.41, 'EY', 'head')
    span(-0.272, -0.268, 0.115, 0.125, 1.375, 1.41, 'EY', 'head')
    for dx, ln, k in ((-0.22, 0.05, 'ST'), (-0.15, 0.035, 'SD'), (-0.075, 0.055, 'ST'),
                      (0.0, 0.03, 'SD'), (0.165, 0.045, 'ST'), (0.225, 0.06, 'SD')):
        span(-0.30, -0.262, dx - 0.02, dx + 0.02, 1.44 - ln, 1.445, k, 'head')
    # hat: a seam down the cone, a patch, tatters hanging off the brim, and the crow that lives on it
    for z0, z1, w in ((1.60, 1.655, 0.185), (1.655, 1.71, 0.16), (1.71, 1.765, 0.135),
                      (1.765, 1.815, 0.11), (1.815, 1.865, 0.088)):
        span(-w - 0.006, -w, -0.012, 0.012, z0 + 0.008, z1 - 0.008, 'HD', 'hat')
    span(-0.10, -0.02, 0.185, 0.193, 1.607, 1.65, 'HB', 'hat')
    for tx, ty in ((0.30, -0.40), (-0.10, -0.435), (-0.37, -0.24), (0.40, 0.20), (-0.25, 0.40), (0.12, 0.43)):
        span(ty - 0.03, ty + 0.03, tx - 0.03, tx + 0.03, 1.355, 1.405, 'HD', 'hat')
    span(-0.02, 0.10, -0.36, -0.27, 1.52, 1.60, 'EY', 'hat')                    # crow: body
    span(-0.075, -0.01, -0.345, -0.288, 1.585, 1.645, 'EY', 'hat')              # head
    span(-0.112, -0.075, -0.328, -0.305, 1.602, 1.622, 'BR', 'hat')             # beak
    span(0.10, 0.165, -0.342, -0.292, 1.535, 1.568, 'EY', 'hat')                # tail
    span(-0.058, -0.04, -0.35, -0.345, 1.612, 1.628, 'WH', 'hat')               # eye
    # scythe: rope bindings up the shaft and a rag tied under the blade
    for pa, pb in (((0.5376, -0.0266, 0.7268), (0.546, -0.0335, 0.773)),
                   ((0.5936, -0.0726, 1.0348), (0.602, -0.0795, 1.081)),
                   ((0.644, -0.114, 1.312), (0.6524, -0.1209, 1.3582))):
        cyl(pa, pb, 0.043, 'RP', 'scythe')
    span(-0.165, -0.10, 0.695, 0.712, 1.23, 1.41, 'HB', 'scythe')
    span(-0.15, -0.095, 0.712, 0.726, 1.29, 1.41, 'HR', 'scythe')
    # skirt: a few more strands so the fringe is not a comb
    span(-0.19, -0.145, -0.20, -0.165, 0.39, 0.50, 'SD', 'skirt')
    span(0.14, 0.185, 0.02, 0.06, 0.38, 0.52, 'ST', 'skirt')
    span(-0.05, 0.0, 0.29, 0.315, 0.37, 0.50, 'ST', 'skirt')
    # lanterns: a leaf and a curl of vine each
    for cx, cy, top, bone in ((0.50, -0.34, 0.272, 'pumpkin.L'), (-0.54, -0.28, 0.325, 'pumpkin.R')):
        span(cy + 0.01, cy + 0.10, cx - 0.10, cx - 0.02, top + 0.004, top + 0.02, 'SG', bone)
        span(cy + 0.07, cy + 0.11, cx - 0.155, cx - 0.10, top - 0.03, top + 0.016, 'SG', bone)
        span(cy + 0.09, cy + 0.125, cx - 0.17, cx - 0.14, top - 0.075, top - 0.03, 'SG', bone)


# ---- clips: fn(frame) -> {bone: (rx, ry, rz) world-axis degrees}; rx+ nods an upright bone forward ----
# 60 fps. Idle, Attack, Hit, Death and Special were first written at 30 fps and are replayed at half
# step (see CLIPS): inside those five functions the frame numbers are still 30 fps frames.

RIG = dict(pelvis='hips', spine='torso', head='head', thigh='leg.%', shin='shin.%', foot='foot.%',
           armL=('arm.L', 'hand.L'), armR=('arm.R', 'hand.R'),
           L1=0.22, L2=0.20, toe=0.225, heel=0.10, ankle=0.14, hip=0.14)
WALK = dict(stride=27, duty=0.62)               # what sets the pace: shared by the clip and its speed
RUN = dict(stride=31, duty=0.40)


def _lanterns(p, hop_l=0.0, hop_r=0.0):
    """The lanterns hang from the root, and the root sinks whenever the knees bend. Each one is
    lifted back by the same amount (plus its own hop), so neither ever sinks into the floor."""
    z = p.get('root_loc', (0.0, 0.0, 0.0))[2]
    for side, hop in (('L', hop_l), ('R', hop_r)):
        lift = hop - z + 0.004
        p[f'hop.{side}'] = (-math.degrees(math.asin(M.clamp(lift / LEVER, -0.9, 0.9))), 0, 0)
    return p


def _dress(p, ph, amp=1.0):
    """what the gait engine cannot know: hat, skirt and scythe each trail a beat behind the body"""
    a = TAU * ph
    p['hat'] = (4 * amp * S(2 * a - 1.0), 0, -8 * amp * S(a - 0.6))
    p['skirt'] = (-3 * amp * S(2 * a - 0.8), 0, 8 * amp * S(a - 0.9))
    M.add(p, 'arm.L', (0, -8, 0))                                   # the scythe arm is held off the body
    M.add(p, 'arm.R', (0, 10, 0))
    p['scythe'] = (3 * amp * S(2 * a - 1.2), 0, 5 * amp * S(a - 0.8))
    p['blade'] = (0, 0, 7 * amp * S(a - 1.4))
    return p


def _hops(p, ph, height):
    """the lanterns hop along, the left one a half step after the right"""
    al, ar = M.bump(ph, 0.36, 0.24), M.bump(ph, 0.86, 0.24)
    p['pumpkin.L'] = (9 * al - 5 * M.bump(ph, 0.66, 0.12), 0, 9 * S(TAU * ph))
    p['pumpkin.R'] = (9 * ar - 5 * M.bump(ph, 0.16, 0.12), 0, -9 * S(TAU * ph))
    return _lanterns(p, height * al, height * ar)


def idle(f):                                    # 3 s: slow breath, head lolls, hat tip wobbles
    ph = TAU * f / 90
    s, s2 = S(ph), S(2 * ph)
    p = {'torso': (1.8 + 1.4 * s, 0, 1.2 * S(ph + 0.5)),
         'head': (-2.4 * S(ph + 0.7), 0, 7 * S(TAU * f / 180)),
         'hat': (2.6 * S(ph + 1.2), 0, 5 * S(ph + 0.9)),
         'skirt': (-1.6 * s, 0, 3 * s2),
         'arm.L': (-4 * s, -6 - 3 * s, 0), 'arm.R': (3 * S(ph + 0.4), 8 + 3 * s, 0),
         'hand.R': (6 * S(ph + 0.8), 0, 0),
         'scythe': (0, -3 * S(ph + 0.3), 2 * s2), 'blade': (0, 0, 3 * S(ph + 1.0)),
         'pumpkin.L': (0, 0, 4 * S(ph + 0.4)), 'pumpkin.R': (0, 0, -4 * S(ph + 1.3)),
         'root_loc': (0.012 * S(ph + 0.5), 0, -0.008 - 0.006 * s)}      # weight drifts from foot to foot
    M.stance(p, RIG)
    return _lanterns(p)


def walk(f):                                    # 60 f = 1 s: a stiff rolling stride, heel then toe
    ph = f / 60
    p = M.biped(ph, RIG, knee_swing=56, knee_load=9, lean=7, pelvis_lean=2,
                sway=0.035, yaw=11, roll=7, arm=20, elbow=10, arm_scale=(0.3, 1.25), head_bob=3, **WALK)
    _dress(p, ph)
    return _hops(p, ph, 0.05)


def run(f):                                     # 36 f = 0.6 s: bounding, the scythe laid back on the shoulder
    ph = f / 36
    p = M.biped(ph, RIG, knee_swing=96, knee_load=18, lean=20, pelvis_lean=6, sway=0.02, yaw=13, roll=5,
                arm=36, elbow=26, arm_scale=(0.3, 1.3), flight=0.05, head_bob=4, push=42, **RUN)
    _dress(p, ph, amp=1.7)
    M.add(p, 'arm.L', (18, 0, 0))
    M.add(p, 'scythe', (-38, 0, 0))
    M.add(p, 'hat', (-12, 0, 0))                                    # the brim is blown back
    M.add(p, 'skirt', (-16, 0, 0))
    return _hops(p, ph, 0.11)


def _turn(f, sgn):                              # 44 f = 0.73 s: four short steps round, the head leading
    u = EASE(CL(f / 44))
    ph = f / 22
    p = M.biped(ph, RIG, stride=8, knee_swing=40, knee_load=6, duty=0.6, lean=4, pelvis_lean=1,
                sway=0.02, yaw=4, roll=4, arm=6, arm_scale=(0.3, 1.0), head_bob=2)
    _dress(p, ph, amp=0.6)
    lead = S(math.pi * u)                                           # he looks where he is going first
    p['root'] = (0, 0, sgn * 46 * u)
    M.add(p, 'torso', (0, 0, sgn * 12 * lead))
    M.add(p, 'head', (0, 0, sgn * 22 * lead))
    M.add(p, 'hat', (0, 0, -sgn * 14 * lead))                       # and the hat arrives last
    M.add(p, 'scythe', (0, 0, -sgn * 9 * lead))
    return _hops(p, ph, 0.03)


def turn_l(f):
    return _turn(f, 1)


def turn_r(f):
    return _turn(f, -1)


def attack(f):                                  # 1.2 s: wind up, snap the scythe across, settle
    if f < 10:
        a, b = EASE(f / 10), 0.0
    elif f < 17:
        t = EASE((f - 10) / 7); a, b = 1 - t, t
    else:
        a, b = 0.0, 1 - EASE(CL((f - 17) / 19))
    p = {'torso': (-9 * a + 15 * b, 0, 27 * a - 31 * b),
         'head': (5 * a - 11 * b, 0, 15 * a - 19 * b),
         'hat': (-7 * a + 13 * b, 0, 11 * a - 15 * b),
         'skirt': (7 * a - 11 * b, 0, -15 * a + 19 * b),
         'arm.L': (-62 * a + 42 * b, -32 * a + 22 * b, -20 * a + 30 * b),
         'hand.L': (-12 * a + 8 * b, 0, 0),
         'arm.R': (11 * a - 17 * b, 19 * a - 11 * b, 0),
         'scythe': (-22 * a + 4 * b, 0, -8 * a + 10 * b),          # the blade skims the ground, it does not dig
         'blade': (0, 0, -12 * a + 16 * b),
         'pumpkin.L': (0, 0, 8 * b), 'pumpkin.R': (0, 0, -8 * b),
         # the weight goes back onto the left foot, then is thrown forward into the cut
         'root_loc': (0.03 * a - 0.035 * b, 0.025 * a - 0.06 * b, -0.02 * a - 0.04 * b)}
    M.stance(p, RIG, pitch=(0, 14 * b))
    return _lanterns(p)


def attack2(f):                                 # 72 f = 1.2 s: coil, drive the hook out flat, rip it home
    a = EASE(CL(f / 20)) * (1 - EASE(CL((f - 20) / 7)))             # coiled back
    b = EASE(CL((f - 20) / 8)) * (1 - EASE(CL((f - 34) / 9)))       # reached out
    c = EASE(CL((f - 34) / 9)) * (1 - EASE(CL((f - 46) / 26)))      # ripped back
    sh = S(TAU * f / 5) * CL(1 - abs(f - 31) / 6)                   # the blade bites
    p = {'hips': (-3 * a + 5 * b - 3 * c, 0, 9 * a - 8 * b + 6 * c),
         'torso': (-11 * a + 16 * b - 8 * c, 0, 15 * a - 14 * b + 12 * c),
         'head': (7 * a - 10 * b + 6 * c, 0, -13 * a + 12 * b - 9 * c),
         'hat': (-9 * a + 8 * b - 12 * c, 0, 8 * a - 8 * b + 10 * c + 4 * sh),
         'skirt': (8 * a - 12 * b + 10 * c, 0, -10 * a + 12 * b),
         # the arm comes up and round so the shaft points dead ahead, not across him
         'arm.L': (34 * a - 70 * b + 10 * c, -12 * a - 6 * b - 10 * c, 34 * b + 10 * c),
         'hand.L': (30 * a + 124 * b + 60 * c, 0, 0),               # the wrist lays the shaft level
         'scythe': (0, 0, -34 * a - 88 * b - 60 * c + 5 * sh),      # and rolls the blade flat
         'blade': (0, 0, 10 * a - 8 * b + 14 * c + 6 * sh),
         'arm.R': (-18 * a + 30 * b - 14 * c, 12 + 10 * b, 0),
         'hand.R': (-10 * b, 0, 0),
         'pumpkin.L': (10 * b, 0, 12 * b), 'pumpkin.R': (10 * b, 0, -12 * b),
         'root_loc': (0, 0.05 * a - 0.15 * b + 0.04 * c, -0.035 * a - 0.055 * b - 0.03 * c)}
    M.stance(p, RIG, feet=(0.09 * b, 0.0), pitch=(0, 22 * b))       # a step in with the left foot
    return _lanterns(p, 0.05 * b, 0.05 * b)


def hit(f):                                     # 0.8 s: hard recoil, straw shudder, settle
    k = EASE(f / 4) if f < 4 else max(0.0, 1 - EASE((f - 4) / 20))
    w = S(TAU * f / 8) * max(0.0, 1 - f / 24)
    p = {'torso': (-23 * k, 0, 10 * w),
         'head': (-27 * k, 0, -14 * w), 'hat': (19 * k, 0, 16 * w),
         'skirt': (15 * k, 0, -12 * w),
         'arm.L': (19 * k, -25 * k, 0), 'arm.R': (21 * k, 27 * k, 0),
         'hand.R': (-21 * k, 0, 0),
         'scythe': (13 * k, 0, -10 * w), 'blade': (0, 0, 14 * w),
         'pumpkin.L': (-8 * k, 0, 10 * w), 'pumpkin.R': (-8 * k, 0, -10 * w),
         'root_loc': (0.01 * w, 0.05 * k, -0.035 * k)}              # knocked back onto his heels
    M.stance(p, RIG, pitch=(-10 * k, -8 * k))
    return _lanterns(p, 0.03 * k, 0.045 * k)


def death(f):                                   # 2 s: jolt, stagger, the knees give, he hangs like cut strings
    j = EASE(f / 8) if f < 8 else max(0.0, 1 - EASE(CL((f - 8) / 14)))
    st = EASE(CL((f - 6) / 16))
    col = EASE(CL((f - 24) / 28))
    tw = S(TAU * f / 7) * max(0.0, 1 - f / 30) * 0.5
    p = {'torso': (-28 * j + 32 * col, 0, 9 * st - 12 * col + 6 * tw),
         'head': (-34 * j + 14 * col, 0, -11 * st + 16 * col),
         'hat': (26 * j - 18 * col, 0, 20 * st + 34 * col),                  # hat stays level and goes askew
         'skirt': (18 * j - 20 * col, 0, -11 * st),
         'arm.L': (24 * j - 34 * col, -30 * j - 22 * col, 0),
         'hand.L': (0, 0, 44 * col),
         'arm.R': (26 * j - 30 * col, 34 * j - 18 * col, 0),
         'scythe': (12 * j + 26 * col, 0, -80 * col),                    # the blade turns flat as his grip goes
         'blade': (0, 0, 26 * col),
         'pumpkin.L': (0, 0, 14 * tw), 'pumpkin.R': (0, 0, -14 * tw),
         'root_loc': (0.02 * st - 0.01 * col, 0.04 * j + 0.03 * col, -0.02 * j - 0.10 * col)}
    M.stance(p, RIG, pitch=(6 * col, 10 * col))
    return _lanterns(p)


def special(f):                                 # 2.4 s: gather, raise overhead, charge, slam
    g = EASE(CL(f / 14))
    up = EASE(CL((f - 14) / 16))
    hold = 1.0 if 30 <= f < 44 else 0.0
    sl = EASE(CL((f - 44) / 10))
    rec = EASE(CL((f - 54) / 18))
    k = up * (1 - sl)                                               # scythe held overhead
    d = sl * (1 - rec)                                              # slammed down
    tr = S(TAU * f / 5) * hold
    spin = 150 * up * (1 - sl)
    p = {'torso': (10 * g - 16 * k + 36 * d - 6 * rec, 0, -8 * k + 4 * tr + 14 * d),
         'head': (8 * g - 26 * k + 34 * d, 0, -6 * k + 3 * tr),
         'hat': (-6 * g + 20 * k - 36 * d, 0, 8 * k + 5 * tr),
         'skirt': (-8 * g + 12 * k - 26 * d, 0, 0),
         'arm.L': (14 * g - 150 * k + 34 * d, -10 * g - 24 * k + 18 * d, 6 * tr),
         'hand.L': (0, 0, -18 * k + 22 * d),
         'arm.R': (16 * g - 60 * k + 40 * d, 12 * g + 34 * k - 10 * d, 0),
         'scythe': (-12 * g - 26 * k + 6 * d, 0, 4 * tr),             # the point bites, the shaft stays clear
         'blade': (0, 0, -20 * k + 26 * d + 6 * tr),
         'pumpkin.L': (4 * tr, 0, spin), 'pumpkin.R': (4 * tr, 0, -spin),
         # sinks to gather, stretches up onto his toes under the raised blade, drops into the slam
         'root_loc': (0, 0.02 * k - 0.07 * d, -0.055 * g * (1 - up) + 0.012 * k - 0.085 * d)}
    M.stance(p, RIG, pitch=(16 * k, 16 * k))
    return _lanterns(p, 0.02 * k, 0.02 * k)


def _half(fn):                                  # a 30 fps clip replayed on the 60 fps clock
    return lambda f: fn(f / 2)


CLIPS = {'Idle': (180, _half(idle)), 'Walk': (60, walk), 'Run': (36, run),
         'TurnL': (44, turn_l), 'TurnR': (44, turn_r),
         'Attack': (72, _half(attack)), 'Attack2': (72, attack2), 'Hit': (48, _half(hit)),
         'Death': (120, _half(death)), 'Special': (144, _half(special))}
MOB['speeds'] = {'Walk': M.studs_per_second(RIG, WALK['stride'], WALK['duty'], 60, STUDS),
                 'Run': M.studs_per_second(RIG, RUN['stride'], RUN['duty'], 36, STUDS)}
PREVIEW = dict(target=(0, -0.10, 1.02), ortho=2.6, pitch=14,
               shots=[('Attack', 28), ('Attack2', 30), ('Walk', 15), ('Run', 9)], loop='Idle')
