import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'engine'))
from common3 import *
from common3 import _fn, _char, _tag, _dot, _star, _heart, _big
from xtree_script import SCRIPT
NAME = 'xtree'
CAPS = [l for l, _ in SCRIPT]
HOT = {"Christmas", "tree", "decorates", "itself", "night.", "rubber", "ducks!", "pizza!", "tacos.", "spaghetti.", "socks!",
       "midnight,", "wiggle.", "tiny", "reindeer", "stuff!", "fly", "behind.", "every", "Santa", "notice", "whole", "town",
       "giant", "home!", "YOU"}
DUR = durations(NAME, 10, [3.4, 3.2, 3.6, 2.8, 3.0, 3.2, 3.2, 3.2, 3.2, 3.4])
START = list(np.cumsum([0]+DUR[:-1]))
HERO = dict(shirt=(110,180,250), hat='beanie', hatcol=(232,64,84), hair=(110,60,35))
TOWN = [dict(shirt=(120,200,120), hat='beanie', hatcol=(250,200,60), hair=(235,200,90)),
        dict(shirt=(150,120,230), hat=None, hair=(40,35,45)),
        dict(shirt=(240,140,90), hat='cap', hatcol=(90,150,240), hair=(180,80,50)),
        dict(shirt=(90,200,200), hat=None, hair=(60,40,30)),
        dict(shirt=(250,210,90), hat='beanie', hatcol=(170,120,230), hair=(90,60,40))]
DECOS = ['duck', 'pizza', 'taco', 'spaghetti', 'sock', 'donut', 'candy']

def deco(d, x, y, U, kind, seed=0):
    lw = max(2, int(U*0.05)); r = 0.42*U
    if kind == 'duck':
        ell(d, x-r, y-r*0.7, x+r, y+r*0.7, (255,220,60), lw); ell(d, x+r*0.2, y-r*1.3, x+r*1.0, y-r*0.5, (255,220,60), lw)
        d.polygon([(x+r*0.95, y-r*0.95), (x+r*1.4, y-r*0.85), (x+r*0.95, y-r*0.72)], fill=(250,140,40)); d.ellipse([x+r*0.55, y-r*1.05, x+r*0.7, y-r*0.9], fill=K)
    elif kind == 'pizza':
        poly(d, [(x-r, y-r), (x+r, y-r), (x, y+r*1.1)], (250,200,90), lw)
        d.line([x-r, y-r, x+r, y-r], fill=(200,130,60), width=lw*2)
        for ox, oy in ((-0.4, -0.5), (0.35, -0.45), (0.0, 0.2)): d.ellipse([x+(ox-0.17)*r, y+(oy-0.17)*r, x+(ox+0.17)*r, y+(oy+0.17)*r], fill=(220,60,60))
    elif kind == 'taco':
        d.chord([x-r-lw, y-r-lw, x+r+lw, y+r+lw], 180, 360, fill=OL)
        d.chord([x-r*0.9, y-r*0.55, x+r*0.9, y+r*0.3], 180, 360, fill=(110,200,90))
        d.chord([x-r*0.7, y-r*0.6, x-r*0.1, y], 180, 360, fill=(230,70,70))
        d.chord([x-r, y-r*0.75, x+r, y+r], 180, 360, fill=(250,206,100))
    elif kind == 'spaghetti':
        for j in range(4):
            d.arc([x-r+j*0.1*r, y-r+j*0.15*r, x+r-j*0.1*r, y+r*0.6], 20+j*40, 300+j*20, fill=(250,226,150), width=lw+1)
        d.ellipse([x-r*0.35, y-r*0.6, x+r*0.35, y+r*0.1], fill=(150,70,50), outline=OL)
    elif kind == 'sock':
        rr(d, x-r*0.45, y-r*1.2, x+r*0.25, y+r*0.3, 0.1*r, (230,64,80), lw, shade=False, gloss=False)
        rr(d, x-r*0.45, y, x+r*0.8, y+r*0.55, 0.25*r, (230,64,80), lw, shade=False, gloss=False)
        d.rectangle([x-r*0.4, y-r*1.15, x+r*0.2, y-r*0.85], fill=(255,255,255))
    elif kind == 'donut':
        ell(d, x-r, y-r, x+r, y+r, (250,150,190), lw); d.ellipse([x-r*0.35, y-r*0.35, x+r*0.35, y+r*0.35], fill=(40,90,60), outline=OL)
        for a in range(0, 360, 60): d.line([x+math.cos(math.radians(a))*0.65*r, y+math.sin(math.radians(a))*0.65*r, x+math.cos(math.radians(a+20))*0.75*r, y+math.sin(math.radians(a+20))*0.75*r], fill=(255,255,255), width=lw)
    else:
        d.arc([x-r*0.5, y-r*1.2, x+r*0.5, y-r*0.2], 180, 360, fill=OL, width=int(r*0.5)+lw); d.line([x+r*0.5, y-r*0.7, x+r*0.5, y+r], fill=OL, width=int(r*0.5)+lw)
        d.arc([x-r*0.5, y-r*1.2, x+r*0.5, y-r*0.2], 180, 360, fill=(240,60,60), width=int(r*0.5)); d.line([x+r*0.5, y-r*0.7, x+r*0.5, y+r], fill=(240,60,60), width=int(r*0.5))

SPOTS = [(-1.4, -1.2), (0.0, -1.5), (1.4, -1.2), (-0.9, -2.7), (0.9, -2.7), (-0.5, -3.9), (0.5, -3.9), (0.0, -5.0), (-1.9, -0.4), (1.9, -0.4)]
def draw_xtree(d, x, y, U, kind='duck', wig=0.0, t=0.0, lights=True, seed=0):
    lw = max(3, int(U*0.05)); x = x+math.sin(t*40)*wig*0.12*U
    rr(d, x-0.35*U, y-1.0*U, x+0.35*U, y, 0.06*U, (110,76,52), lw, shade=False, gloss=False)
    for i, (w, h, yy) in enumerate(((2.6, 2.4, -0.6), (2.1, 2.3, -2.1), (1.5, 2.2, -3.5))):
        poly(d, [(x-w*U, y+yy*U), (x+w*U, y+yy*U), (x, y+(yy-h)*U)], (52,150,90) if i % 2 == 0 else (60,166,100), lw)
    rng = np.random.default_rng(seed)
    if lights:
        for j in range(14):
            lx = x+rng.uniform(-1.8, 1.8)*U*(1-j/16); ly = y-rng.uniform(0.8, 5.0)*U
            on = math.sin(t*5+j) > -0.3
            c = [(255,90,90), (255,220,80), (120,200,255), (150,255,150)][j % 4]
            d.ellipse([lx-0.1*U, ly-0.1*U, lx+0.1*U, ly+0.1*U], fill=c if on else shd(c, 0.5))
    for i, (ox, oy) in enumerate(SPOTS[:8] if kind != 'all' else SPOTS):
        k = kind if kind not in ('all', 'mix') else DECOS[(i+seed) % len(DECOS)]
        deco(d, x+ox*U, y+oy*U, U, k)
    _star_draw(d, x, y-6.1*U, 0.55*U)
def _star_draw(d, x, y, r):
    pts = []
    for k in range(10):
        a = -math.pi/2+k*math.pi/5; rr_ = r if k % 2 == 0 else r*0.45
        pts.append((x+math.cos(a)*rr_, y+math.sin(a)*rr_))
    poly(d, pts, (255,220,70), max(2, int(r*0.12)))
_xtree = _fn(draw_xtree)

def draw_deer(d, x, y, U, t=0.0, mood='happy', sack=False, fly=0.0):
    lw = max(3, int(U*0.06)); y = y-math.sin(t*6)*0.08*U*(1+fly*2)
    br = (170,110,70); lb = (230,190,150)
    for sx in (-0.5, 0.5):
        rr(d, x+sx*U-0.12*U, y-0.7*U, x+sx*U+0.12*U, y, 0.06*U, shd(br, 0.85), lw, shade=False, gloss=False)
    ell(d, x-0.9*U, y-1.6*U, x+0.9*U, y-0.4*U, br, lw); ell(d, x-0.45*U, y-1.2*U, x+0.45*U, y-0.55*U, lb, max(2, lw-1))
    if sack:
        ell(d, x-1.9*U, y-1.7*U, x-0.7*U, y-0.3*U, (190,70,70), lw); d.line([x-1.3*U, y-1.7*U, x-1.3*U, y-2.0*U], fill=OL, width=lw)
    hx, hy = x, y-2.2*U
    for sg in (-1, 1):
        d.line([hx+sg*0.35*U, hy-0.6*U, hx+sg*0.7*U, hy-1.4*U], fill=(140,90,50), width=lw*2)
        d.line([hx+sg*0.55*U, hy-1.0*U, hx+sg*1.0*U, hy-1.1*U], fill=(140,90,50), width=lw*2)
        ell(d, hx+sg*0.9*U-0.25*U, hy-0.5*U, hx+sg*0.9*U+0.25*U, hy-0.1*U, br, lw)
    ell(d, hx-0.75*U, hy-0.7*U, hx+0.75*U, hy+0.7*U, br, lw)
    ell(d, hx-0.45*U, hy+0.05*U, hx+0.45*U, hy+0.65*U, lb, max(2, lw-1))
    nr = 0.2*U; glow = 0.5+0.5*math.sin(t*6)
    d.ellipse([hx-nr-lw, hy+0.2*U-nr-lw, hx+nr+lw, hy+0.2*U+nr+lw], fill=OL); d.ellipse([hx-nr, hy+0.2*U-nr, hx+nr, hy+0.2*U+nr], fill=lerpc((230,40,50), (255,90,90), glow))
    for sg in (-1, 1):
        ex, ey = hx+sg*0.32*U, hy-0.2*U; r = 0.17*U
        if mood == 'happy': d.arc([ex-r, ey-r*0.8, ex+r, ey+r], 200, 340, fill=K, width=lw+1)
        else:
            d.ellipse([ex-r, ey-r*1.2, ex+r, ey+r*1.2], fill=K); d.ellipse([ex-r*0.6, ey-r*0.85, ex-r*0.1, ey-r*0.3], fill=(255,255,255))
            if mood == 'sad': d.line([ex-r*1.2, ey-r*1.7-sg*0.06*U, ex+r*1.2, ey-r*1.7+sg*0.06*U], fill=K, width=lw)
        d.ellipse([ex+sg*0.12*U-0.1*U, ey+0.22*U, ex+sg*0.12*U+0.1*U, ey+0.32*U], fill=(250,150,170))
    my = hy+0.48*U
    if mood == 'sad': d.arc([hx-0.15*U, my, hx+0.15*U, my+0.15*U], 200, 340, fill=K, width=lw)
    else: d.chord([hx-0.17*U, my-0.08*U, hx+0.17*U, my+0.15*U], 0, 180, fill=(110,40,60), outline=OL)
_deer = _fn(draw_deer)

def draw_sleigh(d, x, y, U):
    c = (40,36,70)
    d.rounded_rectangle([x-1.2*U, y-0.6*U, x+0.8*U, y], 0.2*U, fill=c)
    d.line([x-1.4*U, y+0.15*U, x+1.0*U, y+0.15*U], fill=c, width=max(2, int(U*0.12)))
    d.ellipse([x-0.7*U, y-1.3*U, x+0.1*U, y-0.5*U], fill=c)
    for k in range(3):
        rx = x+1.6*U+k*1.3*U; d.ellipse([rx-0.5*U, y-0.9*U, rx+0.5*U, y-0.3*U], fill=c)
        d.line([rx+0.4*U, y-0.8*U, rx+0.7*U, y-1.3*U], fill=c, width=max(2, int(U*0.15)))
        d.line([rx-0.3*U, y-0.4*U, rx-0.4*U, y], fill=c, width=max(2, int(U*0.1))); d.line([rx+0.3*U, y-0.4*U, rx+0.4*U, y], fill=c, width=max(2, int(U*0.1)))
    d.line([x+0.8*U, y-0.4*U, x+4.6*U, y-0.7*U], fill=c, width=2)
_sleigh = _fn(draw_sleigh)

_snowh = _fn(draw_snowhouse); _pine = _fn(draw_snowpine)
def _clock(d, x, y, k): nametag(d, x, y, k*1.3, "12:00", (255,236,140))
def snow_ground(cx, cz, par): return (220,228,250) if par else (206,216,244)
def day_ground(cx, cz, par): return (246,250,255) if par else (232,238,252)

def street(S, t, day=False):
    S.hills([(-100, (150,160,210) if not day else (214,228,250), 20, 1), (-80, (180,190,230) if not day else (232,240,255), 12, 2)])
    S.ground(day_ground if day else snow_ground, size=2.0, n=24)
    walls = [(250,190,190), (190,220,250), (250,230,160), (190,240,200), (230,200,250), (250,210,170)]
    for i, x in enumerate((-20, -11, -2, 7, 16, 25)): S.add((x, 0, -10), _snowh, wall=walls[i], warm=not day)
    for x in (-24, -15.5, 11.5, 20.5): S.add((x, 0, -7.5), _pine, s=1.0)
    if not day: snowfall(S, t, n=60)
def mk(cam, tgt, t, day=False):
    if day: return Scene(cam, tgt, t, amb=(255,253,250), haze=(214,230,250), rain=0.0)
    return Scene(cam, tgt, t, amb=(232,230,255), haze=(70,70,130), rain=0.0)

def tree(S, pos, kind, t, s=1.0, wig=0.0, seed=0):
    S.add(pos, _xtree, s=s, kind=kind, t=t, wig=wig, seed=seed)
    S.glow((pos[0], pos[1]+3.0*s, pos[2]+0.3), 3.2*s, (255,210,140), 0.45)

def build(si, t, p):
    T = START[si]+t; sky = snow_sky(T) if si >= 3 else summer_sky(T)
    if si == 0:
        S = mk((lerp(-0.4, 0.4, p), 4.4, lerp(11.0, 10.0, ease(p))), (0, 4.6, -2), t, True); street(S, t, True)
        for k, (x, kind) in enumerate(((-5.4, 'sock'), (0.0, 'duck'), (5.4, 'pizza'))): tree(S, (x, 0, -3.5), kind, t, 1.05, seed=k)
        for k, (px, pz) in enumerate(((-4.2, 2.2), (-2.2, 3.4), (2.2, 3.4), (4.2, 2.2))):
            kid(S, (px, 0, pz), t, 1.05, anim='point' if k % 2 else 'flail', mood='joy' if k % 2 else 'shock', phase=k*1.3, fx=-1 if px > 0 else 1, **TOWN[k])
        if t > 0.3: S.add((0, 11.4, -4), _big, text="?!", s=0.9, col=(255,236,140))
        return S, sky, 'sum'
    if si == 1:
        half = DUR[1]*0.5; q = ease(min(1, max(0, (t-half+0.2)/0.6)))
        cx = lerp(-3.0, 4.0, q)
        S = mk((cx, 3.8, 8.4), (cx, 3.6, -2), t, True); street(S, t, True)
        tree(S, (-3.0, 0, -2.5), 'duck', t, 1.0)
        tree(S, (4.0, 0, -2.5), 'pizza', t, 1.0, seed=1)
        kid(S, (-0.8, 0, 0.6), t, 1.05, anim='point', mood='joy', fx=-1, phase=0.3, **HERO)
        kid(S, (6.2, 0, 0.6), t, 1.1, anim='cheer', mood='joy', phase=1.2, **TOWN[2])
        return S, sky, 'sum'
    if si == 2:
        S = mk((0.4, 3.8, lerp(9.0, 8.4, ease(p))), (0.4, 3.6, -2), t, True); street(S, t, True)
        n = 3; seg = min(2, int(t/(DUR[2]/n)))
        kind = ['taco', 'spaghetti', 'sock'][seg]; tt = t-seg*DUR[2]/n
        sc = 1.0+0.12*max(0, 1-tt*5)
        tree(S, (-0.6, 0, -2.5), kind, t, sc, seed=seg)
        if tt < 0.3: sparkle(S, (-0.6, 3.0, -2.0), tt*3, col=(255,240,180))
        kid(S, (2.6, 0, 0.8), t, 1.05, anim=['hands', 'flail', 'cheer'][seg], mood=['shock', 'shock', 'joy'][seg], fx=-1, phase=0.3, **HERO)
        S.add((-0.6, 8.6, -2.4), _big, text=["TACOS?!", "SPAGHETTI?!", "SOCKS?!"][seg], s=0.5, col=(255,236,140))
        return S, sky, 'sum'
    if si == 3:
        S = mk((lerp(0.8, 0.2, p), 3.6, lerp(8.6, 7.8, ease(p))), (0.0, 3.6, -2), t); street(S, t)
        w = min(1, t/1.2)
        tree(S, (-0.6, 0, -2.5), 'sock', t, 1.0, wig=w, seed=2)
        S.add((-0.6, 9.4, -2.4), _clock)
        kid(S, (2.8, 0, 0.8), t, 1.05, anim='reach', mood='scared', fx=-1, look=-1, phase=0.3, **HERO)
        return S, sky, 'night'
    if si == 4:
        S = mk((0.0, 3.6, lerp(8.4, 7.6, ease(p))), (-0.2, 3.8, -2), t); street(S, t)
        tree(S, (-0.6, 0, -2.6), 'sock', t, 1.0, wig=max(0, 1-t*1.5), seed=2)
        q = ease(min(1, max(0, (t-0.2)/0.6)))
        S.add((-0.4, lerp(1.0, 3.2, q)-math.sin(math.pi*q)*-1.2, -2.0), _deer, s=0.75, t=t, mood='calm', sack=True)
        if 0.2 < t < 1.2: sparkle(S, (-0.5, 3.8, -1.9), (t-0.2)*1.4, col=(255,240,180))
        kid(S, (2.8, 0, 0.8), t, 1.05, anim='flail', mood='shock', fx=-1, phase=0.3, **HERO)
        return S, sky, 'night'
    if si == 5:
        S = mk((0.2, 3.0, lerp(5.8, 5.2, ease(p))), (0.0, 3.0, -1), t); street(S, t)
        tree(S, (-3.0, 0, -3.0), 'sock', t, 1.0, seed=2)
        S.add((0.0, 0.6, -0.4), _deer, s=0.95, t=t, mood='sad', sack=True)
        mx = lerp(6.0, 14.0, p)
        S.add((mx, 11.5, -12), _sleigh, s=1.0)
        return S, sky, 'night'
    if si == 6:
        S = mk((lerp(-3, 3, p), 3.4, 8.0), (lerp(-3, 3, p), 3.2, -3), t); street(S, t)
        xs = [-8, -3, 2, 7, 12]
        for k, x in enumerate(xs): tree(S, (x, 0, -4.0), 'mix', t, 0.85, seed=k*2)
        hx = lerp(-9, 11, p); hop = abs(math.sin(t*6))
        S.add((hx, 0.4+hop*1.6, -1.6), _deer, s=0.8, t=t, mood='calm', sack=True)
        for k in range(4): S.add((hx-1.0-k*0.6, 1.2+hop*0.6, -1.6), _dot, size=0.09, col=(255,236,140))
        return S, sky, 'night'
    if si == 7:
        S = mk((lerp(-0.6, 0.6, p), 6.0, lerp(15.5, 14.0, ease(p))), (0, 6.4, -3), t); street(S, t)
        tree(S, (0, 0, -4.0), 'all', t, 1.8, seed=3)
        S.add((0.0, 11.4, -3.2), _deer, s=0.6, t=t, mood='happy')
        for k, (px, pz) in enumerate(((-5.2, 1.4), (-3.0, 2.8), (3.0, 2.8), (5.2, 1.4), (-6.8, -0.6))):
            kid(S, (px, 0, pz), t, 1.05, anim='cheer', mood='joy', phase=k*1.1, **TOWN[k])
        kid(S, (0.0, 0, 3.6), t, 1.1, anim='cheer', mood='joy', phase=0.3, **HERO)
        if t > 0.8: hearts(S, 0, 13.6, -3, t, 4)
        return S, sky, 'night'
    if si == 8:
        S = mk((0, 7.0, 12.0), (0, 9.4, -3), t); street(S, t)
        tree(S, (0, 0, -4.0), 'all', t, 1.8, seed=3)
        q = ease(min(1, t/DUR[8]))
        sx = lerp(-16, 6, q)
        S.add((sx, 17.0, -8), _sleigh, s=1.6)
        dq = ease(min(1, max(0, (t-0.8)/1.6)))
        dp = (lerp(0.0, sx+7.0, dq), lerp(11.4, 17.4, dq), lerp(-3.2, -8, dq))
        S.add(dp, _deer, s=0.8, t=t, mood='happy', fly=dq)
        for k in range(6): S.add((dp[0]-0.5*k*dq, dp[1]-0.4*k*dq, dp[2]), _dot, size=0.12, col=(255,236,140))
        for k, px in enumerate((-4.0, -1.6, 1.6, 4.0)):
            kid(S, (px, 0, 2.6), t, 1.0, anim='wave', mood='joy', phase=k*1.1, **TOWN[k])
        return S, sky, 'night'
    S = mk((0, 4.2, lerp(9.6, 8.8, ease(p))), (0, 4.6, -3), t); street(S, t)
    tree(S, (0, 0, -4.0), 'all', t, 1.3, seed=3)
    S.add((5.0, 12.0, -10), _sleigh, s=1.0)
    kid(S, (-2.0, 0, 0.8), t, 1.15, anim='cheer', mood='joy', phase=0.3, **HERO)
    kid(S, (2.4, 0, 0.6), t, 1.05, anim='wave', mood='joy', phase=1.1, **TOWN[0])
    return S, sky, 'night'

def frame(si, t, p): return frame_generic(__import__(__name__), si, t, p)
def ending(img, t):
    chips(img, t, [("Rubber ducks", (255,230,140)), ("Pizza", (255,190,150)), ("Candy canes", (255,180,200)), ("Dinosaurs", (180,230,160)), ("Donuts", (255,200,230)), ("Socks", (200,190,255))])
TESTPTS = [(0, 0.0), (0, 1.6), (1, 0.6), (1, 2.6), (2, 0.5), (2, 1.7), (2, 3.0), (3, 1.4), (4, 0.9), (5, 1.6), (6, 1.0), (6, 2.6), (7, 1.6), (8, 0.6), (8, 2.4), (9, 2.4)]

def audio():
    A = Audio(__import__(__name__)); S_ = START; tot = A.total
    sc = [659.3, 784, 880, 987.8, 1174.7, 1318.5]
    groove(A, 0, S_[3], sc, [82.4, 110, 98, 82.4], 120, [[0,-1,2,-1,4,-1,2,-1,3,-1,1,-1,2,-1,-1,-1]], v=0.09)
    for at in (0.2, 0.5): ding(A, at, 1318.5, 0.12)
    pop(A, S_[1]+0.3, 0.3); pop(A, S_[1]+DUR[1]*0.5, 0.3)
    for k in range(3): pop(A, S_[2]+k*DUR[2]/3+0.05, 0.35); ding(A, S_[2]+k*DUR[2]/3+0.1, [988, 1175, 1568][k], 0.12)
    tension(A, S_[3], S_[4]+0.3, 73.4, 0.12)
    for q in range(10):
        k = ar(0.05); A.put(A.sfx, hp(A.rng.standard_normal(len(k)), 2500)*0.15, S_[3]+0.4+q*0.2)
    riser(A, S_[4]-0.2, 0.5, 0.2); pop(A, S_[4]+0.3, 0.4)
    for j, f in enumerate((1568, 1975.5, 2349.3)): ding(A, S_[4]+0.4+j*0.08, f, 0.13)
    for i, f in enumerate((440, 415, 392, 370)): A.put(A.mus, pluck(f, 0.9, 0.08), S_[5]+0.2+i*0.4)
    groove(A, S_[6], tot, sc, [82.4, 110, 98, 82.4], 126,
           [[0,-1,2,-1,3,-1,4,-1,5,-1,4,-1,3,-1,2,-1], [3,-1,4,-1,5,-1,4,-1,3,-1,2,-1,0,-1,2,-1]], v=0.11)
    for k in range(int(DUR[6]/0.33)): ding(A, S_[6]+k*0.33, 2349.3 if k % 2 else 1975.5, 0.05)
    cheer(A, S_[7]+0.3, DUR[7]-0.4)
    for k in range(int(DUR[8]/0.25)): ding(A, S_[8]+k*0.25, [1568, 1975.5, 2349.3, 1975.5][k % 4], 0.06)
    for j, f in enumerate((1318.5, 1568, 1975.5)): ding(A, S_[9]+0.5+j*0.12, f, 0.16)
    finish_audio(A, f"{V3}/xtree_mix.wav")

if __name__ == "__main__": main(__import__(__name__))
