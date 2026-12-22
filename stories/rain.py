import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'engine'))
from common3 import *
from common3 import _fn, _char, _tag, _dot, _star, _heart, _big
from rain_script import SCRIPT
NAME = 'rain'
CAPS = [l for l, _ in SCRIPT]
HOT = {"rains", "crazy", "house", "popcorn", "head!", "jelly", "beans.", "mayor", "spaghetti!", "tiny", "cloud", "window.",
       "magic", "wand!", "baby", "penguin!", "first", "winter!", "snow.", "snacks!", "wand", "wished!", "together,", "real", "snow!", "whole",
       "town", "snow", "day!", "wave", "hi!", "YOU", "rain?"}
DUR = durations(NAME, 11, [3.4, 2.8, 3.4, 3.0, 2.8, 3.2, 3.4, 3.2, 3.2, 3.2, 3.4])
START = list(np.cumsum([0]+DUR[:-1]))
HERO = dict(shirt=(250,160,60), hat='beanie', hatcol=(80,170,240), hair=(110,60,35))
NEIGH = dict(shirt=(150,120,230), hat=None, hair=(40,35,45))
MAYOR = dict(shirt=(70,70,110), pants=(50,50,80), hat=None, hair=(200,200,210))
TOWN = [dict(shirt=(120,200,120), hat='beanie', hatcol=(250,200,60), hair=(235,200,90)),
        dict(shirt=(240,110,130), hat=None, hair=(180,80,50)),
        dict(shirt=(90,170,230), hat='cap', hatcol=(250,250,250), hair=(60,40,30)),
        dict(shirt=(250,220,90), hat=None, hair=(200,200,210)),
        dict(shirt=(150,120,230), hat='beanie', hatcol=(240,120,170), hair=(40,35,45))]
WALLS = [(250,190,190), (250,230,160), (190,240,200), (230,200,250), (250,210,170), (170,210,250)]
ROOFS = [(200,90,90), (220,150,70), (80,160,110), (150,100,200), (210,120,80), (80,110,200)]
BEANS = [(255,90,110), (255,200,60), (120,220,110), (110,170,255), (200,120,255), (255,150,60)]

_bush = _fn(draw_bush2); _stree = _fn(draw_sumtree)
def _house(d, x, y, k, **kw): draw_house(d, x, y, k, **kw)
def _lamp(d, x, y, k): draw_lamp(d, x, y, k)

# ---------- falling things ----------
def draw_popcorn(d, x, y, U, a=0.0):
    lw = max(1, int(U*0.03))
    for k in range(4):
        ang = a+k*1.7; px = x+math.cos(ang)*0.09*U; py = y+math.sin(ang)*0.07*U; r = 0.11*U
        d.ellipse([px-r-lw, py-r-lw, px+r+lw, py+r+lw], fill=OL); d.ellipse([px-r, py-r, px+r, py+r], fill=(255,252,236))
    d.ellipse([x-0.06*U, y+0.02*U, x+0.06*U, y+0.1*U], fill=(250,206,90))
def draw_bean(d, x, y, U, col=(255,90,110), a=0.0):
    lw = max(1, int(U*0.03)); w = 0.2*U; h = 0.12*U
    pts = [(x+math.cos(a)*w*math.cos(q)-math.sin(a)*h*math.sin(q), y+math.sin(a)*w*math.cos(q)+math.cos(a)*h*math.sin(q)) for q in np.linspace(0, 2*math.pi, 14)]
    d.polygon(pts, fill=col, outline=OL); d.ellipse([x-0.06*U, y-0.07*U, x+0.0*U, y-0.03*U], fill=(255,255,255))
def draw_noodle(d, x, y, U, a=0.0):
    lw = max(2, int(U*0.06))
    pts = [(x+(-0.4+j*0.1)*U, y+math.sin(j*1.3+a)*0.12*U) for j in range(9)]
    d.line(pts, fill=OL, width=lw+3); d.line(pts, fill=(250,214,120), width=lw)
    d.ellipse([x-0.12*U, y-0.1*U, x+0.12*U, y+0.1*U], fill=(220,60,50), outline=OL)
def draw_donut(d, x, y, U, a=0.0):
    r = 0.22*U; lw = max(1, int(U*0.03))
    d.ellipse([x-r-lw, y-r-lw, x+r+lw, y+r+lw], fill=OL); d.ellipse([x-r, y-r, x+r, y+r], fill=(220,160,90))
    d.ellipse([x-r*0.85, y-r*0.9, x+r*0.85, y+r*0.6], fill=(255,140,190))
    d.ellipse([x-r*0.32, y-r*0.32, x+r*0.32, y+r*0.32], fill=OL); d.ellipse([x-r*0.25, y-r*0.25, x+r*0.25, y+r*0.25], fill=(170,220,255))
    for k in range(5):
        q = a+k*1.25; d.line([x+math.cos(q)*r*0.6, y+math.sin(q)*r*0.5, x+math.cos(q)*r*0.6+0.04*U, y+math.sin(q)*r*0.5], fill=BEANS[k], width=max(2, lw+1))
def draw_pizza(d, x, y, U, a=0.0):
    pts = [(x+math.cos(a+q)*0.28*U, y+math.sin(a+q)*0.28*U) for q in (0, 2.3, 4.0)]
    d.polygon(pts, fill=(250,210,100), outline=OL)
    for k in range(2):
        cx = (pts[0][0]+pts[1][0]+pts[2][0])/3+(k-0.5)*0.08*U; cy = (pts[0][1]+pts[1][1]+pts[2][1])/3+(k-0.5)*0.05*U
        d.ellipse([cx-0.04*U, cy-0.04*U, cx+0.04*U, cy+0.04*U], fill=(210,60,50))
def draw_flake(d, x, y, U, a=0.0):
    lw = max(2, int(U*0.04))
    for k in range(3):
        q = a+k*math.pi/3
        d.line([x-math.cos(q)*0.2*U, y-math.sin(q)*0.2*U, x+math.cos(q)*0.2*U, y+math.sin(q)*0.2*U], fill=(255,255,255), width=lw)
    d.ellipse([x-0.05*U, y-0.05*U, x+0.05*U, y+0.05*U], fill=(220,240,255))
ITEMS = dict(pop=_fn(draw_popcorn), bean=_fn(draw_bean), noodle=_fn(draw_noodle), donut=_fn(draw_donut), pizza=_fn(draw_pizza), flake=_fn(draw_flake))

def fall(S, t, kind, n=40, x0=-8, x1=8, z0=-4, z1=4, top=11, speed=2.6, s=1.0, seed=3):
    rng = np.random.default_rng(seed); kinds = kind if isinstance(kind, (list, tuple)) else [kind]
    for i in range(n):
        x = rng.uniform(x0, x1)+0.3*math.sin(t*1.5+i); z = rng.uniform(z0, z1); ph = rng.uniform(0, top)
        y = top-((t*speed*rng.uniform(0.8, 1.2)+ph) % top); kd = kinds[i % len(kinds)]
        kw = dict(a=t*3+i)
        if kd == 'bean': kw['col'] = BEANS[i % len(BEANS)]
        S.add((x, y, z), ITEMS[kd], s=s, **kw)
def pile(S, kind, cx, cz, w=3.0, n=16, s=1.0, seed=5, y0=0.08):
    rng = np.random.default_rng(seed); kinds = kind if isinstance(kind, (list, tuple)) else [kind]
    for i in range(n):
        kd = kinds[i % len(kinds)]; kw = dict(a=i*1.3)
        if kd == 'bean': kw['col'] = BEANS[i % len(BEANS)]
        S.add((cx+rng.uniform(-w, w)*0.5, y0+rng.uniform(0, 0.15), cz+rng.uniform(-0.6, 0.6)), ITEMS[kd], s=s, **kw)

# ---------- cloud, penguin, top hat ----------
def draw_cloud(d, x, y, U, dark=False):
    lw = max(3, int(U*0.05)); c = (236,240,255) if not dark else (190,196,230)
    blobs = ((0, 0, 1.6, 0.6), (-0.9, -0.3, 0.8, 0.6), (0.2, -0.6, 0.9, 0.75), (1.0, -0.25, 0.7, 0.55))
    for ox, oy, rx, ry in blobs: d.ellipse([x+(ox-rx)*U-lw, y+(oy-ry)*U-lw, x+(ox+rx)*U+lw, y+(oy+ry)*U+lw], fill=OL)
    for ox, oy, rx, ry in blobs: d.ellipse([x+(ox-rx)*U, y+(oy-ry)*U, x+(ox+rx)*U, y+(oy+ry)*U], fill=c)
    d.ellipse([x-1.4*U, y+0.05*U, x+1.4*U, y+0.55*U], fill=shd(c, 0.92))
_cloud = _fn(draw_cloud)

def draw_penguin(d, x, y, U, t=0.0, mood='happy', wand=0.0, sil=False, arm='wave', glow=1.0):
    """Tiny penguin standing at (x,y) feet. wand: angle swing amount."""
    lw = max(3, int(U*0.06)); body = (40,44,70) if not sil else (24,24,44); belly = (250,250,255) if not sil else (24,24,44)
    bob = abs(math.sin(t*5))*0.06*U; y = y-bob
    for sg in (-1, 1): ell(d, x+sg*0.28*U-0.22*U, y-0.12*U, x+sg*0.28*U+0.22*U, y+0.06*U, (255,170,60) if not sil else body, max(2, lw-1))
    ell(d, x-0.75*U, y-1.9*U, x+0.75*U, y, body, lw)
    d.ellipse([x-0.52*U, y-1.45*U, x+0.52*U, y-0.12*U], fill=belly)
    # scarf
    if not sil:
        rr(d, x-0.62*U, y-1.55*U, x+0.62*U, y-1.3*U, 0.1*U, (240,80,110), max(2, lw-1), shade=False, gloss=False)
        rr(d, x+0.2*U, y-1.4*U, x+0.48*U, y-0.85*U, 0.08*U, (240,80,110), max(2, lw-1), shade=False, gloss=False)
    # head
    hx, hy = x, y-2.25*U
    ell(d, hx-0.68*U, hy-0.62*U, hx+0.68*U, hy+0.58*U, body, lw)
    if not sil:
        d.ellipse([hx-0.5*U, hy-0.32*U, hx-0.02*U, hy+0.42*U], fill=belly); d.ellipse([hx+0.02*U, hy-0.32*U, hx+0.5*U, hy+0.42*U], fill=belly)
        for sg in (-1, 1):
            cx = hx+sg*0.24*U; cy = hy+0.02*U
            if mood == 'sad':
                d.ellipse([cx-0.1*U, cy-0.06*U, cx+0.1*U, cy+0.16*U], fill=K)
                d.line([cx-0.16*U, cy-0.2*U-sg*0.06*U, cx+0.16*U, cy-0.2*U+sg*0.06*U], fill=K, width=max(2, lw-1))
                q = (t*1.2+(0.5 if sg > 0 else 0)) % 1; d.ellipse([cx-0.05*U, cy+0.18*U+q*0.5*U, cx+0.06*U, cy+0.32*U+q*0.5*U], fill=(130,205,255))
            elif mood == 'joy':
                d.arc([cx-0.14*U, cy-0.1*U, cx+0.14*U, cy+0.14*U], 200, 340, fill=K, width=lw)
            else:
                d.ellipse([cx-0.12*U, cy-0.13*U, cx+0.12*U, cy+0.15*U], fill=K); d.ellipse([cx-0.07*U, cy-0.09*U, cx-0.01*U, cy-0.02*U], fill=(255,255,255))
            d.ellipse([cx+sg*0.08*U-0.11*U, cy+0.2*U, cx+sg*0.08*U+0.11*U, cy+0.3*U], fill=(255,150,170))
        d.polygon([(hx-0.14*U, hy+0.22*U), (hx+0.14*U, hy+0.22*U), (hx, hy+0.44*U)], fill=(255,170,60), outline=OL)
        # tiny beanie with pompom
        rr(d, hx-0.5*U, hy-0.78*U, hx+0.5*U, hy-0.42*U, 0.18*U, (110,200,240), max(2, lw-1), shade=False, gloss=False)
        ell(d, hx-0.16*U, hy-1.06*U, hx+0.16*U, hy-0.74*U, (255,255,255), max(2, lw-1))
    else:
        for sg in (-1, 1): d.ellipse([hx+sg*0.24*U-0.09*U, hy-0.07*U, hx+sg*0.24*U+0.09*U, hy+0.11*U], fill=(255,240,150))
    # flippers + wand
    sw = math.sin(t*9)*0.5*wand
    capsule(d, x-0.7*U, y-1.4*U, 0.7*U, 0.32*U, -0.6+(0.3*math.sin(t*6) if arm == 'wave' else 0), body, lw)
    a = 2.2+sw if arm != 'up' else 2.75+sw*0.4
    hx2, hy2 = capsule(d, x+0.7*U, y-1.4*U, 0.7*U, 0.32*U, a, body, lw)
    wx, wy = hx2+math.sin(a)*0.6*U, hy2+math.cos(a)*0.6*U
    d.line([hx2, hy2, wx, wy], fill=OL, width=lw+2); d.line([hx2, hy2, wx, wy], fill=(140,90,200), width=max(2, lw-1))
    star4(d, wx, wy, 0.32*U*glow, (255,236,120))
_peng = _fn(draw_penguin)

def draw_tophat(d, x, y, U):
    lw = max(3, int(U*0.05))
    rr(d, x-0.7*U, y-0.12*U, x+0.7*U, y+0.08*U, 0.05*U, (30,30,40), lw, shade=False, gloss=False)
    rr(d, x-0.45*U, y-0.95*U, x+0.45*U, y-0.05*U, 0.06*U, (30,30,40), lw, shade=False, gloss=False)
    d.rectangle([x-0.45*U+lw, y-0.3*U, x+0.45*U-lw, y-0.15*U], fill=(200,60,70))
_tophat = _fn(draw_tophat)

def plaza(cx, cz, par):
    if cx*cx+(cz+2)*(cz+2) < 15*15: return (214,200,186) if par else (200,186,172)
    return (120,200,96) if par else (112,190,90)
def plaza_n(cx, cz, par): return shd(plaza(cx, cz, par), 0.55)
def snowg(cx, cz, par): return (240,246,255) if par else (230,238,252)

_ns = {}
def night_sky(t):
    if 'b' not in _ns:
        img = gradient((22,26,74), (92,84,150)).copy(); d = ImageDraw.Draw(img); rng = np.random.default_rng(5)
        for i in range(110):
            x = rng.uniform(0, RW); y = rng.uniform(0, RH*0.6); r = rng.uniform(1.2, 3.0)
            d.ellipse([x-r, y-r, x+r, y+r], fill=(255,252,230))
        mx, my = 820, 300
        for r, c in ((150, (80,80,140)), (110, (120,120,176)), (78, (250,246,220))): d.ellipse([mx-r, my-r, mx+r, my+r], fill=c)
        _ns['b'] = img
    return _ns['b']
_ws = {}
def winter_day(t):
    if 'b' not in _ws:
        img = gradient((150,190,240), (230,240,255)).copy(); _ws['b'] = img
    return _ws['b']

def town(S, t, night=False, snow=False):
    S.hills([(-100, (150,200,150) if not night else (50,60,100), 20, 1), (-80, (120,190,130) if not night else (40,50,90), 12, 2)] if not snow else
            [(-100, (220,232,250), 20, 1), (-80, (236,242,255), 12, 2)])
    S.ground(snowg if snow else (plaza_n if night else plaza), size=2.0, n=22)
    for i, x in enumerate((-22, -13, -4.5, 4.5, 13, 22)):
        S.add((x, 0, -17), _house, w=6, h=4.2, wall=WALLS[i], roof=(240,246,255) if snow else ROOFS[i], warm=night)
    for x in (-17, 17): S.add((x, 0, -9), _stree, s=1.2, col=(236,244,255) if snow else (90,180,90))
    for x in (-7, 7):
        S.add((x, 0, -4), _lamp)
        if night: S.glow((x, 4.9, -4), 3.2, (255,220,150), 0.75)

def mk(cam, tgt, t, night=False):
    if night: return Scene(cam, tgt, t, amb=(188,190,240), haze=(40,40,80), rain=0.0)
    return Scene(cam, tgt, t, amb=(255,252,244), haze=(200,226,250), rain=0.0)

def myhouse(S, night=False, x=0.0, z=-4.0):
    S.add((x, 0, z), _house, w=6, h=4.2, wall=(170,210,250), roof=(80,110,200), warm=night)

def build(si, t, p):
    T = START[si]+t
    if si == 0:
        # bright town square, popcorn pouring down, hero big facing camera
        S = mk((lerp(-0.6, 0.3, p), 4.2, lerp(10.4, 9.2, ease(p))), (0, 4.0, -2), t); town(S, t)
        myhouse(S, x=0.0, z=-7.0)
        fall(S, t, 'pop', n=70, x0=-9, x1=9, z0=-6, z1=4, speed=3.2)
        pile(S, 'pop', 0, 1.0, w=6, n=26)
        for k, (px, pz) in enumerate(((-4.2, 0.2), (4.2, 0.2), (-2.8, -2.2), (3.0, -2.4))):
            kid(S, (px, 0, pz), t, 1.0, anim='flail', mood='shock', phase=k*1.3, **TOWN[k])
        kid(S, (0, 0, 2.4), t, 1.25, anim='flail', mood='shock', phase=0.3, **HERO)
        if t > 0.3: S.add((0.0, 6.4, 2.2), _big, text="?!", s=0.6, col=(255,236,140))
        return S, summer_sky(T), 'sum'
    if si == 1:
        S = mk((0.3, 3.4, lerp(8.0, 7.0, ease(p))), (0, 3.2, 0), t); town(S, t)
        myhouse(S, x=0, z=-6)
        fall(S, t, 'pop', n=60, x0=-5, x1=5, z0=-3, z1=3, speed=3.4, seed=4)
        pile(S, 'pop', 0, 1.0, w=5, n=30, seed=7)
        kid(S, (0, 0, 1.0), t, 1.3, anim='flail' if t < 1.4 else 'hands', mood='shock' if t < 1.4 else 'joy', phase=0.3, **HERO)
        hd = 3.05*1.3
        for k in range(7):
            S.add((-0.45+k*0.15, hd+0.15+0.12*math.sin(k*2.1), 1.15), ITEMS['pop'], s=1.1, a=k)
        if t > 0.5: S.add((-2.3, 5.6, 1.0), _big, text="POP!", s=0.55+0.05*math.sin(t*14), col=(255,236,140))
        if t > 1.2: S.add((2.4, 5.0, 1.0), _big, text="POP!", s=0.45+0.05*math.sin(t*14+1), col=(255,190,120))
        return S, summer_sky(T), 'sum'
    if si == 2:
        half = DUR[2]*0.48
        if t < half:
            q = t/half
            S = mk((lerp(-6.6, -5.8, q), 3.8, 9.2), (-6.0, 3.4, -2), t); town(S, t)
            S.add((-6.0, 0, -5.5), _house, w=6, h=4.2, wall=(230,200,250), roof=(150,100,200), warm=False)
            fall(S, t, 'bean', n=60, x0=-10, x1=-2, z0=-4, z1=3, speed=3.0, s=1.2)
            pile(S, 'bean', -6, 0.6, w=5, n=24, s=1.2)
            kid(S, (-6.0, 0, 0.8), t, 1.2, anim='cheer', mood='joy', phase=0.6, **NEIGH)
            S.add((-6.0, 6.3, 2.5), _tag, text="NEIGHBOR", s=1.0, col=(230,210,255))
        else:
            q = (t-half)/(DUR[2]-half)
            S = mk((lerp(5.6, 6.4, q), 3.8, 9.2), (6.0, 3.4, -2), t); town(S, t)
            S.add((6.0, 0, -5.5), _house, w=6.6, h=4.8, wall=(250,230,160), roof=(200,90,90), warm=False)
            fall(S, t, 'noodle', n=45, x0=2, x1=10, z0=-4, z1=3, speed=2.6, s=1.3)
            pile(S, 'noodle', 6, 0.6, w=5, n=14, s=1.3)
            kid(S, (6.0, 0, 0.8), t, 1.25, anim='flail', mood='shock', phase=0.2, **MAYOR)
            S.add((6.0, 3.05*1.25+0.12, 0.85), _tophat, s=1.25)
            for k in range(4): S.add((5.6+k*0.28, 3.05*1.25+1.2+0.1*math.sin(k*2), 0.9), ITEMS['noodle'], s=0.9, a=k+t)
            S.add((6.0, 6.6, 2.5), _tag, text="MAYOR", s=1.0, col=(255,236,140))
        return S, summer_sky(T), 'sum'
    if si == 3:
        # evening, kid at window, tiny cloud drifts down to it
        S = mk((lerp(0.6, 0.2, p), 3.4, lerp(10.0, 8.6, ease(p))), (0, 3.2, -4), t, night=True)
        S.ground(plaza_n, size=2.0, n=22); S.hills([(-100, (50,60,100), 20, 1), (-80, (40,50,90), 12, 2)])
        myhouse(S, night=True, x=0, z=-5.0)
        S.glow((1.9, 2.5, -4.9), 2.8, (255,200,110), 0.8); S.glow((-1.9, 2.5, -4.9), 2.6, (255,200,110), 0.6)
        kid(S, (1.9, 1.0, -4.95), t, 0.5, shadow=False, anim='idle', mood='shock' if t > 1.2 else 'calm', phase=0.3, **HERO)
        q = ease(min(1, t/(DUR[3]*0.8)))
        cy = lerp(9.0, 3.6, q); cx = lerp(4.5, 2.6, q)
        S.add((cx, cy, -4.3), _cloud, s=0.9)
        S.glow((cx, cy-0.2, -4.3), 2.6, (200,210,255), 0.4)
        S.add((-3.4, 0, -1.0), _bush, s=1.1); S.add((4.6, 0, -1.6), _bush, s=1.0)
        if t > 1.4: S.add((0.0, 7.6, -4.0), _big, text="!?", s=0.8, col=(255,236,140))
        return S, night_sky(T), 'night'
    if si == 4:
        # close: cloud at window, a silhouette waving a glowing wand, sparkles turn into snacks
        S = mk((0.2, 3.6, 6.6), (0.6, 3.4, -4), t, night=True)
        S.ground(plaza_n, size=2.0, n=22); S.hills([(-100, (50,60,100), 20, 1)])
        myhouse(S, night=True, x=-1.3, z=-5.0)
        S.glow((0.6, 2.5, -4.9), 2.8, (255,200,110), 0.8)
        kid(S, (0.6, 1.0, -4.95), t, 0.5, shadow=False, anim='flail', mood='shock', phase=0.3, **HERO)
        S.add((2.9, 3.4, -4.2), _cloud, s=0.9)
        S.add((2.9, 3.35, -4.1), _peng, s=0.7, t=t, sil=True, wand=1.0, glow=1.0+0.3*math.sin(t*12))
        S.glow((3.5, 4.6, -4.0), 2.4, (255,236,140), 0.9)
        for k in range(6):
            age = ((t*1.2+k/6) % 1.0); a = k*1.05
            pos = (3.5+math.cos(a)*age*2.2, 4.6+math.sin(a)*age*1.6-age*age*1.5, -3.9)
            S.add(pos, ITEMS[['pop', 'bean', 'donut'][k % 3]], s=0.9, a=t*4+k, **({'col': BEANS[k]} if k % 3 == 1 else {}))
        return S, night_sky(T), 'night'
    if si == 5:
        # REVEAL: big cute penguin close-up on cloud
        S = mk((lerp(-0.2, 0.2, p), 3.4, lerp(6.4, 5.6, ease(p))), (0.0, 3.4, 0), t, night=True)
        S.ground(plaza_n, size=2.0, n=22); S.hills([(-100, (50,60,100), 20, 1)])
        myhouse(S, night=True, x=-2.0, z=-6.0)
        S.add((0.0, 1.8, 0.0), _cloud, s=1.2)
        S.add((0.0, 1.75, 0.1), _peng, s=1.1, t=t, mood='happy' if t < DUR[5]*0.5 else 'joy', wand=0.3, arm='wave')
        S.glow((0.0, 3.8, 0.0), 6.0, (200,210,255), 0.35)
        sparkle(S, (0.0, 4.0, 0.2), (t % 1.2)/1.2, col=(255,240,180))
        if t > DUR[5]*0.5: hearts(S, 0.0, 6.6, 0.3, t, 3, 1.0)
        return S, night_sky(T), 'night'
    if si == 6:
        # sad: wand makes snacks instead of snow
        S = mk((0.4, 3.2, 7.2), (0.6, 3.0, 0), t, night=True)
        S.ground(plaza_n, size=2.0, n=22); S.hills([(-100, (50,60,100), 20, 1)])
        myhouse(S, night=True, x=-3.0, z=-6.0)
        S.add((-1.2, 1.6, 0.0), _cloud, s=1.0)
        sad = t > DUR[6]*0.45
        S.add((-1.2, 1.55, 0.1), _peng, s=0.9, t=t, mood='sad' if sad else 'happy', wand=1.0 if not sad else 0.2, arm='up')
        if not sad:
            for k in range(5):
                age = ((t*1.4+k/5) % 1.0)
                S.add((0.2+k*0.3, 4.6+age*1.0, 0.3), ITEMS['flake'], s=1.0*(1-age), a=t+k)
        else:
            snacks = ['donut', 'pizza', 'pop', 'bean', 'noodle']
            for k, kd in enumerate(snacks):
                age = min(1.0, max(0.0, (t-DUR[6]*0.45-k*0.12)*0.9))
                if age <= 0: continue
                S.add((-0.6+k*0.45, 4.6+math.sin(age*math.pi)*1.6-age*2.2, 0.6), ITEMS[kd], s=1.6, a=t*3+k, **({'col': BEANS[k]} if kd == 'bean' else {}))
            S.add((1.4, 6.6, 0.3), _big, text="oops!", s=0.45, col=(255,200,200))
        kid(S, (1.9, 0, 1.4), t, 1.0, anim='hands' if sad else 'idle', mood='sad' if sad else 'happy', phase=0.3, fx=-1, look=-1, **HERO)
        return S, night_sky(T), 'night'
    if si == 7:
        # kid and penguin hold the wand together, magic builds
        S = mk((lerp(-0.3, 0.3, p), 3.0, lerp(7.6, 6.6, ease(p))), (0.4, 3.0, 0), t, night=True)
        S.ground(plaza_n, size=2.0, n=22); S.hills([(-100, (50,60,100), 20, 1)])
        myhouse(S, night=True, x=-2.6, z=-7.0)
        S.add((-0.4, 1.7, 0.0), _cloud, s=1.0)
        S.add((-0.4, 1.65, 0.1), _peng, s=0.9, t=t, mood='joy' if t > DUR[7]*0.5 else 'happy', wand=0.15, arm='up', glow=1.0+0.6*p)
        kid(S, (1.8, 0, 0.6), t, 1.05, anim='reach', mood='focus' if t < DUR[7]*0.6 else 'joy', phase=0.3, fx=-1, **HERO)
        S.glow((0.3, 4.4, 0.2), 3.0+5.0*p, (255,236,170), 0.5+0.5*p)
        for k in range(14):
            a = t*2.5+k*2*math.pi/14; r = 2.4-1.2*p
            S.add((0.3+math.cos(a)*r, 4.4+math.sin(a)*r*0.7, 0.4), _star, r=0.14, col=(255,240,190))
        return S, night_sky(T), 'night'
    if si == 8:
        # snow day! whole town white, everyone cheering
        S = mk((lerp(-0.8, 0.8, p), 4.6, 11.0), (0, 4.0, -1.5), t); town(S, t, snow=True)
        fall(S, t, 'flake', n=80, x0=-11, x1=11, z0=-8, z1=5, speed=1.6, s=1.0)
        S.add((-5.5, 0, -2.0), _fn(draw_snowman), s=0.8, scarf=(220,60,70)); S.shadow((-5.5, 0, -2.0), 0.9)
        pos = [(-4.2, 0.6), (-2.6, 2.4), (2.4, 2.2), (4.2, 0.4), (5.8, -1.6)]
        for k, (px, pz) in enumerate(pos):
            kid(S, (px, 0, pz), t, 1.05, anim='cheer' if k % 2 else 'run', mood='joy', phase=k*1.1, **TOWN[k])
        kid(S, (0.4, 0, 3.4), t, 1.0, anim='cheer', mood='joy', phase=0.3, **HERO)
        S.add((0.0, 7.6, -2.5), _cloud, s=0.9)
        S.add((0.0, 7.55, -2.4), _peng, s=0.6, t=t, mood='joy', wand=1.0, arm='up')
        if t > 0.6: S.add((0.0, 10.4, -2.0), _big, text="SNOW DAY!", s=0.55+0.03*math.sin(t*8), col=(255,236,140))
        return S, winter_day(T), 'snow'
    if si == 9:
        # loop: popcorn again on kid, kid waves up at penguin
        S = mk((lerp(0.6, 1.2, p), 4.2, lerp(10.2, 9.2, ease(p))), (0.6, 4.2, -2), t); town(S, t)
        myhouse(S, x=0.0, z=-6.5)
        fall(S, t, 'pop', n=40, x0=-4, x1=5, z0=-3, z1=3, speed=2.4, seed=11)
        pile(S, 'pop', 0.6, 1.0, w=4, n=18)
        kid(S, (1.6, 0, 1.6), t, 1.15, anim='wave', mood='joy', phase=0.3, **HERO)
        S.add((-1.6, 7.8, -2.0), _cloud, s=0.8)
        S.add((-1.6, 7.75, -1.9), _peng, s=0.55, t=t, mood='joy', wand=0.5, arm='wave')
        if (t % 2.0) > 1.2: S.add((-1.6, 10.2, -1.6), _big, text="hi!", s=0.45, col=(255,236,140))
        return S, summer_sky(T), 'sum'
    # 10: question - kid + penguin, mixed snacks raining
    S = mk((0, 4.0, lerp(9.6, 8.8, ease(p))), (0.4, 4.0, -1.5), t); town(S, t)
    fall(S, t, ['pop', 'bean', 'donut', 'pizza', 'flake'], n=55, x0=-6, x1=6, z0=-4, z1=3, speed=2.2, seed=13)
    kid(S, (1.8, 0, 0.6), t, 1.1, anim='cheer', mood='joy', phase=0.3, **HERO)
    S.add((-1.4, 1.5, 0.0), _cloud, s=0.9)
    S.add((-1.4, 1.45, 0.1), _peng, s=0.8, t=t, mood='joy', wand=1.0, arm='up')
    return S, summer_sky(T), 'sum'

def frame(si, t, p): return frame_generic(__import__(__name__), si, t, p)
def ending(img, t):
    chips(img, t, [("Candy", (255,190,210)), ("Pizza", (255,220,140)), ("Puppies", (200,230,170)), ("Ice cream", (180,220,255)),
                   ("Popcorn", (255,246,200)), ("Gold coins", (250,210,110))])
TESTPTS = [(0, 0.0), (0, 1.8), (1, 0.6), (1, 2.2), (2, 0.8), (2, 2.6), (3, 0.6), (3, 2.4), (4, 0.6), (4, 2.0), (5, 0.6), (5, 2.4),
           (6, 0.6), (6, 2.6), (7, 0.6), (7, 2.6), (8, 1.5), (9, 1.6), (10, 2.4)]

def audio():
    A = Audio(__import__(__name__)); S_ = START; tot = A.total
    sc = [523.3, 587.3, 659.3, 784, 880, 1046.5]
    groove(A, 0, S_[3], sc, [65.4, 87.3, 98, 65.4], 116, [[0,-1,2,-1,4,-1,2,-1,3,-1,1,-1,2,-1,-1,-1]], v=0.09)
    for q in range(14): pop(A, 0.15+q*0.23, 0.22)
    for q in range(10): pop(A, S_[1]+0.2+q*0.25, 0.26)
    for j, f in enumerate((784, 988, 1175)): ding(A, S_[2]+0.4+j*0.12, f, 0.12)
    thud(A, S_[2]+DUR[2]*0.5, 0.35)
    tension(A, S_[3], S_[5]+0.1, 69.3, 0.12)
    for j, f in enumerate((1568, 1976, 2349, 1976, 2637)): ding(A, S_[4]+0.3+j*0.25, f, 0.1)
    for j, f in enumerate((784, 988, 1175, 1568)): ding(A, S_[5]+0.15+j*0.1, f, 0.16)
    for i, f in enumerate((440, 415, 392, 370)): A.put(A.mus, pluck(f, 0.9, 0.08), S_[6]+DUR[6]*0.45+i*0.35)
    riser(A, S_[7], DUR[7], 0.25)
    groove(A, S_[8], tot, sc, [65.4, 87.3, 98, 65.4], 124,
           [[0,-1,2,-1,3,-1,4,-1,5,-1,4,-1,3,-1,2,-1], [3,-1,4,-1,5,-1,4,-1,3,-1,2,-1,0,-1,2,-1]], v=0.11)
    for j, f in enumerate((1046, 1318, 1568, 2093)): ding(A, S_[8]+j*0.1, f, 0.18)
    cheer(A, S_[8]+0.2, DUR[8]-0.4)
    for q in range(6): pop(A, S_[9]+0.3+q*0.4, 0.2)
    for j, f in enumerate((1175, 1568, 1976)): ding(A, S_[10]+0.8+j*0.12, f, 0.16)
    finish_audio(A, f"{V3}/rain_mix.wav")

if __name__ == "__main__": main(__import__(__name__))
