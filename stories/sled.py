import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'engine'))
from common3 import *
from common3 import _fn, _char, _tag, _dot, _star, _heart, _big
from sled_script import SCRIPT
NAME = 'sled'
CAPS = [l for l, _ in SCRIPT]
HOT = {"sled", "UP", "hill.", "zoomed", "ME", "mayor's,", "mailman's,", "Grandma's!", "top,", "pulling", "rope.",
       "tiny", "polar", "bear", "cub!", "somebody", "whole", "town", "down", "uphill...", "tight!", "YOUR", "snow"}
DUR = durations(NAME, 9, [3.4, 2.8, 3.6, 3.0, 3.0, 3.4, 3.2, 3.0, 3.4])
START = list(np.cumsum([0]+DUR[:-1]))
HERO = dict(shirt=(130,100,230), hat='beanie', hatcol=(60,200,160), hair=(110,60,35))
TOWN = [dict(shirt=(120,200,120), hat='beanie', hatcol=(250,200,60), hair=(235,200,90)),
        dict(shirt=(240,110,130), hat='cap', hatcol=(90,150,240), hair=(180,80,50)),
        dict(shirt=(90,200,200), hat=None, hair=(60,40,30)),
        dict(shirt=(250,170,70), hat='beanie', hatcol=(230,80,90), hair=(40,35,45)),
        dict(shirt=(170,130,240), hat=None, hair=(235,200,90))]
MAYOR = dict(shirt=(70,70,110), hat=None, hair=(200,200,210))
MAIL = dict(shirt=(80,120,200), hat='cap', hatcol=(80,120,200), hair=(60,40,30))
GRAN = dict(shirt=(200,110,170), hat=None, hair=(228,228,238), pants=(110,80,120))
SLEDC = [(230,60,70), (60,150,240), (250,190,50), (90,200,120), (240,120,200), (250,140,60), (140,110,240)]

# ---------- the hill ----------
HZ = -5.0; HW = 8.0; HH = 5.5
def hh(u): return HH*0.5*(1+math.cos(math.pi*u/HW)) if abs(u) < HW else 0.0
def hs(u): return -HH*0.5*math.pi/HW*math.sin(math.pi*u/HW) if abs(u) < HW else 0.0
def draw_hill(d, x, y, U):
    lw = max(3, int(U*0.05)); us = np.linspace(-HW-2, HW+2, 60)
    pts = [(x+u*U, y-hh(u)*U) for u in us]+[(x+(HW+2)*U, y+2*U), (x-(HW+2)*U, y+2*U)]
    d.polygon([(px, py-lw) for px, py in pts[:60]]+pts[60:], fill=OL)
    d.polygon(pts, fill=(248,251,255))
    sh = [(x+u*U, y-hh(u)*U*0.55) for u in np.linspace(0.5, HW+2, 30)]+[(x+(HW+2)*U, y+2*U), (x+0.5*U, y+2*U)]
    d.polygon(sh, fill=(226,236,252))
    for k, u0 in enumerate((-5.5, -2.5, 3.0, 5.6)):
        d.arc([x+(u0-0.8)*U, y-hh(u0)*U*0.7-0.3*U, x+(u0+0.8)*U, y-hh(u0)*U*0.7+0.3*U], 200, 340, fill=(210,224,248), width=max(2, lw//2))
_hill = _fn(draw_hill)
def draw_pile(d, x, y, U, wob=0.0):
    lw = max(3, int(U*0.05)); w = 1.5*(1+0.08*wob); h = 1.3*(1-0.08*wob)
    for ox, r in ((-0.8, 0.7), (0.0, 1.0), (0.8, 0.75)):
        ell(d, x+(ox*w-r)*U, y-(h+r*0.5)*U, x+(ox*w+r)*U, y+0.1*U, (250,252,255), lw)
    d.rectangle([x-1.9*w*U, y-0.25*U, x+1.9*w*U, y+0.2*U], fill=(250,252,255))
_pile = _fn(draw_pile)
def draw_sled(d, x, y, U, ang=0.0, fx=1, col=(230,60,70)):
    lw = max(2, int(U*0.06)); ca, sa = math.cos(ang), math.sin(ang)
    def tr(p):
        lx, ly = p[0]*fx, p[1]; return (x+(lx*ca-ly*sa)*U, y-(lx*sa+ly*ca)*U)
    run = [tr(p) for p in ((-1.1, 0.0), (0.85, 0.0), (1.15, 0.12), (1.25, 0.35))]
    d.line(run, fill=OL, width=lw*3); d.line(run, fill=(90,90,110), width=lw)
    for px in (-0.7, 0.5): d.line([tr((px, 0.0)), tr((px, 0.15))], fill=OL, width=lw*2)
    body = [tr(p) for p in ((-1.05, 0.12), (0.8, 0.12), (1.1, 0.35), (1.25, 0.98), (1.02, 1.05), (0.85, 0.86), (-1.05, 0.86))]
    poly(d, body, col, lw)
    d.line([tr((-0.95, 0.7)), tr((0.82, 0.7))], fill=lit(col, 1.3), width=max(2, int(U*0.08)))
_sled = _fn(draw_sled)
def draw_tophat(d, x, y, U):
    lw = max(2, int(U*0.05))
    rr(d, x-0.42*U, y-1.1*U, x+0.42*U, y-0.05*U, 0.06*U, (40,36,56), lw, shade=False, gloss=False)
    d.rectangle([x-0.42*U+lw, y-0.35*U, x+0.42*U-lw, y-0.2*U], fill=(220,70,80))
    ell(d, x-0.72*U, y-0.14*U, x+0.72*U, y+0.08*U, (40,36,56), lw)
_tophat = _fn(draw_tophat)

def draw_cub(d, x, y, U, t=0.0, mood='happy', ropes=False, wave=False):
    lw = max(3, int(U*0.06)); y = y-abs(math.sin(t*5))*0.05*U
    w = (252,250,242); sh_ = (226,232,246); pk = (255,190,205)
    ell(d, x-1.0*U, y-1.7*U, x+1.0*U, y, w, lw)
    d.ellipse([x-0.55*U, y-1.3*U, x+0.55*U, y-0.15*U], fill=sh_)
    for sx in (-0.5, 0.5): ell(d, x+sx*U-0.32*U, y-0.38*U, x+sx*U+0.32*U, y+0.08*U, w, lw)
    for sg in (-1, 1):
        ax = x+sg*0.95*U; ay = y-1.3*U
        if wave and sg > 0: ax2, ay2 = ax+0.5*U, ay-0.9*U+math.sin(t*12)*0.15*U
        else: ax2, ay2 = ax+sg*0.25*U, ay+0.55*U
        d.line([ax, ay, ax2, ay2], fill=OL, width=int(0.5*U)+lw*2); d.line([ax, ay, ax2, ay2], fill=w, width=int(0.5*U))
        if ropes and not (wave and sg > 0):
            for j in range(3): d.line([ax2, ay2, ax2+sg*(1.6+j*0.5)*U, ay2+(0.9+j*0.35)*U], fill=(190,140,90), width=max(2, int(U*0.07)))
    hx, hy = x, y-2.55*U
    for sg in (-1, 1):
        ell(d, hx+sg*0.72*U-0.32*U, hy-1.12*U, hx+sg*0.72*U+0.32*U, hy-0.48*U, w, lw)
        d.ellipse([hx+sg*0.72*U-0.16*U, hy-0.96*U, hx+sg*0.72*U+0.16*U, hy-0.64*U], fill=pk)
    ell(d, hx-1.05*U, hy-0.95*U, hx+1.05*U, hy+0.85*U, w, lw)
    ell(d, hx-0.45*U, hy+0.1*U, hx+0.45*U, hy+0.7*U, (255,253,248), max(2, lw//2))
    d.ellipse([hx-0.17*U, hy+0.13*U, hx+0.17*U, hy+0.36*U], fill=K)
    if mood == 'sad': d.arc([hx-0.18*U, hy+0.46*U, hx+0.18*U, hy+0.66*U], 200, 340, fill=K, width=lw)
    else: d.arc([hx-0.2*U, hy+0.3*U, hx+0.2*U, hy+0.6*U], 20, 160, fill=K, width=lw)
    for sg in (-1, 1):
        ex, ey = hx+sg*0.45*U, hy-0.2*U; r = 0.2*U
        if mood == 'happy': d.arc([ex-r, ey-r*0.8, ex+r, ey+r], 200, 340, fill=K, width=lw+1)
        else:
            d.ellipse([ex-r, ey-r*1.2, ex+r, ey+r*1.2], fill=(40,40,70)); d.ellipse([ex-r*0.55, ey-r*0.75, ex+r*0.1, ey-r*0.1], fill=(255,255,255))
            d.ellipse([ex+r*0.15, ey+r*0.25, ex+r*0.45, ey+r*0.55], fill=(255,255,255))
            if mood == 'sad': d.line([ex-r*1.3, ey-r*1.8-sg*0.07*U, ex+r*1.3, ey-r*1.8+sg*0.07*U], fill=K, width=lw)
        d.ellipse([ex+sg*0.22*U-0.15*U, ey+0.34*U, ex+sg*0.22*U+0.15*U, ey+0.5*U], fill=(255,175,200))
    # little scarf
    d.rounded_rectangle([hx-0.8*U, hy+0.72*U, hx+0.8*U, hy+1.02*U], radius=int(0.12*U), fill=(60,190,220), outline=OL, width=lw)
    rr(d, hx+0.35*U, hy+0.9*U, hx+0.7*U, hy+1.6*U, 0.1*U, (60,190,220), lw, shade=False, gloss=False)
_cub = _fn(draw_cub)

# ---------- helpers ----------
def wline(S, a, b, col=(190,140,90), w=0.06, dz=0.05):
    pa, pb = S.P(a), S.P(b)
    if pa[2] <= 0.6 or pb[2] <= 0.6: return
    k = (pa[3]+pb[3])/2
    S.items.append((max(pa[2], pb[2])+dz, lambda d, x, y, kk, A=pa, B=pb, ww=max(2, int(w*k)): (d.line([A[0], A[1], B[0], B[1]], fill=OL, width=ww+4), d.line([A[0], A[1], B[0], B[1]], fill=col, width=ww)), 0, 0, 1, {}))
def spos(u, lane=0): return (u, hh(u)+0.1, HZ+0.5+lane*0.35)
def rider(S, u, lane, t, who, s=0.6, fx=1, mood='shock', anim='flail', col=(230,60,70), phase=0.0, tophat=False, cub=False):
    x, y, z = spos(u, lane); a = math.atan(hs(u))
    S.add((x, y, z+0.02), _sled, s=s*1.05, ang=a, fx=fx, col=col)
    if cub: S.add((x, y+0.55*s, z), _cub, s=s*0.62, t=t, mood='happy', wave=True)
    else:
        S.add((x, y+0.2*s, z), _char, s=s, t=t, anim=anim, mood=mood, phase=phase, fx=fx, pants=who.get('pants', (60,66,96)),
              **{k: v for k, v in who.items() if k != 'pants'})
        if tophat: S.add((x, y+0.2*s+3.0*s, z+0.01), _tophat, s=s)
    return (x, y, z)
def front(u, lane, fx, s=0.6):
    x, y, z = spos(u, lane); a = math.atan(hs(u))
    return (x+fx*1.2*s*math.cos(a), y+0.6*s+1.2*s*abs(math.sin(a))*(1 if fx*hs(u) > 0 else -1), z)

_snowh = _fn(draw_snowhouse); _pine = _fn(draw_snowpine)
def day_ground(cx, cz, par): return (246,250,255) if par else (234,240,252)
def hillside(S, t, pile=True, wob=0.0):
    S.hills([(-100, (214,228,250), 20, 1), (-80, (232,240,255), 12, 2)])
    S.ground(day_ground, size=2.0, n=24)
    walls = [(250,190,190), (250,230,160), (170,210,250), (190,240,200)]
    for i, x in enumerate((-17, -10, 10, 17)): S.add((x, 0, -12), _snowh, wall=walls[i], warm=False)
    for x, z in ((-10.5, -4), (10.5, -4), (-13, -7), (13, -7)): S.add((x, 0, z), _pine, s=1.0)
    S.add((0, 0, HZ), _hill)
    if pile: S.add((0.0, HH-0.15, HZ+0.15), _pile, s=0.9, wob=wob)
def mk(cam, tgt, t): return Scene(cam, tgt, t, amb=(255,253,250), haze=(214,230,250), rain=0.0)
def up(q, a, b): return lerp(a, b, ease(min(1, max(0, q))))

def build(si, t, p):
    T = START[si]+t
    if si == 0:
        S = mk((lerp(-0.3, 0.3, p), 3.8, lerp(9.4, 8.6, ease(p))), (0, 3.8, -2), t); hillside(S, t)
        for k in range(3):
            q = ((t*0.32+k/3) % 1.0)
            rider(S, lerp(-7.6, -0.8, q), k % 2, t, TOWN[k], s=0.75, fx=1, col=SLEDC[k+1], phase=k)
        rider(S, lerp(7.6, 1.2, (t*0.28+0.5) % 1.0), 0, t, TOWN[3], s=0.75, fx=-1, col=SLEDC[4], phase=2)
        kid(S, (1.5, 0, 2.6), t, 1.15, anim='point', mood='shock', phase=0.3, fx=-1, **HERO)
        S.add((0.9, 0, 3.2), _sled, s=1.0, col=SLEDC[0])
        if t > 0.3: S.add((-2.2, 9.4, -3), _big, text="UP?!", s=0.9, col=(255,236,140))
        return S, summer_sky(T), 'sum'
    if si == 1:
        q = max(0, (t-0.35)/(DUR[1]-0.5)); u = lerp(-7.2, -1.4, q**1.6)
        x, y, z = spos(u, 1)
        S = mk((x+0.6, y+2.2, z+6.4), (x+0.4, y+1.6, z), t); hillside(S, t)
        rider(S, u, 1, t, HERO, s=0.85, fx=1, mood='shock', anim='flail' if t > 0.35 else 'idle', col=SLEDC[0])
        if t > 0.35:
            for k in range(4): S.add((x-1.4-k*0.7, y+0.4+k*0.05, z+0.2), _dot, size=0.14-k*0.02, col=(255,255,255))
            S.add((x+0.3, y+4.4, z), _big, text="WHOA!", s=0.55, col=(255,236,140))
        return S, summer_sky(T), 'sum'
    if si == 2:
        S = mk((lerp(-0.3, 0.3, p), 4.4, 7.6), (0, 3.9, -4), t); hillside(S, t)
        n = DUR[2]/3; seg = min(2, int(t/n)); tt = t-seg*n
        plan = [(MAYOR, -7.6, -1.6, 0, 1, True, "MAYOR!"), (MAIL, 7.6, 1.8, 0, -1, False, "MAILMAN!"), (GRAN, -7.6, -3.4, 1, 1, False, "GRANDMA!")]
        for k, (who, a, b, lane, fx, th, lab) in enumerate(plan):
            if k > seg: u = a; mood = 'happy'; anim = 'idle'
            elif k < seg: u = b; mood = 'shock'; anim = 'flail'
            else: u = lerp(a, b, ease(min(1, tt/(n*0.75)))); mood = 'shock'; anim = 'flail'
            pos = rider(S, u, lane, t, who, s=0.62, fx=fx, mood=mood, anim=anim, col=SLEDC[k+1], phase=k, tophat=th)
            if k == seg: S.add((pos[0]*0.55, pos[1]+3.4, pos[2]+0.1), _big, text=lab, s=0.62, col=(255,236,140))
        return S, summer_sky(T), 'sum'
    if si == 3:
        wob = math.sin(t*14)*min(1, t)
        S = mk((lerp(-0.6, 0.0, p), HH+2.0, HZ+8.2), (0, HH+0.6, HZ), t); hillside(S, t, wob=wob)
        top = (0.0, HH+0.5, HZ+0.2)
        parked = [(HERO, -1.6, 1, 1, SLEDC[0], False), (MAYOR, -3.0, 0, 1, SLEDC[1], True), (GRAN, -4.3, 1, 1, SLEDC[3], False), (MAIL, 2.2, 0, -1, SLEDC[2], False)]
        for k, (who, u, lane, fx, col, th) in enumerate(parked):
            tug = 0.12*math.sin(t*14+k)
            rider(S, u+tug*fx, lane, t, who, s=0.62, fx=fx, mood='shock', anim='idle' if k else 'point', col=col, phase=k, tophat=th)
            wline(S, front(u+tug*fx, lane, fx, 0.62), top, dz=0.08)
        if t > 0.6: S.add((1.6, HH+3.6, HZ+0.3), _big, text="TUG!", s=0.45+0.05*math.sin(t*14), col=(255,236,140))
        if t > 1.6: S.add((-1.4, HH+4.4, HZ+0.3), _big, text="TUG!", s=0.45, col=(255,236,140))
        return S, summer_sky(T), 'sum'
    if si == 4:
        op = ease(min(1, max(0, (t-0.45)/0.5)))
        cz = lerp(HZ+8.0, HZ+4.4, ease(p))
        S = mk((0.0, HH+lerp(2.0, 1.6, ease(p)), cz), (0.2, HH+lerp(0.8, 1.4, ease(p)), HZ), t); hillside(S, t, pile=op < 0.5, wob=math.sin(t*20))
        rider(S, -1.6, 1, t, HERO, s=0.62, fx=1, mood='shock', anim='flail', col=SLEDC[0])
        rider(S, -3.0, 0, t, MAYOR, s=0.62, fx=1, mood='shock', anim='idle', col=SLEDC[1], tophat=True)
        if op > 0:
            S.add((0.2, HH-0.3+op*0.3, HZ+0.4), _cub, s=0.25+0.4*op, t=t, mood='calm', ropes=True)
            if t < 1.6: sparkle(S, (0.2, HH+1.2, HZ+0.6), (t-0.45)*1.1, col=(255,255,255))
            S.add((0.0, HH+0.0, HZ+0.35), _pile, s=0.9*(1-op)+0.5*op, wob=0.0)
        return S, summer_sky(T), 'sum'
    if si == 5:
        S = mk((0.0, HH+1.6, lerp(HZ+4.2, HZ+3.7, ease(p))), (0.0, HH+1.5, HZ), t); hillside(S, t, pile=False)
        S.add((0.0, HH-0.1, HZ+0.4), _cub, s=0.62, t=t*0.3, mood='sad', ropes=True)
        S.add((0.0, HH-0.3, HZ+0.35), _pile, s=0.5)
        return S, summer_sky(T), 'sum'
    if si == 6:
        S = mk((lerp(-0.5, 0.5, p), 4.6, lerp(7.6, 7.0, ease(p))), (0, 4.0, -4), t); hillside(S, t, pile=False)
        rider(S, lerp(0.4, 4.4, (t*0.22) % 1.0), 1, t, HERO, s=0.78, fx=1, mood='joy', anim='cheer', col=SLEDC[0])
        rider(S, lerp(0.4, 4.4, (t*0.22+0.15) % 1.0), 2.2, t, {}, s=1.05, fx=1, col=SLEDC[5], cub=True)
        for k in range(5):
            side = -1; q = (t*0.3+0.1+k*0.2) % 1.0
            rider(S, side*lerp(0.6, 7.4, q), k % 2, t, TOWN[k], s=0.72, fx=side, mood='joy', anim='cheer', col=SLEDC[(k+1) % 7], phase=k)
        if t > 0.6: hearts(S, 0, HH+3.6, HZ+0.5, t, 4)
        if t > 0.3: S.add((1.4, 9.6, -3), _big, text="WHEEE!", s=0.7, col=(255,236,140))
        return S, summer_sky(T), 'sum'
    if si == 7:
        q = max(0, (t-0.6)/(DUR[7]-0.8)); u = lerp(-7.4, -3.2, q**1.5)
        x_, y_, z_ = spos(u, 1); S = mk((x_+1.6, y_+3.0, z_+8.0), (x_+1.9, y_+2.2, z_), t); hillside(S, t, pile=False)
        S.add((0.3, HH+0.05, HZ+0.3), _cub, s=0.45, t=t, mood='happy', wave=True)
        rider(S, u, 1, t, HERO, s=0.72, fx=1, mood='joy' if t > 0.6 else 'happy', anim='flail' if t > 0.6 else 'idle', col=SLEDC[0])
        if t > 1.0: S.add((x_+1.6, y_+3.8, HZ+1), _big, text="HOLD ON!", s=0.5, col=(255,236,140))
        return S, summer_sky(T), 'sum'
    S = mk((0, 3.6, lerp(7.8, 7.2, ease(p))), (0.2, 3.6, -1), t); hillside(S, t, pile=False)
    kid(S, (-1.3, 0, 0.6), t, 1.15, anim='cheer', mood='joy', phase=0.3, **HERO)
    S.add((-0.3, 0, 1.4), _sled, s=1.0, col=SLEDC[0])
    S.add((1.8, 0, 0.2), _cub, s=0.62, t=t, mood='happy', wave=True)
    return S, summer_sky(T), 'sum'

def frame(si, t, p): return frame_generic(__import__(__name__), si, t, p)
def ending(img, t):
    chips(img, t, [("Sledding", (255,180,200)), ("Snowball fight", (170,220,255)), ("Snowman", (255,230,140)), ("Hot cocoa", (210,170,130)), ("Snow angels", (210,190,255)), ("Snow fort", (180,230,160))])
TESTPTS = [(0, 0.0), (0, 1.6), (1, 0.6), (1, 2.2), (2, 0.6), (2, 1.9), (2, 3.3), (3, 1.0), (3, 2.4), (4, 0.4), (4, 1.4), (4, 2.6), (5, 1.6), (6, 1.4), (7, 0.4), (7, 2.2), (8, 0.3), (8, 2.6)]

def audio():
    A = Audio(__import__(__name__)); S_ = START; tot = A.total
    sc = [523.3, 587.3, 659.3, 784, 880, 1046.5]
    groove(A, 0, S_[3], sc, [65.4, 87.3, 98, 65.4], 120, [[0,-1,2,-1,4,-1,2,-1,3,-1,1,-1,2,-1,-1,-1]], v=0.09)
    for k in range(3): whoosh(A, 0.2+k*1.0, 0.3)
    riser(A, S_[1]+0.3, DUR[1]-0.4, 0.35); whoosh(A, S_[1]+0.4, 0.5)
    for k in range(3): riser(A, S_[2]+k*DUR[2]/3, DUR[2]/3*0.75, 0.3); pop(A, S_[2]+k*DUR[2]/3+DUR[2]/3*0.75, 0.3)
    tension(A, S_[3], S_[4]+0.5, 69.3, 0.12)
    for k in range(int(DUR[3]/0.45)): thud(A, S_[3]+0.3+k*0.45, 0.3)
    pop(A, S_[4]+0.5, 0.45)
    for j, f in enumerate((1568, 1975.5, 2349.3)): ding(A, S_[4]+0.55+j*0.08, f, 0.13)
    for i, f in enumerate((440, 415, 392, 370)): A.put(A.mus, pluck(f, 0.9, 0.08), S_[5]+0.2+i*0.4)
    groove(A, S_[6], tot, sc, [65.4, 87.3, 98, 65.4], 128,
           [[0,-1,2,-1,3,-1,4,-1,5,-1,4,-1,3,-1,2,-1], [3,-1,4,-1,5,-1,4,-1,3,-1,2,-1,0,-1,2,-1]], v=0.11)
    for k in range(int(DUR[6]/0.8)): whoosh(A, S_[6]+k*0.8, 0.25)
    cheer(A, S_[6]+0.3, DUR[6]-0.4)
    riser(A, S_[7]+0.6, DUR[7]-0.8, 0.3)
    for j, f in enumerate((1175, 1568, 1976)): ding(A, S_[8]+0.5+j*0.12, f, 0.16)
    finish_audio(A, f"{V3}/sled_mix.wav")

if __name__ == "__main__": main(__import__(__name__))
