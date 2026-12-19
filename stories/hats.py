import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'engine'))
from common3 import *
from common3 import _fn, _char, _tag, _dot, _star, _heart, _big
from hats_script import SCRIPT
NAME = 'hats'
CAPS = [l for l, _ in SCRIPT]
HOT = {"wind", "steals", "hat", "noon.", "stole", "brand", "new", "Grandma!", "chased", "hill.", "giant", "pile", "hats.",
       "tiny,", "shivering.", "baby", "wind!", "freezing!", "own,", "ours.", "knitted", "size.", "loved", "everyone's", "hats!",
       "borrows", "try", "color", "YOU"}
DUR = durations(NAME, 11, [3.4, 2.8, 2.8, 2.8, 3.0, 3.2, 3.2, 3.0, 3.0, 3.4, 3.4])
START = list(np.cumsum([0]+DUR[:-1]))
RED = (232,64,84)
HERO = dict(shirt=(110,180,250), hair=(110,60,35))
GRAN = dict(shirt=(176,120,206), hair=(236,236,244), hat=None)
TOWN = [dict(shirt=(120,200,120), hair=(235,200,90)), dict(shirt=(150,120,230), hair=(40,35,45)),
        dict(shirt=(240,140,90), hair=(180,80,50)), dict(shirt=(90,200,200), hair=(60,40,30)), dict(shirt=(250,210,90), hair=(90,60,40))]
THATS = [('beanie', (250,200,60)), ('cap', (90,150,240)), ('beanie', (120,210,140)), ('cap', (240,110,170)), ('beanie', (170,120,230))]

def draw_hat(d, x, y, U, kind='beanie', col=RED, col2=(255,255,255), tilt=0.0):
    lw = max(2, int(U*0.05)); x = x+tilt*0.2*U
    if kind in ('beanie', 'bobble', 'knit'):
        d.chord([x-0.58*U-lw, y-0.95*U-lw, x+0.58*U+lw, y+0.6*U], 180, 360, fill=OL)
        d.chord([x-0.58*U, y-0.95*U, x+0.58*U, y+0.6*U-lw], 180, 360, fill=col)
        if kind in ('bobble', 'knit'):
            for j in range(2): d.rectangle([x-0.5*U, y-0.55*U+j*0.25*U, x+0.5*U, y-0.45*U+j*0.25*U], fill=col2)
        if kind == 'knit':
            for j, c in enumerate(((255,120,120), (255,210,90), (120,210,140), (120,170,255))):
                d.rectangle([x-0.52*U, y-0.7*U+j*0.14*U, x+0.52*U, y-0.6*U+j*0.14*U], fill=c)
        rr(d, x-0.62*U, y-0.24*U, x+0.62*U, y+0.04*U, 0.08*U, shd(col, 0.85), lw, shade=False, gloss=False)
        r = 0.2*U; ell(d, x-r, y-0.95*U-r, x+r, y-0.95*U+r, col2, lw)
    elif kind == 'cap':
        d.chord([x-0.55*U-lw, y-0.8*U-lw, x+0.55*U+lw, y+0.6*U], 180, 360, fill=OL)
        d.chord([x-0.55*U, y-0.8*U, x+0.55*U, y+0.6*U-lw], 180, 360, fill=col)
        ell(d, x+0.1*U, y-0.12*U, x+1.05*U, y+0.1*U, shd(col, 0.8), lw)
    else:
        rr(d, x-0.42*U, y-1.1*U, x+0.42*U, y-0.05*U, 0.06*U, col, lw, shade=False, gloss=False)
        d.rectangle([x-0.42*U+lw, y-0.35*U, x+0.42*U-lw, y-0.2*U], fill=(220,70,80))
        ell(d, x-0.72*U, y-0.14*U, x+0.72*U, y+0.08*U, col, lw)
_hat = _fn(draw_hat)

def draw_breeze(d, x, y, U, t=0.0, mood='happy', shiver=0.0, hat=None, mouth=0.0):
    lw = max(3, int(U*0.06)); x = x+shiver*math.sin(t*55)*0.05*U; y = y+math.sin(t*2.6)*0.08*U
    body = (226,240,255)
    for j in range(3):
        a0 = (t*200+j*120) % 360; r = (0.9+j*0.3)*U
        d.arc([x-1.4*U-r, y-r*0.4+0.2*U, x-1.4*U+r, y+r*0.4+0.2*U], a0, a0+200, fill=(200,228,250), width=max(2, int(U*0.08)))
    for ox, oy, r in ((-0.55, 0.15, 0.55), (0.55, 0.15, 0.55), (0.0, -0.1, 0.8)):
        d.ellipse([x+(ox-r)*U-lw, y+(oy-r)*U-lw, x+(ox+r)*U+lw, y+(oy+r)*U+lw], fill=OL)
    for ox, oy, r in ((-0.55, 0.15, 0.55), (0.55, 0.15, 0.55), (0.0, -0.1, 0.8)):
        d.ellipse([x+(ox-r)*U, y+(oy-r)*U, x+(ox+r)*U, y+(oy+r)*U], fill=body)
    d.ellipse([x-0.55*U, y-0.7*U, x-0.05*U, y-0.4*U], fill=(250,252,255))
    ey = y-0.08*U
    for sg in (-1, 1):
        ex = x+sg*0.3*U; r = 0.13*U
        if mood == 'happy': d.arc([ex-r, ey-r*0.8, ex+r, ey+r], 200, 340, fill=K, width=lw+1)
        else:
            d.ellipse([ex-r, ey-r*1.25, ex+r, ey+r*1.25], fill=K); d.ellipse([ex-r*0.55, ey-r*0.85, ex-r*0.05, ey-r*0.3], fill=(255,255,255))
            if mood == 'sad': d.line([ex-r*1.2, ey-r*1.8-sg*0.05*U, ex+r*1.2, ey-r*1.8+sg*0.05*U], fill=K, width=lw)
        d.ellipse([ex+sg*0.1*U-0.11*U, ey+0.16*U, ex+sg*0.1*U+0.11*U, ey+0.28*U], fill=(250,160,190))
    my = y+0.22*U
    if shiver > 0.3:
        d.rectangle([x-0.18*U, my-0.03*U, x+0.18*U, my+0.1*U], fill=(255,255,255), outline=OL, width=max(2, lw-1))
        d.line([x-0.06*U, my-0.03*U, x-0.06*U, my+0.1*U], fill=OL, width=2); d.line([x+0.06*U, my-0.03*U, x+0.06*U, my+0.1*U], fill=OL, width=2)
    elif mouth > 0.05: d.ellipse([x-0.13*U, my-0.04*U, x+0.13*U, my+0.3*U*mouth], fill=(110,40,60), outline=OL, width=max(2, lw-1))
    elif mood == 'sad': d.arc([x-0.14*U, my, x+0.14*U, my+0.18*U], 200, 340, fill=K, width=lw)
    else: d.chord([x-0.16*U, my-0.06*U, x+0.16*U, my+0.18*U], 0, 180, fill=(110,40,60), outline=OL)
    if hat:
        kind, col, sc = hat
        draw_hat(d, x, y-0.62*U, U*sc, kind, col, (255,255,255))
_breeze = _fn(draw_breeze)

def draw_pile(d, x, y, U, top=None):
    rng = np.random.default_rng(7)
    kinds = ['beanie', 'cap', 'top', 'bobble']
    cols = [(250,200,60), (90,150,240), (60,56,80), (120,210,140), (240,110,170), (250,140,70), (170,120,230), (90,200,200)]
    rows = [7, 6, 5, 4, 3]
    for r, n in enumerate(rows):
        for i in range(n):
            hx = x+(i-(n-1)/2)*1.05*U+rng.uniform(-0.15, 0.15)*U; hy = y-r*0.62*U+rng.uniform(-0.08, 0.08)*U
            draw_hat(d, hx, hy, U, kinds[rng.integers(4)], cols[rng.integers(len(cols))], (255,255,255), tilt=rng.uniform(-1, 1))
    if top: draw_hat(d, x, y-len(rows)*0.62*U, U, *top)
_pile = _fn(draw_pile)

def draw_yarn(d, x, y, U):
    lw = max(2, int(U*0.05)); r = 0.45*U
    ell(d, x-r, y-2*r, x+r, y, (255,140,170), lw)
    for j in range(3): d.arc([x-r*0.8, y-2*r+j*0.2*U, x+r*0.8, y-0.3*U+j*0.1*U], 200, 340, fill=(220,90,130), width=lw)
_yarn = _fn(draw_yarn)
def _needles(d, x, y, k, s=1.0):
    lw = max(2, int(k*0.06))
    d.line([x-0.8*k, y-0.5*k, x+0.2*k, y+0.2*k], fill=(200,170,120), width=lw); d.line([x+0.8*k, y-0.5*k, x-0.2*k, y+0.2*k], fill=(200,170,120), width=lw)
_snowh = _fn(draw_snowhouse); _pine = _fn(draw_snowpine); _windf = _fn(draw_wind)
def _clocktag(d, x, y, k): nametag(d, x, y, k*1.3, "12:00", (255,236,140))

def street_ground(cx, cz, par):
    if -1.5 < cz < 4.5: return (138,148,172) if par else (130,140,164)
    if 4.5 <= cz < 6.5 or -3.5 < cz <= -1.5: return (200,204,218) if par else (192,196,210)
    return (246,250,255) if par else (234,240,252)
def snow_ground(cx, cz, par): return (246,250,255) if par else (234,240,252)

def street(S, t):
    S.hills([(-100, (220,232,250), 22, 1), (-80, (236,244,255), 12, 2)])
    S.ground(street_ground, size=2.0, n=24)
    walls = [(250,190,190), (190,220,250), (250,230,160), (190,240,200), (230,200,250), (250,210,170)]
    for i, x in enumerate((-20, -11, -2, 7, 16, 25)): S.add((x, 0, -8), _snowh, wall=walls[i], warm=False)
    for x in (-24, -15.5, 11.5, 20.5): S.add((x, 0, -5.5), _pine, s=1.0)
def hilltop(S, t):
    S.hills([(-60, (200,220,250), 8, 3), (-90, (226,238,255), 18, 4)])
    S.ground(snow_ground, size=2.0, n=20)
    for x, z in ((-9, -6), (9, -5), (-13, -12), (14, -13)): S.add((x, 0, z), _pine, s=1.0)
def mk(cam, tgt, t): return Scene(cam, tgt, t, amb=(255,253,250), haze=(214,230,250), rain=0.0)

def fly(S, start, t, t0, kind, col, seed, wild=1.0):
    q = t-t0
    if q < 0: S.add(start, _hat, kind=kind, col=col); return
    rng = np.random.default_rng(seed); vx = rng.uniform(0.8, 2.2)*wild
    pos = (start[0]+vx*q+0.6*math.sin(q*4+seed), start[1]+2.6*q+0.4*math.sin(q*6+seed), start[2]-0.6*q)
    S.add(pos, _hat, kind=kind, col=col, tilt=math.sin(q*7+seed))

def wind_lines(S, t, y=5.0, z=-1.0, n=4, x0=-6, x1=6):
    for k in range(n):
        S.add((lerp(x0, x1, ((t*0.35+k/n) % 1.0)), y+0.9*math.sin(k*2.3), z), _windf, s=1.1, t=t+k)

def build(si, t, p):
    T = START[si]+t
    if si == 0:
        S = mk((lerp(-0.4, 0.4, p), 3.8, lerp(10.5, 9.6, ease(p))), (0, 4.2, -1), t); street(S, t)
        S.add((0, 8.6, -6), _clocktag)
        pos = [(-4.2, 0.6), (-2.2, 1.6), (2.2, 1.6), (4.2, 0.6)]
        for k, (px, pz) in enumerate(pos):
            kind, col = THATS[k]; gone = t > 0.4+k*0.12
            kid(S, (px, 0, pz), t, 1.1, anim='flail' if gone else 'idle', mood='shock' if gone else 'happy', phase=k*1.3, hat=None if gone else kind, hatcol=col, **TOWN[k])
            if gone: fly(S, (px, 3.0*1.1, pz+0.05), t, 0.4+k*0.12, kind, col, k)
        kid(S, (0, 0, 2.4), t, 1.15, anim='hands', mood='shock', phase=0.3, hat='beanie', hatcol=RED, **HERO)
        wind_lines(S, t)
        return S, summer_sky(T), 'sum'
    if si == 1:
        S = mk((0.2, 3.4, lerp(6.6, 5.8, ease(p))), (0.4, 3.6, 0), t); street(S, t)
        kid(S, (-2.3, 0, -1.8), t, 1.0, anim='flail', mood='shock', phase=1.0, **GRAN)
        kid(S, (0.4, 0, 0), t, 1.25, anim='flail' if t > 0.4 else 'hands', mood='shock', phase=0.3, hat=None if t > 0.4 else 'beanie', hatcol=RED, **HERO)
        if t > 0.4: fly(S, (0.4, 3.0*1.25, 0.05), t, 0.4, 'bobble', RED, 9, 0.8)
        wind_lines(S, t, y=4.6, z=-0.5, n=3)
        if t > 0.7: S.add((1.9, 5.6, 0.3), _big, text="MY HAT!", s=0.42, col=(255,170,170))
        return S, summer_sky(T), 'sum'
    if si == 2:
        x = lerp(-6, 6, p)
        S = mk((x-0.6, 3.6, 8.4), (x+1.0, 3.4, -1), t)
        S.hills([(-40, (214,230,252), 14, 5), (-80, (236,244,255), 24, 4)])
        S.ground(snow_ground, size=2.0, n=24)
        for px in range(-16, 24, 5): S.add((px, 0, -4.5-(px % 3)), _pine, s=0.9)
        kid(S, (x, 0, 0.6), t, 1.05, anim='run', mood='focus', phase=0.3, hat=None, **HERO)
        S.add((x-1.4, 0, 0.6), _fn(draw_speed), s=1.0)
        S.add((x+2.8+0.4*math.sin(t*3), 4.6+0.5*math.sin(t*4), 0.4), _hat, s=1.1, kind='bobble', col=RED, tilt=math.sin(t*6))
        wind_lines(S, t, y=4.8, z=0.2, n=2, x0=x+1, x1=x+6)
        return S, summer_sky(T), 'sum'
    if si == 3:
        S = mk((lerp(0.6, 0.0, p), 4.8, lerp(11.5, 10.5, ease(p))), (0, 4.0, -3), t); hilltop(S, t)
        S.add((0, 0, -3.5), _pile, s=1.6)
        q = ease(min(1, t/1.4))
        S.add((lerp(4.0, 0.0, q), lerp(9.0, 5.0*1.6*0.62+0.1, q), -3.4), _hat, s=1.6, kind='bobble', col=RED, tilt=math.sin(t*6)*(1-q))
        kid(S, (4.2, 0, 1.0), t, 1.05, anim='flail', mood='shock', phase=0.3, fx=-1, hat=None, **HERO)
        if t > 1.5: S.add((-2.2, 9.6, -3.0), _big, text="WOW!", s=0.6, col=(255,236,140))
        return S, summer_sky(T), 'sum'
    if si == 4:
        S = mk((lerp(-0.3, 0.3, p), 6.4, lerp(6.4, 5.6, ease(p))), (0, 6.0, -3.5), t); hilltop(S, t)
        S.add((0, 0, -3.5), _pile, s=1.6, top=('bobble', RED, (255,255,255)))
        peek = ease(min(1, max(0, (t-0.6)/1.0)))
        S.add((-1.2, 5.2+peek*1.4, -3.3), _breeze, s=0.7, t=t, mood='scared', shiver=1.0)
        if t > 1.2: S.add((1.8, 8.6, -3.2), _big, text="brrr...", s=0.4, col=(200,230,255))
        return S, summer_sky(T), 'sum'
    if si == 5:
        S = mk((0.8, 5.4, lerp(8.0, 7.2, ease(p))), (0.8, 5.0, -2), t); hilltop(S, t)
        S.add((0, 0, -3.5), _pile, s=1.6)
        S.add((0.0, 6.9, -3.1), _breeze, s=1.35, t=t, mood='sad', shiver=1.0)
        for k in range(6):
            q = (t*0.7+k/6) % 1
            S.add((-1.5+k*0.6, 8.4-q*3, -2.9), _star, r=0.1, col=(220,240,255))
        kid(S, (2.6, 0, 0.6), t, 1.0, anim='hands', mood='sad', phase=0.3, fx=-1, hat=None, **HERO)
        return S, summer_sky(T), 'sum'
    if si == 6:
        S = mk((0.4, 5.4, lerp(7.0, 6.4, ease(p))), (0.2, 5.2, -2), t); hilltop(S, t)
        S.add((-1.0, 0, -3.8), _pile, s=1.3)
        tries = [('top', (60,56,80), 1.5), ('cap', (90,150,240), 1.6), ('beanie', (250,200,60), 1.7), ('top', (240,110,170), 1.9)]
        h = tries[int(t/0.7) % len(tries)]
        S.add((1.0, 5.4, -1.8), _breeze, s=1.0, t=t, mood='calm', hat=h)
        kid(S, (-2.4, 0, 0.0), t, 1.0, anim='cheer' if t > 1.2 else 'hands', mood='joy', phase=0.3, hat=None, **HERO)
        if int(t/0.7) % 2 == 1: S.add((1.0, 8.4, -1.7), _big, text="too big!", s=0.35, col=(255,236,140))
        return S, summer_sky(T), 'sum'
    if si == 7:
        S = mk((lerp(0.0, 0.6, p), 3.4, 8.2), (0.4, 3.4, -1), t); street(S, t)
        g = ease(min(1, t/(DUR[7]*0.85)))
        kid(S, (-1.6, 0, 0.0), t, 1.0, anim='hands', mood='happy', phase=1.0, **GRAN)
        kid(S, (1.4, 0, 0.0), t, 0.95, anim='hands', mood='joy', phase=0.3, hat=None, **HERO)
        S.add((-1.6, 1.85, 0.2), _needles, s=1.0)
        S.add((0.0, 1.0+0.5*g, 0.4), _hat, s=0.3+0.5*g, kind='knit', col=(255,255,255))
        S.add((-0.4, 0, 0.9), _yarn, s=1.0)
        S.add((0.0, 5.6, -0.4), _breeze, s=0.75, t=t, mood='calm' if g < 1 else 'happy', shiver=0.4*(1-g))
        if g >= 1: sparkle(S, (0.0, 1.5, 0.4), (t-DUR[7]*0.85)*1.5, col=(255,240,180))
        return S, summer_sky(T), 'sum'
    if si == 8:
        S = mk((lerp(-0.4, 0.4, p), 4.4, 11.0), (0, 4.6, -1), t); street(S, t)
        S.add((0, 8.2, -0.6), _breeze, s=0.9, t=t, mood='happy', hat=('knit', (255,255,255), 1.0))
        pos = [(-4.2, 0.6), (-2.2, 1.6), (2.2, 1.6), (4.2, 0.6)]
        for k, (px, pz) in enumerate(pos):
            kind, col = THATS[k]; land = 0.6+k*0.25; q = ease(min(1, max(0, (t-land+0.8)/0.8)))
            got = t > land
            kid(S, (px, 0, pz), t, 1.1, anim='cheer' if got else 'hands', mood='joy', phase=k*1.3, hat=kind if got else None, hatcol=col, **TOWN[k])
            if not got: S.add((px, lerp(9.5, 3.0*1.1, q), pz+0.05), _hat, s=1.1, kind=kind, col=col, tilt=(1-q)*math.sin(t*8+k))
        kid(S, (0, 0, 2.4), t, 1.15, anim='cheer', mood='joy', phase=0.3, hat='beanie', hatcol=RED, **HERO)
        if t > 1.2: hearts(S, 0, 10.2, -0.6, t, 4)
        return S, summer_sky(T), 'sum'
    if si == 9:
        S = mk((0.3, 3.6, lerp(7.2, 6.4, ease(p))), (0.6, 3.8, 0), t); street(S, t)
        q = ease(min(1, max(0, (t-0.5)/1.0)))
        bx, by = lerp(4.0, 1.2, q), lerp(7.6, 5.6, q)
        on_kid = t < 0.9
        kid(S, (-1.0, 0, 0), t, 1.2, anim='wave' if not on_kid else 'idle', mood='smug' if not on_kid else 'happy', phase=0.3, hat='beanie' if on_kid else None, hatcol=RED, **HERO)
        S.add((bx, by, 0.2), _breeze, s=0.85, t=t, mood='happy', hat=None if on_kid else ('bobble', RED, 1.0))
        if not on_kid and (t % 1.6) > 1.0: S.add((bx+0.4, by+1.8, 0.3), _big, text="hee hee", s=0.35, col=(200,230,255))
        return S, summer_sky(T), 'sum'
    S = mk((0, 3.6, lerp(8.0, 7.4, ease(p))), (0.4, 4.0, -1), t); street(S, t)
    kid(S, (-1.2, 0, 0), t, 1.2, anim='cheer', mood='joy', phase=0.3, hat='beanie', hatcol=RED, **HERO)
    S.add((2.0, 5.6, 0.2), _breeze, s=1.0, t=t, mood='happy', hat=('knit', (255,255,255), 1.0))
    return S, summer_sky(T), 'sum'

def frame(si, t, p): return frame_generic(__import__(__name__), si, t, p)
def ending(img, t):
    chips(img, t, [("Red", (255,150,150)), ("Blue", (160,200,255)), ("Pink", (255,180,220)), ("Purple", (210,180,255)), ("Rainbow", (255,230,140)), ("Gold", (250,210,110))])
TESTPTS = [(0, 0.0), (0, 1.4), (1, 1.2), (2, 1.4), (3, 0.6), (3, 2.2), (4, 1.0), (4, 2.4), (5, 1.6), (6, 0.4), (6, 1.0), (7, 0.8), (7, 2.8), (8, 1.4), (9, 0.4), (9, 2.2), (10, 2.4)]

def audio():
    A = Audio(__import__(__name__)); S_ = START; tot = A.total
    sc = [523.3, 587.3, 659.3, 784, 880, 1046.5]
    groove(A, 0, S_[3], sc, [65.4, 87.3, 98, 65.4], 116, [[0,-1,2,-1,4,-1,2,-1,3,-1,1,-1,2,-1,-1,-1]], v=0.08)
    for k in range(4): whoosh(A, 0.4+k*0.12, 0.35); pop(A, 0.45+k*0.12, 0.2)
    whoosh(A, S_[1]+0.4, 0.5)
    k_ = ar(DUR[2]); A.put(A.sfx, lp(A.rng.standard_normal(len(k_)), 900)*0.08*(0.6+0.4*np.sin(k_*18)), S_[2])
    for j, f in enumerate((784, 988, 1175)): ding(A, S_[3]+1.4+j*0.12, f, 0.14)
    tension(A, S_[3]+1.0, S_[5]+0.3, 69.3, 0.1)
    for q in range(12):
        k = ar(0.05); A.put(A.sfx, hp(A.rng.standard_normal(len(k)), 3000)*0.12, S_[4]+1.2+q*0.11)
    for i, f in enumerate((440, 415, 392, 370)): A.put(A.mus, pluck(f, 0.9, 0.08), S_[5]+0.2+i*0.4)
    for q in range(4): pop(A, S_[6]+q*0.7, 0.28)
    groove(A, S_[7], tot, sc, [65.4, 87.3, 98, 65.4], 120,
           [[0,-1,2,-1,3,-1,4,-1,5,-1,4,-1,3,-1,2,-1], [3,-1,4,-1,5,-1,4,-1,3,-1,2,-1,0,-1,2,-1]], v=0.11)
    for j, f in enumerate((1046.5, 1318.5, 1568)): ding(A, S_[7]+DUR[7]*0.85+j*0.1, f, 0.16)
    for k in range(4): pop(A, S_[8]+0.6+k*0.25, 0.3)
    cheer(A, S_[8]+0.8, DUR[8]-0.9)
    whoosh(A, S_[9]+0.5, 0.4); pop(A, S_[9]+0.9, 0.3)
    for j, f in enumerate((1175, 1568, 1976)): ding(A, S_[10]+0.8+j*0.12, f, 0.16)
    finish_audio(A, f"{V3}/hats_mix.wav")

if __name__ == "__main__": main(__import__(__name__))
