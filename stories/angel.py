import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'engine'))
from common3 import *
from common3 import _fn, _char, _tag, _dot, _star, _heart, _big
from angel_script import SCRIPT
NAME = 'angel'
CAPS = [l for l, _ in SCRIPT]
HOT = {"snow", "angel", "flies", "away.", "jumped", "flew", "off!", "mayor's,", "Grandma's,", "dog's!", "park,", "glowing.",
       "tiny", "baby", "star!", "fell", "sky", "home.", "whole", "town", "lift", "up!", "away...", "wave!", "YOU", "wish", "star?"}
DUR = durations(NAME, 9, [3.2, 2.8, 3.6, 3.2, 2.8, 3.2, 3.2, 3.4, 3.4])
START = list(np.cumsum([0]+DUR[:-1]))
HERO = dict(shirt=(240,90,110), hat='beanie', hatcol=(80,170,240), hair=(120,70,40))
TOWN = [dict(shirt=(120,200,120), hat='beanie', hatcol=(250,200,60), hair=(235,200,90)),
        dict(shirt=(150,120,230), hat='cap', hatcol=(240,110,130), hair=(40,35,45)),
        dict(shirt=(90,200,200), hat=None, hair=(180,80,50)),
        dict(shirt=(250,170,70), hat='beanie', hatcol=(230,80,90), hair=(60,40,30))]
MAYOR = dict(shirt=(70,70,110), hat=None, hair=(200,200,210))
GRAN = dict(shirt=(200,110,170), hat=None, hair=(228,228,238), pants=(110,80,120))
BISCUIT = (236,186,104); PINK = (255,150,200)
SNOWW = (252,253,255); IMPR = (222,232,250)

# ---------- props ----------
def draw_dog(d, x, y, U, fur=BISCUIT, spot=None, outfit=None, t=0.0, mood='happy', walk=0.0, wag=1.0, phase=0.0, twirl=0.0):
    lw = max(3, int(U*0.06)); ear = shd(fur, 0.72)
    bob = abs(math.sin(t*8+phase))*0.12*U*walk
    y0 = y; y = y-bob
    light = lit(fur, 1.08)
    # cape behind
    if outfit in ('cape', 'crown'):
        cc = (230,50,60) if outfit == 'cape' else (140,80,200)
        fl = math.sin(t*6+phase)*0.15*U
        poly(d, [(x-0.55*U, y-1.45*U), (x+0.55*U, y-1.45*U), (x+0.95*U+fl, y-0.15*U), (x-0.95*U+fl, y-0.15*U)], cc, lw)
    # tail
    a = math.pi-0.75+math.sin(t*14*wag+phase)*0.4*wag
    capsule(d, x+0.55*U, y-0.9*U, 0.7*U, 0.22*U, a, fur, lw)
    # back legs
    for sg in (-1, 1):
        lift = max(0.0, math.sin(t*8+phase+sg*1.6))*0.18*U*walk
        rr(d, x+sg*0.55*U-0.17*U, y-0.6*U-lift, x+sg*0.55*U+0.17*U, y0-lift, 0.12*U, shd(fur, 0.9), lw, shade=False, gloss=False)
    # body
    ell(d, x-0.72*U, y-1.55*U, x+0.72*U, y-0.25*U, fur, lw)
    d.ellipse([x-0.4*U, y-1.25*U, x+0.4*U, y-0.4*U], fill=light)
    if spot: d.ellipse([x+0.15*U, y-1.35*U, x+0.6*U, y-0.95*U], fill=spot)
    # front legs
    for sg in (-1, 1):
        lift = max(0.0, math.sin(t*8+phase+sg*1.6+1.6))*0.18*U*walk
        rr(d, x+sg*0.25*U-0.16*U, y-0.75*U-lift, x+sg*0.25*U+0.16*U, y0-lift, 0.12*U, fur, lw, shade=False, gloss=False)
        ell(d, x+sg*0.25*U-0.22*U, y0-0.16*U-lift, x+sg*0.25*U+0.22*U, y0+0.04*U-lift, light, lw)
    # outfit on body
    if outfit == 'tutu':
        for layer, (col, yy, w) in enumerate((((255,120,180), -0.62, 1.12), (PINK, -0.78, 1.0), ((255,200,230), -0.94, 0.86))):
            pts = []
            n = 9
            sp = twirl*0.25*U*math.sin(t*20)
            for i in range(n+1):
                px = x-w*U+2*w*U*i/n
                pts.append((px+sp*0.2, y+yy*U+(0.16*U if i % 2 == 0 else 0)))
            pts += [(x+w*0.7*U, y+(yy-0.3)*U), (x-w*0.7*U, y+(yy-0.3)*U)]
            poly(d, pts, col, lw)
    if outfit == 'bow':
        cx, cy = x, y-1.45*U
        poly(d, [(cx, cy), (cx-0.5*U, cy-0.25*U), (cx-0.5*U, cy+0.25*U)], (80,140,240), lw)
        poly(d, [(cx, cy), (cx+0.5*U, cy-0.25*U), (cx+0.5*U, cy+0.25*U)], (80,140,240), lw)
        ell(d, cx-0.13*U, cy-0.13*U, cx+0.13*U, cy+0.13*U, (60,110,210), lw)
        for px, py in ((-0.33, -0.05), (0.33, 0.05)): d.ellipse([cx+px*U-0.05*U, cy+py*U-0.05*U, cx+px*U+0.05*U, cy+py*U+0.05*U], fill=(255,255,255))
    if outfit == 'shades':
        d.arc([x-0.45*U, y-1.75*U, x+0.45*U, y-1.0*U], 20, 160, fill=(250,210,70), width=max(3, int(U*0.08)))
        ell(d, x-0.12*U, y-1.1*U, x+0.12*U, y-0.86*U, (250,210,70), lw)
    # head
    hx, hy = x, y-1.95*U
    for sg in (-1, 1):
        flap = math.sin(t*10+phase+sg)*0.06*U*(walk+twirl)
        ell(d, hx+sg*0.62*U-0.22*U, hy-0.45*U+flap, hx+sg*0.62*U+0.22*U, hy+0.35*U+flap, ear, lw)
    ell(d, hx-0.62*U, hy-0.6*U, hx+0.62*U, hy+0.55*U, fur, lw)
    if spot: d.ellipse([hx-0.5*U, hy-0.5*U, hx-0.1*U, hy-0.1*U], fill=spot)
    ell(d, hx-0.32*U, hy+0.0*U, hx+0.32*U, hy+0.45*U, light, lw)
    d.ellipse([hx-0.13*U, hy+0.02*U, hx+0.13*U, hy+0.2*U], fill=K)
    d.ellipse([hx-0.07*U, hy+0.04*U, hx-0.01*U, hy+0.09*U], fill=(255,255,255))
    ey = hy-0.2*U
    for sg in (-1, 1):
        ex = hx+sg*0.26*U; r = 0.1*U
        if mood == 'happy': d.arc([ex-r, ey-r, ex+r, ey+r], 200, 340, fill=K, width=lw)
        else:
            sc = 1.3 if mood == 'shock' else 1.0
            d.ellipse([ex-r*sc, ey-r*1.2*sc, ex+r*sc, ey+r*1.2*sc], fill=K)
            d.ellipse([ex-r*0.55, ey-r*0.8, ex-r*0.05, ey-r*0.3], fill=(255,255,255))
    my = hy+0.3*U
    if mood == 'shock': d.ellipse([hx-0.09*U, my, hx+0.09*U, my+0.16*U], fill=(110,40,60), outline=OL)
    else:
        d.arc([hx-0.15*U, my-0.08*U, hx, my+0.06*U], 20, 160, fill=K, width=max(2, lw-1))
        d.arc([hx, my-0.08*U, hx+0.15*U, my+0.06*U], 20, 160, fill=K, width=max(2, lw-1))
        if mood == 'happy': ell(d, hx-0.08*U, my+0.02*U, hx+0.08*U, my+0.2*U, (250,110,130), max(2, lw-1))
    d.ellipse([hx-0.48*U, hy+0.1*U, hx-0.3*U, hy+0.22*U], fill=(250,160,170))
    d.ellipse([hx+0.3*U, hy+0.1*U, hx+0.48*U, hy+0.22*U], fill=(250,160,170))
    # head outfits
    if outfit == 'shades':
        for sg in (-1, 1):
            rr(d, hx+sg*0.27*U-0.2*U, ey-0.14*U, hx+sg*0.27*U+0.2*U, ey+0.12*U, 0.06*U, (30,30,40), lw, shade=False, gloss=False)
            d.line([hx+sg*0.27*U-0.12*U, ey-0.06*U, hx+sg*0.27*U-0.02*U, ey-0.06*U], fill=(150,150,180), width=max(2, lw-1))
        d.line([hx-0.07*U, ey-0.04*U, hx+0.07*U, ey-0.04*U], fill=(30,30,40), width=lw)
    if outfit == 'pirate':
        poly(d, [(hx-0.85*U, hy-0.45*U), (hx+0.85*U, hy-0.45*U), (hx+0.5*U, hy-1.05*U), (hx, hy-0.85*U), (hx-0.5*U, hy-1.05*U)], (40,36,48), lw)
        d.ellipse([hx-0.1*U, hy-0.78*U, hx+0.1*U, hy-0.58*U], fill=(255,255,255))
        d.line([hx-0.55*U, hy-0.45*U, hx+0.1*U, ey+0.05*U], fill=(30,30,40), width=lw)
        ell(d, hx+0.12*U, ey-0.13*U, hx+0.4*U, ey+0.13*U, (30,30,40), lw)
    if outfit == 'crown':
        cy = hy-0.45*U
        poly(d, [(hx-0.42*U, cy), (hx+0.42*U, cy), (hx+0.46*U, cy-0.5*U), (hx+0.22*U, cy-0.25*U), (hx, cy-0.55*U), (hx-0.22*U, cy-0.25*U), (hx-0.46*U, cy-0.5*U)], (250,206,70), lw)
        d.ellipse([hx-0.07*U, cy-0.2*U, hx+0.07*U, cy-0.06*U], fill=(230,60,90))
    if outfit == 'tutu':
        for sg in (-1, 1): ell(d, hx+sg*0.22*U-0.2*U, hy-0.75*U, hx+sg*0.22*U+0.2*U, hy-0.5*U, PINK, lw)
        ell(d, hx-0.09*U, hy-0.7*U, hx+0.09*U, hy-0.54*U, (255,110,170), lw)
    if outfit == 'cape':
        rr(d, hx-0.55*U, ey-0.15*U, hx+0.55*U, ey+0.1*U, 0.08*U, (230,50,60), lw, shade=False, gloss=False)
        for sg in (-1, 1): d.ellipse([hx+sg*0.26*U-0.07*U, ey-0.07*U, hx+sg*0.26*U+0.07*U, ey+0.05*U], fill=(255,255,255))
_dog = _fn(draw_dog)

def draw_angel(d, x, y, U, sq=1.0, t=0.0, flap=1.0, ears=False, phase=0.0, mood='happy'):
    lw = max(2, int(U*0.05)); face = sq > 0.7
    fill = SNOWW if face else lerpc(IMPR, SNOWW, max(0, (sq-0.3)/0.4))
    def P(dx, dy): return (x+dx*U, y-dy*U*sq)
    a = flap*0.4*math.sin(t*10+phase)
    for sg in (-1, 1):
        sx, sy = sg*0.22, 1.95; pts = [P(sx, sy)]
        for k, th in enumerate(np.linspace(math.radians(62)+a, math.radians(-38)+a, 9)):
            r = 1.5*(1.0+0.07*(k % 2))
            pts.append(P(sx+sg*r*math.cos(th), sy+r*math.sin(th)))
        poly(d, pts, fill, lw)
        if face:
            for j in (0.55, 0.95):
                th = math.radians(12)+a; d.line([P(sx+sg*0.35*math.cos(th), sy+0.35*math.sin(th)), P(sx+sg*(j+0.35)*math.cos(th), sy+(j+0.35)*math.sin(th))], fill=(205,220,248), width=max(2, lw))
    sk = [P(-0.34, 1.98), P(0.34, 1.98)]
    for k, u in enumerate(np.linspace(0.85, -0.85, 9)): sk.append(P(u, 0.12 if k % 2 else 0.02))
    poly(d, sk, fill, lw)
    if ears:
        for sg in (-1, 1): ell(d, *P(sg*0.42-0.2, 2.95), *P(sg*0.42+0.2, 2.2), fill, lw)
        tx = 0.85; d.line([P(tx, 0.6), P(tx+0.5, 1.0+0.2*math.sin(t*14))], fill=OL, width=int(0.24*U)+lw*2)
        d.line([P(tx, 0.6), P(tx+0.5, 1.0+0.2*math.sin(t*14))], fill=fill, width=int(0.24*U))
    ell(d, *P(-0.5, 3.1), *P(0.5, 2.05), fill, lw)
    if face:
        hx, hy = P(0, 2.58); r = 0.09*U
        for sg in (-1, 1):
            ex = hx+sg*0.18*U
            if mood == 'happy': d.arc([ex-r*1.3, hy-r*1.2, ex+r*1.3, hy+r*1.2], 200, 340, fill=K, width=max(2, lw))
            else: d.ellipse([ex-r, hy-r*1.3, ex+r, hy+r*1.3], fill=K)
            d.ellipse([ex+sg*0.1*U-0.08*U, hy+0.14*U, ex+sg*0.1*U+0.08*U, hy+0.24*U], fill=(255,180,200))
        d.arc([hx-0.15*U, hy+0.02*U, hx+0.15*U, hy+0.26*U], 20, 160, fill=K, width=max(2, lw))
_angel = _fn(draw_angel)

def star5(cx, cy, R, r, rot=0.0):
    return [(cx+(R if i % 2 == 0 else r)*math.sin(rot+i*math.pi/5), cy-(R if i % 2 == 0 else r)*math.cos(rot+i*math.pi/5)) for i in range(10)]
def draw_babystar(d, x, y, U, t=0.0, mood='happy', look=0.0):
    lw = max(3, int(U*0.07)); cx, cy = x, y-1.25*U; rot = 0.08*math.sin(t*3)
    poly(d, star5(cx, cy, 1.35*U, 0.68*U, rot), (255,206,60), lw)
    d.polygon(star5(cx-0.06*U, cy-0.1*U, 1.0*U, 0.5*U, rot), fill=(255,232,120))
    hy = cy-0.05*U-look*0.1*U
    for sg in (-1, 1):
        ex, ey = cx+sg*0.3*U, hy; r = 0.17*U
        if mood == 'happy': d.arc([ex-r, ey-r*0.8, ex+r, ey+r], 200, 340, fill=K, width=lw)
        else:
            d.ellipse([ex-r, ey-r*1.25, ex+r, ey+r*1.25], fill=(40,40,70))
            d.ellipse([ex-r*0.55, ey-r*0.8-look*r*0.3, ex+r*0.1, ey-r*0.15-look*r*0.3], fill=(255,255,255))
            d.ellipse([ex+r*0.15, ey+r*0.25, ex+r*0.45, ey+r*0.55], fill=(255,255,255))
            if mood == 'sad': d.line([ex-r*1.3, ey-r*1.9-sg*0.06*U, ex+r*1.3, ey-r*1.9+sg*0.06*U], fill=K, width=lw)
        d.ellipse([ex+sg*0.16*U-0.13*U, ey+0.28*U, ex+sg*0.16*U+0.13*U, ey+0.42*U], fill=(255,150,150))
    my = hy+0.33*U
    if mood == 'sad':
        d.arc([cx-0.14*U, my+0.06*U, cx+0.14*U, my+0.24*U], 200, 340, fill=K, width=lw)
        ty = cy+0.15*U+((t*0.8) % 1)*0.35*U; ell(d, cx+0.36*U, ty, cx+0.48*U, ty+0.18*U, (140,200,255), max(2, lw//2))
    elif mood == 'calm': d.ellipse([cx-0.08*U, my, cx+0.08*U, my+0.16*U], fill=(110,40,60), outline=OL)
    else: d.chord([cx-0.18*U, my-0.08*U, cx+0.18*U, my+0.24*U], 0, 180, fill=(110,40,60), outline=K, width=max(2, lw//2))
_bstar = _fn(draw_babystar)
def draw_tophat(d, x, y, U):
    lw = max(2, int(U*0.05))
    rr(d, x-0.42*U, y-1.1*U, x+0.42*U, y-0.05*U, 0.06*U, (40,36,56), lw, shade=False, gloss=False)
    d.rectangle([x-0.42*U+lw, y-0.35*U, x+0.42*U-lw, y-0.2*U], fill=(220,70,80))
    ell(d, x-0.72*U, y-0.14*U, x+0.72*U, y+0.08*U, (40,36,56), lw)
_tophat = _fn(draw_tophat); _dog = _fn(draw_dog)
_snowh = _fn(draw_snowhouse); _pine = _fn(draw_snowpine); _lamp = _fn(draw_lamp)

# ---------- helpers ----------
def day_ground(cx, cz, par): return (246,250,255) if par else (234,240,252)
def town(S, t, park=False):
    S.hills([(-100, (214,228,250), 20, 1), (-80, (232,240,255), 12, 2)])
    S.ground(day_ground, size=2.0, n=24)
    walls = [(250,190,190), (250,230,160), (170,210,250), (190,240,200), (230,190,250)]
    if park:
        for x, z in ((-7, -8), (-3, -10), (3, -10), (7, -8), (-9, -3), (9, -3), (-5, -14), (5, -14)): S.add((x, 0, z), _pine, s=1.1)
        for x in (-5.5, 5.5): S.add((x, 0, -1.5), _lamp, s=0.9)
    else:
        for i, x in enumerate((-14, -7, 0, 7, 14)): S.add((x, 0, -11), _snowh, wall=walls[i], warm=False)
        for x, z in ((-10.5, -5), (10.5, -5), (-4, -7), (4, -7)): S.add((x, 0, z), _pine, s=0.9)
def mk(cam, tgt, t): return Scene(cam, tgt, t, amb=(255,253,250), haze=(214,230,250), rain=0.0)
def angel(S, pos, t, s=0.9, sq=1.0, glow=True, **kw):
    if glow and sq > 0.7: S.glow((pos[0], pos[1]+1.8*s, pos[2]-0.05), 2.2*s, (220,236,255), 0.5)
    S.add(pos, _angel, s=s, sq=sq, t=t, **kw)
def peel(S, base, t, t0, s=0.9, fx=1, **kw):
    """an imprint at base that sits up at t0 and flies off up/sideways."""
    q = (t-t0)/0.45
    if q < 0: angel(S, base, t, s=s, sq=0.32, flap=0, **kw); return base
    sq = lerp(0.32, 1.0, ease(min(1, q)))
    f = max(0, t-t0-0.45)
    pos = (base[0]+fx*f**1.4*2.2, base[1]+f**1.5*3.2, base[2]-f*0.8)
    angel(S, pos, t, s=s, sq=sq, flap=min(1, q), **kw)
    if 0 < q < 2: sparkle(S, (base[0], base[1]+1.0*s, base[2]+0.1), (t-t0)*1.2, col=(255,255,255))
    return pos
def mayor(S, pos, t, s=1.0, **kw):
    kid(S, pos, t, s, **{**MAYOR, **kw}); S.add((pos[0], pos[1]+3.05*s, pos[2]+0.01), _tophat, s=s)

def build(si, t, p):
    T = START[si]+t
    if si == 0:
        S = mk((lerp(-0.3, 0.3, p), 3.8, lerp(9.2, 8.5, ease(p))), (0, 3.8, -2), t); town(S, t)
        for k, (x0, y0, ph) in enumerate(((-4.5, 3.0, 0.0), (-1.0, 5.2, 0.4), (3.6, 4.0, 0.7))):
            q = (t*0.35+ph) % 1.0
            angel(S, (x0+q*1.6, y0+q*3.2, -2.5-k*0.6), t, s=0.85, phase=k*1.3)
        peel(S, (-2.0, 0, 1.6), t, 0.7, s=0.9, fx=-1, phase=2)
        kid(S, (1.6, 0, 2.6), t, 1.15, anim='point', mood='shock', phase=0.3, fx=-1, **HERO)
        if t > 0.3: S.add((0.8, 9.6, -3), _big, text="FLYING?!", s=0.75, col=(255,236,140))
        return S, summer_sky(T), 'sum'
    if si == 1:
        S = mk((0.3, 2.4, lerp(7.2, 6.6, ease(p))), (-0.2, lerp(2.2, 3.4, ease(max(0, (t-1.0)/1.2))), 0), t); town(S, t)
        peel(S, (-1.0, 0, 0.6), t, 0.4, s=1.0, fx=-1)
        kid(S, (1.5, 0, 1.0), t, 1.05, anim='flail' if t > 0.4 else 'point', mood='shock', phase=0.3, fx=-1, **HERO)
        if t > 0.5: S.add((1.6, 5.4, 0.8), _big, text="HEY!", s=0.6, col=(255,236,140))
        return S, summer_sky(T), 'sum'
    if si == 2:
        S = mk((lerp(-0.2, 0.2, p), 3.4, 9.6), (0, 3.0, -1), t); town(S, t)
        n = DUR[2]/3; seg = min(2, int(t/n))
        plan = [(-3.3, 'mayor', "MAYOR!"), (-0.2, 'gran', "GRANDMA!"), (2.5, 'dog', "MY DOG!")]
        for k, (x0, who, lab) in enumerate(plan):
            t0 = k*n+0.3; z0 = -1.0
            shock = t > t0
            if who == 'mayor': mayor(S, (x0, 0, z0), t, 0.95, anim='flail' if shock else 'idle', mood='shock' if shock else 'happy', phase=k)
            elif who == 'gran': kid(S, (x0, 0, z0), t, 0.95, anim='flail' if shock else 'idle', mood='shock' if shock else 'happy', phase=k, **GRAN)
            else:
                S.shadow((x0, 0, z0), 0.6); S.add((x0, 0, z0), _dog, s=0.95, t=t, mood='shock' if shock else 'happy', fur=BISCUIT)
            pos = peel(S, (x0+1.05, 0, z0+0.4), t, t0, s=0.62 if who == 'dog' else 0.8, fx=1, ears=(who == 'dog'), phase=k)
            if k == seg and t > t0: S.add((0, 7.4, z0+0.2), _big, text=lab, s=0.55, col=(255,236,140))
        return S, summer_sky(T), 'sum'
    if si == 3:
        S = mk((lerp(-0.4, 0.2, p), 3.0, lerp(8.6, 7.6, ease(p))), (0, 2.2, -2), t); town(S, t, park=True)
        c = (0, 0.9, -2.4); pulse = 0.8+0.2*math.sin(t*6)
        S.glow(c, 3.2*pulse, (255,226,110), 0.9); S.add(c, _dot, size=0.45*pulse, col=(255,244,190))
        for k in range(7):
            a = t*0.9+k*2*math.pi/7
            angel(S, (c[0]+math.cos(a)*2.4, 0.6+0.35*math.sin(t*3+k), c[2]+math.sin(a)*1.2), t, s=0.7, phase=k, glow=False)
        kid(S, (2.3, 0, 1.9), t, 1.0, anim='point', mood='shock', phase=0.3, fx=-1, **HERO)
        if t > 0.8: S.add((0, 5.6, -2.4), _big, text="?!", s=0.8, col=(255,236,140))
        return S, summer_sky(T), 'sum'
    if si == 4:
        op = ease(min(1, max(0, (t-0.3)/0.5)))
        S = mk((0.0, lerp(2.4, 1.9, ease(p)), lerp(5.6, 3.0, ease(p))), (0, lerp(1.4, 1.6, ease(p)), -2.4), t); town(S, t, park=True)
        c = (0, 0.25, -2.4)
        S.glow((0, 1.4, -2.5), 4.0, (255,226,110), 0.8)
        for sg in (-1, 1):
            for j in range(2): angel(S, (sg*(1.6+op*0.9+j*1.1), 0.3+0.2*math.sin(t*3+j), -2.8-j*0.6), t, s=0.62, phase=j+sg, glow=False)
        S.add(c, _bstar, s=0.25+0.9*op, t=t, mood='calm' if t < 1.4 else 'happy')
        if t < 1.6: sparkle(S, (0, 1.3, -2.2), (t-0.3)*1.1, col=(255,240,160))
        return S, summer_sky(T), 'sum'
    if si == 5:
        S = mk((0.0, 1.9, lerp(3.2, 2.9, ease(p))), (0, 1.7, -2.4), t); town(S, t, park=True)
        lift = max(0, math.sin(t*2.2))*0.5
        S.glow((0, 1.4+lift, -2.5), 3.2, (255,226,110), 0.6)
        for sg in (-1, 1):
            angel(S, (sg*1.7, 0.3+lift, -2.6), t, s=0.62, phase=sg, glow=False, flap=1.6, mood='worry')
        S.add((0, 0.25+lift, -2.4), _bstar, s=0.95, t=t, mood='sad', look=1.0)
        for k in range(5): S.add((1.6-k*0.35, 4.4-k*0.6, -3.4), _star, r=0.12-k*0.015, col=(255,240,170))
        return S, summer_sky(T), 'sum'
    if si == 6:
        S = mk((lerp(-0.3, 0.3, p), 4.6, 9.6), (0, 5.0, -2), t); town(S, t, park=True)
        r = ease(min(1, t/(DUR[6]*0.85))); sc = (0, 3.6+r*4.4, -2.6)
        S.glow((sc[0], sc[1]+1.2, sc[2]), 4.0, (255,226,110), 0.8)
        for k in range(6):
            a = t*1.6+k*2*math.pi/6
            angel(S, (sc[0]+math.cos(a)*2.0, sc[1]-0.3+0.6*math.sin(a), sc[2]+math.sin(a)*0.8), t, s=0.55, phase=k, glow=False)
        S.add(sc, _bstar, s=0.75, t=t, mood='happy')
        crowd = [(-4.4, TOWN[0]), (-2.4, MAYOR), (2.4, GRAN), (4.4, TOWN[1])]
        for k, (x0, who) in enumerate(crowd):
            kid(S, (x0, 0, 0.8), t, 0.9, anim='cheer', mood='joy', phase=k, **who)
            if who is MAYOR: S.add((x0, 0.0+3.05*0.9+abs(math.sin(t*5+k))*0.4*0.9, 0.81), _tophat, s=0.9)
            peel(S, (x0+0.9, 0, 1.4), t, 0.3+k*0.35, s=0.6, fx=(1 if x0 < 0 else -1), phase=k)
        kid(S, (0, 0, 1.2), t, 0.95, anim='cheer', mood='joy', phase=0.3, **HERO)
        if t > 0.6: hearts(S, 0, sc[1]+3.2, sc[2], t, 4)
        if t > 0.4: S.add((-2.6, 10.6, -3), _big, text="LIFT!", s=0.75, col=(255,236,140))
        return S, summer_sky(T), 'sum'
    if si == 7:
        S = mk((0.6, 2.6, lerp(7.0, 6.4, ease(p))), (0.4, 3.8, 0), t); town(S, t)
        sp = (2.2, 6.4, -3.0); S.glow((sp[0], sp[1]+0.9, sp[2]), 3.0, (255,226,110), 0.8)
        S.add(sp, _bstar, s=0.5, t=t, mood='happy')
        for k in range(4):
            a = t*1.4+k*math.pi/2; angel(S, (sp[0]+math.cos(a)*1.4, sp[1]+0.3*math.sin(a), sp[2]+math.sin(a)*0.5), t, s=0.35, phase=k, glow=False)
        peel(S, (-2.3, 0, 0.4), t, 0.8, s=0.8, fx=1)
        kid(S, (-0.4, 0, 1.2), t, 1.1, anim='wave', mood='joy', phase=0.3, **HERO)
        if t > 1.2: S.add((-0.6, 7.8, -2), _big, text="BYE!", s=0.6, col=(255,236,140))
        return S, summer_sky(T), 'sum'
    S = mk((0, 3.6, lerp(7.8, 7.2, ease(p))), (0.2, 3.8, -1), t); town(S, t)
    sp = (1.9, 5.0, -1.6); S.glow((sp[0], sp[1]+0.9, sp[2]), 3.0, (255,226,110), 0.8)
    S.add(sp, _bstar, s=0.6, t=t, mood='happy')
    angel(S, (-1.6+0.2*math.sin(t*2), 4.9, -2.0), t, s=0.55, phase=1)
    kid(S, (-1.2, 0, 0.6), t, 1.15, anim='cheer', mood='joy', phase=0.3, **HERO)
    return S, summer_sky(T), 'sum'

def frame(si, t, p): return frame_generic(__import__(__name__), si, t, p)
def ending(img, t):
    chips(img, t, [("A puppy", (255,180,200)), ("Snow day", (170,220,255)), ("Superpowers", (255,230,140)), ("Pizza party", (250,190,130)), ("A dragon", (210,190,255)), ("Fly like a bird", (180,230,160))])
TESTPTS = [(0, 0.0), (0, 1.6), (1, 0.3), (1, 1.0), (1, 2.2), (2, 0.6), (2, 1.9), (2, 3.3), (3, 1.0), (3, 2.4), (4, 0.4), (4, 1.4), (4, 2.6), (5, 1.6), (6, 1.4), (7, 0.4), (7, 2.2), (8, 0.3), (8, 2.6)]

def audio():
    A = Audio(__import__(__name__)); S_ = START; tot = A.total
    sc = [523.3, 587.3, 659.3, 784, 880, 1046.5]
    groove(A, 0, S_[3], sc, [65.4, 87.3, 98, 65.4], 120, [[0,-1,2,-1,4,-1,2,-1,3,-1,1,-1,2,-1,-1,-1]], v=0.09)
    for k in range(3): whoosh(A, 0.3+k*1.0, 0.3)
    pop(A, 0.7, 0.3)
    pop(A, S_[1]+0.4, 0.4); riser(A, S_[1]+0.6, DUR[1]-0.8, 0.3); whoosh(A, S_[1]+0.9, 0.5)
    for k in range(3): pop(A, S_[2]+k*DUR[2]/3+0.3, 0.35); whoosh(A, S_[2]+k*DUR[2]/3+0.75, 0.4)
    tension(A, S_[3], S_[4]+0.3, 69.3, 0.12)
    for j in range(6): ding(A, S_[3]+0.4+j*0.45, 1568 if j % 2 else 1318.5, 0.06)
    pop(A, S_[4]+0.3, 0.45)
    for j, f in enumerate((1568, 1975.5, 2349.3, 3136)): ding(A, S_[4]+0.35+j*0.08, f, 0.13)
    for i, f in enumerate((440, 415, 392, 370)): A.put(A.mus, pluck(f, 0.9, 0.08), S_[5]+0.2+i*0.4)
    groove(A, S_[6], tot, sc, [65.4, 87.3, 98, 65.4], 128,
           [[0,-1,2,-1,3,-1,4,-1,5,-1,4,-1,3,-1,2,-1], [3,-1,4,-1,5,-1,4,-1,3,-1,2,-1,0,-1,2,-1]], v=0.11)
    riser(A, S_[6]+0.2, DUR[6]-0.4, 0.35); cheer(A, S_[6]+0.3, DUR[6]-0.4)
    for k in range(4): whoosh(A, S_[6]+0.3+k*0.35, 0.25)
    whoosh(A, S_[7]+1.25, 0.35)
    for j, f in enumerate((1175, 1568, 1976)): ding(A, S_[8]+0.5+j*0.12, f, 0.16)
    finish_audio(A, f"{V3}/angel_mix.wav")

if __name__ == "__main__": main(__import__(__name__))
