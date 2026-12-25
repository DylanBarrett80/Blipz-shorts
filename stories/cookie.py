import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'engine'))
from common3 import *
from common3 import _fn, _char, _tag, _dot, _star, _heart, _big
from cookie_script import SCRIPT
NAME = 'cookie'
CAPS = [l for l, _ in SCRIPT]
HOT = {"Christmas", "cookies", "run", "away.", "jumped", "MY", "hand!", "Grandma's,", "mayor's,", "Santa's", "plate!",
       "marching", "door.", "tiny", "mouse", "Santa", "hat!", "nobody", "share", "whole", "town", "party", "cookie", "crumb", "him!", "YOUR"}
DUR = durations(NAME, 9, [3.2, 3.0, 3.9, 3.0, 3.2, 3.2, 3.4, 3.6, 3.4])
START = list(np.cumsum([0]+DUR[:-1]))
HERO = dict(shirt=(110,180,250), hat='beanie', hatcol=(232,64,84), hair=(110,60,35))
TOWN = [dict(shirt=(120,200,120), hat='beanie', hatcol=(250,200,60), hair=(235,200,90)),
        dict(shirt=(150,120,230), hat=None, hair=(40,35,45)),
        dict(shirt=(240,110,130), hat='cap', hatcol=(90,150,240), hair=(180,80,50)),
        dict(shirt=(90,200,200), hat=None, hair=(60,40,30)),
        dict(shirt=(250,210,90), hat='beanie', hatcol=(170,120,230), hair=(90,60,40))]
GRANDMA = dict(shirt=(200,110,170), hat=None, hair=(225,225,235), pants=(110,80,120))
MAYOR = dict(shirt=(70,70,110), hat=None, hair=(200,200,210))
CK = (200,124,62); ICE = (255,255,255)

def draw_cookie(d, x, y, U, t=0.0, run=0.0, mood='happy', ph=0.0, wave=False):
    """Gingerbread cookie, feet at (x, y). run 0..1 = running legs/arms."""
    lw = max(2, int(U*0.07)); b = abs(math.sin(t*12+ph))*0.14*U*run; y0 = y-b
    for sg in (-1, 1):
        a = sg*0.15+math.sin(t*12+ph+(0 if sg < 0 else math.pi))*0.6*run
        capsule(d, x+sg*0.24*U, y0-0.62*U, 0.5*U, 0.34*U, a, CK, lw)
    for sg in (-1, 1):
        if wave and sg > 0: a = math.pi*0.85+math.sin(t*10)*0.3
        else: a = sg*(math.pi*0.62+math.sin(t*12+ph+sg)*0.35*run)
        ex, ey = capsule(d, x+sg*0.36*U, y0-1.1*U, 0.5*U, 0.3*U, a, CK, lw)
        d.line([ex-0.08*U, ey-0.06*U, ex+0.08*U, ey+0.06*U], fill=ICE, width=max(2, lw))
    ell(d, x-0.5*U, y0-1.35*U, x+0.5*U, y0-0.42*U, CK, lw)
    for k, c in enumerate(((232,64,84), (70,170,110), (232,64,84))):
        cy = y0-1.15*U+k*0.24*U; d.ellipse([x-0.08*U, cy-0.08*U, x+0.08*U, cy+0.08*U], fill=c, outline=ICE, width=max(1, lw//2))
    hx, hy = x, y0-1.68*U
    ell(d, hx-0.45*U, hy-0.42*U, hx+0.45*U, hy+0.38*U, CK, lw)
    d.arc([hx-0.36*U, hy-0.34*U, hx+0.36*U, hy+0.32*U], 200, 340, fill=ICE, width=max(2, lw))
    for sg in (-1, 1):
        ex, ey = hx+sg*0.16*U, hy-0.04*U
        r = 0.075*U*(1.6 if mood == 'shock' else 1)
        if mood == 'shock': d.ellipse([ex-r-lw*0.6, ey-r-lw*0.6, ex+r+lw*0.6, ey+r+lw*0.6], fill=ICE)
        d.ellipse([ex-r, ey-r, ex+r, ey+r], fill=K)
        d.ellipse([ex+sg*0.12*U-0.06*U, hy+0.1*U, ex+sg*0.12*U+0.06*U, hy+0.17*U], fill=(255,150,160))
    if mood == 'shock': d.ellipse([hx-0.08*U, hy+0.1*U, hx+0.08*U, hy+0.26*U], fill=K)
    else: d.arc([hx-0.17*U, hy+0.0*U, hx+0.17*U, hy+0.24*U], 20, 160, fill=ICE, width=max(2, lw))
_cookie = _fn(draw_cookie)

def draw_mouse(d, x, y, U, t=0.0, mood='happy', crumb=False, wave=False):
    """Tiny mouse in a Santa hat, feet at (x, y)."""
    lw = max(3, int(U*0.06)); g = (178,176,196); pk = (255,182,204); y = y-abs(math.sin(t*4))*0.05*U
    tx = x+0.6*U
    d.line([tx, y-0.4*U, tx+0.6*U, y-0.7*U+math.sin(t*5)*0.15*U, tx+1.0*U, y-1.2*U], fill=OL, width=lw*3, joint='curve')
    d.line([tx, y-0.4*U, tx+0.6*U, y-0.7*U+math.sin(t*5)*0.15*U, tx+1.0*U, y-1.2*U], fill=pk, width=lw)
    ell(d, x-0.72*U, y-1.45*U, x+0.72*U, y, g, lw)
    d.ellipse([x-0.42*U, y-1.05*U, x+0.42*U, y-0.12*U], fill=(232,230,240))
    for sg in (-1, 1): ell(d, x+sg*0.38*U-0.26*U, y-0.18*U, x+sg*0.38*U+0.26*U, y+0.06*U, pk, lw)
    hx, hy = x, y-1.9*U
    for sg in (-1, 1):
        ex, ey = hx+sg*0.72*U, hy-0.55*U
        ell(d, ex-0.52*U, ey-0.52*U, ex+0.52*U, ey+0.52*U, g, lw)
        d.ellipse([ex-0.32*U, ey-0.32*U, ex+0.32*U, ey+0.32*U], fill=pk)
    ell(d, hx-0.78*U, hy-0.72*U, hx+0.78*U, hy+0.62*U, g, lw)
    for sg in (-1, 1):
        ex, ey = hx+sg*0.3*U, hy-0.08*U; r = 0.2*U
        if mood == 'happy': d.arc([ex-r, ey-r*0.8, ex+r, ey+r], 200, 340, fill=K, width=lw+1)
        else:
            d.ellipse([ex-r, ey-r*1.2, ex+r, ey+r*1.2], fill=K)
            d.ellipse([ex-r*0.55, ey-r*0.85, ex-r*0.05, ey-r*0.3], fill=(255,255,255))
            d.ellipse([ex+r*0.2, ey+r*0.3, ex+r*0.5, ey+r*0.6], fill=(255,255,255))
            if mood == 'sad': d.line([ex-r*1.3, ey-r*2.0-sg*0.07*U, ex+r*1.3, ey-r*2.0+sg*0.07*U], fill=K, width=lw)
        d.ellipse([ex+sg*0.16*U-0.14*U, ey+0.3*U, ex+sg*0.16*U+0.14*U, ey+0.44*U], fill=(255,160,190))
    d.ellipse([hx-0.11*U, hy+0.2*U, hx+0.11*U, hy+0.38*U], fill=(240,110,150), outline=OL, width=max(2, lw//2))
    for sg in (-1, 1):
        for k in (-1, 1): d.line([hx+sg*0.2*U, hy+0.32*U, hx+sg*0.75*U, hy+0.32*U+k*0.12*U], fill=OL, width=max(2, lw//2))
    if mood == 'sad':
        d.arc([hx-0.15*U, hy+0.42*U, hx+0.15*U, hy+0.62*U], 200, 340, fill=K, width=lw)
        ty = hy+0.25*U+((t*0.8) % 1)*0.4*U; d.ellipse([hx+0.42*U, ty, hx+0.56*U, ty+0.2*U], fill=(120,190,255))
    else: d.arc([hx-0.18*U, hy+0.3*U, hx+0.18*U, hy+0.56*U], 20, 160, fill=K, width=lw)
    # Santa hat
    sw = math.sin(t*3)*0.12*U
    poly(d, [(hx-0.6*U, hy-0.5*U), (hx+0.6*U, hy-0.5*U), (hx+0.75*U+sw, hy-1.7*U)], (226,50,64), lw)
    rr(d, hx-0.72*U, hy-0.68*U, hx+0.72*U, hy-0.38*U, 0.14*U, (255,255,255), lw, shade=False, gloss=False)
    ell(d, hx+0.75*U+sw-0.2*U, hy-1.9*U, hx+0.75*U+sw+0.2*U, hy-1.5*U, (255,255,255), lw)
    if crumb:
        ell(d, x-1.05*U, y-1.25*U, x-0.55*U, y-0.8*U, CK, lw)
    if wave: capsule(d, x+0.55*U, y-1.1*U, 0.55*U, 0.26*U, math.pi*0.8+math.sin(t*9)*0.3, g, lw)
_mouse = _fn(draw_mouse)

def draw_sled(d, x, y, U):
    lw = max(3, int(U*0.05))
    d.line([x-1.3*U, y, x+1.2*U, y], fill=OL, width=lw*3); d.line([x-1.3*U, y, x+1.2*U, y], fill=(90,90,110), width=lw)
    d.arc([x-1.7*U, y-0.8*U, x-0.9*U, y], 90, 270, fill=(90,90,110), width=lw*2)
    for sx in (-0.8, 0.7): d.line([x+sx*U, y, x+sx*U, y-0.4*U], fill=(90,90,110), width=lw*2)
    rr(d, x-1.4*U, y-0.7*U, x+1.4*U, y-0.38*U, 0.1*U, (226,50,64), lw)
_sled = _fn(draw_sled)
def draw_plate(d, x, y, U, milk=False, n=0):
    lw = max(2, int(U*0.05))
    if milk:
        rr(d, x+0.55*U, y-0.95*U, x+0.95*U, y-0.05*U, 0.06*U, (250,250,255), lw, shade=False, gloss=False)
    ell(d, x-0.75*U, y-0.2*U, x+0.75*U, y+0.1*U, (250,250,255), lw)
    for k in range(n): ell(d, x-0.35*U+k*0.25*U, y-0.32*U, x-0.05*U+k*0.25*U, y-0.05*U, CK, lw)
_plate = _fn(draw_plate)
def draw_table(d, x, y, U, L=2.0, h=1.6):
    lw = max(3, int(U*0.05)); wood = (170,110,70)
    for sx in (-L+0.3, L-0.3): rr(d, x+sx*U-0.12*U, y-h*U, x+sx*U+0.12*U, y, 0.04*U, shd(wood), lw, shade=False, gloss=False)
    rr(d, x-L*U, y-h*U-0.25*U, x+L*U, y-h*U+0.05*U, 0.06*U, wood, lw)
    d.rectangle([x-L*U+lw, y-h*U-0.05*U, x+L*U-lw, y-h*U+0.02*U], fill=(232,64,84))
_table = _fn(draw_table)
_snowh = _fn(draw_snowhouse); _pine = _fn(draw_snowpine)
def _tophat(d, x, y, k, s=1.0):
    U = k*s; lw = max(2, int(U*0.05))
    rr(d, x-0.42*U, y-1.1*U, x+0.42*U, y-0.05*U, 0.06*U, (40,36,56), lw, shade=False, gloss=False)
    d.rectangle([x-0.42*U+lw, y-0.35*U, x+0.42*U-lw, y-0.2*U], fill=(220,70,80))
    ell(d, x-0.72*U, y-0.14*U, x+0.72*U, y+0.08*U, (40,36,56), lw)

def day_ground(cx, cz, par): return (246,250,255) if par else (232,238,252)
def street(S, t):
    S.hills([(-100, (214,228,250), 20, 1), (-80, (232,240,255), 12, 2)])
    S.ground(day_ground, size=2.0, n=24)
    walls = [(250,190,190), (190,220,250), (250,230,160), (190,240,200), (230,200,250), (250,210,170)]
    for i, x in enumerate((-20, -11, -2, 7, 16, 25)): S.add((x, 0, -10), _snowh, wall=walls[i], warm=False)
    for x in (-24, -15.5, 11.5, 20.5): S.add((x, 0, -7.5), _pine, s=1.0)
def mk(cam, tgt, t): return Scene(cam, tgt, t, amb=(255,253,250), haze=(214,230,250), rain=0.0)
def arc(a, b, q, h=2.0):
    q = min(1, max(0, q)); return (lerp(a[0], b[0], q), lerp(a[1], b[1], q)+math.sin(math.pi*q)*h, lerp(a[2], b[2], q))
def cookie(S, pos, t, s=0.8, run=0.0, mood='happy', ph=0.0, wave=False, shadow=True):
    if shadow and pos[1] < 0.4: S.shadow((pos[0], 0, pos[2]), 0.55*s)
    S.add(pos, _cookie, s=s, t=t, run=run, mood=mood, ph=ph, wave=wave)
def escape(S, t, t0, hand, z, dirx=1, s=0.55, back=False):
    """Cookie held at hand until t0, then leaps to the ground and runs off."""
    q = t-t0
    if q < 0: cookie(S, (hand[0], hand[1]-0.4, hand[2]+0.05), t, s=s, shadow=False); return False
    if q < 0.45: cookie(S, arc((hand[0], hand[1]-0.4, hand[2]+0.05), (hand[0]+dirx*1.4, 0, z), q/0.45, 1.2), t, s=s, run=0.5, mood='shock'); return True
    if back: cookie(S, (hand[0]+dirx*1.4, 0, z-(q-0.45)*2.6), t, s=s, run=1.0, ph=1.0); return True
    cookie(S, (hand[0]+dirx*(1.4+(q-0.45)*3.2), 0, z), t, s=s, run=1.0, ph=1.0); return True

def build(si, t, p):
    T = START[si]+t; sky = summer_sky(T)
    if si == 0:
        S = mk((lerp(-0.3, 0.3, p), 3.6, lerp(9.0, 8.2, ease(p))), (0, 3.4, -1), t); street(S, t)
        for k, (px, pz) in enumerate([(-4.2, -1.6), (4.2, -1.6), (-2.4, -3.0)]):
            kid(S, (px, 0, pz), t, 1.0, anim='point', mood='shock', phase=k*1.2, fx=1 if px < 0 else -1, **TOWN[k])
        kid(S, (0, 0, 1.4), t, 1.15, anim='hands', mood='shock', phase=0.3, **HERO)
        for k in range(6):
            x = -6.5+((t*2.4+k*2.2) % 13.0); z = 2.8 if k % 2 else 0.2
            cookie(S, (x, 0, z), t, s=0.8, run=1.0, ph=k*1.3)
        if t > 0.3: S.add((0, 8.4, -2), _big, text="?!", s=0.8, col=(255,236,140))
        return S, sky, 'sum'
    if si == 1:
        S = mk((0.6, 3.0, lerp(6.4, 5.8, ease(p))), (0.6, 2.8, -1), t); street(S, t)
        hp_ = hands((0, 0, 0), 1.25, 'point', 1)[1]
        go = t > 1.4
        kid(S, (0, 0, 0), t, 1.25, anim='flail' if go else 'point', mood='shock' if go else 'happy', phase=0.3, fx=1, **HERO)
        escape(S, t, 1.4, (hp_[0]-0.6, hp_[1], hp_[2]), -0.6, 1, s=0.7, back=True)
        if go: S.add((0.6, 6.0, 0.4), _big, text="HEY!", s=0.55, col=(255,236,140))
        return S, sky, 'sum'
    if si == 2:
        S = mk((lerp(-0.2, 0.2, p), 3.0, 9.2), (0.2, 2.6, -1), t); street(S, t)
        n = DUR[2]/3; seg = min(2, int(t/n)); tt = t-seg*n
        gh = hands((-3.0, 0, 0), 1.1, 'point', 1)[1]
        escape(S, t, 0.4, gh, 1.0, 1, s=0.5)
        kid(S, (-3.0, 0, 0), t, 1.1, anim='flail' if t > 0.4 else 'point', mood='shock' if t > 0.4 else 'happy', phase=0.5, fx=1, **GRANDMA)
        mh = hands((0.0, 0, -0.6), 1.15, 'point', 1)[1]
        escape(S, t, n+0.4, mh, 0.4, 1, s=0.5)
        mm = t > n+0.4
        kid(S, (0.0, 0, -0.6), t, 1.15, anim='flail' if mm else 'point', mood='shock' if mm else 'smug', phase=1.3, fx=1, **MAYOR)
        S.add((0.0, 3.0*1.15, -0.55), _tophat, s=1.15)
        S.add((3.4, 0, 0.0), _table, s=0.75, L=1.6, h=1.5)
        S.add((3.2, 1.35, 0.1), _plate, s=0.9, milk=True)
        S.add((3.4, 0.0, 0.15), _tag, text="FOR SANTA", s=0.7, col=(255,236,140))
        q3 = t-(2*n+0.3)
        for k in range(3):
            if q3 < 0: cookie(S, (2.85+k*0.32, 1.35, 0.12+k*0.01), t, s=0.32, shadow=False)
            else:
                qq = q3-k*0.15
                if qq < 0.45: cookie(S, arc((2.85+k*0.32, 1.35, 0.12), (4.6+k*0.5, 0, 0.8), max(0, qq)/0.45, 1.0), t, s=0.4, run=0.5, mood='shock')
                else: cookie(S, (4.6+k*0.5+(qq-0.45)*3, 0, 0.8), t, s=0.4, run=1.0, ph=k)
        tgt = [(-3.0, 0), (0.0, -0.6), (3.4, 0.0)][seg]
        S.add((max(-2.2, min(2.2, tgt[0])), 6.4, tgt[1]), _big, text=["GRANDMA!", "MAYOR!", "SANTA'S!"][seg], s=0.5, col=(255,236,140))
        return S, sky, 'sum'
    if si == 3:
        S = mk((lerp(3.2, 2.8, p), 2.6, 5.8), (1.6, 1.8, -3.5), t); street(S, t)
        S.add((0.2, 0, -7.5), _snowh, wall=(190,220,250), warm=False)
        kid(S, (0.2, 0, -5.6), t, 1.0, anim='hands' if t > 1.0 else 'idle', mood='shock', phase=0.3, **HERO)
        q = ease(min(1, t/(DUR[3]*0.85))); lead = lerp(4.8, -0.8, q)
        for k in range(4):
            x = lead+k*0.85; z = -3.4+(0.3 if k % 2 else 0)
            cookie(S, (x, 0, z), t, s=0.7, run=0.7, ph=k*0.9)
        sx = lead+4*0.85+1.0
        S.shadow((sx, 0, -3.3), 1.0)
        S.add((sx, 0.0, -3.3), _sled, s=0.6)
        S.add((sx, 0.38, -3.28), _mouse, s=0.4, t=t, mood='calm')
        return S, sky, 'sum'
    if si == 4:
        S = mk((0.0, 2.2, lerp(5.2, 4.6, ease(p))), (0.0, 1.9, -1), t); street(S, t)
        S.add((0.0, 0.0, -1.0), _sled, s=1.0)
        S.add((0.0, 0.62, -0.98), _mouse, s=0.9, t=t, mood='calm' if t < 1.4 else 'happy', wave=t > 1.4)
        for k, sx in enumerate((-2.4, 2.4)): cookie(S, (sx, 0, -1.4), t, s=0.75, wave=True, ph=k)
        if t < 1.0: sparkle(S, (0.0, 2.2, -0.8), t*1.0, col=(255,255,255))
        return S, sky, 'sum'
    if si == 5:
        S = mk((0.2, 2.0, lerp(4.4, 3.9, ease(p))), (0.0, 1.7, -1), t); street(S, t)
        S.add((0.0, 0.0, -1.0), _mouse, s=0.95, t=t*0.3, mood='sad', crumb=True)
        return S, sky, 'sum'
    if si == 6:
        S = mk((lerp(-0.6, 0.6, p), 4.0, lerp(10.6, 9.8, ease(p))), (0, 3.0, -2), t); street(S, t)
        pos = [(-5.0, -1.4), (-3.4, 1.4), (3.4, 1.4), (5.0, -1.4), (-1.6, -2.6), (1.6, -2.6)]
        for k, (px, pz) in enumerate(pos[:4]):
            kid(S, (px, 0, pz), t, 1.05, anim='cheer', mood='joy', phase=k*1.1, fx=-1 if px > 0 else 1, **(TOWN[k] if k != 1 else GRANDMA))
        kid(S, (pos[4][0], 0, pos[4][1]), t, 1.05, anim='cheer', mood='joy', phase=2.0, **MAYOR)
        S.add((pos[4][0], 3.0*1.05+abs(math.sin(t*5+2.0))*0.4*1.05, pos[4][1]+0.05), _tophat, s=1.05)
        kid(S, (pos[5][0], 0, pos[5][1]), t, 1.05, anim='cheer', mood='joy', phase=0.7, **TOWN[4])
        S.add((0, 0, 0), _table, s=1.0, L=3.0, h=1.5)
        for k, px in enumerate((-2.2, -1.1, 1.1, 2.2)): S.add((px, 1.5, 0.05), _plate, s=0.8, n=3)
        S.add((0, 1.5+abs(math.sin(t*5))*0.3, 0.1), _mouse, s=0.55, t=t, mood='happy', wave=True)
        for k, px in enumerate((-2.6, -1.6, 1.6, 2.6)):
            cookie(S, (px, 1.5+abs(math.sin(t*6+k))*0.4, 0.2), t, s=0.45, wave=bool(k % 2), ph=k, shadow=False)
        kid(S, (-2.4, 0, 3.0), t, 1.1, anim='cheer', mood='joy', phase=0.3, **HERO)
        for k in range(18):
            rng = (k*37 % 11)/11.0
            S.add((-7+k*0.82, 9-((t*1.6+rng*6) % 8), -1+rng*2), _dot, size=0.12, col=[(255,90,120), (255,220,80), (90,200,255), (120,220,120)][k % 4])
        if t > 0.8: hearts(S, 0, 7.6, -1, t, 4)
        return S, sky, 'sum'
    if si == 7:
        S = mk((0.4, 3.0, lerp(7.2, 6.6, ease(p))), (0.4, 2.6, -1), t); street(S, t)
        S.add((2.6, 0, -0.8), _mouse, s=0.6, t=t, mood='happy', crumb=t > 2.4, wave=t > 1.4)
        hp_ = hands((-1.2, 0, 0.4), 1.15, 'point', 1)[1]
        go = escape(S, t, 0.7, hp_, 0.2, 1, s=0.6) if t < 1.4 else False
        if t >= 1.4: cookie(S, (1.4, 0, -0.6), t, s=0.6, wave=True)
        kid(S, (-1.2, 0, 0.4), t, 1.15, anim='point' if t < 0.7 else ('cheer' if t > 1.6 else 'flail'), mood='joy', phase=0.3, fx=1, **HERO)
        if t > 2.0: S.add((2.6, 5.0, -0.6), _big, text="CRUMB!", s=0.4, col=(255,236,140))
        return S, sky, 'sum'
    S = mk((0.2, 3.6, lerp(7.6, 7.0, ease(p))), (0.2, 2.2, -1), t); street(S, t)
    kid(S, (-1.6, 0, 0.0), t, 1.1, anim='cheer', mood='joy', phase=0.3, **HERO)
    S.add((1.4, 0, -0.2), _mouse, s=0.6, t=t, mood='happy', wave=True)
    for k, px in enumerate((0.0, 2.8)): cookie(S, (px, 0, 0.4), t, s=0.55, wave=True, ph=k)
    return S, sky, 'sum'

def frame(si, t, p): return frame_generic(__import__(__name__), si, t, p)
def ending(img, t):
    chips(img, t, [("Gingerbread", (210,160,110)), ("Sugar cookie", (255,200,230)), ("Chocolate chip", (200,170,140)),
                   ("Candy cane", (255,170,170)), ("Snickerdoodle", (255,230,140)), ("Peanut butter", (240,200,140))])
TESTPTS = [(0, 0.0), (0, 1.6), (1, 0.6), (1, 2.0), (2, 0.6), (2, 1.9), (2, 3.4), (3, 0.6), (3, 2.4), (4, 0.4), (4, 2.0), (5, 1.6), (6, 1.4), (7, 1.0), (7, 2.8), (8, 2.6)]

def audio():
    A = Audio(__import__(__name__)); S_ = START; tot = A.total
    sc = [523.3, 587.3, 659.3, 784, 880, 1046.5]
    groove(A, 0, S_[3], sc, [65.4, 87.3, 98, 65.4], 124, [[0,-1,2,-1,4,-1,2,-1,3,-1,1,-1,2,-1,-1,-1]], v=0.09)
    for k in range(int(S_[1]/0.2)): A.put(A.sfx, pluck(1568+(k % 3)*200, 0.06, 0.04), 0.05+k*0.2)  # tiny running feet
    pop(A, S_[1]+1.4, 0.4); whoosh(A, S_[1]+1.45, 0.3)
    for k in range(int(1.6/0.15)): A.put(A.sfx, pluck(1760, 0.05, 0.04), S_[1]+1.7+k*0.15)
    for k in range(3): pop(A, S_[2]+k*DUR[2]/3+0.4, 0.35); ding(A, S_[2]+k*DUR[2]/3+0.45, [988, 1175, 1568][k], 0.1)
    for k in range(int(DUR[3]/0.3)): thud(A, S_[3]+k*0.3, 0.12)  # marching
    tension(A, S_[3], S_[4]+0.3, 69.3, 0.1)
    riser(A, S_[4]-0.4, 0.5, 0.18); pop(A, S_[4]+0.1, 0.4)
    for j, f in enumerate((1568, 1975.5, 2349.3)): ding(A, S_[4]+0.2+j*0.08, f, 0.13)
    for i, f in enumerate((440, 415, 392, 370)): A.put(A.mus, pluck(f, 0.9, 0.08), S_[5]+0.2+i*0.5)
    groove(A, S_[6], tot, sc, [65.4, 87.3, 98, 65.4], 128,
           [[0,-1,2,-1,3,-1,4,-1,5,-1,4,-1,3,-1,2,-1], [3,-1,4,-1,5,-1,4,-1,3,-1,2,-1,0,-1,2,-1]], v=0.11)
    cheer(A, S_[6]+0.3, DUR[6]-0.4)
    for k in range(int(DUR[6]/0.25)): ding(A, S_[6]+k*0.25, [1568, 1975.5, 2349.3, 1975.5][k % 4], 0.05)
    pop(A, S_[7]+0.7, 0.35); ding(A, S_[7]+2.4, 1568, 0.12)
    for j, f in enumerate((1175, 1568, 1976)): ding(A, S_[8]+0.5+j*0.12, f, 0.16)
    finish_audio(A, f"{V3}/cookie_mix.wav")

if __name__ == "__main__": main(__import__(__name__))
