import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'engine'))
from common3 import *
from common3 import _fn, _char, _tag, _dot, _star, _heart, _big
from paint_script import SCRIPT
NAME = 'paint'
CAPS = [l for l, _ in SCRIPT]
HOT = {"crazy", "color", "morning.", "pink", "polka", "dots!", "zebra", "stripes", "rainbows!", "bushes", "flashlight.", "midnight,",
       "splish,", "splash,", "splish!", "chameleon,", "paintbrush!", "gray.", "color!", "houses,", "brush", "still!", "rainbow.", "town!", "YOU"}
DUR = durations(NAME, 11, [4.2, 3.0, 3.0, 2.8, 2.8, 3.0, 3.6, 3.2, 3.0, 3.8, 2.8])
START = list(np.cumsum([0]+DUR[:-1]))
HERO = dict(shirt=(90,190,240), hat=None, hair=(120,70,40))
TOWN = [dict(shirt=(120,200,120), hat='beanie', hatcol=(250,200,60), hair=(235,200,90)),
        dict(shirt=(150,120,230), hat=None, hair=(40,35,45)),
        dict(shirt=(240,110,130), hat=None, hair=(180,80,50)),
        dict(shirt=(250,170,80), hat='cap', hatcol=(250,250,250), hair=(60,40,30)),
        dict(shirt=(250,220,90), hat=None, hair=(200,200,210))]
GRAY = (166,170,182)
RB = [(240,80,80), (250,160,60), (250,220,70), (100,200,100), (80,150,240), (160,100,220)]
# house looks: (wall, pattern, pattern color, roof)
PLAIN = ((236,226,210), None, None, (150,110,90))
DOTS = ((255,170,210), 'dots', (150,80,200), (200,90,150))
ZEBRA = ((250,250,250), 'zebra', (40,36,48), (60,56,70))
RAINBOW = ((250,250,250), 'rainbow', None, (160,100,220))
CHECK = ((250,236,120), 'checker', (90,170,240), (80,120,200))
HEARTS = ((200,236,255), 'hearts', (250,90,140), (240,110,150))
STARS = ((70,70,150), 'stars', (255,230,90), (250,200,60))
STRIPES = ((255,255,255), 'stripes', (100,200,120), (60,150,90))

# ---------- props ----------
def pattern(d, x0, y0, x1, y1, U, pat, pc, rev=1.0):
    if not pat or rev <= 0: return
    if pat == 'dots':
        g = 0.95*U; cols = int((x1-x0)/g); rows = int((y1-y0)/g); n = max(1, cols*rows); k = 0
        for j in range(rows):
            for i in range(cols):
                if k/n < rev:
                    cx = x0+(i+0.5+(0.5 if j % 2 else 0)*0)*g+((x1-x0)-cols*g)/2; cy = y0+(j+0.5)*g+((y1-y0)-rows*g)/2; r = 0.3*U
                    d.ellipse([cx-r, cy-r, cx+r, cy+r], fill=pc)
                k += 1
    elif pat == 'zebra':
        n = int((x1-x0)/(0.9*U))
        for k in range(n):
            if k/n >= rev: break
            bx = x0+(k+0.35)*(x1-x0)/n; w = 0.32*U; pts = []
            for q in range(9):
                yy = y0+(y1-y0)*q/8; pts.append((bx+math.sin(q*1.3+k)*0.22*U-w/2, yy))
            pts2 = [(px+w+math.sin(i*0.9+k)*0.08*U, py) for i, (px, py) in enumerate(pts)]
            d.polygon(pts+pts2[::-1], fill=pc)
    elif pat == 'rainbow':
        h = (y1-y0)/6
        for i, c in enumerate(RB):
            if i/6 < rev: d.rectangle([x0, y0+i*h, x1, y0+(i+1)*h], fill=c)
    elif pat == 'checker':
        g = (x1-x0)/7; rows = int((y1-y0)/g)+1; n = 7*rows; k = 0
        for j in range(rows):
            for i in range(7):
                if (i+j) % 2 == 0 and k/n < rev: d.rectangle([x0+i*g, y0+j*g, x0+(i+1)*g, min(y1, y0+(j+1)*g)], fill=pc)
                k += 1
    elif pat in ('hearts', 'stars'):
        g = 1.1*U; cols = int((x1-x0)/g); rows = int((y1-y0)/g); n = max(1, cols*rows); k = 0
        for j in range(rows):
            for i in range(cols):
                if k/n < rev:
                    cx = x0+(i+0.5)*g+((x1-x0)-cols*g)/2; cy = y0+(j+0.5)*g+((y1-y0)-rows*g)/2
                    if pat == 'hearts': heart(d, cx, cy, 0.26*U, pc)
                    else: star4(d, cx, cy, 0.17*U, pc)
                k += 1
    elif pat == 'stripes':
        n = 8; w = (x1-x0)/n
        for k in range(0, n, 2):
            if k/n < rev: d.rectangle([x0+k*w, y0, x0+(k+1)*w, y1], fill=pc)
def draw_phouse(d, x, y, U, look=PLAIN, rev=1.0, warm=False, w=6.0, h=4.2, drips=False, t=0.0):
    wall, pat, pc, roof = look; lw = max(3, int(U*0.05))
    rr(d, x-w/2*U, y-h*U, x+w/2*U, y, 0.15*U, wall, lw, shade=False, gloss=False)
    pattern(d, x-w/2*U+lw, y-h*U+lw, x+w/2*U-lw, y-lw, U, pat, pc, rev)
    top = y-(h+w*0.42)*U
    poly(d, [(x-(w/2+0.55)*U, y-h*U), (x, top), (x+(w/2+0.55)*U, y-h*U)], roof, lw)
    d.polygon([(x, top), (x+(w/2+0.55)*U, y-h*U), (x, y-h*U)], fill=shd(roof))
    if drips:
        for k in range(6):
            dx = x-(w/2-0.3)*U+k*(w-0.6)/5*U; L = (0.3+0.25*((k*7) % 3))*U*(0.6+0.4*abs(math.sin(t*1.5+k)))
            d.rounded_rectangle([dx-0.1*U, y-h*U-0.05*U, dx+0.1*U, y-h*U+L], 0.1*U, fill=roof)
    rr(d, x-0.5*U, y-1.9*U, x+0.5*U, y, 0.25*U, (130,80,52), lw, shade=False, gloss=False)
    wc = (255,214,128) if warm else (176,224,252)
    for sg in (-1, 1): rr(d, x+sg*1.9*U-0.55*U, y-3.2*U, x+sg*1.9*U+0.55*U, y-2.0*U, 0.12*U, wc, lw, shade=False, gloss=False)
def tarc(d, box, a0, a1, col, w):
    d.arc(box, a0, a1, fill=OL, width=w+6); d.arc(box, a0, a1, fill=col, width=w)
def draw_cham(d, x, y, U, t=0.0, rb=0.0, mood='happy', brush=True, dark=False, brushcol=(250,120,180), tear=False, hop=0.0, paint=0.0):
    lw = max(3, int(U*0.06)); y = y-abs(math.sin(t*7))*hop*U
    def C(i, base=GRAY):
        if dark: return (46,44,64)
        q = min(1.0, max(0.0, rb*1.6-i*0.12)); return lerpc(base, RB[i % 6], q)
    # curly tail
    tx, ty = x-1.0*U, y-0.7*U
    for k, (r, c) in enumerate(((0.75, 0), (0.48, 5), (0.26, 4))):
        tarc(d, [tx-r*U-0.25*U*k, ty-r*U, tx+r*U-0.25*U*k, ty+r*U], 90, 360, C(c), max(4, int(0.26*U*(1-k*0.25))))
    # body
    ell(d, x-0.95*U, y-1.45*U, x+0.95*U, y-0.05*U, C(1), lw)
    ell(d, x-0.55*U, y-1.0*U, x+0.55*U, y-0.15*U, lit(C(2), 1.12) if not dark else C(2), max(2, lw//2))
    for sg in (-1, 1): ell(d, x+sg*0.55*U-0.25*U, y-0.25*U, x+sg*0.55*U+0.25*U, y+0.08*U, C(3), max(2, lw//2))
    # head
    hx, hy = x+0.1*U, y-2.05*U
    for k in range(4):
        cx = hx-0.45*U+k*0.3*U; poly(d, [(cx-0.17*U, hy-0.6*U), (cx, hy-0.95*U+0.05*U*math.sin(t*5+k)), (cx+0.17*U, hy-0.6*U)], C(5), max(2, lw//2))
    ell(d, hx-0.85*U, hy-0.75*U, hx+0.85*U, hy+0.6*U, C(3), lw)
    for sg in (-1, 1):
        ex, ey = hx+sg*0.6*U, hy-0.25*U
        ell(d, ex-0.38*U, ey-0.38*U, ex+0.38*U, ey+0.38*U, C(4), max(2, lw//2))
        if dark: d.ellipse([ex-0.17*U, ey-0.17*U, ex+0.17*U, ey+0.17*U], fill=(255,236,120)); continue
        d.ellipse([ex-0.25*U, ey-0.25*U, ex+0.25*U, ey+0.25*U], fill=(255,255,255))
        if mood == 'happy':
            d.arc([ex-0.16*U, ey-0.12*U, ex+0.16*U, ey+0.16*U], 200, 340, fill=K, width=lw)
        else:
            lk = 0.05*U*math.sin(t*2)
            d.ellipse([ex-0.13*U+lk, ey-0.13*U, ex+0.13*U+lk, ey+0.13*U], fill=K); d.ellipse([ex-0.07*U+lk, ey-0.1*U, ex-0.01*U+lk, ey-0.04*U], fill=(255,255,255))
            if mood == 'sad': d.line([ex-0.25*U, ey-0.42*U+sg*0.06*U, ex+0.2*U, ey-0.42*U-sg*0.06*U], fill=K, width=lw)
        if tear and sg > 0:
            q = (t*1.1) % 1; d.ellipse([ex-0.06*U, ey+0.3*U+q*0.5*U, ex+0.06*U, ey+0.44*U+q*0.5*U], fill=(130,205,255))
    if not dark:
        for sg in (-1, 1): d.ellipse([hx+sg*0.42*U-0.12*U, hy+0.2*U, hx+sg*0.42*U+0.12*U, hy+0.33*U], fill=(250,150,160))
        if mood == 'sad': d.arc([hx-0.2*U, hy+0.3*U, hx+0.2*U, hy+0.5*U], 200, 340, fill=K, width=lw)
        elif mood == 'shock': d.ellipse([hx-0.12*U, hy+0.15*U, hx+0.12*U, hy+0.45*U], fill=(78,24,46))
        else: d.pieslice([hx-0.25*U, hy+0.05*U, hx+0.25*U, hy+0.45*U], 0, 180, fill=(88,26,48))
    if paint > 0 and not dark:
        for k in range(5):
            if k/5 < paint: d.ellipse([x-0.7*U+k*0.35*U-0.13*U, y-1.2*U+((k*3) % 4)*0.15*U-0.13*U, x-0.7*U+k*0.35*U+0.13*U, y-1.2*U+((k*3) % 4)*0.15*U+0.13*U], fill=RB[k])
    if brush:
        bx, by = x+0.95*U, y-0.8*U; a = 0.25*math.sin(t*6)
        ex, ey = bx+math.sin(a)*2.2*U, by-math.cos(a)*2.2*U
        d.line([bx, by, ex, ey], fill=OL, width=lw+6); d.line([bx, by, ex, ey], fill=(200,140,80), width=lw+1)
        ell(d, bx-0.2*U, by-0.2*U, bx+0.2*U, by+0.2*U, C(3), max(2, lw//2))
        poly(d, [(ex-0.3*U, ey), (ex+0.3*U, ey), (ex+0.4*U, ey-0.7*U), (ex, ey-0.95*U), (ex-0.4*U, ey-0.7*U)], (46,44,64) if dark else brushcol, lw)
def draw_bucket(d, x, y, U, col=(250,120,180)):
    lw = max(3, int(U*0.06))
    poly(d, [(x-0.6*U, y-1.1*U), (x+0.6*U, y-1.1*U), (x+0.5*U, y), (x-0.5*U, y)], (190,196,210), lw)
    ell(d, x-0.6*U, y-1.25*U, x+0.6*U, y-0.95*U, col, max(2, lw//2))
    d.rounded_rectangle([x+0.2*U, y-1.0*U, x+0.38*U, y-0.4*U], 0.09*U, fill=col)
def draw_splat(d, x, y, U, col=(250,120,180), s=1.0):
    r = 0.5*U*s; d.ellipse([x-r, y-r, x+r, y+r], fill=col)
    for k in range(7):
        a = k*0.9+0.3; rr_ = 0.16*U*s*(1+(k % 3)*0.4); cx, cy = x+math.cos(a)*r*1.25, y+math.sin(a)*r*1.25
        d.ellipse([cx-rr_, cy-rr_, cx+rr_, cy+rr_], fill=col)
def draw_flash(d, x, y, U):
    lw = max(2, int(U*0.05))
    rr(d, x-0.15*U, y-0.15*U, x+0.6*U, y+0.15*U, 0.08*U, (240,80,80), lw, shade=False, gloss=False)
    ell(d, x+0.5*U, y-0.22*U, x+0.75*U, y+0.22*U, (255,250,200), lw)
_ph = _fn(draw_phouse); _cham = _fn(draw_cham); _bucket = _fn(draw_bucket); _splat = _fn(draw_splat); _fl = _fn(draw_flash)
_bush = _fn(draw_bush2); _stree = _fn(draw_sumtree)
def _lamp(d, x, y, k): draw_lamp(d, x, y, k)

def grass(cx, cz, par): return (120,200,96) if par else (112,190,90)
def street_g(cx, cz, par):
    if -1.0 < cz < 3.5: return (214,204,194) if par else (204,194,184)
    return grass(cx, cz, par)
def night_g(cx, cz, par):
    if -1.0 < cz < 3.5: return (96,90,120) if par else (90,84,114)
    return (56,80,80) if par else (52,74,76)
def mk(cam, tgt, t, kind='day'):
    if kind == 'night': return Scene(cam, tgt, t, amb=(182,186,238), haze=(40,40,80), rain=0.0)
    return Scene(cam, tgt, t, amb=(255,252,244), haze=(200,226,250), rain=0.0)
def street(S, looks, revs=None, night=False, z=-7.0, xs=(-14, -6.8, 0, 6.8, 14)):
    S.hills([(-100, (150,200,150) if not night else (50,60,100), 20, 1), (-80, (120,190,130) if not night else (40,50,90), 12, 2)])
    S.ground(night_g if night else street_g, size=2.0, n=22)
    for i, x in enumerate(xs):
        S.add((x, 0, z), _ph, look=looks[i % len(looks)], rev=1.0 if revs is None else revs[i], warm=night)
    for x in ((xs[0]+xs[1])/2, (xs[3]+xs[4])/2): S.add((x, 0, z+1.2), _stree, s=0.8)
def night_sky(t):
    img = gradient((18,22,64), (70,64,130)).copy(); d = ImageDraw.Draw(img); rng = np.random.default_rng(8)
    for i in range(130):
        x = rng.uniform(0, RW); y = rng.uniform(0, RH*0.6); r = rng.uniform(1.2, 3.0)
        d.ellipse([x-r, y-r, x+r, y+r], fill=(255,252,230))
    d.ellipse([705, 245, 875, 415], fill=(252,248,226))
    return img
def cyc(t, looks, per=1.0):
    k = int(t/per); q = (t-k*per)/per
    return looks[k % len(looks)], ease(min(1, q/0.35)), q < 0.35

def build(si, t, p):
    T = START[si]+t
    if si == 0:
        S = mk((lerp(-0.4, 0.4, p), 3.0, lerp(9.0, 8.0, ease(p))), (0, 3.6, -3), t)
        lk, rv, popping = cyc(t, [DOTS, ZEBRA, RAINBOW, CHECK, DOTS], 0.95)
        S.hills([(-100, (150,200,150), 20, 1), (-80, (120,190,130), 12, 2)])
        S.ground(street_g, size=2.0, n=22)
        S.add((0, 0, -5), _ph, look=lk, rev=rv, drips=True, t=t)
        S.add((-8.2, 0, -6), _ph, look=STRIPES, rev=1.0); S.add((8.2, 0, -6), _ph, look=HEARTS, rev=1.0)
        if popping: sparkle(S, (0, 3.5, -4.6), (t % 0.95)*2.0, col=RB[int(t/0.95) % 6])
        kid(S, (-0.6, 0, 1.8), t, 1.25, anim='flail', mood='shock', phase=0.3, **HERO)
        S.add((2.6, 7.4, 0.8), _big, text=["POP!", "WHAT?!", "AGAIN?!", "NOOO!", "POP!"][int(t/0.95) % 5], s=0.5, col=(255,236,140))
        return S, summer_sky(T), 'sum'
    if si == 1:
        S = mk((0.4, 3.0, lerp(7.6, 6.6, ease(p))), (0, 3.0, -2), t)
        S.hills([(-100, (150,200,150), 20, 1)]); S.ground(street_g, size=2.0, n=20)
        S.add((0, 0, -4), _ph, look=DOTS, rev=1.0, drips=True, t=t)
        for k, (x, y_, c) in enumerate(((-3.8, 1.4, (250,120,180)), (3.6, 2.2, (150,80,200)), (-2.6, 5.0, (250,120,180)))):
            S.add((x, y_, -3.6), _splat, col=c, s=0.9)
        kid(S, (-1.4, 0, 0.8), t, 1.25, anim='flail', mood='shock', phase=0.3, fx=1, **HERO)
        kid(S, (2.6, 0, 0.2), t, 1.05, anim='point', mood='joy', phase=1.0, fx=-1, **TOWN[2])
        if t > 0.5: S.add((-0.4, 5.7, 0.8), _big, text="POLKA DOTS?!", s=0.46, col=(255,170,220))
        return S, summer_sky(T), 'sum'
    if si == 2:
        S = mk((lerp(-3.0, 3.0, p), 3.4, 11.5), (lerp(-3.0, 3.0, p), 3.0, -3), t)
        looks = [CHECK, ZEBRA, DOTS, RAINBOW, HEARTS]
        revs = [ease(min(1, max(0, (t-0.15-[2, 0, 9, 1, 3][i]*0.45)/0.35))) for i in range(5)]; revs[2] = 1.0
        street(S, looks, revs)
        for i, x in enumerate((-14, -6.8, 6.8, 14)):
            if revs[[0, 1, 3, 4][i]] > 0.3 and revs[[0, 1, 3, 4][i]] < 1: sparkle(S, (x, 3, -6.5), revs[[0, 1, 3, 4][i]], col=(255,240,200))
        for k, x in enumerate((-9.5, -3.6, 3.6, 9.5)):
            kid(S, (x, 0, 0.6+(k % 2)*0.8), t, 1.05, anim='flail' if k % 2 else 'point', mood='shock', phase=k*1.3, fx=-1 if x > 0 else 1, **TOWN[k])
        kid(S, (lerp(-3.0, 3.0, p), 0, 2.6), t, 1.15, anim='hands', mood='shock', phase=0.3, **HERO)
        S.add((lerp(-3.0, 3.0, p), 8.2, -1), _big, text="ZEBRA?!" if t < 1.2 else "RAINBOW?!", s=0.7, col=(255,236,140))
        return S, summer_sky(T), 'sum'
    if si == 3:
        S = mk((lerp(0.6, 0.0, p), 2.4, lerp(7.6, 6.8, ease(p))), (0.6, 2.6, -2), t, 'night')
        S.hills([(-100, (50,60,100), 20, 1)]); S.ground(night_g, size=2.0, n=20)
        S.add((1.8, 0, -5.5), _ph, look=DOTS, rev=1.0, warm=False)
        S.add((-6.5, 0, -1.0), _lamp); S.glow((-6.5, 5.0, -1.0), 3.0, (255,220,150), 0.8)
        kid(S, (-1.6, 0, 0.6), t, 1.2, anim='reach', mood='focus', phase=0.3, fx=1, shadow=False, **HERO)
        hx, hy, hz = hands((-1.6, 0, 0.6), 1.2, 'reach')[1]
        S.add((hx, hy, hz+0.05), _fl, s=1.0)
        S.add((-1.4, 0, 1.9), _bush, s=1.3, col=(60,130,80)); S.add((1.0, 0, 2.2), _bush, s=1.1, col=(56,120,76))
        S.beam = ((hx+0.7, hy, hz+0.05), -0.55, 0.9)
        if t > 1.4: S.add((2.6, 5.6, -1.8), _big, text="...", s=0.7, col=(255,236,140))
        return S, night_sky(T), 'night'
    if si == 4:
        S = mk((0.2, 3.0, lerp(7.6, 6.8, ease(p))), (0.6, 3.2, -3), t, 'night')
        S.hills([(-100, (50,60,100), 20, 1)]); S.ground(night_g, size=2.0, n=20)
        S.add((0.6, 0, -5.0), _ph, look=DOTS, rev=1.0, warm=False)
        cols = [(250,220,70), (100,200,100), (80,150,240), (240,80,80)]
        for k, (tt, x, y_) in enumerate(((0.3, -1.4, 2.4), (0.9, 2.4, 3.2), (1.5, -0.4, 4.4), (2.0, 2.0, 1.4))):
            if t > tt:
                S.add((x, y_, -4.7), _splat, col=cols[k], s=lerp(0.4, 1.0, ease(min(1, (t-tt)/0.15))))
                S.add((x-1.4+(k % 2)*2.8, y_+1.6, -4.0), _big, text=["SPLISH!", "SPLASH!", "SPLISH!", "SPLAT!"][k], s=0.4, col=cols[k])
        cl = ease(min(1, t/1.6))
        S.add((lerp(4.8, 3.2, cl), 0, -3.2), _cham, s=0.9, t=t, dark=True, brush=True, hop=0.2 if cl < 1 else 0.0)
        S.beam = ((-4.0, 1.6, 2.0), -0.35, 0.7)
        return S, night_sky(T), 'night'
    if si == 5:
        S = mk((0.0, 2.2, lerp(5.6, 4.8, ease(p))), (0.2, 2.2, -1), t, 'night')
        S.hills([(-100, (50,60,100), 20, 1)]); S.ground(night_g, size=2.0, n=20)
        S.add((0.6, 0, -5.0), _ph, look=DOTS, rev=1.0, warm=False)
        S.glow((0.2, 2.2, -0.8), 4.5, (255,236,190), 0.45)
        S.shadow((0.2, 0, -0.6), 1.0)
        S.add((0.2, 0, -0.6), _cham, s=1.25, t=t, mood='happy', brush=True, brushcol=(250,120,180), hop=0.15)
        if t > 0.2: sparkle(S, (0.2, 2.6, -0.4), (t-0.2)*0.8, col=(255,236,180))
        S.add((0, 0, 0.6), _bucket, s=0.7, col=(250,120,180))
        return S, night_sky(T), 'warmin'
    if si == 6:
        S = mk((0.2, 2.0, lerp(5.0, 4.4, ease(p))), (0.2, 2.0, -1), t, 'night')
        S.hills([(-100, (50,60,100), 20, 1)]); S.ground(night_g, size=2.0, n=20)
        S.add((0.6, 0, -5.0), _ph, look=DOTS, rev=1.0, warm=False)
        S.glow((0.2, 2.2, -0.8), 4.0, (255,236,190), 0.35)
        trying = t < 1.6
        S.shadow((0.2, 0, -0.6), 1.0)
        S.add((0.2, 0, -0.6), _cham, s=1.25, t=t, mood='shock' if trying else 'sad', brush=False, tear=not trying)
        if trying:
            S.add((-1.0, 3.9, -0.6), _big, text="Hmmm...", s=0.45, col=(255,236,140))
            for k in range(3): S.add((1.8+k*0.5, 3.6+((t*1.5+k*0.3) % 1.2), -0.6), _dot, size=0.12, col=(220,220,230))
        else: S.add((-0.4, 3.9, -0.6), _big, text="still gray...", s=0.42, col=(200,204,220))
        return S, night_sky(T), 'warmin'
    if si == 7:
        S = mk((lerp(0.4, -0.4, p), 3.0, lerp(8.0, 7.2, ease(p))), (0, 3.2, -3), t, 'night')
        S.hills([(-100, (50,60,100), 20, 1)]); S.ground(night_g, size=2.0, n=20)
        rv = ease(min(1, t/2.6))
        S.add((0, 0, -5.0), _ph, look=STARS, rev=rv, warm=True)
        S.glow((-6.0, 5.0, -1.0), 3.0, (255,220,150), 0.8); S.add((-6.0, 0, -1.0), _lamp)
        cx = lerp(-2.4, 2.4, rv); cy = 1.2+1.4*abs(math.sin(t*2.4))
        S.add((cx, cy, -4.2), _cham, s=1.0, t=t, mood='happy', brush=True, brushcol=(255,230,90))
        S.add((3.4, 0, -2.2), _bucket, s=0.6, col=(255,230,90))
        kid(S, (-2.4, 0, 0.8), t, 1.1, anim='idle', mood='happy', phase=0.3, look=1.0, **HERO)
        S.add((2.0, 7.2, -3.2), _heart, size=0.5)
        return S, night_sky(T), 'night'
    if si == 8:
        S = mk((0.2, 2.6, lerp(6.4, 5.6, ease(p))), (0.2, 2.4, -1), t, 'night')
        S.hills([(-100, (50,60,100), 20, 1)]); S.ground(night_g, size=2.0, n=20)
        S.add((0.4, 0, -5.0), _ph, look=STARS, rev=1.0, warm=True)
        S.glow((0.0, 2.4, -0.8), 4.5, (255,236,190), 0.3)
        rb = ease(min(1, max(0, (t-0.9)/1.6)))
        kid(S, (-1.8, 0, 0.2), t, 1.15, anim='reach' if t < 0.9 else 'point', mood='joy', phase=0.3, fx=1, **HERO)
        S.add((-3.4, 0, 0.8), _bucket, s=0.7, col=RB[int(t*3) % 6])
        S.shadow((1.5, 0, -0.4), 0.9)
        S.add((1.5, 0, -0.4), _cham, s=1.1, t=t, mood='happy' if rb > 0.3 else 'shock', brush=False, rb=rb)
        if t > 0.3: S.add((0.0, 5.0, -0.6), _big, text="HOLD STILL!", s=0.48, col=(255,236,140))
        if rb > 0.95: sparkle(S, (1.5, 2.4, -0.2), (t-2.5)*1.2, col=(255,240,200))
        return S, night_sky(T), 'warmin'
    if si == 9:
        S = mk((lerp(-1.5, 1.5, p), 3.4, 12.5), (lerp(-1.0, 1.0, p), 3.2, -3), t)
        street(S, [RAINBOW, CHECK, DOTS, HEARTS, STARS])
        for k, x in enumerate((-9.5, -5.0, 5.0, 9.5)):
            kid(S, (x, 0, 1.0+(k % 2)*0.8), t, 1.0, anim='cheer', mood='joy', phase=k*1.3, **TOWN[k])
        kid(S, (-1.6, 0, 2.4), t, 1.15, anim='cheer', mood='joy', phase=0.3, **HERO)
        S.add((1.6, 0, 2.2), _bucket, s=0.8, col=(100,200,100))
        S.add((1.6, 1.0, 2.2), _cham, s=0.85, t=t, rb=1.0, mood='happy', brush=True, brushcol=(250,160,60), hop=0.3)
        for k in range(14):
            q = (t*0.7+k*0.13) % 1.0
            S.add((-10+k*1.6, 9-q*8, 0.5), _dot, size=0.14, col=RB[k % 6])
        return S, summer_sky(T), 'sum'
    S = mk((0, 3.0, lerp(8.0, 7.2, ease(p))), (0.3, 3.4, -2), t)
    S.hills([(-100, (150,200,150), 20, 1)]); S.ground(street_g, size=2.0, n=20)
    S.add((0, 0, -5), _ph, look=RAINBOW, rev=1.0)
    kid(S, (-1.2, 0, 0.4), t, 1.3, anim='wave', mood='joy', phase=0.3, **HERO)
    S.add((1.8, 0, 0.8), _cham, s=1.0, t=t, rb=1.0, mood='happy', brush=True, brushcol=(80,150,240), hop=0.15)
    return S, summer_sky(T), 'sum'

def frame(si, t, p): return frame_generic(__import__(__name__), si, t, p)
def ending(img, t):
    chips(img, t+0.75, [("Rainbow", (255,190,210)), ("Polka dots", (255,170,220)), ("Zebra", (235,235,240)),
                        ("Galaxy stars", (190,190,255)), ("Checkers", (250,236,140)), ("Neon green", (170,240,160))])
TESTPTS = [(0, 0.0), (0, 1.5), (0, 3.0), (1, 1.2), (2, 0.6), (2, 2.4), (3, 1.6), (4, 1.0), (4, 2.4), (5, 1.4), (6, 0.8), (6, 2.8),
           (7, 1.0), (7, 2.6), (8, 0.6), (8, 2.6), (9, 1.6), (10, 0.3), (10, 2.0)]

def audio():
    A = Audio(__import__(__name__)); S_ = START; tot = A.total
    sc = [659.3, 784, 880, 987.8, 1174.7, 1318.5]
    groove(A, 0, S_[3], sc, [82.4, 110, 98, 123.5], 116, [[0,-1,2,-1,4,-1,3,-1,2,-1,1,-1,0,-1,2,-1]], v=0.08)
    for q in np.arange(0.0, DUR[0], 0.95): pop(A, q+0.02, 0.4)
    for j in range(5): pop(A, S_[2]+0.25+j*0.35, 0.3)
    for i, ts in enumerate(np.arange(S_[3], S_[5], 0.6)): A.put(A.mus, bell([659.3, 587.3, 523.3, 493.9][i % 4], 0.9, 0.035), ts)
    tension(A, S_[3], S_[5]+0.2, 77.8, 0.12)
    for tt in (0.3, 0.9, 1.5, 2.0):
        k = ar(0.25); A.put(A.sfx, lp(A.rng.standard_normal(len(k)), 1800)*np.exp(-k*14)*0.6, S_[4]+tt)
    for j, f in enumerate((784, 988, 1175, 1568)): ding(A, S_[5]+0.1+j*0.08, f, 0.16)
    for i, f in enumerate((440, 415, 392, 370)): A.put(A.mus, pluck(f, 0.9, 0.08), S_[6]+0.4+i*0.6)
    groove(A, S_[7], tot, [523.3, 587.3, 659.3, 784, 880, 1046.5], [65.4, 87.3, 98, 65.4], 120,
           [[0,-1,2,-1,3,-1,4,-1,5,-1,4,-1,3,-1,2,-1], [3,-1,4,-1,5,-1,4,-1,3,-1,2,-1,0,-1,2,-1]], v=0.11)
    for q in range(6): whoosh(A, S_[7]+0.3+q*0.45, 0.2)
    for j, f in enumerate((1175, 1318.5, 1568, 1760, 1976)): ding(A, S_[8]+0.9+j*0.3, f, 0.18)
    cheer(A, S_[9]+0.2, 2.6)
    finish_audio(A, f"{V3}/paint_mix.wav")

if __name__ == "__main__": main(__import__(__name__))
