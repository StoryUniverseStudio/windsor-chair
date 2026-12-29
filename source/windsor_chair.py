"""Where every piece of the chair goes. Imported by build.py. Sizes are in metres."""
import math, random
from mathutils import Matrix, Vector
NAME = 'Windsor chair'
from live import Live, control, frame, least, number


from mathutils import Euler
from live import Live, control, frame, number, words


X, Y, Z = (1, 0, 0), (0, 1, 0), (0, 0, 1)
def worked(value, *parts): return Live(value, ''.join(p if isinstance(p, str) else words(p) for p in parts)) if any(isinstance(p, Live) for p in parts) else value   # a sum that also works as a driver
def between(a, b):   # where a turned piece goes so that it runs from a to b, and how long it has to be
    d = [q - p for p, q in zip(a, b)]; n = [number(v) for v in d]; flat = worked(math.hypot(n[0], n[1]), 'sqrt(pow(', d[0], ',2)+', 'pow(', d[1], ',2))'); size = worked(math.dist(n, (0, 0, 0)), 'sqrt(pow(', d[0], ',2)+', 'pow(', d[1], ',2)+', 'pow(', d[2], ',2))')
    place = frame(X, Y, a); place.turns = (0., worked(math.atan2(number(flat), n[2]), 'atan2(', flat, ',', d[2], ')'), worked(math.atan2(n[1], n[0]), 'atan2(', d[1], ',', d[0], ')')); place.matrix = Matrix.Translation([number(v) for v in a]) @ Euler([number(v) for v in place.turns]).to_matrix().to_4x4(); return place, size


SEAT = control('Seat height', 'S', .438, .30, .75, tip='The top of the seat at its edge'); BACK = control('Back height', 'B', .512, .30, .85, tip='From the seat to the top of the bow'); WIDE = control('Seat width', 'W', .43, .34, .60); PAINT = 'Green paint'
DEEP, THICK, HOLLOW = .41, .046, .019   # the seat, front to back, its thickness, and how far it is scooped out
SPINDLES = 9
BOW = .0185              # how thick the bent bow is
LEAN = .372              # how far the back slopes, for each metre it rises
FEET = {'front left': (-1, -.225), 'front right': (1, -.225), 'back left': (-1, .222), 'back right': (1, .222)}   # which side, and how far forward or back each foot stands
MATERIALS = {'paint-worn/Worn paint': [PAINT, PAINT + ' end grain']}
GROUPS = {'turned-part/Turned part': ['Turned part'], 'chair-seat/Chair seat': ['Chair seat']}
OUTLINES = {'turned-part/Turned part': ['Bamboo leg', 'Bamboo spindle', 'Bamboo stretcher', 'Plain rod']}
MOVING = []


def edge(x, inside):   # how far back the seat reaches, x across from its middle. 1 is the very edge
    w, d = .5, DEEP / 2; best = None
    for i in range(1, 900):   # follows the outline in chair_seat.py
        a = math.pi / 2 * i / 900; c, s = math.cos(a), math.sin(a); t = min(max((s - .5) / -1.2, 0), 1); n = 2.35 + t * t * (3 - 2 * t); r = ((c / w) ** n + (s / d) ** n) ** (-1 / n) * inside; px, py = r * c, r * s; px *= 1 - .08 * py / d
        if best is None or abs(px - abs(x)) < best[0]: best = (abs(px - abs(x)), py)
    return best[1]


FOOT_X, FOOT_Y = .378, .074   # where the bow goes into the seat. The first is a share of the width
def on_back(x, up): return (x, FOOT_Y + up * LEAN, SEAT + up)
def bow_line():
    x = lambda k: WIDE * k; h = BACK - BOW / 2; p = lambda k, up: on_back(x(k), up)
    left = [(p(-FOOT_X, -.034), p(-FOOT_X + .02, -.08), p(-FOOT_X - .035, h * .16)), (p(-.470, h * .50), p(-.470, h * .30), p(-.470, h * .77)), (p(0., h), p(-.285, h), p(.285, h))]
    return left + [tuple((a[0] * -1, a[1], a[2]) for a in (c, r, l)) for c, l, r in (left[1], left[0])]
CURVES = {'Bow line': bow_line()}


def bow_height(k):   # how high the bow is at x, as a share of its full height
    P = [[(number(v[0]) / number(WIDE), (number(v[2]) - number(SEAT)) / (number(BACK) - BOW / 2)) for v in p] for p in CURVES['Bow line'][:3]]; best = None
    for (a, _, b), (d, c, _) in zip(P, P[1:]):
        for i in range(400):
            t = i / 400; u = 1 - t; x, z = (u ** 3 * a[j] + 3 * u * u * t * b[j] + 3 * u * t * t * c[j] + t ** 3 * d[j] for j in (0, 1))
            if z > .55 and (best is None or abs(x + abs(k)) < best[0]): best = (abs(x + abs(k)), z)
    return best[1]


def own_groups(): return (level_feet(),)
def level_feet():
    """Level feet: cuts the slanted legs off flat, where they meet the floor."""
    import bpy
    g = bpy.data.node_groups.new('Level feet', 'GeometryNodeTree'); g.is_modifier = True; I = g.interface; N, L = g.nodes.new, g.links.new
    I.new_socket('Geometry', in_out='OUTPUT', socket_type='NodeSocketGeometry'); I.new_socket('Geometry', in_out='INPUT', socket_type='NodeSocketGeometry'); I.new_socket('Assembly', in_out='INPUT', socket_type='NodeSocketObject')
    i = N('NodeGroupInput').outputs; o = N('GeometryNodeObjectInfo'); o.transform_space = 'RELATIVE'; L(i['Assembly'], o.inputs['Object']); inv = N('FunctionNodeInvertMatrix'); L(o.outputs['Transform'], inv.inputs[0]); a = N('FunctionNodeTransformPoint'); L(N('GeometryNodeInputPosition').outputs[0], a.inputs[0]); L(inv.outputs[0], a.inputs[1]); s = N('ShaderNodeSeparateXYZ'); L(a.outputs[0], s.inputs[0])
    m = N('ShaderNodeMath'); m.operation = 'MAXIMUM'; L(s.outputs[2], m.inputs[0]); m.inputs[1].default_value = 0.; c = N('ShaderNodeCombineXYZ'); L(s.outputs[0], c.inputs[0]); L(s.outputs[1], c.inputs[1]); L(m.outputs[0], c.inputs[2]); b = N('FunctionNodeTransformPoint'); L(c.outputs[0], b.inputs[0]); L(o.outputs['Transform'], b.inputs[1]); p = N('GeometryNodeSetPosition'); L(i['Geometry'], p.inputs['Geometry']); L(b.outputs[0], p.inputs['Position']); L(p.outputs[0], N('NodeGroupOutput').inputs[0]); return g


def turned(name, outline, a, b, seed, width=0., **k):
    at, size = between(a, b); return dict(name=name, group='Turned part', set=dict(dict(Outline=('object', outline), Length=size, Width=width, Seed=seed, Edge_wear=.6), **k), mat={'Sides': PAINT, 'Ends': PAINT + ' end grain'}, at=at)


def real(p): return (WIDE * p[0], p[1], p[2])


def pieces():
    out = [dict(name='seat', group='Chair seat', set=dict(Width=WIDE, Depth=DEEP, Thickness=THICK, Hollow=HOLLOW, Seed=1, Sitting_wear=.6), mat={'Wood': PAINT, 'End grain': PAINT + ' end grain'}, at=frame(X, Y, (0, 0, SEAT)))]; legs = {}
    for i, (n, (side, y)) in enumerate(FEET.items()):
        def on_leg(t, side=side, y=y):   # a point on the leg, from the foot to the top. The first number is a share of the width
            a, b = (side * (.485 if y < 0 else .455), y, -.006), (side * (.300 if y < 0 else .270), -.125 if y < 0 else .112, .021 - THICK); return (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, SEAT * t + (a[2] + (b[2] - a[2]) * t))
        legs[n] = on_leg(.41); out.append(turned(f'{n} leg', 'Bamboo leg', real(on_leg(0.)), real(on_leg(1.)), i + 1, .037)); out[-1]['then'] = [('Level feet', dict(Assembly='ASSEMBLY'))]
    middle = {}
    for i, side in enumerate(('left', 'right')): a, b = legs[f'front {side}'], legs[f'back {side}']; middle[side] = real(((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, a[2])); out.append(turned(f'{side} stretcher', 'Bamboo stretcher', real(a), real(b), i + 11, .0285))
    out.append(turned('middle stretcher', 'Bamboo stretcher', middle['left'], middle['right'], 13, .0285))
    out.append(dict(name='bow', group='Turned part', set=dict(Outline=('object', 'Plain rod'), Path=('object', 'Bow line'), Width=BOW, Seed=21, Edge_wear=.7, Unevenness=.5, Out_of_round=1.), mat={'Sides': PAINT, 'Ends': PAINT + ' end grain'}, at=frame(X, Y, (0, 0, 0))))
    for i in range(SPINDLES): k = (i - (SPINDLES - 1) / 2) / ((SPINDLES - 1) / 2); low, high = k * .325, k * .378; out.append(turned(f'spindle {i + 1}', 'Bamboo spindle', (WIDE * low, edge(low, .915), SEAT - .020), on_back(WIDE * high, (BACK - BOW / 2) * bow_height(high) + .003), i + 31, .0145, Unevenness=.4))
    return out
