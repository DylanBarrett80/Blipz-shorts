import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'engine'))
from common3 import *
from common3 import _fn, _char, _tag, _dot, _star, _heart, _big
from shadow_script import SCRIPT
GR['sunset'] = ((255,232,206), (244,180,170), 0.28, 1.12, 1.05, 0.22)
NAME = 'shadow'
CAPS = [l for l, _ in SCRIPT]
HOT = {"shadow", "animal", "sunset.", "mom's", "giraffe.", "dad's", "T-rex!", "mine?", "tiny", "duck.", "single", "day!",
       "waddled", "followed", "glowing", "firefly.", "shadow", "animals", "light!", "nobody", "played", "whole", "town",
       "dragon.", "Finally!", "YOUR"}
DUR = durations(NAME, 10, [3.4, 3.4, 3.4, 3.2, 3.0, 3.4, 3.2, 3.4, 3.2, 3.4])
START = list(np.cumsum([0]+DUR[:-1]))
HERO = dict(shirt=(250,160,60), hat='cap', hatcol=(220,60,70), hair=(110,60,35))
MOM = dict(shirt=(240,120,170), hat=None, hair=(120,70,40))
DAD = dict(shirt=(90,150,230), hat=None, hair=(60,40,30))
TOWN = [dict(shirt=(120,200,120), hat='beanie', hatcol=(250,200,60), hair=(235,200,90)),
        dict(shirt=(150,120,230), hat=None, hair=(40,35,45)),
        dict(shirt=(90,200,200), hat='cap', hatcol=(250,250,250), hair=(180,80,50)),
        dict(shirt=(250,210,90), hat=None, hair=(90,60,40)),
        dict(shirt=(240,140,90), hat=None, hair=(60,40,30))]
SH = (78,50,96)

def draw_sil(d, x, y, U, kind='duck', t=0.0, col=SH, sq=1.0):
    def E(cx, cy, rx, ry): d.ellipse([x+(cx-rx)*U, y-(cy+ry)*U*sq, x+(cx+rx)*U, y-(cy-ry)*U*sq], fill=col)
    def P(pts): d.polygon([(x+px*U, y-py*U*sq) for px, py in pts], fill=col)
    def L(x0, y0, x1, y1, w): d.line([x+x0*U, y-y0*U*sq, x+x1*U, y-y1*U*sq], fill=col, width=max(2, int(w*U)))
    b = math.sin(t*6)*0.08
    if kind == 'duck':
        E(0, 0.55+b, 0.6, 0.35); E(0.45, 1.05+b, 0.28, 0.28); P([(0.68, 1.1+b), (0.98, 1.02+b), (0.68, 0.95+b)]); P([(-0.6, 0.7+b), (-0.85, 0.9+b), (-0.5, 0.5+b)])
        L(-0.15, 0.25, -0.15, 0, 0.1); L(0.15, 0.25, 0.15, 0, 0.1)
    elif kind == 'giraffe':
        E(0, 2.6, 1.2, 0.6); P([(0.5, 2.8), (0.95, 2.7), (1.6+b, 5.4), (1.25+b, 5.5)])
        E(1.55+b, 5.55, 0.42, 0.26); L(1.4+b, 5.75, 1.35+b, 6.05, 0.08); L(1.6+b, 5.75, 1.6+b, 6.05, 0.08)
        for lx in (-0.8, -0.4, 0.4, 0.8): L(lx, 2.3, lx, 0, 0.16)
        L(-1.1, 2.7, -1.5, 2.0, 0.07)
    elif kind == 'trex':
        jaw = max(0, math.sin(t*5))*0.25
        E(0, 2.4, 1.3, 0.9); P([(-1.0, 2.7), (-3.2, 1.8+b), (-1.0, 2.0)])
        E(1.3, 3.5, 0.8, 0.55); P([(1.4, 3.3), (2.3, 3.4), (2.3, 3.05-jaw), (1.4, 2.9-jaw)])
        L(0.8, 2.4, 1.3, 2.0, 0.1); L(1.0, 2.2, 1.4, 1.9, 0.08)
        L(-0.4, 1.8, -0.5, 0, 0.35); L(0.4, 1.8, 0.4, 0, 0.35)
    elif kind == 'bunny':
        E(0, 0.8, 0.7, 0.7); E(0.5, 1.7, 0.45, 0.42); E(0.35+b, 2.6, 0.13, 0.55); E(0.7+b, 2.55, 0.13, 0.5); E(-0.75, 0.8, 0.2, 0.2)
    elif kind == 'cat':
        E(0, 1.0, 0.9, 0.55); E(0.9, 1.7, 0.5, 0.45); P([(0.55, 2.0), (0.65, 2.45), (0.85, 2.1)]); P([(1.0, 2.1), (1.2, 2.5), (1.3, 2.05)])
        d.arc([x-1.6*U, y-2.3*U*sq, x-0.6*U, y-0.9*U*sq], 90, 300, fill=col, width=max(2, int(0.15*U)))
        for lx in (-0.6, 0.6): L(lx, 0.8, lx, 0, 0.18)
    elif kind == 'elephant':
        E(0, 2.0, 1.4, 1.0); E(1.4, 2.6, 0.7, 0.65); E(1.1, 2.5, 0.55, 0.7)
        d.line([x+1.9*U, y-2.4*U*sq, x+2.2*U, y-1.6*U*sq, x+2.0*U+b*U, y-0.9*U*sq], fill=col, width=max(2, int(0.25*U)))
        for lx in (-0.9, -0.4, 0.5, 0.9): L(lx, 1.5, lx, 0, 0.3)
    elif kind == 'whale':
        E(0, 2.0, 2.0, 1.0); P([(-1.8, 2.0), (-3.0, 2.9+b), (-2.6, 2.0), (-3.0, 1.2-b)])
        for k in range(3): E(0.8+k*0.15, 3.3+k*0.35+b, 0.12+k*0.06, 0.12+k*0.06)
    elif kind == 'dragon':
        f = math.sin(t*5)
        E(0, 2.2, 1.3, 0.8); P([(-1.0, 2.5), (-3.0, 1.6), (-3.4, 2.2), (-1.0, 1.9)])
        P([(0.8, 2.4), (1.4, 3.8), (1.0, 3.9), (0.4, 2.6)]); E(1.5, 4.0, 0.6, 0.38); P([(1.9, 4.1), (2.5, 4.0), (1.9, 3.8)])
        P([(1.3, 4.3), (1.1, 4.9), (1.5, 4.4)]); P([(1.6, 4.3), (1.7, 4.9), (1.9, 4.3)])
        P([(-0.2, 2.8), (-1.6, 4.6+f*0.8), (-0.6, 4.0+f*0.5), (0.4, 4.8+f*0.8), (0.4, 2.8)])
        L(-0.5, 1.8, -0.6, 0, 0.3); L(0.5, 1.8, 0.6, 0, 0.3)
_sil = _fn(draw_sil)

def draw_firefly(d, x, y, U, t=0.0, mood='happy'):
    lw = max(2, int(U*0.06)); y = y+math.sin(t*3)*0.1*U
    fl = math.sin(t*40)
    for sg in (-1, 1):
        d.ellipse([x+sg*0.15*U-0.45*U, y-1.0*U-abs(fl)*0.15*U, x+sg*0.15*U+0.45*U, y-0.4*U], fill=(230,244,255), outline=OL, width=lw)
    g = 0.75+0.25*math.sin(t*4)
    ell(d, x-0.5*U, y-0.4*U, x+0.5*U, y+0.6*U, lerpc((255,230,90), (255,252,180), g), lw)
    ell(d, x-0.55*U, y-1.25*U, x+0.55*U, y-0.25*U, (90,80,120), lw)
    for sg in (-1, 1):
        d.line([x+sg*0.2*U, y-1.2*U, x+sg*0.45*U, y-1.65*U], fill=OL, width=lw); d.ellipse([x+sg*0.45*U-0.1*U, y-1.75*U, x+sg*0.45*U+0.1*U, y-1.55*U], fill=(255,236,120), outline=OL)
        ex, ey = x+sg*0.22*U, y-0.8*U; r = 0.14*U
        if mood == 'happy': d.arc([ex-r, ey-r*0.8, ex+r, ey+r], 200, 340, fill=(255,255,255), width=lw+1)
        else:
            d.ellipse([ex-r, ey-r*1.2, ex+r, ey+r*1.2], fill=(255,255,255)); d.ellipse([ex-r*0.5, ey-r*0.6, ex+r*0.5, ey+r*0.6], fill=K)
            if mood == 'sad': d.line([ex-r*1.2, ey-r*1.8-sg*0.05*U, ex+r*1.2, ey-r*1.8+sg*0.05*U], fill=(255,255,255), width=lw)
        d.ellipse([ex+sg*0.1*U-0.08*U, ey+0.2*U, ex+sg*0.1*U+0.08*U, ey+0.28*U], fill=(250,150,180))
    my = y-0.48*U
    if mood == 'sad': d.arc([x-0.12*U, my, x+0.12*U, my+0.12*U], 200, 340, fill=(255,255,255), width=lw)
    else: d.chord([x-0.14*U, my-0.06*U, x+0.14*U, my+0.12*U], 0, 180, fill=(255,140,160), outline=OL)
_ffly = _fn(draw_firefly)

_ss = {}
def sunset_sky(t, dark=0.0):
    key = round(dark, 1)
    if key not in _ss:
        top = lerpc((250,130,130), (40,36,90), key); bot = lerpc((255,214,150), (120,80,130), key)
        img = gradient(top, bot).copy(); d = ImageDraw.Draw(img)
        if key < 0.5:
            sx, sy = 540, 980
            for r, c in ((260, (255,200,150)), (190, (255,180,120)), (140, (255,150,90))): d.ellipse([sx-r, sy-r, sx+r, sy+r], fill=c)
        else:
            rng = np.random.default_rng(3)
            for i in range(90):
                x = rng.uniform(0, RW); y = rng.uniform(0, RH*0.5); r = rng.uniform(1.2, 2.6); d.ellipse([x-r, y-r, x+r, y+r], fill=(255,250,230))
        _ss[key] = img
    return _ss[key]

def warm_ground(cx, cz, par): return (236,190,150) if par else (226,178,140)
def park_ground(cx, cz, par): return (150,170,90) if par else (140,160,84)
_tree = _fn(draw_sumtree); _bush = _fn(draw_bush2)
def _house(d, x, y, k, **kw): draw_house(d, x, y, k, **kw)

WALLS = [(255,214,170), (250,190,190), (255,230,170), (230,200,250), (250,210,170)]
def street(S, t, dark=0.0):
    S.hills([(-100, lerpc((240,150,130), (70,50,100), dark), 20, 1)])
    S.ground(warm_ground, size=2.0, n=22)
    for i, x in enumerate((-16, -8, 0, 8, 16)):
        S.add((x*1.1, 0, -4.5), _house, w=8.6, h=6.2, wall=shd(WALLS[i], 1-0.35*dark), roof=(190,110,90), warm=dark > 0.4)
def wall_sil(S, x, kind, t, s=1.0, z=-4.35, y=0.0):
    S.add((x, y, z), _sil, s=s, kind=kind, t=t)
def mk(cam, tgt, t, dark=0.0):
    return Scene(cam, tgt, t, amb=lerpc((255,226,206), (200,180,230), dark), haze=lerpc((255,190,160), (80,60,110), dark), rain=0.0)

def build(si, t, p):
    T = START[si]+t
    if si == 0:
        S = mk((lerp(-0.2, 0.6, p), 3.8, lerp(12.5, 11.5, ease(p))), (0.4, 4.4, -2), t); street(S, t)
        row = [(-4.6, 'giraffe', TOWN[0]), (-0.8, 'trex', TOWN[1]), (3.0, 'elephant', TOWN[3])]
        for k, (x, kind, look) in enumerate(row):
            wall_sil(S, x+2.2, kind, t+k, 1.25)
            kid(S, (x, 0, 1.0), t, 1.05, anim='point' if k != 2 else 'hands', mood='joy' if k != 2 else 'shock', fx=-1 if k % 2 else 1, phase=k*1.2, **look)
        if t > 0.3: S.add((0, 10.4, -2), _big, text="?!", s=0.8, col=(255,236,140))
        return S, sunset_sky(T), 'sunset'
    if si == 1:
        half = DUR[1]*0.45; q = ease(min(1, max(0, (t-half+0.2)/0.6)))
        cx = lerp(-3.0, 3.4, q)
        S = mk((cx, 3.8, 9.0), (cx, 4.0, -2.5), t); street(S, t)
        wall_sil(S, -1.6, 'giraffe', t, 1.15); kid(S, (-3.6, 0, 1.0), t, 1.15, anim='wave', mood='happy', phase=0.8, **MOM)
        wall_sil(S, 5.2, 'trex', t, 1.3); kid(S, (2.6, 0, 1.0), t, 1.2, anim='flail' if q > 0.5 else 'idle', mood='joy', phase=1.6, **DAD)
        kid(S, (-0.4, 0, 2.6), t, 0.95, anim='cheer' if q > 0.5 else 'point', mood='joy', phase=0.3, fx=-1 if q < 0.5 else 1, **HERO)
        if q > 0.6: S.add((6.2, 7.0, -4.2), _big, text="ROAR!", s=0.5, col=(255,236,140))
        return S, sunset_sky(T), 'sunset'
    if si == 2:
        S = mk((0.5, 2.8, lerp(7.0, 6.2, ease(p))), (0.5, 2.4, -2.0), t); street(S, t)
        wall_sil(S, 1.8, 'duck', t*1.5, 1.3)
        kid(S, (-0.9, 0, 1.0), t, 1.05, anim='sad' if t > DUR[2]*0.55 else 'hands', mood='sad' if t > DUR[2]*0.55 else 'shock', phase=0.3, **HERO)
        if (t % 1.2) > 0.6: S.add((2.6, 2.8, -4.2), _big, text="quack", s=0.35, col=(255,236,140))
        return S, sunset_sky(T), 'sunset'
    if si == 3:
        x = lerp(-5, 5, p)
        S = mk((x+0.4, 3.0, 8.0), (x+1.2, 2.4, -1.5), t)
        S.hills([(-60, (240,170,130), 10, 3), (-90, (240,150,130), 18, 4)])
        S.ground(warm_ground, size=2.0, n=22)
        for k, px in enumerate(range(-14, 22, 6)): S.add((px, 0, -6), _tree, s=1.0, col=(110,170,90))
        S.add((x+2.6, 0.01, 0.6), _sil, s=0.9, kind='duck', t=t*2, sq=0.45)
        kid(S, (x, 0, 0.6), t, 1.0, anim='walk', mood='focus', phase=0.3, **HERO)
        return S, sunset_sky(T, 0.3), 'sunset'
    if si == 4:
        S = mk((lerp(0.8, 0.2, p), 3.4, lerp(8.4, 7.4, ease(p))), (0, 3.2, -2), t, 0.5)
        S.hills([(-60, (110,80,120), 10, 3)]); S.ground(park_ground, size=2.0, n=22)
        S.add((-1.2, 0, -2.6), _tree, s=1.5, col=(90,150,90))
        peek = ease(min(1, max(0, (t-0.4)/0.8)))
        fx_ = lerp(-1.2, 0.6, peek)
        S.add((fx_, 2.6, -1.9), _ffly, s=0.5, t=t, mood='calm'); S.glow((fx_, 2.6, -1.8), 2.4, (255,240,150), 0.7)
        kid(S, (2.8, 0, 0.8), t, 1.0, anim='reach', mood='shock', fx=-1, phase=0.3, **HERO)
        return S, sunset_sky(T, 0.6), 'night'
    if si == 5:
        S = mk((0.4, 3.0, lerp(7.6, 7.0, ease(p))), (0.6, 3.0, -2), t, 0.55)
        S.hills([(-60, (110,80,120), 10, 3)]); S.ground(park_ground, size=2.0, n=22)
        S.add((-3.4, 0, -3.0), _tree, s=1.5, col=(90,150,90))
        S.add((0, 0, -4.0), _house, w=7.6, h=5.6, wall=(240,214,170), roof=(170,100,90), warm=False)
        S.glow((0.6, 2.6, -3.8), 5.0, (255,240,170), 0.55)
        kinds = ['duck', 'bunny', 'cat', 'whale']; k = kinds[int(t/0.8) % 4]
        S.add((1.8, 0, -3.9), _sil, s=1.3 if k != 'whale' else 0.85, kind=k, t=t)
        S.add((-0.2, 2.0, 0.8), _ffly, s=0.55, t=t, mood='happy'); S.glow((-0.2, 2.0, 0.9), 2.2, (255,240,150), 0.7)
        kid(S, (-1.6, 0, 1.2), t, 1.0, anim='cheer' if t > 1.0 else 'hands', mood='joy', phase=0.3, **HERO)
        return S, sunset_sky(T, 0.6), 'night'
    if si == 6:
        S = mk((0.2, 2.2, lerp(4.4, 3.8, ease(p))), (0.0, 1.8, -1), t, 0.7)
        S.hills([(-60, (90,60,110), 10, 3)]); S.ground(park_ground, size=2.0, n=22)
        S.add((-2.4, 0, -3.0), _tree, s=1.4, col=(80,130,90))
        S.add((0.0, 1.3, -0.6), _ffly, s=0.85, t=t, mood='sad'); S.glow((0.0, 1.3, -0.5), 2.0, (255,240,150), 0.55)
        S.add((0.0, 0.0, -0.6), _bush, s=0.45, col=(70,130,80))
        return S, sunset_sky(T, 0.8), 'night'
    if si == 7:
        S = mk((lerp(-0.6, 0.6, p), 5.4, lerp(12.0, 11.0, ease(p))), (0, 5.4, -3), t, 0.8); street(S, t, 0.8)
        S.glow((0, 4.0, -4.2), 9.0, (255,232,170), 0.35)
        kinds = ['dragon', 'whale', 'elephant', 'giraffe', 'trex', 'bunny']
        for j, x in enumerate((-6.5, 0.0, 6.5)):
            k = kinds[(int(t/0.9)+j*2) % len(kinds)]
            wall_sil(S, x, k, t+j, 1.5 if k != 'whale' else 1.1, y=1.6)
        S.add((0, 7.2, -1.0), _ffly, s=0.6, t=t, mood='happy'); S.glow((0, 7.2, -0.9), 3.0, (255,240,150), 0.8)
        for k, (px, pz) in enumerate(((-5.0, 3.0), (-2.6, 3.8), (2.6, 3.8), (5.0, 3.0), (-7.0, 2.2))):
            kid(S, (px, 0, pz), t, 1.0, anim='cheer', mood='joy', phase=k*1.1, **TOWN[k])
        kid(S, (0.0, 0, 4.4), t, 1.05, anim='cheer', mood='joy', phase=0.3, **HERO)
        if t > 0.8: hearts(S, 0, 9.4, -1, t, 4)
        return S, sunset_sky(T, 0.8), 'night'
    if si == 8:
        S = mk((0.4, 3.8, lerp(9.0, 8.2, ease(p))), (0.6, 3.8, -2.5), t, 0.8); street(S, t, 0.8)
        S.glow((1.0, 3.5, -4.2), 7.0, (255,232,170), 0.35)
        grow = ease(min(1, t/0.9))
        wall_sil(S, 2.4, 'dragon' if t > 0.5 else 'duck', t, 0.6+0.6*grow if t > 0.5 else 1.0)
        S.add((-2.4, 4.4, 0.4), _ffly, s=0.55, t=t, mood='happy'); S.glow((-2.4, 4.4, 0.5), 2.4, (255,240,150), 0.7)
        kid(S, (-1.4, 0, 1.2), t, 1.1, anim='cheer' if t > 0.6 else 'hands', mood='joy', phase=0.3, **HERO)
        if t > DUR[8]*0.55: S.add((0.0, 6.0, 0.8), _big, text="FINALLY!", s=0.45, col=(255,236,140))
        return S, sunset_sky(T, 0.8), 'night'
    S = mk((0.2, 3.6, lerp(8.4, 7.8, ease(p))), (0.4, 3.8, -2.5), t, 0.8); street(S, t, 0.8)
    S.glow((1.0, 3.5, -4.2), 7.0, (255,232,170), 0.35)
    wall_sil(S, 2.2, 'dragon', t, 1.2)
    S.add((2.6, 4.6, 0.6), _ffly, s=0.55, t=t, mood='happy'); S.glow((2.6, 4.6, 0.7), 2.4, (255,240,150), 0.7)
    kid(S, (-1.6, 0, 1.2), t, 1.15, anim='cheer', mood='joy', phase=0.3, **HERO)
    return S, sunset_sky(T, 0.8), 'night'

def frame(si, t, p): return frame_generic(__import__(__name__), si, t, p)
def ending(img, t):
    chips(img, t, [("Dragon", (255,180,160)), ("Cat", (255,230,140)), ("Shark", (170,220,255)), ("Bunny", (255,200,230)), ("Dinosaur", (180,230,160)), ("Unicorn", (210,190,255))])
TESTPTS = [(0, 0.0), (0, 1.6), (1, 0.6), (1, 2.8), (2, 0.8), (2, 2.6), (3, 1.4), (4, 1.6), (5, 0.4), (5, 1.2), (5, 2.0), (6, 1.4), (7, 0.5), (7, 2.0), (8, 0.3), (8, 2.4), (9, 2.4)]

def audio():
    A = Audio(__import__(__name__)); S_ = START; tot = A.total
    sc = [523.3, 587.3, 659.3, 784, 880, 1046.5]
    groove(A, 0, S_[4], sc, [65.4, 87.3, 98, 65.4], 116, [[0,-1,2,-1,4,-1,2,-1,3,-1,1,-1,2,-1,-1,-1]], v=0.09)
    for k in range(5): pop(A, 0.3+k*0.15, 0.2)
    pop(A, S_[1]+0.3, 0.3); thud(A, S_[1]+DUR[1]*0.5, 0.7)
    for k in range(int(DUR[2]/1.2)+1):
        q = ar(0.12); A.put(A.sfx, np.sin(2*np.pi*(700-1500*q)*q)*np.exp(-q*12)*0.25, S_[2]+0.6+k*1.2)
    for k in range(int(DUR[3]/0.35)): pop(A, S_[3]+k*0.35, 0.12)
    tension(A, S_[4], S_[5]+0.3, 69.3, 0.1)
    for j, f in enumerate((1568, 1975.5, 2349.3)): ding(A, S_[4]+1.0+j*0.08, f, 0.12)
    for k in range(4): pop(A, S_[5]+k*0.8, 0.28)
    for i, f in enumerate((440, 415, 392, 370)): A.put(A.mus, pluck(f, 0.9, 0.08), S_[6]+0.2+i*0.4)
    groove(A, S_[7], tot, sc, [65.4, 87.3, 98, 65.4], 122,
           [[0,-1,2,-1,3,-1,4,-1,5,-1,4,-1,3,-1,2,-1], [3,-1,4,-1,5,-1,4,-1,3,-1,2,-1,0,-1,2,-1]], v=0.11)
    for k in range(int(DUR[7]/0.9)+1): pop(A, S_[7]+k*0.9, 0.25)
    cheer(A, S_[7]+0.3, DUR[7]-0.4)
    riser(A, S_[8], 0.6, 0.2); thud(A, S_[8]+0.6, 0.5)
    for j, f in enumerate((1175, 1568, 1976)): ding(A, S_[8]+DUR[8]*0.55+j*0.1, f, 0.15)
    for j, f in enumerate((1175, 1568, 1976)): ding(A, S_[9]+0.5+j*0.12, f, 0.16)
    finish_audio(A, f"{V3}/shadow_mix.wav")

if __name__ == "__main__": main(__import__(__name__))
