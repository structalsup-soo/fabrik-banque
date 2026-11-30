# GLUTTON-09: escaped lab-slime specimen, box rig (copied from the skill's penguin.py / hollow_reaper.py).
# Units: metres, Z up, front = -Y, left = +X. STUDS 4 -> the model stands 11 studs tall.
# Clips are authored at 60 fps (keys land every 2 frames = every 16 ms) and the exported
# HollowReaperData-style module gets Fps = 60 patched in, so playback is real speed with twice the key density.
import math
import motion as M                          # the skill's motion helpers: crawl, soft follow-through
S, TAU = math.sin, math.tau
C_ = math.cos
EASE = lambda u: u * u * (3 - 2 * u)
CL = lambda u: max(0.0, min(1.0, u))

NAME = 'Glutton09'
STUDS = 4.0
FPS = 60

# Acid slime in 4 tones (SL top / SM main / SD side / SX underside), lab steel and grimy ceramic around it,
# two saturated accents only: GL = the exposed core, GR = the containment alarm.
PALETTE = dict(
    SL='6fd43a', SM='4fae28', SD='357a1c', SX='234f12',
    TE='2a3b3f', TL='4a6168', CE='cfd6cf', CD='9aa89a',
    GA='8fb9c2', GD='5d8891', HZ='e8c020', HB='17170f',
    RU='2b2b30', RL='525564', BN='d8cfae', BD='a79a76',
    GL='9cff3a', GR='ff3a2e', EY='0e1206')
GLOW = {'GL', 'GR'}                         # -> Material.Neon in Roblox
NOSTUD = ('EY', 'GA', 'GD', 'BN', 'BD')
HEAD = None

# identity card: what the Bestiaire shows and how the mob fights (zones always face front)
MOB = dict(
    id='glutton', name='GLUTTON-09', accent='#9cff3a', tag='lab slime · 11,8 studs',
    weapon=['armB.H', 'armB.F'],
    hits={'Attack': dict(win=(30, 36), shape='cone', deg=120, note='écrasement de massue'),
          'Attack2': dict(win=(30, 44), shape='line', w=3.5, range=14, note="crachat d'acide"),
          'Special': dict(win=(94, 100), shape='circle', range=7.8, note='évacuation sous pression')},
    # what each clip shows, in a few words
    moves={'Attack': "lève la massue au-dessus de la cuve et l'abat droit devant",
           'Attack2': "se cabre, gonfle et vomit un trait d'acide",
           'Hit': 'toute la masse tremble, le bocal cogne',
           'Death': "la cuve éclate : le bocal saute, retombe derrière et roule ; la masse s'affaisse et s'étale",
           'Special': 'se met sous pression puis évacue tout autour'})
MOB['voice'] = dict(cry='gurgle', matter='slime', step='squelch', weapon='smash', element='poison',
                    attacks={'Attack2': 'spit', 'Special': 'blast'}, rough=0.6,
                    spawn='ooze', death='melt', treat='doubled')   # a wet throat with a second one under it, a mass that slaps the floor
MOB['fx'] = dict(style='slime', death='melt')                     # blobs and bubbles; it ends as a pool

LOBES = ['lobe.A', 'lobe.B', 'lobe.C', 'lobe.D', 'lobe.E']
HOSES = ['hose.A1', 'hose.A2', 'hose.B1', 'hose.B2', 'hose.C1', 'hose.C2', 'hose.D1', 'hose.D2']
DRIPS = ['drip.A', 'drip.B', 'drip.C']

# lobe anchors on the rim of the mound: (bone, x, y, dx, dy)
LOBE_SPEC = [('lobe.A', 0.40, -0.40, 0.52, -0.86), ('lobe.B', 0.00, -0.54, 0.00, -1.00),
             ('lobe.C', -0.40, -0.40, -0.52, -0.86), ('lobe.D', 0.64, 0.10, 0.96, 0.28),
             ('lobe.E', -0.64, 0.10, -0.96, 0.28)]
# severed hoses: (prefix, anchor, first direction, second direction)
HOSE_SPEC = [('hose.A', (0.34, 0.40, 1.54), (0.18, 0.28, -0.22), (0.04, 0.14, -0.34)),
             ('hose.B', (-0.34, 0.40, 1.54), (-0.18, 0.28, -0.22), (-0.04, 0.14, -0.34)),
             ('hose.C', (0.46, 0.14, 1.00), (0.24, 0.18, -0.20), (0.08, 0.12, -0.30)),
             ('hose.D', (-0.46, 0.14, 1.00), (-0.24, 0.18, -0.20), (-0.08, 0.12, -0.30))]
# hanging slime strands: (bone, x, y, z, length)
DRIP_SPEC = [('drip.A', 0.00, -0.30, 2.06, 0.34), ('drip.B', 0.95, -0.30, 0.58, 0.26),
             ('drip.C', -0.30, -0.44, 0.80, 0.26)]

BONES = [('root', (0, 0, 0), (0, 0, 0.30), None),
         ('base', (0, 0, 0.06), (0, 0, 0.42), 'root'),
         ('core', (0, 0, 0.80), (0, 0, 1.68), 'base'),
         ('nucleus', (0, 0, 1.24), (0, -0.20, 1.24), 'core'),
         ('neck', (0, 0, 1.70), (0, 0, 2.04), 'core'),
         ('jar', (0, 0, 2.04), (0, 0, 2.58), 'neck'),
         ('armB.U', (0.44, 0, 1.58), (0.82, -0.08, 1.10), 'core'),
         ('armB.F', (0.82, -0.08, 1.10), (0.97, -0.17, 0.72), 'armB.U'),
         ('armB.H', (0.97, -0.17, 0.72), (1.00, -0.22, 0.40), 'armB.F'),
         ('armT.U', (-0.42, 0, 1.56), (-0.70, -0.06, 1.14), 'core'),
         ('armT.F', (-0.70, -0.06, 1.14), (-0.82, -0.12, 0.80), 'armT.U'),
         ('armT.H', (-0.82, -0.12, 0.80), (-0.88, -0.17, 0.58), 'armT.F')]
for b, x, y, dx, dy in LOBE_SPEC:
    # each tongue hinges at its ROOT, inside the mound and on the floor: lifting it can only raise it
    BONES.append((b, (x - dx * 0.26, y - dy * 0.26, 0.0), (x + dx * 0.3, y + dy * 0.3, 0.0), 'base'))
for pre, a, d1, d2 in HOSE_SPEC:
    BONES.append((pre + '1', a, (a[0] + d1[0], a[1] + d1[1], a[2] + d1[2]), 'core'))
    BONES.append((pre + '2', (a[0] + d1[0], a[1] + d1[1], a[2] + d1[2]),
                  (a[0] + d1[0] + d2[0], a[1] + d1[1] + d2[1], a[2] + d1[2] + d2[2]), pre + '1'))
for b, x, y, z, L in DRIP_SPEC:
    BONES.append((b, (x, y, z), (x, y, z - L), 'jar' if b == 'drip.A' else ('armB.H' if b == 'drip.B' else 'core')))


def build(K):
    span, sym, sides, limb, cyl, ramp = K.span, K.sym, K.sides, K.limb, K.cyl, K.ramp

    # ---------------- slime mound: the thing has no legs, it surges ----------------
    span(-0.62, 0.62, -0.80, 0.80, 0.0, 0.05, 'SX', 'base')                     # dark skirt on the floor
    span(-0.60, 0.60, -0.78, 0.78, 0.05, 0.15, 'SD', 'base')
    span(-0.54, 0.54, -0.70, 0.70, 0.15, 0.25, 'SM', 'base')
    span(-0.46, 0.46, -0.60, 0.60, 0.25, 0.34, 'SM', 'base')
    span(-0.38, 0.38, -0.48, 0.48, 0.34, 0.44, 'SL', 'base')
    span(-0.28, 0.28, -0.36, 0.36, 0.44, 0.56, 'SL', 'base')                    # waist of slime under the tank
    span(-0.22, 0.22, -0.28, 0.28, 0.56, 0.72, 'SM', 'base')
    span(-0.64, -0.46, -0.30, 0.30, 0.05, 0.13, 'SL', 'base')                   # a brighter spill at the front
    span(-0.56, -0.40, -0.14, 0.14, 0.13, 0.20, 'SL', 'base')
    sym(-0.20, 0.30, 0.70, 0.80, 0.05, 0.12, 'SL', 'base')

    # tongues of slime: own bones so they ripple one after another
    for b, x0, y0, dx, dy in LOBE_SPEC:
        for L, w, h, k in ((0.02, 0.17, 0.15, 'SM'), (0.22, 0.13, 0.10, 'SL'), (0.38, 0.085, 0.06, 'SL')):
            cx, cy = x0 + dx * L, y0 + dy * L
            span(cy - w, cy + w, cx - w, cx + w, 0.0, h, k, b)
        span(y0 + dy * 0.50 - 0.05, y0 + dy * 0.50 + 0.05, x0 + dx * 0.50 - 0.05, x0 + dx * 0.50 + 0.05,
             0.0, 0.035, 'SD', b)                                               # thin leading edge

    # ---------------- containment tank: shell burst open at the front ----------------
    span(0.26, 0.42, -0.42, 0.42, 0.84, 1.64, 'GA', 'core')                     # back wall
    span(0.22, 0.26, -0.38, 0.38, 0.84, 1.64, 'GD', 'core')
    sym(-0.42, 0.42, 0.30, 0.42, 0.84, 1.64, 'GA', 'core')                      # side walls: the corners, nothing more
    # the cavity is a SHELL, not a solid block, or it would sit in front of the core and hide it
    span(0.18, 0.30, -0.30, 0.30, 0.86, 1.62, 'EY', 'core')                     # back of the cavity
    sym(-0.34, 0.26, 0.24, 0.30, 0.86, 1.62, 'EY', 'core')                      # its inner flanks
    span(-0.34, 0.22, -0.30, 0.30, 1.50, 1.62, 'EY', 'core')                    # its roof
    span(-0.34, 0.22, -0.30, 0.30, 0.86, 0.97, 'EY', 'core')                    # and its floor
    sym(-0.42, -0.34, 0.24, 0.32, 0.84, 1.64, 'GD', 'core')                     # torn vertical edges of the breach
    sym(-0.30, 0.34, 0.42, 0.46, 1.00, 1.50, 'TE', 'core')                      # steel rib down each flank
    sym(0.10, 0.30, 0.30, 0.42, 1.20, 1.34, 'SM', 'core')                       # slime streaks on the glass
    sym(-0.20, 0.08, 0.30, 0.42, 0.90, 1.00, 'SD', 'core')                      # and grime along the bottom
    for x0, z0, z1 in ((-0.28, 1.46, 1.64), (-0.10, 1.52, 1.64), (0.08, 1.42, 1.64),
                       (-0.24, 0.84, 1.00), (0.02, 0.84, 0.94), (0.16, 0.84, 1.06)):
        span(-0.38, -0.32, x0, x0 + 0.13, z0, z1, 'GA', 'core')                 # jagged glass on the lips only
        span(-0.32, -0.28, x0 + 0.03, x0 + 0.10, z0, z1, 'GD', 'core')
    span(-0.46, 0.46, -0.46, 0.46, 0.74, 0.88, 'TE', 'core')                    # bottom clamp ring
    span(-0.47, 0.47, -0.47, 0.47, 0.74, 0.78, 'TL', 'core')
    span(-0.46, 0.46, -0.46, 0.46, 1.60, 1.74, 'TE', 'core')                    # top clamp ring
    span(-0.47, 0.47, -0.47, 0.47, 1.70, 1.74, 'TL', 'core')
    for i in range(7):                                                          # hazard stripes on the bottom ring
        x0 = -0.42 + i * 0.12
        span(-0.485, -0.47, x0, x0 + 0.06, 0.77, 0.86, 'HZ', 'core')
        span(-0.485, -0.47, x0 + 0.06, x0 + 0.12, 0.77, 0.86, 'HB', 'core')
    span(-0.50, -0.47, -0.17, 0.17, 0.90, 1.00, 'CE', 'core')                   # specimen plate
    span(-0.505, -0.50, -0.14, 0.14, 0.925, 0.945, 'HB', 'core')
    span(-0.505, -0.50, -0.14, 0.02, 0.955, 0.972, 'HB', 'core')
    span(-0.49, -0.47, 0.24, 0.40, 1.66, 1.76, 'TL', 'core')                    # alarm housing
    span(-0.50, -0.49, 0.27, 0.37, 1.685, 1.735, 'GR', 'core')                  # alarm lamp (Neon)
    span(-0.46, 0.46, -0.20, 0.20, 1.74, 1.80, 'TE', 'core')                    # yoke across the top
    sym(-0.20, 0.20, 0.34, 0.46, 1.74, 1.86, 'TL', 'core')                      # shoulder clamps
    sym(-0.22, 0.22, 0.36, 0.44, 1.86, 1.92, 'TE', 'core')
    # slime forcing its way out of the breach and down the glass
    sym(-0.44, -0.30, 0.22, 0.34, 1.00, 1.32, 'SL', 'core')                     # squeezing round the torn edges
    span(-0.44, -0.30, -0.18, 0.18, 0.84, 1.02, 'SM', 'core')                   # pooling on the bottom lip
    span(-0.52, -0.42, -0.12, 0.12, 0.86, 0.98, 'SL', 'core')
    sym(-0.34, 0.20, 0.42, 0.50, 1.00, 1.16, 'SM', 'core')
    span(-0.26, 0.26, -0.30, 0.30, 1.56, 1.66, 'SM', 'core')                    # it bulges over the top ring

    # the exposed core, one flat glow colour, no hot centre
    span(-0.14, 0.14, -0.14, 0.14, 1.06, 1.15, 'GL', 'nucleus')
    span(-0.19, 0.19, -0.19, 0.19, 1.15, 1.33, 'GL', 'nucleus')
    span(-0.14, 0.14, -0.14, 0.14, 1.33, 1.42, 'GL', 'nucleus')
    span(-0.25, 0.25, -0.09, 0.09, 1.17, 1.31, 'GL', 'nucleus')
    span(-0.09, 0.09, -0.25, 0.25, 1.17, 1.31, 'GL', 'nucleus')

    # ---------------- neck of slime ----------------
    span(-0.20, 0.20, -0.22, 0.22, 1.72, 1.92, 'SM', 'neck')
    span(-0.18, 0.18, -0.19, 0.19, 1.92, 2.06, 'SL', 'neck')
    sym(-0.14, 0.14, 0.19, 0.25, 1.78, 1.90, 'SL', 'neck')

    # ---------------- head: slime bulb with the cracked jar still clamped round it ----------------
    span(-0.28, 0.28, -0.26, 0.26, 2.04, 2.30, 'SM', 'jar')
    span(-0.30, 0.30, -0.28, 0.28, 2.30, 2.52, 'SM', 'jar')
    span(-0.26, 0.26, -0.24, 0.24, 2.52, 2.62, 'SL', 'jar')
    span(0.22, 0.30, -0.28, 0.28, 2.14, 2.52, 'GA', 'jar')                      # jar shard still clamped on the back
    sym(-0.20, 0.24, 0.26, 0.30, 2.18, 2.48, 'GA', 'jar')                       # a strip down each side
    sym(-0.30, -0.24, 0.20, 0.30, 2.22, 2.44, 'GD', 'jar')                      # torn front edge
    span(-0.32, 0.32, -0.32, 0.32, 2.60, 2.70, 'TE', 'jar')                     # lid clamp
    span(-0.33, 0.33, -0.33, 0.33, 2.66, 2.70, 'TL', 'jar')
    span(-0.22, 0.22, -0.22, 0.22, 2.70, 2.76, 'TL', 'jar')
    sym(-0.10, 0.10, 0.24, 0.32, 2.56, 2.62, 'TE', 'jar')
    span(-0.34, -0.28, -0.26, 0.26, 2.12, 2.52, 'EY', 'jar')                    # the dark face recess
    span(-0.36, -0.34, -0.24, 0.02, 2.36, 2.425, 'GL', 'jar')                   # a long slit across,
    span(-0.36, -0.34, 0.10, 0.19, 2.33, 2.42, 'GL', 'jar')                     # one small cell set apart,
    span(-0.36, -0.34, -0.13, 0.05, 2.19, 2.235, 'GL', 'jar')                   # and a second slit below
    span(-0.355, -0.33, -0.26, 0.24, 2.44, 2.48, 'TE', 'jar')                   # steel brow over the recess
    span(-0.33, -0.28, -0.26, 0.26, 2.02, 2.13, 'EY', 'jar')                    # the maw
    for i, (w, up, dn) in enumerate(((0.062, 0.085, 0.0), (0.052, 0.045, 0.065), (0.068, 0.095, 0.0),
                                     (0.048, 0.034, 0.072), (0.060, 0.076, 0.0), (0.052, 0.050, 0.058))):
        x0 = -0.245 + i * 0.085
        if up > 0:
            span(-0.345, -0.322, x0, x0 + w, 2.095, 2.095 + up, 'GA', 'jar')     # shards biting down
        if dn > 0:
            span(-0.345, -0.322, x0, x0 + w, 2.02 - dn * 0.3, 2.02 + dn, 'GA', 'jar')   # ... and up

    # ---------------- big arm: the club. Swollen forearm, bone shards through the fist ----------
    limb((0.44, 0.0, 1.60), (0.83, -0.08, 1.12), 0.30, 0.30, 'SM', 'armB.U')
    limb((0.46, 0.0, 1.62), (0.58, -0.02, 1.48), 0.36, 0.36, 'TL', 'armB.U')    # the clamp never came off
    limb((0.82, -0.08, 1.12), (0.98, -0.17, 0.74), 0.42, 0.42, 'SL', 'armB.F')
    limb((0.80, -0.07, 1.16), (0.90, -0.12, 0.96), 0.46, 0.46, 'SM', 'armB.F')  # elbow swelling
    span(-0.42, 0.04, 0.76, 1.22, 0.56, 0.72, 'SM', 'armB.H')                   # wrist end, narrow
    span(-0.52, 0.06, 0.70, 1.30, 0.30, 0.58, 'SM', 'armB.H')                   # knuckle mass, widest
    span(-0.48, 0.02, 0.74, 1.26, 0.14, 0.32, 'SD', 'armB.H')                   # underside, darker
    span(-0.40, -0.02, 0.80, 1.20, 0.06, 0.16, 'SX', 'armB.H')
    span(-0.56, -0.52, 0.76, 1.26, 0.34, 0.56, 'SL', 'armB.H')                  # wet highlight across the knuckles
    for dx, dz, L in ((0.78, 0.40, 0.20), (0.96, 0.50, 0.26), (1.16, 0.36, 0.17)):
        span(-0.56 - L, -0.56, dx, dx + 0.095, dz, dz + 0.095, 'BN', 'armB.H')  # bone shards through the knuckles
        span(-0.56 - L * 0.45, -0.56, dx + 0.02, dx + 0.075, dz + 0.02, dz + 0.075, 'BD', 'armB.H')

    # ---------------- thin arm: atrophied, still wearing the lab glove ----------------
    limb((-0.42, 0.0, 1.58), (-0.71, -0.06, 1.16), 0.15, 0.15, 'SM', 'armT.U')
    limb((-0.44, 0.0, 1.60), (-0.54, -0.02, 1.46), 0.20, 0.20, 'TL', 'armT.U')
    limb((-0.70, -0.06, 1.16), (-0.83, -0.12, 0.82), 0.12, 0.12, 'BN', 'armT.F')
    limb((-0.70, -0.06, 1.16), (-0.76, -0.09, 1.00), 0.165, 0.165, 'SM', 'armT.F')
    limb((-0.80, -0.11, 0.90), (-0.85, -0.15, 0.74), 0.195, 0.195, 'CD', 'armT.H')   # grimy glove cuff
    span(-0.22, -0.12, -0.96, -0.76, 0.84, 0.90, 'HZ', 'armT.H')                # ... with its hazard band
    span(-0.26, -0.08, -0.95, -0.77, 0.56, 0.72, 'CE', 'armT.H')                # withered hand
    for dy, dz in ((-0.30, 0.50), (-0.22, 0.46), (-0.13, 0.49)):                # three claw fingers
        span(dy - 0.055, dy + 0.055, -0.92, -0.80, dz, dz + 0.12, 'BN', 'armT.H')
        span(dy - 0.04, dy + 0.04, -0.90, -0.82, dz - 0.07, dz + 0.01, 'BD', 'armT.H')

    # ---------------- severed hoses, two segments each ----------------
    for pre, a, d1, d2 in HOSE_SPEC:
        m = (a[0] + d1[0], a[1] + d1[1], a[2] + d1[2])
        e = (m[0] + d2[0], m[1] + d2[1], m[2] + d2[2])
        limb(a, m, 0.115, 0.115, 'RU', pre + '1')
        limb(((a[0] + m[0]) / 2, (a[1] + m[1]) / 2, (a[2] + m[2]) / 2), m, 0.135, 0.135, 'RL', pre + '1')
        limb(m, e, 0.10, 0.10, 'RU', pre + '2')
        limb(((m[0] + e[0]) / 2 + d2[0] * 0.2, (m[1] + e[1]) / 2 + d2[1] * 0.2,
              (m[2] + e[2]) / 2 + d2[2] * 0.2), e, 0.125, 0.125, 'TL', pre + '2')   # torn coupling
        limb((e[0] - d2[0] * 0.12, e[1] - d2[1] * 0.12, e[2] - d2[2] * 0.12), e, 0.075, 0.075, 'SL', pre + '2')

    # ---------------- hanging slime strands ----------------
    for b, x, y, z, L in DRIP_SPEC:
        span(y - 0.055, y + 0.055, x - 0.055, x + 0.055, z - L * 0.45, z, 'SM', b)
        span(y - 0.04, y + 0.04, x - 0.04, x + 0.04, z - L * 0.8, z - L * 0.4, 'SL', b)
        span(y - 0.055, y + 0.055, x - 0.055, x + 0.055, z - L, z - L * 0.75, 'SL', b)

    # ================= detail pass: eight specimens came before it =================
    # tank hardware: rivets on the top ring, a gauge in the red, pipes and a valve down the back
    for x0 in (-0.40, -0.24, -0.08, 0.08):
        span(-0.485, -0.47, x0, x0 + 0.04, 1.645, 1.685, 'CE', 'core')
    for y0 in (-0.36, -0.12, 0.12, 0.34):
        sym(y0, y0 + 0.04, 0.47, 0.485, 1.645, 1.685, 'CE', 'core')
    span(-0.10, 0.06, -0.50, -0.46, 1.10, 1.26, 'TL', 'core')                   # pressure gauge, right flank
    span(-0.08, 0.04, -0.512, -0.50, 1.12, 1.24, 'CE', 'core')
    span(-0.03, -0.012, -0.518, -0.512, 1.17, 1.225, 'HB', 'core')              # the needle
    span(0.01, 0.04, -0.518, -0.512, 1.20, 1.24, 'GR', 'core')                  # pinned in the red
    cyl((0.20, 0.47, 0.90), (0.20, 0.47, 1.58), 0.045, 'TL', 'core')            # feed pipes down the back
    cyl((-0.22, 0.47, 0.90), (-0.22, 0.47, 1.30), 0.045, 'TL', 'core')
    cyl((-0.22, 0.47, 1.30), (-0.36, 0.47, 1.30), 0.045, 'TL', 'core')
    span(0.42, 0.50, 0.14, 0.26, 1.16, 1.24, 'TE', 'core')                      # pipe bracket
    span(0.42, 0.47, -0.06, 0.06, 1.36, 1.48, 'TE', 'core')                     # valve body
    span(0.47, 0.50, -0.11, 0.11, 1.405, 1.435, 'HZ', 'core')                   # its handwheel
    span(0.47, 0.50, -0.015, 0.015, 1.31, 1.53, 'HZ', 'core')
    for x0, x1, z0, z1 in ((0.02, 0.12, 1.17, 1.20), (0.02, 0.12, 1.02, 1.05), (0.095, 0.12, 1.02, 1.20),
                           (0.02, 0.045, 1.02, 1.20),                                       # 0
                           (-0.12, -0.02, 1.17, 1.20), (-0.12, -0.02, 1.095, 1.125), (-0.12, -0.02, 1.02, 1.05),
                           (-0.12, -0.095, 1.02, 1.20), (-0.045, -0.02, 1.11, 1.20)):       # 9
        span(0.42, 0.428, x0, x1, z0, z1, 'HB', 'core')                         # "09" stencilled on the back glass
    limb((0.12, 0.40, 1.80), (0.16, 0.50, 1.62), 0.05, 0.05, 'RU', 'core')      # cut cables off the yoke
    limb((-0.08, 0.40, 1.80), (-0.10, 0.52, 1.56), 0.045, 0.045, 'RU', 'core')
    limb((-0.10, 0.52, 1.56), (-0.10, 0.53, 1.50), 0.03, 0.03, 'HZ', 'core')    # a bare end
    for pre, a, d1, _d2 in HOSE_SPEC:                                           # a steel band where each hose leaves
        limb(a, (a[0] + d1[0] * 0.22, a[1] + d1[1] * 0.22, a[2] + d1[2] * 0.22), 0.155, 0.155, 'TL', pre + '1')

    # what the mound has swallowed and not finished
    span(-0.58, -0.42, -0.72, -0.56, 0.12, 0.27, 'BN', 'base')                  # a skull, half sunk
    span(-0.61, -0.52, -0.70, -0.58, 0.10, 0.16, 'BD', 'base')                  # its jaw
    span(-0.586, -0.58, -0.705, -0.665, 0.185, 0.235, 'EY', 'base')
    span(-0.586, -0.58, -0.615, -0.575, 0.185, 0.235, 'EY', 'base')
    limb((0.50, 0.40, 0.14), (0.72, 0.54, 0.34), 0.055, 0.055, 'BN', 'base')    # a long bone standing out of it
    span(0.50, 0.59, 0.68, 0.77, 0.31, 0.39, 'BD', 'base')                      # its knuckle end
    span(0.30, 0.335, -0.22, -0.10, 0.34, 0.52, 'GA', 'base')                   # tank glass it carried off
    span(0.26, 0.30, -0.06, 0.02, 0.34, 0.45, 'GD', 'base')
    span(-0.10, 0.08, 0.70, 0.735, 0.13, 0.33, 'HZ', 'base')                    # a floor sign it rolled over
    span(-0.06, 0.04, 0.735, 0.742, 0.18, 0.28, 'HB', 'base')
    for bx, by, bz in ((0.64, 0.02, 0.25), (-0.62, 0.22, 0.25), (0.30, -0.50, 0.25), (-0.20, 0.50, 0.25),
                       (0.54, 0.30, 0.34), (-0.34, -0.40, 0.34), (0.42, -0.10, 0.44)):
        span(by - 0.03, by + 0.03, bx - 0.03, bx + 0.03, bz, bz + 0.05, 'SL', 'base')   # bubbles
    for i, (b, x0, y0, dx, dy) in enumerate(LOBE_SPEC):                         # and one riding each tongue
        cx, cy = x0 + dx * (0.04 + 0.05 * (i % 2)), y0 + dy * (0.04 + 0.05 * (i % 2))
        span(cy - 0.035, cy + 0.035, cx - 0.035, cx + 0.035, 0.15, 0.19, 'SL', b)

    # the club arm: the restraint it tore loose with, bone growing where there should be none
    limb((0.865, -0.105, 1.01), (0.89, -0.12, 0.95), 0.47, 0.47, 'TE', 'armB.F')
    span(-0.375, -0.35, 0.83, 0.93, 0.94, 1.02, 'TL', 'armB.F')                 # its buckle
    limb((0.84, 0.06, 1.14), (0.96, 0.20, 1.30), 0.075, 0.075, 'BN', 'armB.F')  # out of the elbow
    limb((0.96, 0.20, 1.30), (1.01, 0.26, 1.37), 0.045, 0.045, 'BD', 'armB.F')
    limb((1.02, -0.02, 0.98), (1.20, 0.06, 1.08), 0.065, 0.065, 'BN', 'armB.F')
    limb((0.52, -0.15, 1.50), (0.74, -0.21, 1.22), 0.05, 0.05, 'SD', 'armB.U')  # veins standing out of the upper arm
    limb((0.60, 0.12, 1.44), (0.78, 0.08, 1.20), 0.05, 0.05, 'SD', 'armB.U')
    span(-0.50, -0.02, 0.68, 1.32, 0.585, 0.615, 'SD', 'armB.H')                # the crease where the fist begins

    # the dead arm: a rag of lab coat, and a syringe nobody took out
    limb((-0.55, -0.02, 1.44), (-0.63, -0.045, 1.30), 0.19, 0.19, 'CE', 'armT.U')
    limb((-0.63, -0.045, 1.30), (-0.66, -0.05, 1.25), 0.17, 0.17, 'CD', 'armT.U')
    cyl((-0.78, -0.10, 1.00), (-0.96, -0.18, 1.08), 0.03, 'GA', 'armT.F')
    cyl((-0.84, -0.127, 1.027), (-0.93, -0.167, 1.067), 0.036, 'GL', 'armT.F')  # still full
    cyl((-0.96, -0.18, 1.08), (-1.00, -0.198, 1.098), 0.05, 'TL', 'armT.F')     # plunger

    # the jar: lid bolts, the feed line torn off short, its label, drool
    for bx, by in ((0.27, 0.27), (-0.27, 0.27), (0.27, -0.27), (-0.27, -0.27)):
        span(by - 0.03, by + 0.03, bx - 0.03, bx + 0.03, 2.70, 2.735, 'CE', 'jar')
    cyl((0.10, 0.08, 2.76), (0.10, 0.08, 2.90), 0.05, 'RU', 'jar')
    cyl((0.10, 0.08, 2.88), (0.10, 0.08, 2.915), 0.062, 'TL', 'jar')
    span(0.03, 0.13, 0.05, 0.15, 2.915, 2.95, 'SL', 'jar')                      # still oozing
    span(0.30, 0.306, -0.14, 0.14, 2.24, 2.40, 'CE', 'jar')                     # label on the back shard
    span(0.306, 0.312, -0.10, 0.10, 2.345, 2.365, 'HB', 'jar')
    span(0.306, 0.312, -0.02, 0.10, 2.295, 2.315, 'HB', 'jar')
    span(0.306, 0.312, -0.11, -0.06, 2.26, 2.31, 'HZ', 'jar')
    span(-0.35, -0.33, 0.19, 0.245, 1.94, 2.05, 'SL', 'jar')                    # drool at the corners of the maw
    span(-0.35, -0.33, -0.25, -0.20, 1.98, 2.05, 'SM', 'jar')
    span(-0.235, -0.20, -0.06, 0.02, 1.80, 1.96, 'SL', 'neck')                  # a run of slime down the throat
    sym(0.02, 0.10, 0.22, 0.262, 1.94, 2.00, 'TE', 'neck')                      # the collar it burst


# ---- clips at 60 fps: fn(frame) -> {bone: (rx, ry, rz) world-axis degrees}; rx+ = forward/down ----

LOBE_DIR = {b: (dx / math.hypot(dx, dy), dy / math.hypot(dx, dy)) for b, _x, _y, dx, dy in LOBE_SPEC}


def _lift(b, deg):
    """raise one tongue of slime off the floor by `deg` degrees, about its own root; never below the floor"""
    dx, dy = LOBE_DIR[b]
    deg = max(0.0, deg)
    return deg * dy, -deg * dx


def _lobes(f, period, amp, lift=0.0, splay=0.0):
    out = {}
    for i, b in enumerate(LOBES):
        ph = TAU * f / period + i * 0.86
        rx, ry = _lift(b, amp * (0.5 + 0.5 * S(ph)) + lift)
        out[b] = (rx, ry, splay * (1 if i % 2 else -1) + 5 * S(ph + 0.4))
    return out


def _hoses(f, period, amp, drag=0.0):
    out = {}
    for i, b in enumerate(HOSES):
        tip = b.endswith('2')
        ph = TAU * f / period + i * 0.72
        k = 1.5 if tip else 1.0
        out[b] = (amp * k * S(ph) + drag * k, amp * 0.6 * k * S(ph + 1.1), amp * k * S(ph + 0.6))
    return out


def _drips(f, period, amp):
    return {b: (amp * S(TAU * f / period + i * 1.3), 0, amp * 0.7 * S(TAU * f / period + i * 0.8))
            for i, b in enumerate(DRIPS)}


def idle(f):                                    # 180 f = 3 s: the mass breathes, the core drifts, hoses sway
    ph = TAU * f / 180
    s = S(ph)
    p = {'base': (1.2 * s, 0, 2 * S(ph + 0.5)),
         'core': (2.0 + 1.8 * s, 0, 2.5 * S(ph + 0.9)),
         'nucleus': (8 * S(ph + 0.3), 14 * S(ph + 2.1), 10 * s),
         'neck': (-2.5 * S(ph + 0.7), 0, 4 * S(ph + 1.2)),
         'jar': (-3.0 * S(ph + 1.1), 0, 6 * S(TAU * f / 360)),
         'armB.U': (-3 * s, -5 - 3 * s, 0), 'armB.F': (5 + 4 * s, 0, 0), 'armB.H': (3 * S(ph + 0.8), 0, 0),
         'armT.U': (4 * S(ph + 0.4), 7 + 3 * s, 0), 'armT.F': (-8 - 5 * s, 0, 0),
         'armT.H': (6 * S(ph + 1.0), 0, 0)}
    p.update(_lobes(f, 180, 7.0))
    p.update(_hoses(f, 180, 9.0, drag=6.0))         # periods that divide the clip: the loop closes
    p.update(_drips(f, 90, 11.0))
    return p


# ---- locomotion: it has no legs. Its foot grips and the body rides back with the ground; then the
# foot lets go and the whole mass surges. Everything above the foot is soft: it is left behind, catches
# up, overshoots and settles — worked out by M.follow from how the foot really accelerates.
MOVE = dict(reach=0.20, duty=0.60)              # metres it surges past centre, share of the cycle it grips
CHARGE = dict(reach=0.28, duty=0.50)


def _soft(period, reach, duty, scale):
    """one loop of what each soft part does, computed once"""
    path = [M.crawl(i / period, reach, duty)[0] for i in range(period)]
    return dict(n=period, reach=reach, duty=duty,
                core=M.follow(path, 1.5, 0.30, peak=9 * scale),      # the tank: heavy, slow
                neck=M.follow(path, 2.1, 0.22, peak=11 * scale),
                jar=M.follow(path, 2.7, 0.18, peak=13 * scale),      # the head whips last
                club=M.follow(path, 1.1, 0.20, peak=15 * scale),     # the club arm swings like a weight
                thin=M.follow(path, 2.3, 0.12, peak=20 * scale),     # the dead arm flaps
                hose=M.follow(path, 1.8, 0.15, peak=22 * scale),
                drip=M.follow(path, 2.6, 0.10, peak=24 * scale),
                slosh=M.follow(path, 1.3, 0.08, peak=26 * scale))    # the core, loose in its fluid


SOFT_MOVE = _soft(72, scale=1.0, **MOVE)
SOFT_CHARGE = _soft(40, scale=1.35, **CHARGE)


def _crawl(f, K, lean, sway, reachup, club_out):
    n = K['n']
    i = int(round(f)) % n
    ph = i / n
    y, u, _q = M.crawl(ph, K['reach'], K['duty'])
    a = TAU * ph
    go = S(math.pi * u) if u is not None else 0.0                   # 0..1..0 through the surge
    gather = M.bump(ph, K['duty'] - 0.07, 0.15)                     # it draws itself up before letting go
    p = {'root_loc': (0, y, 0),
         'root': (0, 0, 1.5 * sway * S(a)),
         'core': (lean - 4 * gather - K['core'][i], 0, sway * S(a + 0.5)),
         'neck': (-0.4 * lean + 5 * gather - K['neck'][i], 0, -1.6 * sway * S(a - 0.4)),
         'jar': (-0.3 * lean - K['jar'][i], 0, 2.2 * sway * S(a - 1.1)),
         'nucleus': (K['slosh'][i], 0.6 * K['slosh'][(i + n // 4) % n], 18 * S(a)),
         'armB.U': (K['club'][i], -club_out - 5 * go, 0),             # the club is carried clear of the floor
         'armB.F': (8 + 0.7 * K['club'][(i - 3) % n], 0, 0),
         'armB.H': (0.5 * K['club'][(i - 6) % n], 0, 0),
         'armT.U': (K['thin'][i], 9 + 6 * go, 0),
         'armT.F': (-12 + 0.8 * K['thin'][(i - 3) % n], 0, 0),
         'armT.H': (0.9 * K['thin'][(i - 6) % n], 0, 0)}
    # tongues: the front three are thrown forward at the end of the surge and slap down to grip;
    # the two at the sides are dragged, then flick round
    front = reachup * M.bump(ph, 0.93, 0.15)
    side = 0.6 * reachup * M.bump(ph, K['duty'] + 0.12, 0.16)
    for j, b in enumerate(LOBES):
        fr = b in ('lobe.A', 'lobe.B', 'lobe.C')
        rx, ry = _lift(b, (front if fr else side) + 2.5 * (1 + S(a * 2 + j)))
        sgn = 1 if LOBE_DIR[b][0] > 0 else -1
        sweep = 0.0 if b == 'lobe.B' else sgn * (10 if fr else 16) * (go - 0.4 * gather)
        p[b] = (rx, ry, sweep + 3 * S(a + j * 0.9))
    for j, b in enumerate(HOSES):
        tip = b.endswith('2')
        k = 1.5 if tip else 1.0
        d = K['hose'][(i - (4 if tip else 0) - j) % n]
        p[b] = (k * d + 5 * k, 0.3 * k * d * (1 if j % 4 < 2 else -1), 4 * k * S(a + j * 0.72))
    for j, b in enumerate(DRIPS):
        p[b] = (K['drip'][(i - 2 * j) % n], 0, 5 * S(a + j * 1.3))
    return p


def move(f):                                    # 72 f = 1.2 s: grips, gathers, surges; the body arrives late
    return _crawl(f, SOFT_MOVE, lean=5.0, sway=2.5, reachup=20.0, club_out=8.0)


def charge(f):                                  # 40 f = 0.67 s: the same thing thrown forward, flat out
    return _crawl(f, SOFT_CHARGE, lean=17.0, sway=3.5, reachup=28.0, club_out=20.0)


def _turn(f, sgn):                              # 48 f = 0.8 s: pivots on the mound, body counter-leans
    u = EASE(CL(f / 48))
    w = S(TAU * f / 48)
    p = {'root': (0, 0, sgn * 46 * u),
         'base': (3, 0, -sgn * 14 * (1 - u) + sgn * 6 * w),
         'core': (4, sgn * 5 * w, -sgn * 18 * (1 - u)),
         'nucleus': (0, 0, sgn * 30 * w),
         'neck': (-3, -sgn * 6 * w, sgn * 10 * (1 - u)),
         'jar': (-4, 0, sgn * 22 * (1 - u)),
         'armB.U': (6 * w - 6, -16, -sgn * 16 * w), 'armB.F': (10, 0, 0), 'armB.H': (0, 0, sgn * 10 * w),   # the club is carried clear of the floor
         'armT.U': (-6 * w, 8, sgn * 14 * w), 'armT.F': (-12, 0, 0), 'armT.H': (0, 0, 0)}
    p.update(_lobes(f, 48, 16.0, splay=sgn * 10.0))
    p.update(_hoses(f, 48, 18.0, drag=sgn * 8.0))
    p.update(_drips(f, 48, 16.0))
    return p


def turn_l(f):
    return _turn(f, 1)


def turn_r(f):
    return _turn(f, -1)


def attack(f):                                  # 80 f = 1.33 s: the club goes up, then comes down
    if f < 26:
        a, b = EASE(f / 26), 0.0
    elif f < 38:
        t = EASE((f - 26) / 12); a, b = 1 - t, t
    else:
        a, b = 0.0, 1 - EASE(CL((f - 38) / 42))
    p = {'base': (-6 * a + 14 * b, 0, 0),
         'core': (-16 * a + 34 * b, 0, 10 * a - 14 * b),
         'nucleus': (-20 * a + 40 * b, 0, 60 * b),
         'neck': (8 * a - 16 * b, 0, -6 * a + 8 * b),
         'jar': (10 * a - 26 * b, 0, -8 * a + 10 * b),
         'armB.U': (-128 * a + 54 * b, -18 * a + 10 * b, -14 * a + 18 * b),
         'armB.F': (-36 * a + 62 * b, 0, 0),
         'armB.H': (-22 * a + 30 * b, 0, 0),
         'armT.U': (18 * a - 24 * b, 22 * a - 8 * b, 0), 'armT.F': (-26 * a + 10 * b, 0, 0),
         'armT.H': (14 * a - 18 * b, 0, 0)}
    p.update(_lobes(f, 80, 10.0, lift=-8 * a + 18 * b, splay=14 * b))
    p.update(_hoses(f, 60, 14.0, drag=-26 * a + 34 * b))
    p.update(_drips(f, 60, 14.0 + 22 * b))
    return p


def attack2(f):                                 # 80 f = 1.33 s: it rears, swells, and heaves a line of acid
    a = EASE(CL(f / 26)) * (1 - EASE(CL((f - 26) / 6)))             # rears back, maw to the ceiling
    b = EASE(CL((f - 26) / 6)) * (1 - EASE(CL((f - 46) / 34)))      # the heave
    live = 1.0 if 30 <= f <= 44 else 0.0
    sh = S(TAU * f / 5) * live                                      # it shakes as it empties
    p = {'core': (-12 * a + 15 * b + 1.5 * sh, 0, 0),
         'nucleus': (0, 80 * a + 220 * b, 30 * a),
         'neck': (-14 * a + 12 * b, 0, 2 * sh),
         'jar': (-24 * a + 13 * b + 3 * sh, 0, 0),
         'armB.U': (-14 * a + 30 * b, -8 * a - 18 * b, 0),          # both arms are thrown back and wide
         'armB.F': (20 * a - 6 * b, 0, 0), 'armB.H': (10 * a + 12 * b, 0, 0),
         'armT.U': (-10 * a + 34 * b, 10 * a + 24 * b, 0),
         'armT.F': (-20 * a + 8 * b, 0, 0), 'armT.H': (16 * b + 6 * sh, 0, 0),
         'root_loc': (0, 0.05 * a - 0.07 * b, 0)}
    p.update(_lobes(f, 80, 6.0 + 8 * live, lift=10 * a, splay=14 * b))
    p.update(_hoses(f, 50, 12.0 + 14 * live, drag=-22 * a + 36 * b))
    p.update(_drips(f, 40, 14.0 + 26 * b))
    return p


def hit(f):                                     # 48 f = 0.8 s: the whole mass shudders, the jar rattles
    k = EASE(f / 8) if f < 8 else max(0.0, 1 - EASE((f - 8) / 40))
    w = S(TAU * f / 14) * max(0.0, 1 - f / 48)
    p = {'base': (-10 * k, 0, 8 * w),
         'core': (-24 * k, 0, 12 * w),
         'nucleus': (0, 40 * w, -50 * w),
         'neck': (-16 * k, 0, -14 * w),
         'jar': (-22 * k, 0, 20 * w),
         'armB.U': (16 * k, -22 * k, 0), 'armB.F': (24 * k, 0, 0), 'armB.H': (-18 * k, 0, 14 * w),
         'armT.U': (20 * k, 26 * k, 0), 'armT.F': (-20 * k, 0, 0), 'armT.H': (-16 * k, 0, 0)}
    p.update(_lobes(f, 24, 22.0, lift=-16 * k, splay=20 * k))
    p.update(_hoses(f, 20, 30.0, drag=22 * k))
    p.update(_drips(f, 20, 30.0))
    return p


JAR_Z = 2.04                                    # the height of the jar's bone at rest


def death(f):                                   # 140 f = 2.33 s: the tank bursts — the jar is blown off, the mass slumps and spreads
    j = EASE(f / 12) if f < 12 else max(0.0, 1 - EASE(CL((f - 12) / 20)))     # the blow that cracks it
    sw = EASE(CL((f - 14) / 22)) * (1 - EASE(CL((f - 36) / 4)))                # pressure builds, shaking — and is gone
    shake = S(TAU * f / 5) * sw
    slump = EASE(CL((f - 40) / 50))                                            # the tank sinks into the mound
    out = EASE(CL((f - 40) / 14))                                              # the slime is thrown outward
    still = 1 - EASE(CL((f - 80) / 40))                                        # what is loose runs down to nothing
    cz = -0.40 * slump
    # The jar leaves the neck at f 40: up and back for 0.8 s, lands behind the mound, rolls and stops.
    # Nothing above it turns after f 40, so its `_loc` is in plain world axes: say where it should be
    # in the world, then take away what its parents already do.
    t = CL((f - 40) / 48.0) * 0.8
    roll = EASE(CL((f - 88) / 30))
    wz = JAR_Z + 1.79 * t - 4.9 * t * t                                        # ends 0.34 m up, lying on its side
    bounce = 0.07 * abs(S(TAU * (f - 88) / 20)) * (1 - roll) if f > 88 else 0.0
    p = {'base': (0, 0, 3 * shake),
         'core': (-12 * j + 5 * sw, 0, 5 * shake),
         'core_loc': (0, 0.06 * slump, cz),
         'nucleus': (0, 220 * EASE(CL((f - 40) / 70)), -70 * slump),          # spins down and goes dark
         'neck': (-10 * j - 8 * sw, 0, 0),
         'jar': (-28 * j - 450 * (t / 0.8), 0, 12 * shake + 150 * roll),     # a turn and a quarter: it lands on its side
         'jar_loc': (0.10 * (t / 0.8), 1.55 * (t / 0.8) + 0.35 * roll, wz - JAR_Z - cz + bounce),
         'armB.U': (22 * j - 6 * slump, -26 * j - 32 * slump, 0),              # the club comes to rest on the floor beside it
         'armB.F': (26 * j, 0, 0), 'armB.H': (-20 * j + 20 * slump, 0, 0),
         'armT.U': (26 * j - 6 * slump, 30 * j + 4 * slump, 0),                 # the other arm just hangs
         'armT.F': (-30 * j + 8 * slump, 0, 0), 'armT.H': (-18 * j + 10 * slump, 0, 0)}
    for i, b in enumerate(LOBES):                                             # each tongue slides out and lies flat
        dx, dy = LOBE_DIR[b]
        ph = TAU * f / 46 + i * 0.86
        rx, ry = _lift(b, (10.0 * (0.5 + 0.5 * S(ph)) + 14 * sw) * still * (1 - out))
        p[b] = (rx, ry, 26 * out * (1 if i % 2 else -1) + 5 * S(ph + 0.4) * still)
        p[b + '_loc'] = (0.36 * out * dx, 0.36 * out * dy, 0)
    p.update(_hoses(f, 30, 26.0 * still, drag=30 * j + 38 * slump))
    p.update(_drips(f, 30, (24.0 + 20 * sw) * still))
    return p


def special(f):                                 # 160 f = 2.67 s: it pressurises, then vents
    g = EASE(CL(f / 36))                                            # draws itself in
    sw = EASE(CL((f - 36) / 40))                                    # swells
    hold = 1.0 if 76 <= f < 96 else 0.0
    burst = EASE(CL((f - 96) / 14))
    rec = EASE(CL((f - 110) / 50))
    pk = sw * (1 - burst)                                           # peak of the swell
    bl = burst * (1 - rec)                                          # the vent itself
    tr = S(TAU * f / 6) * hold
    p = {'base': (10 * g - 16 * pk + 22 * bl, 0, 4 * tr),
         'core': (14 * g - 30 * pk + 40 * bl, 0, 3 * tr),
         'nucleus': (0, 60 * pk + 300 * bl, 40 * pk * S(TAU * f / 20)),
         'neck': (-10 * g + 26 * pk - 34 * bl, 0, 5 * tr),
         'jar': (-14 * g + 40 * pk - 52 * bl, 0, 6 * tr),
         'armB.U': (16 * g - 46 * pk + 30 * bl, -10 * g - 26 * pk + 20 * bl, 4 * tr),
         'armB.F': (22 * g - 30 * pk + 44 * bl, 0, 0),
         'armB.H': (14 * g - 26 * pk + 36 * bl, 0, 0),
         'armT.U': (18 * g - 40 * pk + 26 * bl, 12 * g + 30 * pk - 18 * bl, 0),
         'armT.F': (-24 * g + 18 * pk - 30 * bl, 0, 0),
         'armT.H': (12 * g - 20 * pk + 28 * bl, 0, 0)}
    p.update(_lobes(f, 46, 8.0 + 10 * hold, lift=26 * g - 10 * pk - 50 * bl, splay=-18 * pk + 46 * bl))
    p.update(_hoses(f, 26, 10.0 + 16 * hold, drag=-34 * pk + 70 * bl))
    p.update(_drips(f, 26, 12.0 + 40 * bl))
    return p


def _flat(fn):
    """The mound never leaves the floor: what a clip tilts it by goes into the tank above it instead."""
    def clip(f):
        p = fn(f)
        b, c = p.get('base', (0, 0, 0)), p.get('core', (0, 0, 0))
        p['base'] = (0.0, 0.0, b[2])
        p['core'] = (c[0] + b[0], c[1] + b[1], c[2])
        return p
    return clip


MOB['speeds'] = {'Move': M.crawl_studs_per_second(MOVE['reach'], MOVE['duty'], 72, STUDS),
                 'Charge': M.crawl_studs_per_second(CHARGE['reach'], CHARGE['duty'], 40, STUDS)}
CLIPS = {'Idle': (180, _flat(idle)), 'Move': (72, move), 'Charge': (40, charge),
         'TurnL': (48, _flat(turn_l)), 'TurnR': (48, _flat(turn_r)),
         'Attack': (80, _flat(attack)), 'Attack2': (80, attack2), 'Hit': (48, _flat(hit)),
         'Death': (140, _flat(death)), 'Special': (160, _flat(special))}
PREVIEW = dict(target=(0, -0.10, 1.26), ortho=3.5, pitch=14,
               shots=[('Attack', 30), ('Special', 86), ('Death', 96), ('Charge', 10)], loop='Move')
