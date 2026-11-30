# Dagues d'assassin : a pair of common, worn daggers — raw iron, wood and old leather, no ornament.
# A weapon, not a creature: nobody holds them, they hang in the air as if in two unseen hands.
# Units: metres, Z up, front = -Y, the weapon's left = +X. STUDS 4 -> each dagger about 3.6 studs long.
import math
S, C_, TAU = math.sin, math.cos, math.tau
EASE = lambda u: u * u * (3 - 2 * u)
CL = lambda u: max(0.0, min(1.0, u))
JELLY = lambda t, freq, damp: math.exp(-damp * max(t, 0.0)) * S(TAU * freq * max(t, 0.0))

NAME = 'DaguesAssassin'
STUDS = 4.0
FPS = 60

# Raw iron in four tones (IL the honed edge / IR the flat / ID spine and shade / IK nicks and pits), rust,
# a wooden grip under old leather (right) or a strip of cloth (left), and one thread of green light in
# the groove of each blade: the COMMON glow.
PALETTE = dict(
    IL='b4babc', IR='7f868b', ID='565c62', IK='2f3337',
    RU='8a4a2a', RD='63351f',
    WD='6a4a2e', WK='46301f',
    LE='5b4636', LD='3a2c22', LL='80664c',
    CO='8d7c5e', CD='5f533f',
    GL='0db33a')
GLOW = {'GL'}
NOSTUD = ('IL', 'IR', 'ID', 'IK', 'GL')

MOB = dict(
    id='dagues_assassin', name="Dagues d'assassin", accent='#0db33a',
    tag='arme · commune · deux dagues de 3,6 studs', kind='arme',
    weapon=['dague.R', 'dague.L'],
    lights=['GL'],
    hits={},
    moves={})
MOB['voice'] = dict(cry='none', matter='metal', step='hover', weapon='slash', attacks={'Attack2': 'stab'},
                    pitch=1.25, rough=0.2,
                    spawn='gust', death='fall', treat='strident')   # no throat: thin steel that whistles in and rings out
MOB['fx'] = dict(style='spark', spawn='gust', death='soul')         # iron sparks; when they drop, the green thread leaves the blades

CX = 0.26                 # each dagger stands this far from the middle
GRIP = 0.74               # the height of the middle of the grip: where the unseen hand closes
BONES = [('root', (0, 0, 0), (0, 0, 0.3), None)]
for _s, _n in ((-1, 'R'), (1, 'L')):
    BONES += [('dague.' + _n, (_s * CX, 0, GRIP), (_s * CX, 0, 1.3), 'root'),
              ('cordA.' + _n, (_s * CX, 0, 0.535), (_s * CX, 0, 0.43), 'dague.' + _n),
              ('cordB.' + _n, (_s * CX, 0, 0.43), (_s * CX, 0, 0.31), 'cordA.' + _n)]


def build(K):
    for s, n in ((-1, 'R'), (1, 'L')):
        bone = 'dague.' + n
        cx = s * CX

        def b(x0, x1, y0, y1, z0, z1, key, bn=None):
            # x is counted from the dagger's own axis toward its EDGE (the outer side)
            K.span(y0, y1, cx + s * x0, cx + s * x1, z0, z1, key, bn or bone)

        # ---- pommel: a lump of iron, hammered square, with the hole the cord runs through
        b(-0.038, 0.038, -0.036, 0.036, 0.555, 0.62, 'ID')
        b(-0.027, 0.027, -0.027, 0.027, 0.535, 0.555, 'IK')
        b(-0.044, 0.044, -0.022, 0.022, 0.572, 0.602, 'IR')
        b(-0.022, 0.022, -0.042, 0.042, 0.572, 0.602, 'IR')
        b(-0.010, 0.010, -0.048, 0.048, 0.580, 0.594, 'IK')          # the peened end of the tang
        # ---- grip: wood, seen between the wraps
        b(-0.024, 0.024, -0.027, 0.027, 0.62, 0.86, 'WD')
        b(-0.027, -0.013, -0.030, 0.030, 0.62, 0.86, 'WK')           # the dark, hand-polished side
        wrap = ('LE', 'LD', 'LE', 'LD', 'LE') if n == 'R' else ('CO', 'CD', 'CO', 'CO', 'CD')
        for i, key in enumerate(wrap):
            z = 0.632 + i * 0.045
            w = 0.031 + (0.003 if i % 2 else 0.0)
            b(-w, w, -w - 0.004, w + 0.004, z, z + 0.033, key)
            b(-w - 0.006, -w + 0.004, -0.012, 0.012, z + 0.008, z + 0.025, 'LD' if n == 'R' else 'CD')   # the lap of the wrap
        if n == 'R':
            b(0.026, 0.052, -0.010, 0.006, 0.700, 0.716, 'LL')       # a tongue of leather that came loose
            b(0.044, 0.058, -0.008, 0.004, 0.686, 0.704, 'LL')
            b(-0.012, 0.012, -0.046, -0.034, 0.760, 0.784, 'IK')     # one nail holds the wrap
        else:
            b(0.028, 0.050, -0.006, 0.010, 0.826, 0.840, 'CO')       # the knot of the cloth and its two ends
            b(0.040, 0.064, -0.004, 0.008, 0.800, 0.828, 'CO')
            b(0.046, 0.060, 0.004, 0.016, 0.776, 0.806, 'CD')
        # ---- guard: a short bar, its ends beaten down toward the hand
        b(-0.110, 0.110, -0.034, 0.034, 0.860, 0.900, 'IR')
        b(-0.110, 0.110, -0.026, 0.026, 0.900, 0.912, 'IL')
        b(0.098, 0.130, -0.030, 0.030, 0.836, 0.886, 'ID')
        b(-0.130, -0.098, -0.030, 0.030, 0.836, 0.886, 'ID')
        b(0.112, 0.136, -0.022, 0.022, 0.822, 0.846, 'IK')
        b(-0.136, -0.112, -0.022, 0.022, 0.822, 0.846, 'IK')
        b(-0.014, 0.014, -0.046, 0.046, 0.868, 0.892, 'ID')          # the rivet through the tang, both faces
        b(0.050, 0.066, -0.044, -0.030, 0.872, 0.890, 'RU')          # rust in the corner of the guard
        b(-0.074, -0.058, 0.030, 0.044, 0.866, 0.884, 'RD')
        # ---- ricasso
        b(-0.040, 0.040, -0.021, 0.021, 0.912, 0.946, 'ID')
        # ---- blade: straight spine on the inner side, one edge on the outer side, in tapering runs
        runs = [(0.946, 1.080, 0.046), (1.080, 1.200, 0.040), (1.200, 1.300, 0.028),
                (1.300, 1.370, 0.012), (1.370, 1.415, -0.008), (1.415, 1.440, -0.026)]
        if n == 'L':
            runs = runs[:4]                                          # the left one lost its point long ago
        xi = -0.042
        for i, (z0, z1, xo) in enumerate(runs):
            if xo - xi > 0.05:
                b(xi, xi + 0.018, -0.019, 0.019, z0, z1, 'ID')       # spine
                b(xo - 0.016, xo, -0.008, 0.008, z0, z1, 'IL')       # edge
                if i < 2:                                            # the groove, and the light in it
                    b(xi + 0.018, -0.014, -0.015, 0.015, z0, z1, 'IR')
                    b(0.006, xo - 0.016, -0.015, 0.015, z0, z1, 'IR')
                    g0, g1 = (max(z0, 0.975), z1) if i == 0 else (z0, min(z1, 1.175))
                    b(-0.014, 0.006, -0.007, 0.007, z0, z1, 'IK')
                    b(-0.014, 0.006, -0.011, 0.011, g0, g1, 'GL')
                else:
                    b(xi + 0.018, xo - 0.016, -0.015, 0.015, z0, z1, 'IR')
            elif xo - xi > 0.03:
                b(xi, xi + 0.016, -0.017, 0.017, z0, z1, 'ID')
                b(xi + 0.016, xo, -0.010, 0.010, z0, z1, 'IL')
            else:
                b(xi, xo, -0.011 if i < 5 else -0.007, 0.011 if i < 5 else 0.007, z0, z1, 'IL' if i < 5 else 'IR')
        if n == 'L':                                                 # the break: a jagged dark stump
            b(-0.042, -0.020, -0.013, 0.013, 1.370, 1.392, 'IK')
            b(-0.020, -0.004, -0.009, 0.009, 1.370, 1.380, 'IK')
        # ---- what the years did to it: nicks in the edge, pits, rust, hammer marks on the spine
        nicks = (1.010, 1.118, 1.236) if n == 'R' else (0.990, 1.060, 1.150, 1.262)
        for j, z in enumerate(nicks):
            xo = [r[2] for r in runs if r[0] <= z < r[1]][0]
            b(xo - 0.012, xo + 0.004, -0.012, 0.012, z, z + 0.014 + 0.004 * (j % 2), 'IK')
        rust = ((0.018, 0.985, 'RU'), (-0.030, 1.150, 'RD'), (0.004, 1.240, 'RU')) if n == 'R' else \
               ((0.020, 0.960, 'RD'), (-0.032, 1.030, 'RU'), (0.012, 1.215, 'RU'), (-0.026, 1.290, 'RD'), (0.014, 1.105, 'RD'))
        for j, (x, z, key) in enumerate(rust):
            y = -0.027 if j % 2 == 0 else 0.015                      # one face or the other
            b(x, x + 0.016 + 0.004 * (j % 2), y, y + 0.012, z, z + 0.020 + 0.006 * (j % 3), key)
        for j, z in enumerate((0.965, 1.045, 1.128, 1.215)):         # hammer marks along the back of the spine
            b(-0.050, -0.040, -0.010, 0.010, z, z + 0.012, 'IK')
        # ---- the cord through the pommel
        ca, cb = 'cordA.' + n, 'cordB.' + n
        if n == 'R':                                                 # a leather thong and an iron bead
            b(-0.008, 0.008, -0.008, 0.008, 0.43, 0.537, 'LE', ca)
            b(-0.013, 0.013, -0.013, 0.013, 0.470, 0.490, 'LD', ca)  # a knot
            b(-0.008, 0.008, -0.008, 0.008, 0.345, 0.432, 'LE', cb)
            b(-0.020, 0.020, -0.020, 0.020, 0.310, 0.348, 'ID', cb)
            b(-0.024, 0.024, -0.012, 0.012, 0.320, 0.338, 'IR', cb)
            b(-0.006, 0.006, -0.006, 0.006, 0.288, 0.312, 'LD', cb)
        else:                                                        # the tail of the cloth strip, frayed
            b(-0.016, 0.016, -0.005, 0.005, 0.43, 0.537, 'CO', ca)
            b(-0.019, 0.019, -0.008, 0.008, 0.500, 0.520, 'CD', ca)
            b(-0.016, 0.016, -0.005, 0.005, 0.340, 0.432, 'CO', cb)
            b(-0.016, -0.006, -0.005, 0.005, 0.305, 0.342, 'CD', cb)
            b(0.002, 0.016, -0.005, 0.005, 0.318, 0.342, 'CO', cb)
            b(-0.004, 0.004, -0.005, 0.005, 0.296, 0.342, 'CO', cb)


# ------------------------------------------------------------------ clips
TILT = 32.0               # how far each dagger leans in: together they make an X
BACK = 0.05               # the right one stands in front of the left one, so the two blades never touch


def guard(p=None):
    """The pose every clip starts from and returns to: the two daggers crossed, points up."""
    p = p if p is not None else {}
    p['dague.R'] = (0.0, TILT, 0.0)
    p['dague.L'] = (0.0, -TILT, 0.0)
    p['dague.R_loc'] = (0.0, -BACK, 0.0)
    p['dague.L_loc'] = (0.0, BACK, 0.0)
    for n, sg in (('R', 1), ('L', -1)):                # the cords hang straight down whatever the lean
        p['cordA.' + n] = (0.0, -sg * TILT, 0.0)
        p['cordB.' + n] = (0.0, 0.0, 0.0)
    return p


def put(p, bone, rot=(0, 0, 0), loc=(0, 0, 0)):
    r, l = p.get(bone, (0, 0, 0)), p.get(bone + '_loc', (0, 0, 0))
    p[bone] = (r[0] + rot[0], r[1] + rot[1], r[2] + rot[2])
    p[bone + '_loc'] = (l[0] + loc[0], l[1] + loc[1], l[2] + loc[2])


def idle(f):
    p = guard()
    a = TAU * f / 180
    # the two unseen hands breathe out of step
    put(p, 'dague.R', (2.0 * S(a), 1.5 * S(a + 0.8), 0), (0, 0, 0.022 * S(a)))
    put(p, 'dague.L', (-2.0 * S(a + 2.2), -1.5 * S(a + 2.9), 0), (0, 0, 0.022 * S(a + 2.2)))
    # once per loop the right hand gets bored: it tosses its dagger, one full turn, and catches it
    u = CL((f - 96) / 44.0)
    toss = u * u * (3 - 2 * u)
    put(p, 'dague.R', (-360.0 * toss, 0, 0), (0, -0.05 * S(math.pi * u), 0.30 * 4 * u * (1 - u)))
    catch = JELLY((f - 140) / 60.0, 3.0, 5.0) if f >= 140 else 0.0
    put(p, 'dague.R', (5 * catch, 0, 0), (0, 0, -0.03 * catch))
    for n, ph in (('R', 0.0), ('L', 2.2)):
        put(p, 'cordA.' + n, (5 * S(a + ph - 0.9), 3 * S(2 * a + ph), 0))
        put(p, 'cordB.' + n, (7 * S(a + ph - 1.7), 4 * S(2 * a + ph - 0.8), 0))
    put(p, 'cordA.R', (-28 * S(math.pi * u) + 14 * catch, 0, 0))    # the thong is left behind by the toss
    put(p, 'cordB.R', (-36 * S(math.pi * u) + 22 * catch, 0, 0))
    return p



LERP = lambda a, b, t: tuple(x + (y - x) * t for x, y in zip(a, b))
G_R, G_L = (0.0, TILT, 0.0), (0.0, -TILT, 0.0)        # the guard's two leans
L_R, L_L = (0.0, -BACK, 0.0), (0.0, BACK, 0.0)


def hang(p, n, w, sway=0.0):
    """Let a cord droop when its dagger is laid level (w = 1): it never sticks out like a rod."""
    sg = 1 if n == 'R' else -1
    p['cordA.' + n] = (-78 * w + sway, -sg * TILT * (1 - w), 0.0)
    p['cordB.' + n] = (-10 * w + 1.6 * sway, 0.0, 0.0)


def attack(f):
    """A backhand cut: the right dagger is carried across to the left, laid flat, and whips back level
    from left to right, edge first. The left one flips point-down and covers."""
    a = EASE(CL(f / 16.0))
    b = EASE(CL((f - 16) / 9.0))
    r = EASE(CL((f - 31) / 25.0))
    w = a * (1 - r)
    yaw = 105 - 190 * b                                  # pointing left, then all the way round to the right
    arc = math.radians(yaw)
    reach = 0.30 + 0.34 * S(math.pi * b)                 # the unseen arm unfolds in the middle of the cut
    p = {}
    p['dague.R'] = LERP(G_R, (90.0, 0.0, yaw), w)
    p['dague.R_loc'] = LERP(L_R, (CX + 0.50 * S(arc) * reach / 0.5, -0.12 - reach * C_(arc) * 0.7, 0.34 - 0.10 * b), w)
    over = JELLY((f - 25) / 60.0, 4.0, 6.0) if f >= 25 else 0.0
    put(p, 'dague.R', (0, 0, -9 * over * (1 - r)))
    # the left dagger: reverse grip, raised, drawn back to cover
    p['dague.L'] = LERP(G_L, (152.0, 0.0, -18.0), w)
    p['dague.L_loc'] = LERP(L_L, (-0.10, 0.16 - 0.10 * b, 0.42), w)
    hang(p, 'R', w, 34 * b * (1 - r) - 20 * over)
    p['cordA.L'] = LERP((0, TILT, 0), (-150.0, 0, 0), w)
    p['cordB.L'] = (12 * over, 0, 0)
    return p


def attack2(f):
    """Two thrusts in a row: both points level, drawn back to the hips, the left one first, the right
    one deeper as the left comes home."""
    a = EASE(CL(f / 15.0))
    r = EASE(CL((f - 44) / 20.0))
    w = a * (1 - r)
    jl = EASE(CL((f - 18) / 6.0)) * (1 - EASE(CL((f - 27) / 9.0)))     # left jab: out in six frames
    jr = EASE(CL((f - 29) / 7.0)) * (1 - EASE(CL((f - 39) / 11.0)))    # right jab: longer
    p = {}
    p['dague.L'] = LERP(G_L, (90.0, 0.0, 8.0 - 8 * jl), w)
    p['dague.L_loc'] = LERP(L_L, (-0.12, 0.30 - 0.86 * jl, 0.16 + 0.05 * jl), w)
    p['dague.R'] = LERP(G_R, (90.0, 0.0, -8.0 + 8 * jr), w)
    p['dague.R_loc'] = LERP(L_R, (0.12, 0.34 - 1.04 * jr, 0.24 - 0.04 * jr), w)
    hang(p, 'L', w, -26 * jl + 14 * jr)
    hang(p, 'R', w, -30 * jr)
    return p


def hit(f):
    """A blow lands on the crossed blades: they are driven back and down into a tight X, ring against
    each other, and the right one is knocked half out of line before both come back."""
    t = f / 60.0
    k = EASE(CL(f / 3.0)) * (1 - EASE(CL((f - 5) / 33.0)))
    ring = JELLY(t - 0.05, 11.0, 6.5) if t > 0.05 else 0.0
    p = guard()
    put(p, 'dague.R', (-24 * k + 5 * ring, 16 * k, 38 * k * k), (0.05 * k, 0.24 * k, -0.07 * k + 0.012 * ring))
    put(p, 'dague.L', (-18 * k - 5 * ring, -16 * k, 0), (-0.05 * k, 0.20 * k, -0.05 * k - 0.012 * ring))
    for n in 'RL':
        put(p, 'cordA.' + n, (-30 * k + 12 * ring, 0, 0))
        put(p, 'cordB.' + n, (-38 * k + 20 * ring, 0, 0))
    return p


CLIPS = {'Idle': (180, idle), 'Attack': (56, attack), 'Attack2': (64, attack2), 'Hit': (40, hit)}
MOB['hits'] = {
    'Attack': dict(win=(16, 26), shape='cone', deg=120, weapon=['dague.R'], note='revers de la dague droite'),
    'Attack2': dict(win=(18, 38), shape='line', w=2.4, note='deux estocs, gauche puis droite')}
MOB['moves'].update({
    'Attack': "la dague droite passe à gauche, se couche à plat et revient en revers, tranchant en avant ; la gauche se retourne pointe en bas pour couvrir",
    'Attack2': "les deux pointes se couchent, reculent aux hanches, puis piquent l'une après l'autre : la gauche vite, la droite plus loin",
    'Hit': "un coup tombe sur les lames croisées : elles reculent en X serré, vibrent l'une contre l'autre, la droite est déviée d'un quart de tour"})


# ------------------------------------------------------------------ the end, and the arrival
def turn(rot, v):
    """Where a point of a dagger goes when its bone is turned by `rot` (degrees, the compiler's own order)."""
    x, y, z = (math.radians(a) for a in rot)
    vx, vy, vz = v
    vy, vz = vy * C_(x) - vz * S(x), vy * S(x) + vz * C_(x)
    vx, vz = vx * C_(y) + vz * S(y), -vx * S(y) + vz * C_(y)
    vx, vy = vx * C_(z) - vy * S(z), vx * S(z) + vy * C_(z)
    return (vx, vy, vz)


TIP_R = (0.034, 0.0, 1.4275 - GRIP)                    # the point of the right dagger, from its grip
PLANT = (-0.20, -0.42, 0.026)                          # where that point enters the ground
LAND = 42                                              # the frame it does
DROP = 22                                              # the frame the left hand lets go
FLOOR_L = 0.074                                        # the left dagger lying flat: its grip this high
STAND = (170.0, 9.0, 0.0)                              # planted: point down, leaning a little


def planted(rot):
    """The loc that keeps the right dagger's point on its spot of ground, whatever its lean."""
    t = turn(rot, TIP_R)
    return (PLANT[0] - t[0] + CX, PLANT[1] - t[1], PLANT[2] - t[2] - GRIP)


def death(f):
    """The unseen hands open. The right dagger is flicked up, turns one and a half times and plants
    itself point-first, quivering; the left one just drops flat, bounces once and spins on the floor
    like a dropped knife until it stops."""
    p = {}
    # ---- right: tossed, planted
    if f < LAND:
        u = CL((f - 4) / float(LAND - 4))
        sp = u * u * (1.6 - 0.6 * u)                               # the spin picks up, then holds
        end = planted(STAND)
        T = (LAND - 4) / 60.0
        t = u * T
        v0 = (end[2] + 4.9 * T * T) / T                            # thrown up just hard enough to come down there
        rot = ((STAND[0] + 360.0) * sp, TILT + (STAND[1] - TILT) * u, 0.0)
        loc = (end[0] * u, -BACK + (end[1] + BACK) * u, v0 * t - 4.9 * t * t)
        cord = u
    else:
        q = JELLY((f - LAND) / 60.0, 6.0, 5.5) * (1 - EASE(CL((f - 70) / 14.0)))
        rot = (STAND[0] + 9.0 * q, STAND[1] - 3.0 * q, 0.0)
        loc = planted(rot)
        cord = 1.0
    p['dague.R'], p['dague.R_loc'] = rot, loc
    flop = JELLY((f - LAND) / 60.0, 2.4, 4.0) * (1 - EASE(CL((f - 72) / 12.0))) if f >= LAND else 0.0
    p['cordA.R'] = (172.0 * cord + 30 * flop, -TILT * (1 - cord), 0.0)   # the thong falls back along the grip
    p['cordB.R'] = (-40.0 * S(math.pi * cord) + 34 * flop, 0.0, 0.0)
    # ---- left: dropped, bounces, spins flat
    t = max(0.0, (f - DROP) / 60.0)
    h0 = GRIP - FLOOR_L                                             # how far its grip has to fall
    t1 = math.sqrt(h0 / 4.9)                                        # first contact
    vb = 1.25                                                       # the bounce leaves at 1.25 m/s
    t2 = t1 + 2 * vb / 9.8
    if t < t1:
        z = -4.9 * t * t
    elif t < t2:
        z = -h0 + vb * (t - t1) - 4.9 * (t - t1) ** 2
    else:
        z = -h0
    lay = EASE(CL(t / t1))
    tilt = 90.0 * lay - (16.0 * S(math.pi * (t - t1) / (t2 - t1)) if t1 <= t < t2 else 0.0)
    g = CL(t / ((86 - DROP) / 60.0))                                # everything is still from frame 86 on
    travel = 1 - (1 - g) ** 3                                       # fast at first, dying out
    p['dague.L'] = (tilt, -TILT * (1 - lay), 285.0 * travel)
    p['dague.L_loc'] = (0.44 * travel, BACK - 0.34 * travel, z)
    p['cordA.L'] = (-12.0 * lay * (1 - g), TILT * (1 - lay), 40.0 * lay * (1 - travel))
    p['cordB.L'] = (0.0, 0.0, 55.0 * lay * (1 - travel))
    return p


def spawn(f):
    """Thrown in from behind, one after the other, turning end over end; each stops dead in the air as
    if a hand had closed on it, then the two swing together into their X with a clack."""
    p = {}
    for n, sg, t0, dur, turns, far, high, back in (('R', 1, 0, 30, 2, 2.7, 0.55, -BACK), ('L', -1, 12, 34, 3, 3.0, 0.95, BACK)):
        u = CL((f - t0) / float(dur))
        gone = 1 - u
        caught = JELLY((f - t0 - dur) / 60.0, 3.2, 5.0) if f >= t0 + dur else 0.0
        cross = EASE(CL((f - 56) / 12.0))
        clack = JELLY((f - 68) / 60.0, 5.0, 7.0) if f >= 68 else 0.0
        lean = sg * TILT * (cross + 0.22 * clack)
        p['dague.' + n] = (360.0 * turns * gone + 10 * caught, lean, -sg * 14.0 * gone)
        p['dague.' + n + '_loc'] = (sg * 0.35 * gone, far * gone - 0.13 * caught + back * cross,
                                    high * gone + 0.45 * S(math.pi * u) * gone + 0.03 * caught)
        whip = S(math.pi * u) if u < 1 else 0.0
        p['cordA.' + n] = (46 * whip - 34 * caught, -lean + sg * 10 * clack, 0.0)
        p['cordB.' + n] = (60 * whip - 48 * caught, sg * 16 * clack, 0.0)
    return p


CLIPS.update({'Death': (100, death), 'Spawn': (84, spawn)})
MOB['moves'].update({
    'Death': "les mains invisibles s'ouvrent : la droite saute, fait un tour et demi et se plante pointe en terre en vibrant ; la gauche tombe à plat, rebondit et tournoie au sol jusqu'à s'arrêter",
    'Spawn': "lancées de derrière l'une après l'autre en tournant sur elles-mêmes, chacune s'arrête net en l'air comme saisie au vol, puis elles se croisent en X d'un claquement"})


# ------------------------------------------------------------------ what they sound like
# No throat. Two sounds are written by hand: thin steel ringing when a blow lands on the crossed blades,
# and an iron dagger clattering on stone when it is dropped.
MOB['voice']['sounds'] = {
    'hurt': {'level': 0.7, 'reverb': [0.3, 0.15], 'layers': [
        {'src': 'noise', 'filt': [['hp', 3200, 1]], 'env': [0.001, 0.018], 'gain': 0.8},                 # the contact
        {'src': 'sine', 'f': 2350, 'fm': [2.76, 0.7], 'env': [0.002, 0.42], 'gain': 1.0},                # the blade rings
        {'src': 'tri', 'f': [3480, 3420], 'vib': [38, 0.012], 'env': [0.002, 0.30], 'gain': 0.5},        # the other answers, beating against it
        {'src': 'sine', 'f': 1180, 'env': [0.003, 0.16], 'gain': 0.35},
    ]},
    'fall': {'level': 0.75, 'reverb': [0.4, 0.2], 'layers': [
        {'src': 'noise', 'filt': [['bp', 2600, 3]], 'env': [0.001, 0.03], 'gain': 1.0,
         'rep': {'n': 5, 'gap': 0.085, 'jitter': 0.45, 'decay': 0.72, 'spread': 0.5}},                    # it bounces and skitters
        {'src': 'sine', 'f': 1900, 'fm': [3.1, 0.9], 'env': [0.002, 0.22], 'gain': 0.8,
         'rep': {'n': 3, 'gap': 0.13, 'jitter': 0.3, 'decay': 0.6, 'spread': 0.4}},                       # iron on stone
        {'src': 'tri', 'f': [420, 300], 'env': [0.002, 0.07], 'gain': 0.5},                              # the weight of the handle
        {'src': 'pink', 'filt': [['hp', 1500, 1]], 'env': [0.05, 0.25, 0.35], 'at': 0.2, 'gain': 0.18},   # the blade scraping round on the floor
    ]},
}
