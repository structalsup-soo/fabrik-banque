# GATE GUARDIAN: iron-clad keeper of a door. Huge shoulders, spread stance, tower shield, halberd,
# horned helm with a red plume, a ring of keys at the belt. Mob made by the dozen: 7 studs.
# Units: metres, Z up, front = -Y, the mob's left = +X (shield side). STUDS 3.2. Clips at 60 fps.
import math
import motion as M
S, C_, TAU = math.sin, math.cos, math.tau
EASE = lambda u: u * u * (3 - 2 * u)
CL = lambda u: max(0.0, min(1.0, u))

NAME = 'GateGuardian'
STUDS = 3.2
FPS = 60

PALETTE = dict(
    IR='454a56', ID='23262d', IL='6a7080',        # iron: main, deep, light edge
    GO='d2a93a', GD='8c6a1c',                     # gold trim, old gold
    RD='9a1e1e', RS='5a1010',                     # red cloth, dark red
    EY='ff5a1a', EG='ffc04a',                     # glow: slit, pupils
    BO='ddd5bb', BD='9a927c',                     # horn bone
    LE='54392a',                                  # leather
    BL='c4ccd8', SB='838b9c')                     # steel
GLOW = {'EY', 'EG'}
NOSTUD = ('BL', 'SB', 'BO', 'BD', 'GO', 'GD', 'EY', 'EG')

MOB = dict(
    id='gate_guardian', name='GATE GUARDIAN', accent='#d2a93a', kind='mob',
    tag='gardien de porte · 7,2 studs',
    weapon=['halberd'],
    hits={
        'Attack': dict(win=(30, 44), shape='cone', deg=150, note='grand balayage de hallebarde'),
        'Attack2': dict(win=(34, 54), shape='line', w=3.2, range=14, note='onde de choc du bouclier'),
        'Special': dict(win=(52, 68), shape='circle', range=7.5, note='toupie de hallebarde'),
    },
    moves={
        'Idle': "jambes écartées, bras ouverts, il respire par les épaules ; de temps en temps il cogne le talon de sa hallebarde au sol, comme on frappe à une porte",
        'Walk': "marche lourde en canard, épaules larges qui roulent, bouclier qui avance en premier",
        'Run': "charge penchée en avant, bouclier devant, hallebarde traînée en arrière",
        'TurnL': "pivote sur ses talons, l'épaule en tête, le bouclier balaie le passage",
        'TurnR': "pivote sur ses talons, la hallebarde tourne comme une barrière",
        'Attack': "la hallebarde part loin derrière l'épaule, il se tord, puis un balayage horizontal en travers de tout le passage",
        'Attack2': "le bras du bouclier se dresse au-dessus de la tête puis écrase le bouclier au sol : une onde de choc file droit devant",
        'Hit': "le bouclier se lève d'instinct, la tête claque en arrière, le plumet fouette",
        'Death': "il se fige à son poste, ses mains lâchent peu à peu bouclier puis hallebarde, et il s'abat raide en arrière comme une porte qui tombe",
        'Special': "il s'accroupit large, bondit et tourne sur lui-même, hallebarde et bouclier tendus : une toupie qui nettoie tout autour",
        'Spawn': "statue agenouillée devant la porte : la tête se relève, il s'arrache du sol en s'appuyant sur sa hallebarde, cogne le talon par terre et ouvre les bras en grand",
    })
MOB['voice'] = dict(cry='grind', matter='stone', step='stone', weapon='slash',
                    spawn='rise', death='echo', treat='doubled')   # a statue that tears itself off the floor; stone dragged on stone
MOB['fx'] = dict(style='rock', death='crumble')

BONES = [('root', (0, 0, 0), (0, 0, 0.3), None),
         ('hips', (0, 0, 0.92), (0, 0, 1.04), 'root'),
         ('spine', (0, 0, 1.00), (0, 0, 1.32), 'hips'),
         ('chest', (0, 0, 1.30), (0, 0, 1.56), 'spine'),
         ('head', (0, -0.02, 1.52), (0, -0.02, 1.80), 'chest'),
         ('plume', (0, 0.10, 1.80), (0, 0.40, 1.62), 'head'),
         ('pauld.L', (0.64, 0, 1.56), (0.84, 0, 1.56), 'chest'),
         ('pauld.R', (-0.64, 0, 1.56), (-0.84, 0, 1.56), 'chest'),
         ('armR.U', (-0.66, 0, 1.46), (-0.76, -0.02, 1.12), 'chest'),
         ('armR.F', (-0.76, -0.02, 1.12), (-0.78, -0.10, 0.80), 'armR.U'),
         ('halberd', (-0.78, -0.10, 0.78), (-0.78, -0.10, 1.90), 'armR.F'),
         ('armL.U', (0.66, 0, 1.46), (0.76, -0.02, 1.12), 'chest'),
         ('armL.F', (0.76, -0.02, 1.12), (0.78, -0.10, 0.80), 'armL.U'),
         ('shield', (0.78, -0.10, 0.78), (0.86, -0.30, 0.95), 'armL.F'),
         ('cape', (0, 0.26, 1.56), (0, 0.34, 0.70), 'chest'),
         ('tabard', (0, -0.22, 1.02), (0, -0.24, 0.50), 'hips'),
         ('keys.1', (0.30, -0.22, 1.04), (0.32, -0.23, 0.86), 'hips'),
         ('keys.2', (0.32, -0.23, 0.86), (0.34, -0.24, 0.66), 'keys.1')]

for s, sx in (('L', 1), ('R', -1)):
    BONES += [(f'legU.{s}', (0.30 * sx, 0, 0.92), (0.30 * sx, 0, 0.50), 'hips'),
              (f'legF.{s}', (0.30 * sx, 0, 0.50), (0.30 * sx, 0, 0.14), f'legU.{s}'),
              (f'foot.{s}', (0.30 * sx, 0, 0.14), (0.30 * sx, -0.16, 0.0), f'legF.{s}')]


def build(K):
    span, sym, limb, box, spike = K.span, K.sym, K.limb, K.box, K.spike

    # ===== LEGS: wide, armoured, spiked knees =====
    for sx, s in K.sides():
        u, f, ft = f'legU.{s}', f'legF.{s}', f'foot.{s}'
        span(-0.17, 0.17, 0.17 * sx, 0.43 * sx, 0.50, 0.95, 'IR', u)
        span(-0.21, -0.17, 0.19 * sx, 0.41 * sx, 0.58, 0.92, 'IL', u)
        span(-0.22, -0.20, 0.23 * sx, 0.37 * sx, 0.66, 0.70, 'GO', u)
        box((0.30 * sx, -0.20, 0.50), (0.24, 0.12, 0.20), 'GO', u)
        spike((0.30 * sx, -0.25, 0.50), (0, -1, 0.25), 0.18, 0.09, 'GD', 'BL', u)
        span(-0.14, 0.15, 0.19 * sx, 0.41 * sx, 0.16, 0.50, 'IR', f)
        span(-0.19, -0.14, 0.20 * sx, 0.40 * sx, 0.20, 0.46, 'IL', f)
        span(-0.195, -0.145, 0.20 * sx, 0.40 * sx, 0.30, 0.33, 'GO', f)
        span(0.14, 0.20, 0.22 * sx, 0.38 * sx, 0.22, 0.46, 'ID', f)
        span(-0.38, 0.15, 0.14 * sx, 0.46 * sx, 0.0, 0.14, 'ID', ft)
        span(-0.42, -0.34, 0.16 * sx, 0.44 * sx, 0.0, 0.10, 'IL', ft)
        for tx in (0.22, 0.30, 0.38):
            spike((tx * sx, -0.42, 0.06), (0, -1, 0), 0.10, 0.06, 'IL', 'BL', ft)
        span(-0.20, 0.10, 0.20 * sx, 0.40 * sx, 0.12, 0.18, 'IR', ft)

    # ===== HIPS, BELT, TASSETS =====
    span(-0.20, 0.20, -0.36, 0.36, 0.88, 1.04, 'ID', 'hips')
    span(-0.22, 0.22, -0.38, 0.38, 1.00, 1.10, 'LE', 'hips')
    span(-0.26, -0.22, -0.11, 0.11, 1.01, 1.09, 'GO', 'hips')
    span(-0.265, -0.255, -0.05, 0.05, 1.03, 1.07, 'ID', 'hips')
    sym(-0.20, 0.20, 0.44, 0.51, 0.66, 1.00, 'IL', 'hips')
    sym(-0.20, 0.20, 0.51, 0.54, 0.74, 0.98, 'GO', 'hips')
    span(0.17, 0.24, -0.30, 0.30, 0.74, 1.00, 'RS', 'hips')

    # ===== TORSO =====
    span(-0.20, 0.20, -0.34, 0.34, 1.04, 1.34, 'ID', 'spine')
    for z in (1.08, 1.16, 1.24):
        span(-0.24, -0.20, -0.30, 0.30, z, z + 0.06, 'IL', 'spine')
    span(-0.26, 0.26, -0.50, 0.50, 1.30, 1.60, 'IR', 'chest')
    span(-0.30, -0.26, -0.42, 0.42, 1.34, 1.58, 'IL', 'chest')
    span(-0.315, -0.30, -0.16, 0.16, 1.38, 1.56, 'GO', 'chest')       # the door
    span(-0.322, -0.315, -0.10, 0.10, 1.38, 1.50, 'RS', 'chest')
    span(-0.326, -0.322, -0.015, 0.015, 1.38, 1.50, 'GO', 'chest')
    span(-0.322, -0.315, -0.10, 0.10, 1.50, 1.52, 'GO', 'chest')
    limb((-0.46, -0.32, 1.57), (0.42, -0.32, 1.33), 0.07, 0.03, 'LE', 'chest')
    for rx_ in (-0.30, 0.0, 0.30):
        box((rx_, -0.335, 1.45 - 0.0 * rx_ + 0.0), (0.05, 0.03, 0.05), 'GO', 'chest')
    span(0.20, 0.28, -0.46, 0.46, 1.32, 1.58, 'ID', 'chest')
    for z in (1.36, 1.50):
        spike((0, 0.28, z), (0, 1, 0.6), 0.08, 0.08, 'ID', 'IL', 'chest')
    span(-0.14, 0.14, -0.16, 0.16, 1.56, 1.64, 'ID', 'chest')          # gorget

    # ===== PAULDRONS: huge, layered, spiked =====
    for sx, s in K.sides():
        p = f'pauld.{s}'
        span(-0.30, 0.30, 0.46 * sx, 0.90 * sx, 1.52, 1.66, 'IR', p)
        span(-0.34, 0.34, 0.52 * sx, 0.98 * sx, 1.42, 1.54, 'IL', p)
        span(-0.36, 0.36, 0.60 * sx, 1.02 * sx, 1.32, 1.44, 'IR', p)
        span(-0.35, -0.30, 0.50 * sx, 0.96 * sx, 1.44, 1.52, 'GO', p)
        spike((0.64 * sx, -0.10, 1.66), (0.35 * sx, 0, 1), 0.34, 0.14, 'GD', 'BL', p)
        spike((0.84 * sx, 0.10, 1.66), (0.55 * sx, 0, 1), 0.26, 0.11, 'GD', 'BL', p)
        spike((1.00 * sx, 0, 1.46), (1 * sx, 0, 0.1), 0.18, 0.10, 'GD', 'BL', p)

    # ===== HEAD: horned great helm =====
    span(-0.26, 0.22, -0.24, 0.24, 1.58, 1.80, 'IR', 'head')
    span(-0.30, -0.26, -0.20, 0.20, 1.60, 1.76, 'ID', 'head')
    span(-0.31, -0.30, -0.18, 0.18, 1.68, 1.73, 'EY', 'head')
    sym(-0.315, -0.31, 0.05, 0.12, 1.69, 1.72, 'EG', 'head')
    span(-0.32, -0.30, -0.03, 0.03, 1.74, 1.80, 'IL', 'head')           # nasal ridge
    sym(-0.28, 0.0, 0.22, 0.27, 1.56, 1.72, 'IL', 'head')
    span(-0.31, -0.28, -0.10, 0.10, 1.60, 1.66, 'IL', 'head')
    for gx in (-0.06, 0.0, 0.06):
        span(-0.316, -0.30, gx - 0.010, gx + 0.010, 1.605, 1.655, 'ID', 'head')
    span(-0.26, 0.22, -0.26, 0.26, 1.78, 1.82, 'GO', 'head')            # crown band
    for sx, s in K.sides():
        spike((0.20 * sx, 0.0, 1.76), (1 * sx, -0.1, 0.35), 0.26, 0.12, 'BO', 'BD', 'head')
        spike((0.44 * sx, -0.02, 1.83), (0.25 * sx, -0.4, 1), 0.18, 0.09, 'BO', 'BD', 'head')
    span(0.06, 0.30, -0.04, 0.04, 1.80, 1.92, 'RD', 'plume')
    span(0.20, 0.42, -0.04, 0.04, 1.70, 1.84, 'RD', 'plume')
    span(0.34, 0.56, -0.035, 0.035, 1.60, 1.74, 'RS', 'plume')
    span(0.50, 0.66, -0.03, 0.03, 1.50, 1.62, 'RS', 'plume')

    # ===== ARMS =====
    for sx, s in K.sides():
        u, f = f'arm{"L" if sx > 0 else "R"}.U', f'arm{"L" if sx > 0 else "R"}.F'
        limb((0.66 * sx, 0, 1.46), (0.76 * sx, -0.02, 1.12), 0.26, 0.26, 'IR', u)
        box((0.80 * sx, -0.02, 1.12), (0.22, 0.28, 0.22), 'IL', u)
        spike((0.86 * sx, 0.04, 1.12), (1 * sx, 0.3, 0), 0.20, 0.10, 'GD', 'BL', u)
        limb((0.76 * sx, -0.02, 1.12), (0.78 * sx, -0.10, 0.84), 0.23, 0.23, 'ID', f)
        span(-0.16, 0.10, 0.66 * sx, 0.90 * sx, 0.92, 1.02, 'GO', f)
        span(-0.20, 0.06, 0.68 * sx, 0.88 * sx, 1.00, 1.10, 'IL', f)
        box((0.78 * sx, -0.11, 0.76), (0.22, 0.24, 0.18), 'IR', f)
        for fx in (-0.06, 0.0, 0.06):
            box((0.78 * sx + fx, -0.24, 0.74), (0.045, 0.06, 0.12), 'IL', f)

    # ===== HALBERD (right hand) =====
    cx = -0.78
    K.cyl((cx, -0.11, 0.55), (cx, -0.11, 1.95), 0.035, 'LE', 'halberd')
    for z in (0.62, 1.50, 1.64):
        K.cyl((cx, -0.11, z), (cx, -0.11, z + 0.07), 0.055, 'GO', 'halberd')
    spike((cx, -0.11, 0.55), (0, 0, -1), 0.10, 0.08, 'SB', 'BL', 'halberd')
    box((cx - 0.26, -0.11, 1.78), (0.50, 0.05, 0.38), 'BL', 'halberd')
    box((cx - 0.54, -0.11, 1.78), (0.06, 0.07, 0.44), 'SB', 'halberd')
    box((cx - 0.32, -0.11, 1.62), (0.34, 0.04, 0.12), 'SB', 'halberd')
    box((cx + 0.17, -0.11, 1.74), (0.20, 0.05, 0.14), 'SB', 'halberd')
    spike((cx, -0.11, 1.95), (0, 0, 1), 0.30, 0.08, 'SB', 'BL', 'halberd')
    sym_y = [(-0.26, 'GO')]
    box((cx - 0.30, -0.14, 1.78), (0.10, 0.03, 0.10), 'RD', 'halberd')

    # ===== TOWER SHIELD (left hand) =====
    span(-0.34, -0.26, 0.50, 1.22, 0.40, 1.46, 'IR', 'shield')
    span(-0.36, -0.34, 0.50, 1.22, 1.42, 1.48, 'GO', 'shield')
    span(-0.36, -0.34, 0.50, 1.22, 0.38, 0.44, 'GO', 'shield')
    span(-0.36, -0.34, 0.48, 0.54, 0.40, 1.46, 'GO', 'shield')
    span(-0.36, -0.34, 1.18, 1.24, 0.40, 1.46, 'GO', 'shield')
    span(-0.365, -0.35, 0.80, 0.92, 0.48, 1.40, 'RD', 'shield')
    span(-0.365, -0.35, 0.58, 1.14, 0.86, 0.98, 'RD', 'shield')
    box((0.86, -0.38, 0.92), (0.26, 0.10, 0.26), 'GO', 'shield')
    spike((0.86, -0.42, 0.92), (0, -1, 0), 0.30, 0.16, 'GD', 'BL', 'shield')
    for rx_, rz_ in ((0.56, 1.38), (1.16, 1.38), (0.56, 0.48), (1.16, 0.48)):
        spike((rx_, -0.36, rz_), (0, -1, 0), 0.10, 0.07, 'GD', 'BL', 'shield')
    span(-0.26, -0.20, 0.52, 1.20, 1.30, 1.40, 'ID', 'shield')

    # ===== CAPE, TABARD, KEYS =====
    span(0.24, 0.30, -0.42, 0.42, 0.90, 1.54, 'RS', 'cape')
    for i, cxp in enumerate((-0.35, -0.175, 0.0, 0.175, 0.35)):
        z0 = 0.62 + 0.08 * (i % 2) - 0.06 * (i == 2)
        span(0.24, 0.30, cxp - 0.085, cxp + 0.085, z0, 0.92, 'RS', 'cape')
        span(0.235, 0.305, cxp - 0.085, cxp + 0.085, z0, z0 + 0.04, 'GD', 'cape')
    span(0.30, 0.33, -0.30, 0.30, 1.30, 1.50, 'RD', 'cape')
    span(-0.26, -0.22, -0.18, 0.18, 0.46, 1.02, 'RD', 'tabard')
    span(-0.265, -0.225, -0.18, 0.18, 0.46, 0.52, 'GO', 'tabard')
    span(-0.275, -0.265, -0.07, 0.07, 0.68, 0.90, 'GO', 'tabard')
    span(-0.285, -0.275, -0.04, 0.04, 0.68, 0.82, 'RS', 'tabard')
    box((0.30, -0.22, 1.00), (0.10, 0.04, 0.10), 'GO', 'keys.1')
    limb((0.30, -0.22, 1.00), (0.32, -0.23, 0.86), 0.04, 0.04, 'IL', 'keys.1')
    box((0.32, -0.23, 0.86), (0.12, 0.05, 0.12), 'GO', 'keys.2')
    limb((0.32, -0.23, 0.86), (0.34, -0.24, 0.66), 0.05, 0.05, 'GD', 'keys.2')
    box((0.34, -0.24, 0.64), (0.14, 0.05, 0.10), 'GO', 'keys.2')
    box((0.34, -0.24, 0.58), (0.05, 0.05, 0.08), 'GO', 'keys.2')


# ===== ANIMATION =====
RIG = dict(pelvis='hips', spine='spine', head='head',
           thigh='legU.%', shin='legF.%', foot='foot.%',
           armL=('armL.U', 'armL.F'), armR=('armR.U', 'armR.F'),
           L1=0.42, L2=0.36, toe=0.52, heel=0.16, ankle=0.14, hip=0.30)
WALK = dict(stride=22, duty=0.64)
RUN = dict(stride=28, duty=0.40)


def _guard(p, open_=1.0, shield=0.0, hal=0.0):
    """Wide guard: elbows out, halberd up on the right, shield forward on the left."""
    M.add(p, 'armR.U', (-6 - 14 * hal, 20 * open_, 0))
    M.add(p, 'armR.F', (-10, 0, 0))
    M.add(p, 'armL.U', (-10 - 30 * shield, -20 * open_ - 8 * shield, 0))
    M.add(p, 'armL.F', (-14 - 20 * shield, 0, 0))
    M.add(p, 'chest', (6, 0, 0))
    M.add(p, 'head', (-4, 0, 0))
    return p


def _sec(f, period, amp, ph0=0.0):
    """Plume, cape, tabard and keys trail the body."""
    ph = TAU * f / period + ph0
    return {'plume': (amp * 1.6 * S(ph + 1.0), 0, amp * 0.6 * S(ph)),
            'cape': (amp * S(ph + 1.3), 0, 0.5 * amp * S(ph + 0.5)),
            'tabard': (-amp * 0.9 * S(ph + 0.9), 0, 0),
            'keys.1': (amp * 1.8 * S(ph + 0.2), amp * S(ph + 0.8), 0),
            'keys.2': (amp * 2.4 * S(ph + 0.9), 0, 0),
            'pauld.L': (0, -amp * 0.5 * S(ph), 0),
            'pauld.R': (0, amp * 0.5 * S(ph + 0.4), 0)}


def idle(f):
    br = S(TAU * f / 90)
    sw = S(TAU * f / 180)
    w = EASE(CL((f - 100) / 20)) * (1 - EASE(CL((f - 122) / 7)))          # halberd lifted
    k = max(0.0, EASE(CL((f - 122) / 3)) * (1 - EASE(CL((f - 125) / 28))))  # the knock
    p = {'hips': (1.5 * br, 0, 1.5 * sw),
         'spine': (2 * br, 0, -2.5 * sw),
         'chest': (2.5 * br, 0, 0),
         'head': (-2 * br - 4 * k + 5 * w, 0, 5 * S(TAU * f / 180 + 0.9)),
         'root_loc': (0, 0, -0.012 - 0.01 * br - 0.02 * k)}
    _guard(p, open_=1.0 + 0.12 * br, shield=0.1 + 0.1 * br, hal=0)
    M.add(p, 'armR.U', (-52 * w + 14 * k, 8 * w, 0))
    M.add(p, 'armR.F', (-20 * w, 0, 0))
    M.add(p, 'halberd', (6 * k * S(TAU * f / 6), 0, 0))
    M.add(p, 'pauld.L', (0, 3 * br, 0))
    M.add(p, 'pauld.R', (0, -3 * br, 0))
    M.stance(p, RIG)
    p.update({k_: v for k_, v in _sec(f, 90, 5).items() if k_ not in p})
    return p


def walk(f):
    p = M.biped(f / 60, RIG, knee_swing=44, knee_load=14, lean=8, pelvis_lean=3, sway=0.05, yaw=7,
                roll=6, arm=14, arm_scale=(0.6, 0.35), head_bob=2, **WALK)
    _guard(p, 1.0, 0.25)
    p.update({k_: v for k_, v in _sec(f, 60, 9).items() if k_ not in p})
    return p


def run(f):
    p = M.biped(f / 38, RIG, knee_swing=62, knee_load=22, lean=22, pelvis_lean=4, sway=0.04, yaw=8,
                roll=5, arm=22, arm_scale=(0.5, 0.5), flight=0.07, head_bob=3, **RUN)
    _guard(p, 1.2, 0.6, hal=0.5)
    M.add(p, 'armR.U', (30, 0, 0))
    p.update({k_: v for k_, v in _sec(f, 38, 16).items() if k_ not in p})
    return p


def _turn(f, sgn):
    u = EASE(CL(f / 44))
    p = M.biped(f / 22, RIG, stride=8, knee_swing=34, knee_load=12, duty=0.65, lean=8, sway=0.03,
                yaw=5, roll=4, arm=10, arm_scale=(0.5, 0.3), head_bob=1.5)
    _guard(p, 1.2, 0.3)
    p['root'] = (0, 0, sgn * 44 * u)
    M.add(p, 'chest', (0, 0, sgn * 18 * S(math.pi * u)))
    M.add(p, 'head', (0, 0, sgn * 24 * S(math.pi * u)))
    M.add(p, 'armR.U', (0, 18 * S(math.pi * u) * (1 + sgn) / 2, 0))
    p.update({k_: v for k_, v in _sec(f, 44, 10 * S(math.pi * u) + 4, sgn).items() if k_ not in p})
    return p


def turn_l(f):
    return _turn(f, 1)


def turn_r(f):
    return _turn(f, -1)


def attack(f):  # wide level sweep of the halberd
    w = EASE(CL(f / 26))
    st = EASE(CL((f - 26) / 11))
    r = EASE(CL((f - 38) / 34))
    wind = w * (1 - st)
    hit = st * (1 - r)
    # yaw: negative winds the body toward the halberd side (right), positive sweeps across to the left
    p = {'hips': (0, 0, -22 * wind + 30 * hit),
         'spine': (0, 0, -30 * wind + 40 * hit),
         'chest': (8 + 6 * wind, 0, -12 * wind + 18 * hit),
         'head': (-8, 0, 28 * wind - 40 * hit),
         'armR.U': (-14 - 78 * wind - 20 * hit, 32 + 44 * wind + 8 * hit - 46 * hit, 0),
         'armR.F': (-10 - 14 * wind, 0, 0),
         'halberd': (0, 0, 0),
         'armL.U': (-10 - 40 * wind - 20 * hit, -18 - 24 * wind + 10 * hit, 0),
         'armL.F': (-14 - 10 * wind, 0, 0),
         'root_loc': (0, 0.06 * wind - 0.14 * hit, -0.02 - 0.07 * wind)}
    step = S(math.pi * CL((f - 14) / 28))
    M.stance(p, RIG, feet=(0.04 * wind + 0.22 * hit, -0.12 * hit), lift=(0.0, 0.06 * step))
    p.update({k_: v for k_, v in _sec(f, 36, 5 + 22 * hit, 0.3).items() if k_ not in p})
    return p


def attack2(f):  # shield hoisted overhead, slammed into the ground
    w = EASE(CL(f / 30))
    st = EASE(CL((f - 30) / 9))
    r = EASE(CL((f - 46) / 20))
    wind = w * (1 - st)
    hit = st * (1 - r)
    sh = S(TAU * f / 4) * (1.0 if 39 <= f <= 54 else 0.0) * (1 - r)
    p = {'hips': (-4 * wind + 8 * hit, 0, 8 * wind),
         'spine': (-10 * wind + 20 * hit, 0, 10 * wind),
         'chest': (6 - 10 * wind + 16 * hit, 0, 0),
         'head': (-4 + 12 * wind - 18 * hit, 0, 0),
         'armL.U': (-10 - 150 * wind - 6 * hit + 4 * sh, -20 + 6 * wind + 8 * hit, 0),
         'armL.F': (-14 - 30 * wind - 6 * hit, 0, 0),
         'shield': (-12 * wind + 8 * hit, 0, 0),
         'armR.U': (-6 - 30 * wind + 30 * hit, 24 + 30 * wind, 0),
         'armR.F': (-10 - 40 * wind, 0, 0),
         'root_loc': (0, 0.02 * wind - 0.07 * hit, -0.02 + 0.03 * wind - 0.12 * hit)}
    stamp = S(math.pi * CL((f - 36) / 14))
    M.stance(p, RIG, feet=(0.10 * hit, 0.02), lift=(0.04 * wind, 0))
    p.update({k_: v for k_, v in _sec(f, 33, 4 + 16 * hit + 4 * abs(sh)).items() if k_ not in p})
    return p


def hit(f):
    k = EASE(f / 7) if f < 7 else max(0.0, 1 - EASE((f - 7) / 34))
    sw = S(TAU * f / 11) * max(0.0, 1 - f / 40)
    p = {'hips': (-5 * k, 0, 6 * sw),
         'spine': (-8 * k, 0, 8 * sw),
         'chest': (6 - 10 * k, 0, 0),
         'head': (-4 - 26 * k, 0, -14 * sw),
         'armL.U': (-10 - 80 * k, -20 + 10 * k, 0),
         'armL.F': (-14 - 40 * k, 0, 0),
         'armR.U': (-6 + 10 * k, 20 + 14 * k, 0),
         'armR.F': (-10, 0, 0),
         'root_loc': (0, 0.10 * k, -0.02 - 0.05 * k)}
    M.stance(p, RIG, feet=(-0.05 * k, -0.05 * k), pitch=(-6 * k, -6 * k))
    p.update({k_: v for k_, v in _sec(f, 18, 4 + 22 * max(0.2, 1 - f / 40)).items() if k_ not in p})
    return p


def special(f):  # crouch wide, leap and spin: halberd and shield held out
    cr = EASE(CL(f / 30))
    jp = EASE(CL((f - 30) / 12))
    ld = EASE(CL((f - 66) / 8))
    r = EASE(CL((f - 74) / 36))
    air = jp * (1 - ld)
    stand = 1 - jp + ld
    ex = jp * (1 - r)
    spin = EASE(CL((f - 34) / 32))
    h = 0.50 * S(math.pi * CL((f - 36) / 30)) ** 0.8
    p = {'hips': (10 * cr * (1 - jp), 0, 0),
         'spine': (8 * cr * (1 - jp), 0, 0),
         'chest': (8 + 8 * cr * (1 - jp), 0, 0),
         'head': (-6, 0, 0),
         'armR.U': (-6 - 14 * cr + 10 * ex, 20 + 66 * ex, 0),
         'armR.F': (-10, 0, 0),
         'armL.U': (-10 - 10 * cr, -20 - 66 * ex, 0),
         'armL.F': (-14 + 4 * ex, 0, 0),
         'root': (0, 0, -720 * spin),
         'root_loc': (0, 0, -0.02 - 0.26 * cr * (1 - jp) + h - 0.06 * ld * (1 - r))}
    M.stance(p, RIG, lift=(h, h), feet=(0.0, 0.0))
    # the legs tuck in the air
    tk = min(1.0, h / 0.3)
    for sd in 'LR':
        M.add(p, f'legF.{sd}', (22 * tk, 0, 0))
        M.add(p, f'foot.{sd}', (-22 * tk, 0, 0))
    p.update({k_: v for k_, v in _sec(f, 30, 6 + 24 * ex).items() if k_ not in p})
    return p


def spawn(f):  # a kneeling statue at the door wakes, leans on its halberd and hauls itself up
    kn = 1 - EASE(CL((f - 44) / 38))                    # kneeling weight
    head = EASE(CL((f - 20) / 26))                      # the head comes up
    th = EASE(CL((f - 84) / 8)) * (1 - EASE(CL((f - 92) / 16)))   # the knock of the butt
    spread = EASE(CL((f - 90) / 18))
    shake = S(TAU * f / 6) * EASE(CL(1 - abs(f - 60) / 16))
    p = {'hips': (-8 * kn, 0, 0),
         'spine': (22 * kn * (1 - head) + 10 * kn, 0, 0),
         'chest': (6 + 30 * kn * (1 - head) + 6 * kn - 4 * spread, 0, 0),
         'head': (-4 + 20 * (1 - head) * kn + 2 * shake - 10 * spread * 0, 0, 12 * shake),
         'armR.U': (-6 + 4 * kn - 10 * th + 4 * spread, 20 - 18 * kn + 40 * spread, 0),
         'armR.F': (-10 - 10 * kn, 0, 0),
         'armL.U': (-10 + 8 * kn, -20 + 14 * kn - 40 * spread, 0),
         'armL.F': (-14 - 14 * kn, 0, 0),
         'shield_loc': (0, 0, 0.40 * kn),
         'root_loc': (0, 0.05 * kn, -0.02 - 0.36 * kn - 0.03 * th)}
    M.stance(p, RIG, pitch=(66 * kn, 66 * kn), feet=(0.0, 0.0))
    p.update({k_: v for k_, v in _sec(f, 40, 3 + 12 * abs(shake) + 8 * th + 6 * spread * (1 - spread)).items() if k_ not in p})
    return p


PLUMEDIR = -85


def death(f):  # locks up at its post, drops shield then halberd, falls straight back like a door
    j = EASE(f / 8) if f < 8 else max(0.0, 1 - EASE(CL((f - 8) / 22)))
    lock = EASE(CL((f - 20) / 20))
    sg = EASE(CL((f - 36) / 22))              # shield falls
    hg = EASE(CL((f - 52) / 24))              # halberd falls
    fall = EASE(CL((f - 78) / 40)) ** 2       # the whole body goes over
    bn = S(math.pi * CL((f - 118) / 12)) * 0.5 * (1 if f > 118 else 0)
    still = 1 - EASE(CL((f - 120) / 20))
    p = {'hips': (-90 * fall + 3 * bn, 0, 0),
         'spine': (-6 * j + 6 * lock, 0, 6 * j * S(f / 2.0)),
         'chest': (6 - 14 * j + 8 * lock, 0, 0),
         'head': (-4 - 24 * j + 36 * lock - 30 * fall, 0, 0),
         'armL.U': (-10 + 10 * lock + 10 * sg - 20 * fall, -20 + 14 * lock + 6 * fall, 0),
         'armL.F': (-14 + 10 * lock, 0, 0),
         'armR.U': (-6 + 8 * lock + 6 * hg - 20 * fall, 20 - 10 * lock + 10 * fall, 0),
         'armR.F': (-10 + 6 * lock, 0, 0),
         'root_loc': (0, 0, -0.02)}
    # shield and halberd go slack in the hands
    p['shield'] = (-26 * sg, 0, 10 * sg)
    p['plume'] = (PLUMEDIR * fall, 0, 0)
    p['halberd'] = (44 * hg, 0, 0)
    M.topple(p, 'hips', 0.92, lift=0.55)
    rl = p['root_loc']
    p['root_loc'] = (rl[0], rl[1], rl[2] + 0.15 * S(math.pi * CL((f - 80) / 36)))
    p.update({k_: v for k_, v in _sec(f, 24, 14 * (1 - fall) * (1 - 0.5 * lock)).items() if k_ not in p})
    return p


MOB['speeds'] = {'Walk': M.studs_per_second(RIG, WALK['stride'], WALK['duty'], 60, STUDS),
                 'Run': M.studs_per_second(RIG, RUN['stride'], RUN['duty'], 38, STUDS)}
CLIPS = {'Idle': (180, idle), 'Walk': (60, walk), 'Run': (38, run),
         'TurnL': (44, turn_l), 'TurnR': (44, turn_r),
         'Attack': (72, attack), 'Attack2': (66, attack2), 'Hit': (44, hit),
         'Death': (150, death), 'Special': (110, special), 'Spawn': (110, spawn)}
