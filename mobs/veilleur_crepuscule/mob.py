# LE VEILLEUR DU CREPUSCULE: a very tall, very thin being of shadow that never fights. All black, a smooth
# mask with no mouth, two white eyes ringed in black. Long ringed neck, arms down to the knees, swept-back
# crest, hanging locks, two long tabards, three black shards that float around it (a nod to the Twilight).
# Units: metres, Z up, front = -Y, the mob's left = +X. STUDS 4 -> about 11 studs tall. Clips at 60 fps.
import math
import motion as M
S, C_, TAU = math.sin, math.cos, math.tau
EASE = lambda u: u * u * (3 - 2 * u)
CL = lambda u: max(0.0, min(1.0, u))


def BUMP(f, centre, half):
    """0 .. 1 .. 0 around a frame: one habit, once"""
    return EASE(CL(1 - abs(f - centre) / half))


NAME = 'VeilleurCrepuscule'
STUDS = 4.0
FPS = 60

# black in four tones with fixed jobs (main, tops, ridges, pure shade), a grey-black mask, a dull dark teal
# for the engraved lines (it does not glow), and the white of the eyes: the only light on it.
PALETTE = dict(
    BK='0b0b10', B2='191920', B3='2a2a35', B4='000000',
    MK='23232d', TQ='1c4a4c', TD='123032',
    EW='ffffff')
GLOW = {'EW'}
NOSTUD = ('EW', 'MK', 'B4', 'TQ', 'TD')

MOB = dict(
    id='veilleur_crepuscule', name='Le Veilleur du Crépuscule', accent='#e9f4f4',
    tag='PNJ d\'ombre · 11 studs · muet, lent et lourd', kind='pnj',
    weapon=[], hits={},
    loops=['Talk', 'Work'],
    moves={
        'Idle': "trop grand et trop fin, il ondule sur place comme une algue : le long cou dessine un huit, les bras pendent jusqu'aux genoux, les doigts s'ouvrent et se referment ; une fois par tour la tête se penche d'un coup sec sur l'épaule, comme un oiseau, et les trois éclats noirs qui flottent autour de lui tressaillent",
        'Idle2': "lève une main devant son masque et regarde ses longs doigts se déplier ; il cueille l'éclat noir qui flotte à sa gauche, le fait tourner devant ses yeux blancs, la tête penchée, puis le relâche et le suit du regard pendant qu'il regagne sa place",
        'Talk': "se plie à la taille pour descendre son masque à ta hauteur ; pas de bouche, alors la tête penche d'un côté puis de l'autre et ce sont ses mains qui parlent : paumes qui se tournent, doigts qui s'écartent, un long index qui désigne le ciel",
        'Wave': "déplie très lentement un bras interminable au-dessus de sa tête, puis ne remue plus que le poignet et les doigts ; le cou s'incline du côté opposé, les mèches et les pans suivent en retard",
        'Work': "il veille : s'accroupit très bas, pose le bout des doigts d'une main au sol et écoute, la tête de biais ; puis se redresse de toute sa hauteur, tourne le masque loin à gauche, loin à droite, pendant que ses trois éclats font la ronde autour de lui",
        'Walk': "pas d'échassier, lents et lourds : le genou monte haut, le pied se pose à plat et le corps s'enfonce dessus ; le buste penché, le cou balance en retard, les bras traînent presque au sol, mèches et pans battent à contretemps",
        'TurnL': "le masque se tourne d'abord, seul ; le corps suit à regret sur deux longs pas croisés, les bras et les mèches emportés vers l'extérieur",
        'TurnR': "le masque se tourne d'abord, seul ; le corps suit à regret sur deux longs pas croisés, les bras et les mèches emportés vers l'extérieur",
        'Spawn': "une ombre couchée à plat ventre sur le sol, le masque de côté : elle se relève d'un bloc, raide comme une planche, en pivotant sur les talons ; debout, elle bascule trop loin en arrière, se rattrape en jetant les bras devant elle, ils retombent, puis le masque se dévisse lentement vers toi et les éclats noirs montent du sol jusqu'à leur place",
        'Death': "il se raidit, le masque au ciel, et ses pieds quittent le sol : il flotte, les bras en croix ; alors il se défait par le haut, en éclats — les trois éclats, les pans, la crête, puis la tête montent en tournant et s'immobilisent en l'air ; le corps sans tête reste suspendu, les bras et les jambes retombent, vidés",
    })
# no mouth: nothing like a cry. A hollow tone heard down a pipe; it comes through a door of twilight and
# goes out as a slow echo.
MOB['voice'] = dict(cry='none', matter='ghost', step='soft', weapon='claw', element='shadow',
                    rough=0.15, pitch=0.8, spawn='portal', death='echo', treat='hollow')
MOB['fx'] = dict(style='shade', spawn='portal', death='dissolve')   # slow dark shapes that climb; it drifts away upward
MOB['lights'] = ['EW']
# sounds of its own: it has no throat, so everything is a tone heard through something hollow
MOB['voice']['sounds'] = {
    'breath': {'level': 0.35, 'reverb': [0.9, 0.35], 'layers': [
        {'src': 'sine', 'f': [196, 185, 196], 'vib': [0.7, 0.01], 'sub': 0.3, 'env': [0.9, 1.2, 1.1], 'gain': 0.8},
        {'src': 'pink', 'filt': [['bp', [420, 620, 420], 5]], 'comb': [196, 0.6], 'env': [1.0, 1.0, 1.2], 'gain': 0.5},
        {'src': 'tri', 'f': 392, 'am': [3, 0.4], 'env': [1.4, 0.6, 1.2], 'gain': 0.18},
    ]},
    'cry': {'level': 0.6, 'reverb': [1.0, 0.4], 'layers': [
        {'src': 'tri', 'f': [262, 262, 196], 'fm': [2.0, 0.25], 'vib': [5, 0.012], 'env': [0.12, 0.7, 0.6], 'gain': 1},
        {'src': 'sine', 'f': [524, 524, 392], 'env': [0.2, 0.5, 0.7], 'at': 0.05, 'gain': 0.35},
        {'src': 'noise', 'filt': [['bp', [900, 500], 4]], 'comb': [262, 0.7], 'env': [0.15, 0.5, 0.6], 'gain': 0.3},
        {'src': 'clicks', 'rate': 22, 'filt': [['hp', 2500, 1]], 'env': [0.3, 0.3, 0.5], 'at': 0.2, 'gain': 0.12},
    ]},
    'death': {'level': 0.7, 'reverb': [1.0, 0.45], 'layers': [
        {'src': 'tri', 'f': [220, 330, 660, 990], 'fm': [1.5, 0.3], 'env': [0.3, 0.8, 0.9], 'gain': 0.9},
        {'src': 'sine', 'f': [196, 174, 165], 'sub': 0.4, 'env': [0.05, 0.6, 1.0], 'gain': 0.6},
        {'src': 'clicks', 'rate': 30, 'filt': [['bp', [1800, 4200], 3]], 'env': [0.4, 0.6, 0.8], 'at': 0.5,
         'rep': {'n': 4, 'gap': 0.22, 'jitter': 0.4, 'decay': 0.7, 'spread': 0.6}, 'gain': 0.3},
        {'src': 'pink', 'filt': [['hp', [600, 2400], 1]], 'env': [0.6, 0.4, 1.0], 'at': 0.4, 'gain': 0.3},
    ]},
}

HIPX, HIPZ, KNEE, ANK = 0.11, 1.35, 0.70, 0.10
SHO, ELB, WRI = (0.25, 0.0, 2.08), (0.29, 0.0, 1.53), (0.31, -0.02, 0.98)
FLECKS = {'fleck.A': (0.62, -0.25, 1.55), 'fleck.B': (-0.58, 0.30, 2.20), 'fleck.C': (0.15, 0.62, 0.95)}

RIG = dict(pelvis='hips', spine='spine', head='head',
           thigh='legU.%', shin='legF.%', foot='foot.%',
           armL=('armU.L', 'armF.L'), armR=('armU.R', 'armF.R'),
           L1=HIPZ - KNEE, L2=KNEE - ANK, toe=0.30, heel=0.12, ankle=ANK, hip=HIPX)

# z layout: feet 0-0.10, shins to 0.70, thighs to 1.35, hips 1.30-1.47, waist to 1.80, chest to 2.15,
# neck to 2.40, head to 2.75, crest tips 2.88
BONES = [('root', (0, 0, 0), (0, 0, 0.3), None),
         ('hips', (0, 0, HIPZ), (0, 0, 1.45), 'root'),
         ('spine', (0, 0, 1.45), (0, 0, 1.80), 'hips'),
         ('chest', (0, 0, 1.80), (0, 0, 2.15), 'spine'),
         ('neck', (0, 0, 2.15), (0, -0.02, 2.40), 'chest'),
         ('head', (0, -0.02, 2.40), (0, -0.02, 2.74), 'neck'),
         ('crest', (0, 0.10, 2.68), (0, 0.45, 2.86), 'head'),
         ('tendB.1', (0, 0.14, 2.46), (0, 0.19, 2.10), 'head'),
         ('tendB.2', (0, 0.19, 2.10), (0, 0.22, 1.74), 'tendB.1'),
         ('tabF.1', (0, -0.09, 1.38), (0, -0.10, 1.04), 'hips'),
         ('tabF.2', (0, -0.10, 1.04), (0, -0.10, 0.70), 'tabF.1'),
         ('tabB.1', (0, 0.09, 1.38), (0, 0.10, 1.04), 'hips'),
         ('tabB.2', (0, 0.10, 1.04), (0, 0.10, 0.70), 'tabB.1')]
for s, sx in (('L', 1), ('R', -1)):
    BONES += [(f'tend1.{s}', (0.11 * sx, 0.08, 2.50), (0.15 * sx, 0.12, 2.18), 'head'),
              (f'tend2.{s}', (0.15 * sx, 0.12, 2.18), (0.17 * sx, 0.14, 1.86), f'tend1.{s}'),
              (f'armU.{s}', (SHO[0] * sx, SHO[1], SHO[2]), (ELB[0] * sx, ELB[1], ELB[2]), 'chest'),
              (f'armF.{s}', (ELB[0] * sx, ELB[1], ELB[2]), (WRI[0] * sx, WRI[1], WRI[2]), f'armU.{s}'),
              (f'hand.{s}', (WRI[0] * sx, WRI[1], WRI[2]), (WRI[0] * sx, WRI[1], 0.84), f'armF.{s}'),
              (f'fing.{s}', (WRI[0] * sx, WRI[1], 0.84), (WRI[0] * sx, WRI[1], 0.60), f'hand.{s}'),
              (f'legU.{s}', (HIPX * sx, 0, HIPZ), (HIPX * sx, 0, KNEE), 'hips'),
              (f'legF.{s}', (HIPX * sx, 0, KNEE), (HIPX * sx, 0, ANK), f'legU.{s}'),
              (f'foot.{s}', (HIPX * sx, 0, ANK), (HIPX * sx, -0.16, 0.03), f'legF.{s}')]
for _n, _p in FLECKS.items():
    BONES.append((_n, _p, (_p[0], _p[1], _p[2] + 0.1), 'root'))


def build(K):
    span, sym, sides, limb, spike = K.span, K.sym, K.sides, K.limb, K.spike

    # ---------------- legs: stilts, a bony knee, a long two-toed foot ----------------
    for sx, s in sides():
        u, f, ft = f'legU.{s}', f'legF.{s}', f'foot.{s}'
        cx = HIPX * sx
        span(-0.06, 0.06, 0.05 * sx, 0.17 * sx, 0.72, 1.36, 'BK', u)            # thigh
        span(-0.075, -0.06, 0.085 * sx, 0.135 * sx, 0.82, 1.26, 'B2', u)        # the muscle catching light
        span(0.06, 0.072, 0.09 * sx, 0.13 * sx, 0.90, 1.30, 'B4', u)            # hamstring in shade
        span(-0.05, 0.05, 0.17 * sx, 0.182 * sx, 0.95, 1.28, 'B2', u)           # outer flank
        span(-0.085, 0.07, 0.04 * sx, 0.18 * sx, 0.655, 0.755, 'B2', f)         # knee knob
        spike((cx, -0.08, 0.72), (0, -0.55, 0.85), 0.16, 0.055, 'B3', 'B3', f)  # knee thorn
        span(-0.05, 0.05, 0.062 * sx, 0.158 * sx, 0.10, 0.66, 'BK', f)          # shin
        span(0.05, 0.078, 0.092 * sx, 0.128 * sx, 0.30, 0.62, 'B2', f)          # calf blade
        span(-0.062, -0.05, 0.10 * sx, 0.12 * sx, 0.24, 0.58, 'TQ', f)          # engraved line down the shin
        for gz in (0.30, 0.40, 0.50):
            span(-0.062, -0.05, 0.075 * sx, 0.145 * sx, gz, gz + 0.016, 'TQ', f)   # its cross strokes
        span(-0.065, 0.065, 0.05 * sx, 0.17 * sx, 0.12, 0.165, 'B3', f)         # ankle ring
        span(-0.065, 0.065, 0.05 * sx, 0.17 * sx, 0.19, 0.21, 'B3', f)
        span(-0.20, 0.09, 0.05 * sx, 0.17 * sx, 0.0, 0.085, 'BK', ft)           # foot
        span(-0.16, 0.05, 0.07 * sx, 0.15 * sx, 0.085, 0.11, 'B2', ft)          # instep
        span(-0.30, -0.20, 0.052 * sx, 0.098 * sx, 0.0, 0.06, 'B2', ft)         # two long toes
        span(-0.30, -0.20, 0.122 * sx, 0.168 * sx, 0.0, 0.06, 'B2', ft)
        span(-0.33, -0.30, 0.062 * sx, 0.088 * sx, 0.0, 0.035, 'B3', ft)        # their nails
        span(-0.33, -0.30, 0.132 * sx, 0.158 * sx, 0.0, 0.035, 'B3', ft)
        span(0.09, 0.13, 0.09 * sx, 0.13 * sx, 0.0, 0.07, 'B3', ft)             # heel spur

    # ---------------- hips: a narrow bony basin, a belt, the tabards hang from it ----------------
    span(-0.085, 0.085, -0.17, 0.17, 1.30, 1.44, 'BK', 'hips')
    sym(-0.07, 0.07, 0.17, 0.215, 1.37, 1.475, 'B2', 'hips')                    # hip bones flaring
    sym(-0.045, 0.045, 0.215, 0.24, 1.42, 1.50, 'B3', 'hips')
    span(-0.098, 0.098, -0.18, 0.18, 1.425, 1.47, 'B3', 'hips')                 # belt
    span(-0.112, -0.098, -0.035, 0.035, 1.41, 1.485, 'TQ', 'hips')              # its clasp
    span(-0.12, -0.112, -0.014, 0.014, 1.432, 1.462, 'B4', 'hips')
    span(0.098, 0.11, -0.05, 0.05, 1.42, 1.475, 'B2', 'hips')

    # ---------------- waist: almost nothing, vertebrae showing behind ----------------
    span(-0.06, 0.06, -0.09, 0.09, 1.44, 1.82, 'BK', 'spine')
    for i in range(6):
        z = 1.47 + i * 0.058
        span(0.06, 0.092, -0.028, 0.028, z, z + 0.04, 'B2', 'spine')            # vertebrae
        span(0.092, 0.105, -0.012, 0.012, z + 0.008, z + 0.032, 'B3', 'spine')
    for i in range(3):
        z = 1.50 + i * 0.09
        span(-0.07, -0.06, -0.075 + i * 0.012, 0.075 - i * 0.012, z, z + 0.022, 'B2', 'spine')   # belly folds
    sym(-0.04, 0.04, 0.09, 0.10, 1.50, 1.76, 'B4', 'spine')                     # hollow flanks

    # ---------------- chest: a narrow cage that widens to bony shoulders ----------------
    span(-0.08, 0.08, -0.15, 0.15, 1.80, 1.96, 'BK', 'chest')
    span(-0.10, 0.10, -0.22, 0.22, 1.95, 2.14, 'BK', 'chest')
    span(-0.07, 0.07, -0.13, 0.13, 2.14, 2.17, 'B2', 'chest')                   # base of the neck
    for i in range(4):
        z = 1.83 + i * 0.062
        w = 0.135 + i * 0.022
        sym(-0.094 - (0.018 if i > 1 else 0), -0.078 - (0.018 if i > 1 else 0), 0.03, w, z, z + 0.026, 'B2', 'chest')   # ribs
        sym(0.08 + (0.02 if i > 1 else 0), 0.094 + (0.02 if i > 1 else 0), 0.04, w, z, z + 0.026, 'B2', 'chest')
    span(-0.118, -0.10, -0.016, 0.016, 1.84, 2.12, 'TQ', 'chest')               # the line down the sternum
    span(-0.118, -0.10, -0.075, 0.075, 2.075, 2.095, 'TQ', 'chest')             # and its bars: a sign of the Twilight
    span(-0.118, -0.10, -0.05, 0.05, 2.02, 2.036, 'TQ', 'chest')
    sym(-0.118, -0.10, 0.075, 0.092, 2.03, 2.095, 'TQ', 'chest')
    sym(-0.118, -0.10, 0.05, 0.066, 1.975, 2.036, 'TQ', 'chest')
    span(-0.124, -0.118, -0.03, 0.03, 2.045, 2.07, 'B4', 'chest')               # the eye of the sign, shut
    sym(-0.085, 0.085, 0.22, 0.31, 2.03, 2.15, 'B2', 'chest')                   # shoulders
    sym(-0.06, 0.06, 0.24, 0.30, 2.15, 2.18, 'B3', 'chest')
    for sx, s in sides():
        spike((0.29 * sx, 0.0, 2.16), (0.75 * sx, 0.15, 0.65), 0.24, 0.07, 'B2', 'B3', 'chest')    # shoulder thorns
        spike((0.25 * sx, 0.05, 2.14), (0.45 * sx, 0.55, 0.70), 0.17, 0.05, 'B2', 'B3', 'chest')
        spike((0.12 * sx, 0.10, 2.02), (0.35 * sx, 0.85, 0.40), 0.22, 0.06, 'B2', 'B3', 'chest')   # shoulder-blade fins
        span(-0.106, -0.10, 0.03 * sx, 0.21 * sx, 2.115, 2.135, 'B3', 'chest')                     # collar bones
    for i in range(3):
        z = 1.86 + i * 0.085
        span(0.10, 0.128, -0.03, 0.03, z, z + 0.05, 'B2', 'chest')              # the spine goes on up the back
        span(0.128, 0.15, -0.012, 0.012, z + 0.01, z + 0.04, 'B3', 'chest')

    # ---------------- neck: long, ringed ----------------
    span(-0.04, 0.04, -0.045, 0.045, 2.15, 2.42, 'BK', 'neck')
    for i in range(4):
        z = 2.185 + i * 0.058
        span(-0.052, 0.052, -0.058, 0.058, z, z + 0.026, 'B3', 'neck')
    span(0.04, 0.058, -0.014, 0.014, 2.17, 2.40, 'B2', 'neck')

    # ---------------- head: narrow, a smooth mask, no mouth, two white eyes ringed in black ----------------
    span(-0.15, 0.13, -0.12, 0.12, 2.42, 2.70, 'BK', 'head')
    span(-0.13, 0.11, -0.095, 0.095, 2.70, 2.75, 'B2', 'head')                  # crown
    span(-0.14, 0.07, -0.085, 0.085, 2.36, 2.42, 'BK', 'head')                  # the jaw tapers
    span(-0.12, 0.02, -0.05, 0.05, 2.325, 2.36, 'B2', 'head')                   # chin
    span(-0.168, -0.15, -0.112, 0.112, 2.47, 2.72, 'MK', 'head')                # the mask
    span(-0.168, -0.15, -0.08, 0.08, 2.39, 2.47, 'MK', 'head')
    span(-0.166, -0.14, -0.045, 0.045, 2.345, 2.39, 'MK', 'head')               # ... down to a point, and no mouth on it
    sym(-0.18, -0.168, 0.018, 0.108, 2.535, 2.635, 'B4', 'head')                # black round the eyes
    sym(-0.18, -0.168, 0.078, 0.122, 2.60, 2.668, 'B4', 'head')
    sym(-0.192, -0.18, 0.034, 0.094, 2.553, 2.617, 'EW', 'head')                # the eyes: slanted, white
    sym(-0.192, -0.18, 0.084, 0.108, 2.605, 2.65, 'EW', 'head')
    span(-0.176, -0.168, -0.008, 0.008, 2.63, 2.72, 'TQ', 'head')               # a line up the brow
    span(-0.176, -0.168, -0.04, 0.04, 2.69, 2.704, 'TQ', 'head')
    sym(-0.176, -0.168, 0.085, 0.10, 2.42, 2.51, 'TQ', 'head')                  # two strokes under the eyes, like tears
    sym(-0.176, -0.168, 0.055, 0.067, 2.40, 2.47, 'TD', 'head')
    sym(-0.10, 0.09, 0.12, 0.135, 2.47, 2.66, 'B2', 'head')                     # temples
    span(0.13, 0.145, -0.09, 0.09, 2.46, 2.68, 'B2', 'head')                    # back of the skull
    for sx, s in sides():
        spike((0.125 * sx, 0.02, 2.62), (0.55 * sx, 0.65, 0.55), 0.20, 0.05, 'B2', 'B3', 'head')   # fins where ears would be
        spike((0.125 * sx, 0.0, 2.52), (0.7 * sx, 0.6, 0.1), 0.13, 0.04, 'B2', 'B3', 'head')

    # ---------------- crest: two blades swept far back, a short one between them ----------------
    for sx, s in sides():
        limb((0.05 * sx, 0.06, 2.70), (0.085 * sx, 0.33, 2.80), 0.05, 0.045, 'B2', 'crest')
        limb((0.085 * sx, 0.31, 2.795), (0.10 * sx, 0.50, 2.90), 0.035, 0.03, 'B3', 'crest')
        limb((0.06 * sx, 0.16, 2.76), (0.075 * sx, 0.24, 2.79), 0.058, 0.02, 'TQ', 'crest')
    limb((0, 0.08, 2.73), (0, 0.28, 2.76), 0.04, 0.04, 'B3', 'crest')

    # ---------------- locks: three, in two links each, a dull bead at the tip ----------------
    def lock(a, b, c, n1, n2):
        limb(a, b, 0.055, 0.055, 'BK', n1)
        limb(b, c, 0.042, 0.042, 'BK', n2)
        m = tuple((p + q) / 2 for p, q in zip(a, b))
        limb(m, tuple(p + (q - p) * 0.12 for p, q in zip(m, b)), 0.07, 0.07, 'B3', n1)      # a ring on each link
        m = tuple((p + q) / 2 for p, q in zip(b, c))
        limb(m, tuple(p + (q - p) * 0.12 for p, q in zip(m, c)), 0.056, 0.056, 'B3', n2)
        limb(c, (c[0], c[1], c[2] - 0.05), 0.06, 0.06, 'TQ', n2)                            # bead
        limb((c[0], c[1], c[2] - 0.05), (c[0], c[1], c[2] - 0.10), 0.03, 0.03, 'B2', n2)

    for sx, s in sides():
        lock((0.11 * sx, 0.08, 2.50), (0.15 * sx, 0.12, 2.18), (0.17 * sx, 0.14, 1.86), f'tend1.{s}', f'tend2.{s}')
    lock((0, 0.14, 2.46), (0, 0.19, 2.10), (0, 0.22, 1.74), 'tendB.1', 'tendB.2')

    # ---------------- arms: down to the knees, three long fingers and a thumb ----------------
    for sx, s in sides():
        au, af, h, fg = f'armU.{s}', f'armF.{s}', f'hand.{s}', f'fing.{s}'
        sho, elb, wri = (SHO[0] * sx, SHO[1], SHO[2]), (ELB[0] * sx, ELB[1], ELB[2]), (WRI[0] * sx, WRI[1], WRI[2])
        limb(sho, elb, 0.075, 0.075, 'BK', au)
        limb((sho[0], 0, 2.07), (0.262 * sx, 0, 1.92), 0.095, 0.095, 'B2', au)             # the shoulder's ball
        limb((0.275 * sx, 0, 1.74), (0.279 * sx, 0, 1.70), 0.09, 0.09, 'B3', au)           # an arm ring
        limb((0.286 * sx, 0, 1.585), elb, 0.092, 0.092, 'B2', af)                          # elbow knob
        spike((elb[0], 0.04, 1.54), (0.1 * sx, 0.85, 0.5), 0.15, 0.045, 'B3', 'B3', af)    # elbow thorn
        limb(elb, wri, 0.062, 0.062, 'BK', af)
        for t in (0.30, 0.42, 0.54):                                                       # three bracelets
            a = tuple(p + (q - p) * t for p, q in zip(elb, wri))
            b = tuple(p + (q - p) * (t + 0.035) for p, q in zip(elb, wri))
            limb(a, b, 0.08, 0.08, 'B3', af)
        a = tuple(p + (q - p) * 0.62 for p, q in zip(elb, wri))
        b = tuple(p + (q - p) * 0.92 for p, q in zip(elb, wri))
        limb((a[0], a[1] - 0.034, a[2]), (b[0], b[1] - 0.034, b[2]), 0.018, 0.012, 'TQ', af)    # a line down to the wrist
        limb(tuple(p + (q - p) * 0.93 for p, q in zip(elb, wri)), wri, 0.078, 0.078, 'B2', af)  # wrist cuff
        x = wri[0]
        span(-0.045, 0.005, x - 0.045, x + 0.045, 0.85, 0.98, 'BK', h)                     # the hand: a thin plate
        span(-0.052, -0.045, x - 0.012, x + 0.012, 0.87, 0.96, 'TQ', h)                    # a mark on its back
        span(-0.06, -0.035, x - 0.07 * sx, x - 0.045 * sx, 0.80, 0.92, 'B2', h)            # thumb, towards the body
        span(-0.06, -0.04, x - 0.07 * sx, x - 0.05 * sx, 0.76, 0.80, 'B3', h)
        for i, (dx, z0) in enumerate(((-0.032, 0.63), (0.0, 0.60), (0.032, 0.65))):        # three fingers
            span(-0.04, -0.005, x + dx - 0.012, x + dx + 0.012, z0 + 0.05, 0.85, 'BK', fg)
            span(-0.043, -0.002, x + dx - 0.015, x + dx + 0.015, 0.74, 0.76, 'B3', fg)     # knuckle
            span(-0.036, -0.012, x + dx - 0.008, x + dx + 0.008, z0, z0 + 0.05, 'B3', fg)  # nail

    # ---------------- tabards: two long strips, front and back, with the same sign ----------------
    for n1, n2, y0, y1 in (('tabF.1', 'tabF.2', -0.112, -0.098), ('tabB.1', 'tabB.2', 0.098, 0.112)):
        front = y0 < 0
        e0, e1 = (y0 - 0.008, y0) if front else (y1, y1 + 0.008)
        span(y0, y1, -0.075, 0.075, 1.04, 1.40, 'B2', n1)
        span(y0, y1, -0.062, 0.062, 0.76, 1.04, 'B2', n2)
        span(y0, y1, -0.036, 0.036, 0.70, 0.76, 'B2', n2)                       # it ends in a point
        span(y0, y1, -0.014, 0.014, 0.655, 0.70, 'B3', n2)
        sym(e0, e1, 0.062, 0.075, 1.04, 1.40, 'B3', n1)                         # hems
        sym(e0, e1, 0.05, 0.062, 0.76, 1.04, 'B3', n2)
        span(e0, e1, -0.012, 0.012, 1.10, 1.34, 'TQ', n1)                       # the sign again, taller
        span(e0, e1, -0.045, 0.045, 1.27, 1.288, 'TQ', n1)
        span(e0, e1, -0.03, 0.03, 1.19, 1.206, 'TQ', n1)
        sym(e0, e1, 0.033, 0.045, 1.20, 1.27, 'TQ', n1)
        span(e0, e1, -0.03, 0.03, 0.93, 0.946, 'TQ', n2)
        span(e0, e1, -0.01, 0.01, 0.80, 0.93, 'TQ', n2)
        sym(e0, e1, 0.02, 0.03, 0.86, 0.93, 'TD', n2)
        span(e0, e1, -0.062, 0.062, 1.03, 1.05, 'B4', n1)                       # the seam between its two halves

    # ---------------- three shards of twilight that float around it: flat black squares ----------------
    for n, (x, y, z) in FLECKS.items():
        K.box((x, y, z), (0.11, 0.025, 0.11), 'BK', n, rot=(0, 45, 20))
        K.box((x, y, z), (0.06, 0.035, 0.06), 'B3', n, rot=(0, 45, 20))
        K.box((x, y, z), (0.022, 0.045, 0.022), 'TQ', n, rot=(0, 45, 20))
        K.box((x + 0.09, y + 0.02, z + 0.10), (0.05, 0.02, 0.05), 'B2', n, rot=(0, 20, 50))
        K.box((x - 0.08, y - 0.03, z - 0.09), (0.04, 0.02, 0.04), 'B2', n, rot=(20, 60, 0))
        K.box((x + 0.03, y + 0.05, z - 0.14), (0.028, 0.015, 0.028), 'B3', n, rot=(0, 45, 70))


# ------------------------------------------------------------------ what hangs and what floats
LOCKS = (('tend1.L', 'tend2.L', 0.0, 1), ('tend1.R', 'tend2.R', 0.9, -1), ('tendB.1', 'tendB.2', 1.8, 0))


def soft(p, t, amp=1.0, push=0.0, side=0.0, fl=1.0):
    """Locks, tabards and shards. `t` is a phase in radians (TAU a loop), `push` degrees everything hanging
    is thrown BACK (+) or forward (-), `side` degrees to its left (+). They trail by a phase each."""
    for n1, n2, ph, sx in LOCKS:
        a = 5 * amp * S(t - 0.7 - ph) + push
        b = 4 * amp * S(2 * t - ph) + side
        M.add(p, n1, (a, b + 3 * sx, 0))
        M.add(p, n2, (1.5 * a - 4 * amp * C_(t - 1.5 - ph), 1.4 * b, 0))
    for n1, n2, ph, sg in (('tabF.1', 'tabF.2', 0.4, 1), ('tabB.1', 'tabB.2', 2.2, -1)):
        a = 3.5 * amp * S(t - 1.0 - ph) + 0.8 * push
        M.add(p, n1, (a, 0.6 * side, 2 * amp * S(t - ph)))
        M.add(p, n2, (1.3 * a + 3 * amp * S(t - 2.0 - ph), 0.9 * side, 0))
    M.add(p, 'crest', (2.5 * amp * S(2 * t - 0.5) - 0.2 * push, 0, 0))
    for i, n in enumerate(FLECKS):
        p[n] = (14 * fl * S(t + 2.1 * i), 40 * fl * S(t - 1.3 * i), 25 * fl * S(2 * t + i))
        p[n + '_loc'] = (0.03 * fl * S(2 * t + 1.7 * i), 0.03 * fl * C_(t + 2.9 * i), 0.07 * fl * S(t + 2.1 * i + 1.0))
    return p


def stand(f, w=1.0, n=180.0):
    """The base pose every standing clip starts from and returns to: a slow sway, breathing, arms hanging.
    `w` scales what moves, so a clip can quiet it while it acts."""
    t = TAU * f / n
    p = {'root_loc': (0.035 * w * S(t), 0.01 * w * S(2 * t), -0.03 - 0.014 * w * S(2 * t + 0.6))}
    M.stance(p, RIG)
    p['hips'] = (0, 0, 3 * w * S(t + 0.4))
    p['spine'] = (4 + 2 * w * S(2 * t), -3 * w * S(t), -2 * w * S(t + 0.4))
    p['chest'] = (3 + 2.5 * w * S(2 * t - 0.6), -2 * w * S(t - 0.5), -3 * w * S(t + 0.4))
    p['neck'] = (5 + 6 * w * S(2 * t - 1.2), 7 * w * S(t - 1.0), 0)             # the figure of eight
    p['head'] = (-9 - 5 * w * S(2 * t - 1.9), -5 * w * S(t - 1.6), 4 * w * S(t - 1.0))
    for sx, s in ((1, 'L'), (-1, 'R')):
        ph = 0.0 if sx > 0 else 1.1
        p[f'armU.{s}'] = (-3 + 3 * w * S(t - 0.8 - ph), -5 * sx - 2 * w * sx * S(2 * t - ph), 0)   # ry: -sx is outward
        p[f'armF.{s}'] = (-10 - 4 * w * S(t - 1.4 - ph), 0, 0)
        p[f'hand.{s}'] = (-6 - 6 * w * S(t - 2.0 - ph), 0, 8 * w * S(t - ph))
        p[f'fing.{s}'] = (-16 - 16 * w * S(2 * t - 2.4 - ph), 0, 0)             # the fingers open and close
    return p


def idle(f):
    p = stand(f)
    k = BUMP(f, 122, 16) ** 0.35 if 106 < f < 138 else 0.0
    M.add(p, 'head', (0, 24 * k, -8 * k))
    M.add(p, 'neck', (0, 8 * k, 0))
    soft(p, TAU * f / 180)
    j = BUMP(f, 121, 9)                                                         # the shards start at it
    for i, n in enumerate(FLECKS):
        x, y, z = p[n + '_loc']
        p[n + '_loc'] = (x, y, z + 0.05 * j * S(TAU * (f - 112) / 9.0 + i))
    return p


# ------------------------------------------------------------------ gaits and turns
WALK = dict(stride=20, duty=0.68)
WALK_N = 96


def walk(f):
    ph = f / float(WALK_N)
    t = TAU * ph
    p = M.biped(ph, RIG, knee_swing=84, knee_load=17, lean=13, pelvis_lean=3, sway=0.045, yaw=9, roll=5,
                arm=9, elbow=5, head_bob=0, strike=6, push=26, **WALK)
    land = S(2 * t - 0.9)                                    # twice a stride: the body sinks on each foot
    M.add(p, 'chest', (4 + 3 * land, 0, 0))
    p['neck'] = (10 + 9 * S(2 * t - 1.9), 5 * S(t - 0.8), 0)                    # the neck arrives late
    p['head'] = (-22 - 8 * S(2 * t - 2.7), -4 * S(t - 1.4), -6 * C_(t))
    for sx, s in ((1, 'L'), (-1, 'R')):
        c = C_(t) * sx
        M.add(p, f'armU.{s}', (-8, -4 * sx, 0))              # hanging plumb under a leaning chest
        M.add(p, f'armF.{s}', (-4, 0, 0))
        p[f'hand.{s}'] = (10 * S(t - 1.2) * sx, 0, 0)
        p[f'fing.{s}'] = (-20 + 14 * S(t - 2.0) * sx - 0 * c, 0, 0)
    soft(p, t, amp=1.7, push=9, fl=1.3)
    return p


def turn(f, d):
    """d = +1 to its left. The mask leads; the body follows on two long crossed steps."""
    n = 64.0
    ph = f / n
    t = TAU * ph
    p = {'root_loc': (0.03 * d * S(t), 0.0, -0.05 - 0.02 * S(2 * t + 0.5))}
    lead, trail = (0, 1) if d > 0 else (1, 0)                # the inside foot steps first
    up = [0.0, 0.0]
    fw = [0.0, 0.0]
    up[lead] = 0.20 * M.bump(ph, 0.22, 0.20)
    up[trail] = 0.14 * M.bump(ph, 0.72, 0.20)
    fw[lead] = 0.07 * S(TAU * (ph - 0.22)) * (1 if 0.02 < ph < 0.42 else 0)
    fw[trail] = -0.06 * S(TAU * (ph - 0.72)) * (1 if 0.52 < ph < 0.92 else 0)
    p['hips'] = (0, 0, -7 * d * C_(t))
    M.stance(p, RIG, feet=tuple(fw), lift=tuple(up))
    p['spine'] = (6, -3 * d, 6 * d + 4 * d * S(t - 0.4))
    p['chest'] = (4, -2 * d, 7 * d + 4 * d * S(t - 0.9))
    p['neck'] = (6 + 3 * S(2 * t), 5 * d, 10 * d)
    p['head'] = (-10, -6 * d, 22 * d + 5 * d * S(t - 1.6))
    for sx, s in ((1, 'L'), (-1, 'R')):
        out = 1.0 if sx == -d else 0.45                      # the outside arm is flung wider
        p[f'armU.{s}'] = (-4 + 5 * S(t - 0.6), -sx * (7 + 13 * out + 5 * out * S(t - 1.2)), 0)
        p[f'armF.{s}'] = (-12 - 5 * S(t - 1.3), -sx * 5 * out, 0)
        p[f'hand.{s}'] = (-8, 0, 10 * d)
        p[f'fing.{s}'] = (-22 - 10 * S(2 * t - sx), 0, 0)
    soft(p, t, amp=1.4, side=-9 * d, fl=1.2)
    return p


def turn_l(f):
    return turn(f, 1)


def turn_r(f):
    return turn(f, -1)


# ------------------------------------------------------------------ what a PNJ does: habits, talk, greeting, its watch
def mix(p, bone, target, k):
    """Blend one bone of a pose towards a target by k (0..1)."""
    cur = p.get(bone, (0.0, 0.0, 0.0))
    p[bone] = tuple(c + (t - c) * k for c, t in zip(cur, target))


def idle2(f):
    """Looks at its own fingers, picks the shard on its left out of the air, turns it, lets it go."""
    n = 240.0
    up = EASE(CL((f - 8) / 46.0)) * (1 - EASE(CL((f - 188) / 44.0)))            # the left arm, up and back down
    open_ = EASE(CL((f - 48) / 40.0))                                          # fingers unfolding one joint after the other
    take = EASE(CL((f - 84) / 34.0)) * (1 - EASE(CL((f - 172) / 50.0)))        # the shard, drawn in and released
    look = EASE(CL((f - 30) / 40.0)) * (1 - EASE(CL((f - 196) / 36.0)))
    p = stand(f, 1 - 0.7 * look, n)
    mix(p, 'armU.L', (-58, 6, 0), up)
    mix(p, 'armF.L', (-104 + 6 * S(TAU * f / 60.0), 0, 0), up)
    mix(p, 'hand.L', (-4, 0, 30 * S(TAU * (f - 120) / 60.0) * take), up)
    mix(p, 'fing.L', (-82 + 78 * open_ - 30 * take, 0, 0), up)
    tilt = S(TAU * (f - 110) / 80.0) * take                                    # the mask leans one way, then the other
    M.add(p, 'neck', (6 * look, -6 * look + 9 * tilt, 6 * look))
    M.add(p, 'head', (10 * look, 20 * tilt, 8 * look))
    M.add(p, 'chest', (3 * look, 0, 5 * look))
    soft(p, TAU * f / n, amp=1 - 0.4 * look)
    rest = FLECKS['fleck.A']
    spot = (0.30, -0.56, 2.44)                                                  # between its fingers and its eyes
    x, y, z = p['fleck.A_loc']
    p['fleck.A_loc'] = tuple(c * (1 - take) + (b - a) * take for c, a, b in zip((x, y, z), rest, spot))
    r = p['fleck.A']
    spin = EASE(CL((f - 112) / 60.0))
    p['fleck.A'] = (r[0] * (1 - take), r[1] * (1 - take) + 180 * spin * take, r[2] * (1 - take) + 90 * take)
    late = EASE(CL((f - 172) / 30.0)) * (1 - EASE(CL((f - 214) / 24.0)))        # its eyes follow the shard home
    M.add(p, 'head', (8 * late, 0, 26 * late))
    M.add(p, 'neck', (4 * late, 0, 10 * late))
    return p


def talk(f):
    """Bent at the waist to bring the mask down to a player; the hands do the talking."""
    n = 120.0
    t = TAU * f / n
    p = {'root_loc': (0.02 * S(t), 0.10, -0.07 - 0.015 * S(2 * t))}
    M.stance(p, RIG)
    p['spine'] = (28 + 3 * S(2 * t), -2 * S(t), 0)
    p['chest'] = (18 + 2 * S(2 * t - 0.7), 0, 4 * S(t))
    p['neck'] = (8 + 4 * S(2 * t - 1.3), 10 * S(t - 0.5), 0)
    p['head'] = (-34 + 5 * S(2 * t - 2.0), 14 * S(t - 0.9), 6 * S(t))            # one side, then the other
    point = BUMP(f, 84, 26)                                                      # the long index, at the sky
    for sx, s in ((1, 'L'), (-1, 'R')):
        ph = 0.0 if sx > 0 else 1.6
        k = point if sx < 0 else 0.0
        p[f'armU.{s}'] = (-62 - 8 * S(t - ph) - 88 * k, -sx * (10 + 8 * S(2 * t - ph)) + sx * 6 * k, 0)
        p[f'armF.{s}'] = (-58 - 16 * S(2 * t - ph - 0.8) + 46 * k, 0, 0)
        p[f'hand.{s}'] = (-10 + 14 * S(2 * t - ph - 1.4) * (1 - k), 0, sx * (20 + 55 * S(t - ph)) * (1 - k))   # palms turning over
        p[f'fing.{s}'] = (-24 - 22 * S(2 * t - ph - 2.2) * (1 - k) + 22 * k, 0, 0)
    soft(p, t, amp=1.2, push=-10)
    return p


def wave(f):
    """One endless arm unfolds overhead; then only the wrist and the fingers move."""
    up = EASE(CL((f - 6) / 50.0)) * (1 - EASE(CL((f - 104) / 40.0)))
    el = EASE(CL((f - 24) / 40.0)) * (1 - EASE(CL((f - 98) / 36.0)))             # the elbow opens after the shoulder
    wv = EASE(CL((f - 52) / 10.0)) * (1 - EASE(CL((f - 98) / 12.0)))
    p = stand(f, 1 - 0.6 * up, 150.0)
    mix(p, 'armU.R', (-168, -14, 0), up)
    mix(p, 'armF.R', (-96 + 92 * el, 0, 0), up)
    w1 = S(TAU * (f - 52) / 24.0) * wv
    w2 = S(TAU * (f - 58) / 24.0) * wv
    mix(p, 'hand.R', (0, 34 * w1, 0), up)
    mix(p, 'fing.R', (-10, 30 * w2, 0), up)
    M.add(p, 'spine', (0, -5 * up, 0))                                           # the body leans away from the raised arm
    M.add(p, 'chest', (-3 * up, -5 * up, -6 * up))
    M.add(p, 'neck', (0, 14 * up + 3 * w1, 0))
    M.add(p, 'head', (-4 * up, 10 * up, 0))
    soft(p, TAU * f / 150.0, side=7 * up + 3 * w2)
    return p


def work(f):
    """Its watch: crouches to the ground and listens through its fingers, then stands tall and scans."""
    n = 240.0
    t = TAU * f / n
    c = EASE(CL((f - 4) / 44.0)) * (1 - EASE(CL((f - 88) / 40.0)))               # crouched
    hear = EASE(CL((f - 44) / 14.0)) * (1 - EASE(CL((f - 86) / 20.0)))           # the mask goes sideways: it listens
    tall = EASE(CL((f - 126) / 26.0)) * (1 - EASE(CL((f - 214) / 24.0)))         # on its toes
    lf = EASE(CL((f - 136) / 26.0)) * (1 - EASE(CL((f - 170) / 26.0)))           # far left
    rt = EASE(CL((f - 176) / 26.0)) * (1 - EASE(CL((f - 212) / 26.0)))           # far right
    yaw = lf - rt
    p = stand(f, 1 - 0.8 * max(c, tall), n)
    x, y, z = p['root_loc']
    p['root_loc'] = (x, y + 0.16 * c, z - 0.62 * c + 0.05 * tall)
    M.stance(p, RIG, pitch=(24 * tall + 18 * c, 24 * tall + 18 * c))
    M.add(p, 'spine', (26 * c - 5 * tall, 0, 14 * yaw))
    M.add(p, 'chest', (20 * c - 6 * tall, 6 * c, 16 * yaw))
    M.add(p, 'neck', (-12 * c - 4 * tall, 12 * hear, 18 * yaw))
    M.add(p, 'head', (-22 * c + 2 * tall, 26 * hear, 30 * yaw))
    mix(p, 'armU.R', (-58, 8, 0), c)                                             # the right hand goes down to the ground
    mix(p, 'armF.R', (-46, 0, 0), c)
    mix(p, 'hand.R', (26, 0, 0), c)
    mix(p, 'fing.R', (-6 + 8 * hear * S(TAU * f / 20.0), 0, 0), c)               # the fingertips feel for it
    mix(p, 'armU.L', (-34, -42, 0), c)                                           # the other arm held out for balance
    mix(p, 'armF.L', (-74, 0, 0), c)
    for sx, s in ((1, 'L'), (-1, 'R')):
        M.add(p, f'armU.{s}', (6 * tall, -sx * 9 * tall, 0))
        M.add(p, f'fing.{s}', (-14 * tall, 0, 0))
    soft(p, t, amp=1 - 0.3 * c, push=-12 * c, side=-10 * yaw)
    ring = TAU * EASE(CL((f - 112) / 116.0))                                     # the shards go once round it
    for i, (nm, (rx_, ry_, rz_)) in enumerate(FLECKS.items()):
        a = ring * (1 if i != 1 else -1)                                         # the high one goes the other way
        lx, ly, lz = p[nm + '_loc']
        p[nm + '_loc'] = (lx + rx_ * C_(a) - ry_ * S(a) - rx_, ly + rx_ * S(a) + ry_ * C_(a) - ry_,
                          lz + 0.12 * S(ring) * (1 - 2 * (i % 2)))
    return p


# ------------------------------------------------------------------ arrival and end
def spawn(f):
    """A shadow lying flat, face down: it comes up in one piece, stiff, hinged at the feet."""
    rise = EASE(CL((f - 34) / 62.0))
    rise = rise * rise * (3 - 2 * rise) if rise < 1 else 1.0                    # slow off the floor, then all at once
    over = M.jelly((f - 92) / 60.0, 1.15, 2.6) if f > 92 else 0.0               # past upright, backward, and it catches itself
    th = 90 * (1 - rise) - 15 * over
    k = EASE(CL((f - 122) / 52.0))                                              # stiffness leaving: it becomes itself
    p = stand(0, 1.0)
    base = dict(p)
    for b in list(p):
        if b != 'root_loc':
            mix(p, b, (0, 0, 0), 1 - k)
    if f < 122:
        p['root_loc'] = (0, 0, 0)
        p['hips'] = (th, 0, 0)
        M.topple(p, 'hips', HIPZ)
        x, y, z = p['root_loc']
        lie = EASE(CL((th - 55) / 30.0))
        p['root_loc'] = (x, y, z + ANK * (1 - C_(math.radians(th))) + 0.10 * lie + 0.02 * S(math.pi * lie))                                # it lies on its own thickness
        for s in 'LR':                                                          # the soles never leave the ground: it hinges at the ankles
            p[f'legU.{s}'] = (0, 0, 0)
            p[f'legF.{s}'] = (-9.6 * lie, 0, 0)
            p[f'foot.{s}'] = (-th + 9.6 * lie, 0, 0)
    else:
        x, y, z = base['root_loc']
        p['root_loc'] = (x * k, y * k, z * k)
        M.stance(p, RIG)
    flung = max(0.0, over) * (1 - k)                                            # the arms thrown forward to stop the fall
    sw = M.jelly((f - 108) / 60.0, 0.9, 2.2) if f > 108 else 0.0                # then they drop and swing out
    for sx, s in ((1, 'L'), (-1, 'R')):
        M.add(p, f'armU.{s}', (-70 * flung + 14 * sw, -sx * 3 * (1 - k), 0))
        M.add(p, f'armF.{s}', (-40 * flung - 8 * sw, 0, 0))
        M.add(p, f'fing.{s}', (-50 * flung + 10 * BUMP(f, 16, 8) * (1 if sx > 0 else 0), 0, 0))   # one hand twitches first
    M.add(p, 'spine', (10 * flung, 0, 0))
    turn_ = EASE(CL((f - 128) / 46.0))                                          # the mask unscrews towards you, last
    snap = BUMP(f, 178, 5)
    M.add(p, 'neck', (-17 * (1 - rise), 0, 16 * (1 - turn_)))
    M.add(p, 'head', (26 * rise * (1 - turn_), 10 * snap, 44 * (1 - turn_)))
    soft(p, TAU * f / 180.0, amp=0.3 + 0.7 * k, push=10 * BUMP(f, 78, 26) - 16 * over * (1 - k), fl=k)
    M.add(p, 'tend1.R', (30 * (1 - rise), 0, 0))                                # the lock under its cheek lies along its back
    rx_, ry_, rz_ = p['root_loc']
    for i, (n, (ax, ay, az)) in enumerate(FLECKS.items()):                      # the shards lie on the ground, then climb home
        g = EASE(CL((f - 112 - 12 * i) / 44.0))
        lx, ly, lz = p[n + '_loc']
        floor = (ax * 0.8, ay * 0.8 - 0.5, 0.19)                                # where it lies, in the world
        p[n + '_loc'] = tuple(l * g + (w - a - r) * (1 - g) for l, w, a, r in zip((lx, ly, lz), floor, (ax, ay, az), (rx_, ry_, rz_)))
        p[n] = tuple(v * g for v in p[n][:2]) + (p[n][2] * g + 300 * (1 - g) * (1 - g),)
    return p


def death(f):
    """It stiffens, leaves the ground, hangs with its arms out; then it comes apart upward, in shards."""
    stiff = EASE(CL(f / 22.0))
    up = EASE(CL((f - 20) / 48.0))                                              # off the ground
    limp = EASE(CL((f - 104) / 40.0))                                           # what is left lets go
    still = 1 - EASE(CL((f - 112) / 40.0))
    p = stand(f, 1 - stiff)
    z = 0.50 * up - 0.07 * limp + 0.02 * S(TAU * f / 50.0) * up * still
    p['root_loc'] = (p['root_loc'][0] * (1 - stiff), 0, -0.03 * (1 - up) + z)
    M.stance(p, RIG, pitch=(30 * stiff * (1 - up), 30 * stiff * (1 - up)))      # on its toes, pulled from above
    hang = EASE(CL((z - 0.10) / 0.25))                                          # then the legs dangle
    for i, s in enumerate('LR'):
        mix(p, f'legU.{s}', (-6 + 10 * i - 4 * limp, 0, 0), hang)
        mix(p, f'legF.{s}', (12 + 16 * i + 10 * limp, 0, 0), hang)
        mix(p, f'foot.{s}', (52 + 10 * limp, 0, 0), hang)   # the toes drop once they clear the ground
    back = stiff * (1 - EASE(CL((f - 70) / 22.0)))                              # the mask thrown at the sky, then let fall
    drop = EASE(CL((f - 70) / 22.0))
    mix(p, 'spine', (-8 * back + 12 * limp, 0, 0), stiff)
    mix(p, 'chest', (-10 * back + 10 * limp, 0, 0), stiff)
    mix(p, 'neck', (-22 * back + 6 * drop, 0, 0), stiff)
    mix(p, 'head', (-36 * back + 8 * drop, 0, 0), stiff)
    cross = EASE(CL((f - 22) / 40.0))
    fall = EASE(CL((f - 104) / 26.0))
    sw = M.jelly((f - 118) / 60.0, 1.3, 4.0) if f > 118 else 0.0                # they drop, swing once, hang
    for sx, s in ((1, 'L'), (-1, 'R')):
        out = cross * (1 - fall)
        mix(p, f'armU.{s}', (-4 * out, -sx * (84 * out + 4 * (1 - out) + 12 * sw), 0), stiff)
        mix(p, f'armF.{s}', (-6 - 10 * fall, -sx * 6 * out, 0), stiff)
        mix(p, f'hand.{s}', (0, -sx * 10 * out, 0), stiff)
        mix(p, f'fing.{s}', (-34 * stiff * (1 - fall) - 8 * fall, 0, 0), stiff)
    soft(p, TAU * f / 180.0, amp=1 - stiff * 0.8, push=-6 * back, fl=1 - stiff)

    def gone(start, dur):                                                       # 0..1, leaving fast and coming to rest
        u = CL((f - start) / float(dur))
        return 1 - (1 - u) ** 3

    for i, n in enumerate(FLECKS):                                              # first the shards
        g = gone(52 + 7 * i, 80)
        lx, ly, lz = p[n + '_loc']
        p[n + '_loc'] = (lx, ly, lz + z + (1.5 + 0.35 * i) * g)
        p[n] = (p[n][0], p[n][1] + 300 * g, p[n][2])
    g = gone(78, 72)                                                            # the front tabard, then the back one
    p['tabF.1_loc'] = (0.25 * g, -0.55 * g, 1.25 * g)
    p['tabF.1'] = (-70 * g, 40 * g, 150 * g)
    p['tabF.2'] = (-30 * g, 0, 0)
    g = gone(88, 66)
    p['tabB.1_loc'] = (-0.30 * g, 0.50 * g, 1.75 * g)
    p['tabB.1'] = (60 * g, -30 * g, -200 * g)
    p['tabB.2'] = (40 * g, 0, 0)
    g = gone(96, 58)                                                            # the crest lifts off the head
    p['crest_loc'] = (0, 0.12 * g, 0.50 * g)
    p['crest'] = (-40 * g, 0, 0)
    g = gone(106, 50)                                                           # and the head off the neck, turning
    p['head_loc'] = (0, -0.10 * g, 0.85 * g)
    M.add(p, 'head', (-14 * g, 0, 160 * g))
    return p


MOB['speeds'] = {'Walk': M.studs_per_second(RIG, WALK['stride'], WALK['duty'], WALK_N, STUDS)}

CLIPS = {'Idle': (180, idle), 'Idle2': (240, idle2), 'Talk': (120, talk), 'Wave': (150, wave), 'Work': (240, work),
         'Walk': (WALK_N, walk), 'TurnL': (64, turn_l), 'TurnR': (64, turn_r),
         'Spawn': (190, spawn), 'Death': (170, death)}
