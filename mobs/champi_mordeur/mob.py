# CHAMPI MORDEUR : a small biting mushroom. Dark purple cap with fluo green dots, a mouth as wide as its head,
# full of teeth, no legs: it hops on its stem. Fast and nervous, met by the dozen, simple (few parts).
# Units: metres, Z up, front = -Y, the mob's left = +X. STUDS 4 -> 4.1 studs tall. Clips at 60 fps.
import math
import motion as M
S, C_, TAU, PI = math.sin, math.cos, math.tau, math.pi
EASE = lambda u: u * u * (3 - 2 * u)
CL = lambda u: max(0.0, min(1.0, u))

NAME = 'ChampiMordeur'
STUDS = 4.0
FPS = 60

# cap purples (RL top, RE main, RD rim), dots PO, stem creams (SL light, ST main, SD shade), gills GI,
# mouth MO, tongue TG, teeth TE, eyes EY (glow) with a slit EB
PALETTE = dict(RL='6b2fa8', RE='4a1a7a', RD='2c0f4e', PO='39ff14',
               SL='f8eed6', ST='ead9b4', SD='c4aa80', GI='a88858',
               MO='4a1022', TG='ff7fb0', TE='fffbea', EY='ff8a1f', EB='18101a')
GLOW = {'EY', 'PO'}
NOSTUD = ('TE', 'EY', 'EB', 'PO', 'TG')

MOB = dict(
    id='champi_mordeur', name='Champi Mordeur', kind='mob', accent='#4a1a7a',
    tag='champignon mordeur · 4 studs',
    weapon=['tete', 'machoire'],
    sinks=['Spawn'],
    hits={
        'Attack': dict(win=(24, 30), shape='cone', deg=80, note='bond et morsure'),
        'Attack2': dict(win=(18, 44), shape='circle', note='toupie de dents'),
    },
    moves={
        'Idle': "trépigne sur place en petits rebonds nerveux, le chapeau tressaute en retard ; une fois par boucle il reste au sol, jette un œil de côté et claque deux fois des dents dans le vide",
        'Walk': "sautille : se tasse sur son pied, bondit en avant, retombe en s'écrasant ; le chapeau décolle et retombe après lui",
        'Run': "bonds longs et rasants, penché en avant, la gueule grande ouverte et la langue au vent",
        'TurnL': "deux petits sauts sur place qui le font pivoter, le chapeau tourne en retard",
        'TurnR': "deux petits sauts sur place qui le font pivoter, le chapeau tourne en retard",
        'Attack': "se tasse en arrière, le chapeau rabattu comme un couvercle sur une gueule béante, puis plonge en avant et referme les mâchoires en touchant le sol ; revient à sa place d'un saut arrière",
        'Attack2': "se visse à contresens, puis part en toupie sur son pied, deux tours, penché, toutes dents dehors : ça fauche tout autour ; il s'arrête étourdi, le chapeau finit de tourner sans lui",
        'Hit': "envoyé en l'air en arrière comme une balle, le chapeau décolle et retombe de travers ; il revient d'un saut et s'ébroue",
        'Death': "le coup le tasse : le chapeau saute comme un bouchon, culbute en l'air et retombe à l'envers devant lui, où il berce comme un bol ; chauve, il le regarde tomber, puis part à la renverse, raide, la mâchoire ouverte",
        'Spawn': "seul le chapeau dépasse du sol, comme un champignon ordinaire ; il se soulève, deux yeux regardent à gauche, à droite, il se renfonce, puis jaillit de terre en vrille, retombe et claque deux fois des dents",
    })
MOB['voice'] = dict(cry='croak', matter='flesh', step='squelch', weapon='bite', element='poison',
                    spawn='burst', death='gasp', treat='strident')   # it pops out of the ground; its cap goes like a cork
MOB['fx'] = dict(style='arcane', death='dissolve')                  # spores: small lights that hang in the air

# z layout: pied 0-0.14, tige up to 0.31, lower jaw 0.30-0.385, upper jaw 0.46-0.58, cap 0.54-1.02
BONES = [('root', (0, 0, 0), (0, 0, 0.2), None),
         ('pied', (0, 0, 0), (0, 0, 0.12), 'root'),                 # the bulb it lands on
         ('tige', (0, 0, 0.12), (0, 0, 0.31), 'pied'),              # the stem: slides into the bulb to squash
         ('anneau', (0, 0, 0.24), (0, 0, 0.16), 'tige'),            # the skirt ring
         ('machoire', (0, 0.20, 0.40), (0, -0.30, 0.40), 'tige'),   # lower jaw, hinged at the back
         ('langue', (0, 0.05, 0.39), (0, -0.24, 0.39), 'machoire'),
         ('tete', (0, 0.20, 0.42), (0, 0.20, 0.58), 'tige'),        # upper jaw: lifts like a lid
         ('chapeau', (0, 0, 0.58), (0, 0, 1.0), 'tete')]            # the cap: comes off when it dies

CY = -0.03          # the cap sits a little forward, over the face


def build(K):
    span, sym, box = K.span, K.sym, K.box

    # ----- pied: a bulb with two stubby toes
    span(-0.20, 0.20, -0.20, 0.20, 0.0, 0.06, 'SD', 'pied')
    span(-0.17, 0.17, -0.17, 0.17, 0.06, 0.14, 'ST', 'pied')
    sym(-0.27, -0.17, 0.05, 0.15, 0.0, 0.07, 'SD', 'pied')

    # ----- tige (runs down inside the bulb so it can stretch)
    span(-0.10, 0.10, -0.10, 0.10, 0.14, 0.21, 'ST', 'pied')            # a core the stem slides on: no gap when it stretches
    span(-0.14, 0.14, -0.14, 0.14, 0.10, 0.31, 'ST', 'tige')
    span(0.14, 0.155, -0.11, 0.11, 0.15, 0.30, 'SD', 'tige')

    # ----- anneau: a ring with four hanging tabs
    span(-0.20, 0.20, -0.20, 0.20, 0.215, 0.25, 'SL', 'anneau')
    span(-0.215, -0.195, -0.11, 0.11, 0.15, 0.22, 'SL', 'anneau')
    span(0.195, 0.215, -0.11, 0.11, 0.15, 0.22, 'SL', 'anneau')
    sym(-0.11, 0.11, 0.195, 0.215, 0.15, 0.22, 'SL', 'anneau')

    # ----- machoire: slab, dark floor of the mouth, throat wall, teeth pointing up
    span(-0.30, 0.24, -0.30, 0.30, 0.30, 0.385, 'ST', 'machoire')
    span(-0.30, 0.24, -0.30, 0.30, 0.30, 0.325, 'SD', 'machoire')
    span(-0.24, 0.20, -0.26, 0.26, 0.385, 0.39, 'MO', 'machoire')
    span(0.16, 0.22, -0.27, 0.27, 0.385, 0.50, 'MO', 'machoire')
    for tx in (-0.20, -0.07, 0.07, 0.20):
        span(-0.295, -0.25, tx - 0.035, tx + 0.035, 0.385, 0.455, 'TE', 'machoire')
    for ty in (-0.17, -0.04):
        sym(ty - 0.035, ty + 0.035, 0.25, 0.295, 0.385, 0.445, 'TE', 'machoire')

    # ----- langue
    span(-0.22, 0.06, -0.09, 0.09, 0.39, 0.415, 'TG', 'langue')
    span(-0.38, -0.22, -0.03, 0.03, 0.39, 0.41, 'TG', 'langue')       # slips out between the teeth
    span(-0.38, -0.345, -0.04, 0.04, 0.31, 0.41, 'TG', 'langue')      # and hangs down over the lip

    # ----- tete: upper jaw, dark palate, teeth pointing down (two fangs), eyes under the brim
    span(-0.34, 0.24, -0.30, 0.30, 0.46, 0.58, 'ST', 'tete')
    span(-0.30, 0.20, -0.26, 0.26, 0.45, 0.46, 'MO', 'tete')
    for tx in (-0.135, 0.135):          # no middle tooth: the tongue comes out there
        span(-0.345, -0.30, tx - 0.04, tx + 0.04, 0.39, 0.46, 'TE', 'tete')
    sym(-0.345, -0.30, 0.225, 0.305, 0.36, 0.46, 'TE', 'tete')                 # fangs
    for ty in (-0.21, -0.08, 0.05):
        sym(ty - 0.035, ty + 0.035, 0.26, 0.305, 0.40, 0.46, 'TE', 'tete')
    sym(-0.36, -0.34, 0.08, 0.21, 0.485, 0.56, 'EY', 'tete')
    sym(-0.37, -0.36, 0.12, 0.155, 0.495, 0.55, 'EB', 'tete')

    # ----- chapeau: gills, then a stepped dome; white dots stand proud of it
    def layer(h, z0, z1, key):
        span(CY - h, CY + h, -h, h, z0, z1, key, 'chapeau')
    layer(0.40, 0.54, 0.56, 'GI')
    layer(0.46, 0.56, 0.66, 'RD')
    layer(0.42, 0.66, 0.78, 'RE')
    layer(0.34, 0.78, 0.88, 'RE')
    layer(0.23, 0.88, 0.96, 'RL')
    layer(0.12, 0.96, 1.00, 'RL')
    c = 'chapeau'
    span(CY - 0.44, CY - 0.42, -0.24, -0.08, 0.68, 0.76, 'PO', c)      # front
    span(CY - 0.44, CY - 0.42, 0.10, 0.22, 0.69, 0.75, 'PO', c)
    span(CY - 0.36, CY - 0.34, -0.06, 0.10, 0.79, 0.86, 'PO', c)
    span(CY + 0.42, CY + 0.44, -0.12, 0.06, 0.68, 0.76, 'PO', c)       # back
    span(CY + 0.34, CY + 0.36, 0.06, 0.18, 0.80, 0.86, 'PO', c)
    span(CY - 0.12, CY + 0.06, 0.42, 0.44, 0.68, 0.76, 'PO', c)        # left
    span(CY + 0.10, CY + 0.22, 0.34, 0.36, 0.79, 0.86, 'PO', c)
    span(CY + 0.04, CY + 0.20, -0.44, -0.42, 0.69, 0.76, 'PO', c)      # right
    span(CY - 0.20, CY - 0.08, -0.36, -0.34, 0.80, 0.86, 'PO', c)
    span(CY - 0.25, CY - 0.23, 0.02, 0.14, 0.89, 0.94, 'PO', c)        # upper tier
    span(CY + 0.02, CY + 0.14, -0.25, -0.23, 0.89, 0.94, 'PO', c)
    span(CY - 0.07, CY + 0.07, -0.07, 0.07, 1.00, 1.02, 'PO', c)       # the one on top
    span(CY - 0.32, CY - 0.25, 0.12, 0.22, 0.88, 0.90, 'PO', c)        # two lying on the steps
    span(CY + 0.05, CY + 0.17, -0.41, -0.35, 0.78, 0.80, 'PO', c)


# ================================================================= acting
T0, J0 = -8.0, 6.0          # the mouth at rest: ajar, teeth showing


def _mouth(p, m=0.0, shut=0.0, tongue=0.0):
    """m 0..1 opens it wide (the head lifts like a lid, the jaw barely drops), shut clenches it."""
    p['tete'] = (T0 - 36 * m + 8 * shut, 0, 0)
    p['machoire'] = (J0 + 6 * m - 6 * shut, 0, 0)
    p['langue'] = (-22 * m + tongue, 0, 0)
    return p


def _hop(ph, duty, height):
    """One hop cycle on the spot: (z, squash 0..1 while grounded, air 0..1 while flying)."""
    ph %= 1.0
    if ph < duty:
        return 0.0, S(PI * ph / duty), 0.0
    u = (ph - duty) / (1 - duty)
    return height * 4 * u * (1 - u), 0.0, S(PI * u)


# ----- gaits: the bulb grips the ground and rides back with it, then the whole thing leaps
WALK = dict(reach=0.16, duty=0.40)
RUN = dict(reach=0.18, duty=0.30)
NW, NR = 28, 20


def _gait_state(i, n, move, height):
    y, u, q = M.crawl(i / n, **move)
    if u is None:
        return y, 0.0, S(PI * q), 0.0, 0.0
    return y, height * 4 * u * (1 - u), 0.0, S(PI * u), S(TAU * u)


W_Z = [_gait_state(i, NW, WALK, 0.17)[1] - 0.06 * _gait_state(i, NW, WALK, 0.17)[2] for i in range(NW)]
R_Z = [_gait_state(i, NR, RUN, 0.09)[1] - 0.04 * _gait_state(i, NR, RUN, 0.09)[2] for i in range(NR)]
W_CAP = M.follow(W_Z, 4.0, 0.30, peak=0.05)        # the cap is left behind by every take-off and landing
R_CAP = M.follow(R_Z, 5.0, 0.30, peak=0.035)
W_RING = M.follow(W_Z, 6.0, 0.20, peak=0.04)


def walk(f):
    i = int(round(f)) % NW
    y, z, sq, air, tip = _gait_state(i, NW, WALK, 0.17)
    p = {'root_loc': (0, y, z),
         'pied': (9 * tip, 0, 0),                              # nose down on the way up, heels first coming down
         'tige_loc': (0, 0, -0.06 * sq + 0.03 * air),
         'tige': (5 * sq - 4 * air, 0, 0),
         'chapeau_loc': (0, 0, W_CAP[i]),
         'chapeau': (-120 * W_CAP[i], 0, 0),
         'anneau_loc': (0, 0, W_RING[i]),
         'anneau': (0, 0, 14 * tip)}
    return _mouth(p, m=0.22 * air, shut=0.5 * sq)


def run(f):
    i = int(round(f)) % NR
    y, z, sq, air, tip = _gait_state(i, NR, RUN, 0.09)
    flap = S(TAU * i / NR * 2)
    p = {'root_loc': (0, y, z),
         'pied': (7 * air, 0, 0),
         'tige_loc': (0, 0, -0.04 * sq + 0.02 * air),
         'tige': (17 + 5 * sq, 0, 0),                          # leaning into it
         'chapeau_loc': (0, 0, R_CAP[i]),
         'chapeau': (-9 - 150 * R_CAP[i], 0, 0),               # pushed back by the wind
         'anneau': (-12 - 6 * flap, 0, 0)}
    return _mouth(p, m=0.72 + 0.10 * air, tongue=-14 + 12 * flap)


def idle(f):
    f = f % 120
    k = int(f // 30)
    p = {}
    if k == 2:                                                 # the habit: stays down, glances, snaps twice
        c = (f - 60) / 30.0
        z = sq = air = 0.0
        op = S(TAU * c) ** 2
        look = S(PI * c) ** 2
        p['tige'] = (3 * look, 0, 24 * look)
        _mouth(p, m=0.50 * op, shut=0.4 * (1 - op) * look)
    else:
        z, sq, air = _hop((f - 30 * k) / 30.0, 0.45, 0.05)
        p['tige'] = (3 * sq, 0, 0)
        _mouth(p, m=0.10 * air)
    g = (f - 4) % 120                                          # the cap does the same, four frames late
    zl, sl, _a = (0.0, 0.0, 0.0) if int(g // 30) == 2 else _hop((g - 30 * int(g // 30)) / 30.0, 0.45, 0.05)
    p['root_loc'] = (0, 0, z)
    p['tige_loc'] = (0, 0, -0.03 * sq)
    p['chapeau_loc'] = (0, 0, 0.6 * (zl - z) - 0.02 * sl + 0.012 * sq)
    p['chapeau'] = (3 * S(TAU * f / 60), 0, 4 * S(TAU * f / 120))
    p['anneau'] = (5 * S(TAU * f / 30 + 1.0), 0, 0)
    p['anneau_loc'] = (0, 0, 0.02 * air)
    return p


def _turn(f, sgn):                                             # 36 f: two hops, it only turns while in the air
    k = min(1, int(f // 18))
    ph = (f - 18 * k) / 18.0
    z, sq, air = _hop(ph, 0.40, 0.08) if f < 36 else (0.0, 0.0, 0.0)
    u = EASE(CL((ph - 0.40) / 0.60)) if f < 36 else 1.0
    p = {'root': (0, 0, sgn * 45 * (k + u) / 2.0),
         'root_loc': (0, 0, z),
         'tige_loc': (0, 0, -0.05 * sq + 0.02 * air),
         'tige': (0, sgn * 6 * air, sgn * 10 * sq),            # looks where it is about to go
         'chapeau': (0, 0, -sgn * 16 * air),
         'chapeau_loc': (0, 0, 0.03 * air),
         'anneau': (0, 0, -sgn * 20 * air)}
    return _mouth(p, m=0.15 * air)


def turn_l(f):
    return _turn(f, 1)


def turn_r(f):
    return _turn(f, -1)


def attack(f):                                                 # 56 f: lid back, dive, bite on landing, hop home
    a = EASE(CL(f / 18.0))
    b = CL((f - 18) / 10.0)                                    # the dive, ballistic
    c = CL((f - 37) / 13.0)                                    # the hop back
    wind = a * (1 - EASE(CL((f - 18) / 4.0)))
    land = S(PI * CL((f - 28) / 9.0))
    bite = EASE(CL((f - 23) / 4.0)) * (1 - EASE(CL((f - 33) / 8.0)))
    snap = CL((f - 25) / 3.0)
    m = a * (1 - snap)
    shut = snap * (1 - EASE(CL((f - 38) / 12.0)))
    p = {'root_loc': (0, -0.55 * b * (1 - c), 0.20 * 4 * b * (1 - b) + 0.12 * 4 * c * (1 - c)),
         'pied': (24 * S(PI * b) - 12 * S(PI * c), 0, 0),
         'tige': (-15 * wind + 20 * bite, 0, 0),
         'tige_loc': (0, 0, -0.05 * wind - 0.05 * land + 0.02 * S(PI * b)),
         'chapeau': (-8 * wind + 16 * land, 0, 0),
         'chapeau_loc': (0, 0, 0.05 * S(PI * b) - 0.03 * land + 0.03 * S(PI * c)),
         'anneau': (16 * wind - 20 * S(PI * b), 0, 0),
         'anneau_loc': (0, 0, 0.03 * land)}
    return _mouth(p, m=m, shut=shut)


def attack2(f):                                                # 64 f: screws itself back, then spins like a top
    a = EASE(CL(f / 16.0))
    s = CL((f - 16) / 28.0)
    sp = s * s * (3 - 2 * s)
    env = EASE(CL((f - 14) / 6.0)) * (1 - EASE(CL((f - 40) / 8.0)))
    dz = EASE(CL((f - 44) / 4.0)) * (1 - EASE(CL((f - 46) / 16.0)))        # dizzy
    m = a * (1 - EASE(CL((f - 42) / 8.0)))
    wind = a * (1 - EASE(CL((f - 14) / 6.0)))
    orb = 0.25 * env                                           # the top wanders in a circle as it spins
    p = {'pied': (0, 0, -50 * a + 770 * sp),
         'root_loc': (orb * S(TAU * s), -orb * S(PI * s), 0.05 * env + 0.012 * env * S(TAU * f / 7.0)),
         'tige': (18 * env - 6 * wind, 9 * dz * S(TAU * (f - 44) / 10.0), 0),
         'tige_loc': (0, 0, -0.05 * wind),
         'chapeau': (-6 * env, 0, -26 * env + 44 * dz * C_(TAU * (f - 44) / 18.0)),
         'chapeau_loc': (0, 0, 0.04 * env),
         'anneau': (0, 0, -40 * env),
         'anneau_loc': (0, 0, 0.04 * env)}
    return _mouth(p, m=0.9 * m, tongue=10 * dz * S(TAU * (f - 44) / 8.0))


def hit(f):                                                    # 32 f: batted backward, comes straight back
    b = CL(f / 11.0)
    c = CL((f - 16) / 11.0)
    land = S(PI * CL((f - 11) / 6.0))
    k = S(PI * CL(f / 14.0))
    ask = EASE(CL(f / 6.0)) * (1 - EASE(CL((f - 18) / 12.0)))
    shake = S(PI * CL((f - 20) / 12.0))
    p = {'root_loc': (0, 0.28 * b * (1 - c), 0.16 * 4 * b * (1 - b) + 0.09 * 4 * c * (1 - c)),
         'pied': (-22 * S(PI * b) + 8 * S(PI * c), 0, 0),
         'tige': (0, 0, 11 * shake * S(TAU * (f - 20) / 6.0)),
         'tige_loc': (0, 0, -0.05 * land),
         'chapeau_loc': (0, 0, 0.11 * S(PI * CL((f - 1) / 16.0))),
         'chapeau': (0, 14 * ask, 22 * ask),
         'anneau_loc': (0, 0, 0.04 * k)}
    return _mouth(p, m=0.55 * k)


# ----- the death: the cap leaves the body, so it is placed in the world and the body is taken away from it
P1, P2, HC = (0.0, 0.12), (0.20, 0.42), (0.0, 0.58)          # (y, z) of the tige, tete and chapeau bones


def _rot(v, deg):
    c, s = C_(math.radians(deg)), S(math.radians(deg))
    return (v[0] * c - v[1] * s, v[0] * s + v[1] * c)


def _cap_in_world(p, w, phi):
    """Put the cap bone at world (y, z) = w, turned phi about x, whatever pied / tige / tete are doing
    (they may only turn about x here)."""
    lo = p.get('root_loc', (0, 0, 0))
    a, b, c = p.get('pied', (0, 0, 0))[0], p.get('tige', (0, 0, 0))[0], p.get('tete', (0, 0, 0))[0]
    t1 = p.get('tige_loc', (0, 0, 0))
    v = _rot((w[0] - lo[1], w[1] - lo[2]), -a)
    v = _rot((v[0] - P1[0] - t1[1], v[1] - P1[1] - t1[2]), -b)
    v = _rot((v[0] - (P2[0] - P1[0]), v[1] - (P2[1] - P1[1])), -c)
    p['chapeau_loc'] = (0, v[0] - (HC[0] - P2[0]), v[1] - (HC[1] - P2[1]))
    p['chapeau'] = (phi - a - b - c, 0, 0)


CAP_V = (0.44 - 0.52 + 4.9 * 0.36) / 0.6                       # leaves at 0.52 m, lands on its crown at 0.44 m


def death(f):                                                  # 90 f
    sq = S(PI / 2 * CL(f / 6.0)) * (1 - EASE(CL((f - 6) / 8.0)))          # the blow packs it down, it springs back
    look = EASE(CL((f - 8) / 12.0)) * (1 - EASE(CL((f - 26) / 16.0)))     # head back: it watches the cap go
    fall = EASE(CL((f - 48) / 22.0)) ** 2                                 # stiff, slow, then all at once
    bounce = S(PI * CL((f - 70) / 8.0))
    ang = -90 * fall + 5 * bounce
    gape = EASE(CL((f - 6) / 10.0))
    still = 1 - EASE(CL((f - 62) / 16.0))
    p = {'pied': (ang, 0, 0),
         'root_loc': (0, 0, 0.275 * S(math.radians(-ang))),
         'tige_loc': (0, 0, -0.06 * sq),
         'tete': (T0 - 30 * look + 8 * fall, 0, 0),
         'machoire': (J0 + 6 * gape, 0, 0),
         'langue': (-16 * look + 6 * S(TAU * f / 12.0) * still * gape, 0, 0),
         'anneau': (8 * S(TAU * f / 10.0) * still * gape, 0, 0),
         'anneau_loc': (0, 0, 0.03 * sq)}
    if f >= 6:
        t = CL((f - 6) / 36.0) * 0.6
        g = f - 42
        rock = 13 * math.exp(-max(g, 0) / 9.0) * S(TAU * max(g, 0) / 14.0) * (1 - EASE(CL((f - 66) / 12.0)))
        w = (-0.85 * t / 0.6, 0.52 + CAP_V * t - 4.9 * t * t + 0.0022 * abs(rock))
        _cap_in_world(p, w, 540 * t / 0.6 + rock)
    return p


def spawn(f):                                                  # 66 f: only the cap shows, then it corkscrews out
    D = -0.53
    pk = S(PI * CL((f - 3) / 20.0))
    b = CL((f - 30) / 14.0)
    tw = EASE(b)
    land = S(PI * CL((f - 44) / 9.0))
    ch = CL((f - 50) / 12.0)
    op = S(TAU * ch) ** 2
    crouch = EASE(CL((f - 22) / 8.0)) * (1 - b)
    p = {'root_loc': (0, 0, D * (1 - b) + 0.10 * pk * (1 - b) - 0.02 * crouch + 0.40 * 4 * b * (1 - b)),
         'tige': (0, 0, 26 * pk * S(TAU * (f - 3) / 20.0)),
         'tige_loc': (0, 0, -0.07 * land + 0.03 * S(PI * b)),
         'chapeau': (10 * land, 0, 360 * tw),
         'chapeau_loc': (0, 0, 0.05 * S(PI * b) - 0.03 * land),
         'anneau': (-18 * S(PI * b), 0, 0),
         'anneau_loc': (0, 0, 0.03 * land)}
    return _mouth(p, m=0.6 * S(PI * b) + 0.55 * op, shut=0.5 * land * (1 - op))


MOB['speeds'] = {'Walk': M.crawl_studs_per_second(WALK['reach'], WALK['duty'], NW, STUDS),
                 'Run': M.crawl_studs_per_second(RUN['reach'], RUN['duty'], NR, STUDS)}
CLIPS = {'Idle': (120, idle), 'Walk': (NW, walk), 'Run': (NR, run),
         'TurnL': (36, turn_l), 'TurnR': (36, turn_r),
         'Attack': (56, attack), 'Attack2': (64, attack2), 'Hit': (32, hit),
         'Death': (90, death), 'Spawn': (66, spawn)}
