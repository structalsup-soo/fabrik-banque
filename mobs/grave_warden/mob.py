# GRAVE WARDEN: a corrupted cemetery prison guard, towering and toxic. Poison green glow, heavy and slow.
# Units: metres, Z up, front = -Y, the mob's left = +X. STUDS 4 -> 10.5 studs tall. Clips at 60 fps.
import math
import motion as M
S, TAU = math.sin, math.tau
C_ = math.cos
EASE = lambda u: u * u * (3 - 2 * u)
CL = lambda u: max(0.0, min(1.0, u))

NAME = 'GraveWarden'
STUDS = 4.0
FPS = 60

# Graveyard toxic palette: corroded metals (MT main, MD dark, ML light), prison uniform (PR dirty green),
# toxic glow (GT bright poison, GD deep poison), bone (BO), rust (RU), chain iron (CH)
PALETTE = dict(
    MT='3a4a3c', MD='1e2620', ML='5a6e5c',
    PR='4a5c3e', PD='2e3a28', PL='6a7e5e',
    BO='d4ceb8', BD='8a8478',
    RU='7a3e2a', RS='4a2418',
    CH='2a2e32', CL='4a525a',
    GT='8aff3a', GD='3acc1a', GP='1a8a0a')
GLOW = {'GT', 'GD'}
NOSTUD = ('BO', 'BD', 'CH', 'CL', 'ML')

MOB = dict(
    id='grave_warden', name='GRAVE WARDEN', accent='#8aff3a', tag='gardien toxique · 10,5 studs',
    weapon=['club', 'lantern'],
    hits={
        'Attack': dict(win=(28, 40), shape='cone', deg=110, note='coup de massue'),
        'Attack2': dict(win=(32, 44), shape='line', w=4.5, range=12, note='jet de poison'),
        'Special': dict(win=(88, 110), shape='circle', range=10, note='explosion toxique')
    })
MOB['voice'] = dict(cry='bellow', matter='metal', step='clank', weapon='smash', element='poison',
                    attacks={'Attack2': 'spray', 'Special': 'blast'},
                    spawn='toll', death='echo', treat='cavern')   # a bell tolls it in; its voice comes from the bottom of a vault
MOB['fx'] = dict(style='flame', death='soul')                    # its lantern's green fire; when it dies the light leaves it

# Skeleton: tall, hunched, asymmetric (lantern left, club right)
BONES = [('root', (0, 0, 0), (0, 0, 0.3), None),
         ('hips', (0, 0, 1.10), (0, 0, 1.26), 'root'),
         ('spine', (0, 0, 1.22), (0, 0, 2.00), 'hips'),
         ('chest', (0, 0, 1.96), (0, 0, 2.26), 'spine'),
         ('head', (0, -0.06, 2.34), (0, -0.06, 2.56), 'chest'),
         ('jaw', (0, -0.18, 2.28), (0, -0.18, 2.20), 'head'),
         
         ('armR.U', (-0.44, 0, 2.16), (-0.52, -0.04, 1.72), 'chest'),
         ('armR.F', (-0.52, -0.04, 1.72), (-0.56, -0.08, 1.30), 'armR.U'),
         ('club', (-0.56, -0.08, 1.30), (-0.60, -0.12, 0.74), 'armR.F'),
         
         ('armL.U', (0.44, 0, 2.16), (0.50, -0.04, 1.76), 'chest'),
         ('armL.F', (0.50, -0.04, 1.76), (0.54, -0.08, 1.38), 'armL.U'),
         ('lantern', (0.54, -0.08, 1.38), (0.54, -0.08, 1.08), 'armL.F'),
         
         ('cape', (0, 0.28, 2.00), (0, 0.38, 1.50), 'chest'),
         
         ('chain.1', (0, -0.18, 2.10), (0.14, -0.22, 1.92), 'chest'),
         ('chain.2', (0.14, -0.22, 1.92), (0.22, -0.26, 1.68), 'chain.1')]

for s, sx in (('L', 1), ('R', -1)):
    BONES += [(f'legU.{s}', (0.20 * sx, 0, 1.08), (0.20 * sx, 0, 0.60), 'hips'),
              (f'legF.{s}', (0.20 * sx, 0, 0.60), (0.20 * sx, 0, 0.18), f'legU.{s}'),
              (f'foot.{s}', (0.20 * sx, 0, 0.18), (0.20 * sx, -0.16, 0.06), f'legF.{s}')]


def build(K):
    span, sym, limb, box = K.span, K.sym, K.limb, K.box

    # ===== LEGS: heavy, shackled boots =====
    for sx, s in K.sides():
        u, f, ft = f'legU.{s}', f'legF.{s}', f'foot.{s}'
        span(-0.16, 0.16, 0.08 * sx, 0.32 * sx, 0.58, 1.10, 'PR', u)
        span(0.14, 0.17, 0.09 * sx, 0.31 * sx, 0.62, 1.06, 'PD', u)
        span(-0.14, 0.14, 0.07 * sx, 0.33 * sx, 0.16, 0.62, 'PR', f)
        span(0.12, 0.15, 0.08 * sx, 0.32 * sx, 0.20, 0.58, 'PD', f)
        
        # Heavy boot with shackle
        span(-0.26, 0.14, 0.06 * sx, 0.34 * sx, 0.05, 0.22, 'MD', ft)
        span(-0.30, -0.26, 0.08 * sx, 0.32 * sx, 0.06, 0.20, 'MD', ft)
        span(-0.32, 0.15, 0.05 * sx, 0.35 * sx, 0.0, 0.06, 'CH', ft)
        # Shackle ring
        span(-0.12, 0.12, 0.33 * sx, 0.40 * sx, 0.14, 0.20, 'CH', ft)
        span(-0.02, 0.02, 0.40 * sx, 0.47 * sx, 0.16, 0.18, 'CH', ft)

    # ===== HIPS & BELT =====
    span(-0.20, 0.20, -0.38, 0.38, 1.08, 1.28, 'PR', 'hips')
    span(0.17, 0.21, -0.35, 0.35, 1.10, 1.26, 'PD', 'hips')
    span(-0.22, 0.22, -0.40, 0.40, 1.20, 1.32, 'CH', 'hips')  # heavy belt
    span(-0.24, -0.22, -0.10, 0.10, 1.22, 1.30, 'CL', 'hips')  # buckle
    sym(-0.23, -0.22, 0.22, 0.38, 1.235, 1.285, 'RU', 'hips')  # rust stains

    # ===== TORSO: broad, hunched, armored =====
    span(-0.24, 0.24, -0.42, 0.42, 1.26, 2.02, 'PR', 'spine')
    span(0.21, 0.25, -0.39, 0.39, 1.30, 1.98, 'PD', 'spine')
    # Chest plate segments
    span(-0.28, -0.24, -0.34, 0.34, 1.42, 1.98, 'MT', 'spine')
    span(-0.30, -0.28, -0.30, 0.30, 1.46, 1.94, 'MD', 'spine')
    span(-0.285, -0.275, -0.32, 0.32, 1.62, 1.70, 'ML', 'spine')  # band
    # Corrosion and damage
    sym(-0.305, -0.28, 0.18, 0.28, 1.52, 1.74, 'RU', 'spine')
    span(-0.31, -0.285, -0.08, 0.08, 1.78, 1.88, 'GP', 'spine')  # poison seep

    # ===== CHEST & SHOULDERS =====
    span(-0.26, 0.26, -0.46, 0.46, 1.96, 2.28, 'PR', 'chest')
    span(0.23, 0.27, -0.43, 0.43, 1.98, 2.26, 'PD', 'chest')
    sym(-0.28, -0.24, 0.46, 0.56, 2.00, 2.32, 'MT', 'chest')  # shoulder pads
    sym(-0.30, -0.28, 0.48, 0.54, 2.04, 2.28, 'MD', 'chest')
    sym(-0.295, -0.285, 0.47, 0.55, 2.14, 2.20, 'RU', 'chest')

    # ===== HEAD: skull-like helmet =====
    span(-0.30, 0.28, -0.32, 0.32, 2.28, 2.56, 'MT', 'head')
    span(-0.32, -0.30, -0.28, 0.28, 2.32, 2.52, 'BO', 'head')  # bone-like face
    span(0.28, 0.30, -0.29, 0.29, 2.30, 2.54, 'MD', 'head')  # back
    # Eye sockets - glowing
    sym(-0.33, -0.32, 0.12, 0.22, 2.40, 2.48, 'GT', 'head')
    sym(-0.335, -0.33, 0.14, 0.20, 2.42, 2.46, 'GD', 'head')
    # Forehead crest
    span(-0.32, -0.28, -0.08, 0.08, 2.52, 2.62, 'MD', 'head')
    span(-0.30, -0.26, -0.06, 0.06, 2.58, 2.64, 'MD', 'head')

    # ===== JAW: hinged, skeletal =====
    span(-0.28, -0.06, -0.24, 0.24, 2.18, 2.30, 'BO', 'jaw')
    span(-0.10, -0.06, -0.26, 0.26, 2.22, 2.26, 'BD', 'jaw')
    # Teeth
    for tx in (-0.18, -0.10, -0.02, 0.06, 0.14):
        span(-0.29, -0.24, tx - 0.02, tx + 0.02, 2.28, 2.34, 'BO', 'jaw')

    # ===== RIGHT ARM: massive club =====
    limb((-0.44, 0, 2.20), (-0.52, -0.04, 1.72), 0.24, 0.24, 'PR', 'armR.U')
    limb((-0.52, -0.04, 1.72), (-0.56, -0.08, 1.30), 0.22, 0.22, 'PR', 'armR.F')
    # Gauntlet
    span(-0.18, 0.12, -0.66, -0.46, 1.22, 1.38, 'MT', 'armR.F')
    # Club - heavy, spiked
    limb((-0.56, -0.08, 1.30), (-0.60, -0.12, 0.90), 0.14, 0.14, 'MD', 'club')
    limb((-0.60, -0.12, 0.90), (-0.60, -0.12, 0.74), 0.18, 0.10, 'MT', 'club')  # head
    # Spikes on club head
    for i, oz in enumerate([0.86, 0.80, 0.76]):
        K.spike((-0.60, -0.12, oz), (-0.70, -0.12, oz), 0.08, 0.08, 'MD', 'CL', 'club')

    # ===== LEFT ARM: poison lantern =====
    limb((0.44, 0, 2.20), (0.50, -0.04, 1.76), 0.24, 0.24, 'PR', 'armL.U')
    limb((0.50, -0.04, 1.76), (0.54, -0.08, 1.38), 0.22, 0.22, 'PR', 'armL.F')
    # Lantern cage
    span(-0.18, 0.18, 0.44, 0.64, 1.04, 1.42, 'CH', 'lantern')
    for ly in (0.46, 0.62):
        span(-0.16, 0.16, ly - 0.015, ly + 0.015, 1.06, 1.40, 'CH', 'lantern')
    for lx in (-0.14, 0.0, 0.14):
        span(lx - 0.015, lx + 0.015, 0.46, 0.62, 1.06, 1.40, 'CH', 'lantern')
    # Glowing core
    span(-0.12, 0.12, 0.50, 0.58, 1.10, 1.36, 'GT', 'lantern')
    span(-0.08, 0.08, 0.52, 0.56, 1.14, 1.32, 'GD', 'lantern')
    # Handle
    span(-0.04, 0.04, 0.52, 0.56, 1.42, 1.52, 'CH', 'lantern')

    # ===== CAPE: tattered, hanging =====
    span(0.22, 0.46, -0.38, 0.38, 1.46, 2.02, 'PD', 'cape')
    span(0.44, 0.48, -0.34, 0.34, 1.50, 1.98, 'PR', 'cape')
    # Tatters
    for cx in (-0.28, -0.10, 0.10, 0.28):
        span(0.46, 0.52, cx - 0.04, cx + 0.04, 1.48 - abs(cx) * 0.3, 1.54, 'PD', 'cape')

    # ===== CHAIN: dragging from chest =====
    limb((0, -0.18, 2.10), (0.14, -0.22, 1.92), 0.08, 0.08, 'CH', 'chain.1')
    limb((0.14, -0.22, 1.92), (0.22, -0.26, 1.68), 0.08, 0.08, 'CH', 'chain.2')
    # Chain links detail
    for i in range(3):
        box((0.07 * i, -0.18 - 0.04 * i, 2.10 - 0.14 * i), (0.06, 0.06, 0.04), 'CL', 'chain.1')

    # ===== DETAILS =====
    # Prison number on chest
    span(-0.305, -0.28, -0.14, 0.14, 2.06, 2.14, 'BO', 'chest')
    span(-0.308, -0.305, -0.11, -0.08, 2.08, 2.12, 'MD', 'chest')  # "6"
    span(-0.308, -0.305, -0.03, 0.0, 2.08, 2.12, 'MD', 'chest')    # "6"
    span(-0.308, -0.305, 0.05, 0.08, 2.08, 2.12, 'MD', 'chest')    # "6"
    
    # Rust and corrosion everywhere
    for sx, s in K.sides():
        span(-0.16, -0.12, 0.32 * sx, 0.35 * sx, 0.84, 1.02, 'RU', f'legU.{s}')
        span(0.24, 0.26, -0.42 * sx, -0.32 * sx, 1.98, 2.20, 'RS', 'chest')
    
    # Poison drips on lantern
    for dz in (1.04, 0.98, 0.92):
        span(dz - 0.02, dz, 0.50, 0.58, 1.04, 1.08, 'GP', 'lantern')


# ===== ANIMATION =====
RIG = dict(pelvis='hips', spine='spine', head='chest',
           thigh='legU.%', shin='legF.%', foot='foot.%',
           armL=('armL.U', 'armL.F'), armR=('armR.U', 'armR.F'),
           L1=0.48, L2=0.42, toe=0.30, heel=0.16, ankle=0.18, hip=0.20)
WALK = dict(stride=18, duty=0.68)


def _heavy(p, club=-12, lantern=-8, jaw=0):
    """Club arm down, lantern held up, hunched posture"""
    M.add(p, 'armR.U', (club, 10, 0))
    M.add(p, 'armR.F', (-8, 0, 0))
    M.add(p, 'armL.U', (lantern, -12, 0))
    M.add(p, 'armL.F', (-14, 0, 0))
    M.add(p, 'chest', (18, 0, 0))
    M.add(p, 'head', (-12, 0, 0))
    p['jaw'] = (jaw, 0, 0)
    return p


def _trail(f, period, amp):
    """Cape and chain follow behind"""
    ph = TAU * f / period
    return {'cape': (amp * S(ph + 1.2), 0, 0.8 * amp * S(ph + 0.6)),
            'chain.1': (1.2 * amp * S(ph + 1.5), 0, 0),
            'chain.2': (1.6 * amp * S(ph + 2.0), 0, 0)}


def idle(f):
    ph = TAU * f / 200
    br = S(TAU * f / 120)  # breathing
    lg = S(TAU * f / 160) * EASE(CL(1 - abs(f - 140) / 30))  # lantern lift
    p = {'hips': (2 + 1.5 * br, 0, 0),
         'spine': (3 * S(ph + 0.4), 0, 2 * S(ph)),
         'root_loc': (0, 0, -0.015 - 0.008 * br)}
    _heavy(p, club=-12 + 4 * S(ph + 0.3), lantern=-8 - 12 * lg, jaw=8 * abs(br))
    M.stance(p, RIG)
    p.update(_trail(f, 200, 6))
    return p


def walk(f):
    p = M.biped(f / 68, RIG, knee_swing=44, knee_load=16, lean=16, pelvis_lean=5,
                sway=0.04, yaw=8, roll=5, arm=18, arm_scale=(1.3, 0.4), head_bob=2, **WALK)
    _heavy(p, club=-12, lantern=-8)
    p.update(_trail(f, 68, 12))
    return p


def _turn(f, sgn):
    u = EASE(CL(f / 48))
    p = M.biped(f / 24, RIG, stride=8, knee_swing=36, knee_load=10, duty=0.65, lean=14,
                sway=0.03, yaw=6, roll=4, arm=12, arm_scale=(1.2, 0.4), head_bob=1.5)
    _heavy(p)
    p['root'] = (0, 0, sgn * 42 * u)
    M.add(p, 'chest', (0, 0, sgn * 14 * S(math.pi * u)))
    M.add(p, 'head', (0, 0, sgn * 18 * S(math.pi * u)))
    p.update(_trail(f, 48, 10))
    return p


def turn_l(f):
    return _turn(f, 1)


def turn_r(f):
    return _turn(f, -1)


def attack(f):  # Club smash
    w = EASE(CL(f / 24))
    st = EASE(CL((f - 24) / 14))
    r = EASE(CL((f - 40) / 38))
    wind = w * (1 - st)
    hit = st * (1 - r)
    p = {'hips': (4 * wind - 6 * hit, 0, -8 * wind),
         'spine': (6 * wind - 10 * hit, 0, -12 * wind + 14 * hit),
         'chest': (18 + 12 * wind - 16 * hit, 0, 0),
         'head': (-12 - 6 * wind + 8 * hit, 0, 0),
         'armR.U': (-12 - 68 * wind + 20 * hit, 10 + 30 * wind - 24 * hit, 0),
         'armR.F': (-8 - 32 * wind + 10 * hit, 0, 0),
         'club': (-12 * wind + 18 * hit, 0, 0),
         'armL.U': (-8 - 16 * wind + 12 * hit, -12 + 8 * wind, 0),
         'armL.F': (-14 + 6 * wind, 0, 0),
         'jaw': (12 * hit, 0, 0),
         'root_loc': (0, 0.04 * wind - 0.06 * hit, -0.015 - 0.08 * wind - 0.05 * hit)}
    step = S(math.pi * CL(f / 24))
    M.stance(p, RIG, feet=(0.12 * wind, 0), lift=(0.06 * step, 0))
    p.update(_trail(f, 40, 8 + 18 * hit))
    return p


def attack2(f):  # Poison spray from lantern
    w = EASE(CL(f / 28))
    sp = 1.0 if 32 <= f <= 44 else 0.0
    r = EASE(CL((f - 44) / 32))
    wind = w * (1 - r)
    shake = S(TAU * f / 4) * sp
    p = {'hips': (3 * wind, 0, 0),
         'spine': (4 * wind, 0, 8 * wind),
         'chest': (18 + 8 * wind + 2 * shake, 0, 0),
         'head': (-12 - 6 * wind + 3 * shake, 0, 0),
         'armR.U': (-12 + 8 * wind, 10 - 8 * wind, 0),
         'armR.F': (-8, 0, 0),
         'armL.U': (-8 - 52 * wind + 3 * shake, -12 - 18 * wind, 0),
         'armL.F': (-14 - 28 * wind + 4 * shake, 0, 0),
         'lantern': (6 * shake, 0, 0),
         'jaw': (14 * sp, 0, 0),
         'root_loc': (0, 0.03 * wind, -0.015 - 0.04 * wind)}
    M.stance(p, RIG, feet=(0.08 * wind, 0))
    p.update(_trail(f, 36, 6 + 14 * sp))
    return p


def hit(f):
    k = EASE(f / 8) if f < 8 else max(0.0, 1 - EASE((f - 8) / 38))
    sw = S(TAU * f / 10) * max(0.0, 1 - f / 46)
    p = {'hips': (-8 * k, 0, 4 * sw),
         'spine': (-12 * k, 0, 6 * sw),
         'chest': (18 - 26 * k, 0, 0),
         'head': (-12 - 18 * k, 0, -8 * sw),
         'armR.U': (-12 + 24 * k, 10 + 28 * k, 0),
         'armR.F': (-8 - 18 * k, 0, 0),
         'armL.U': (-8 + 22 * k, -12 - 20 * k, 0),
         'armL.F': (-14 - 16 * k, 0, 0),
         'jaw': (16 * k, 0, 0),
         'root_loc': (0, 0.07 * k, -0.015 - 0.06 * k)}
    M.stance(p, RIG, pitch=(-8 * k, -6 * k))
    p.update(_trail(f, 20, 22 * max(0.3, 1 - f / 46)))
    return p


def death(f):
    j = EASE(f / 12) if f < 12 else max(0.0, 1 - EASE(CL((f - 12) / 24)))
    c = EASE(CL((f - 34) / 70))
    tw = S(TAU * f / 16) * max(0.0, 1 - f / 50)
    p = {'hips': (-6 * j + 12 * c, 0, 8 * tw),
         'spine': (-14 * j + 28 * c, 0, 12 * tw),
         'chest': (18 - 32 * j + 64 * c, 0, 0),
         'head': (-12 - 24 * j + 18 * c, 0, -14 * tw),
         'armR.U': (-12 + 18 * j - 52 * c, 10 + 34 * j + 12 * c, 0),
         'armR.F': (-8 - 24 * j - 8 * c, 0, 0),
         'club': (18 * c, 0, 0),
         'armL.U': (-8 + 20 * j - 68 * c, -12 - 28 * j - 8 * c, 0),
         'armL.F': (-14 - 20 * j - 14 * c, 0, 0),
         'jaw': (18 * j + 12 * c, 0, 0),
         'root_loc': (0, -0.28 * c, -0.015 - 0.08 * j - 0.48 * c)}
    M.stance(p, RIG, pitch=(68 * c, 64 * c))
    p.update(_trail(f, 28, 16 * (1 - 0.7 * c)))
    return p


def special(f):  # Toxic explosion - rears back, then unleashes
    w = EASE(CL(f / 40))
    ch = EASE(CL((f - 40) / 44))
    ex = EASE(CL((f - 84) / 14))
    r = EASE(CL((f - 100) / 50))
    wind = w * (1 - ch)
    charge = ch * (1 - ex)
    burst = ex * (1 - r)
    tr = S(TAU * f / 6) * (1.0 if 60 <= f < 84 else 0.0)
    p = {'hips': (8 * wind - 12 * charge + 6 * burst, 0, 4 * tr),
         'spine': (10 * wind - 18 * charge + 12 * burst, 0, 6 * tr),
         'chest': (18 + 16 * wind - 28 * charge + 18 * burst, 0, 0),
         'head': (-12 - 14 * wind + 22 * charge - 16 * burst, 0, 8 * tr),
         'armR.U': (-12 - 34 * wind + 18 * charge - 24 * burst, 10 + 38 * wind + 24 * charge + 32 * burst, 0),
         'armR.F': (-8 - 28 * wind + 12 * charge, 0, 0),
         'armL.U': (-8 - 46 * wind + 26 * charge - 28 * burst, -12 + 32 * wind - 48 * charge - 36 * burst, 0),
         'armL.F': (-14 - 36 * wind + 16 * charge, 0, 0),
         'jaw': (8 * charge + 22 * burst, 0, 0),
         'root_loc': (0, -0.04 * wind + 0.06 * charge - 0.03 * burst, -0.015 - 0.06 * wind + 0.04 * charge - 0.08 * burst)}
    M.stance(p, RIG, pitch=(16 * charge, 16 * charge))
    p.update(_trail(f, 32, 8 + 16 * abs(tr) + 24 * burst))
    return p


def spawn(f):
    r = 1 - EASE(CL((f - 18) / 66))
    sh = S(TAU * f / 8) * EASE(CL(1 - abs(f - 90) / 18))
    st = EASE(CL((f - 80) / 16)) * (1 - EASE(CL((f - 100) / 18)))
    p = {'hips': (10 * r, 0, 6 * sh),
         'spine': (18 * r, 0, 8 * sh),
         'chest': (18 + 52 * r, 0, 0),
         'head': (-12 + 8 * r - 8 * st, 0, 12 * sh),
         'armR.U': (-12 - 64 * r + 12 * st, 10 + 16 * r, 0),
         'armR.F': (-8 - 22 * r, 0, 0),
         'armL.U': (-8 - 54 * r + 10 * st, -12 - 12 * r, 0),
         'armL.F': (-14 - 18 * r, 0, 0),
         'jaw': (12 * r, 0, 0),
         'root_loc': (0, -0.22 * r, -0.015 - 0.42 * r)}
    M.stance(p, RIG, pitch=(64 * r, 62 * r))
    p.update(_trail(f, 36, 8 + 18 * abs(sh)))
    return p


MOB['speeds'] = {'Walk': M.studs_per_second(RIG, WALK['stride'], WALK['duty'], 68, STUDS)}
CLIPS = {'Idle': (200, idle), 'Walk': (68, walk),
         'TurnL': (48, turn_l), 'TurnR': (48, turn_r),
         'Attack': (78, attack), 'Attack2': (76, attack2), 'Hit': (46, hit),
         'Death': (140, death), 'Special': (150, special), 'Spawn': (118, spawn)}
