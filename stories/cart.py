import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'engine'))
from common3 import *
from common3 import _fn, _char, _tag, _dot, _star, _heart, _big
from cart_script import SCRIPT
NAME = 'cart'
CAPS = [l for l, _ in SCRIPT]
HOT = {"shopping", "carts", "zoom", "you", "inside.", "zoomed", "ME", "it!", "Mayor.", "Grandma.", "dog!", "grass!",
       "BOING!", "tiny", "baby", "kangaroo!", "pushed", "race!", "whole", "town", "ALWAYS", "wins!", "YOUR", "ride?"}
DUR = durations(NAME, 9, [3.2, 2.9, 4.0, 2.8, 3.0, 2.8, 3.2, 3.4, 3.2])
START = list(np.cumsum([0]+DUR[:-1]))
HERO = dict(shirt=(250,150,80), hat=None, hair=(120,70,40), pants=(70,90,150))
TOWN = [dict(shirt=(120,200,120), hat='beanie', hatcol=(240,110,130), hair=(235,200,90)),
        dict(shirt=(150,120,230), hat='cap', hatcol=(250,170,70), hair=(40,35,45)),
        dict(shirt=(240,110,130), hat=None, hair=(180,80,50)),
        dict(shirt=(90,180,230), hat='cap', hatcol=(230,70,80), hair=(90,60,40))]
MAYOR = dict(shirt=(70,70,110), hat=None, hair=(200,200,210))
GRAN = dict(shirt=(200,110,170), hat=None, hair=(228,228,238), pants=(110,80,120))
CARTC = [(230,70,80), (70,150,230), (250,180,60), (120,200,110), (190,120,230), (250,130,170)]

def rot(pts, cx, cy, a):
    c, s = math.cos(a), math.sin(a)
    return [(cx+(px-cx)*c-(py-cy)*s, cy+(px-cx)*s+(py-cy)*c) for px, py in pts]

# ---------- props ----------
def draw_cart(d, x, y, U, fx=1, col=(230,70,80), t=0.0, spin=0.0, grass=False, tilt=0.0):
    """Side view shopping cart. fx = direction of travel; the handle is at the back."""
    lw = max(3, int(U*0.06)); steel = (214,224,238); dark = (120,132,150)
    P = lambda pts: rot(pts, x, y, tilt)
    # wheels
    for wx in (-0.85, 0.85):
        cx, cy = P([(x+wx*U, y-0.28*U)])[0]
        ell(d, cx-0.28*U, cy-0.28*U, cx+0.28*U, cy+0.28*U, (60,60,72), lw)
        a = spin
        d.line([cx, cy, cx+math.cos(a)*0.2*U, cy+math.sin(a)*0.2*U], fill=(200,200,210), width=max(2, lw-1))
    # frame under basket
    for a0, a1 in (((-0.85, -0.5), (-0.95, -1.0)), ((0.85, -0.5), (0.95, -1.0))):
        p0, p1 = P([(x+a0[0]*U, y+a0[1]*U), (x+a1[0]*U, y+a1[1]*U)])
        d.line([p0, p1], fill=OL, width=lw+4); d.line([p0, p1], fill=dark, width=lw)
    p0, p1 = P([(x-1.0*U, y-0.55*U), (x+1.0*U, y-0.55*U)])
    d.line([p0, p1], fill=OL, width=lw+4); d.line([p0, p1], fill=dark, width=lw)
    # handle (back)
    hb = -fx
    h0, h1, h2 = P([(x+hb*1.25*U, y-2.35*U), (x+hb*1.75*U, y-2.9*U), (x+hb*1.75*U, y-2.9*U)])
    d.line([h0, h1], fill=OL, width=lw+5); d.line([h0, h1], fill=dark, width=lw+1)
    hx, hy = h1
    d.line([hx, hy-0.05*U, hx+hb*0.05*U, hy+0.05*U], fill=OL, width=lw+10)
    ell(d, hx-0.22*U, hy-0.2*U, hx+0.22*U, hy+0.2*U, col, lw)
    # basket
    bk = P([(x-1.0*U, y-0.95*U), (x+1.0*U, y-0.95*U), (x+1.3*U, y-2.35*U), (x-1.3*U, y-2.35*U)])
    poly(d, bk, steel, lw)
    for k in range(1, 7):
        q = k/7
        a, b = P([(x+lerp(-1.0, -1.3, 0)*U+q*2.0*U, y-0.95*U), (x-1.3*U+q*2.6*U, y-2.35*U)])
        d.line([a, b], fill=(160,172,192), width=max(2, lw-1))
    for k in (1, 2):
        q = k/3; yy = y-0.95*U-q*1.4*U; ww = lerp(1.0, 1.3, q)
        a, b = P([(x-ww*U, yy), (x+ww*U, yy)])
        d.line([a, b], fill=(160,172,192), width=max(2, lw-1))
    # colored rim + bumper
    r = P([(x-1.36*U, y-2.5*U), (x+1.36*U, y-2.5*U), (x+1.36*U, y-2.25*U), (x-1.36*U, y-2.25*U)])
    poly(d, r, col, lw)
    fb = P([(x+fx*1.05*U, y-1.05*U), (x+fx*1.32*U, y-1.05*U), (x+fx*1.32*U, y-1.45*U), (x+fx*1.05*U, y-1.45*U)])
    poly(d, fb, col, lw)
    if grass:
        for k in range(9):
            gx = -1.1+k*0.275; h = 0.5+0.35*((k*7) % 3)/2
            pts = P([(x+(gx-0.18)*U, y-2.4*U), (x+(gx+0.18)*U, y-2.4*U), (x+(gx+0.05*math.sin(t*4+k))*U, y-(2.4+h)*U)])
            poly(d, pts, (110,200,90) if k % 2 else (80,175,80), max(2, lw-1))
_cart = _fn(draw_cart)

ROO = (214,150,90); ROOB = (246,218,176)
def draw_roo(d, x, y, U, t=0.0, mood='happy', arms='down', fx=1, hop=0.0):
    lw = max(3, int(U*0.06)); y = y-hop*U
    # tail
    poly(d, [(x-fx*0.6*U, y-0.6*U), (x-fx*0.5*U, y-1.0*U), (x-fx*1.9*U, y-0.1*U), (x-fx*1.8*U, y+0.05*U)], shd(ROO, 0.9), lw)
    # feet
    for sg in (-1, 1):
        ell(d, x+sg*0.35*U-0.2*U+fx*0.25*U, y-0.22*U, x+sg*0.35*U+0.55*U+fx*0.25*U, y+0.05*U, shd(ROO, 0.85), lw)
    # body
    ell(d, x-0.95*U, y-2.3*U, x+0.95*U, y-0.05*U, ROO, lw)
    ell(d, x-0.6*U, y-1.9*U, x+0.6*U, y-0.25*U, ROOB, max(2, lw-1))
    d.arc([x-0.45*U, y-1.2*U, x+0.45*U, y-0.5*U], 0, 180, fill=shd(ROOB, 0.8), width=lw)
    # arms
    for sg in (-1, 1):
        if arms == 'push': pts = [(x+sg*0.3*U, y-1.75*U), (x+fx*1.25*U, y-1.95*U+sg*0.12*U)]
        elif arms == 'up': pts = [(x+sg*0.7*U, y-1.8*U), (x+sg*1.2*U, y-2.7*U+0.15*U*math.sin(t*9+sg))]
        else: pts = [(x+sg*0.55*U, y-1.8*U), (x+sg*0.5*U, y-1.25*U)]
        d.line(pts, fill=OL, width=int(0.3*U)+4); d.line(pts, fill=shd(ROO, 0.92), width=int(0.3*U))
    # head
    hx, hy = x+fx*0.1*U, y-2.9*U
    for sg in (-1, 1):
        a = sg*(0.35+0.06*math.sin(t*3+sg))
        ear = rot([(hx+sg*0.35*U-0.22*U, hy-0.4*U), (hx+sg*0.35*U+0.22*U, hy-0.4*U), (hx+sg*0.42*U+0.12*U, hy-1.55*U), (hx+sg*0.42*U-0.12*U, hy-1.55*U)], hx+sg*0.35*U, hy-0.4*U, a)
        poly(d, ear, ROO, lw)
        inn = rot([(hx+sg*0.35*U-0.1*U, hy-0.5*U), (hx+sg*0.35*U+0.1*U, hy-0.5*U), (hx+sg*0.4*U+0.05*U, hy-1.35*U), (hx+sg*0.4*U-0.05*U, hy-1.35*U)], hx+sg*0.35*U, hy-0.4*U, a)
        d.polygon(inn, fill=(245,170,170))
    ell(d, hx-0.85*U, hy-0.75*U, hx+0.85*U, hy+0.65*U, ROO, lw)
    ell(d, hx-0.45*U+fx*0.15*U, hy+0.0*U, hx+0.45*U+fx*0.15*U, hy+0.62*U, ROOB, max(2, lw-1))
    for sg in (-1, 1):
        ex, ey = hx+sg*0.36*U, hy-0.18*U
        if mood == 'happy': d.arc([ex-0.17*U, ey-0.14*U, ex+0.17*U, ey+0.16*U], 200, 340, fill=K, width=lw+1)
        else:
            r = 0.21*U if mood in ('puppy', 'shock') else 0.17*U
            d.ellipse([ex-r, ey-r*1.15, ex+r, ey+r*1.15], fill=K)
            d.ellipse([ex-r*0.65, ey-r*0.9, ex-r*0.05, ey-r*0.25], fill=(255,255,255))
            d.ellipse([ex+r*0.15, ey+r*0.2, ex+r*0.45, ey+r*0.5], fill=(255,255,255))
        d.ellipse([ex+sg*0.12*U-0.15*U, ey+0.3*U, ex+sg*0.12*U+0.15*U, ey+0.44*U], fill=(250,160,160))
    nx = hx+fx*0.15*U
    ell(d, nx-0.14*U, hy+0.1*U, nx+0.14*U, hy+0.28*U, (70,50,50), max(2, lw-1))
    if mood == 'shock': ell(d, nx-0.1*U, hy+0.36*U, nx+0.1*U, hy+0.55*U, (110,40,60), max(2, lw-1))
    else: d.arc([nx-0.18*U, hy+0.22*U, nx+0.18*U, hy+0.5*U], 20, 160, fill=K, width=max(2, lw-1))
_roo = _fn(draw_roo)

def draw_store(d, x, y, U):
    lw = max(3, int(U*0.06))
    rr(d, x-11*U, y-9*U, x+11*U, y, 0.2*U, (250,236,210), lw, shade=False, gloss=False)
    for i in range(14):
        c = (235,80,80) if i % 2 else (255,255,255)
        d.polygon([(x-11*U+i*22/14*U, y-6.2*U), (x-11*U+(i+1)*22/14*U, y-6.2*U), (x-11*U+(i+1)*22/14*U, y-5.2*U), (x-11*U+(i+0.5)*22/14*U, y-4.8*U), (x-11*U+i*22/14*U, y-5.2*U)], fill=c, outline=OL)
    rr(d, x-5*U, y-8.6*U, x+5*U, y-6.7*U, 0.3*U, (250,210,80), lw, shade=False, gloss=False)
    d.text((x, y-7.65*U), "GROCERY", font=F(1.35*U), fill=(150,60,40), anchor="mm")
    for sx in (-8.5, 4.5):
        rr(d, x+sx*U, y-4.3*U, x+(sx+4)*U, y-1.0*U, 0.1*U, (170,215,250), lw, shade=False, gloss=False)
        for m in range(5):
            c = [(250,110,110), (110,180,250), (250,210,80), (140,210,120)][m % 4]
            d.ellipse([x+(sx+0.4+m*0.7)*U, y-2.3*U, x+(sx+0.9+m*0.7)*U, y-1.8*U], fill=c, outline=OL)
    rr(d, x-2.2*U, y-4.4*U, x+2.2*U, y, 0.1*U, (150,200,240), lw, shade=False, gloss=False)
    d.line([x, y-4.4*U, x, y], fill=OL, width=lw)
_store = _fn(draw_store)
_speed = _fn(draw_speed); _tree = _fn(draw_sumtree); _bush = _fn(draw_bush2)
def draw_tophat(d, x, y, U):
    lw = max(2, int(U*0.05))
    rr(d, x-0.42*U, y-1.1*U, x+0.42*U, y-0.05*U, 0.06*U, (40,36,56), lw, shade=False, gloss=False)
    d.rectangle([x-0.42*U+lw, y-0.35*U, x+0.42*U-lw, y-0.2*U], fill=(220,70,80))
    ell(d, x-0.72*U, y-0.14*U, x+0.72*U, y+0.08*U, (40,36,56), lw)
_tophat = _fn(draw_tophat)
def draw_dog(d, x, y, U, t=0.0, shock=False):
    lw = max(2, int(U*0.05)); c = (200,150,100)
    ell(d, x-0.9*U, y-1.1*U, x+0.9*U, y, c, lw)
    hx, hy = x+0.2*U, y-1.5*U
    ell(d, hx-0.6*U, hy-0.5*U, hx+0.6*U, hy+0.45*U, c, lw)
    ell(d, hx-0.75*U, hy-0.45*U, hx-0.4*U, hy+0.3*U, (150,100,70), lw); ell(d, hx+0.4*U, hy-0.45*U, hx+0.75*U, hy+0.3*U, (150,100,70), lw)
    for sg in (-1, 1):
        r = 0.09*U*(1.6 if shock else 1); d.ellipse([hx+sg*0.2*U-r, hy-0.12*U-r, hx+sg*0.2*U+r, hy-0.12*U+r], fill=K)
    d.ellipse([hx-0.12*U, hy+0.08*U, hx+0.12*U, hy+0.22*U], fill=K)
    if shock: d.ellipse([hx-0.08*U, hy+0.25*U, hx+0.08*U, hy+0.38*U], fill=(110,40,60))
_dog = _fn(draw_dog)
def draw_grassbit(d, x, y, U, a=0.0):
    pts = rot([(x-0.08*U, y+0.3*U), (x+0.08*U, y+0.3*U), (x, y-0.3*U)], x, y, a)
    d.polygon(pts, fill=(100,195,85), outline=(40,90,40))
_gbit = _fn(draw_grassbit)

# ---------- helpers ----------
def mk(cam, tgt, t): return Scene(cam, tgt, t, amb=(255,250,240), haze=(236,240,250), rain=0.0)
def lot_ground(cx, cz, par): return (150,156,168) if par else (140,146,160)
def lot(S, store_z=-9.0, trees=True):
    S.hills([(-100, (150,200,150), 14, 1), (-80, (170,215,160), 8, 2)])
    S.ground(lot_ground, size=2.0, n=24)
    S.add((0, 0, store_z), _store)
    if trees:
        for x in (-13.5, 13.5): S.add((x, 0, store_z+1.5), _tree, s=1.1)
    for k in range(-4, 5): S.add((k*3.0, 0.01, store_z+3.6), _dot, size=0.0)
def ride(S, pos, t, who, s=1.0, fx=1, mood='shock', anim='flail', col=CARTC[0], phase=0.0, grass=False, tophat=False, dog=False, speed=True, empty=False, tilt=0.0):
    x, y, z = pos
    S.shadow((x, 0, z), 1.5*s, 0.35)
    if not empty:
        if dog: S.add((x+0.1*s, y+2.05*s, z), _dog, s=1.05*s, t=t, shock=mood == 'shock')
        else:
            S.add((x, y+1.1*s, z), _char, s=s, t=t, anim=anim, mood=mood, phase=phase, fx=fx, pants=who.get('pants', (60,66,96)),
                  **{k: v for k, v in who.items() if k != 'pants'})
            if tophat: S.add((x, y+1.1*s+3.0*s, z+0.01), _tophat, s=s)
    S.add((x, y, z+0.45), _cart, s=s, fx=fx, col=col, t=t, spin=t*20*fx, grass=grass, tilt=tilt)
    if speed: S.add((x-fx*0.6*s, y+2.0*s, z+0.5), _speed, s=0.55*s, fx=fx)
BG = gradient((150,200,245), (220,236,250))
def sky(si, t): return summer_sky(START[si]+t)

_SEG = []
def segs():
    if not _SEG:
        w, tm = word_times(sys.modules[__name__], 2); _SEG.extend([0.0, tm[3]-0.08, tm[5]-0.08, DUR[2]])
    return _SEG
def seginfo(t):
    b = segs(); seg = 2 if t >= b[2] else (1 if t >= b[1] else 0)
    return seg, t-b[seg], b[seg+1]-b[seg]

def build(si, t, p):
    if si == 0:
        hx = lerp(-1.2, 1.2, p)
        S = mk((hx*0.8, 3.0, 7.0), (hx*0.8, 2.9, -1), t); lot(S)
        bob = abs(math.sin(t*14))*0.08
        for k, (who, sp, ph, zz) in enumerate(((TOWN[0], 0.34, 0.1, -4.2), (GRAN, 0.3, 0.6, -5.0))):
            q = (t*sp+ph) % 1.0; fx = 1 if k == 0 else -1
            ride(S, (fx*lerp(-9, 9, q), 0, zz), t, who, s=0.8, fx=fx, col=CARTC[k+1], phase=k)
        ride(S, (hx, bob, 0.4), t, HERO, s=1.25, fx=1, mood='shock', anim='flail', phase=0.3, tilt=-0.05)
        for k in range(4):
            q = (t*2.2+k*0.25) % 1
            S.add((hx-2.4-q*1.5, 0.3+q*0.5, 0.5), _dot, size=0.22*(1-q)+0.05, col=(230,230,236))
        S.add((hx, 6.5, 0), _big, text="WHOA!", s=0.66, col=(255,236,140))
        return S, sky(si, t), 'sum'
    if si == 1:
        go = 0.75
        q = max(0.0, t-go)
        hx = 0.6-q*1.5-q*q*0.6
        cx = 0.6+(hx-0.6)*0.8
        S = mk((cx, 3.0, 6.8), (cx, 2.9, -1), t); lot(S)
        jolt = math.sin(t*40)*0.06 if go-0.15 < t < go+0.2 else 0
        ride(S, (hx+jolt, 0, 0.3), t, HERO, s=1.2, fx=-1, mood='happy' if t < go else 'shock',
             anim='idle' if t < go else 'flail', phase=0.3, speed=t > go)
        if t > go: S.add((hx+0.2, 6.2, 0.3), _big, text="WHOA!" if t < go+0.9 else "HEY!", s=0.62, col=(255,180,120))
        return S, sky(si, t), 'sum'
    if si == 2:
        seg, tt, n = seginfo(t)
        S = mk((0, 3.0, 7.2), (0, 2.9, -1), t); lot(S)
        q = tt/max(n, 0.1)
        x = lerp(3.4, -4.8, q)
        who, lab = [(MAYOR, "MAYOR!"), (GRAN, "GRANDMA!"), ('dog', "THE DOG!")][seg]
        kid(S, (-3.6, 0, -2.2), t, 0.9, anim='point', mood='shock', phase=0.3, fx=1, **HERO)
        ride(S, (x, abs(math.sin(t*14))*0.06, 0.4), t, who if who != 'dog' else {}, s=1.15, fx=-1, col=CARTC[seg+1], phase=1.0,
             tophat=who is MAYOR, dog=who == 'dog')
        S.labels = lab
        return S, sky(si, t), 'sum'
    if si == 3:
        roll = ease(min(1, t/1.0))
        S = mk((lerp(-0.3, 0.2, p), 3.0, lerp(6.6, 5.6, ease(p))), (0.2, 2.6, -1), t); lot(S)
        ride(S, (lerp(6.0, 1.3, roll), 0, -0.4), t, {}, s=1.2, fx=-1, col=CARTC[0], grass=True, empty=True, speed=roll < 0.95)
        kid(S, (-2.1, 0, 0.6), t, 1.1, anim='point' if t > 0.9 else 'idle', mood='shock' if t > 1.0 else 'focus', phase=0.3, fx=1, **HERO)
        if t > 1.0:
            for k in range(7):
                q = ((t-1.0)*0.9+k*0.14) % 1
                S.add((1.3+math.sin(k*2.1)*1.2, 3.3+q*2.0, -0.3), _gbit, s=1.3, a=t*3+k)
            S.add((-0.2, 6.2, -1), _big, text="GRASS?!", s=0.55, col=(255,236,140))
        return S, sky(si, t), 'sum'
    if si == 4:
        S = mk((lerp(0.3, -0.2, p), 3.2, lerp(8.0, 7.0, ease(p))), (0, 2.9, -2), t); lot(S, store_z=-7.5)
        on = t > 0.55
        for k in range(5):
            b = abs(math.sin(t*7+k*0.9))*0.7 if on else 0.0
            ride(S, (-3.2+k*1.6, b, -2.6+k*0.02), t, {}, s=0.95, fx=1, col=CARTC[k % 6], empty=True, speed=False, tilt=0.08*math.sin(t*7+k) if on else 0)
        kid(S, (-2.6, 0, 1.2), t, 1.0, anim='flail' if on else 'idle', mood='scared' if on else 'happy', phase=0.3, fx=1, **HERO)
        kid(S, (2.8, 0, 1.2), t, 1.0, anim='flail' if on else 'idle', mood='scared' if on else 'happy', phase=1.2, fx=-1, **MAYOR)
        S.add((2.8, 3.05, 1.22), _tophat, s=1.0)
        if on: S.add((0.0, 6.6, -0.5), _big, text="BOING!", s=0.75+0.05*math.sin(t*14), col=(255,236,140))
        return S, sky(si, t), 'sum'
    if si == 5:
        gw = ease(min(1, max(0, (t-0.15)/0.6)))
        S = mk((0.0, lerp(3.0, 2.6, ease(p)), lerp(6.4, 4.6, ease(p))), (0, 2.6, -1.6), t); lot(S, store_z=-7.5)
        ride(S, (0, 0, -1.9), t, {}, s=1.15, fx=1, col=CARTC[2], empty=True, speed=False)
        S.shadow((0, 0, -1.2), 1.2*gw+0.2)
        hop = abs(math.sin(t*4.0))*0.5*gw if t > 1.3 else 0
        S.add((0, 0.2+lerp(1.0, 0.0, gw), -1.2), _roo, s=0.35+0.6*gw, t=t, mood='puppy' if t < 1.4 else 'happy', arms='up' if t > 1.3 else 'down', hop=hop)
        if 0.15 < t < 1.3: sparkle(S, (0, 2.4, -1.0), (t-0.15)*0.9, col=(255,240,200))
        return S, sky(si, t), 'sum'
    if si == 6:
        go = 1.3
        q = max(0.0, t-go); hx = 1.1+q*q*0.8+q*1.4
        cx = hx-1.2
        S = mk((cx, 3.0, 6.8), (cx, 2.8, -1), t); lot(S)
        ride(S, (hx, 0, 0.0), t, HERO, s=1.0, fx=1, mood='happy' if t < go else 'joy', anim='idle' if t < go else 'cheer', col=CARTC[0], speed=t > go)
        S.add((hx-2.55, 0.05+abs(math.sin(t*12))*0.15*(t > go), -0.1), _roo, s=0.72, t=t, mood='puppy' if t < go else 'happy', arms='push', fx=1)
        S.add((hx+0.2, 6.4, -0.5), _big, text="RACE?" if t < go else "RACE!", s=0.6, col=(255,236,140))
        return S, sky(si, t), 'sum'
    if si == 7:
        S = mk((lerp(-0.6, 0.6, p), 3.4, 8.4), (0, 2.6, -2), t); lot(S)
        for k, who in enumerate((TOWN[0], GRAN, TOWN[1], MAYOR)):
            q = (t*0.22+k*0.11) % 1.0
            ride(S, (lerp(-9, 7, q)-1.5, 0, -3.6+k*0.5), t, who, s=0.78, fx=1, mood='joy', anim='cheer', col=CARTC[k+1], phase=k, tophat=who is MAYOR)
        lx = lerp(-3.0, 2.6, p)
        ride(S, (lx, 0, 0.8), t, HERO, s=0.95, fx=1, mood='joy', anim='cheer', col=CARTC[0], phase=0.5)
        S.add((lx-2.4, abs(math.sin(t*12))*0.18, 0.7), _roo, s=0.7, t=t, mood='happy', arms='push', fx=1)
        for k, who in enumerate((TOWN[2], TOWN[3])):
            kid(S, (-5.5+k*11, 0, -1.0), t, 0.85, anim='cheer', mood='joy', phase=k*1.3, **who)
        if t > 1.2: S.add((lx, 6.6, 0), _big, text="HE WINS!", s=0.62, col=(255,236,140))
        if t > 1.2: hearts(S, lx-1.0, 4.6, 0.4, t, 3, 1.0)
        return S, sky(si, t), 'sum'
    S = mk((0, 3.0, lerp(6.6, 6.0, ease(p))), (0.3, 2.9, -1), t); lot(S)
    ride(S, (-0.6, 0, 0.2), t, HERO, s=1.05, fx=1, mood='joy', anim='cheer', col=CARTC[0], phase=0.3, speed=False)
    S.add((2.4, abs(math.sin(t*4))*0.6, -0.3), _roo, s=0.8, t=t, mood='happy', arms='up', fx=-1)
    return S, sky(si, t), 'sum'

def frame(si, t, p):
    S, skyimg, grade = build(si, t, p)
    img = S.render(skyimg, blur_bg=True)
    lab = getattr(S, 'labels', None)
    if lab:
        seg, tt, n = seginfo(t)
        if tt > 0.2:
            d = ImageDraw.Draw(img)
            d.text((RW/2, RH*0.12), lab, font=F(RH*0.06), fill=(255,236,140), anchor="mm", stroke_width=int(RH*0.008), stroke_fill=(40,24,60))
    return post(img.resize((OW, OH), Image.LANCZOS), grade)
def ending(img, t):
    chips(img, t, [("Bike", (170,220,255)), ("Scooter", (255,200,140)), ("Skateboard", (180,230,160)), ("Sled", (255,190,220)),
                   ("Pony", (230,200,170)), ("Roller coaster", (255,236,140))])
TESTPTS = [(0, 0.0), (0, 1.5), (1, 0.4), (1, 1.2), (1, 2.2), (2, 0.6), (2, 1.2), (2, 2.2), (2, 3.6), (3, 0.5), (3, 2.0), (4, 0.3), (4, 1.6),
           (5, 0.2), (5, 0.9), (5, 2.2), (6, 0.6), (6, 2.2), (7, 0.8), (7, 2.4), (8, 0.3), (8, 2.6)]

def boing(A, at, v=0.4):
    k = ar(0.35); f = 180+260*np.exp(-k*6)*(1+0.3*np.sin(k*60))
    A.put(A.sfx, np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-k*7)*v, at)
def rattle(A, at, d, v=0.2):
    k = ar(d); A.put(A.sfx, hp(A.rng.standard_normal(len(k)), 1800)*(0.5+0.5*np.sign(np.sin(k*90)))*np.minimum(1, k*8)*np.minimum(1, (d-k)*8)*v, at)
def audio():
    A = Audio(__import__(__name__)); S_ = START; tot = A.total
    sc = [523.3, 587.3, 659.3, 784, 880, 1046.5]
    groove(A, 0, S_[3], sc, [65.4, 87.3, 98, 65.4], 124, [[0,-1,2,-1,4,-1,2,-1,3,-1,1,-1,2,-1,-1,-1]], v=0.09)
    rattle(A, 0.0, DUR[0], 0.16); whoosh(A, 0.2, 0.4); whoosh(A, 1.6, 0.35)
    whoosh(A, S_[1]+0.75, 0.5); rattle(A, S_[1]+0.75, DUR[1]-0.8, 0.2)
    for k in range(3): whoosh(A, S_[2]+segs()[k]+0.1, 0.45); rattle(A, S_[2]+segs()[k], 1.0, 0.15)
    rattle(A, S_[3], 1.0, 0.12)
    for j in range(6): ding(A, S_[3]+1.0+j*0.15, 1318.5 if j % 2 else 1568, 0.04)
    tension(A, S_[3], S_[5]+0.2, 69.3, 0.12)
    for j in range(5): boing(A, S_[4]+0.55+j*0.45, 0.4)
    pop(A, S_[5]+0.15, 0.5)
    for j, f in enumerate((1568, 1975.5, 2349.3, 3136)): ding(A, S_[5]+0.2+j*0.08, f, 0.13)
    for j in range(3): boing(A, S_[5]+1.4+j*0.4, 0.25)
    whoosh(A, S_[6]+1.3, 0.45); rattle(A, S_[6]+1.3, DUR[6]-1.3, 0.15)
    groove(A, S_[7], tot, sc, [65.4, 87.3, 98, 65.4], 128,
           [[0,-1,2,-1,3,-1,4,-1,5,-1,4,-1,3,-1,2,-1], [3,-1,4,-1,5,-1,4,-1,3,-1,2,-1,0,-1,2,-1]], v=0.11)
    cheer(A, S_[7]+0.3, DUR[7]-0.4); rattle(A, S_[7], DUR[7], 0.1)
    for j in range(4): boing(A, S_[8]+0.2+j*0.5, 0.2)
    for j, f in enumerate((1175, 1568, 1976)): ding(A, S_[8]+0.5+j*0.12, f, 0.16)
    finish_audio(A, f"{V3}/cart_mix.wav")

if __name__ == "__main__": main(__import__(__name__))
