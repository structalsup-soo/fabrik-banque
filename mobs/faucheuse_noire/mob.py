# Faucheuse Noire: a giant floating black reaper boss. No legs: a robe in four torn panels that hovers a
# hand above the floor, a skull in a pointed hood crowned with bone spikes, bone pauldrons, bone hands, a
# long scythe in the right hand, four small skulls hung from a chain belt (they leave the body in the
# Special and in the Death) and a long cape that falls from the shoulders into a black train dragging
# far behind her, frayed into smoke at its end.
# Final-boss pass: she stands 11 studs to the metre (crown at 24 studs, scythe at 27, the top of her halo at 29), her robe
# flares wide, a broken halo of black shards turns behind her head, black flames climb around her (her
# aura), her scythe is a giant crescent with a skull at its socket, and three dead hang under her robe:
# she drops them into the ground, raises them where she wants and works them like puppets
# (Attack3, Special2); when she dies they fall out of the robe.
# Units: metres, Z up, front = -Y, left = +X.
import math
import motion as M
S, C, TAU = math.sin, math.cos, math.tau
EASE = lambda u: u * u * (3 - 2 * u)
CL = lambda u: max(0.0, min(1.0, u))

NAME = 'FaucheuseNoire'
STUDS = 11.0
FPS = 60

# black cloth in four tones (RL light tops, RB main, RD shade, RU underside), a deep violet trim,
# bone in three tones, iron, a dark shaft, and one cold violet light: eyes and the blade's edge.
PALETTE = dict(
    RL='2e2b38', RB='1b1a22', RD='121117', RU='0a090d', TR='3e2a5a', TD='2a1c3e',
    HI='050407', BO='ddd5c0', BS='aea48c', BK='6f6756',
    SH='2b1d17', SD='1b120e', IR='4b4e57', ID='33353c', CH='6a6d76',
    BL='c9cdd6', BD='8d939e', BR='8a6a3a', SA='c9b27a', LI='5d584c', LD='3f3b33',
    GL='b98cff', GE='dcc8ff')
GLOW = {'GL', 'GE'}
NOSTUD = ('HI', 'BO', 'BS', 'BK', 'IR', 'ID', 'CH', 'BL', 'BD', 'BR', 'SA', 'GL', 'GE')

MOB = dict(
    id='faucheuse_noire', name='Faucheuse Noire', kind='boss', accent='#b98cff',
    tag='boss final · 29 studs · maîtresse des morts',
    weapon=['blade', 'scythe'],
    moves={
        'Idle': "flotte en ondulant, son halo d'éclats noirs tourne lentement derrière sa tête et des flammes noires montent autour d'elle ; sa traîne roule en vagues lentes, les crânes de sa ceinture se balancent ; la tête claque d'un coup sec à gauche, puis à droite, la mâchoire claque",
        'Walk': "glisse au ras du sol penchée en avant, la cape se gonfle et sa longue traîne noire glisse loin derrière elle",
        'Run': "plonge presque à l'horizontale, la faux couchée en arrière, la capuche claque au vent, la cape et sa traîne filent à plat derrière elle comme une traînée de fumée",
        'TurnL': "le crâne pivote d'abord d'un coup sec, le corps suit, la robe arrive en dernier",
        'TurnR': "le crâne pivote d'abord d'un coup sec, le corps suit, la robe arrive en dernier",
        'Attack': "descend la faux bas derrière elle, puis fauche en remontant devant elle d'un revers, la lame finit au-dessus de la tête",
        'Attack2': "tend la faux à bout de bras sur le côté et fait un tour complet sur elle-même, la robe s'évase en corolle et la traîne balaie le sol tout autour d'elle",
        'Hit': "la capuche part en arrière, la mâchoire claque, la cape se soulève, la robe se gonfle et se replie comme une ombre",
        'Attack3': "tend sa griffe gauche vers le sol : les trois morts tombent de sous sa robe dans la terre, puis jaillissent l'un après l'autre en ligne droite devant elle, à mi-corps, les bras levés, et griffent vers l'avant à chaque coup de sa main ; elle referme le poing et ils replongent",
        'Special2': "lève la griffe au-dessus d'elle comme une marionnettiste : les trois morts sont arrachés du sol et pendent en l'air, la tête ballante ; elle les fait tourner autour d'elle, les hisse plus haut, puis abat la main et ils s'écrasent en éventail devant elle avant d'être ravalés par la terre",
        'Special': "s'élève, les quatre crânes de sa ceinture s'envolent en cercle autour d'elle de plus en plus loin dans la fumée, elle écarte les bras et ils éclatent en anneau puis reviennent",
        'Death': "se fige et grelotte, les crânes de sa ceinture sautent un à un ; elle s'effondre en tournoyant comme un tourbillon de tissu, les trois morts qu'elle retenait basculent hors de la robe et s'écroulent autour du tas, son halo noir se couche à plat, la cape s'étale derrière, la faux tombe sur la robe vide, et le crâne roule hors de la capuche",
        'Spawn': "fonce de très loin derrière, penchée en avant, freine d'un coup : la robe, la cape et sa traîne noire la dépassent ; elle fait tournoyer sa faux au-dessus d'elle, jette deux regards nerveux et crie",
    })
MOB['voice'] = dict(cry='whisper', matter='ghost', step='hover', weapon='slash', element='shadow',
                    attacks={'Special': 'blast', 'Attack3': 'quake', 'Special2': 'smash'}, rough=0.6, pitch=0.92,
                    spawn='gust', death='wail', treat='cavern')   # a whisper from the bottom of a vault, a long lament at the end
MOB['voice']['sounds'] = {
    # the special: skulls chattering their teeth as they circle, then a hollow whoosh of smoke
    'Special': {'level': 0.7, 'reverb': [0.7, 0.3], 'layers': [
        {'src': 'clicks', 'rate': 26, 'filt': [['bp', [1800, 3200], 3]], 'env': [0.05, 0.5, 0.2], 'gain': 0.6},
        {'src': 'pink', 'filt': [['bp', [300, 1400, 500], 1.5]], 'env': [0.08, 0.25, 0.5], 'at': 0.15, 'gain': 0.8},
        {'src': 'saw', 'f': [420, 760, 380], 'form': [[600, 6, 1], [1500, 8, 0.6]], 'vib': [9, 0.04],
         'air': 0.6, 'env': [0.05, 0.2, 0.4], 'at': 0.2, 'gain': 0.45},
    ]},
}
MOB['voice']['sounds']['Attack3'] = {'level': 0.75, 'reverb': [0.8, 0.3], 'layers': [
    # the raising: earth giving way, dry bones clattering up through it, a moan from under the ground
    {'src': 'brown', 'filt': [['bp', [260, 520, 300], 1.2]], 'env': [0.04, 0.35, 0.4], 'gain': 0.8},
    {'src': 'clicks', 'rate': 34, 'filt': [['bp', [1400, 2600], 3]], 'env': [0.02, 0.4, 0.25], 'at': 0.08, 'gain': 0.55,
     'rep': {'n': 3, 'gap': 0.18, 'jitter': 0.3, 'decay': 0.85, 'spread': 0.5}},
    {'src': 'saw', 'f': [170, 230, 160], 'form': [[570, 6, 1], [840, 7, 0.7], [2410, 8, 0.3]], 'vib': [5, 0.03],
     'air': 0.5, 'env': [0.12, 0.4, 0.5], 'at': 0.15, 'gain': 0.5},
    {'src': 'noise', 'filt': [['hp', 2200, 1]], 'env': [0.004, 0.06], 'at': 0.1, 'gain': 0.3},
]}
MOB['voice']['sounds']['Special2'] = {'level': 0.8, 'reverb': [0.7, 0.25], 'layers': [
    # the puppets thrown down: three dry cracks of bone on stone, splinters skittering after them
    {'src': 'noise', 'filt': [['bp', [900, 500], 1.5]], 'env': [0.003, 0.14], 'gain': 1.0,
     'rep': {'n': 3, 'gap': 0.05, 'jitter': 0.4, 'decay': 0.9, 'spread': 0.6}},
    {'src': 'tri', 'f': [320, 180], 'env': [0.003, 0.18], 'gain': 0.6},
    {'src': 'clicks', 'rate': 40, 'filt': [['bp', [1800, 3000], 3]], 'env': [0.01, 0.35], 'at': 0.06, 'gain': 0.5},
    {'src': 'pink', 'filt': [['lp', 700, 1]], 'env': [0.05, 0.4], 'at': 0.08, 'gain': 0.35},
]}
# ---- a sound of her own for every animation ---------------------------------------------------
# Idle: what she sounds like doing nothing — air moving in a vault, the robe rippling, the belt skulls knocking
MOB['voice']['sounds']['breath'] = {'level': 0.4, 'reverb': [0.9, 0.35], 'layers': [
    {'src': 'pink', 'filt': [['bp', [380, 620, 420], 1.4]], 'env': [0.5, 0.7, 0.8], 'gain': 0.8},
    {'src': 'saw', 'f': [210, 236, 200], 'form': [[300, 6, 1], [870, 7, 0.6], [2240, 8, 0.3]], 'vib': [4, 0.02],
     'air': 0.8, 'env': [0.6, 0.5, 0.8], 'at': 0.2, 'gain': 0.3},
    {'src': 'noise', 'filt': [['bp', [1500, 2400, 1700], 2]], 'env': [0.3, 0.3, 0.5], 'at': 0.5, 'gain': 0.22},
    {'src': 'tri', 'f': [880, 640], 'env': [0.003, 0.07], 'at': 1.1, 'gain': 0.3,
     'rep': {'n': 2, 'gap': 0.16, 'jitter': 0.5, 'decay': 0.7, 'spread': 0.4}},
]}
# Walk and Run: she has no feet — each beat of the glide is the hem brushing the ground and the train dragging after it
MOB['voice']['sounds']['step'] = {'level': 0.5, 'reverb': [0.6, 0.2], 'layers': [
    {'src': 'pink', 'filt': [['bp', [500, 1300, 700], 1.3]], 'env': [0.06, 0.1, 0.2], 'gain': 0.9},
    {'src': 'noise', 'filt': [['hp', 2600, 1]], 'env': [0.004, 0.05], 'at': 0.05, 'gain': 0.25},
    {'src': 'saw', 'f': [250, 330, 240], 'form': [[300, 6, 1], [870, 7, 0.5]], 'air': 0.9,
     'env': [0.08, 0.08, 0.2], 'at': 0.03, 'gain': 0.22},
]}
# the same beat under each gait by name: the walk drags longer, the run cracks like a flag
MOB['voice']['sounds']['Walk'] = {'level': 0.5, 'reverb': [0.7, 0.25], 'layers': [
    {'src': 'pink', 'filt': [['bp', [420, 1100, 520], 1.3]], 'env': [0.12, 0.2, 0.3], 'gain': 0.9},
    {'src': 'brown', 'filt': [['bp', [300, 480], 1.2]], 'env': [0.1, 0.25, 0.3], 'at': 0.1, 'gain': 0.5},
    {'src': 'clicks', 'rate': 9, 'filt': [['bp', [1500, 2500], 3]], 'env': [0.02, 0.2, 0.15], 'at': 0.15, 'gain': 0.2},
]}
MOB['voice']['sounds']['Run'] = {'level': 0.6, 'reverb': [0.5, 0.2], 'layers': [
    {'src': 'noise', 'filt': [['bp', [700, 2600, 1200], 1.2]], 'env': [0.05, 0.12, 0.2], 'gain': 0.9},
    {'src': 'noise', 'filt': [['bp', 1700, 2]], 'env': [0.002, 0.045], 'at': 0.08, 'gain': 0.6,
     'rep': {'n': 3, 'gap': 0.07, 'jitter': 0.5, 'decay': 0.8, 'spread': 0.5}},
    {'src': 'saw', 'f': [380, 620, 420], 'form': [[530, 6, 1], [1840, 8, 0.5]], 'air': 0.9, 'vib': [8, 0.03],
     'env': [0.06, 0.1, 0.2], 'gain': 0.25},
]}
# TurnL / TurnR: the skull snaps round on its neck (one dry crack), then the robe sweeps round after it
MOB['voice']['sounds']['TurnL'] = {'level': 0.55, 'reverb': [0.6, 0.2], 'layers': [
    {'src': 'noise', 'filt': [['bp', 2100, 3]], 'env': [0.002, 0.04], 'gain': 0.8},
    {'src': 'tri', 'f': [760, 520], 'env': [0.002, 0.06], 'gain': 0.5},
    {'src': 'pink', 'filt': [['bp', [600, 1500, 500], 1.3]], 'env': [0.1, 0.12, 0.25], 'at': 0.12, 'gain': 0.8},
    {'src': 'clicks', 'rate': 14, 'filt': [['bp', [1600, 2600], 3]], 'env': [0.02, 0.12, 0.1], 'at': 0.3, 'gain': 0.2},
]}
MOB['voice']['sounds']['TurnR'] = {'level': 0.55, 'reverb': [0.6, 0.2], 'layers': [
    {'src': 'noise', 'filt': [['bp', 1800, 3]], 'env': [0.002, 0.04], 'gain': 0.8},
    {'src': 'tri', 'f': [680, 470], 'env': [0.002, 0.06], 'gain': 0.5},
    {'src': 'pink', 'filt': [['bp', [500, 1300, 600], 1.3]], 'env': [0.1, 0.12, 0.25], 'at': 0.12, 'gain': 0.8},
    {'src': 'clicks', 'rate': 14, 'filt': [['bp', [1400, 2400], 3]], 'env': [0.02, 0.12, 0.1], 'at': 0.3, 'gain': 0.2},
]}
# Attack: the backhand cut — a long blade whistling up from behind her, then the edge biting and ringing
MOB['voice']['sounds']['Attack:swing'] = {'level': 0.6, 'reverb': [0.5, 0.2], 'layers': [
    {'src': 'noise', 'filt': [['bp', [500, 2800], 2]], 'env': [0.18, 0.05, 0.1], 'gain': 0.9},
    {'src': 'sine', 'f': [900, 2300], 'fm': [2.7, 0.3], 'env': [0.2, 0.03, 0.08], 'gain': 0.25},
    {'src': 'pink', 'filt': [['bp', [400, 900], 1.2]], 'env': [0.1, 0.1, 0.1], 'gain': 0.4},
]}
MOB['voice']['sounds']['Attack'] = {'level': 0.8, 'reverb': [0.7, 0.3], 'layers': [
    {'src': 'noise', 'filt': [['hp', 2000, 1]], 'env': [0.002, 0.05], 'gain': 0.9},
    {'src': 'noise', 'filt': [['bp', [2600, 700], 1.5]], 'env': [0.004, 0.2], 'gain': 0.8},
    {'src': 'sine', 'f': [1480, 1440], 'fm': [3.6, 0.8], 'comb': [1480, 0.6], 'env': [0.003, 0.45], 'at': 0.01, 'gain': 0.45},
    {'src': 'saw', 'f': [420, 300], 'form': [[530, 6, 1], [1840, 8, 0.5]], 'air': 0.9,
     'env': [0.03, 0.1, 0.25], 'at': 0.05, 'gain': 0.3},
]}
# Attack2: the full turn — the blade hums round her like a wheel, the robe opens, the train scrapes the floor
MOB['voice']['sounds']['Attack2:swing'] = {'level': 0.6, 'reverb': [0.6, 0.2], 'layers': [
    {'src': 'pink', 'filt': [['bp', [350, 1200], 1.3]], 'env': [0.3, 0.1, 0.1], 'gain': 0.8},
    {'src': 'noise', 'filt': [['bp', [900, 2400], 2]], 'am': [9, 0.6], 'env': [0.25, 0.1, 0.1], 'gain': 0.6},
    {'src': 'sine', 'f': [600, 1300], 'fm': [2.7, 0.3], 'env': [0.3, 0.05, 0.1], 'gain': 0.2},
]}
MOB['voice']['sounds']['Attack2'] = {'level': 0.8, 'reverb': [0.7, 0.3], 'layers': [
    {'src': 'noise', 'filt': [['bp', [1200, 3000, 1000], 1.5]], 'am': [7, 0.7], 'env': [0.04, 0.22, 0.2], 'gain': 0.9},
    {'src': 'sine', 'f': [1180, 1150], 'fm': [3.6, 0.7], 'comb': [1180, 0.6], 'am': [7, 0.5],
     'env': [0.02, 0.2, 0.25], 'gain': 0.4},
    {'src': 'brown', 'filt': [['bp', [320, 600, 380], 1.2]], 'env': [0.05, 0.25, 0.2], 'at': 0.04, 'gain': 0.6},
    {'src': 'noise', 'filt': [['hp', 2400, 1]], 'env': [0.002, 0.04], 'gain': 0.5},
]}
# before each spell lands. Attack3: her claw opens over the ground, the dead scratch up from under it
MOB['voice']['sounds']['Attack3:swing'] = {'level': 0.6, 'reverb': [0.8, 0.3], 'layers': [
    {'src': 'brown', 'filt': [['bp', [240, 420], 1.2]], 'env': [0.2, 0.15, 0.15], 'gain': 0.8},
    {'src': 'clicks', 'rate': 22, 'filt': [['bp', [1200, 2200], 3]], 'env': [0.15, 0.15, 0.1], 'gain': 0.45},
    {'src': 'saw', 'f': [160, 210], 'form': [[300, 6, 1], [870, 7, 0.6]], 'air': 0.7, 'env': [0.2, 0.1, 0.15], 'gain': 0.35},
]}
# Special: the belt skulls tear loose and take off, chattering faster and faster
MOB['voice']['sounds']['Special:swing'] = {'level': 0.6, 'reverb': [0.7, 0.3], 'layers': [
    {'src': 'clicks', 'rate': 24, 'filt': [['bp', [1800, 3200], 3]], 'env': [0.2, 0.2, 0.1], 'gain': 0.6},
    {'src': 'pink', 'filt': [['bp', [300, 1500], 1.4]], 'env': [0.3, 0.1, 0.1], 'gain': 0.7},
    {'src': 'saw', 'f': [300, 640], 'form': [[270, 6, 1], [2290, 8, 0.5]], 'air': 0.8, 'vib': [9, 0.04],
     'env': [0.3, 0.05, 0.1], 'gain': 0.3},
]}
# Special2: the puppets hoisted — strings pulled taut creak, loose bones knock as they hang and swing
MOB['voice']['sounds']['Special2:swing'] = {'level': 0.6, 'reverb': [0.7, 0.3], 'layers': [
    {'src': 'saw', 'f': [520, 840], 'jit': 0.2, 'filt': [['bp', [900, 1800], 4]], 'drive': 2, 'env': [0.1, 0.2, 0.1], 'gain': 0.35},
    {'src': 'tri', 'f': [700, 480], 'env': [0.003, 0.08], 'at': 0.1, 'gain': 0.5,
     'rep': {'n': 4, 'gap': 0.09, 'jitter': 0.5, 'decay': 0.9, 'spread': 0.6}},
    {'src': 'pink', 'filt': [['bp', [400, 1600], 1.3]], 'env': [0.25, 0.1, 0.1], 'gain': 0.6},
]}
# Hit: the jaw clacks shut, a choked breath, the robe puffing out and folding back
MOB['voice']['sounds']['hurt'] = {'level': 0.7, 'reverb': [0.8, 0.3], 'layers': [
    {'src': 'noise', 'filt': [['bp', 2300, 3]], 'env': [0.002, 0.035], 'gain': 0.9,
     'rep': {'n': 2, 'gap': 0.07, 'jitter': 0.2, 'decay': 0.7, 'spread': 0.3}},
    {'src': 'tri', 'f': [620, 400], 'env': [0.002, 0.07], 'gain': 0.5},
    {'src': 'saw', 'f': [520, 340], 'jit': 0.15, 'form': [[530, 6, 1], [1840, 8, 0.6], [2480, 8, 0.3]], 'air': 0.9,
     'env': [0.02, 0.1, 0.25], 'at': 0.04, 'gain': 0.5},
    {'src': 'pink', 'filt': [['bp', [1400, 450], 1.2]], 'env': [0.05, 0.1, 0.3], 'at': 0.08, 'gain': 0.5},
]}
# Death: a long wavering lament that thins out and breaks, the belt skulls popping off one by one under it
MOB['voice']['sounds']['death'] = {'level': 0.8, 'reverb': [1.0, 0.4], 'layers': [
    {'src': 'saw', 'f': [460, 520, 380, 300, 190], 'vib': [5, 0.06], 'jit': 0.1,
     'form': [[570, 6, 1], [840, 7, 0.7], [2410, 8, 0.4]], 'air': 0.7, 'env': [0.15, 0.8, 0.6], 'gain': 1.0},
    {'src': 'saw', 'f': [230, 260, 190, 150], 'vib': [5, 0.06], 'form': [[300, 6, 1], [870, 7, 0.6]], 'air': 0.6,
     'env': [0.2, 0.7, 0.6], 'at': 0.05, 'gain': 0.4},
    {'src': 'tri', 'f': [820, 560], 'env': [0.003, 0.08], 'at': 0.25, 'gain': 0.45,
     'rep': {'n': 4, 'gap': 0.22, 'jitter': 0.4, 'decay': 0.9, 'spread': 0.6}},
    {'src': 'pink', 'filt': [['bp', [1600, 400], 1.2]], 'env': [0.3, 0.5, 0.7], 'at': 0.3, 'gain': 0.5},
]}
# her body landing: no weight, a heap of cloth settling — then the scythe clangs down on it and the skull rolls away
MOB['voice']['sounds']['fall'] = {'level': 0.75, 'reverb': [0.8, 0.3], 'layers': [
    {'src': 'pink', 'filt': [['bp', [900, 350], 1.2]], 'env': [0.03, 0.3], 'gain': 0.8},
    {'src': 'noise', 'filt': [['hp', 2200, 1]], 'env': [0.002, 0.04], 'at': 0.16, 'gain': 0.7},
    {'src': 'sine', 'f': [1320, 1290], 'fm': [3.6, 0.9], 'comb': [1320, 0.65], 'env': [0.003, 0.4], 'at': 0.16, 'gain': 0.5},
    {'src': 'tri', 'f': [540, 400], 'env': [0.003, 0.06], 'at': 0.28, 'gain': 0.45,
     'rep': {'n': 4, 'gap': 0.07, 'jitter': 0.3, 'decay': 0.75, 'spread': 0.4}},
]}
# Spawn: a wind rushing in from far behind, the cloth overtaking her as she brakes, the scythe whirling overhead
MOB['voice']['sounds']['spawn'] = {'level': 0.8, 'reverb': [0.9, 0.35], 'layers': [
    {'src': 'pink', 'filt': [['bp', [300, 1800, 600], 1.2]], 'env': [0.7, 0.3, 0.5], 'gain': 0.9},
    {'src': 'saw', 'f': [240, 420, 300], 'form': [[300, 6, 1], [870, 7, 0.6], [2240, 8, 0.3]], 'air': 0.9, 'vib': [6, 0.04],
     'env': [0.6, 0.3, 0.5], 'at': 0.1, 'gain': 0.3},
    {'src': 'noise', 'filt': [['bp', 1700, 2]], 'env': [0.003, 0.06], 'at': 0.95, 'gain': 0.6,
     'rep': {'n': 3, 'gap': 0.08, 'jitter': 0.4, 'decay': 0.8, 'spread': 0.5}},
    {'src': 'noise', 'filt': [['bp', [800, 2400], 2]], 'am': [8, 0.7], 'env': [0.1, 0.3, 0.2], 'at': 1.1, 'gain': 0.5},
]}
# her cry (the end of the Spawn, the ring of skulls, the puppets thrown down): a whisper torn into a scream, in a vault
MOB['voice']['sounds']['cry'] = {'level': 0.8, 'reverb': [1.0, 0.4], 'layers': [
    {'src': 'noise', 'filt': [['bp', [1200, 2600, 1500], 2]], 'env': [0.1, 0.5, 0.4], 'gain': 0.7},
    {'src': 'saw', 'f': [340, 720, 640, 400], 'vib': [8, 0.05], 'jit': 0.15, 'am': [26, 0.35],
     'form': [[730, 6, 1], [1090, 7, 0.8], [2440, 8, 0.5]], 'air': 0.8, 'drive': 2.5, 'env': [0.12, 0.45, 0.4], 'gain': 0.9},
    {'src': 'saw', 'f': [170, 360, 320, 200], 'vib': [8, 0.05], 'form': [[570, 6, 1], [840, 7, 0.6]], 'air': 0.5,
     'env': [0.15, 0.4, 0.4], 'at': 0.03, 'gain': 0.35},
    {'src': 'clicks', 'rate': 22, 'filt': [['bp', [1800, 3000], 3]], 'env': [0.02, 0.2, 0.2], 'at': 0.7, 'gain': 0.3},
]}
MOB['fx'] = dict(style='shade', spawn='gust', death='soul')          # smoke and spirits; a light leaves the robe
MOB['lights'] = ['GL', 'GE']
MOB['sinks'] = ['Attack3', 'Special2']        # the dead go down into the ground and come up out of it

WAIST = 0.84            # the robe hangs from here; the hem floats 0.10 m above the floor
HEM = 0.10

BONES = [('root', (0, 0, 0), (0, 0, 0.3), None),
         ('pelvis', (0, 0, WAIST), (0, 0, WAIST + 0.08), 'root'),
         ('hem.F', (0, -0.20, WAIST), (0, -0.34, HEM), 'pelvis'),
         ('hem.B', (0, 0.20, WAIST), (0, 0.34, HEM), 'pelvis'),
         ('hem.L', (0.20, 0, WAIST), (0.34, 0, HEM), 'pelvis'),
         ('hem.R', (-0.20, 0, WAIST), (-0.34, 0, HEM), 'pelvis'),
         ('rag.L', (0.32, -0.37, 0.34), (0.35, -0.39, 0.08), 'hem.F'),
         ('rag.R', (-0.32, -0.37, 0.34), (-0.35, -0.39, 0.08), 'hem.F'),
         ('spine', (0, 0, WAIST), (0, 0, 1.10), 'pelvis'),
         ('chest', (0, 0, 1.10), (0, 0, 1.36), 'spine'),
         ('head', (0, 0, 1.38), (0, 0, 1.70), 'chest'),
         ('skull', (0, -0.06, 1.47), (0, -0.06, 1.65), 'head'),
         ('jaw', (0, -0.02, 1.46), (0, -0.16, 1.40), 'skull'),
         ('hoodtip', (0, 0.16, 1.74), (0, 0.36, 1.48), 'head'),
         ('cape.1', (0, 0.20, 1.37), (0, 0.30, 0.74), 'chest'),       # the cape, shoulders to knees
         ('cape.2', (0, 0.30, 0.74), (0, 0.46, 0.17), 'cape.1'),      # knees to the floor
         ('train.1', (0, 0.46, 0.165), (0, 0.98, 0.14), 'cape.2'),    # the train, lying behind her
         ('train.2', (0, 0.98, 0.14), (0, 1.50, 0.13), 'train.1'),
         ('train.3', (0, 1.50, 0.13), (0, 1.95, 0.13), 'train.2')]    # frayed into black smoke
for s, sx in (('L', 1), ('R', -1)):
    BONES += [(f'arm.{s}', (0.25 * sx, 0, 1.32), (0.30 * sx, 0, 1.02), 'chest'),
              (f'fore.{s}', (0.30 * sx, 0, 1.02), (0.31 * sx, 0, 0.78), f'arm.{s}'),
              (f'hand.{s}', (0.31 * sx, 0, 0.78), (0.31 * sx, 0, 0.62), f'fore.{s}')]
BONES += [('scythe', (-0.31, -0.03, 0.72), (-0.31, -0.03, 2.10), 'hand.R'),
          ('blade', (-0.31, -0.04, 2.06), (-0.31, -1.40, 1.56), 'scythe')]
SKULLS = [('skull.1', 0.13, -0.27), ('skull.2', -0.13, -0.27), ('skull.3', 0.27, 0.04), ('skull.4', -0.24, 0.15)]
for name, x, y in SKULLS:
    BONES.append((name, (x, y, 0.83), (x, y, 0.64), 'pelvis'))

# the three dead she keeps under her robe: half skeletons (pelvis stub, spine, ribs, skull, two arms),
# hung in three slices front to back. Each has a trunk bone whose pivot is its base, a head and two arms.
MORT_Z = 0.27
MORTS = [('mort.1', -0.125), ('mort.2', 0.0), ('mort.3', 0.125)]
for name, yc in MORTS:
    BONES += [(name, (0, yc, MORT_Z), (0, yc, 0.50), 'pelvis'),
              (name + '.head', (0, yc, 0.61), (0, yc, 0.74), name),
              (name + '.arm.L', (0.125, yc, 0.57), (0.135, yc, 0.30), name),
              (name + '.arm.R', (-0.125, yc, 0.57), (-0.135, yc, 0.30), name)]

# her aura: a broken halo of black shards behind her head (it turns about its centre), and six black
# flames that stand in a ring around her, on a bone of their own so the ring can turn and open
HALO = (0, 0.46, 1.56)
BONES.append(('halo', HALO, (0, 0.46, 1.86), 'chest'))
BONES.append(('aura', (0, 0, 0.20), (0, 0, 0.50), 'root'))
AURA_R = 0.86
AURA = [(f'aura.{i + 1}', math.radians(60 * i)) for i in range(6)]
for name, ang in AURA:
    BONES.append((name, (AURA_R * C(ang), AURA_R * S(ang), 0.20), (AURA_R * C(ang), AURA_R * S(ang), 0.50), 'aura'))


def _off(z):
    """how far the robe stands out from the centre at height z: it flares from the waist to the hem"""
    return 0.20 + (WAIST - z) / (WAIST - HEM) * 0.24


def build(K):
    span, sym, sides, limb, cyl, box = K.span, K.sym, K.sides, K.limb, K.cyl, K.box

    # ---------------- the robe: four panels, stepped outward, tattered at the hem ----------------
    edges = [WAIST, 0.74, 0.64, 0.54, 0.44, 0.34, 0.24]
    T = 0.04
    for i in range(len(edges) - 1):
        z1, z0 = edges[i], edges[i + 1]
        o = _off((z0 + z1) / 2)
        k = 'RB' if i % 2 == 0 else 'RD'
        span(-o, -o + T, -o, o, z0, z1, k, 'hem.F')
        span(o - T, o, -o, o, z0, z1, k, 'hem.B')
        span(-o + T, o - T, o - T, o, z0, z1, k, 'hem.L')
        span(-o + T, o - T, -o, -o + T, z0, z1, k, 'hem.R')
        # a light lip on top of each step, where the cloth folds over
        span(-o - 0.01, -o + T, -o + 0.02, o - 0.02, z1 - 0.018, z1, 'RL', 'hem.F')
        span(o - T, o + 0.01, -o + 0.02, o - 0.02, z1 - 0.018, z1, 'RL', 'hem.B')
    # tatters: the last band cut into strips of uneven length
    o = _off(0.17)
    bottoms = (0.10, 0.17, 0.12, 0.20, 0.11, 0.15)
    n = len(bottoms)
    for j, zb in enumerate(bottoms):
        a0 = -o + 2 * o * j / n
        a1 = a0 + 2 * o / n - 0.012
        span(-o, -o + T, a0, a1, zb, 0.24, 'RB' if j % 2 else 'RD', 'hem.F')
        span(o - T, o, a0, a1, bottoms[(j + 2) % n], 0.24, 'RD' if j % 2 else 'RB', 'hem.B')
        b0 = -o + T + (2 * o - 2 * T) * j / n
        b1 = b0 + (2 * o - 2 * T) / n - 0.01
        span(b0, b1, o - T, o, bottoms[(j + 4) % n], 0.24, 'RB' if j % 2 else 'RD', 'hem.L')
        span(b0, b1, -o, -o + T, bottoms[(j + 1) % n], 0.24, 'RD' if j % 2 else 'RB', 'hem.R')
    # violet trim just above the tatters, front and sides
    o = _off(0.27)
    span(-o - 0.012, -o, -o + 0.03, o - 0.03, 0.25, 0.29, 'TR', 'hem.F')
    span(-o + 0.06, o - 0.06, o, o + 0.012, 0.25, 0.29, 'TR', 'hem.L')
    span(-o + 0.06, o - 0.06, -o - 0.012, -o, 0.25, 0.29, 'TR', 'hem.R')
    # two long rags that hang off the front corners
    for sx, s in sides():
        limb((0.32 * sx, -0.385, 0.34), (0.345 * sx, -0.40, 0.12), 0.07, 0.025, 'RD', f'rag.{s}')
        limb((0.345 * sx, -0.40, 0.14), (0.355 * sx, -0.41, 0.05), 0.04, 0.02, 'RB', f'rag.{s}')
    # the hollow inside: one dark column, seen only through the tatters
    span(-0.165, 0.165, -0.165, 0.165, 0.765, WAIST, 'RU', 'pelvis')      # a dark ceiling: the dead hang under it

    # ---------------- chain belt with an hourglass ----------------
    for y0, y1, x0, x1 in ((-0.225, -0.205, -0.21, 0.21), (0.205, 0.225, -0.21, 0.21),
                           (-0.205, 0.205, 0.205, 0.225), (-0.205, 0.205, -0.225, -0.205)):
        span(y0, y1, x0, x1, 0.80, 0.845, 'ID', 'pelvis')
    for i in range(7):                                         # links proud of the band, front
        x0 = -0.19 + i * 0.056
        span(-0.235, -0.225, x0, x0 + 0.034, 0.806, 0.84, 'CH', 'pelvis')
    for i in range(6):                                         # and back
        x0 = -0.17 + i * 0.058
        span(0.225, 0.235, x0, x0 + 0.034, 0.806, 0.84, 'CH', 'pelvis')
    span(-0.06, 0.04, 0.225, 0.24, 0.70, 0.80, 'BR', 'pelvis')   # hourglass on the left hip
    span(-0.045, 0.025, 0.24, 0.29, 0.785, 0.80, 'BR', 'pelvis')
    span(-0.045, 0.025, 0.24, 0.29, 0.70, 0.715, 'BR', 'pelvis')
    span(-0.035, 0.015, 0.25, 0.28, 0.715, 0.745, 'SA', 'pelvis')
    span(-0.02, 0.0, 0.258, 0.272, 0.745, 0.765, 'SA', 'pelvis')
    span(-0.035, 0.015, 0.25, 0.28, 0.765, 0.785, 'SA', 'pelvis')

    # ---------------- the four little skulls on their chains ----------------
    for name, x, y in SKULLS:
        span(y - 0.008, y + 0.008, x - 0.008, x + 0.008, 0.75, 0.83, 'CH', name)    # chain
        span(y - 0.012, y + 0.012, x - 0.014, x + 0.014, 0.785, 0.80, 'ID', name)   # a bigger link
        span(y - 0.045, y + 0.045, x - 0.045, x + 0.045, 0.665, 0.75, 'BO', name)   # cranium
        span(y - 0.05, y - 0.045, x - 0.034, x + 0.034, 0.64, 0.68, 'BS', name)     # jaw
        span(y - 0.032, y + 0.035, x - 0.034, x + 0.034, 0.64, 0.665, 'BS', name)
        span(y - 0.052, y - 0.045, x - 0.032, x - 0.008, 0.698, 0.722, 'HI', name)  # sockets
        span(y - 0.052, y - 0.045, x + 0.008, x + 0.032, 0.698, 0.722, 'HI', name)
        span(y - 0.052, y - 0.045, x - 0.006, x + 0.006, 0.678, 0.692, 'HI', name)  # nose

    # ---------------- torso: robe over a ribcage that shows through a tear ----------------
    span(-0.15, 0.15, -0.21, 0.21, WAIST, 1.10, 'RB', 'spine')
    span(0.15, 0.17, -0.18, 0.18, WAIST + 0.02, 1.08, 'RD', 'spine')
    sym(-0.13, 0.13, 0.21, 0.225, WAIST + 0.04, 1.08, 'RD', 'spine')
    span(-0.16, 0.15, -0.23, 0.23, 1.10, 1.30, 'RB', 'chest')
    span(-0.17, 0.16, -0.27, 0.27, 1.26, 1.36, 'RB', 'chest')                # shoulders
    span(-0.15, 0.14, -0.25, 0.25, 1.36, 1.39, 'RL', 'chest')                # shoulder tops
    span(0.15, 0.17, -0.20, 0.20, 1.12, 1.28, 'RD', 'chest')
    # the tear: a dark hollow, ribs and a sternum across it
    span(-0.17, -0.16, -0.12, 0.08, 1.06, 1.27, 'HI', 'chest')
    span(-0.178, -0.17, -0.02, 0.01, 1.08, 1.26, 'BS', 'chest')               # sternum
    for i, z in enumerate((1.225, 1.18, 1.135, 1.09)):
        w = 0.10 - i * 0.008
        span(-0.182, -0.172, -w, -0.025, z, z + 0.022, 'BO', 'chest')
        span(-0.182, -0.172, 0.015, w - 0.02, z, z + 0.022, 'BO', 'chest')
    # torn edges of the tear, lighter, hanging over it
    span(-0.185, -0.17, -0.135, -0.105, 1.10, 1.28, 'RL', 'chest')
    span(-0.185, -0.17, 0.07, 0.095, 1.13, 1.28, 'RL', 'chest')
    # violet collar trim
    span(-0.185, -0.17, -0.25, -0.14, 1.27, 1.30, 'TR', 'chest')
    span(-0.185, -0.17, 0.11, 0.25, 1.27, 1.30, 'TR', 'chest')

    # ---------------- arms: wide sleeves, bone hands ----------------
    for sx, s in sides():
        a, fo, h = f'arm.{s}', f'fore.{s}', f'hand.{s}'
        limb((0.25 * sx, 0, 1.33), (0.30 * sx, 0, 1.01), 0.15, 0.15, 'RB', a)
        limb((0.30 * sx, 0, 1.03), (0.31 * sx, 0, 0.84), 0.17, 0.17, 'RB', fo)
        span(-0.12, 0.12, 0.31 * sx - 0.12, 0.31 * sx + 0.12, 0.79, 0.86, 'RD', fo)   # bell cuff
        span(-0.13, 0.13, 0.31 * sx - 0.13, 0.31 * sx + 0.13, 0.775, 0.79, 'TR', fo)
        span(-0.13, -0.10, 0.31 * sx - 0.11, 0.31 * sx + 0.02, 0.70, 0.775, 'RD', fo)  # tatters off the cuff
        span(0.08, 0.13, 0.31 * sx - 0.05, 0.31 * sx + 0.09, 0.72, 0.775, 'RD', fo)
        # wrist bone and palm
        span(-0.025, 0.025, 0.31 * sx - 0.02, 0.31 * sx + 0.02, 0.76, 0.80, 'BS', h)
        span(-0.05, 0.04, 0.31 * sx - 0.035, 0.31 * sx + 0.035, 0.70, 0.76, 'BO', h)
    # left hand open: four long fingers and a thumb
    for i, dy in enumerate((-0.045, -0.017, 0.011, 0.039)):
        L = (0.17, 0.20, 0.185, 0.14)[i]
        limb((0.32, dy, 0.71), (0.338, dy - 0.03, 0.71 - L), 0.02, 0.02, 'BO', 'hand.L')
        span(dy - 0.02, dy - 0.002, 0.316, 0.347, 0.70 - L * 0.5, 0.716 - L * 0.5, 'BK', 'hand.L')
        limb((0.338, dy - 0.03, 0.715 - L), (0.33, dy - 0.065, 0.66 - L), 0.014, 0.014, 'BK', 'hand.L')   # talon
    limb((0.29, -0.05, 0.73), (0.27, -0.09, 0.66), 0.018, 0.018, 'BO', 'hand.L')
    # right fist closed round the shaft, fingers in front
    span(-0.06, 0.02, -0.355, -0.265, 0.66, 0.74, 'BO', 'hand.R')
    for z in (0.665, 0.69, 0.715):
        span(-0.075, -0.06, -0.35, -0.27, z, z + 0.018, 'BS', 'hand.R')

    # ---------------- head: skull deep in a pointed hood ----------------
    span(-0.10, 0.10, -0.10, 0.10, 1.36, 1.44, 'HI', 'head')                 # dark neck
    span(0.10, 0.19, -0.21, 0.21, 1.40, 1.72, 'RB', 'head')                  # hood back
    sym(-0.22, 0.10, 0.15, 0.21, 1.40, 1.70, 'RB', 'head')                   # hood sides
    span(-0.24, 0.19, -0.21, 0.21, 1.68, 1.78, 'RB', 'head')                 # hood top
    span(-0.20, 0.15, -0.17, 0.17, 1.78, 1.81, 'RL', 'head')
    span(-0.28, -0.22, -0.18, 0.18, 1.63, 1.70, 'RD', 'head')                # brow overhang
    span(0.07, 0.10, -0.15, 0.15, 1.42, 1.68, 'HI', 'head')                  # dark lining
    sym(-0.20, 0.07, 0.135, 0.15, 1.42, 1.68, 'HI', 'head')
    span(-0.22, 0.07, -0.15, 0.15, 1.665, 1.68, 'HI', 'head')
    sym(-0.235, -0.22, 0.15, 0.22, 1.40, 1.66, 'TR', 'head')                 # violet rim of the hood
    span(-0.29, -0.28, -0.17, 0.17, 1.625, 1.645, 'TR', 'head')
    # the skull
    span(-0.17, 0.05, -0.115, 0.115, 1.47, 1.645, 'BO', 'skull')
    sym(-0.165, 0.02, 0.115, 0.13, 1.49, 1.58, 'BS', 'skull')                 # temples
    sym(-0.178, -0.17, 0.02, 0.09, 1.525, 1.595, 'HI', 'skull')               # sockets
    sym(-0.183, -0.178, 0.03, 0.08, 1.535, 1.582, 'GL', 'skull')             # eyes
    span(-0.178, -0.17, -0.016, 0.016, 1.495, 1.522, 'HI', 'skull')           # nose
    sym(-0.176, -0.17, 0.085, 0.112, 1.48, 1.52, 'BS', 'skull')               # cheekbones
    span(-0.17, -0.10, -0.08, 0.08, 1.45, 1.47, 'BO', 'skull')                # upper teeth
    for i in range(5):
        x0 = -0.07 + i * 0.03
        span(-0.176, -0.17, x0, x0 + 0.008, 1.45, 1.47, 'BK', 'skull')
    span(-0.176, -0.17, 0.03, 0.04, 1.595, 1.64, 'BK', 'skull')               # a crack over the eye
    span(-0.176, -0.17, 0.04, 0.05, 1.61, 1.625, 'BK', 'skull')
    # jaw
    span(-0.165, -0.03, -0.09, 0.09, 1.395, 1.44, 'BS', 'jaw')
    span(-0.168, -0.12, -0.075, 0.075, 1.44, 1.455, 'BO', 'jaw')
    for i in range(5):
        x0 = -0.07 + i * 0.03
        span(-0.173, -0.168, x0, x0 + 0.008, 1.44, 1.455, 'BK', 'jaw')
    # the hood's point falls back
    limb((0, 0.14, 1.75), (0, 0.31, 1.60), 0.15, 0.10, 'RB', 'hoodtip')
    limb((0, 0.31, 1.61), (0, 0.37, 1.47), 0.08, 0.07, 'RD', 'hoodtip')

    scythe(K)

    # ================= detail pass: what a reaper has carried for a long time =================
    # a bone clasp at the collar, two little vertebrae hung from it
    span(-0.20, -0.17, -0.05, 0.05, 1.30, 1.36, 'BS', 'chest')
    span(-0.21, -0.20, -0.03, 0.03, 1.315, 1.345, 'BO', 'chest')
    for z in (1.255, 1.215):
        span(-0.195, -0.18, -0.018, 0.018, z, z + 0.028, 'BO', 'chest')
    # the back of the robe: a seam and a row of vertebrae showing through a slit
    span(0.17, 0.18, -0.012, 0.012, WAIST + 0.04, 1.06, 'RL', 'spine')
    span(0.17, 0.176, -0.05, 0.05, 1.13, 1.27, 'HI', 'chest')
    for z in (1.145, 1.185, 1.225):
        span(0.176, 0.19, -0.028, 0.028, z, z + 0.026, 'BS', 'chest')
    # rents and patches on the robe panels
    for k, (x0, z0) in enumerate(((0.05, 0.55), (-0.18, 0.36))):
        y0 = -_off(z0 + 0.04 - (z0 + 0.04 - 0.24) % 0.10 + 0.05)          # the face of the band it sits on
        span(y0 - 0.012, y0, x0, x0 + 0.08, z0, z0 + 0.07, 'HI', 'hem.F')
        span(y0 - 0.02, y0 - 0.012, x0 - 0.01, x0 + 0.03, z0 + 0.02, z0 + 0.075, 'RL', 'hem.F')
    ob = _off(0.49)
    span(ob, ob + 0.012, -0.12, -0.02, 0.45, 0.53, 'TD', 'hem.B')
    for z in (0.455, 0.485, 0.51):
        span(ob + 0.012, ob + 0.018, -0.13, -0.11, z, z + 0.012, 'BK', 'hem.B')
        span(ob + 0.012, ob + 0.018, -0.03, -0.01, z, z + 0.012, 'BK', 'hem.B')
    ol = _off(0.59)
    span(-0.02, 0.06, ol, ol + 0.012, 0.55, 0.63, 'HI', 'hem.L')
    span(-0.10, -0.02, -ob - 0.012, -ob, 0.45, 0.53, 'TD', 'hem.R')
    # loose chain ends hanging from the belt
    for x0, L in ((-0.05, 0.12), (0.06, 0.08)):
        span(-0.242, -0.232, x0, x0 + 0.014, 0.80 - L, 0.81, 'CH', 'pelvis')
        span(-0.246, -0.228, x0 - 0.006, x0 + 0.02, 0.80 - L - 0.015, 0.80 - L, 'ID', 'pelvis')
    # finger joints on the right fist, a thumb over the shaft
    span(-0.068, -0.035, -0.36, -0.33, 0.72, 0.76, 'BO', 'hand.R')
    for z in (0.675, 0.70, 0.725):
        span(-0.08, -0.075, -0.33, -0.31, z, z + 0.012, 'BK', 'hand.R')
    # a ring of black iron on a finger of the open hand
    span(-0.03, 0.0, 0.325, 0.345, 0.64, 0.655, 'ID', 'hand.L')
    # the hood: a seam over the crown and a fold at each side
    span(-0.22, 0.17, -0.012, 0.012, 1.81, 1.825, 'RD', 'head')
    sym(-0.16, 0.06, 0.21, 0.222, 1.46, 1.52, 'RD', 'head')
    # little skulls: a crack and a missing tooth each
    for name, x, y in SKULLS:
        span(y - 0.052, y - 0.045, x + 0.012, x + 0.02, 0.728, 0.75, 'BK', name)
    dress(K)
    dead(K)
    aura(K)


def aura(K):
    span, limb, box = K.span, K.limb, K.box
    # ---- the halo: a ring broken at the bottom, long shards pointing outward, a violet thread inside ----
    hx, hy, hz = HALO
    n = 15
    lens = (0.20, 0.34, 0.24, 0.42, 0.28, 0.36, 0.50, 0.62, 0.50, 0.36, 0.28, 0.42, 0.24, 0.34, 0.20)
    R0 = 0.50
    pts = []
    for i in range(n):
        a = math.radians(-38 + 256 * i / (n - 1))
        ca, sa = C(a), S(a)
        pts.append((hx + R0 * ca, hy, hz + R0 * sa))
        L = lens[i]
        limb((hx + (R0 - 0.02) * ca, hy, hz + (R0 - 0.02) * sa),
             (hx + (R0 + L * 0.6) * ca, hy, hz + (R0 + L * 0.6) * sa), 0.10, 0.034, 'HI' if i % 2 else 'RU', 'halo')
        limb((hx + (R0 + L * 0.55) * ca, hy + 0.004, hz + (R0 + L * 0.55) * sa),
             (hx + (R0 + L) * ca, hy + 0.004, hz + (R0 + L) * sa), 0.05, 0.026, 'RU' if i % 2 else 'HI', 'halo')
    for i in range(n - 1):
        (xa, ya, za), (xb, yb, zb) = pts[i], pts[i + 1]
        yr = 0.036 + 0.008 * (i % 3)
        limb((xa, ya + yr, za), (xb, yb + yr, zb), 0.07, 0.02, 'RD', 'halo')                   # the ring itself, behind them
        limb((xa * 0.93, ya - 0.03, hz + (za - hz) * 0.93), (xb * 0.93, yb - 0.03, hz + (zb - hz) * 0.93),
             0.014, 0.014, 'TR', 'halo')                                                       # violet thread
    # ---- six black flames around her: loose blocks that shrink, drift and turn as they climb ----
    for j, (name, ang) in enumerate(AURA):
        x, y = AURA_R * C(ang), AURA_R * S(ang)
        h = (0.74, 0.52, 0.86, 0.60, 0.80, 0.56)[j]
        z = 0.20
        for i, (w, k) in enumerate(((0.12, 'HI'), (0.10, 'RU'), (0.08, 'HI'), (0.06, 'RU'), (0.04, 'TD'))):
            hh = w * (1.5, 1.4, 1.3, 1.4, 1.6)[i]
            t = 0.5 * i + 1.1 * j                                             # it winds up like smoke
            dx, dy = 0.045 * i * C(t), 0.045 * i * S(t)
            box((x + dx, y + dy, z + hh / 2), (w, w, hh), k, name, rot=(9 * i * C(t), 9 * i * S(t), 25 * i + 15 * j))
            z += hh + h * 0.07


def scythe(K):
    """the great scythe: a black shaft taller than she is, vertebrae threaded on it, a skull at the socket,
    a crescent blade in six segments with a cold violet edge and a toothed back, a hook behind, a spear point"""
    span, limb, cyl, spike = K.span, K.limb, K.cyl, K.spike
    X, Y = -0.31, -0.03
    cyl((X, Y, 0.20), (X, Y, 2.10), 0.036, 'SH', 'scythe')
    cyl((X, Y, 0.13), (X, Y, 0.20), 0.03, 'IR', 'scythe')                    # iron ferrule
    spike((X, Y, 0.13), (0, 0, -1), 0.09, 0.05, 'IR', 'ID', 'scythe')        # and its point
    for z in (0.40, 0.98, 1.20):                                             # rings
        cyl((X, Y, z), (X, Y, z + 0.04), 0.044, 'ID', 'scythe')
    for z in (0.48, 0.56, 0.90):                                             # a binding of dark strips
        cyl((X, Y, z), (X, Y, z + 0.03), 0.04, 'SD', 'scythe')
    for i, z in enumerate((1.30, 1.39, 1.48, 1.57, 1.66, 1.75)):             # vertebrae threaded on the shaft
        span(Y - 0.055, Y + 0.055, X - 0.055, X + 0.055, z, z + 0.05, 'BO' if i % 2 == 0 else 'BS', 'scythe')
        span(Y + 0.055, Y + 0.10, X - 0.016, X + 0.016, z + 0.01, z + 0.04, 'BK', 'scythe')   # their spines, behind
    cyl((X, Y, 1.99), (X, Y, 2.12), 0.052, 'IR', 'scythe')                   # the socket
    cyl((X, Y, 2.12), (X, Y, 2.15), 0.06, 'ID', 'scythe')
    spike((X, Y, 2.15), (0, 0, 1), 0.27, 0.075, 'BD', 'BL', 'scythe')        # spear point
    # a skull bound to the front of the socket
    span(-0.165, -0.065, X - 0.062, X + 0.062, 1.87, 1.985, 'BO', 'scythe')
    span(-0.155, -0.07, X - 0.068, X + 0.068, 1.895, 1.95, 'BS', 'scythe')
    span(-0.16, -0.09, X - 0.045, X + 0.045, 1.835, 1.87, 'BS', 'scythe')    # jaw
    for xx in (-0.03, -0.01, 0.01, 0.03):
        span(-0.166, -0.16, X + xx - 0.006, X + xx + 0.006, 1.855, 1.876, 'BK', 'scythe')
    span(-0.171, -0.165, X - 0.048, X - 0.012, 1.905, 1.95, 'HI', 'scythe')
    span(-0.171, -0.165, X + 0.012, X + 0.048, 1.905, 1.95, 'HI', 'scythe')
    span(-0.175, -0.171, X - 0.038, X - 0.022, 1.918, 1.936, 'GL', 'scythe')
    span(-0.175, -0.171, X + 0.022, X + 0.038, 1.918, 1.936, 'GL', 'scythe')
    span(-0.171, -0.165, X - 0.008, X + 0.008, 1.88, 1.902, 'HI', 'scythe')
    cyl((X - 0.075, -0.06, 1.99), (X + 0.075, -0.06, 1.99), 0.014, 'CH', 'scythe')   # the chain that holds it
    # a scrap of violet cloth tied under the vertebrae, and a bone bead on it
    span(-0.09, -0.04, X - 0.045, X + 0.045, 1.21, 1.29, 'TR', 'scythe')
    span(-0.08, -0.05, X - 0.052, X - 0.045, 1.12, 1.21, 'TD', 'scythe')
    span(-0.08, -0.05, X - 0.066, X - 0.036, 1.09, 1.12, 'BO', 'scythe')
    # the blade
    p = [(X, -0.03, 2.05), (X, -0.36, 2.15), (X, -0.68, 2.15), (X, -0.97, 2.05), (X, -1.20, 1.88),
         (X, -1.34, 1.67), (X, -1.40, 1.50)]
    for i, (d, w, k) in enumerate(((0.21, 0.044, 'BL'), (0.20, 0.042, 'BL'), (0.175, 0.038, 'BL'),
                                   (0.14, 0.034, 'BL'), (0.10, 0.03, 'BD'), (0.06, 0.026, 'BD'))):
        limb(p[i], p[i + 1], w, d, k, 'blade')
    g = [(X, -0.06, 1.955), (X, -0.37, 2.05), (X, -0.66, 2.05), (X, -0.925, 1.965), (X, -1.135, 1.815),
         (X, -1.28, 1.645)]
    for i, (d, w) in enumerate(((0.035, 0.052), (0.034, 0.05), (0.032, 0.046), (0.03, 0.042), (0.026, 0.038))):
        limb(g[i], g[i + 1], w, d, 'GE', 'blade')                            # the cold edge
    b = [(X, -0.05, 2.165), (X, -0.36, 2.262), (X, -0.69, 2.262), (X, -1.02, 2.14)]
    for i in range(3):
        limb(b[i], b[i + 1], 0.056, 0.03, 'BD', 'blade')                     # the thick back of the blade
    for y, z, L in ((-0.22, 2.235, 0.10), (-0.50, 2.275, 0.13), (-0.80, 2.24, 0.11), (-1.08, 2.10, 0.09)):
        spike((X, y, z), (0, 0.55, 1), L, 0.05, 'BD', 'BL', 'blade')          # teeth along the back
    span(-0.14, 0.02, X - 0.04, X + 0.04, 2.0, 2.10, 'IR', 'blade')          # tang
    limb((X, 0.0, 2.06), (X, 0.25, 2.03), 0.036, 0.10, 'BD', 'blade')        # the hook behind
    limb((X, 0.23, 2.05), (X, 0.40, 1.90), 0.03, 0.07, 'BL', 'blade')
    limb((X, 0.385, 1.93), (X, 0.43, 1.78), 0.024, 0.04, 'BL', 'blade')
    for (ya, za), (yb, zb) in (((-0.24, 2.10), (-0.32, 2.12)), ((-0.46, 2.13), (-0.54, 2.13)),
                               ((-0.74, 2.10), (-0.82, 2.07)), ((-1.02, 1.97), (-1.08, 1.92))):
        for side in (1, -1):                                                 # runes cut in the flat, both faces
            limb((X + side * 0.024, ya, za), (X + side * 0.024, yb, zb), 0.006, 0.02, 'BD', 'blade')


def dead(K):
    """the three dead: bone in three tones, a scrap of grey shroud each, a violet glint in the sockets
    (she holds them). Each is a little different: a shroud on one shoulder, a broken jaw, a hood."""
    span, limb = K.span, K.limb
    for n, (name, y) in enumerate(MORTS):
        hd = name + '.head'
        span(y - 0.04, y + 0.04, -0.09, 0.09, 0.27, 0.315, 'BK', name)            # what is left of the pelvis
        span(y - 0.045, y + 0.03, -0.105, -0.06, 0.30, 0.345, 'BS', name)
        span(y - 0.045, y + 0.03, 0.06, 0.105, 0.30, 0.345, 'BS', name)
        span(y - 0.02, y + 0.02, -0.02, 0.02, 0.315, 0.60, 'BS', name)            # spine
        for i, z in enumerate((0.345, 0.375)):                                   # two loose vertebrae
            span(y - 0.028, y + 0.028, -0.028, 0.028, z, z + 0.02, 'BO', name)
        for i, (z, w) in enumerate(((0.405, 0.082), (0.445, 0.098), (0.485, 0.105), (0.525, 0.10))):
            if n == 1 and i == 0:
                w = 0.05                                                         # a rib broken short
            span(y - 0.05, y + 0.05, -w, w, z, z + 0.024, 'BO', name)             # ribs
            span(y - 0.04, y + 0.04, -w + 0.012, w - 0.012, z + 0.024, z + 0.04, 'HI', name)   # the dark between them
        span(y - 0.056, y - 0.05, -0.016, 0.016, 0.40, 0.55, 'BS', name)          # sternum
        span(y - 0.035, y + 0.035, -0.14, 0.14, 0.552, 0.582, 'BS', name)         # collar bones
        span(y - 0.018, y + 0.018, -0.02, 0.02, 0.582, 0.63, 'BK', name)          # neck
        # the skull
        span(y - 0.055, y + 0.055, -0.06, 0.06, 0.64, 0.74, 'BO', hd)
        span(y - 0.05, y + 0.045, -0.066, 0.066, 0.665, 0.715, 'BS', hd)          # temples
        span(y - 0.061, y - 0.055, -0.046, -0.012, 0.675, 0.712, 'HI', hd)        # sockets
        span(y - 0.061, y - 0.055, 0.012, 0.046, 0.675, 0.712, 'HI', hd)
        span(y - 0.064, y - 0.061, -0.036, -0.022, 0.686, 0.70, 'GL', hd)         # she looks through them
        span(y - 0.064, y - 0.061, 0.022, 0.036, 0.686, 0.70, 'GL', hd)
        span(y - 0.061, y - 0.055, -0.008, 0.008, 0.652, 0.672, 'HI', hd)         # nose
        if n != 1:
            span(y - 0.052, y + 0.03, -0.046, 0.046, 0.612, 0.64, 'BS', hd)       # jaw
            for x in (-0.03, -0.01, 0.01, 0.03):
                span(y - 0.057, y - 0.052, x - 0.006, x + 0.006, 0.628, 0.646, 'BK', hd)
        else:
            span(y - 0.052, y + 0.03, 0.0, 0.046, 0.612, 0.64, 'BS', hd)          # half a jaw
            span(y - 0.061, y - 0.055, -0.05, -0.04, 0.712, 0.74, 'BK', hd)       # a split crown
        # the arms: humerus, two forearm bones, a hand and three hooked fingers
        for sx, sd in ((1, 'L'), (-1, 'R')):
            a = f'{name}.arm.{sd}'
            x = 0.13 * sx
            span(y - 0.02, y + 0.02, x - 0.02, x + 0.02, 0.545, 0.585, 'BO', a)  # shoulder knob
            span(y - 0.014, y + 0.014, x - 0.014, x + 0.014, 0.44, 0.545, 'BS', a)
            span(y - 0.019, y + 0.019, x - 0.019, x + 0.019, 0.425, 0.45, 'BO', a)   # elbow
            span(y - 0.016, y - 0.002, x - 0.012, x + 0.012, 0.335, 0.425, 'BS', a)
            span(y + 0.002, y + 0.016, x - 0.012, x + 0.012, 0.335, 0.425, 'BK', a)
            span(y - 0.022, y + 0.018, x - 0.018, x + 0.018, 0.305, 0.335, 'BO', a)  # hand
            for dy in (-0.017, 0.0, 0.015):
                limb((x, y + dy, 0.307), (x, y + dy - 0.014, 0.272), 0.009, 0.009, 'BS', a)
        # the shroud
        if n == 0:
            span(y - 0.054, y + 0.054, 0.045, 0.152, 0.582, 0.60, 'LI', name)     # over the left shoulder
            span(y - 0.058, y - 0.05, 0.05, 0.14, 0.47, 0.582, 'LI', name)
            span(y - 0.06, y - 0.052, 0.07, 0.11, 0.41, 0.47, 'LD', name)
        elif n == 1:
            span(y + 0.036, y + 0.05, -0.12, 0.12, 0.50, 0.585, 'LD', name)       # a rag down its back
            span(y + 0.038, y + 0.05, -0.07, 0.03, 0.40, 0.50, 'LI', name)
        else:
            span(y - 0.03, y + 0.06, -0.068, 0.068, 0.74, 0.752, 'LI', hd)        # a hood of cloth on the skull
            span(y + 0.055, y + 0.066, -0.066, 0.066, 0.62, 0.745, 'LI', hd)
            span(y + 0.036, y + 0.05, -0.10, 0.10, 0.47, 0.585, 'LD', name)


# ================= the giant's dress: a long cape, its black train, bone pauldrons, a crown =================
CAPE1 = [(1.30, 1.16, 0.33, 0.205), (1.16, 1.00, 0.36, 0.225), (1.00, 0.86, 0.39, 0.245), (0.86, 0.74, 0.41, 0.265)]
CAPE2 = [(0.74, 0.58, 0.44, 0.30), (0.58, 0.42, 0.47, 0.365), (0.42, 0.28, 0.50, 0.425), (0.28, 0.165, 0.52, 0.475)]
CT = 0.045              # the cape's thickness


def dress(K):
    span, sym, sides, limb, spike = K.span, K.sym, K.sides, K.limb, K.spike

    # ---- the cape: a heavy collar across the shoulders, then panels stepping out behind her ----
    span(0.14, 0.25, -0.33, 0.33, 1.30, 1.41, 'RB', 'cape.1')
    span(0.15, 0.26, -0.31, 0.31, 1.41, 1.43, 'RL', 'cape.1')
    for i, x in enumerate((-0.20, -0.10, 0.0, 0.10, 0.20)):           # bone studs along the collar
        span(0.25, 0.265, x - 0.022, x + 0.022, 1.335, 1.38, 'BS', 'cape.1')
    for bone, rows in (('cape.1', CAPE1), ('cape.2', CAPE2)):
        for i, (z1, z0, w, y0) in enumerate(rows):
            y1 = y0 + CT
            span(y0, y1, -w, w, z0, z1, 'RB', bone)
            span(y1 - 0.005, y1 + 0.012, -w + 0.02, w - 0.02, z1 - 0.022, z1, 'RL', bone)   # the fold's lip
            for x in (-0.28, -0.12, 0.12, 0.28):                                           # deep folds
                span(y1, y1 + 0.012, x - 0.02, x + 0.02, z0, z1 - 0.03, 'RD', bone)
            sym(y0 + 0.004, y1 - 0.004, w, w + 0.014, z0, z1, 'TR', bone)                  # violet edges
            span(y0 - 0.012, y0, -w + 0.03, w - 0.03, z0 + 0.01, z1 - 0.01, 'TD', bone)    # the lining
    # a violet skull stitched on her back
    yb = CAPE1[1][3] + CT + 0.012
    span(yb, yb + 0.012, -0.12, 0.12, 1.055, 1.135, 'TR', 'cape.1')
    span(yb, yb + 0.012, -0.08, 0.08, 1.005, 1.055, 'TR', 'cape.1')
    sym(yb + 0.012, yb + 0.02, 0.025, 0.085, 1.08, 1.12, 'RU', 'cape.1')
    span(yb + 0.012, yb + 0.02, -0.015, 0.015, 1.058, 1.078, 'RU', 'cape.1')
    for x in (-0.045, 0.0, 0.045):
        span(yb + 0.012, yb + 0.02, x - 0.008, x + 0.008, 1.005, 1.04, 'RU', 'cape.1')
    # rents in the lower cape, and its hem cut in uneven tongues
    span(CAPE2[1][3] + CT, CAPE2[1][3] + CT + 0.01, 0.16, 0.22, 0.45, 0.55, 'RU', 'cape.2')
    span(CAPE2[2][3] + CT, CAPE2[2][3] + CT + 0.01, -0.36, -0.30, 0.30, 0.38, 'RU', 'cape.2')

    # ---- the train: it lies far behind her and darkens into smoke ----
    span(0.50, 0.98, -0.54, 0.54, 0.105, 0.155, 'RB', 'train.1')
    span(0.97, 1.50, -0.46, 0.46, 0.108, 0.150, 'RD', 'train.2')
    for bone, (ya, yb2, w, zt) in (('train.1', (0.53, 0.96, 0.54, 0.155)), ('train.2', (0.99, 1.48, 0.46, 0.150))):
        for x in (-0.30, -0.12, 0.08, 0.26):                            # folds running back
            span(ya, yb2, x - 0.025, x + 0.025, zt, zt + 0.014, 'RL' if bone == 'train.1' else 'RB', bone)
        sym(ya, yb2, w - 0.03, w, zt, zt + 0.012, 'TR', bone)          # violet trim along the edges
    span(0.94, 0.985, -0.48, 0.48, 0.155, 0.175, 'RD', 'train.1')      # where the cloth folds over
    # the end of the train: ten strips of uneven length, black, a few curls of smoke on them
    ends = (1.78, 1.92, 1.70, 1.86, 1.96, 1.74, 1.90, 1.80, 1.95, 1.72)
    n = len(ends)
    for j, ye in enumerate(ends):
        x0 = -0.44 + 0.88 * j / n
        x1 = x0 + 0.88 / n - 0.014
        span(1.49, ye, x0, x1, 0.110, 0.145, 'RU' if j % 2 else 'HI', 'train.3')
        span(1.49, 1.49 + (ye - 1.49) * 0.45, x0 + 0.01, x1 - 0.01, 0.145, 0.158, 'RD', 'train.3')
    for x, y, h in ((-0.30, 1.66, 0.06), (0.05, 1.78, 0.08), (0.28, 1.70, 0.05), (-0.10, 1.86, 0.05)):
        span(y - 0.03, y + 0.03, x - 0.035, x + 0.035, 0.145, 0.145 + h, 'HI', 'train.3')
        span(y - 0.02, y + 0.02, x - 0.022, x + 0.022, 0.145 + h, 0.165 + h, 'RU', 'train.3')

    # ---- bone pauldrons, three spikes each, riding on the arms ----
    for sx, s in sides():
        a = f'arm.{s}'
        xa, xb = sorted((0.22 * sx, 0.40 * sx))
        span(-0.13, 0.13, xa, xb, 1.30, 1.39, 'BS', a)
        xa2, xb2 = sorted((0.24 * sx, 0.38 * sx))
        span(-0.11, 0.11, xa2, xb2, 1.39, 1.43, 'BO', a)
        xa3, xb3 = sorted((0.21 * sx, 0.41 * sx))
        span(-0.14, 0.14, xa3, xb3, 1.285, 1.305, 'BK', a)              # its dark rim
        for y, L in ((-0.07, 0.13), (0.0, 0.19), (0.07, 0.13)):
            spike((0.33 * sx, y, 1.42), (0.55 * sx, 0.1 * y, 1.0), L, 0.05, 'BS', 'BO', a)
        # a second, wider tier: a slab of bone, a skull set in its face, two long tusks reaching outward
        xa4, xb4 = sorted((0.38 * sx, 0.56 * sx))
        span(-0.16, 0.16, xa4, xb4, 1.225, 1.315, 'BS', a)
        xa5, xb5 = sorted((0.40 * sx, 0.54 * sx))
        span(-0.14, 0.14, xa5, xb5, 1.315, 1.345, 'BO', a)
        xa6, xb6 = sorted((0.37 * sx, 0.57 * sx))
        span(-0.17, 0.17, xa6, xb6, 1.205, 1.225, 'BK', a)
        xc = 0.47 * sx
        span(-0.20, -0.16, xc - 0.055, xc + 0.055, 1.235, 1.33, 'BO', a)
        span(-0.206, -0.20, xc - 0.04, xc - 0.01, 1.275, 1.31, 'HI', a)
        span(-0.206, -0.20, xc + 0.01, xc + 0.04, 1.275, 1.31, 'HI', a)
        span(-0.20, -0.16, xc - 0.04, xc + 0.04, 1.205, 1.235, 'BS', a)
        for y, L in ((-0.09, 0.30), (0.09, 0.24)):
            spike((0.54 * sx, y, 1.29), (1.0 * sx, 0.2 * y, 0.45), L, 0.07, 'BS', 'BO', a)

    # ---- a crown of bone spikes on the hood ----
    span(-0.225, -0.14, -0.18, 0.18, 1.78, 1.835, 'BS', 'head')
    span(-0.232, -0.225, -0.16, 0.16, 1.795, 1.82, 'BK', 'head')
    for sx, s in sides():                                               # two horns sweep up out of the hood
        spike((0.20 * sx, -0.06, 1.70), (0.75 * sx, -0.15, 1.0), 0.40, 0.085, 'BK', 'BS', 'head')
    for x, L in ((-0.14, 0.15), (-0.07, 0.22), (0.0, 0.34), (0.07, 0.22), (0.14, 0.15)):
        spike((x, -0.18, 1.83), (1.6 * x, 0.12, 1.0), L, 0.045, 'BS', 'BO', 'head')
    span(-0.236, -0.226, -0.02, 0.02, 1.80, 1.815, 'GL', 'head')        # one violet gem in front

    # ---- two skull clasps hold the cape at her collar, a chain between them ----
    for sx, s in sides():
        x = 0.17 * sx
        span(-0.195, -0.17, x - 0.04, x + 0.04, 1.30, 1.37, 'BO', 'chest')
        span(-0.20, -0.195, x - 0.03, x - 0.008, 1.335, 1.352, 'HI', 'chest')
        span(-0.20, -0.195, x + 0.008, x + 0.03, 1.335, 1.352, 'HI', 'chest')
        span(-0.198, -0.17, x - 0.028, x + 0.028, 1.285, 1.30, 'BS', 'chest')
        xa, xb = sorted((0.05 * sx, 0.13 * sx))
        span(-0.205, -0.19, xa, xb, 1.315, 1.33, 'CH', 'chest')


# ---------------- clips ----------------

def _snap(f, t0, t1, d=5):
    """0 -> 1 in d frames at t0, back to 0 in d frames at t1: a nervous look"""
    return EASE(CL((f - t0) / d)) * (1 - EASE(CL((f - t1) / d)))


def _cloth(p, ph, amp=1.0, trail=0.0, flare=0.0):
    """the robe panels and rags ripple, each a beat behind the last; trail swings them back,
    flare opens them outward"""
    a = TAU * ph
    p['hem.F'] = (trail * 1.0 - flare + 4 * amp * S(a), 0, 2 * amp * S(a + 0.4))
    p['hem.B'] = (trail * 0.6 + flare + 4 * amp * S(a + 1.2), 0, 0)
    p['hem.L'] = (trail * 0.4 + 3 * amp * S(a + 0.6), -flare - 3 * amp * S(a + 2.0), 0)
    p['hem.R'] = (trail * 0.4 + 3 * amp * S(a + 1.8), flare + 3 * amp * S(a + 2.6), 0)
    p['rag.L'] = (trail * 0.8 + 9 * amp * S(a - 0.9), -5 * amp * S(a + 0.3), 0)
    p['rag.R'] = (trail * 0.8 + 9 * amp * S(a - 1.5), 5 * amp * S(a + 0.9), 0)
    p['hoodtip'] = (-trail * 0.5 + 5 * amp * S(a - 1.1), 0, 4 * amp * S(a - 0.5))
    _cape(p, ph, amp, trail, flare)
    _aura(p, ph, amp)
    _morts(p, ph, amp, 0.7 * trail)
    return p


def _lean(p):
    return sum(p.get(b, (0, 0, 0))[0] for b in ('pelvis', 'spine', 'chest'))


def _cape(p, ph, amp=1.0, trail=0.0, flare=0.0):
    """the cape hangs by its own weight: it takes back most of the body's lean, streams out behind
    when she moves, and its train rolls in slow waves that run back to the smoke at its end"""
    a = TAU * ph
    L = _lean(p)
    tr = max(0.0, trail) - 0.25 * max(0.0, -trail)
    p['cape.1'] = (-L * (0.55 if L > 0 else 1.0) + 0.7 * tr + 0.5 * flare + 2.5 * amp * S(a - 0.5), 0, 1.5 * amp * S(a + 0.3))
    p['cape.2'] = (0.35 * tr + 0.3 * flare + 4 * amp * S(a - 1.2), 0, 2 * amp * S(a - 0.6))
    if L < 0:                                                      # leaning back lowers her shoulders' back:
        r = math.radians(-L)                                       # the cape is lifted by as much, so its
        p['cape.1_loc'] = (0, 0, 0.22 * S(r) + 0.55 * (1 - C(r)))  # train stays on the floor
    th = L + p['cape.1'][0] + p['cape.2'][0]                       # how far the cape is swung back
    p['train.1'] = (3 - 0.8 * max(0.0, th) - 1.1 * min(0.0, th) + 2.5 * amp * (1 + S(a - 1.9)), 0, 2.5 * amp * S(a - 1.4))
    p['train.2'] = (2 + 4 * amp * (1 + S(a - 2.6)), 0, 4 * amp * S(a - 2.0))
    p['train.3'] = (3 + 6 * amp * (1 + S(a - 3.3)), 0, 7 * amp * S(a - 2.7))
    return p


def _skulls(p, ph, amp=1.0, trail=0.0):
    for i, (name, x, y) in enumerate(SKULLS):
        p[name] = (trail + 10 * amp * S(TAU * ph + i * 1.3), -7 * amp * S(TAU * ph + i * 0.7), 0)
    return p


def _aura(p, ph, amp=1.0, spread=0.0, turn=0.0):
    """her aura: the black flames lick and bob, each a beat behind the last (spread pushes the ring
    outward, turn swings it about her); the halo rocks slowly about its centre"""
    a = TAU * ph
    p['aura'] = (0, 0, turn + 8 * S(a))
    for i, (name, ang) in enumerate(AURA):
        b = a + i * 2.1
        k = min(amp, 2.0)
        p[name] = (9 * k * S(b), 9 * k * S(b + 1.4), 25 * k * S(b + 0.5))
        r = spread + 0.03 * k * S(b + 2.0)
        p[name + '_loc'] = (r * C(ang), r * S(ang), 0.06 * k * (1 + S(b + 0.9)))
    p['halo'] = (0, 8 * min(amp, 1.5) * S(a - 0.8), 0)
    return p


def _morts(p, ph, amp=1.0, swing=0.0):
    """the three dead hang under her robe: they swing back with it about the waist, heads lolling,
    arms dangling"""
    a = TAU * ph
    t = math.radians(swing)
    for i, (name, yc) in enumerate(MORTS):
        y1 = yc * C(t) + 0.57 * S(t)
        z1 = yc * S(t) - 0.57 * C(t)
        p[name] = (swing + 3 * amp * S(a + i), 0, 4 * amp * S(a + 1.7 * i))
        p[name + '_loc'] = (0, y1 - yc, z1 + 0.57)
        p[name + '.head'] = (12 + 6 * amp * S(a + 2.2 * i), 0, 8 * amp * S(a + 1 + i))
        p[name + '.arm.L'] = (6 * amp * S(a + 0.8 * i), 0, 0)
        p[name + '.arm.R'] = (6 * amp * S(a + 1.5 + 0.8 * i), 0, 0)
    return p


def idle(f):                                    # 3 s: floats, the robe ripples, two nervous looks
    ph = f / 180
    a = TAU * f / 90
    look = 34 * _snap(f, 36, 76, 5) - 30 * _snap(f, 116, 150, 4)
    clack = S(TAU * f / 6) * (CL(1 - abs(f - 40) / 6) + CL(1 - abs(f - 120) / 6))
    p = {'root_loc': (0, 0, 0.03 * S(a)),
         'pelvis': (2 * S(a - 0.5), 0, 0),
         'spine': (4 + 2 * S(a + 0.3), 0, 3 * S(TAU * ph)),
         'chest': (3 + 1.5 * S(a + 0.8), 0, -2 * S(TAU * ph)),
         'head': (-4 - 2 * S(a + 1.1), 0, look),
         'jaw': (10 * abs(clack), 0, 0),
         'arm.L': (-6 + 4 * S(a + 0.6), -10, 0), 'fore.L': (-14 + 5 * S(a + 1.0), 0, 0),
         'hand.L': (-10 + 12 * abs(S(TAU * f / 30)) * CL(1 - abs(f - 100) / 30), 0, 0),
         'arm.R': (-8 + 3 * S(a + 0.4), 8, 0), 'fore.R': (-10 + 3 * S(a + 0.9), 0, 0),
         'scythe': (3 * S(a + 0.2), 0, 4 * S(TAU * ph))}
    _cloth(p, f / 60, 1.0)
    return _skulls(p, f / 90, 1.0)


CLIPS = {'Idle': (180, idle)}
PREVIEW = dict(target=(0, 0.20, 1.0), ortho=3.0, pitch=12, shots=[], loop='Idle')


# ---------------- gaits and turns: it glides, nothing touches the floor ----------------

def walk(f):                                    # 60 f = 1 s: a low glide, leaning in, the robe trailing
    ph = f / 60
    a = TAU * ph
    p = {'root_loc': (0.015 * S(a), 0, 0.06 + 0.025 * S(2 * a - 0.6)),
         'root': (0, 0, 0),
         'pelvis': (9 + 2 * S(2 * a), 3 * S(a), 3 * S(a + 0.4)),
         'spine': (4 + 2 * S(2 * a + 0.5), 0, -3 * S(a + 0.4)),
         'chest': (2, -2 * S(a + 0.8), -2 * S(a + 0.8)),
         'head': (-10 - 2 * S(2 * a + 1.0), 0, 4 * S(a + 1.2)),
         'jaw': (4 + 3 * S(2 * a), 0, 0),
         'arm.L': (-4 + 14 * S(a), -12, 0), 'fore.L': (-18 + 8 * S(a + 0.6), 0, 0),
         'hand.L': (-8 + 10 * S(a + 1.1), 0, 0),
         'arm.R': (-6 - 6 * S(a), 10, 0), 'fore.R': (-12, 0, 0),
         'scythe': (6 + 4 * S(a + 0.9), 0, 4 * S(a + 1.3))}
    _cloth(p, 2 * ph, 1.4, trail=14)
    return _skulls(p, 2 * ph, 1.2, trail=14)


def run(f):                                     # 36 f = 0.6 s: dives forward, scythe laid back, rags crack
    ph = f / 36
    a = TAU * ph
    tw = S(TAU * 3 * ph)                                            # a nervous shiver, three a cycle
    p = {'root_loc': (0.02 * S(a), 0, 0.12 + 0.03 * S(2 * a - 0.6)),
         'pelvis': (30 + 3 * S(2 * a), 4 * S(a), 5 * S(a)),
         'spine': (10 + 2 * S(2 * a + 0.5), 0, -4 * S(a + 0.5)),
         'chest': (6, 0, -3 * S(a + 0.9)),
         'head': (-32 + 3 * tw, 0, 3 * tw),
         'jaw': (8 + 6 * abs(tw), 0, 0),
         'arm.L': (40 + 10 * S(a), -16, 0), 'fore.L': (-10, 0, 0), 'hand.L': (20, 0, 0),
         'arm.R': (55 + 6 * S(a + 0.3), 14, 0), 'fore.R': (-20, 0, 0),
         'scythe': (-135 + 5 * S(a + 1.0), 0, 6 * S(a + 1.4)),
         'blade': (0, 0, 4 * tw)}
    _cloth(p, 2 * ph, 2.2, trail=38)
    p['hoodtip'] = (-30 + 10 * S(2 * a), 0, 6 * S(a))
    return _skulls(p, 2 * ph, 1.8, trail=40)


def _turn(f, sgn):                              # 40 f: the skull snaps round first, the body follows, the robe last
    look = EASE(CL(f / 6)) * (1 - EASE(CL((f - 22) / 14)))
    u = EASE(CL((f - 4) / 26))
    lag = S(math.pi * CL((f - 4) / 32))
    p = {'root': (0, 0, sgn * 50 * u),
         'root_loc': (0, 0, 0.03 * S(math.pi * CL(f / 40))),
         'pelvis': (4, 0, -sgn * 16 * lag),
         'spine': (4, 0, sgn * 6 * lag),
         'chest': (2, 0, sgn * 8 * look),
         'head': (-6, 0, sgn * 34 * look),
         'jaw': (12 * look * (1 - look) * 4, 0, 0),
         'arm.L': (-6, -10 - 8 * lag, 0), 'fore.L': (-14, 0, 0),
         'arm.R': (-8, 8 + 8 * lag, 0), 'fore.R': (-10, 0, 0),
         'scythe': (4 * lag, 0, -sgn * 10 * lag)}
    _cloth(p, f / 40, 0.8)
    p['hem.L'] = (0, -sgn * 10 * lag, 0)
    p['hem.R'] = (0, -sgn * 10 * lag, 0)
    p['rag.L'] = (6 * lag, -sgn * 14 * lag, 0)
    p['rag.R'] = (6 * lag, -sgn * 14 * lag, 0)
    return _skulls(p, f / 40, 0.6, trail=6 * lag)


def turn_l(f):
    return _turn(f, 1)


def turn_r(f):
    return _turn(f, -1)


CLIPS.update({'Walk': (60, walk), 'Run': (36, run), 'TurnL': (40, turn_l), 'TurnR': (40, turn_r)})
MOB['speeds'] = {'Walk': 14.0, 'Run': 28.0}         # a giant covers ground


# ---------------- the two scythe strikes and the hit ----------------

def attack(f):                                  # 66 f: blade dropped low behind, then a rising backhand cut
    a = EASE(CL(f / 24))                                            # wind: the blade goes low behind her
    b = EASE(CL((f - 24) / 10))                                     # the cut climbs in front of her
    r = EASE(CL((f - 38) / 28))                                     # settle
    wind, cut = a * (1 - b), b * (1 - r)
    sh = S(TAU * f / 4) * CL(1 - abs(f - 20) / 6)                   # a shiver before she lets go
    p = {'root_loc': (0, 0.06 * wind - 0.22 * cut, 0.02 + 0.05 * cut),
         'pelvis': (-4 * wind + 12 * cut, 0, -18 * wind + 14 * cut),
         'spine': (-6 * wind + 6 * cut, 0, -22 * wind + 24 * cut),
         'chest': (4 * wind - 10 * cut, 0, -14 * wind + 20 * cut + 2 * sh),
         'head': (10 * wind - 14 * cut, 0, 20 * wind - 16 * cut + 3 * sh),
         'jaw': (6 * wind + 22 * cut, 0, 0),
         'arm.R': (60 * wind - 150 * cut, 12 * wind + 22 * cut, 0),
         'fore.R': (-20 * wind - 10 * cut, 0, 0),
         'hand.R': (20 * wind - 30 * cut, 0, 0),
         'scythe': (30 * wind + 40 * cut, 0, -78 * wind + 10 * cut),
         'blade': (0, 0, 4 * sh),
         'arm.L': (-30 * wind + 30 * cut, -30 * wind - 10 * cut, 0),
         'fore.L': (-30 * wind, 0, 0), 'hand.L': (-20 * wind, 0, 0)}
    _cloth(p, f / 33, 1.0 + 1.5 * cut, trail=-10 * wind + 26 * cut)
    return _skulls(p, f / 33, 1.0 + cut, trail=24 * cut)


def attack2(f):                                 # 84 f: arm out, one full turn on herself, the robe opens
    c = EASE(CL(f / 26)) * (1 - EASE(CL((f - 26) / 8)))             # coil to her right
    spin = EASE(CL((f - 28) / 24))                                  # one turn, fast in the middle
    out = EASE(CL((f - 22) / 8)) * (1 - EASE(CL((f - 54) / 22)))    # arm held out
    fl = S(math.pi * CL((f - 28) / 30))                             # the robe opens like a flower
    lift = S(math.pi * CL((f - 24) / 40))
    p = {'root': (0, 0, -40 * c + 360 * spin),
         'root_loc': (0, 0, 0.02 + 0.14 * lift),
         'pelvis': (2, 0, 10 * c - 10 * fl),
         'spine': (-4 * out, 0, -10 * c),
         'chest': (-4 * out, 4 * out, -8 * c),
         'head': (8 * out, 0, -14 * c + 18 * fl),
         'jaw': (16 * fl, 0, 0),
         'arm.R': (-10 * out, 72 * out, 0),
         'fore.R': (-8 * (1 - out), 0, 0),
         'scythe': (0, -150 * out, 0),
         'arm.L': (-10 + 20 * out, -40 * out, 0), 'fore.L': (-30 * out, 0, 0)}
    _cloth(p, f / 42, 1.0, trail=10 * fl, flare=30 * fl)
    _skulls(p, f / 42, 1.0)
    for name, x, y in SKULLS:                                       # flung outward by the turn
        M.add(p, name, (-35 * fl if y < 0 else 35 * fl if y > 0.1 else 0, -35 * fl if x > 0 else 35 * fl, 0))
    return p


def hit(f):                                     # 44 f: hood thrown back, jaw clacks, the robe puffs then shrinks
    k = EASE(CL(f / 4)) * (1 - EASE(CL((f - 4) / 26)))
    puff = S(math.pi * CL(f / 14))
    pinch = S(math.pi * CL((f - 12) / 20))
    w = S(TAU * f / 9) * max(0.0, 1 - f / 34)
    p = {'root_loc': (0.02 * w, 0.14 * k, 0.02 - 0.04 * pinch),
         'pelvis': (-10 * k, 0, 4 * w),
         'spine': (-10 * k, 0, -5 * w),
         'chest': (-8 * k, 0, 6 * w),
         'head': (-28 * k, 0, -10 * w),
         'jaw': (24 * k + 10 * abs(w), 0, 0),
         'arm.L': (30 * k, -36 * k, 0), 'fore.L': (-30 * k, 0, 0),
         'arm.R': (24 * k, 30 * k, 0),
         'scythe': (14 * k, 0, 8 * w), 'blade': (0, 0, 10 * w)}
    _cloth(p, f / 22, 1.0 + 2 * k, trail=-12 * k, flare=24 * puff - 10 * pinch)
    return _skulls(p, f / 22, 1.0 + 2 * k, trail=-20 * k)


CLIPS.update({'Attack': (66, attack), 'Attack2': (84, attack2), 'Hit': (44, hit)})
MOB['hits'] = {
    'Attack': dict(win=(26, 38), shape='cone', deg=140, note='revers qui remonte devant elle'),
    'Attack2': dict(win=(30, 52), shape='circle', note='un tour complet, faux à bout de bras'),
}


# ---------------- the special: the skulls of her belt circle out in the smoke and burst in a ring ----------------

def special(f):                                 # 180 f = 3 s
    g = EASE(CL(f / 24)) * (1 - EASE(CL((f - 96) / 8)))             # gathers, the left hand calls them
    rise = EASE(CL((f - 10) / 40)) * (1 - EASE(CL((f - 130) / 40)))
    e = EASE(CL((f - 30) / 50))                                     # the skulls leave the belt
    b = EASE(CL((f - 100) / 10))                                    # ... and burst out in a ring
    ret = EASE(CL((f - 122) / 42))                                  # they come home
    spread = EASE(CL((f - 96) / 8)) * (1 - EASE(CL((f - 124) / 30)))
    m = max(e, b) * (1 - ret)
    R = 1.25 + 1.45 * b
    ang = TAU * 1.5 * EASE(CL((f - 30) / 90)) + TAU * 0.25 * ret
    shake = S(TAU * f / 5) * CL((f - 60) / 20) * (1 - CL((f - 100) / 4))
    p = {'root_loc': (0, 0, 0.02 + 0.30 * rise),
         'pelvis': (-4 * spread, 0, 2 * shake),
         'spine': (6 * g - 8 * spread, 0, 0),
         'chest': (4 * g - 10 * spread, 0, 3 * shake),
         'head': (8 * g - 30 * spread, 0, 0),
         'jaw': (8 * g + 36 * spread, 0, 0),
         'arm.L': (-150 * g + 40 * spread, -20 * g - 70 * spread, 0),
         'fore.L': (-10 * g, 0, 0), 'hand.L': (20 * g * (1 - spread) + 6 * shake, 0, 0),
         'arm.R': (-10 * g, 10 + 64 * spread, 0), 'fore.R': (-12, 0, 0),
         'scythe': (6 * g, -40 * spread, 0)}
    _cloth(p, f / 30, 1.0 + 1.6 * rise, trail=0, flare=8 * rise + 26 * spread)
    _skulls(p, f / 60, 1.0 - m)
    for i, (name, x, y) in enumerate(SKULLS):
        a0 = math.atan2(y, x) + ang
        tx, ty = R * C(a0), R * S(a0)
        dz = (0.22 * S(TAU * f / 45 + i * 1.6) + 0.35 * b) * m - 0.30 * rise * m
        p[name + '_loc'] = (m * (tx - x), m * (ty - y), dz)
        M.add(p, name, (12 * m * S(TAU * f / 20 + i), 0, 540 * m * CL((f - 30) / 90) - 30 * ret))
    return p


CLIPS['Special'] = (180, special)
MOB['hits']['Special'] = dict(win=(100, 118), shape='circle', range=30, note='anneau de crânes et de fumée')
MOB['shout'] = {'Special': 102}


# ---------------- she commands the dead ----------------
# While her pelvis and her root stand unturned, a dead's base can be put anywhere in the world: under the
# floor it cannot be seen, so it drops out of the robe into the ground, runs under the floor to where
# she wants it, does its part, goes down again, runs back and climbs under the robe.
DEEP = -0.88            # a dead's base this low is wholly under the floor, arms raised included


def _mort_put(p, i, x, y, z, rot, root_z):
    name, yc = MORTS[i]
    p[name + '_loc'] = (x, y - yc, z - MORT_Z - root_z)
    p[name] = rot


def _offstage(f, i, spot, t_in, root_z):
    """the base of dead i while it is not on stage: out of the robe and down (f 0-10), under the floor
    to its spot (10-22); after t_in back under her (12 f) and up into the robe (10 f)"""
    yc = MORTS[i][1]
    go = EASE(CL((f - 10) / 12.0)) * (1 - EASE(CL((f - t_in) / 12.0)))
    down = EASE(CL(f / 10.0)) * (1 - EASE(CL((f - t_in - 12) / 10.0)))
    return spot[0] * go, yc + (spot[1] - yc) * go, MORT_Z + root_z + (DEEP - MORT_Z - root_z) * down


A3_SPOTS = [(0.10, -1.05), (-0.12, -1.75), (0.06, -2.45)]       # a line straight ahead of her
A3_UP = (34, 45, 56)
A3_DOWN = (84, 88, 92)


def attack3(f):                                 # 126 f: the raising of the dead
    g = EASE(CL(f / 22))                                            # the claw reaches for the ground
    rel = EASE(CL((f - 100) / 24))
    hold = g * (1 - rel)
    beats = [EASE(CL((f - t + 4) / 8.0)) for t in A3_UP]            # three pulls of the hand, one per dead
    lift = sum(beats) / 3.0
    jerk = sum(S(math.pi * CL((f - t + 4) / 10.0)) for t in A3_UP)
    fist = EASE(CL((f - 80) / 6))                                   # she closes her fist: down they go
    rz = 0.02 - 0.05 * hold + 0.07 * lift * hold
    lean = 18 * hold - 14 * lift * hold + 8 * fist * hold
    p = {'root_loc': (0, 0, rz),
         'spine': (lean, 0, 5 * hold),
         'chest': (0.4 * lean, 0, 7 * hold),
         'head': (12 * hold - 20 * lift * hold + 14 * fist * hold, 0, -10 * hold),
         'jaw': (22 * lift * hold * (1 - fist) + 8 * jerk * hold, 0, 0),
         'arm.L': ((-58 - 62 * lift + 56 * fist - 12 * jerk) * hold - 6 * (1 - hold), -14 * hold - 10 * (1 - hold), 0),
         'fore.L': ((-24 - 30 * lift + 34 * fist) * hold - 14 * (1 - hold), 0, 0),
         'hand.L': ((34 - 60 * lift + 70 * fist) * hold - 10 * (1 - hold), 0, 0),
         'arm.R': (-8 - 1.2 * lean, 8 + 10 * hold, 0), 'fore.R': (-10, 0, 0),
         'scythe': (-0.2 * lean, 0, 6 * jerk * hold)}
    _cloth(p, f / 42, 1.0 + 0.8 * hold + 0.5 * jerk, trail=0, flare=6 * hold + 6 * jerk * hold)
    _skulls(p, f / 42, 1.0 + 0.6 * jerk)
    _aura(p, f / 42, 1.0 + hold, spread=0.16 * hold)
    for i, spot in enumerate(A3_SPOTS):
        up, dn = A3_UP[i], A3_DOWN[i]
        if f < 22 or f > 102:
            x, y, z = _offstage(f, i, spot, 102, rz)
            _mort_put(p, i, x, y, z, (0, 0, 0), rz)
            continue
        r = EASE(CL((f - up) / 8.0))                                # it bursts out to the waist
        over = 0.10 * S(math.pi * CL((f - up) / 14.0))
        rake = EASE(CL((f - up - 9) / 8.0))                         # and claws forward
        d = EASE(CL((f - dn) / 10.0))                               # dragged back down, arms last
        z = DEEP + (-0.03 - DEEP) * r * (1 - d) + over * (1 - d)
        wob = S(TAU * f / 18 + i) * r * (1 - d)
        name = MORTS[i][0]
        _mort_put(p, i, spot[0], spot[1], z, (-20 * r * (1 - rake) + 36 * rake * (1 - d), 4 * wob, 9 * wob), rz)
        arm = (-165 * r * (1 - rake) - 78 * rake) * (1 - d) - 172 * d + 9 * S(TAU * f / 6 + i) * rake * (1 - d)
        p[name + '.arm.L'] = (arm + 14 * wob, -16 * r * (1 - d), 0)
        p[name + '.arm.R'] = (arm - 14 * wob, 16 * r * (1 - d), 0)
        p[name + '.head'] = (-26 * r * (1 - rake) + 12 * rake - 30 * d, 0, 12 * wob)
    return p


CLIPS['Attack3'] = (126, attack3)
MOB['hits']['Attack3'] = dict(win=(36, 76), shape='line', w=8, range=29, weapon=['hand.L'],
                              note='les morts jaillissent en ligne et griffent')


S2_FAN = (-55.0, 0.0, 55.0)                     # where each dead is pulled out, degrees from straight ahead
S2_LAND = (-38.0, 0.0, 38.0)                    # and where it is thrown down
S2_IN = 192


def _polar(deg, r):
    a = math.radians(deg)
    return r * S(a), -r * C(a)


def special2(f):                                # 216 f: the puppets
    up = EASE(CL(f / 26))                                           # the claw goes up over her head
    orb = EASE(CL((f - 70) / 60.0))                                 # one turn around her
    spin = S(math.pi * CL((f - 70) / 60.0))                         # how fast they are going round
    hoist = EASE(CL((f - 130) / 16.0))                              # hauled higher, drawn in
    slam = CL((f - 150) / 8.0) ** 2                                 # thrown down: slow, then all at once
    hitw = EASE(CL((f - 150) / 8.0))
    rel = EASE(CL((f - 184) / 30.0))
    hold = up * (1 - rel)
    th = TAU * orb
    arch = hoist * (1 - hitw)
    rz = 0.02 + 0.20 * hold * (1 - hitw) + 0.06 * arch - 0.03 * hitw * (1 - rel)
    p = {'root_loc': (0, 0, rz),
         'spine': (-6 * hold - 8 * arch + 18 * hitw * (1 - rel), 0, 9 * spin * S(th - 0.5)),
         'chest': (-4 * hold - 6 * arch + 9 * hitw * (1 - rel), 0, 7 * spin * S(th - 0.2)),
         'head': (-14 * hold - 14 * arch + 12 * hitw * (1 - rel), 0, 26 * spin * S(th)),
         'jaw': (10 * hold + 26 * arch + 10 * hitw * (1 - rel), 0, 0),
         'arm.L': ((-158 - 16 * arch + 12 * spin * S(th)) * hold * (1 - hitw) - 52 * hitw * (1 - rel) - 6 * rel,
                   (-12 + 14 * spin * C(th)) * hold - 10 * rel, 0),
         'fore.L': (-10 * hold * (1 - hitw) - 12 * hitw * (1 - rel) - 14 * rel, 0, 0),
         'hand.L': ((-30 + 16 * spin * S(th + 1.0)) * hold * (1 - hitw) + 60 * hitw * (1 - rel) - 10 * rel, 0, 0),
         'arm.R': (-8 + 10 * arch, 8 + 34 * hold * (1 - hitw) + 6 * hitw * (1 - rel), 0), 'fore.R': (-10 - 10 * hold, 0, 0),
         'scythe': (4 * hold, -16 * hold * (1 - hitw), 0)}
    amp = 1.0 + 0.8 * hold + 1.2 * spin
    _cloth(p, f / 36, amp, trail=0, flare=10 * hold + 14 * spin + 16 * hitw * (1 - rel))
    _skulls(p, f / 36, amp)
    for name, x, y in SKULLS:                                       # her belt's skulls are flung out by it too
        M.add(p, name, (-22 * spin if y < 0 else 22 * spin if y > 0.1 else 0, -22 * spin if x > 0 else 22 * spin, 0))
    _aura(p, f / 36, amp, spread=-0.12 * hold, turn=360 * orb)
    p['halo'] = (0, 360 * orb + p['halo'][1], 0)                    # her halo turns once with them
    for i in range(3):
        name = MORTS[i][0]
        spot = _polar(S2_FAN[i], 1.15)
        if f < 22 or f > S2_IN:
            x, y, z = _offstage(f, i, spot, S2_IN, rz)
            _mort_put(p, i, x, y, z, (0, 0, 360 if f > S2_IN else 0), rz)
            continue
        pull = EASE(CL((f - 30 - 5 * i) / 26.0))                    # torn out of the ground by the skull
        sway = S(TAU * f / 40 + 1.9 * i)
        deg = S2_FAN[i] + 360 * orb
        r = 1.15 + 0.22 * spin - 0.15 * hoist
        z = DEEP + (1.12 - DEEP) * pull + 0.06 * sway * pull + 0.42 * hoist
        x, y = _polar(deg, r)
        tilt = -30 * spin + 7 * sway * pull - 16 * hoist
        face = deg
        lx, ly = _polar(S2_LAND[i], 1.75)                           # the slam
        x, y, z = x + (lx - x) * slam, y + (ly - y) * slam, z + (0.075 - z) * slam
        bounce = 0.05 * S(math.pi * CL((f - 158) / 10.0))
        gone = EASE(CL((f - 174) / 12.0))                           # the ground takes them back
        z = z + bounce + (DEEP - 0.075) * gone
        flat = hitw * (1 - EASE(CL((f - 186) / 6.0)))               # they straighten once they are under
        face = face + (360 + S2_LAND[i] - face) * hitw
        _mort_put(p, i, x, y, z, (tilt * (1 - hitw) + 90 * flat, 0, face), rz)
        limp = pull * (1 - hitw)
        p[name + '.head'] = (30 * limp - 46 * hoist * (1 - hitw) + 12 * sway * limp - 20 * flat, 0, 14 * sway * limp)
        fl = 55 * spin + 10 * hoist
        p[name + '.arm.L'] = (10 * sway * limp, -fl * limp - 150 * flat, 0)      # flat on the ground: splayed
        p[name + '.arm.R'] = (-10 * sway * limp, fl * limp + 125 * flat, 0)
    return p


CLIPS['Special2'] = (216, special2)
MOB['hits']['Special2'] = dict(win=(156, 166), shape='cone', deg=110, range=26,
                               weapon=['mort.1', 'mort.2', 'mort.3'],
                               note='les pantins écrasés en éventail')


# ---------------- death: a scream, the skulls scatter, the empty robe settles, the skull rolls out ----------------

def _mix(p, q, k):
    """blend pose p toward pose q by k (bones missing on one side count as rest)"""
    out = {}
    for name in set(p) | set(q):
        a = p.get(name, (0.0, 0.0, 0.0))
        b = q.get(name, (0.0, 0.0, 0.0))
        out[name] = tuple(x + (y - x) * k for x, y in zip(a, b))
    return out


def _freeze(f):
    return EASE(CL(f / 10)) * (1 - EASE(CL((f - 56) / 20)))


def _collapse(f):
    return EASE(CL((f - 58) / 70))


def _root_z(f):
    return 0.02 - 0.52 * _collapse(f)


def _root_turn(f):
    return 540 * EASE(CL((f - 52) / 84))                            # a whirl of cloth, a turn and a half


def _to_local(wx, wy, deg):
    """a world offset seen from a frame turned by deg about z"""
    a = math.radians(deg)
    return wx * C(a) + wy * S(a), -wx * S(a) + wy * C(a)


def death(f):                                   # 230 f = 3,8 s
    fr, c = _freeze(f), _collapse(f)
    still = 1 - EASE(CL((f - 120) / 40))
    shiver = S(TAU * f / 4) * fr
    turn = _root_turn(f)
    rz = _root_z(f)
    hunch = EASE(CL(f / 12)) * (1 - c)
    p = {'root': (0, 0, turn),
         'root_loc': (0, 0, rz),
         'pelvis': (0, 0, 3 * shiver),
         'spine': (16 * hunch, 0, 2 * shiver),
         'spine_loc': (0, 0, -0.20 * c),
         'chest': (10 * hunch, 0, -3 * shiver),
         'head': (12 * hunch, 0, 5 * shiver),
         'jaw': (14 * fr * abs(S(TAU * f / 6)), 0, 0),
         'arm.L': (-30 * hunch, -12 - 28 * c, 0), 'fore.L': (-40 * hunch, 0, 0),
         'hand.L': (-30 * hunch + 8 * shiver, 0, 0),
         'arm.R': (-20 * hunch, 10 + 30 * c, 0), 'fore.R': (-20 * hunch, 0, 0),
         'scythe': (0, -132 * c, 6 * shiver)}
    _cloth(p, f / 46, (1.0 + 1.2 * fr) * still, trail=0, flare=74 * c + 20 * S(math.pi * c))
    p['hoodtip'] = (30 * c, 0, -30 * S(math.pi * c))                # the empty point flops onto the pile
    # the cape sinks with her and spreads out behind the pile, its train laid flat on the floor
    for bone, end in (('cape.1', 46), ('cape.2', 36), ('train.1', -78), ('train.2', 2), ('train.3', 3)):
        q = p[bone]
        p[bone] = (q[0] * (1 - c) + end * c, q[1] * (1 - c), q[2] * (1 - c))
    # the four skulls snap off the belt one after the other, fall and stay where they land
    for i, (name, x, y) in enumerate(SKULLS):
        t0 = 22 + 9 * i
        u = CL((f - t0) / 33.0)
        T = 0.55
        t = u * T
        r0 = math.hypot(x, y)
        r1 = 1.15 + 0.12 * i
        z0 = 0.83 + _root_z(t0)
        zl = 0.20
        vz = (zl - z0 + 4.9 * T * T) / T
        zw = z0 + vz * t - 4.9 * t * t
        # where it is in the world (it left at the turn t0), seen from the turning body
        a0 = math.atan2(y, x) + math.radians(_root_turn(t0))
        rr = r0 + (r1 - r0) * u
        wx, wy = rr * C(a0), rr * S(a0)
        lx, ly = _to_local(wx, wy, turn)
        p[name + '_loc'] = ((lx - x) * (u > 0), (ly - y) * (u > 0), zw - (0.83 + rz))
        p[name] = (360 * u, 0, (90 + 60 * i) * u + (_root_turn(t0) - turn) * (u > 0))
    p['scythe_loc'] = (0, 0, 0.16 * S(math.pi * c))                 # the fist loosens: the long shaft slips up through it
    # her aura goes out: the ring of flames stops, each flame topples outward and lies where it fell
    p['aura'] = (0, 0, p['aura'][2] * still)
    p['aura_loc'] = (0, 0, -(rz - 0.02))
    for i, (name, ang) in enumerate(AURA):
        k = EASE(CL((f - 66 - 7 * i) / 32.0)) ** 2
        k = k - 0.06 * S(math.pi * CL((f - 98 - 7 * i) / 12.0))     # one small bounce
        q, ql = p[name], p[name + '_loc']
        p[name] = (q[0] * (1 - k) + 90 * k, q[1] * (1 - k), q[2] * (1 - k) + (math.degrees(ang) + 90) * EASE(CL(f / 60)))
        on_train = 0.11 if 0.5 < ang < 2.6 else 0.0                 # the two behind her land on the train
        p[name + '_loc'] = (ql[0] * (1 - k), ql[1] * (1 - k), ql[2] * (1 - k) + on_train * k)
    # the halo comes loose, falls on its back and lies round the pile
    hk = EASE(CL((f - 92) / 44.0)) ** 2
    hb = 1 - 0.05 * S(math.pi * CL((f - 136) / 12.0))
    p['halo'] = (-88 * hk * hb, p['halo'][1] * still, 0)
    p['halo_loc'] = (0, 0.10 * hk, -0.56 * hk)
    # the three dead she held are let go: the robe drops away from them, they tip out of it face down,
    # one ahead, one to each side, and lie round the pile
    for i, (name, yc) in enumerate(MORTS):
        k = EASE(CL((f - 66 - 10 * i) / 34.0)) ** 2
        kb = k - 0.05 * S(math.pi * CL((f - 100 - 10 * i) / 10.0))
        heading = (12, 96, -104)[i]
        out = ((0.0, -0.30), (0.26, 0.0), (-0.26, -0.04))[i]
        p[name] = (90 * kb, 0, heading * k + 3 * shiver)
        p[name + '_loc'] = (out[0] * k, out[1] * k, 0.52 * c - (MORT_Z + 0.02 - 0.078) * k)
        p[name + '.head'] = (12 * (1 - k) - 24 * k + 10 * shiver, 0, (30, -40, 24)[i] * k)
        p[name + '.arm.L'] = (0, (-150, -40, -110)[i] * k, 0)       # lying flat, the arms can only splay
        p[name + '.arm.R'] = (0, (100, 160, 30)[i] * k, 0)
    # the skull leaves the empty hood and rolls away in front; then the empty hood folds onto the pile
    u = CL((f - 152) / 52.0)
    h = 78 * EASE(CL((f - 176) / 34))
    p['head'] = (p['head'][0] + h, p['head'][1], p['head'][2])
    if u > 0:
        q = 1 - (1 - u) ** 2
        zw = 0.13 + 0.68 * (1 - u) ** 2 + 0.06 * S(math.pi * CL((u - 0.55) / 0.25)) * (u > 0.55)
        head_z = 1.47 + rz - 0.20 * c
        wx, wy = _to_local(0.06 * q, -1.05 * q, turn)               # the roll, in the turned body's axes
        wz = zw - head_z
        r = (0.0, -0.06, 0.09)                                      # skull pivot from the head pivot
        v = (r[0] + wx, r[1] + wy, r[2] + wz)
        a = math.radians(-p['head'][0])                             # undo the head's own nod
        v = (v[0], v[1] * C(a) - v[2] * S(a), v[1] * S(a) + v[2] * C(a))
        p['skull_loc'] = (v[0] - r[0], v[1] - r[1], v[2] - r[2])
        p['skull'] = (360 * q - p['head'][0], 0, -18 * q)
        p['jaw'] = (24 * S(math.pi * CL(u / 0.8)), 0, 0)
    return p


# ---------------- arrival: it shoots in from far behind, brakes hard, the robe overtakes it ----------------

def spawn(f):                                   # 190 f
    u = CL(f / 66)
    come = 1 - (1 - u) ** 3                                         # fast, then braking
    brake = S(math.pi * CL((f - 46) / 40))                          # leans back, the cloth swings past
    dive = 1 - EASE(CL((f - 40) / 20))
    tw = EASE(CL((f - 86) / 50))                                    # the scythe twirls twice overhead
    hold = EASE(CL((f - 80) / 12)) * (1 - EASE(CL((f - 140) / 16)))
    cry = EASE(CL((f - 140) / 5)) * (1 - EASE(CL((f - 152) / 12)))
    look = 30 * _snap(f, 92, 108, 4) - 30 * _snap(f, 112, 128, 4)
    p = {'root_loc': (0, 6.0 * (1 - come), 0.02 + 0.12 * dive * (1 - brake) + 0.06 * hold),
         'pelvis': (34 * dive - 22 * brake, 0, 0),
         'spine': (8 * dive - 8 * brake, 0, 0),
         'chest': (4 * dive, 0, 0),
         'head': (-30 * dive + 10 * brake - 20 * cry, 0, look),
         'jaw': (30 * cry, 0, 0),
         'arm.R': (55 * dive * (1 - hold) - 110 * hold, 14 * dive + 10, 0),
         'fore.R': (-20 * dive - 20 * hold, 0, 0),
         'scythe': (-135 * dive * (1 - hold), 0, 720 * tw),
         'arm.L': (40 * dive - 20 * hold, -16 - 20 * brake, 0), 'fore.L': (-10 - 30 * hold, 0, 0),
         'hand.L': (20 * dive - 20 * hold, 0, 0)}
    _cloth(p, f / 38, 1.0 + 1.4 * dive + brake, trail=38 * dive - 30 * brake)
    _skulls(p, f / 38, 1.0 + brake, trail=40 * dive - 34 * brake)
    return _mix(p, idle(0), EASE(CL((f - 158) / 32)))


CLIPS.update({'Death': (230, death), 'Spawn': (190, spawn)})
MOB['shout'] = {'Special': 102, 'Spawn': 142, 'Special2': 148}
