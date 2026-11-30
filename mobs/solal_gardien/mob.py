# SOLAL, le gardien rieur: a tall, colourful, smiling human who never picks a fight but stands between
# the players and whatever comes at them. Sun shield on the left arm, rainbow scarf, a blue bird on his shoulder.
# Units: metres, Z up, front = -Y, the mob's left = +X. STUDS 4 -> about 11 studs tall. Clips at 60 fps.
import math
import motion as M
S, C_, TAU = math.sin, math.cos, math.tau
EASE = lambda u: u * u * (3 - 2 * u)
CL = lambda u: max(0.0, min(1.0, u))


def BUMP(f, centre, half):
    """0 .. 1 .. 0 around a frame: one habit, once"""
    return EASE(CL(1 - abs(f - centre) / half))


NAME = 'SolalGardien'
STUDS = 4.0
FPS = 60

# skin in 2 tones, ginger hair in 3, a teal tunic in 3, a sun-yellow cape in 3, cream trousers, brown leather,
# gold, and the rainbow (R1..R6) kept for the scarf, the cape's hem and small patches.
PALETTE = dict(
    SK='ffcf9f', SD='e6a878', CH='ff8f8f',
    HA='e8642a', HL='ff8f3f', HD='b8431a',
    EW='ffffff', EI='2b78e0', EP='1a1a2e', TE='fffdf2', MO='7a2233',
    TU='1fb7a6', TL='62e2d0', TD='13877b',
    CY='ffd23f', CL='ffeb94', CD='e0a31e',
    PA='f5ecd8', PD='d3c4a2',
    BR='8a4b2a', BL='b3703f', BD='5a2f18', GO='ffc93c',
    R1='ff4d5e', R2='ff9a3c', R4='4cd964', R5='3fa9f5', R6='9b6cf0',
    BW='f7fbff',
    SG='fff2a0', HG='ff6fa5')
GLOW = {'SG', 'HG'}                          # the sun's face on the shield, the heart on his belt
NOSTUD = ('EW', 'EI', 'EP', 'TE', 'MO', 'GO', 'SG', 'HG', 'CH')

MOB = dict(
    id='solal_gardien', name='Solal, le Gardien Rieur', accent='#ffd23f',
    tag='PNJ protecteur · 11 studs · rieur et rassurant', kind='pnj',
    weapon=['shield'],
    hits={})
HITS = dict(
    Attack=dict(win=(36, 46), shape='cone', deg=110, range=7.5, note='coup de bouclier-soleil qui renvoie le mob'),
    Attack2=dict(win=(44, 62), shape='line', w=4.0, range=18, weapon=['head'],
                          note='« OUST ! » : un souffle qui repousse en ligne droite'),
    Special=dict(win=(74, 88), shape='circle', range=12,
                 note='onde de lumière autour du bouclier planté : tout recule'))
MOB.update(
    loops=['Talk', 'Work'],
    moves={
        'Idle': "un poing sur la hanche, le bouclier-soleil au côté, il sautille sur la pointe des pieds sans tenir en place et balaie les environs du regard, tout sourire ; une fois par tour l'oiseau bleu sautille sur son épaule en battant des ailes et il hausse les sourcils vers lui",
        'Idle2': "lève son bouclier devant le visage, souffle dessus, le frotte en rond avec l'avant-bras, puis penche la tête d'un côté et de l'autre pour vérifier que le soleil brille, hausse les sourcils, ravi, et le rabaisse",
        'Talk': "se penche très bas vers toi, la main droite sur le genou, hoche la tête en parlant ; puis la main quitte le genou pour dessiner de grands ronds, la mâchoire n'arrête pas, les sourcils dansent",
        'Wave': "se hisse sur la pointe des pieds et salue à grands moulinets du bras droit au-dessus de la tête, tout le buste suit ; l'oiseau bat des ailes en même temps, puis il retombe sur ses talons",
        'Work': "monte la garde : la main en visière, il scrute loin à gauche, pivote le buste, scrute à droite, piétine deux fois sur place ; puis il se retourne à demi et lève le pouce derrière lui : « tout va bien »",
        'Walk': "grandes enjambées élastiques, le menton haut, le bras libre balance large, le bouclier porté devant le flanc ; la cape et l'écharpe dansent, l'oiseau se cramponne",
        'Run': "sprint penché en avant, le bouclier tendu devant lui comme une étrave, genoux hauts ; cape et écharpe à l'horizontale, la mèche couchée, l'oiseau plaqué ailes ouvertes",
        'TurnL': "le regard part d'abord, puis il pivote à petits pas pressés ; la cape et la sacoche arrivent en retard",
        'TurnR': "le regard part d'abord, puis il pivote à petits pas pressés ; la cape et la sacoche arrivent en retard",
        'Attack': "fait « non, non » de la main et de la tête, arme le bouclier bas contre sa hanche gauche, puis le remonte d'un grand coup de bas en haut en avançant le pied : le mob est renvoyé ; il finit le bouclier dressé devant le visage, la cape en retard",
        'Attack2': "se cambre en gonflant la poitrine, les sourcils levés, met la main droite en porte-voix et se jette en avant : « OUST ! » — la mâchoire grande ouverte, un souffle part en ligne droite, l'oiseau est décoiffé",
        'Special': "bondit à pieds joints, genoux repliés, le bouclier brandi à deux mains au-dessus de la tête, la cape en parachute ; il retombe un genou à terre en plantant le bouclier-soleil devant lui : l'onde part tout autour ; il se relève en s'époussetant l'épaule",
        'Hit': "le coup le fait pivoter sur le pied droit, la jambe gauche en l'air, il mouline des deux bras pour ne pas tomber, l'oiseau décolle de son épaule ; il se rattrape, secoue la tête et sourit de plus belle",
        'Death': "sonné : il tourne sur lui-même comme une toupie, les bras ballants, tombe assis les jambes droit devant lui, lève le pouce pour rassurer tout le monde, puis se couche sur le dos, les bras en croix ; l'oiseau se pose sur son ventre",
        'Spawn': "accroupi tout petit derrière son bouclier-soleil tenu devant le visage ; il jette un œil par-dessus, à gauche, à droite, puis se déplie d'un bond, les bras grands ouverts, et éclate de rire",
    })
MOB['voice'] = dict(cry='cackle', matter='flesh', step='boot', weapon='smash', element='light',
                    attacks={'Attack2': 'blast', 'Special': 'quake'}, rough=0.05, pitch=1.1,
                    spawn='rise', death='fall', treat='dry')    # a clear laugh with nothing dark around it
MOB['fx'] = dict(style='arcane', spawn='rise', death='soul')     # stars and thin rings of sunlight
MOB['lights'] = ['SG', 'HG']

SHO = 0.43                                   # shoulder joint, off the middle
BONES = [('root', (0, 0, 0), (0, 0, 0.3), None),
         ('hips', (0, 0, 1.30), (0, 0, 1.44), 'root'),
         ('spine', (0, 0, 1.44), (0, 0, 1.76), 'hips'),
         ('chest', (0, 0, 1.76), (0, 0, 2.10), 'spine'),
         ('head', (0, 0, 2.14), (0, 0, 2.62), 'chest'),
         ('jaw', (0, 0.08, 2.28), (0, -0.25, 2.20), 'head'),
         ('brows', (0, -0.25, 2.53), (0, -0.25, 2.60), 'head'),
         ('tuft', (0, -0.08, 2.70), (0, -0.16, 2.84), 'head'),
         ('plume', (0.26, 0.08, 2.56), (0.34, 0.18, 2.86), 'head'),
         ('scarf.1', (0.16, 0.24, 2.10), (0.20, 0.31, 1.82), 'chest'),
         ('scarf.2', (0.20, 0.31, 1.82), (0.22, 0.34, 1.54), 'scarf.1'),
         ('cape.1', (0, 0.22, 2.08), (0, 0.27, 1.62), 'chest'),
         ('cape.2', (0, 0.27, 1.62), (0, 0.30, 1.14), 'cape.1'),
         ('armL.U', (SHO, 0, 2.04), (0.47, 0, 1.66), 'chest'),
         ('armL.F', (0.47, 0, 1.66), (0.49, -0.03, 1.30), 'armL.U'),
         ('handL', (0.49, -0.03, 1.30), (0.49, -0.03, 1.12), 'armL.F'),
         ('shield', (0.49, -0.03, 1.48), (0.62, -0.03, 1.48), 'armL.F'),
         ('armR.U', (-SHO, 0, 2.04), (-0.47, 0, 1.66), 'chest'),
         ('armR.F', (-0.47, 0, 1.66), (-0.49, -0.03, 1.30), 'armR.U'),
         ('handR', (-0.49, -0.03, 1.30), (-0.49, -0.03, 1.12), 'armR.F'),
         ('thumbR', (-0.49, -0.11, 1.26), (-0.49, -0.19, 1.30), 'handR'),
         ('satchel', (-0.33, 0.06, 1.40), (-0.40, 0.10, 1.04), 'hips'),
         ('charm', (-0.41, 0.12, 1.04), (-0.41, 0.12, 0.84), 'satchel'),
         ('bird', (-0.43, 0, 2.15), (-0.43, 0, 2.30), 'chest'),
         ('aile.L', (-0.345, 0, 2.275), (-0.32, 0, 2.17), 'bird'),
         ('aile.R', (-0.515, 0, 2.275), (-0.54, 0, 2.17), 'bird'),
         ('pan.F', (0, -0.18, 1.26), (0, -0.20, 0.96), 'hips'),
         ('pan.B', (0, 0.18, 1.26), (0, 0.20, 0.96), 'hips')]
HIPW = 0.16
for s, sx in (('L', 1), ('R', -1)):
    BONES += [(f'legU.{s}', (HIPW * sx, 0, 1.30), (HIPW * sx, 0, 0.68), 'hips'),
              (f'legF.{s}', (HIPW * sx, 0, 0.68), (HIPW * sx, 0, 0.16), f'legU.{s}'),
              (f'foot.{s}', (HIPW * sx, 0, 0.16), (HIPW * sx, -0.16, 0.04), f'legF.{s}')]

RAINBOW = ('R1', 'R2', 'CY', 'R4', 'R5', 'R6')
SHC = (-0.03, 1.48)                          # the shield's centre, in y and z


def build(K):
    span, sides, limb = K.span, K.sides, K.limb

    def both(y0, y1, x0, x1, z0, z1, key, bone):
        for sx, s in sides():
            span(y0, y1, x0 * sx, x1 * sx, z0, z1, key, bone.replace('%', s))

    # ---------------- legs: cream trousers tucked into tall brown boots ----------------
    for sx, s in sides():
        u, f, ft = f'legU.{s}', f'legF.{s}', f'foot.{s}'
        span(-0.13, 0.13, 0.03 * sx, 0.29 * sx, 0.66, 1.32, 'PA', u)             # thigh
        span(0.115, 0.14, 0.05 * sx, 0.27 * sx, 0.70, 1.26, 'PD', u)             # back shade
        span(-0.12, 0.12, 0.04 * sx, 0.28 * sx, 0.42, 0.70, 'PA', f)             # knee and upper shin
        span(-0.135, 0.135, 0.025 * sx, 0.295 * sx, 0.14, 0.46, 'BR', f)         # boot leg
        span(-0.145, 0.145, 0.015 * sx, 0.305 * sx, 0.43, 0.49, 'BL', f)         # turned-down cuff
        span(-0.26, 0.13, 0.02 * sx, 0.30 * sx, 0.035, 0.16, 'BR', ft)           # boot
        span(-0.30, -0.26, 0.04 * sx, 0.28 * sx, 0.035, 0.13, 'BL', ft)          # round toe
        span(-0.305, 0.135, 0.015 * sx, 0.305 * sx, 0.0, 0.04, 'BD', ft)         # sole

    # ---------------- hips, belt and the tunic's two tails ----------------
    span(-0.17, 0.17, -0.32, 0.32, 1.22, 1.44, 'TU', 'hips')
    span(0.15, 0.18, -0.29, 0.29, 1.24, 1.42, 'TD', 'hips')
    span(-0.185, 0.185, -0.335, 0.335, 1.37, 1.455, 'BR', 'hips')                # belt
    span(-0.20, -0.185, -0.07, 0.07, 1.375, 1.45, 'GO', 'hips')                  # buckle plate
    span(-0.21, -0.20, -0.045, 0.045, 1.405, 1.435, 'HG', 'hips')                # the heart on it: two lobes...
    span(-0.21, -0.20, -0.02, 0.02, 1.385, 1.405, 'HG', 'hips')                  # ...and its point
    span(-0.19, -0.165, -0.24, 0.24, 0.98, 1.26, 'TU', 'pan.F')                  # front tail
    span(-0.20, -0.19, -0.24, 0.24, 0.98, 1.03, 'CY', 'pan.F')                   # its yellow hem
    span(0.165, 0.19, -0.24, 0.24, 0.98, 1.26, 'TD', 'pan.B')                    # back tail
    span(0.19, 0.20, -0.24, 0.24, 0.98, 1.03, 'CD', 'pan.B')

    # ---------------- trunk: narrow waist, a big open chest ----------------
    span(-0.18, 0.18, -0.30, 0.30, 1.44, 1.78, 'TU', 'spine')
    span(0.16, 0.19, -0.27, 0.27, 1.46, 1.76, 'TD', 'spine')
    span(-0.21, 0.21, -0.37, 0.37, 1.74, 2.10, 'TU', 'chest')
    span(0.19, 0.22, -0.34, 0.34, 1.76, 2.08, 'TD', 'chest')
    span(-0.225, -0.21, -0.26, 0.26, 1.80, 2.06, 'TL', 'chest')                  # chest panel catching the light
    both(-0.19, 0.19, 0.33, 0.52, 2.00, 2.14, 'CY', 'chest')                     # round yellow shoulders
    both(-0.15, 0.15, 0.37, 0.50, 2.14, 2.17, 'CL', 'chest')
    span(-0.09, 0.09, -0.10, 0.10, 2.08, 2.17, 'SD', 'chest')                    # neck

    # ---------------- head: a wide open face ----------------
    H = 'head'
    span(-0.24, 0.22, -0.25, 0.25, 2.16, 2.62, 'SK', H)
    both(-0.05, 0.06, 0.25, 0.295, 2.33, 2.46, 'SK', H)                          # ears
    both(-0.03, 0.04, 0.295, 0.30, 2.36, 2.43, 'SD', H)
    span(-0.27, 0.25, -0.275, 0.275, 2.60, 2.72, 'HA', H)                        # hair: a thick ginger mop
    span(-0.21, 0.19, -0.21, 0.21, 2.72, 2.765, 'HL', H)
    span(0.22, 0.275, -0.265, 0.265, 2.24, 2.62, 'HD', H)                        # down the back of the head
    both(-0.03, 0.22, 0.25, 0.285, 2.47, 2.62, 'HA', H)                          # over the ears
    both(-0.11, -0.03, 0.25, 0.275, 2.38, 2.60, 'HD', H)                         # sideburns
    for x0, zb, k in ((-0.27, 2.565, 'HA'), (-0.18, 2.585, 'HL'), (-0.09, 2.57, 'HA'), (0.0, 2.59, 'HL'),
                      (0.09, 2.575, 'HA'), (0.18, 2.56, 'HD')):
        span(-0.285, -0.24, x0, x0 + 0.09, zb, 2.62, k, H)                       # a short jagged fringe, clear of the brows

    # the face is one flat mosaic: every feature is a tile level with the skin around it, so no feature
    # has an edge of its own and the contour only runs round the head, the nose, the brows and the jaw.
    cells = {}

    def paint(x0, x1, z0, z1, key):                                              # coordinates in thousandths, cells of 5
        for x in range(x0, x1, 5):
            for z in range(z0, z1, 5):
                cells[(x, z)] = key

    paint(-250, 250, 2245, 2600, 'SK')
    for sx in (1, -1):
        e0, e1 = (60, 190) if sx > 0 else (-190, -60)
        paint(e0, e1, 2380, 2500, 'EW')                                          # big eyes, wide open
        paint(e0 + 40, e0 + 100, 2380, 2470, 'EI')
        paint(e0 + 55, e0 + 85, 2400, 2450, 'EP')
        paint(e0 + 65, e0 + 85, 2430, 2450, 'EW')                                # the spark in each, on the same side
        c0, c1 = (160, 230) if sx > 0 else (-230, -160)
        paint(c0, c1, 2280, 2335, 'CH')                                          # rosy cheeks
        for fx, fz in ((65, 2350), (115, 2350), (90, 2335)):
            paint(min(sx * fx, sx * (fx + 15)), max(sx * fx, sx * (fx + 15)), fz, fz + 15, 'SD')   # freckles
        m0, m1 = (110, 130) if sx > 0 else (-130, -110)
        paint(m0, m1, 2265, 2305, 'MO')                                          # the corners of the smile, turned up
        m0, m1 = (130, 145) if sx > 0 else (-145, -130)
        paint(m0, m1, 2295, 2320, 'MO')
    paint(-110, 110, 2245, 2295, 'TE')                                           # the smile: a full row of teeth
    paint(-110, 110, 2295, 2305, 'MO')
    done = set()
    for (x, z) in sorted(cells, key=lambda c: (c[1], c[0])):                     # merge equal cells into big tiles
        if (x, z) in done:
            continue
        k = cells[(x, z)]
        x1 = x
        while cells.get((x1 + 5, z)) == k and (x1 + 5, z) not in done:
            x1 += 5
        z1 = z
        while all(cells.get((xx, z1 + 5)) == k and (xx, z1 + 5) not in done for xx in range(x, x1 + 5, 5)):
            z1 += 5
        for xx in range(x, x1 + 5, 5):
            for zz in range(z, z1 + 5, 5):
                done.add((xx, zz))
        span(-0.26, -0.24, x / 1000, (x1 + 5) / 1000, z / 1000, (z1 + 5) / 1000, k, H)
    for z0, z1, k in ((2.325, 2.36, 'SD'), (2.36, 2.385, 'BW'), (2.385, 2.40, 'SD')):
        span(-0.285, -0.25, -0.032, 0.032, z0, z1, k, H)                         # nose, the plaster wrapped round it
    span(-0.246, -0.24, -0.10, 0.10, 2.17, 2.245, 'MO', H)                       # inside the mouth, behind the jaw
    span(-0.249, -0.246, -0.055, 0.055, 2.17, 2.21, 'CH', H)                     # tongue
    span(-0.26, -0.249, -0.25, 0.25, 2.15, 2.243, 'SK', 'jaw')                   # the jaw: a plate that drops
    span(-0.26, 0.02, -0.25, 0.25, 2.13, 2.158, 'SD', 'jaw')
    both(-0.275, -0.25, 0.05, 0.20, 2.525, 2.55, 'HD', 'brows')                  # eyebrows: one bar each, on a bone of their own
    span(-0.14, -0.02, -0.07, 0.07, 2.70, 2.79, 'HA', 'tuft')                    # the tuft that never lies flat
    span(-0.19, -0.08, -0.05, 0.05, 2.76, 2.84, 'HL', 'tuft')
    span(-0.23, -0.15, -0.03, 0.03, 2.80, 2.86, 'HA', 'tuft')
    limb((0.265, 0.08, 2.56), (0.30, 0.13, 2.72), 0.05, 0.03, 'R1', 'plume')     # a feather behind the ear
    limb((0.30, 0.13, 2.71), (0.33, 0.17, 2.82), 0.07, 0.03, 'R2', 'plume')
    limb((0.325, 0.165, 2.81), (0.345, 0.19, 2.88), 0.045, 0.03, 'CY', 'plume')

    # ---------------- rainbow scarf: a ring, a knot, two tails down the back ----------------
    span(-0.235, 0.235, -0.23, 0.23, 2.07, 2.135, 'R1', 'chest')
    span(-0.245, 0.245, -0.24, 0.24, 2.045, 2.075, 'R2', 'chest')
    span(-0.28, -0.235, 0.06, 0.18, 2.02, 2.12, 'R5', 'chest')                   # the knot, off to his left
    a, c = (0.16, 0.25, 2.10), (0.20, 0.31, 1.82)
    for i, k in enumerate(RAINBOW):
        t0, t1 = i / 6.0, (i + 1) / 6.0
        pa = tuple(a[j] + (c[j] - a[j]) * t0 for j in range(3))
        pc = tuple(a[j] + (c[j] - a[j]) * t1 for j in range(3))
        limb(pa, pc, 0.15, 0.035, k, 'scarf.1')
    a, c = (0.20, 0.31, 1.82), (0.22, 0.34, 1.54)
    for i, k in enumerate(RAINBOW):
        t0, t1 = i / 6.0, (i + 1) / 6.0
        pa = tuple(a[j] + (c[j] - a[j]) * t0 for j in range(3))
        pc = tuple(a[j] + (c[j] - a[j]) * t1 for j in range(3))
        limb(pa, pc, 0.17, 0.035, k, 'scarf.2')
    span(0.325, 0.36, 0.13, 0.31, 1.50, 1.54, 'GO', 'scarf.2')                   # a little gold fringe

    # ---------------- cape: sun yellow, short, a rainbow along its hem ----------------
    span(0.225, 0.265, -0.41, 0.41, 1.62, 2.10, 'CY', 'cape.1')
    span(0.265, 0.275, -0.36, 0.36, 1.70, 2.04, 'CL', 'cape.1')                  # the light on its back
    span(0.245, 0.29, -0.45, 0.45, 1.14, 1.62, 'CY', 'cape.2')
    span(0.235, 0.245, -0.43, 0.43, 1.16, 1.60, 'CD', 'cape.2')                  # lining
    for i, k in enumerate(('R6', 'R5', 'R4', 'R2', 'R1')):
        span(0.29, 0.30, -0.45, 0.45, 1.14 + i * 0.045, 1.185 + i * 0.045, k, 'cape.2')

    # ---------------- arms: teal sleeves to the elbow, bare forearms ----------------
    for sx, s in sides():
        U, F, Hn = f'arm{s}.U', f'arm{s}.F', f'hand{s}'
        limb((SHO * sx, 0, 2.06), (0.47 * sx, 0, 1.66), 0.19, 0.19, 'TU', U)
        limb((0.462 * sx, 0, 1.74), (0.47 * sx, 0, 1.66), 0.215, 0.215, 'CY', U)   # yellow cuff at the elbow
        limb((0.47 * sx, 0, 1.67), (0.49 * sx, -0.03, 1.30), 0.155, 0.155, 'SK', F)
        span(-0.115, 0.055, 0.42 * sx, 0.56 * sx, 1.13, 1.30, 'SK', Hn)            # palm
        for dy in (-0.09, -0.03, 0.03):
            span(dy - 0.025, dy + 0.02, 0.43 * sx, 0.55 * sx, 1.06, 1.13, 'SD', Hn)   # fingers, curled
    limb((-0.474, -0.006, 1.58), (-0.487, -0.026, 1.36), 0.185, 0.185, 'BR', 'armR.F')   # leather bracer
    span(-0.19, -0.115, -0.525, -0.455, 1.215, 1.30, 'SK', 'thumbR')                     # the thumb he raises

    # ---------------- the sun shield, strapped to the left forearm ----------------
    cy, cz = SHC
    for z0, z1, hw in ((0.0, 0.11, 0.42), (0.11, 0.22, 0.39), (0.22, 0.32, 0.32), (0.32, 0.42, 0.20)):
        for sg in (1, -1):
            span(cy - hw, cy + hw, 0.585, 0.635, cz + sg * z0, cz + sg * z1, 'GO', 'shield')     # gold rim disc
    for z0, z1, hw in ((0.0, 0.10, 0.34), (0.10, 0.20, 0.31), (0.20, 0.29, 0.24), (0.29, 0.34, 0.14)):
        for sg in (1, -1):
            span(cy - hw, cy + hw, 0.635, 0.655, cz + sg * z0, cz + sg * z1, 'R2', 'shield')     # orange field
    for z0, z1, hw in ((0.0, 0.08, 0.21), (0.08, 0.15, 0.18), (0.15, 0.21, 0.11)):
        for sg in (1, -1):
            span(cy - hw, cy + hw, 0.655, 0.675, cz + sg * z0, cz + sg * z1, 'SG', 'shield')     # the sun: it glows
    for sg in (1, -1):
        span(cy + sg * 0.05, cy + sg * 0.10, 0.675, 0.683, cz + 0.03, cz + 0.10, 'BD', 'shield')  # its two eyes
        span(cy + sg * 0.10, cy + sg * 0.135, 0.675, 0.683, cz - 0.06, cz - 0.02, 'BD', 'shield')  # its smile, corners up
    span(cy - 0.10, cy + 0.10, 0.675, 0.683, cz - 0.10, cz - 0.06, 'BD', 'shield')
    for i in range(8):                                                                           # eight rays
        an = TAU * i / 8
        dy, dz = C_(an), S(an)
        K.spike((0.61, cy + 0.40 * dy, cz + 0.40 * dz), (0, dy, dz), 0.17, 0.13, 'R2', 'CY', 'shield')
    span(-0.10, 0.04, 0.565, 0.59, 1.36, 1.42, 'BR', 'shield')                    # two straps round the forearm
    span(-0.10, 0.04, 0.565, 0.59, 1.54, 1.60, 'BR', 'shield')

    # ---------------- satchel on the right hip, a lucky charm under it ----------------
    span(-0.02, 0.22, -0.50, -0.335, 1.04, 1.32, 'BR', 'satchel')
    span(-0.03, 0.23, -0.515, -0.50, 1.18, 1.33, 'BL', 'satchel')                 # flap
    span(0.07, 0.13, -0.525, -0.515, 1.17, 1.22, 'GO', 'satchel')                 # clasp
    span(0.10, 0.12, -0.42, -0.40, 0.92, 1.04, 'BD', 'charm')                     # string
    span(0.07, 0.15, -0.45, -0.37, 0.86, 0.93, 'GO', 'charm')                     # a little gold star...
    span(0.095, 0.125, -0.47, -0.35, 0.88, 0.91, 'GO', 'charm')
    span(0.09, 0.13, -0.43, -0.39, 0.82, 0.86, 'R1', 'charm')                     # ...and a red bead

    # ---------------- the blue bird on his right shoulder ----------------
    B = 'bird'
    span(-0.09, 0.08, -0.51, -0.35, 2.17, 2.30, 'R5', B)                          # body
    span(-0.10, -0.09, -0.49, -0.37, 2.175, 2.26, 'BW', B)                        # white belly
    span(-0.14, -0.02, -0.495, -0.365, 2.28, 2.39, 'R5', B)                       # head
    span(-0.19, -0.14, -0.45, -0.41, 2.31, 2.345, 'R2', B)                        # beak
    for sg in (1, -1):
        span(-0.12, -0.09, -0.43 + sg * 0.066, -0.43 + sg * 0.072, 2.335, 2.365, 'EP', B)   # eyes
        span(-0.03, 0.01, -0.43 + sg * 0.03, -0.43 + sg * 0.05, 2.15, 2.17, 'R2', B)        # feet
    span(0.08, 0.20, -0.47, -0.39, 2.19, 2.23, 'R6', B)                           # tail
    span(-0.06, -0.03, -0.44, -0.42, 2.39, 2.43, 'CY', B)                         # a yellow crest
    span(-0.06, 0.07, -0.345, -0.325, 2.18, 2.28, 'R6', 'aile.L')                 # wings
    span(-0.06, 0.07, -0.535, -0.515, 2.18, 2.28, 'R6', 'aile.R')


# ---- clips at 60 fps. rx+ nods an upright bone forward; on a hanging limb it swings the tip BACK ----
RIG = dict(pelvis='hips', spine='spine', head='head',
           thigh='legU.%', shin='legF.%', foot='foot.%',
           armL=('armL.U', 'armL.F'), armR=('armR.U', 'armR.F'),
           L1=0.62, L2=0.52, toe=0.30, heel=0.13, ankle=0.16, hip=HIPW)


def _planted(p, feet=(0.0, 0.0), lift=(0.0, 0.0), pitch=(0.0, 0.0)):
    """feet stay where they stand while the body moves over them"""
    M.stance(p, RIG, feet=feet, lift=lift, pitch=pitch)
    M.add(p, 'legU.L', (0, 0, 5))
    M.add(p, 'legU.R', (0, 0, -5))
    return p


def _loose(f, period, amp, drag=0.0, flap=0.0, hop=0.0):
    """cape, scarf, tunic tails, tuft, feather, satchel, charm and the bird: all of it late on the body.
    drag > 0 = the air pushes it back; flap opens the bird's wings; hop lifts the bird off the shoulder."""
    ph = TAU * f / period
    back = max(0.0, drag)
    return {'cape.1': (0.5 * amp * (1 + S(ph + 0.8)) + 0.7 * back, 0, 0.35 * amp * S(ph + 0.3)),
            'cape.2': (0.8 * amp * (1 + S(ph + 1.7)) + 0.6 * back, 0, 0.5 * amp * S(ph + 1.2)),
            'scarf.1': (0.7 * amp * (1 + S(ph + 1.3)) + 0.8 * back, 0.6 * amp * S(ph + 0.5), 0),
            'scarf.2': (1.1 * amp * (1 + S(ph + 2.2)) + 0.5 * back, 0.9 * amp * S(ph + 1.4), 0),
            'pan.F': (-0.6 * amp * (1 + S(ph + 1.0)) + 0.2 * min(0.0, drag), 0, 0),
            'pan.B': (0.6 * amp * (1 + S(ph + 2.0)) + 0.5 * back, 0, 0),
            'tuft': (1.2 * amp * S(ph + 1.5) - 0.5 * drag, 0.8 * amp * S(ph + 0.7), 0),
            'plume': (1.0 * amp * S(ph + 2.1) - 0.6 * drag, 0.7 * amp * S(ph + 1.0), 0),
            'satchel': (0.4 * amp * S(ph + 1.1) + 0.2 * back, 0.3 * amp * S(ph + 0.4), 0),
            'charm': (1.4 * amp * S(ph + 2.4) + 0.4 * drag, 1.2 * amp * S(ph + 1.6), 0),
            'bird': (6 * flap * S(ph * 2 + 0.4), 0, 0),
            'bird_loc': (0, 0, hop),
            'aile.L': (0, -78 * flap, 0), 'aile.R': (0, 78 * flap, 0)}


def idle(f):                                    # 180 f = 3 s: cannot stand still, and watches over everything
    ph = TAU * f / 180
    b = 0.5 - 0.5 * C_(TAU * f / 45)                                # four little bounces on his toes
    look = S(ph)
    bh = BUMP(f, 132, 22)                                           # the bird's moment
    fl = bh * (0.5 + 0.5 * S(TAU * f / 9))
    p = {'hips': (0, 0, 4 * S(ph + 0.5)),
         'spine': (-3 + 1.5 * b, 0, -3 * S(ph + 0.5)),
         'chest': (-5 - 2 * b, 2 * S(ph), 6 * S(ph + 0.9)),
         'head': (2 - 3 * b + 4 * bh, 4 * S(2 * ph) - 8 * bh, 24 * look * (1 - bh) - 30 * bh),
         'jaw': (2 + 3 * b + 8 * bh, 0, 0),
         'brows_loc': (0, 0, 0.008 * b + 0.03 * bh),
         'armR.U': (8, 38 + 3 * b, 0), 'armR.F': (-12, -96, 0), 'handR': (0, -12, 0),     # fist on the hip
         'armL.U': (-6 + 3 * S(ph), -8 - 2 * b, -70), 'armL.F': (-22 - 6 * b, 0, 0),
         'root_loc': (0.03 * S(ph + 0.5), 0, 0.03 * b - 0.012)}
    _planted(p, pitch=(13 * b, 13 * b))
    p.update(_loose(f, 90, 5.0 + 3 * b, flap=fl, hop=0.05 * bh * abs(S(TAU * f / 18))))
    return p


_build_body = build


def build(K):
    """the body first, then what a life on the road has left on it"""
    _build_body(K)
    span, sides, limb = K.span, K.sides, K.limb

    def both(y0, y1, x0, x1, z0, z1, key, bone):
        for sx, s in sides():
            span(y0, y1, x0 * sx, x1 * sx, z0, z1, key, bone.replace('%', s))

    # ---------------- legs ----------------
    for sx, s in sides():
        u, f, ft = f'legU.{s}', f'legF.{s}', f'foot.{s}'
        span(-0.012, 0.012, 0.29 * sx, 0.297 * sx, 0.70, 1.28, 'PD', u)           # side seam
        span(-0.06, 0.07, 0.29 * sx, 0.302 * sx, 0.98, 1.12, 'PD', u)             # thigh pocket
        span(-0.01, 0.02, 0.302 * sx, 0.31 * sx, 1.08, 1.11, 'GO', u)             # its button
        for z in (0.20, 0.27, 0.34):
            span(-0.143, -0.135, 0.10 * sx, 0.22 * sx, z, z + 0.022, 'CL', f)     # laces
        span(-0.143, -0.135, 0.15 * sx, 0.17 * sx, 0.20, 0.36, 'CL', f)
        span(-0.149, 0.149, 0.011 * sx, 0.309 * sx, 0.474, 0.492, 'R1' if s == 'L' else 'R5', f)   # one red cuff, one blue
        span(-0.20, -0.14, 0.015 * sx, 0.305 * sx, 0.10, 0.166, 'BD', ft)         # instep strap
        span(-0.19, -0.15, 0.305 * sx, 0.316 * sx, 0.105, 0.155, 'GO', ft)        # its buckle
        span(0.10, 0.138, 0.03 * sx, 0.29 * sx, 0.04, 0.12, 'BD', ft)             # heel counter
        span(-0.305, -0.30, 0.07 * sx, 0.25 * sx, 0.05, 0.075, 'BD', ft)          # toe stitch
    span(-0.128, -0.12, 0.09, 0.21, 0.54, 0.64, 'R1', 'legF.L')                   # left knee: a red patch
    span(-0.132, -0.128, 0.10, 0.12, 0.58, 0.60, 'BW', 'legF.L')                  # stitched on by hand
    span(-0.132, -0.128, 0.18, 0.20, 0.58, 0.60, 'BW', 'legF.L')
    span(-0.132, -0.128, 0.14, 0.16, 0.55, 0.57, 'BW', 'legF.L')
    span(-0.132, -0.128, 0.14, 0.16, 0.61, 0.63, 'BW', 'legF.L')
    span(-0.128, -0.12, -0.22, -0.10, 0.565, 0.615, 'CY', 'legF.R')               # right knee: a yellow star
    span(-0.128, -0.12, -0.185, -0.135, 0.53, 0.65, 'CY', 'legF.R')
    span(-0.132, -0.128, -0.175, -0.145, 0.575, 0.605, 'R2', 'legF.R')
    span(-0.134, -0.13, -0.24, -0.14, 0.86, 0.94, 'R4', 'legU.R')                 # a green patch on the thigh
    span(-0.137, -0.134, -0.23, -0.21, 0.89, 0.91, 'BW', 'legU.R')
    span(-0.137, -0.134, -0.17, -0.15, 0.89, 0.91, 'BW', 'legU.R')

    # ---------------- belt ----------------
    for x in (-0.25, -0.16, 0.16, 0.25):
        span(-0.193, -0.185, x - 0.016, x + 0.016, 1.398, 1.43, 'GO', 'hips')     # studs
    span(-0.225, -0.185, 0.165, 0.285, 1.22, 1.365, 'BL', 'hips')                 # pouch on his left
    span(-0.233, -0.225, 0.16, 0.29, 1.31, 1.37, 'BR', 'hips')
    span(-0.239, -0.233, 0.215, 0.235, 1.315, 1.335, 'GO', 'hips')
    span(-0.214, -0.20, 0.218, 0.232, 1.365, 1.48, 'R4', 'hips')                  # a flower somebody gave him
    span(-0.225, -0.19, 0.19, 0.26, 1.49, 1.52, 'R1', 'hips')
    span(-0.225, -0.19, 0.21, 0.24, 1.47, 1.54, 'R1', 'hips')
    span(-0.233, -0.225, 0.212, 0.238, 1.492, 1.518, 'CY', 'hips')
    span(-0.199, -0.19, -0.06, 0.06, 1.09, 1.19, 'CY', 'pan.F')                   # a sun embroidered on the front tail
    span(-0.199, -0.19, -0.105, -0.075, 1.13, 1.15, 'CY', 'pan.F')
    span(-0.199, -0.19, 0.075, 0.105, 1.13, 1.15, 'CY', 'pan.F')
    span(-0.199, -0.19, -0.01, 0.01, 1.205, 1.235, 'CY', 'pan.F')
    span(-0.199, -0.19, -0.01, 0.01, 1.045, 1.075, 'CY', 'pan.F')
    span(-0.204, -0.199, -0.03, -0.012, 1.15, 1.168, 'BD', 'pan.F')               # with a face, like the shield
    span(-0.204, -0.199, 0.012, 0.03, 1.15, 1.168, 'BD', 'pan.F')
    span(-0.204, -0.199, -0.03, 0.03, 1.108, 1.12, 'BD', 'pan.F')
    span(0.19, 0.20, -0.17, -0.07, 1.10, 1.20, 'R6', 'pan.B')                     # a violet patch behind
    span(0.20, 0.204, -0.16, -0.14, 1.14, 1.16, 'BW', 'pan.B')
    span(0.20, 0.204, -0.10, -0.08, 1.14, 1.16, 'BW', 'pan.B')

    # ---------------- trunk ----------------
    limb((-0.28, -0.19, 1.46), (-0.03, -0.19, 1.77), 0.07, 0.02, 'BR', 'spine')   # the satchel's strap, across him
    limb((-0.03, -0.232, 1.76), (0.25, -0.232, 2.07), 0.07, 0.02, 'BR', 'chest')
    span(-0.247, -0.24, 0.075, 0.125, 1.875, 1.925, 'GO', 'chest')                # a medal pinned on it
    span(-0.25, -0.247, 0.09, 0.11, 1.89, 1.91, 'R1', 'chest')
    span(-0.232, -0.225, -0.255, -0.135, 1.90, 2.00, 'CY', 'chest')               # a smiley badge on the other side
    span(-0.232, -0.225, -0.235, -0.155, 1.885, 2.015, 'CY', 'chest')
    span(-0.237, -0.232, -0.225, -0.205, 1.955, 1.98, 'EP', 'chest')
    span(-0.237, -0.232, -0.185, -0.165, 1.955, 1.98, 'EP', 'chest')
    span(-0.237, -0.232, -0.225, -0.165, 1.915, 1.93, 'EP', 'chest')
    span(-0.229, -0.225, -0.05, 0.05, 1.98, 2.045, 'SK', 'chest')                 # open collar
    span(-0.233, -0.229, -0.05, 0.05, 2.005, 2.015, 'BW', 'chest')                # laced
    span(-0.233, -0.229, -0.05, 0.05, 1.985, 1.995, 'BW', 'chest')
    both(-0.20, -0.19, 0.36, 0.45, 2.03, 2.12, 'GO', 'chest')                     # sun clasps that hold the cape
    both(-0.205, -0.20, 0.385, 0.425, 2.055, 2.095, 'R2', 'chest')
    both(-0.17, 0.17, 0.52, 0.53, 2.02, 2.12, 'CD', 'chest')                      # the shoulders' trim
    span(-0.184, -0.18, -0.30, 0.30, 1.50, 1.515, 'TD', 'spine')                  # a crease at the waist
    span(-0.186, -0.18, 0.10, 0.20, 1.56, 1.66, 'TL', 'spine')                    # a lighter patch on the tunic
    span(-0.189, -0.186, 0.11, 0.125, 1.60, 1.62, 'CY', 'spine')
    span(-0.189, -0.186, 0.175, 0.19, 1.60, 1.62, 'CY', 'spine')

    # ---------------- head ----------------
    H = 'head'
    span(-0.012, 0.02, 0.30, 0.31, 2.315, 2.35, 'GO', H)                          # a ring in his left ear
    span(-0.15, -0.05, 0.09, 0.20, 2.765, 2.805, 'HA', H)                         # the mop sticks up in places
    span(0.02, 0.12, -0.19, -0.08, 2.765, 2.815, 'HA', H)
    span(0.08, 0.17, 0.04, 0.15, 2.765, 2.80, 'HD', H)
    span(-0.08, 0.0, -0.10, -0.02, 2.765, 2.795, 'HL', H)
    span(0.275, 0.31, -0.20, -0.08, 2.40, 2.52, 'HA', H)                          # and out at the back
    span(0.275, 0.30, 0.06, 0.18, 2.29, 2.43, 'HA', H)
    span(0.275, 0.305, -0.04, 0.06, 2.52, 2.60, 'HL', H)
    both(0.05, 0.15, 0.285, 0.31, 2.52, 2.60, 'HL', H)
    both(-0.20, -0.12, 0.275, 0.295, 2.60, 2.68, 'HA', H)

    # ---------------- arms ----------------
    for i, k in enumerate(('R1', 'CY', 'R5')):
        span(-0.117, 0.057, -0.577, -0.403, 1.30 + i * 0.017, 1.317 + i * 0.017, k, 'armR.F')   # woven bracelets
    span(-0.12, 0.06, 0.40, 0.58, 1.305, 1.335, 'GO', 'armL.F')                   # a gold bangle
    for z in (1.40, 1.47, 1.54):
        span(-0.135, -0.118, -0.505, -0.47, z, z + 0.03, 'GO', 'armR.F')          # bracer studs
    span(0.065, 0.075, -0.56, -0.41, 1.38, 1.56, 'BD', 'armR.F')                  # its lacing, behind
    span(0.095, 0.106, 0.40, 0.50, 1.74, 1.85, 'R2', 'armL.U')                    # an orange elbow patch
    span(0.106, 0.11, 0.42, 0.44, 1.78, 1.80, 'BW', 'armL.U')
    span(0.106, 0.11, 0.46, 0.48, 1.78, 1.80, 'BW', 'armL.U')
    for sx, s in sides():
        limb((0.436 * sx, 0, 1.96), (0.44 * sx, 0, 1.93), 0.2, 0.2, 'TL', f'arm{s}.U')    # a pale band on each sleeve
        span(-0.118, -0.115, 0.44 * sx, 0.54 * sx, 1.20, 1.215, 'SD', f'hand{s}')         # knuckle crease

    # ---------------- shield ----------------
    cy, cz = SHC
    for i in range(8):
        an = TAU * (i + 0.5) / 8
        py, pz = cy + 0.37 * C_(an), cz + 0.37 * S(an)
        span(py - 0.022, py + 0.022, 0.635, 0.649, pz - 0.022, pz + 0.022, 'CL', 'shield')   # rivets between the rays
    span(cy + 0.19, cy + 0.29, 0.655, 0.663, cz - 0.175, cz - 0.15, 'BW', 'shield')    # a dent he mended with a plaster
    span(cy + 0.227, cy + 0.253, 0.655, 0.663, cz - 0.21, cz - 0.115, 'BW', 'shield')
    span(cy - 0.36, cy + 0.36, 0.576, 0.585, cz - 0.30, cz + 0.30, 'BL', 'shield')     # wooden back
    span(cy - 0.30, cy + 0.30, 0.572, 0.576, cz - 0.02, cz + 0.02, 'BD', 'shield')     # its cross-brace
    span(cy - 0.02, cy + 0.02, 0.572, 0.576, cz - 0.26, cz + 0.26, 'BD', 'shield')

    # ---------------- satchel ----------------
    K.cyl((-0.42, -0.04, 1.375), (-0.42, 0.24, 1.375), 0.055, 'R6', 'satchel')         # a rolled blanket on top
    K.cyl((-0.42, 0.01, 1.375), (-0.42, 0.04, 1.375), 0.06, 'R2', 'satchel')
    K.cyl((-0.42, 0.16, 1.375), (-0.42, 0.19, 1.375), 0.06, 'R2', 'satchel')
    limb((-0.455, 0.21, 1.30), (-0.49, 0.27, 1.47), 0.05, 0.05, 'R2', 'satchel')       # a carrot for the road
    limb((-0.49, 0.27, 1.47), (-0.50, 0.29, 1.54), 0.07, 0.03, 'R4', 'satchel')
    span(0.0, 0.07, -0.508, -0.50, 1.07, 1.14, 'R4', 'satchel')                        # patches
    span(0.12, 0.19, -0.508, -0.50, 1.06, 1.12, 'R1', 'satchel')
    span(0.22, 0.228, -0.48, -0.36, 1.08, 1.28, 'BD', 'satchel')                       # back seam
    span(-0.028, -0.02, -0.48, -0.36, 1.08, 1.16, 'BL', 'satchel')                     # front pocket

    # ---------------- cape ----------------
    span(0.275, 0.283, -0.27, -0.15, 1.865, 1.90, 'BW', 'cape.1')                 # a white star sewn on
    span(0.275, 0.283, -0.228, -0.192, 1.82, 1.945, 'BW', 'cape.1')
    span(0.275, 0.283, 0.17, 0.25, 1.75, 1.78, 'R1', 'cape.1')                    # and a small red one
    span(0.275, 0.283, 0.197, 0.223, 1.725, 1.805, 'R1', 'cape.1')
    span(0.29, 0.298, -0.13, 0.13, 1.43, 1.57, 'R2', 'cape.2')                    # a big laughing sun on the back
    span(0.29, 0.298, -0.09, 0.09, 1.39, 1.61, 'R2', 'cape.2')
    span(0.298, 0.304, -0.065, -0.03, 1.52, 1.555, 'BD', 'cape.2')
    span(0.298, 0.304, 0.03, 0.065, 1.52, 1.555, 'BD', 'cape.2')
    span(0.298, 0.304, -0.07, 0.07, 1.445, 1.465, 'BD', 'cape.2')
    span(0.298, 0.304, -0.095, -0.07, 1.465, 1.49, 'BD', 'cape.2')
    span(0.298, 0.304, 0.07, 0.095, 1.465, 1.49, 'BD', 'cape.2')
    span(0.29, 0.297, 0.25, 0.36, 1.42, 1.52, 'R5', 'cape.2')                     # a blue darn
    span(0.297, 0.301, 0.265, 0.285, 1.46, 1.48, 'BW', 'cape.2')
    span(0.297, 0.301, 0.325, 0.345, 1.46, 1.48, 'BW', 'cape.2')
    span(0.265, 0.272, -0.41, 0.41, 2.06, 2.10, 'CD', 'cape.1')                   # collar seam

    # ---------------- bird ----------------
    span(-0.05, 0.06, -0.347, -0.323, 2.175, 2.20, 'R5', 'aile.L')                # wing tips
    span(-0.05, 0.06, -0.537, -0.513, 2.175, 2.20, 'R5', 'aile.R')
    span(0.19, 0.23, -0.45, -0.41, 2.195, 2.225, 'CY', 'bird')                    # one yellow tail feather
    span(-0.142, -0.14, -0.47, -0.39, 2.30, 2.33, 'BW', 'bird')                   # white cheeks


WALK = dict(stride=26, duty=0.60)               # what sets the pace: shared by the clip and its speed
RUN = dict(stride=30, duty=0.38)
YAW = -1.0                                      # the sign that turns the shield's face to the FRONT


def _shield(p, fwd=-14.0, out=-6.0, face=80.0, fore=-30.0):
    """what the gait engine cannot know: the left arm carries a shield and shows its face"""
    M.add(p, 'armL.U', (fwd, out, YAW * face))
    M.add(p, 'armL.F', (fore, 0, 0))
    return p


def walk(f):                                    # 48 f = 0.8 s: long springy strides, chin up
    ph = TAU * f / 48
    p = M.biped(f / 48, RIG, knee_swing=64, knee_load=10, lean=3, pelvis_lean=2, sway=0.035, yaw=11, roll=6,
                arm=36, elbow=22, arm_scale=(0.3, 1.3), head_bob=3, strike=18, push=40, **WALK)
    _shield(p)
    p['chest'] = (-7 + 2 * S(2 * ph), 3 * S(ph), 5 * C_(ph))
    M.add(p, 'head', (-3, 4 * S(ph + 0.5), 0))
    p['jaw'] = (4 + 3 * S(2 * ph), 0, 0)
    p['handR'] = (0, 0, 14 * S(ph))
    p.update(_loose(f, 24, 9.0, drag=10.0, flap=0.12 + 0.12 * S(2 * ph)))
    return p


def run(f):                                     # 32 f = 0.53 s: a sprint behind the shield
    ph = TAU * f / 32
    p = M.biped(f / 32, RIG, knee_swing=104, knee_load=18, lean=22, pelvis_lean=8, sway=0.02, yaw=13, roll=5,
                arm=50, elbow=48, arm_scale=(0.12, 1.3), flight=0.08, head_bob=3, push=44, **RUN)
    _shield(p, fwd=-62.0, out=-4.0, face=88.0, fore=-30.0)
    p['chest'] = (6, 0, 6 * C_(ph))
    M.add(p, 'head', (-16, 0, 0))                                   # he looks over its rim
    p['jaw'] = (9, 0, 0)
    p['brows_loc'] = (0, 0, -0.012)
    p.update(_loose(f, 16, 9.0, drag=44.0, flap=0.85 + 0.15 * S(2 * ph)))
    p['bird'] = (26, 0, 0)                                          # flat against the wind
    return p


def _turn(f, sgn):                              # 40 f = 0.67 s: the eyes first, then quick little steps
    u = EASE(CL(f / 40))
    lead = S(math.pi * u)
    p = M.biped(f / 20, RIG, stride=8, knee_swing=56, knee_load=8, duty=0.56, lean=2, pelvis_lean=1,
                sway=0.03, yaw=4, roll=4, arm=10, arm_scale=(0.3, 1.0), head_bob=2)
    _shield(p)
    p['root'] = (0, 0, sgn * 46 * u)
    p['chest'] = (-5, 0, sgn * 12 * lead)
    M.add(p, 'head', (0, 0, sgn * 28 * lead))
    p['brows_loc'] = (0, 0, 0.02 * lead)
    p.update(_loose(f, 20, 7.0, drag=6.0, flap=0.3 * lead))
    late = S(math.pi * CL((f - 8) / 32))                            # the cape and the satchel swing wide, after him
    M.add(p, 'cape.1', (10 * late, 0, -sgn * 16 * late))
    M.add(p, 'cape.2', (14 * late, 0, -sgn * 20 * late))
    M.add(p, 'satchel', (0, 14 * late, 0))
    M.add(p, 'scarf.1', (0, sgn * 22 * late, 0))
    return p


def turn_l(f):
    return _turn(f, 1)


def turn_r(f):
    return _turn(f, -1)


MOB['speeds'] = {'Walk': M.studs_per_second(RIG, WALK['stride'], WALK['duty'], 48, STUDS),
                 'Run': M.studs_per_second(RIG, RUN['stride'], RUN['duty'], 32, STUDS)}


# ---------------- what a PNJ does all day ----------------
def _base():
    """where every action starts and ends: fist on the hip, shield at his side showing its sun"""
    return {'spine': (-3, 0, 0), 'chest': (-5, 0, 0), 'head': (2, 0, 0), 'jaw': (2, 0, 0),
            'armR.U': (8, 38, 0), 'armR.F': (-12, -96, 0), 'handR': (0, -12, 0),
            'armL.U': (-6, -8, YAW * 70), 'armL.F': (-22, 0, 0), 'root_loc': (0, 0, -0.012)}


def _pose(*layers):
    """the base pose, plus each key pose by its weight"""
    base = _base()
    p = dict(base)
    for pose, w in layers:
        if not w:
            continue
        for k, v in pose.items():
            b0 = base.get(k, (0.0, 0.0, 0.0))
            b = p.get(k, (0.0, 0.0, 0.0))
            p[k] = tuple(b[i] + w * (v[i] - b0[i]) for i in range(3))
    return p


MIRROR = {'armL.U': (-80, 0, YAW * 88), 'armL.F': (-96, 0, 0),             # the shield held up, its sun towards him
          'armR.U': (-62, 0, 48), 'armR.F': (-84, 0, 0), 'handR': (0, 0, 0),
          'head': (4, 0, 24), 'chest': (-2, 0, 10), 'spine': (0, 0, 4)}


def idle2(f):                                   # 210 f = 3.5 s: he polishes his sun and likes what he sees
    k = EASE(CL(f / 28)) * (1 - EASE(CL((f - 176) / 34)))
    blow = BUMP(f, 44, 12)
    rub = EASE(CL((f - 58) / 10)) * (1 - EASE(CL((f - 118) / 10)))
    adm = EASE(CL((f - 124) / 14)) * (1 - EASE(CL((f - 172) / 14)))
    ph = TAU * f / 15
    p = _pose((MIRROR, k))
    M.add(p, 'head', (14 * blow - 4 * adm, 13 * adm * S(TAU * (f - 124) / 48), 0))
    M.add(p, 'chest', (8 * blow, 0, 0))
    p['jaw'] = (2 + 14 * blow + 7 * adm, 0, 0)
    p['brows_loc'] = (0, 0, 0.035 * adm - 0.01 * blow)
    M.add(p, 'armR.U', (9 * rub * S(ph), 0, 9 * rub * C_(ph)))             # small fast circles on the metal
    M.add(p, 'armR.F', (7 * rub * C_(ph), 0, 0))
    M.add(p, 'armL.U', (2 * rub * S(ph + 0.8), 0, 0))
    p['root_loc'] = (0.02 * k, 0, -0.012 - 0.02 * blow + 0.02 * adm)
    _planted(p, pitch=(9 * adm, 9 * adm))
    p.update(_loose(f, 70, 5.0 + 4 * rub, flap=0.5 * BUMP(f, 150, 16) * (0.5 + 0.5 * S(TAU * f / 8))))
    return p


LEAN = {'hips': (12, 0, 0), 'spine': (20, 0, 0), 'chest': (12, 0, 0), 'head': (-22, 0, 0),
        'armR.U': (-44, 6, 0), 'armR.F': (-8, -10, 0), 'handR': (0, 0, 0),
        'armL.U': (-30, -14, YAW * 40), 'armL.F': (-30, 0, 0), 'root_loc': (0, 0.14, -0.10)}
TELL = {'armR.U': (-80, 26, 0), 'armR.F': (-86, 0, 0), 'handR': (-20, 0, 0)}


def talk(f):                                    # 120 f = 2 s, loops: bent right down to your height
    ph = TAU * f / 120
    g = 0.5 - 0.5 * C_(ph)                                           # the hand leaves the knee, and comes back to it
    nod = S(TAU * f / 30)
    p = _pose((LEAN, 1.0), (TELL, g))
    M.add(p, 'head', (7 * nod, 6 * S(ph), 8 * S(ph + 1.0)))
    M.add(p, 'chest', (2 * nod, 0, 6 * S(ph)))
    M.add(p, 'armR.U', (10 * g * S(TAU * f / 40), 10 * g * C_(TAU * f / 40), 0))   # big round gestures
    M.add(p, 'armR.F', (14 * g * C_(TAU * f / 40), 0, 0))
    p['jaw'] = (9 + 8 * S(TAU * f / 12) * (0.6 + 0.4 * S(TAU * f / 40)), 0, 0)
    p['brows_loc'] = (0, 0, 0.012 + 0.014 * S(TAU * f / 60))
    _planted(p)
    p.update(_loose(f, 60, 5.0, drag=-6.0, flap=0.18 * (0.5 + 0.5 * S(TAU * f / 20))))
    return p


HELLO = {'armR.U': (0, 158, 0), 'armR.F': (0, -18, 0), 'handR': (0, 0, 0),
         'chest': (-8, 9, -6), 'spine': (-4, 5, 0), 'head': (-6, -8, 0), 'jaw': (12, 0, 0),
         'armL.U': (-6, -20, YAW * 70), 'root_loc': (0.03, 0, 0.05)}


def wave(f):                                    # 90 f = 1.5 s: up on his toes, the whole arm
    up = EASE(CL(f / 16)) * (1 - EASE(CL((f - 64) / 26)))
    drop = BUMP(f, 80, 8)                                            # the heels come down with a little bounce
    w = S(TAU * (f - 14) / 16) * EASE(CL((f - 12) / 8)) * (1 - EASE(CL((f - 62) / 10)))
    p = _pose((HELLO, up))
    M.add(p, 'armR.U', (0, 12 * w, 0))
    M.add(p, 'armR.F', (0, 30 * w, 0))
    M.add(p, 'handR', (0, 22 * w, 0))
    M.add(p, 'chest', (0, 3 * w, 0))
    M.add(p, 'head', (0, 4 * w, 0))
    p['brows_loc'] = (0, 0, 0.03 * up)
    x, y, z = p['root_loc']
    p['root_loc'] = (x, y, z - 0.03 * drop)
    _planted(p, pitch=(24 * up, 24 * up))
    p.update(_loose(f, 30, 5.0 + 5 * up, flap=up * (0.55 + 0.45 * S(TAU * f / 8)), hop=0.03 * up))
    return p


VISOR = {'armR.U': (-102, 0, 36), 'armR.F': (-124, 0, 0), 'handR': (0, 0, 0),
         'chest': (2, 0, 0), 'head': (-4, 0, 0), 'spine': (2, 0, 0)}
THUMB = {'armR.U': (-92, 0, 0), 'armR.F': (-14, 0, 0), 'handR': (0, 0, 0), 'thumbR': (-28, 0, 0),
         'hips': (0, 0, -18), 'spine': (-3, 0, -26), 'chest': (-8, 0, -30), 'head': (-4, 0, -34), 'jaw': (10, 0, 0)}


def work(f):                                    # 240 f = 4 s, loops: his trade is standing guard
    vis = EASE(CL(f / 18)) * (1 - EASE(CL((f - 150) / 18)))
    sweep = -C_(TAU * CL(f / 150) / 1.0) * vis                       # far left, then far right
    lft = S(math.pi * CL((f - 22) / 50)) * 1.0
    rgt = S(math.pi * CL((f - 84) / 56))
    side = 38 * lft - 38 * rgt
    stompL = BUMP(f, 160, 9)
    stompR = BUMP(f, 178, 9)
    th = EASE(CL((f - 186) / 14)) * (1 - EASE(CL((f - 222) / 16)))
    p = _pose((VISOR, vis), (THUMB, th))
    M.add(p, 'hips', (0, 0, 0.2 * side))
    M.add(p, 'spine', (0, 0, 0.35 * side))
    M.add(p, 'chest', (3 * abs(side) / 38.0, 0, 0.45 * side))
    M.add(p, 'head', (0, 0, 0.4 * side))
    M.add(p, 'armR.U', (0, 0, 0))
    M.add(p, 'handR', (0, 0, 12 * th * S(TAU * f / 12)))             # the thumb is wagged, to be sure it is seen
    p['brows_loc'] = (0, 0, -0.012 * vis + 0.03 * th)
    x, y, z = p['root_loc']
    p['root_loc'] = (0.04 * (stompR - stompL), y, z - 0.015 * (stompL + stompR) + 0.02 * th)
    _planted(p, lift=(0.16 * stompL, 0.16 * stompR), pitch=(10 * th, 10 * th))
    p.update(_loose(f, 80, 5.0, flap=0.4 * th * (0.5 + 0.5 * S(TAU * f / 8))))
    return p


# ---------------- he never attacks first: three ways to put himself in between ----------------
NONO = {'armR.U': (-78, 18, 0), 'armR.F': (-92, 0, 0), 'handR': (0, 0, 0), 'head': (4, 0, 0), 'jaw': (8, 0, 0)}
COCK = {'armL.U': (26, -12, YAW * 88), 'armL.F': (-58, 0, 0), 'hips': (6, 0, 0), 'spine': (10, 0, 14),
        'chest': (8, 0, 16), 'head': (-10, 0, -24), 'root_loc': (0, 0.05, -0.16)}
BASH = {'armL.U': (-94, -6, YAW * 88), 'armL.F': (-30, 0, 0), 'hips': (-4, 0, 0), 'spine': (-12, 0, -10),
        'chest': (-14, 0, -14), 'head': (10, 0, 16), 'jaw': (16, 0, 0), 'root_loc': (0, -0.26, 0.03),
        'armR.U': (30, 44, 0), 'armR.F': (-30, -40, 0), 'handR': (0, 0, 0)}


def attack(f):                                  # 76 f = 1.27 s: "no, no" — then the shield comes up from the hip
    no = EASE(CL(f / 10)) * (1 - EASE(CL((f - 24) / 10)))
    wag = S(TAU * f / 9) * no
    c = EASE(CL((f - 12) / 20))                                      # the shield is cocked low
    b = EASE(CL((f - 34) / 9))                                       # the blow: low to high, 9 frames
    r = EASE(CL((f - 48) / 28))
    wind, hit_ = c * (1 - b), b * (1 - r)
    over = S(math.pi * CL((f - 43) / 16)) * (1 - r)                  # it overshoots once at the top
    p = _pose((NONO, no), (COCK, wind), (BASH, hit_))
    M.add(p, 'handR', (0, 0, 30 * wag))
    M.add(p, 'armR.F', (0, 16 * wag, 0))
    M.add(p, 'head', (0, 0, -9 * wag))                               # the head says no too
    M.add(p, 'armL.U', (-14 * over, 0, 0))
    p['brows_loc'] = (0, 0, -0.014 * wind + 0.03 * hit_)
    step = EASE(CL((f - 30) / 10)) * (1 - EASE(CL((f - 54) / 20)))   # the left foot goes forward with it
    air = S(math.pi * CL((f - 30) / 10)) + S(math.pi * CL((f - 54) / 20))
    _planted(p, feet=(0.36 * step, 0.0), lift=(0.07 * air, 0.0), pitch=(0, 26 * hit_))
    p.update(_loose(f, 38, 6.0 + 10 * hit_, drag=-18 * wind + 44 * hit_, flap=0.9 * hit_))
    return p


BREATH = {'hips': (-4, 0, 0), 'spine': (-8, 0, 0), 'chest': (-15, 0, 0), 'head': (-14, 0, 0), 'jaw': (0, 0, 0),
          'armR.U': (-70, 0, 34), 'armR.F': (-124, 0, 0), 'handR': (0, 0, 0),
          'armL.U': (16, -34, YAW * 40), 'armL.F': (-30, 0, 0), 'root_loc': (0, 0.08, 0.02)}
OUST = {'hips': (10, 0, 0), 'spine': (20, 0, 0), 'chest': (14, 0, 0), 'head': (-26, 0, 0), 'jaw': (34, 0, 0),
        'armR.U': (-84, 0, 30), 'armR.F': (-112, 0, 0), 'handR': (0, 0, 0),
        'armL.U': (30, -40, YAW * 30), 'armL.F': (-20, 0, 0), 'root_loc': (0, -0.20, -0.08)}


def attack2(f):                                 # 84 f = 1.4 s: fills his chest, hand to his mouth, and "OUST !"
    a = EASE(CL(f / 34))                                             # the long breath in: seen coming
    b = EASE(CL((f - 38) / 7))                                       # thrown forward
    r = EASE(CL((f - 64) / 20))
    wind, out = a * (1 - b), b * (1 - r)
    live = 1.0 if 44 <= f <= 62 else 0.0
    sh = S(TAU * f / 4) * live                                       # the whole body shakes with it
    p = _pose((BREATH, wind), (OUST, out))
    M.add(p, 'head', (1.5 * sh, 0, 0))
    M.add(p, 'chest', (1.2 * sh, 0, 0))
    M.add(p, 'jaw', (2 * sh, 0, 0))
    p['brows_loc'] = (0, 0, 0.035 * wind - 0.02 * out)
    x, y, z = p['root_loc']
    p['root_loc'] = (x, y + 0.004 * sh, z)
    _planted(p, feet=(0.0, -0.22 * out), pitch=(22 * wind + 8 * out, 22 * wind + 30 * out))
    p.update(_loose(f, 28, 5.0 + 9 * live, drag=-26 * out, flap=1.0 * out))
    M.add(p, 'bird', (-34 * out, 0, 0))                              # the bird gets it in the back of the neck
    M.add(p, 'tuft', (40 * out, 0, 0))
    M.add(p, 'plume', (30 * out, 0, 0))
    M.add(p, 'cape.1', (-4 * wind, 0, 0))
    return p


HOP_ON, HOP_OFF = 34, 74                        # he leaves the ground at 34 and comes down at 74: 0.67 s in the air
GATHER = {'hips': (10, 0, 0), 'spine': (16, 0, 0), 'chest': (8, 0, 0), 'head': (-12, 0, 0),
          'armL.U': (-40, -6, YAW * 88), 'armL.F': (-70, 0, 0),
          'armR.U': (-40, 0, 40), 'armR.F': (-80, 0, 0), 'handR': (0, 0, 0), 'root_loc': (0, 0.04, -0.34)}
ALOFT = {'spine': (-10, 0, 0), 'chest': (-14, 0, 0), 'head': (6, 0, 0), 'jaw': (22, 0, 0),
         'armL.U': (-158, -8, YAW * 88), 'armL.F': (-22, 0, 0),
         'armR.U': (-158, 0, 34), 'armR.F': (-30, 0, 0), 'handR': (0, 0, 0), 'root_loc': (0, 0, 0)}
PLANT = {'hips': (8, 0, 0), 'spine': (22, 0, 0), 'chest': (12, 0, 0), 'head': (-20, 0, 0), 'jaw': (12, 0, 0),
         'armL.U': (-42, -4, YAW * 88), 'armL.F': (-8, 0, 0),
         'armR.U': (-52, 0, 52), 'armR.F': (-34, 0, 0), 'handR': (0, 0, 0), 'root_loc': (0, -0.10, -0.60)}
DUST = {'armR.U': (-58, 0, 62), 'armR.F': (-128, 0, 0), 'handR': (0, 0, 0), 'head': (4, 0, 22), 'chest': (-4, 0, 6)}


def special(f):                                 # 150 f = 2.5 s: he jumps, and comes down planting his sun
    g = EASE(CL(f / 26))                                             # gathers himself
    up = EASE(CL((f - 28) / 10))                                     # springs
    dn = EASE(CL((f - 66) / 8))                                      # the shield comes down with him
    r = EASE(CL((f - 98) / 30))                                      # gets back up
    d = EASE(CL((f - 112) / 10)) * (1 - EASE(CL((f - 138) / 12)))    # dusts his shoulder
    t = CL((f - HOP_ON) / float(HOP_OFF - HOP_ON))
    T = (HOP_OFF - HOP_ON) / 60.0
    z = 4.9 * T * T * t * (1 - t)                                    # a real jump: up fast, a moment of hang, down fast
    air = 1.0 if HOP_ON < f < HOP_OFF else 0.0
    sq = BUMP(f, HOP_OFF + 5, 7)                                     # the landing drives him down a little more
    p = _pose((GATHER, g * (1 - up)), (ALOFT, up * (1 - dn)), (PLANT, dn * (1 - r)), (DUST, d))
    x, y, z0 = p['root_loc']
    p['root_loc'] = (x, y, z0 + z - 0.05 * sq)
    M.add(p, 'handR', (0, 0, 0))
    M.add(p, 'armR.F', (14 * d * S(TAU * f / 9), 0, 0))              # two flicks of the hand
    p['brows_loc'] = (0, 0, 0.03 * up * (1 - dn) - 0.016 * dn * (1 - r) + 0.02 * d)
    k = dn * (1 - r)                                                 # down on the right knee, left foot ahead
    tuck = S(math.pi * t) * air                                      # in the air: knees up under him, feet together
    h = z + 0.34 * tuck
    _planted(p, feet=(0.30 * k, -0.24 * k), lift=(h, h), pitch=(30 * tuck, 58 * k + 30 * tuck))
    fall = max(0.0, 2 * t - 1) * air                                 # the cape fills like a parachute on the way down
    p.update(_loose(f, 30, 5.0 + 8 * air, drag=-20 * up * (1 - dn) * (1 - fall) + 26 * sq, flap=air + 0.5 * d))
    M.add(p, 'cape.1', (62 * fall, 0, 0))
    M.add(p, 'cape.2', (30 * fall, 0, 0))
    M.add(p, 'scarf.1', (70 * fall, 0, 0))
    M.add(p, 'scarf.2', (30 * fall, 0, 0))
    M.add(p, 'pan.B', (50 * fall, 0, 0))
    M.add(p, 'pan.F', (-50 * fall, 0, 0))
    M.add(p, 'tuft', (-20 * fall, 0, 0))
    return p


REEL = {'hips': (-6, 8, -16), 'spine': (-14, 0, -12), 'chest': (-16, 0, -18), 'head': (-18, 0, 20), 'jaw': (24, 0, 0),
        'armR.U': (-70, 62, 0), 'armR.F': (-30, 0, 0), 'handR': (0, 0, 0),
        'armL.U': (-70, -62, YAW * 40), 'armL.F': (-30, 0, 0), 'root_loc': (-0.10, 0.12, -0.04)}


def hit(f):                                     # 50 f = 0.83 s: caught on one leg, arms going like a windmill
    k = EASE(f / 5.0) if f < 5 else 1 - EASE(CL((f - 5) / 33.0))
    mill = k * S(TAU * f / 14)                                       # the arms circle, one against the other
    shake = S(TAU * f / 7) * BUMP(f, 40, 9)                          # he shakes it off...
    grin = BUMP(f, 44, 6)                                            # ...and grins wider than before
    fly = S(math.pi * CL(f / 44.0))                                  # the bird: off the shoulder and back
    p = _pose((REEL, k))
    M.add(p, 'armR.U', (64 * mill, 18 * k * C_(TAU * f / 14), 0))
    M.add(p, 'armL.U', (-64 * mill, -18 * k * C_(TAU * f / 14), 0))
    M.add(p, 'armR.F', (-30 * abs(mill), 0, 0))
    M.add(p, 'armL.F', (-30 * abs(mill), 0, 0))
    M.add(p, 'head', (0, 0, 16 * shake))
    M.add(p, 'jaw', (10 * grin, 0, 0))
    p['brows_loc'] = (0, 0, 0.035 * k + 0.02 * grin)
    _planted(p, feet=(-0.30 * k, 0.0), lift=(0.42 * k, 0.0), pitch=(-20 * k, -6 * k))
    p.update(_loose(f, 20, 6.0 + 14 * k, drag=-22 * k, flap=fly, hop=0.32 * fly))
    return p


# ---------------- going down, and turning up ----------------
SIT_Z = -1.05                                   # the pelvis comes down this far: he sits on the floor
LIE_Z = -0.94                                   # lying on his cape, the pelvis rests a little higher
DIZZY = {'armR.U': (0, 66, 0), 'armR.F': (-14, 0, 0), 'handR': (0, 0, 0),
         'armL.U': (0, -66, 0), 'armL.F': (-14, 0, 0), 'head': (-10, 0, 0), 'jaw': (16, 0, 0),
         'spine': (4, 0, 0), 'chest': (2, 0, 0)}
SAT = {'spine': (6, 0, 0), 'chest': (4, 0, 0), 'head': (-4, 0, 0), 'jaw': (10, 0, 0),
       'armR.U': (0, 26, 0), 'armR.F': (-20, 0, 0), 'handR': (0, 0, 0),
       'armL.U': (0, -40, 0), 'armL.F': (-20, 0, 0)}
THUMBUP = {'armR.U': (-96, 14, 0), 'armR.F': (-24, 0, 0), 'thumbR': (-30, 0, 0), 'head': (-8, 0, 0), 'jaw': (20, 0, 0)}
FLAT = {'hips': (-84, 0, 0), 'spine': (-3, 0, 0), 'chest': (-3, 0, 0), 'head': (-4, 0, 0), 'jaw': (12, 0, 0),
        'armR.U': (0, 80, 0), 'armR.F': (-6, 0, 0), 'handR': (0, 0, 0),
        'armL.U': (88, 0, YAW * 88), 'armL.F': (-6, 0, 0)}


def death(f):                                   # 150 f = 2.5 s: knocked silly — he is not dead, he is having a lie-down
    u = CL(f / 50.0)
    spin = 720 * (1 - (1 - u) ** 2)                                  # two turns, slowing, like a top running down
    dz = EASE(CL(f / 12)) * (1 - EASE(CL((f - 42) / 12)))            # arms flung out by the spin
    sit = EASE(CL((f - 50) / 22)) ** 2                               # the legs go: slow, then all at once
    bounce = BUMP(f, 76, 6)
    th = EASE(CL((f - 80) / 10)) * (1 - EASE(CL((f - 104) / 10)))    # "all fine!"
    lie = EASE(CL((f - 106) / 26))
    settle = BUMP(f, 134, 5)                                         # the back touches, once
    still = 1 - EASE(CL((f - 112) / 24))
    wob = S(TAU * f / 20) * still
    p = _pose((DIZZY, dz), (SAT, sit * (1 - lie)), (THUMBUP, th), (FLAT, lie))
    p['root'] = (0, 0, spin)
    M.add(p, 'head', (0, 9 * wob * sit, 14 * wob * dz))              # the head keeps turning after he has stopped
    M.add(p, 'hips', (4 * settle, 0, 0))
    p['brows_loc'] = (0, 0, 0.03 * dz + 0.03 * th - 0.01 * lie)
    p['root_loc'] = (0.03 * wob * (1 - sit), 0.30 * sit,
                     -0.012 + (SIT_Z + 0.012) * sit + 0.05 * bounce * (1 - lie) + (LIE_Z - SIT_Z) * lie
                     + 0.05 * S(math.pi * lie))
    _planted(p, feet=(0.80 * sit, 0.80 * sit), pitch=(-58 * sit, -58 * sit))
    p.update(_loose(f, 30, 8.0 * still * (1 - sit) + 3 * still, drag=20 * dz, flap=0.0))
    # sitting, what hangs below him lies on the floor; as he goes back he lies down on top of it
    M.add(p, 'pan.B', (86 * sit + 84 * lie, 0, 0))
    M.add(p, 'pan.F', (-84 * sit * (1 - lie), 0, 0))
    M.add(p, 'satchel', (0, 84 * sit, 0))
    M.add(p, 'charm', (0, 20 * sit, 0))
    M.add(p, 'tuft', (30 * bounce, 0, 0))
    # the bird leaves his shoulder as he goes back, circles once, and lands on his belly
    fly = EASE(CL((f - 104) / 34))
    arc = S(math.pi * fly)
    p['bird'] = (84 * fly, 0, 0)
    p['bird_loc'] = (0.43 * fly, -0.26 * fly - 0.42 * arc, -0.56 * fly)
    fl = arc * (0.5 + 0.5 * S(TAU * f / 6))
    p['aile.L'], p['aile.R'] = (0, -78 * fl, 0), (0, 78 * fl, 0)
    return p


HIDE = {'hips': (14, 0, 0), 'spine': (24, 0, 0), 'chest': (10, 0, 0), 'head': (-6, 0, 0), 'jaw': (0, 0, 0),
        'armL.U': (-66, -4, YAW * 88), 'armL.F': (-64, 0, 0),
        'armR.U': (-64, 0, 44), 'armR.F': (-72, 0, 0), 'handR': (0, 0, 0), 'root_loc': (0, 0.06, -0.72)}
TADA = {'spine': (-8, 0, 0), 'chest': (-14, 0, 0), 'head': (-10, 0, 0), 'jaw': (26, 0, 0),
        'armR.U': (0, 118, 0), 'armR.F': (0, -14, 0), 'handR': (0, 0, 0),
        'armL.U': (112, 0, YAW * 88), 'armL.F': (-10, 0, 0), 'root_loc': (0, -0.04, 0.02)}


def spawn(f):                                   # 124 f = 2.07 s: peekaboo
    out = EASE(CL((f - 72) / 9))                                     # he unfolds in nine frames
    back = EASE(CL((f - 96) / 26))                                   # and settles into his post
    pk1 = BUMP(f, 26, 11)                                            # a look over the rim to his left...
    pk2 = BUMP(f, 52, 11)                                            # ...and to his right
    pk = pk1 + pk2
    hopz = 4.9 * 0.3 * 0.3 * (lambda t: t * (1 - t))(CL((f - 76) / 18.0))   # both feet leave the ground
    laugh = EASE(CL((f - 84) / 8)) * (1 - EASE(CL((f - 112) / 10)))
    ha = S(TAU * f / 8) * laugh
    p = _pose((HIDE, 1 - out), (TADA, out * (1 - back)))
    M.add(p, 'head', (-12 * pk + 3 * ha, 0, 30 * pk1 - 30 * pk2))
    M.add(p, 'chest', (2.5 * ha, 0, 8 * pk1 - 8 * pk2))
    M.add(p, 'armL.F', (10 * pk, 0, 0))                              # the shield dips to let him see
    M.add(p, 'jaw', (7 * ha + 6 * laugh, 0, 0))
    p['brows_loc'] = (0, 0, 0.035 * pk + 0.03 * out * (1 - back))
    x, y, z = p['root_loc']
    p['root_loc'] = (x, y, z + 0.10 * pk * (1 - out) + hopz + 0.012 * ha)
    cr = 1 - out
    _planted(p, lift=(hopz, hopz), pitch=(34 * cr + 20 * out * (1 - back), 34 * cr + 20 * out * (1 - back)))
    p.update(_loose(f, 31, 4.0 + 8 * out * (1 - back), drag=30 * BUMP(f, 80, 10),
                    flap=out * (1 - back) * (0.6 + 0.4 * S(TAU * f / 8)), hop=0.06 * BUMP(f, 84, 10)))
    return p


MOB['shout'] = {'Attack2': 44, 'Spawn': 90}


# ---------------- his voice: written for him, nothing dark in it ----------------
A_, O_, U_ = [[730, 6, 1], [1090, 7, 0.8], [2440, 8, 0.4]], [[570, 6, 1], [840, 7, 0.8], [2410, 8, 0.35]], \
    [[300, 6, 1], [870, 7, 0.7], [2240, 8, 0.3]]
MOB['voice']['sounds'] = {
    # his cry is a laugh: five clear "ha" coming down a little, a breath after
    'cry': {'level': 0.7, 'reverb': [0.25, 0.1], 'layers': [
        {'src': 'saw', 'f': [350, 290], 'form': A_, 'air': 0.3, 'vib': [6, 0.02], 'env': [0.015, 0.1], 'gain': 1.0,
         'rep': {'n': 5, 'gap': 0.14, 'jitter': 0.15, 'decay': 0.92, 'spread': 0.2}},
        {'src': 'tri', 'f': [175, 150], 'env': [0.02, 0.09], 'gain': 0.3,
         'rep': {'n': 5, 'gap': 0.14, 'jitter': 0.15, 'decay': 0.9, 'spread': 0.2}},
        {'src': 'noise', 'filt': [['bp', [1800, 900], 1.5]], 'env': [0.05, 0.1, 0.25], 'at': 0.72, 'gain': 0.18},
    ]},
    # taking a blow: a short surprised "ouh!", and the slap of it on his tunic
    'hurt': {'level': 0.65, 'reverb': [0.2, 0.08], 'layers': [
        {'src': 'saw', 'f': [430, 330, 300], 'form': O_, 'air': 0.4, 'env': [0.015, 0.1, 0.14], 'gain': 1.0},
        {'src': 'noise', 'filt': [['bp', 1400, 1.5]], 'env': [0.002, 0.04], 'gain': 0.5},
        {'src': 'sine', 'f': [900, 1300], 'env': [0.01, 0.12], 'at': 0.2, 'gain': 0.2},
    ]},
    # going down: a slide whistle running out of breath, a happy sigh, and the first snore
    'death': {'level': 0.7, 'reverb': [0.3, 0.12], 'layers': [
        {'src': 'sine', 'f': [1100, 900, 520, 300], 'vib': [9, 0.03], 'env': [0.03, 0.6, 0.25], 'gain': 0.7},
        {'src': 'saw', 'f': [270, 240, 180], 'form': A_, 'air': 0.8, 'env': [0.2, 0.35, 0.6], 'at': 0.95, 'gain': 0.8},
        {'src': 'pink', 'filt': [['bp', [300, 520, 300], 3]], 'am': [24, 0.6], 'env': [0.25, 0.2, 0.3], 'at': 1.9, 'gain': 0.45},
        {'src': 'sine', 'f': [1500, 1900], 'env': [0.004, 0.08], 'at': 0.3, 'gain': 0.2,
         'rep': {'n': 4, 'gap': 0.16, 'jitter': 0.3, 'decay': 0.85, 'spread': 0.4}},
    ]},
    # sitting down hard on the floor, the satchel after him
    'fall': {'level': 0.6, 'layers': [
        {'src': 'pink', 'filt': [['lp', [500, 220], 1]], 'env': [0.004, 0.16], 'gain': 1.0},
        {'src': 'noise', 'filt': [['bp', 1800, 1.2]], 'env': [0.002, 0.05], 'gain': 0.35},
        {'src': 'tri', 'f': [620, 480], 'env': [0.003, 0.05], 'at': 0.1, 'gain': 0.3,
         'rep': {'n': 3, 'gap': 0.06, 'jitter': 0.4, 'decay': 0.7, 'spread': 0.4}},
    ]},
    # turning up: "cou-cou !" on two notes, then a little shower of bright dots
    'spawn': {'level': 0.7, 'reverb': [0.3, 0.12], 'layers': [
        {'src': 'saw', 'f': [520, 530], 'form': U_, 'air': 0.3, 'env': [0.02, 0.1, 0.08], 'gain': 1.0},
        {'src': 'saw', 'f': [415, 400], 'form': U_, 'air': 0.3, 'env': [0.02, 0.14, 0.14], 'at': 0.26, 'gain': 1.0},
        {'src': 'sine', 'f': [1568, 2093], 'fm': [2, 0.3], 'env': [0.003, 0.12], 'at': 0.62, 'gain': 0.35,
         'rep': {'n': 5, 'gap': 0.07, 'jitter': 0.3, 'decay': 0.85, 'spread': 0.7}},
        {'src': 'tri', 'f': [392, 523, 659], 'env': [0.02, 0.2, 0.3], 'at': 0.6, 'gain': 0.3},
    ]},
    # doing nothing, he hums three notes to himself
    'breath': {'level': 0.25, 'layers': [
        {'src': 'sine', 'f': [330, 392, 330, 294], 'vib': [5, 0.015], 'air': 0.2, 'env': [0.2, 0.7, 0.4], 'gain': 1.0},
        {'src': 'tri', 'f': [330, 392, 330, 294], 'form': U_, 'env': [0.2, 0.7, 0.4], 'gain': 0.4},
    ]},
    # the shield coming up: a bright gong with a skin of wood under it
    'Attack': {'level': 0.75, 'reverb': [0.3, 0.15], 'layers': [
        {'src': 'sine', 'f': [660, 640], 'fm': [2.76, 0.8], 'comb': [660, 0.6], 'env': [0.003, 0.4], 'gain': 0.8},
        {'src': 'noise', 'filt': [['bp', 2200, 1.2]], 'env': [0.002, 0.03], 'gain': 0.7},
        {'src': 'pink', 'filt': [['lp', 420, 1]], 'env': [0.004, 0.12], 'gain': 0.6},
        {'src': 'sine', 'f': [1320, 1980], 'env': [0.004, 0.1], 'at': 0.05, 'gain': 0.25,
         'rep': {'n': 3, 'gap': 0.06, 'jitter': 0.3, 'decay': 0.8, 'spread': 0.5}},
    ]},
    # "OUST !": one big open shout, the hiss of the "st" at its end, and the wind it makes
    'Attack2': {'level': 0.8, 'reverb': [0.4, 0.2], 'layers': [
        {'src': 'saw', 'f': [230, 340, 300], 'form': O_, 'air': 0.3, 'drive': 2, 'am': [30, 0.15],
         'env': [0.03, 0.22, 0.1], 'gain': 1.0},
        {'src': 'saw', 'f': [460, 680, 600], 'form': U_, 'env': [0.03, 0.2, 0.1], 'gain': 0.3},
        {'src': 'noise', 'filt': [['hp', 4200, 1]], 'env': [0.01, 0.1], 'at': 0.3, 'gain': 0.45},
        {'src': 'pink', 'filt': [['bp', [500, 1700, 800], 1.2]], 'env': [0.06, 0.2, 0.3], 'at': 0.05, 'gain': 0.6},
    ]},
    # the sun planted in the ground: a deep drum, a chord that opens, stars falling back
    'Special': {'level': 0.85, 'reverb': [0.6, 0.25], 'layers': [
        {'src': 'sine', 'f': [190, 150], 'sub': 0.5, 'env': [0.004, 0.3], 'gain': 1.0},
        {'src': 'noise', 'filt': [['bp', 1600, 1]], 'env': [0.002, 0.04], 'gain': 0.6},
        {'src': 'tri', 'f': [392, 523], 'env': [0.02, 0.3, 0.5], 'at': 0.03, 'gain': 0.5},
        {'src': 'tri', 'f': [587, 784], 'env': [0.02, 0.3, 0.5], 'at': 0.03, 'gain': 0.35},
        {'src': 'sine', 'f': [1760, 2637], 'fm': [2, 0.3], 'env': [0.003, 0.1], 'at': 0.25, 'gain': 0.25,
         'rep': {'n': 6, 'gap': 0.08, 'jitter': 0.4, 'decay': 0.85, 'spread': 0.8}},
    ]},
}


CLIPS = {'Idle': (180, idle), 'Idle2': (210, idle2), 'Talk': (120, talk), 'Wave': (90, wave), 'Work': (240, work), 'Walk': (48, walk), 'Run': (32, run), 'TurnL': (40, turn_l), 'TurnR': (40, turn_r), 'Attack': (76, attack), 'Attack2': (84, attack2), 'Special': (150, special), 'Hit': (50, hit), 'Death': (150, death), 'Spawn': (124, spawn)}
MOB['hits'] = {k: v for k, v in HITS.items() if k in CLIPS}
MOB['loops'] = [k for k in ('Talk', 'Work') if k in CLIPS]
