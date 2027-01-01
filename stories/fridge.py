import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'engine'))
from common3 import *
from common3 import _fn, _char, _tag, _dot, _star, _heart, _big
from fridge_script import SCRIPT
NAME = 'fridge'
CAPS = [l for l, _ in SCRIPT]
HOT = {"fridge", "throws", "food", "you.", "whole", "pizza", "ME!", "Mayor.", "Grandma.", "dog!", "snow,", "tiny", "flipper", "prints.",
       "freezer", "shook,", "ARF!", "baby", "walrus!", "hot,", "pushed", "fit!", "igloo,", "still", "pizza!", "YOUR", "snack?"}
DUR = durations(NAME, 9, [3.2, 2.9, 4.0, 3.0, 3.0, 2.8, 3.0, 3.6, 3.2])
START = list(np.cumsum([0]+DUR[:-1]))
HERO = dict(shirt=(250,150,80), hat=None, hair=(120,70,40), pants=(70,90,150))
TOWN = [dict(shirt=(120,200,120), hat='beanie', hatcol=(240,110,130), hair=(235,200,90)),
        dict(shirt=(150,120,230), hat='cap', hatcol=(250,170,70), hair=(40,35,45)),
        dict(shirt=(240,110,130), hat=None, hair=(180,80,50))]
MAYOR = dict(shirt=(70,70,110), hat=None, hair=(200,200,210))
GRAN = dict(shirt=(200,110,170), hat=None, hair=(228,228,238), pants=(110,80,120))
FRIDGE = (214,240,248); COLD = (186,232,255)

def rot(pts, cx, cy, a):
    c, s = math.cos(a), math.sin(a)
    return [(cx+(px-cx)*c-(py-cy)*s, cy+(px-cx)*s+(py-cy)*c) for px, py in pts]

# ---------- props ----------
def draw_kitchen(d, x, y, U, store=False):
    lw = max(3, int(U*0.06))
    wall = (255,226,170) if not store else (200,230,250)
    d.rectangle([x-18*U, y-16*U, x+18*U, y], fill=wall)
    if store:
        for i in range(12): d.rectangle([x-18*U+i*3*U, y-16*U, x-18*U+i*3*U+1.5*U, y-13.5*U], fill=(250,120,120) if i % 2 else (255,255,255))
        rr(d, x-4.5*U, y-10.0*U, x+4.5*U, y-7.8*U, 0.3*U, (250,210,80), lw, shade=False, gloss=False)
        d.text((x, y-8.9*U), "GROCERY", font=F(1.5*U), fill=(120,60,40), anchor="mm")
        for k in range(2):
            sx = x-14*U+k*20*U
            for j in range(3):
                rr(d, sx, y-8.5*U+j*2.6*U, sx+7*U, y-8.2*U+j*2.6*U, 0.05*U, (190,160,130), lw, shade=False, gloss=False)
                for m in range(6):
                    c = [(250,110,110), (110,180,250), (250,210,80), (140,210,120)][(m+j+k) % 4]
                    rr(d, sx+0.3*U+m*1.1*U, y-9.9*U+j*2.6*U, sx+1.1*U+m*1.1*U, y-8.5*U+j*2.6*U, 0.12*U, c, max(2, lw-1), shade=False, gloss=False)
        return
    for i in range(18):
        for j in range(3):
            c = (170,220,230) if (i+j) % 2 else (240,250,250)
            d.rectangle([x-14*U+i*0.6*U, y-5.0*U+j*0.6*U, x-14*U+(i+1)*0.6*U, y-5.0*U+(j+1)*0.6*U], fill=c)
    cab = (120,190,150)
    rr(d, x-14.2*U, y-3.2*U, x-3.4*U, y, 0.1*U, cab, lw, shade=False, gloss=False)
    rr(d, x-14.4*U, y-3.5*U, x-3.2*U, y-3.1*U, 0.05*U, (240,236,228), lw, shade=False, gloss=False)
    for k in range(4):
        rr(d, x-14.2*U+k*2.6*U, y-11.0*U, x-11.8*U+k*2.6*U, y-8.0*U, 0.1*U, cab, lw, shade=False, gloss=False)
        d.ellipse([x-12.4*U+k*2.6*U, y-8.8*U, x-12.1*U+k*2.6*U, y-8.5*U], fill=(250,210,80))
    wx, wy = x+6.5*U, y-8.5*U
    rr(d, wx-2.4*U, wy-2.6*U, wx+2.4*U, wy+2.6*U, 0.12*U, (170,215,255), lw, shade=False, gloss=False)
    d.ellipse([wx-2.0*U, wy+0.6*U, wx+0.4*U, wy+1.6*U], fill=(255,255,255)); d.ellipse([wx-1.2*U, wy+0.2*U, wx+0.2*U, wy+1.3*U], fill=(255,255,255))
    d.line([wx, wy-2.6*U, wx, wy+2.6*U], fill=OL, width=lw); d.line([wx-2.4*U, wy, wx+2.4*U, wy], fill=OL, width=lw)
    for k, c in enumerate(((250,110,110), (250,210,80), (110,180,250))):
        d.ellipse([x-11*U+k*1.2*U, y-4.4*U, x-10.2*U+k*1.2*U, y-3.6*U], fill=c, outline=OL, width=max(2, lw-1))
_kit = _fn(draw_kitchen)

def draw_food(d, x, y, U, kind='pizza', a=0.0):
    lw = max(2, int(U*0.05))
    if kind == 'pizza':
        pts = rot([(x-0.5*U, y-0.45*U), (x+0.5*U, y-0.45*U), (x, y+0.6*U)], x, y, a)
        poly(d, pts, (250,200,90), lw)
        cr = rot([(x-0.55*U, y-0.58*U), (x+0.55*U, y-0.58*U), (x+0.5*U, y-0.38*U), (x-0.5*U, y-0.38*U)], x, y, a)
        poly(d, cr, (214,140,70), lw)
        for px, py in rot([(x-0.15*U, y-0.15*U), (x+0.18*U, y-0.1*U), (x, y+0.22*U)], x, y, a):
            d.ellipse([px-0.1*U, py-0.1*U, px+0.1*U, py+0.1*U], fill=(220,70,70))
    elif kind == 'wholepizza':
        ell(d, x-1.0*U, y-0.35*U, x+1.0*U, y+0.35*U, (214,140,70), lw)
        d.ellipse([x-0.85*U, y-0.27*U, x+0.85*U, y+0.27*U], fill=(250,200,90))
        for k in range(6):
            q = a*2+k*1.05; d.ellipse([x+math.cos(q)*0.5*U-0.12*U, y+math.sin(q)*0.15*U-0.06*U, x+math.cos(q)*0.5*U+0.12*U, y+math.sin(q)*0.15*U+0.06*U], fill=(220,70,70))
    elif kind == 'facepizza':
        ell(d, x-0.8*U, y-0.8*U, x+0.8*U, y+0.8*U, (214,140,70), lw)
        d.ellipse([x-0.66*U, y-0.66*U, x+0.66*U, y+0.66*U], fill=(250,200,90))
        for k in range(7):
            q = k*0.9+0.3; r = 0.38*U if k else 0
            d.ellipse([x+math.cos(q)*r-0.13*U, y+math.sin(q)*r-0.13*U, x+math.cos(q)*r+0.13*U, y+math.sin(q)*r+0.13*U], fill=(220,70,70))
        for k in range(5):
            q = k*1.3+0.5; d.ellipse([x+math.cos(q)*0.9*U-0.09*U, y+math.sin(q)*0.9*U-0.09*U, x+math.cos(q)*0.9*U+0.09*U, y+math.sin(q)*0.9*U+0.09*U], fill=(250,210,110), outline=OL)
    elif kind == 'milk':
        pts = rot([(x-0.35*U, y-0.6*U), (x+0.35*U, y-0.6*U), (x+0.35*U, y+0.6*U), (x-0.35*U, y+0.6*U)], x, y, a)
        poly(d, pts, (250,252,255), lw)
        top = rot([(x-0.35*U, y-0.6*U), (x, y-0.95*U), (x+0.35*U, y-0.6*U)], x, y, a); poly(d, top, (110,170,250), lw)
        px, py = rot([(x, y+0.05*U)], x, y, a)[0]; d.ellipse([px-0.18*U, py-0.18*U, px+0.18*U, py+0.18*U], fill=(110,170,250))
    elif kind == 'broc':
        st = rot([(x-0.12*U, y), (x+0.12*U, y), (x+0.14*U, y+0.6*U), (x-0.14*U, y+0.6*U)], x, y, a); poly(d, st, (150,210,110), lw)
        for k, (ox, oy) in enumerate(((-0.3, -0.1), (0.3, -0.1), (0, -0.35), (-0.15, 0.05), (0.15, 0.05))):
            px, py = rot([(x+ox*U, y+oy*U)], x, y, a)[0]; ell(d, px-0.28*U, py-0.26*U, px+0.28*U, py+0.26*U, (80,170,80), lw)
    elif kind == 'cake':
        rr(d, x-0.6*U, y-0.5*U, x+0.6*U, y+0.35*U, 0.1*U, (250,180,200), lw, shade=False, gloss=False)
        poly(d, [(x-0.65*U, y-0.5*U)]+[(x-0.65*U+k*0.1625*U, y-0.5*U+(0.2*U if k % 2 else 0)) for k in range(1, 8)]+[(x+0.65*U, y-0.5*U), (x+0.65*U, y-0.7*U), (x-0.65*U, y-0.7*U)], (255,255,255), lw)
        d.ellipse([x-0.14*U, y-1.0*U, x+0.14*U, y-0.72*U], fill=(230,50,70), outline=OL, width=max(2, lw-1))
    elif kind == 'jelly':
        wob = 0.08*math.sin(a*9)
        poly(d, [(x-0.55*U-wob*U, y+0.4*U), (x+0.55*U+wob*U, y+0.4*U), (x+0.4*U-wob*U, y-0.45*U), (x-0.4*U+wob*U, y-0.45*U)], (120,220,120), lw)
        d.ellipse([x-0.25*U, y-0.3*U, x-0.05*U, y-0.05*U], fill=(210,255,210))
    elif kind == 'sausage':
        capsule(d, x, y, 1.1*U, 0.35*U, a, (210,110,80), lw)
_food = _fn(draw_food)

def draw_fridge(d, x, y, U, op=0.0, inside='food', t=0.0, col=FRIDGE, w=1.3, h=5.6, label=None):
    lw = max(3, int(U*0.06))
    rr(d, x-w*U, y-h*U, x+w*U, y, 0.3*U, col, lw, shade=True, gloss=False)
    if op < 0.05:
        d.line([x-w*U, y-(h-1.6)*U, x+w*U, y-(h-1.6)*U], fill=OL, width=lw)
        for yy in (y-(h-0.6)*U, y-(h-2.6)*U): d.line([x-(w-0.35)*U, yy, x-(w-0.35)*U, yy+0.9*U], fill=OL, width=lw+3)
        for k, c in enumerate(((250,110,110), (110,180,250), (250,210,80))):
            d.ellipse([x+(-0.3+k*0.45)*U, y-(h-2.5)*U+k*0.3*U, x+(0.05+k*0.45)*U, y-(h-2.85)*U+k*0.3*U], fill=c, outline=OL, width=max(2, lw-1))
        if label: d.text((x, y-(h-0.8)*U), label, font=F(0.5*U), fill=(60,90,130), anchor="mm")
        return
    iw = w-0.2
    d.rectangle([x-iw*U, y-(h-0.2)*U, x+iw*U, y-0.2*U], fill=COLD, outline=OL, width=lw)
    d.rectangle([x-iw*U+lw, y-(h-0.2)*U+lw, x+iw*U-lw, y-(h-0.9)*U], fill=(235,250,255))
    shelves = [y-(h-0.2)*U+(h-0.4)*U*k/4 for k in (1, 2, 3)]
    for sy in shelves: d.line([x-iw*U, sy, x+iw*U, sy], fill=(140,190,220), width=lw)
    if inside == 'food':
        for j, sy in enumerate(shelves):
            kinds = [('milk', -0.5), ('cake', 0.4)] if j == 0 else ([('broc', -0.4), ('jelly', 0.5)] if j == 1 else [('sausage', 0.0)])
            for kd, ox in kinds: draw_food(d, x+ox*w*U, sy-0.55*U, U*0.75, kd, a=(1.57 if kd == 'sausage' else 0))
    elif inside == 'snow':
        for sy in shelves+[y-0.2*U]:
            for k in range(3): d.ellipse([x-iw*U+k*iw*0.66*U, sy-0.55*U, x-iw*U+(k+1)*iw*0.66*U+0.2*U, sy+0.15*U], fill=(255,255,255), outline=(200,220,240), width=max(2, lw-2))
        rng = np.random.default_rng(5)
        for k in range(14):
            q = (t*0.5+rng.uniform()) % 1; sx = x+rng.uniform(-iw, iw)*U; sy = y-(h-0.5)*U+q*(h-0.8)*U
            d.ellipse([sx-0.07*U, sy-0.07*U, sx+0.07*U, sy+0.07*U], fill=(255,255,255))
    # door swung open to the right
    dw = (w*1.2)*op
    poly(d, [(x+w*U, y-h*U), (x+w*U+dw*U, y-(h+0.35)*U), (x+w*U+dw*U, y+0.3*U), (x+w*U, y)], shd(col, 0.9), lw)
    if dw > 0.5:
        for yy in (y-(h-1.4)*U, y-(h-3.2)*U): d.line([x+w*U+0.2*U, yy, x+w*U+dw*U-0.2*U, yy], fill=(150,190,215), width=lw)
_fridge = _fn(draw_fridge)

WAL = (150,118,108); WALB = (190,160,146); MUZ = (246,224,200)
def draw_walrus(d, x, y, U, t=0.0, mood='happy', sweat=0.0, flip='down', scarf=False):
    lw = max(3, int(U*0.06)); y = y-abs(math.sin(t*3.0))*0.06*U
    # flippers
    for sg in (-1, 1):
        if flip == 'up': fa = sg*(0.9+0.15*math.sin(t*8+sg)); fx, fy = x+sg*1.25*U, y-1.9*U
        elif flip == 'push': fa = sg*1.5; fx, fy = x+sg*1.35*U, y-1.2*U
        else: fa = sg*0.35; fx, fy = x+sg*1.05*U, y-0.5*U
        pts = rot([(fx-0.28*U, fy-0.6*U), (fx+0.28*U, fy-0.6*U), (fx+0.42*U, fy+0.35*U), (fx-0.42*U, fy+0.35*U)], fx, fy-0.6*U, fa)
        poly(d, pts, shd(WAL, 0.85), lw)
    ell(d, x-1.3*U, y-2.3*U, x+1.3*U, y, WAL, lw)
    d.ellipse([x-0.8*U, y-1.6*U, x+0.8*U, y-0.15*U], fill=WALB)
    if scarf:
        rr(d, x-1.05*U, y-2.35*U, x+1.05*U, y-1.9*U, 0.2*U, (230,70,80), lw, shade=False, gloss=False)
    hx, hy = x, y-2.55*U
    ell(d, hx-1.05*U, hy-0.95*U, hx+1.05*U, hy+0.8*U, WAL, lw)
    # eyes
    for sg in (-1, 1):
        ex, ey = hx+sg*0.42*U, hy-0.3*U
        if mood == 'happy': d.arc([ex-0.17*U, ey-0.14*U, ex+0.17*U, ey+0.16*U], 200, 340, fill=K, width=lw+1)
        else:
            r = 0.2*U if mood in ('puppy', 'shock') else 0.16*U
            d.ellipse([ex-r, ey-r*1.15, ex+r, ey+r*1.15], fill=K)
            d.ellipse([ex-r*0.65, ey-r*0.9, ex-r*0.05, ey-r*0.25], fill=(255,255,255))
            d.ellipse([ex+r*0.15, ey+r*0.2, ex+r*0.45, ey+r*0.5], fill=(255,255,255))
        d.ellipse([ex+sg*0.18*U-0.17*U, ey+0.3*U, ex+sg*0.18*U+0.17*U, ey+0.45*U], fill=(250,160,160))
    # tusks (behind muzzle)
    for sg in (-1, 1):
        tx = hx+sg*0.22*U
        poly(d, [(tx-0.09*U, hy+0.35*U), (tx+0.09*U, hy+0.35*U), (tx+sg*0.03*U, hy+0.95*U)], (255,252,240), max(2, lw-1))
    # muzzle
    for sg in (-1, 1):
        ell(d, hx+sg*0.27*U-0.32*U, hy+0.0*U, hx+sg*0.27*U+0.32*U, hy+0.55*U, MUZ, max(2, lw-1))
        for k in range(3): d.ellipse([hx+sg*(0.18+k*0.12)*U-0.03*U, hy+0.2*U+(k % 2)*0.12*U, hx+sg*(0.18+k*0.12)*U+0.03*U, hy+0.26*U+(k % 2)*0.12*U], fill=(150,110,100))
    ell(d, hx-0.15*U, hy-0.08*U, hx+0.15*U, hy+0.12*U, (120,80,80), max(2, lw-1))
    if mood == 'shock': ell(d, hx-0.12*U, hy+0.5*U, hx+0.12*U, hy+0.72*U, (110,40,60), max(2, lw-1))
    if sweat > 0:
        for k, (ox, oy) in enumerate(((-1.0, -1.0), (1.05, -0.8), (0.8, -1.35))):
            q = ((t*1.2+k*0.33) % 1)
            sx, sy = hx+ox*U, hy+oy*U+q*0.6*U
            poly(d, [(sx, sy-0.22*U), (sx+0.12*U, sy), (sx, sy+0.1*U), (sx-0.12*U, sy)], (150,210,255), max(2, lw-2))
_walrus = _fn(draw_walrus)
def draw_flipprint(d, x, y, U):
    c = (120,160,210)
    d.polygon([(x-0.1*U, y+0.2*U), (x+0.1*U, y+0.2*U), (x+0.4*U, y-0.2*U), (x+0.13*U, y-0.1*U), (x, y-0.25*U), (x-0.13*U, y-0.1*U), (x-0.4*U, y-0.2*U)], fill=c, outline=(80,110,160))
_fprint = _fn(draw_flipprint)
_snowh = _fn(draw_snowhouse); _pine = _fn(draw_snowpine); _igloo = _fn(draw_igloo); _speed = _fn(draw_speed)
def draw_tophat(d, x, y, U):
    lw = max(2, int(U*0.05))
    rr(d, x-0.42*U, y-1.1*U, x+0.42*U, y-0.05*U, 0.06*U, (40,36,56), lw, shade=False, gloss=False)
    d.rectangle([x-0.42*U+lw, y-0.35*U, x+0.42*U-lw, y-0.2*U], fill=(220,70,80))
    ell(d, x-0.72*U, y-0.14*U, x+0.72*U, y+0.08*U, (40,36,56), lw)
_tophat = _fn(draw_tophat)
def draw_dog(d, x, y, U, t=0.0, shock=False):
    lw = max(2, int(U*0.05)); c = (200,150,100)
    ell(d, x-0.9*U, y-1.1*U, x+0.9*U, y, c, lw)
    for sg in (-1, 1): rr(d, x+sg*0.55*U-0.15*U, y-0.3*U, x+sg*0.55*U+0.15*U, y+0.05*U, 0.08*U, shd(c, 0.85), lw, shade=False, gloss=False)
    hx, hy = x+0.2*U, y-1.5*U
    ell(d, hx-0.6*U, hy-0.5*U, hx+0.6*U, hy+0.45*U, c, lw)
    ell(d, hx-0.75*U, hy-0.45*U, hx-0.4*U, hy+0.3*U, (150,100,70), lw); ell(d, hx+0.4*U, hy-0.45*U, hx+0.75*U, hy+0.3*U, (150,100,70), lw)
    for sg in (-1, 1):
        r = 0.09*U*(1.6 if shock else 1); d.ellipse([hx+sg*0.2*U-r, hy-0.12*U-r, hx+sg*0.2*U+r, hy-0.12*U+r], fill=K)
    d.ellipse([hx-0.12*U, hy+0.08*U, hx+0.12*U, hy+0.22*U], fill=K)
    if shock: d.ellipse([hx-0.08*U, hy+0.25*U, hx+0.08*U, hy+0.38*U], fill=(110,40,60))
_dog = _fn(draw_dog)

# ---------- helpers ----------
def mk(cam, tgt, t, store=False): return Scene(cam, tgt, t, amb=(255,250,240), haze=(250,236,210) if not store else (220,236,250), rain=0.0)
def room(S, store=False):
    S.ground(lambda cx, cz, par: ((236,214,180) if par else (222,198,164)) if not store else ((236,240,246) if par else (214,222,236)), size=2.0, n=10)
    S.add((0, 0, -6), _kit, store=store)
BG = gradient((255,226,170), (240,210,160)); BGS = gradient((200,230,250), (220,236,250))
def snow_ground(cx, cz, par): return (246,250,255) if par else (234,240,252)
def street(S):
    S.hills([(-100, (214,228,250), 20, 1), (-80, (232,240,255), 12, 2)])
    S.ground(snow_ground, size=2.0, n=24)
    walls = [(250,190,190), (250,230,160), (170,210,250), (190,240,200), (230,190,250)]
    for i, x in enumerate((-14, -7, 0, 7, 14)): S.add((x, 0, -12), _snowh, wall=walls[i], warm=False)
    for x, z in ((-10.5, -6), (10.5, -6)): S.add((x, 0, z), _pine, s=0.9)
def arc(p0, p1, q, hgt=1.2):
    return (lerp(p0[0], p1[0], q), lerp(p0[1], p1[1], q)+math.sin(math.pi*q)*hgt, lerp(p0[2], p1[2], q))
def fly(S, p0, p1, q, kind, s=1.0, spin=6.0, hgt=1.2):
    if 0 <= q <= 1: S.add(arc(p0, p1, q, hgt), _food, s=s, kind=kind, a=q*spin)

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
        S = mk((lerp(-0.3, 0.3, p), 3.3, lerp(7.2, 6.5, ease(p))), (0, 3.1, -1), t); room(S)
        shake = math.sin(t*30)*0.05
        FP = (2.4+shake, 0, -1.6)
        S.shadow((FP[0], 0, FP[2]), 1.4, 0.5)
        S.add(FP, _fridge, s=0.95, op=1.0, inside='food', t=t)
        kid(S, (-1.4, 0, 0.2), t, 1.25, anim='flail', mood='shock', phase=0.3, fx=1, **HERO)
        src = (2.2, 3.2, -1.2); dst = (-3.6, 3.8, 1.2)
        for k, (kd, ph) in enumerate((('pizza', 0.62), ('milk', 0.25), ('broc', 0.0), ('cake', 0.45), ('jelly', 0.85))):
            q = (t*0.7+ph) % 1.0
            fly(S, src, (dst[0], dst[1]+(k % 3-1)*1.2, dst[2]), q, kd, s=1.1 if kd == 'pizza' else 0.9, hgt=1.0+k*0.2)
        S.add((-1.4, 4.2, 0.35), _speed, s=0.6, fx=-1)
        S.add((0.0, 6.4, 0), _big, text="WHOA!", s=0.62, col=(255,236,140))
        return S, BG, 'sum'
    if si == 1:
        S = mk((lerp(0.3, -0.1, p), 3.2, lerp(7.0, 6.2, ease(p))), (0, 3.1, -1), t); room(S)
        op = ease(min(1, t/0.4))
        S.shadow((2.4, 0, -1.6), 1.4, 0.5)
        S.add((2.4+math.sin(t*28)*0.04*(t < 1.1), 0, -1.6), _fridge, s=0.95, op=op, inside='food', t=t)
        hit = 1.05
        kid(S, (-1.3, 0, 0.2), t, 1.2, anim='idle' if t < 0.7 else 'flail', mood='happy' if t < 0.5 else 'shock', phase=0.3, fx=1, **HERO)
        if t < hit:
            q = max(0, (t-0.35)/(hit-0.35))
            S.add(arc((2.2, 3.4, -1.2), (-1.3, 3.5, 0.5), q, 0.8), _food, s=1.3, kind='wholepizza', a=t*8)
        else:
            S.add((-1.3, 2.95, 0.6), _food, s=1.0, kind='facepizza')
            S.add((0.4, 5.9, 0.3), _big, text="SPLAT!" if t < hit+0.7 else "HEY!", s=0.6, col=(255,180,120))
        return S, BG, 'sum'
    if si == 2:
        seg, tt, n = seginfo(t)
        S = mk((lerp(-0.3, 0.3, tt/n), 3.2, 6.4), (0, 3.0, -1), t); room(S)
        S.shadow((-2.4, 0, -1.6), 1.4, 0.5)
        S.add((-2.4, 0, -1.6), _fridge, s=0.95, op=1.0, inside='food', t=t)
        q = min(1, max(0, (tt-0.15)/0.7))
        who, kd, lab = [(MAYOR, 'cake', "MAYOR!"), (GRAN, 'jelly', "GRANDMA!"), ('dog', 'sausage', "THE DOG!")][seg]
        if who == 'dog':
            S.shadow((1.6, 0, 0), 1.0)
            S.add((1.6, 0, 0), _dog, s=1.3, t=t, shock=q >= 1)
            top = (1.86, 2.55, 0.1)
        else:
            kid(S, (1.5, 0, 0), t, 1.15, anim='flail' if q >= 1 else 'idle', mood='shock' if q >= 1 else 'happy', phase=1.0, fx=-1, **who)
            top = (1.5, 3.85 if who is GRAN else 3.55, 0.1)
            if who is MAYOR: S.add((1.5, 3.5, 0.02), _tophat, s=1.15)
            if who is MAYOR: top = (1.5, 4.45, 0.1)
        if q < 1: S.add(arc((-2.2, 3.2, -1.2), top, q, 1.2), _food, s=1.2, kind=kd, a=q*7)
        else: S.add(top, _food, s=1.2, kind=kd, a=(1.57 if kd == 'sausage' else 0)+0.0*t)
        S.labels = lab
        return S, BG, 'sum'
    if si == 3:
        S = mk((lerp(-0.4, 0.2, p), 3.0, lerp(6.6, 5.8, ease(p))), (0.3, 2.4, -1), t); room(S)
        S.shadow((1.6, 0, -1.8), 1.4, 0.5)
        S.add((1.6, 0, -1.8), _fridge, s=0.95, op=1.0, inside='snow', t=t)
        for k in range(8): S.add((1.2+math.sin(t*2+k)*1.2, 0.6+((t*0.8+k*0.13) % 1)*3.5, -1.0), _dot, size=0.09, col=(255,255,255))
        npr = int(min(1, t/1.4)*7)
        for k in range(npr): S.add((0.9-k*0.62+(0.22 if k % 2 else -0.22), 0.02, -0.7+k*0.3), _fprint, s=1.6)
        kid(S, (-2.0, 0, 0.6), t, 1.05, anim='point', mood='focus' if t < 1.3 else 'shock', phase=0.3, fx=1, **HERO)
        if t > 1.0: S.add((-0.2, 5.6, -1), _big, text="FLIPPER PRINTS?", s=0.45, col=(255,236,140))
        return S, BG, 'sum'
    if si == 4:
        S = mk((lerp(0.3, -0.2, p), 3.2, lerp(7.6, 6.6, ease(p))), (0, 3.2, -1.5), t, store=True); room(S, store=True)
        sh = math.sin(t*26)*0.09 if t > 0.5 else 0
        S.shadow((0, 0, -2.2), 2.4, 0.5)
        S.add((sh, abs(sh)*0.6, -2.2), _fridge, s=1.0, op=0.0, col=(170,215,245), w=2.2, h=5.8, label="FREEZER")
        if t > 0.5:
            for k in range(6): S.add((-2.4+k*0.95+math.sin(t*5+k)*0.2, 0.3+((t*1.3+k*0.2) % 1)*1.2, -1.6), _dot, size=0.13, col=(255,255,255))
        kid(S, (-2.9, 0, 1.0), t, 1.0, anim='flail' if t > 1.3 else 'idle', mood='scared' if t > 0.7 else 'happy', phase=0.3, fx=1, **HERO)
        kid(S, (2.9, 0, 1.0), t, 1.0, anim='flail' if t > 1.3 else 'idle', mood='scared' if t > 0.7 else 'happy', phase=1.2, fx=-1, **MAYOR)
        S.add((2.9, 3.05, 1.02), _tophat, s=1.0)
        if t > 1.3: S.add((0.2, 6.1, -0.5), _big, text="ARF!", s=0.75, col=(255,236,140))
        return S, BGS, 'sum'
    if si == 5:
        op = ease(min(1, t/0.35)); gw = ease(min(1, max(0, (t-0.25)/0.7)))
        S = mk((0.0, lerp(3.0, 2.4, ease(p)), lerp(6.6, 4.2, ease(p))), (0, 2.5, -1.6), t, store=True); room(S, store=True)
        S.add((0, 0, -2.6), _fridge, s=1.0, op=op, inside='empty', col=(170,215,245), w=2.2, h=5.8)
        S.shadow((0, 0, -1.2), 1.4*gw+0.2)
        S.add((0, 0, -1.2), _walrus, s=0.35+0.75*gw, t=t, mood='puppy' if t < 1.4 else 'happy', sweat=0.0)
        if 0.25 < t < 1.6: sparkle(S, (0, 2.0, -1.0), (t-0.25)*0.9, col=(220,240,255))
        return S, BGS, 'sum'
    if si == 6:
        S = mk((lerp(-0.2, 0.2, p), 3.0, lerp(6.0, 5.4, ease(p))), (0.2, 2.8, -1), t); room(S)
        S.shadow((0, 0, -1.6), 1.4, 0.5)
        S.add((0, 0, -1.6), _fridge, s=1.0, op=1.0, inside='empty', t=t)
        S.add((0, 0.35, -1.4), _walrus, s=0.92, t=t, mood='shock' if t < 1.2 else 'happy', sweat=1.0 if t < 1.2 else 0.0, flip='push')
        src = (0, 3.0, -1.0)
        for k, (kd, d0) in enumerate((('milk', 0.1), ('pizza', 0.45), ('broc', 0.8), ('cake', 1.15))):
            q = (t-d0)/0.9
            fly(S, src, (-4.5+k*3.0, 4.5+(k % 2)*0.8, 1.5), q, kd, s=1.0, hgt=1.5)
        if t > 0.5: S.add((0, 5.9, -1), _big, text="SQUEEZE!", s=0.5, col=(255,236,140))
        return S, BG, 'sum'
    if si == 7:
        S = mk((lerp(-0.4, 0.4, p), 3.4, 7.8), (0, 2.6, -2), t); street(S)
        S.add((0, 0, -3.6), _igloo, s=1.15)
        S.shadow((0.6, 0, -2.0), 1.1)
        thr = 1.6
        S.add((0.6, 0, -2.0), _walrus, s=0.75, t=t, mood='happy', flip='up' if t < thr+0.3 else 'down', scarf=True)
        for k, (x0, z0, who) in enumerate(((-4.4, -2.6, GRAN), (4.2, -2.4, TOWN[0]), (3.4, 0.2, TOWN[1]))):
            kid(S, (x0, 0, z0), t, 0.9, anim='cheer', mood='joy', phase=k, **who)
        kid(S, (-3.8, 0, 0.6), t, 0.9, anim='cheer', mood='joy', phase=2.2, **MAYOR); S.add((-3.8, 2.75, 0.62), _tophat, s=0.9)
        kid(S, (-1.8, 0, 1.2), t, 1.1, anim='reach' if t > thr else 'cheer', mood='joy', phase=0.5, fx=1, **HERO)
        q = (t-thr)/0.8
        if q < 0: S.add((0.6, 2.8, -1.8), _food, s=1.0, kind='pizza', a=0.0)
        elif q <= 1: S.add(arc((0.6, 2.8, -1.8), (-0.2, 2.3, 1.3), q, 1.4), _food, s=1.0, kind='pizza', a=q*9)
        else: S.add((-0.2, 2.3, 1.3), _food, s=1.0, kind='pizza', a=0.3)
        if t > 0.4: hearts(S, 0.6, 4.2, -2.2, t, 3)
        S.add((0, 6.6, -3), _big, text="IGLOO!" if t < thr+0.8 else "PIZZA!", s=0.7, col=(255,236,140))
        return S, summer_sky(START[si]+t), 'sum'
    S = mk((0, 3.0, lerp(6.8, 6.2, ease(p))), (0.3, 2.8, -1), t); street(S)
    S.add((0.6, 0, -4.2), _igloo, s=1.15)
    S.shadow((1.5, 0, -0.9), 1.1)
    S.add((1.5, 0, -0.9), _walrus, s=0.85, t=t, mood='happy', flip='up', scarf=True)
    kid(S, (-1.3, 0, 0.2), t, 1.15, anim='cheer', mood='joy', phase=0.3, **HERO)
    S.add((-0.1, 4.6, 0.4), _food, s=1.0, kind='pizza', a=math.sin(t*3)*0.3)
    return S, summer_sky(START[si]+t), 'sum'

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
    chips(img, t, [("Pizza", (255,200,140)), ("Ice cream", (255,190,220)), ("Popcorn", (255,236,140)), ("Apples", (180,230,160)), ("Cookies", (230,200,170)), ("Mac & cheese", (170,220,255))])
TESTPTS = [(0, 0.0), (0, 1.5), (1, 0.4), (1, 0.9), (1, 1.8), (2, 0.6), (2, 1.2), (2, 2.2), (2, 3.6), (3, 0.5), (3, 2.0), (4, 0.4), (4, 1.8),
           (5, 0.2), (5, 0.9), (5, 2.2), (6, 0.6), (6, 1.8), (7, 0.8), (7, 2.2), (8, 0.3), (8, 2.6)]

def arf(A, at, v=0.5):
    k = ar(0.28); f = 260*np.exp(-k*4)+120
    sig = np.sign(np.sin(2*np.pi*np.cumsum(f)/SR))*0.5+np.sin(2*np.pi*np.cumsum(f)/SR)
    A.put(A.sfx, lp(sig, 1400)*np.sin(np.pi*k/0.28)**0.6*v, at)
def splat(A, at, v=0.5):
    k = ar(0.35); A.put(A.sfx, lp(A.rng.standard_normal(len(k)), 900)*np.exp(-k*12)*v, at); thud(A, at, v*0.5)
def audio():
    A = Audio(__import__(__name__)); S_ = START; tot = A.total
    sc = [523.3, 587.3, 659.3, 784, 880, 1046.5]
    groove(A, 0, S_[3], sc, [65.4, 87.3, 98, 65.4], 122, [[0,-1,2,-1,4,-1,2,-1,3,-1,1,-1,2,-1,-1,-1]], v=0.09)
    for j in range(5): whoosh(A, 0.1+j*0.55, 0.35)
    whoosh(A, S_[1]+0.4, 0.45); splat(A, S_[1]+1.05, 0.6); pop(A, S_[1]+1.8, 0.4)
    for k in range(3): whoosh(A, S_[2]+segs()[k]+0.15, 0.4); splat(A, S_[2]+segs()[k]+0.85, 0.45)
    for j in range(8): ding(A, S_[3]+0.1+j*0.19, 1318.5 if j % 2 else 1568, 0.04)
    tension(A, S_[3], S_[5]+0.2, 69.3, 0.12)
    k_ = ar(DUR[4]-0.5); A.put(A.sfx, lp(A.rng.standard_normal(len(k_)), 180)*0.35*(0.6+0.4*np.sin(k_*60)), S_[4]+0.5)
    arf(A, S_[4]+1.3, 0.55)
    pop(A, S_[5]+0.2, 0.5)
    for j, f in enumerate((1568, 1975.5, 2349.3, 3136)): ding(A, S_[5]+0.25+j*0.08, f, 0.13)
    arf(A, S_[5]+1.5, 0.3)
    for j in range(4): pop(A, S_[6]+0.2+j*0.35, 0.35)
    groove(A, S_[7], tot, sc, [65.4, 87.3, 98, 65.4], 126,
           [[0,-1,2,-1,3,-1,4,-1,5,-1,4,-1,3,-1,2,-1], [3,-1,4,-1,5,-1,4,-1,3,-1,2,-1,0,-1,2,-1]], v=0.11)
    cheer(A, S_[7]+0.3, DUR[7]-0.4); whoosh(A, S_[7]+1.6, 0.4); arf(A, S_[7]+1.5, 0.35)
    for j, f in enumerate((1175, 1568, 1976)): ding(A, S_[8]+0.5+j*0.12, f, 0.16)
    finish_audio(A, f"{V3}/fridge_mix.wav")

if __name__ == "__main__": main(__import__(__name__))
