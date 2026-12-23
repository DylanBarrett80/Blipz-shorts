import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'engine'))
from common3 import *
from common3 import _fn, _char, _tag, _dot, _star, _heart, _big
from snowball_script import SCRIPT
NAME = 'snowball'
CAPS = [l for l, _ in SCRIPT]
HOT = {"snowball", "throw", "flying", "back.", "hit", "ME", "face!", "mayor's", "hat,", "mailman,", "dog!", "giant",
       "rolled", "door.", "cracked", "tiny", "snow", "fox!", "nobody", "played", "whole", "town", "fight", "back!", "YOU"}
DUR = durations(NAME, 9, [3.4, 2.8, 3.6, 3.0, 3.0, 3.4, 3.2, 3.0, 3.4])
START = list(np.cumsum([0]+DUR[:-1]))
HERO = dict(shirt=(250,160,60), hat='beanie', hatcol=(60,140,230), hair=(110,60,35))
TOWN = [dict(shirt=(120,200,120), hat='beanie', hatcol=(250,200,60), hair=(235,200,90)),
        dict(shirt=(150,120,230), hat=None, hair=(40,35,45)),
        dict(shirt=(240,110,130), hat='cap', hatcol=(90,150,240), hair=(180,80,50)),
        dict(shirt=(90,200,200), hat=None, hair=(60,40,30)),
        dict(shirt=(250,210,90), hat='beanie', hatcol=(170,120,230), hair=(90,60,40))]
MAYOR = dict(shirt=(70,70,110), hat=None, hair=(200,200,210))
MAIL = dict(shirt=(80,120,200), hat='cap', hatcol=(80,120,200), hair=(60,40,30))

def draw_ball(d, x, y, U, r=0.35, crack=0.0):
    lw = max(2, int(U*0.05)); R = r*U
    ell(d, x-R, y-R, x+R, y+R, (250,252,255), lw)
    d.ellipse([x-R*0.55, y-R*0.6, x-R*0.1, y-R*0.25], fill=(255,255,255))
    d.arc([x-R*0.8, y-R*0.8, x+R*0.8, y+R*0.8], 20, 120, fill=(200,214,240), width=max(2, int(R*0.12)))
    if crack > 0:
        pts = [(x-R*0.9, y), (x-R*0.4, y-R*0.2), (x, y+R*0.15), (x+R*0.45, y-R*0.15), (x+R*0.9, y)]
        n = max(2, int(len(pts)*min(1, crack)))
        d.line(pts[:n], fill=(120,140,180), width=max(2, int(R*0.06)))
_ballf = _fn(draw_ball)
def draw_half(d, x, y, U, r=1.6, side=-1):
    lw = max(3, int(U*0.05)); R = r*U
    d.chord([x-R-lw, y-R-lw, x+R+lw, y+R+lw], 90 if side < 0 else 270, 270 if side < 0 else 450, fill=OL)
    d.chord([x-R, y-R, x+R, y+R], 90 if side < 0 else 270, 270 if side < 0 else 450, fill=(246,250,255))
_half = _fn(draw_half)
def draw_splat(d, x, y, U, a=1.0):
    rng = np.random.default_rng(5); lw = max(2, int(U*0.05))
    for i in range(7):
        ang = i*2*math.pi/7; r = (0.25+0.15*rng.random())*U*a
        cx, cy = x+math.cos(ang)*0.35*U*a, y+math.sin(ang)*0.3*U*a
        d.ellipse([cx-r-lw, cy-r-lw, cx+r+lw, cy+r+lw], fill=OL)
    for i in range(7):
        ang = i*2*math.pi/7; r = (0.25+0.15*rng.random())*U*a
        cx, cy = x+math.cos(ang)*0.35*U*a, y+math.sin(ang)*0.3*U*a
        d.ellipse([cx-r, cy-r, cx+r, cy+r], fill=(250,252,255))
    d.ellipse([x-0.45*U*a, y-0.4*U*a, x+0.45*U*a, y+0.4*U*a], fill=(250,252,255))
_splat = _fn(draw_splat)
def draw_tophat(d, x, y, U, tilt=0.0):
    lw = max(2, int(U*0.05)); x = x+tilt*0.3*U
    rr(d, x-0.42*U, y-1.1*U, x+0.42*U, y-0.05*U, 0.06*U, (40,36,56), lw, shade=False, gloss=False)
    d.rectangle([x-0.42*U+lw, y-0.35*U, x+0.42*U-lw, y-0.2*U], fill=(220,70,80))
    ell(d, x-0.72*U, y-0.14*U, x+0.72*U, y+0.08*U, (40,36,56), lw)
_tophat = _fn(draw_tophat)
def draw_dog(d, x, y, U, t=0.0, shock=False):
    lw = max(2, int(U*0.05)); c = (200,150,100); b = abs(math.sin(t*8))*0.1*U
    for lx in (-0.6, -0.3, 0.35, 0.65): rr(d, x+lx*U-0.1*U, y-0.6*U, x+lx*U+0.1*U, y, 0.05*U, c, lw, shade=False, gloss=False)
    ell(d, x-0.9*U, y-1.2*U-b, x+0.9*U, y-0.5*U-b, c, lw)
    d.line([x-0.85*U, y-1.0*U-b, x-1.3*U, y-1.5*U-b+math.sin(t*20)*0.1*U], fill=OL, width=lw*3); d.line([x-0.85*U, y-1.0*U-b, x-1.3*U, y-1.5*U-b+math.sin(t*20)*0.1*U], fill=c, width=lw*2)
    hx, hy = x+0.9*U, y-1.5*U-b
    ell(d, hx-0.5*U, hy-0.45*U, hx+0.5*U, hy+0.4*U, c, lw)
    ell(d, hx-0.6*U, hy-0.4*U, hx-0.3*U, hy+0.2*U, (150,100,70), lw); ell(d, hx+0.3*U, hy-0.4*U, hx+0.6*U, hy+0.2*U, (150,100,70), lw)
    for sg in (-1, 1):
        r = 0.08*U*(1.6 if shock else 1); d.ellipse([hx+sg*0.17*U-r, hy-0.12*U-r, hx+sg*0.17*U+r, hy-0.12*U+r], fill=K)
    d.ellipse([hx-0.1*U, hy+0.05*U, hx+0.1*U, hy+0.18*U], fill=K)
_dog = _fn(draw_dog)

def draw_fox(d, x, y, U, t=0.0, mood='happy', ball=False):
    lw = max(3, int(U*0.06)); y = y-abs(math.sin(t*5))*0.06*U
    w = (250,252,255); pk = (255,190,210)
    tw = math.sin(t*4)*0.2*U
    d.ellipse([x-2.0*U-lw, y-1.4*U+tw-lw, x-0.4*U+lw, y-0.4*U+tw+lw], fill=OL); d.ellipse([x-2.0*U, y-1.4*U+tw, x-0.4*U, y-0.4*U+tw], fill=w)
    ell(d, x-0.9*U, y-1.5*U, x+0.9*U, y, w, lw)
    for sx in (-0.45, 0.45): ell(d, x+sx*U-0.25*U, y-0.3*U, x+sx*U+0.25*U, y+0.05*U, w, lw)
    hx, hy = x, y-2.2*U
    for sg in (-1, 1):
        poly(d, [(hx+sg*0.35*U, hy-0.5*U), (hx+sg*0.95*U, hy-1.5*U), (hx+sg*1.0*U, hy-0.2*U)], w, lw)
        d.polygon([(hx+sg*0.5*U, hy-0.45*U), (hx+sg*0.88*U, hy-1.15*U), (hx+sg*0.9*U, hy-0.35*U)], fill=pk)
    poly(d, [(hx-1.0*U, hy-0.3*U), (hx+1.0*U, hy-0.3*U), (hx+0.55*U, hy+0.5*U), (hx, hy+0.75*U), (hx-0.55*U, hy+0.5*U)], w, lw)
    ell(d, hx-0.85*U, hy-0.9*U, hx+0.85*U, hy+0.3*U, w, lw)
    d.ellipse([hx-0.14*U, hy+0.45*U, hx+0.14*U, hy+0.65*U], fill=K)
    for sg in (-1, 1):
        ex, ey = hx+sg*0.35*U, hy-0.2*U; r = 0.17*U
        if mood == 'happy': d.arc([ex-r, ey-r*0.8, ex+r, ey+r], 200, 340, fill=K, width=lw+1)
        else:
            d.ellipse([ex-r, ey-r*1.25, ex+r, ey+r*1.25], fill=(60,120,200)); d.ellipse([ex-r*0.55, ey-r*0.7, ex+r*0.55, ey+r*0.7], fill=K)
            d.ellipse([ex-r*0.5, ey-r*0.85, ex-r*0.05, ey-r*0.4], fill=(255,255,255))
            if mood == 'sad': d.line([ex-r*1.3, ey-r*1.9-sg*0.06*U, ex+r*1.3, ey-r*1.9+sg*0.06*U], fill=K, width=lw)
        d.ellipse([ex+sg*0.15*U-0.13*U, ey+0.28*U, ex+sg*0.15*U+0.13*U, ey+0.42*U], fill=(255,170,200))
    d.chord([hx-0.75*U, hy+0.35*U, hx+0.75*U, hy+0.95*U], 0, 180, fill=(225,50,70), outline=OL, width=lw)
    rr(d, hx+0.25*U, hy+0.6*U, hx+0.6*U, hy+1.4*U, 0.1*U, (225,50,70), lw, shade=False, gloss=False)
    if ball: draw_ball(d, x+0.9*U, y-1.0*U, U, 0.45)
_fox = _fn(draw_fox)

_snowh = _fn(draw_snowhouse); _pine = _fn(draw_snowpine)
def day_ground(cx, cz, par): return (246,250,255) if par else (232,238,252)
def street(S, t):
    S.hills([(-100, (214,228,250), 20, 1), (-80, (232,240,255), 12, 2)])
    S.ground(day_ground, size=2.0, n=24)
    walls = [(250,190,190), (250,230,160), (170,210,250), (190,240,200), (230,200,250)]
    for i, x in enumerate((-15, -7.5, 0, 7.5, 15)): S.add((x, 0, -7), _snowh, wall=walls[i], warm=False)
    for x in (-19, 19): S.add((x, 0, -5), _pine, s=1.0)
def mk(cam, tgt, t): return Scene(cam, tgt, t, amb=(255,253,250), haze=(214,230,250), rain=0.0)
def arc(a, b, q, h=2.5):
    q = min(1, max(0, q)); return (lerp(a[0], b[0], q), lerp(a[1], b[1], q)+math.sin(math.pi*q)*h, lerp(a[2], b[2], q))
def boomer(S, t, t0, start, far, hit, h=3.0):
    q = t-t0
    if q < 0: return False
    if q < 0.7: S.add(arc(start, far, q/0.7, h), _ballf, s=1.0); return False
    if q < 1.4: S.add(arc(far, hit, (q-0.7)/0.7, h), _ballf, s=1.0); return False
    if q < 1.8: S.add(hit, _splat, s=1.0, a=min(1, (q-1.4)*4)); return True
    return True

def build(si, t, p):
    T = START[si]+t
    if si == 0:
        S = mk((lerp(-0.3, 0.3, p), 3.6, lerp(9.0, 8.2, ease(p))), (0, 3.6, -1), t); street(S, t)
        pos = [(-3.6, 0.2), (-1.8, -1.2), (1.8, -1.2), (3.6, 0.2)]
        for k, (px, pz) in enumerate(pos):
            hitme = boomer(S, t, -0.9+k*0.45, (px, 2.4, pz), (px*0.4, 6.0, -3), (px, 2.8, pz+0.3), 2.2)
            kid(S, (px, 0, pz), t, 1.05, anim='flail' if hitme else 'cheer', mood='shock' if hitme else 'joy', phase=k*1.2, **TOWN[k])
        kid(S, (0, 0, 2.2), t, 1.15, anim='point', mood='shock', phase=0.3, fx=1, **HERO)
        if t > 0.3: S.add((0, 8.6, -2), _big, text="?!", s=0.8, col=(255,236,140))
        return S, summer_sky(T), 'sum'
    if si == 1:
        S = mk((0.2, 3.2, lerp(6.2, 5.6, ease(p))), (0.2, 3.0, -1), t); street(S, t)
        hit = t > 1.1
        kid(S, (0, 0, 0), t, 1.25, anim='flail' if hit else 'idle', mood='shock' if hit else 'happy', phase=0.3, **HERO)
        if not hit: S.add(arc((4.0, 6.0, -4.0), (0, 3.1, 0.4), t/1.1, 1.0), _ballf, s=1.3)
        else:
            S.add((0, 3.15, 0.5), _splat, s=1.15, a=min(1, (t-1.1)*5))
            S.add((0, 5.2, 0.6), _big, text="SPLAT!", s=0.5, col=(255,236,140))
        return S, summer_sky(T), 'sum'
    if si == 2:
        S = mk((lerp(-0.3, 0.3, p), 3.4, 10.4), (0, 3.0, -1), t); street(S, t)
        n = DUR[2]/3; seg = min(2, int(t/n)); tt = t-seg*n
        mh = seg > 0 or tt > 0.6
        kid(S, (-2.8, 0, 0), t, 1.2, anim='flail' if mh else 'idle', mood='shock' if mh else 'smug', phase=0.5, **MAYOR)
        if not mh: S.add((-2.8, 3.0*1.2, 0.05), _tophat, s=1.2)
        else:
            q = min(1, (t-0.6)/0.8) if seg == 0 else 1
            S.add((-2.8-1.0*q, 3.6+math.sin(math.pi*q)*2-q*3.6, 0.05+q), _tophat, s=1.2, tilt=q*2)
        mm = seg > 1 or (seg == 1 and tt > 0.6)
        kid(S, (0.0, 0, -0.6), t, 1.1, anim='flail' if mm else 'walk', mood='shock' if mm else 'happy', phase=1.3, **MAIL)
        dh = seg == 2 and tt > 0.6
        S.add((2.4, 0, 0.4), _dog, s=1.0, t=t, shock=dh)
        tgt = [(-2.8, 3.7, 0.1), (0.0, 2.9, -0.4), (3.3, 1.6, 0.5)][seg]
        if tt < 0.6: S.add(arc((tgt[0]+3, 7.5, -4), tgt, tt/0.6, 0.8), _ballf, s=1.0)
        elif tt < 1.0: S.add(tgt, _splat, s=0.8, a=min(1, (tt-0.6)*5))
        S.add((tgt[0], 6.8, tgt[2]), _big, text=["MAYOR!", "MAILMAN!", "DOG!"][seg], s=0.4, col=(255,236,140))
        return S, summer_sky(T), 'sum'
    if si == 3:
        S = mk((lerp(2.0, 1.2, p), 3.4, 9.6), (0.4, 2.8, -3), t); street(S, t)
        q = ease(min(1, t/(DUR[3]*0.8)))
        bx = lerp(9.0, 2.2, q)
        S.shadow((bx, 0, -3.0), 1.8)
        S.add((bx, 1.6, -3.0), _ballf, s=1.0, r=1.6)
        for k in range(4):
            a = -(bx*0.7)+k*math.pi/2
            S.add((bx+math.cos(a)*1.1, 1.6+math.sin(a)*1.1, -2.8), _dot, size=0.12, col=(200,214,240))
        kid(S, (-1.4, 0, -2.2), t, 1.05, anim='flail' if q > 0.4 else 'idle', mood='shock', phase=0.3, **HERO)
        return S, summer_sky(T), 'sum'
    if si == 4:
        S = mk((0.6, 3.2, lerp(8.0, 7.2, ease(p))), (0.6, 2.6, -2.5), t); street(S, t)
        crack = min(1, t/0.7); op = ease(min(1, max(0, (t-0.7)/0.5)))
        if op <= 0: S.add((2.2, 1.6, -3.0), _ballf, s=1.0, r=1.6, crack=crack)
        else:
            S.add((2.2-1.2*op, 1.6-0.4*op, -3.0), _half, side=-1); S.add((2.2+1.2*op, 1.6-0.4*op, -3.0), _half, side=1)
            S.add((2.2, 0.0, -2.8), _fox, s=0.75*op+0.1, t=t, mood='calm')
            if t < 1.8: sparkle(S, (2.2, 1.4, -2.6), (t-0.7)*1.2, col=(255,255,255))
        kid(S, (-1.4, 0, -2.2), t, 1.05, anim='flail', mood='shock', phase=0.3, **HERO)
        return S, summer_sky(T), 'sum'
    if si == 5:
        S = mk((0.2, 2.0, lerp(4.6, 4.0, ease(p))), (0.0, 1.6, -1), t); street(S, t)
        S.add((0.0, 0.0, -1.0), _fox, s=0.85, t=t*0.3, mood='sad', ball=True)
        return S, summer_sky(T), 'sum'
    if si == 6:
        S = mk((lerp(-0.6, 0.6, p), 4.6, lerp(13.0, 12.0, ease(p))), (0, 4.0, -2), t); street(S, t)
        S.add((0.0, 0, 1.8), _fox, s=0.75, t=t, mood='happy', ball=(t % 1.0) < 0.5)
        pos = [(-5.2, 1.2), (-2.8, 2.6), (2.8, 2.6), (5.2, 1.2), (-6.8, -1.0)]
        for k, (px, pz) in enumerate(pos):
            kid(S, (px, 0, pz), t, 1.05, anim='cheer' if k % 2 else 'point', mood='joy', phase=k*1.1, fx=-1 if px > 0 else 1, **TOWN[k])
        kid(S, (-2.0, 0, 3.4), t, 1.1, anim='cheer', mood='joy', phase=0.3, **HERO)
        for k in range(6):
            q = ((t*0.7+k/6) % 1.0); a = pos[k % 5]; b = (0, 1.4, 1.8) if k % 2 else pos[(k+2) % 5]
            S.add(arc((a[0], 2.4, a[1]), (b[0], 2.4 if len(b) == 2 else b[1], b[-1]), q, 3.0), _ballf, s=0.9)
        if t > 0.8: hearts(S, 0, 8.4, -1, t, 4)
        return S, summer_sky(T), 'sum'
    if si == 7:
        S = mk((0.3, 3.2, lerp(7.4, 6.6, ease(p))), (0.3, 2.8, -1), t); street(S, t)
        S.add((2.4, 0, -0.8), _fox, s=0.65, t=t, mood='happy', ball=t < 0.3)
        hit = t > 0.9
        kid(S, (-1.2, 0, 0.4), t, 1.15, anim='point' if t > 1.8 else ('flail' if hit else 'idle'), mood='joy', phase=0.3, fx=1, **HERO)
        if not hit: S.add(arc((2.6, 1.6, -0.6), (-1.2, 3.0, 0.8), t/0.9, 1.2), _ballf, s=1.0)
        elif t < 1.6: S.add((-1.2, 3.0, 0.9), _splat, s=0.8, a=min(1, (t-0.9)*5))
        if t > 1.8: S.add(arc((-0.6, 2.6, 0.5), (2.4, 2.0, -0.6), (t-1.8)/0.6, 1.4), _ballf, s=1.0)
        return S, summer_sky(T), 'sum'
    S = mk((0, 3.0, lerp(7.6, 7.0, ease(p))), (0.2, 3.0, -1), t); street(S, t)
    kid(S, (-1.2, 0, 0.4), t, 1.15, anim='cheer', mood='joy', phase=0.3, **HERO)
    S.add((1.8, 0, 0.0), _fox, s=0.7, t=t, mood='happy', ball=True)
    return S, summer_sky(T), 'sum'

def frame(si, t, p): return frame_generic(__import__(__name__), si, t, p)
def ending(img, t):
    chips(img, t, [("Mom", (255,180,200)), ("Dad", (170,220,255)), ("My teacher", (255,230,140)), ("Best friend", (180,230,160)), ("Brother", (210,190,255)), ("Sister", (255,200,160))])
TESTPTS = [(0, 0.0), (0, 1.4), (1, 0.8), (1, 2.0), (2, 0.5), (2, 1.9), (2, 3.3), (3, 1.4), (4, 0.5), (4, 1.6), (5, 1.4), (6, 1.4), (7, 1.2), (7, 2.2), (8, 2.4)]

def audio():
    A = Audio(__import__(__name__)); S_ = START; tot = A.total
    sc = [523.3, 587.3, 659.3, 784, 880, 1046.5]
    groove(A, 0, S_[3], sc, [65.4, 87.3, 98, 65.4], 120, [[0,-1,2,-1,4,-1,2,-1,3,-1,1,-1,2,-1,-1,-1]], v=0.09)
    for k in range(4): whoosh(A, 0.1+k*0.25, 0.25); thud(A, 1.5+k*0.25, 0.35)
    whoosh(A, S_[1]+0.2, 0.4); thud(A, S_[1]+1.1, 0.7); pop(A, S_[1]+1.1, 0.4)
    for k in range(3): whoosh(A, S_[2]+k*DUR[2]/3, 0.3); thud(A, S_[2]+k*DUR[2]/3+0.6, 0.5)
    k_ = ar(DUR[3]*0.8); A.put(A.sfx, lp(A.rng.standard_normal(len(k_)), 300)*0.25*np.clip(k_/1.5, 0, 1), S_[3])
    tension(A, S_[3], S_[4]+0.7, 69.3, 0.12)
    for q in range(6):
        k = ar(0.08); A.put(A.sfx, hp(A.rng.standard_normal(len(k)), 1800)*np.exp(-k*30)*0.3, S_[4]+q*0.11)
    pop(A, S_[4]+0.75, 0.4)
    for j, f in enumerate((1568, 1975.5, 2349.3)): ding(A, S_[4]+0.8+j*0.08, f, 0.13)
    for i, f in enumerate((440, 415, 392, 370)): A.put(A.mus, pluck(f, 0.9, 0.08), S_[5]+0.2+i*0.4)
    groove(A, S_[6], tot, sc, [65.4, 87.3, 98, 65.4], 128,
           [[0,-1,2,-1,3,-1,4,-1,5,-1,4,-1,3,-1,2,-1], [3,-1,4,-1,5,-1,4,-1,3,-1,2,-1,0,-1,2,-1]], v=0.11)
    for k in range(int(DUR[6]/0.4)): whoosh(A, S_[6]+k*0.4, 0.2)
    cheer(A, S_[6]+0.3, DUR[6]-0.4)
    thud(A, S_[7]+0.9, 0.5); whoosh(A, S_[7]+1.8, 0.3)
    for j, f in enumerate((1175, 1568, 1976)): ding(A, S_[8]+0.5+j*0.12, f, 0.16)
    finish_audio(A, f"{V3}/snowball_mix.wav")

if __name__ == "__main__": main(__import__(__name__))
