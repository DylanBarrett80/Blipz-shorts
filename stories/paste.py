import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'engine'))
from common3 import *
from common3 import _fn, _char, _tag, _dot, _star, _heart, _big
from paste_script import SCRIPT
NAME = 'paste'
CAPS = [l for l, _ in SCRIPT]
HOT = {"toothpaste", "squirts", "itself.", "squirted", "MY", "face!", "mayor,", "Grandma,", "dog!", "splat...", "tiny", "dinosaur",
       "footprints.", "snowman,", "ROAR!", "baby", "T-rex!", "arms", "short", "whole", "town", "brush,", "put!", "YOUR", "dinosaur?"}
DUR = durations(NAME, 9, [3.4, 2.8, 3.3, 3.0, 2.8, 2.6, 3.2, 3.6, 3.2])
START = list(np.cumsum([0]+DUR[:-1]))
HERO = dict(shirt=(120,170,250), hat=None, hair=(120,70,40), pants=(120,170,250))   # pajamas
TOWN = [dict(shirt=(120,200,120), hat='beanie', hatcol=(240,110,130), hair=(235,200,90)),
        dict(shirt=(150,120,230), hat='cap', hatcol=(250,170,70), hair=(40,35,45)),
        dict(shirt=(240,110,130), hat=None, hair=(180,80,50)),
        dict(shirt=(250,170,70), hat='beanie', hatcol=(90,150,240), hair=(60,40,30))]
MAYOR = dict(shirt=(70,70,110), hat=None, hair=(200,200,210))
GRAN = dict(shirt=(200,110,170), hat=None, hair=(228,228,238), pants=(110,80,120))
PASTE = (250,252,255); STRIPE = (80,170,250); STRIPE2 = (250,90,110)
DINO = (120,205,110); DINOL = (190,240,170); DINOD = (80,160,80)

# ---------- props ----------
def draw_tube(d, x, y, U, squeeze=0.0, fx=1, ang=0.0):
    """toothpaste tube lying with its middle at (x, y-0.3U), nozzle toward fx."""
    lw = max(2, int(U*0.06)); cy = y-0.35*U; sq = 1-0.45*squeeze
    ca, sa = math.cos(ang), math.sin(ang)
    def R(px, py): return (x+(px*ca-py*sa)*fx*U, cy+(px*sa*fx+py*ca)*U)
    body = [R(-1.0, -0.32), R(0.55, -0.34*sq), R(0.75, -0.18), R(0.75, 0.18), R(0.55, 0.34*sq), R(-1.0, 0.32)]
    poly(d, body, (255,255,255), lw)
    poly(d, [R(-0.6, -0.31), R(-0.2, -0.32*sq), R(-0.2, 0.32*sq), R(-0.6, 0.31)], STRIPE, max(1, lw//2))
    poly(d, [R(-0.1, -0.33*sq), R(0.15, -0.34*sq), R(0.15, 0.34*sq), R(-0.1, 0.33*sq)], STRIPE2, max(1, lw//2))
    poly(d, [R(-1.15, -0.36), R(-0.95, -0.36), R(-0.95, 0.36), R(-1.15, 0.36)], (220,226,240), lw)
    poly(d, [R(0.75, -0.16), R(1.05, -0.16), R(1.05, 0.16), R(0.75, 0.16)], STRIPE, lw)
_tube = _fn(draw_tube)
def draw_squirt(d, x, y, U, dx=3.0, dy=1.0, q=1.0, arc=1.0, w=0.32):
    """a thick striped paste stream from (x,y) to (x+dx*U, y-dy*U) drawn to fraction q."""
    if q <= 0: return
    n = 18; pts = []
    for j in range(n+1):
        s = j/n*q
        pts.append((x+dx*U*s, y-dy*U*s-arc*U*4*s*(1-s)))
    W = int(w*U); lw = max(2, int(U*0.05))
    d.line(pts, fill=OL, width=W+2*lw, joint='curve')
    for p in (pts[0], pts[-1]): d.ellipse([p[0]-W/2-lw, p[1]-W/2-lw, p[0]+W/2+lw, p[1]+W/2+lw], fill=OL)
    d.line(pts, fill=PASTE, width=W, joint='curve')
    for p in (pts[0], pts[-1]): d.ellipse([p[0]-W/2, p[1]-W/2, p[0]+W/2, p[1]+W/2], fill=PASTE)
    d.line([(px, py-W*0.2) for px, py in pts], fill=STRIPE, width=max(2, int(W*0.22)))
_squirt = _fn(draw_squirt)
def draw_splat(d, x, y, U, r=0.6, t=0.0):
    lw = max(2, int(U*0.05)); pts = []
    for j in range(16):
        a = 2*math.pi*j/16; rr_ = r*U*(1.0+0.22*math.sin(j*2.7+1.3)+(0.18 if j % 3 == 0 else 0))
        pts.append((x+math.cos(a)*rr_, y+math.sin(a)*rr_*0.85))
    poly(d, pts, PASTE, lw)
    for k in range(3):
        px = x+(-0.4+k*0.4)*r*U; ln = (0.35+0.2*k)*r*U*min(1, 0.5+t)
        d.line([px, y+0.6*r*U, px, y+0.6*r*U+ln], fill=OL, width=int(0.22*r*U)+2*lw)
        d.line([px, y+0.6*r*U, px, y+0.6*r*U+ln], fill=PASTE, width=int(0.22*r*U))
        d.ellipse([px-0.13*r*U, y+0.6*r*U+ln-0.13*r*U, px+0.13*r*U, y+0.6*r*U+ln+0.13*r*U], fill=PASTE)
    d.arc([x-0.5*r*U, y-0.4*r*U, x+0.3*r*U, y+0.2*r*U], 200, 300, fill=STRIPE, width=max(2, int(0.14*r*U)))
    d.ellipse([x+0.15*r*U, y-0.5*r*U, x+0.4*r*U, y-0.28*r*U], fill=(255,255,255))
_splat = _fn(draw_splat)
def draw_brush(d, x, y, U, col=(80,200,240), ang=-0.5, paste=True):
    lw = max(2, int(U*0.05)); ca, sa = math.cos(ang), math.sin(ang)
    x1, y1 = x+ca*1.1*U, y+sa*1.1*U
    d.line([x, y, x1, y1], fill=OL, width=int(0.2*U)+2*lw); d.line([x, y, x1, y1], fill=col, width=int(0.2*U))
    hx, hy = x1+ca*0.18*U, y1+sa*0.18*U; nx, ny = -sa, ca
    pts = [(x1-nx*0.0*U, y1), (x1+ca*0.42*U, y1+sa*0.42*U), (x1+ca*0.42*U-nx*0.28*U, y1+sa*0.42*U-ny*0.28*U), (x1-nx*0.28*U, y1-ny*0.28*U)]
    poly(d, pts, (250,250,255), max(2, lw//2))
    if paste:
        cx, cy = x1+ca*0.21*U-nx*0.38*U, y1+sa*0.21*U-ny*0.38*U
        d.ellipse([cx-0.24*U, cy-0.13*U, cx+0.24*U, cy+0.13*U], fill=PASTE, outline=OL, width=max(2, lw//2))
        d.line([cx-0.18*U, cy, cx+0.18*U, cy-0.03*U], fill=STRIPE, width=max(2, int(0.06*U)))
_brush = _fn(draw_brush)
def draw_bubbles(d, x, y, U, t=0.0, n=6):
    for k in range(n):
        q = (t*0.7+k/n) % 1
        bx = x+math.sin(k*2.1+t*2)*0.6*U; by = y-q*1.6*U; r = (0.12+0.06*(k % 3))*U*(0.5+q)
        d.ellipse([bx-r, by-r, bx+r, by+r], outline=(160,210,255), width=max(2, int(U*0.04)), fill=(245,250,255))
        d.ellipse([bx-r*0.5, by-r*0.6, bx-r*0.1, by-r*0.2], fill=(255,255,255))
_bubbles = _fn(draw_bubbles)
def draw_dinoprint(d, x, y, U, fx=1):
    c = (150,170,215)
    d.ellipse([x-0.2*U, y-0.1*U, x+0.2*U, y+0.12*U], fill=c)
    for j in (-1, 0, 1):
        tx = x+fx*0.32*U; ty = y+j*0.2*U
        d.polygon([(x+fx*0.1*U, y+j*0.08*U-0.06*U), (tx+fx*0.12*U, ty), (x+fx*0.1*U, y+j*0.08*U+0.06*U)], fill=c)
_dprint = _fn(draw_dinoprint)
def draw_tail(d, x, y, U, t=0.0):
    lw = max(3, int(U*0.06)); w = math.sin(t*9)*0.35
    pts = [(x, y-0.2*U), (x+1.0*U, y-0.5*U+w*0.3*U), (x+1.9*U, y-0.95*U+w*U), (x+1.0*U, y-0.95*U+w*0.3*U), (x, y-1.0*U)]
    poly(d, pts, DINO, lw)
    for j in range(3):
        sx = x+0.4*U+j*0.45*U; sy = y-1.0*U+j*0.0*U+w*0.25*U*j
        d.polygon([(sx-0.15*U, sy+0.05*U), (sx, sy-0.28*U), (sx+0.15*U, sy+0.05*U)], fill=DINOD, outline=OL)
_tail = _fn(draw_tail)
def draw_trex(d, x, y, U, t=0.0, mood='happy', fx=1, arms='down', paste=False, brush=False, stomp=0.0, roar=0.0):
    lw = max(3, int(U*0.065)); f = fx
    y = y-abs(math.sin(t*7))*0.22*U*stomp
    X = lambda v: x+f*v*U
    # tail
    w = math.sin(t*4)*0.15
    poly(d, [(X(-0.6), y-1.75*U), (X(-2.4), y-0.55*U+w*U), (X(-2.5), y-0.35*U+w*U), (X(-0.6), y-0.75*U)], DINO, lw)
    # legs
    for k, sg in enumerate((-1, 1)):
        lift = max(0, math.sin(t*7+k*math.pi))*0.25*U*stomp
        lx = X(sg*0.45-0.1)
        rr(d, lx-0.3*U, y-1.1*U-lift, lx+0.3*U, y-0.1*U-lift, 0.15*U, DINO, lw, shade=False, gloss=False)
        ell(d, lx-0.4*U+f*0.1*U, y-0.32*U-lift, lx+0.45*U+f*0.1*U, y+0.04*U-lift, DINO, lw)
        for c in (-0.2, 0.05, 0.3): d.ellipse([lx+f*(c+0.12)*U-0.07*U, y-0.12*U-lift, lx+f*(c+0.12)*U+0.07*U, y-0.0*U-lift], fill=(255,255,240))
    # body
    ell(d, x-1.05*U, y-2.5*U, x+1.05*U, y-0.6*U, DINO, lw)
    d.ellipse([X(-0.1)-0.62*U, y-2.15*U, X(-0.1)+0.62*U, y-0.8*U], fill=DINOL)
    # back spikes
    for j in range(4):
        sx = X(-0.9+j*0.3); sy = y-2.35*U-j*0.12*U
        d.polygon([(sx-0.16*U, sy+0.08*U), (sx-f*0.05*U, sy-0.28*U), (sx+0.16*U, sy+0.08*U)], fill=DINOD, outline=OL)
    # head
    hx, hy = X(0.55), y-3.25*U
    ell(d, hx-1.05*U, hy-0.9*U, hx+1.05*U, hy+0.8*U, DINO, lw)
    ell(d, X(0.55+0.55)-0.75*U, hy-0.35*U, X(0.55+0.55)+0.75*U, hy+0.75*U, DINO, lw)
    for sg in (-1, 1):
        nx = X(0.55+0.95)+sg*0.13*U; d.ellipse([nx-0.06*U, hy-0.1*U, nx+0.06*U, hy+0.0*U], fill=DINOD)
    # eyes
    ey = hy-0.38*U
    for k, ox in enumerate((-0.05, 0.55)):
        ex = X(0.55+ox-0.25); r = 0.27*U
        if mood == 'happy' and roar < 0.3:
            d.arc([ex-r*0.8, ey-r*0.6, ex+r*0.8, ey+r*0.8], 200, 340, fill=K, width=lw+1)
        else:
            d.ellipse([ex-r, ey-r*1.15, ex+r, ey+r*1.15], fill=(255,255,255), outline=OL, width=max(2, lw//2))
            d.ellipse([ex-r*0.62+f*0.08*U, ey-r*0.75, ex+r*0.62+f*0.08*U, ey+r*0.75], fill=(40,30,50))
            d.ellipse([ex-r*0.3+f*0.08*U, ey-r*0.6, ex+r*0.05+f*0.08*U, ey-r*0.2], fill=(255,255,255))
            if mood == 'sad': d.line([ex-r, ey-r*1.5+(0.08*U if (k == 0) == (f > 0) else -0.08*U)*0, ex+r, ey-r*1.5-f*(0.08*U if k == 0 else -0.08*U)], fill=K, width=lw)
        d.ellipse([ex-0.17*U, ey+0.42*U, ex+0.17*U, ey+0.56*U], fill=(255,150,160))
    # mouth with tiny teeth
    my = hy+0.38*U; mx0, mx1 = sorted((X(0.2), X(1.6)))
    op = 0.1+0.5*roar
    if mood == 'sad' and roar < 0.3:
        d.arc([mx0+0.25*U, my-0.05*U, mx1-0.25*U, my+0.35*U], 200, 340, fill=K, width=lw)
    else:
        d.chord([mx0, my-0.25*U, mx1, my+(0.25+op)*U], 0, 180, fill=(120,40,60), outline=K, width=max(2, lw//2))
        for j in range(6):
            tx = lerp(mx0+0.2*U, mx1-0.2*U, j/5)
            d.polygon([(tx-0.09*U, my), (tx, my+0.17*U), (tx+0.09*U, my)], fill=(255,255,255))
        if op > 0.3: d.ellipse([lerp(mx0, mx1, 0.4)-0.25*U, my+0.1*U+op*0.5*U, lerp(mx0, mx1, 0.4)+0.25*U, my+0.3*U+op*0.5*U], fill=(240,110,140))
    if paste:
        cx = X(1.55); d.ellipse([cx-0.35*U, my-0.15*U, cx+0.35*U, my+0.4*U], fill=PASTE, outline=OL, width=max(2, lw//2))
        d.line([cx-0.25*U, my+0.1*U, cx+0.2*U, my+0.05*U], fill=STRIPE, width=max(2, int(0.07*U)))
    # tiny arms
    for k in range(2):
        sx = X(0.7+k*0.12); sy = y-1.95*U
        if arms == 'reach':
            a = -1.2+0.45*math.sin(t*12+k*2)
        elif arms == 'up': a = -1.0+0.2*math.sin(t*6+k)
        else: a = 0.5+0.1*math.sin(t*3+k)
        tx, ty = sx+f*math.cos(a)*0.42*U, sy+math.sin(a)*0.42*U
        d.line([sx, sy, tx, ty], fill=OL, width=int(0.2*U)+2*lw); d.line([sx, sy, tx, ty], fill=DINO, width=int(0.2*U))
        d.ellipse([tx-0.12*U, ty-0.12*U, tx+0.12*U, ty+0.12*U], fill=DINO, outline=OL, width=max(2, lw//2))
    if brush: draw_brush(d, X(0.9), y-2.3*U, U*0.8, col=(250,170,60), ang=-1.9 if f > 0 else -1.2)
_trex = _fn(draw_trex)
def draw_dog(d, x, y, U, t=0.0, shock=False, beard=0.0):
    lw = max(2, int(U*0.05)); c = (200,150,100); c2 = (150,100,70)
    wag = math.sin(t*14)*0.2*U
    d.line([x-0.9*U, y-1.0*U, x-1.4*U, y-1.6*U+wag], fill=OL, width=int(0.18*U)+2*lw); d.line([x-0.9*U, y-1.0*U, x-1.4*U, y-1.6*U+wag], fill=c, width=int(0.18*U))
    for sx in (-0.7, -0.3, 0.3, 0.7): rr(d, x+sx*U-0.13*U, y-0.8*U, x+sx*U+0.13*U, y, 0.08*U, c, lw, shade=False, gloss=False)
    ell(d, x-1.1*U, y-1.4*U, x+0.95*U, y-0.55*U, c, lw)
    hx, hy = x+0.85*U, y-1.75*U
    ell(d, hx-0.6*U, hy-0.5*U, hx+0.6*U, hy+0.45*U, c, lw)
    ell(d, hx-0.78*U, hy-0.45*U, hx-0.42*U, hy+0.35*U, c2, lw); ell(d, hx+0.42*U, hy-0.45*U, hx+0.78*U, hy+0.35*U, c2, lw)
    for sg in (-1, 1):
        r = 0.08*U*(1.7 if shock else 1); d.ellipse([hx+sg*0.2*U-r, hy-0.12*U-r, hx+sg*0.2*U+r, hy-0.12*U+r], fill=K)
    d.ellipse([hx-0.12*U, hy+0.06*U, hx+0.12*U, hy+0.2*U], fill=K)
    if shock: d.ellipse([hx-0.08*U, hy+0.24*U, hx+0.08*U, hy+0.38*U], fill=(110,40,60))
    if beard > 0: draw_splat(d, hx, hy+0.32*U, U, r=0.38*beard, t=t)
_dog = _fn(draw_dog)
def draw_tophat(d, x, y, U):
    lw = max(2, int(U*0.05))
    rr(d, x-0.42*U, y-1.1*U, x+0.42*U, y-0.05*U, 0.06*U, (40,36,56), lw, shade=False, gloss=False)
    d.rectangle([x-0.42*U+lw, y-0.35*U, x+0.42*U-lw, y-0.2*U], fill=(220,70,80))
    ell(d, x-0.72*U, y-0.14*U, x+0.72*U, y+0.08*U, (40,36,56), lw)
_tophat = _fn(draw_tophat)
def draw_glasses(d, x, y, U):
    lw = max(2, int(U*0.05))
    for sg in (-1, 1): d.ellipse([x+sg*0.2*U-0.15*U, y-0.13*U, x+sg*0.2*U+0.15*U, y+0.13*U], outline=(90,60,120), width=lw)
    d.line([x-0.05*U, y, x+0.05*U, y], fill=(90,60,120), width=lw)
_glasses = _fn(draw_glasses)
_snowh = _fn(draw_snowhouse); _pine = _fn(draw_snowpine); _snowman = _fn(draw_snowman)

# ---------- helpers ----------
def street_ground(cx, cz, par): return (246,250,255) if par else (234,240,252)
def street(S, t, houses=True):
    S.hills([(-100, (214,228,250), 20, 1), (-80, (232,240,255), 12, 2)])
    S.ground(street_ground, size=2.0, n=24)
    walls = [(250,190,190), (250,230,160), (170,210,250), (190,240,200), (230,190,250)]
    if houses:
        for i, x in enumerate((-14, -7, 0, 7, 14)): S.add((x, 0, -10), _snowh, wall=walls[i], warm=False)
    for x, z in ((-10.5, -5), (10.5, -5)): S.add((x, 0, z), _pine, s=0.9)
def mk(cam, tgt, t): return Scene(cam, tgt, t, amb=(255,253,250), haze=(214,230,250), rain=0.0)
def face(pos, s): return (pos[0], pos[1]+2.55*s, pos[2]+0.03)
def hold_brush(S, pos, s, fx=1, col=(80,200,240)):
    """toothbrush in the right hand of a kid standing in 'point'/'reach' pose."""
    h = hands(pos, s, 'point', fx)[1]
    S.add((h[0], h[1], h[2]+0.02), _brush, s=s, col=col, ang=-1.0 if fx > 0 else -2.1)
def mayor(S, pos, t, s=1.0, **kw):
    kid(S, pos, t, s, **{**MAYOR, **kw})
    jump = abs(math.sin(t*5+kw.get('phase', 0)))*0.4 if kw.get('anim') == 'cheer' else 0
    S.add((pos[0], pos[1]+(3.05-jump)*s, pos[2]+0.02), _tophat, s=s)
def squirt_at(S, tube, target, q, s=1.0, arc=0.8, w=0.32, squeeze=1.0, fx=1, ang=0.0):
    """tube on/near the ground at world pos `tube`, stream to world point `target`."""
    S.add(tube, _tube, s=s, squeeze=squeeze*min(1, q*3), fx=fx, ang=ang)
    nz = (tube[0]+fx*1.0*s, tube[1]+0.35*s, tube[2]+0.01)
    S.add(nz, _squirt, s=1.0, dx=target[0]-nz[0], dy=target[1]-nz[1], q=q, arc=arc, w=w)

_SEG = []
def segs():
    if not _SEG:
        w, tm = word_times(sys.modules[__name__], 2)
        # "It got the mayor, | Grandma, | and even the dog!"
        _SEG.extend([0.0, tm[4]-0.08, tm[6]-0.05, DUR[2]])
    return _SEG
def seginfo(t):
    b = segs(); seg = 2 if t >= b[2] else (1 if t >= b[1] else 0)
    return seg, t-b[seg], b[seg+1]-b[seg]

def build(si, t, p):
    T = START[si]+t
    if si == 0:
        # frame 0: the hero is mid-splat — a tube on the step blasts paste across his face while others get squirted behind
        S = mk((lerp(-0.4, 0.2, p), 3.0, lerp(7.0, 6.2, ease(p))), (0.2, 2.6, -1), t); street(S, t)
        hp = (0.9, 0, 0.6); hs = 1.3
        kid(S, hp, t, hs, anim='flail', mood='shock', phase=0.3, fx=-1, **HERO)
        S.add((hp[0]+0.15, hp[1]+2.4*hs, hp[2]+0.05), _splat, s=hs, r=0.55+0.08*math.sin(min(1, t*3)*3), t=t)
        squirt_at(S, (-1.9, 0.0, 1.2), (hp[0]-0.25, 2.7*hs, hp[2]+0.04), 1.0, s=1.0, arc=1.0, w=0.36)
        # background gags
        S.add((-3.0, 0, -4.0), _snowman, s=0.95, mood='happy', scarf=(80,170,240))
        q2 = (t*0.8) % 1.0
        squirt_at(S, (0.2, 0, -3.6), (-2.8, 3.6, -3.95), min(1, 0.6+q2*2), s=0.8, arc=0.7, w=0.28, fx=-1)
        S.add((-2.8, 3.6, -3.9), _splat, s=0.8, r=0.5)
        kid(S, (3.2, 0, -3.0), t, 0.95, anim='flail', mood='shock', phase=1.1, fx=-1, **TOWN[0])
        S.add((3.2, 2.5*0.95, -2.95), _splat, s=0.95, r=0.45)
        squirt_at(S, (4.8, 0, -2.4), (3.4, 2.4, -2.95), 1.0, s=0.8, arc=0.6, w=0.26, fx=-1)
        S.add((-0.3, 6.1, -1), _big, text="SPLAT!", s=0.7, col=(255,236,140))
        return S, summer_sky(T), 'sum'
    if si == 1:
        # tube on the bathroom step wiggles, then fires right in MY face
        S = mk((lerp(0.3, -0.1, p), 2.8, lerp(6.4, 5.6, ease(p))), (0, 2.4, -1), t); street(S, t)
        hp = (0.9, 0, 0.0)
        fire = min(1, max(0, (t-0.9)/0.25))
        wig = math.sin(t*30)*0.08 if t < 0.9 else 0
        kid(S, hp, t, 1.15, anim='point' if t < 0.9 else 'flail', mood='happy' if t < 0.9 else 'shock', phase=0.3, fx=1, **HERO)
        if t < 0.9: hold_brush(S, hp, 1.15, fx=1)
        tube = (-1.8+wig, 0, 0.3)
        squirt_at(S, tube, (hp[0], 2.55*1.15, 0.05), fire, s=1.0, arc=0.9, squeeze=1.0 if fire > 0 else 0.0, ang=wig*2)
        if fire >= 1: S.add(face(hp, 1.15), _splat, s=1.15, r=0.62, t=t-1.15)
        if t < 0.9 and t > 0.3: S.add((-1.8, 1.6, 0.3), _big, text="?", s=0.5, col=(255,236,140))
        if fire >= 1: S.add((0.8, 5.4, 0), _big, text="HEY!", s=0.62, col=(255,236,140))
        return S, summer_sky(T), 'sum'
    if si == 2:
        seg, tt, n = seginfo(t)
        q = min(1, max(0, (tt-0.05)/0.3))
        if seg == 0:
            S = mk((lerp(-0.3, 0.1, tt/n), 3.0, 5.8), (0, 2.6, -1.2), t); street(S, t)
            mp = (0.6, 0, -1.2)
            mayor(S, mp, t, 1.1, anim='flail' if q >= 1 else 'idle', mood='shock' if q >= 1 else 'happy', phase=1.0, fx=-1)
            squirt_at(S, (-2.4, 0, -0.9), (mp[0], 3.1*1.1, -1.15), q, s=0.95, arc=1.0)
            if q >= 1: S.add((mp[0]+0.05, mp[1]+3.4*1.1, -1.1), _splat, s=1.1, r=0.55, t=tt)
            lab = "THE MAYOR!"
        elif seg == 1:
            S = mk((lerp(0.3, -0.1, tt/n), 3.0, 5.6), (0, 2.6, -1.2), t); street(S, t)
            gp = (-0.6, 0, -1.2)
            kid(S, gp, t, 1.1, anim='flail' if q >= 1 else 'idle', mood='shock' if q >= 1 else 'happy', phase=0.6, fx=1, **GRAN)
            S.add((gp[0], 2.55*1.1-0.02, -1.15), _glasses, s=1.1)
            squirt_at(S, (2.5, 0, -0.9), (gp[0], 2.55*1.1, -1.15), q, s=0.95, arc=1.0, fx=-1)
            if q >= 1: S.add(face(gp, 1.1), _splat, s=1.1, r=0.5, t=tt)
            lab = "GRANDMA!"
        else:
            S = mk((lerp(-0.2, 0.2, tt/n), 2.0, 5.0), (0, 1.4, -1.0), t); street(S, t)
            S.shadow((0, 0, -1.0), 1.2)
            S.add((-0.2, 0, -1.0), _dog, s=1.3, t=t, shock=q >= 1, beard=1.0 if q >= 1 else 0.0)
            squirt_at(S, (-3.0, 0, -0.6), (0.9, 1.9, -0.95), q, s=0.9, arc=0.6, w=0.28)
            lab = "THE DOG!"
        S.labels = lab
        return S, summer_sky(T), 'sum'
    if si == 3:
        # clue: a splat on the snow with tiny three-toed footprints leading away
        S = mk((0.9, 3.8, lerp(6.6, 5.8, ease(p))), (0.9, 0.9, -1.0), t); street(S, t)
        S.add((1.2, 0.02, -0.6), _splat, s=1.2, r=0.7)
        S.add((1.9, 0, -0.9), _tube, s=0.9, squeeze=1.0, fx=1, ang=0.2)
        npr = int(min(1, t/1.8)*8)
        for k in range(npr):
            S.add((0.4-k*0.75, 0.02, -0.7+(0.25 if k % 2 else -0.25)), _dprint, s=1.4, fx=-1)
        kid(S, (2.4, 0, 0.6), t, 1.0, anim='point', mood='focus' if t < 1.4 else 'shock', phase=0.3, fx=-1, **HERO)
        S.add(face((2.4, 0, 0.6), 1.0), _splat, s=0.8, r=0.35)
        if t > 1.2: S.add((0.4, 3.6, -1), _big, text="DINO PRINTS?!", s=0.45, col=(255,236,140))
        return S, summer_sky(T), 'sum'
    if si == 4:
        # bigger clue: the prints end at the snowman — a green tail wiggles out, then ROAR!
        S = mk((lerp(0.2, -0.1, p), 2.6, lerp(6.4, 5.2, ease(p))), (0, 2.0, -1.6), t); street(S, t)
        for k in range(4): S.add((2.6-k*0.75, 0.02, -0.9+(0.25 if k % 2 else -0.25)), _dprint, s=1.3, fx=-1)
        shake = math.sin(t*40)*0.06 if t > 0.9 else 0
        S.add((-0.4+shake, 0, -1.9), _snowman, s=1.0, mood='happy', scarf=(250,90,110))
        if t > 0.4: S.add((0.55, 0.05, -2.3), _tail, s=0.9, t=t)
        kid(S, (2.6, 0, 0.6), t, 1.05, anim='flail' if t > 1.3 else 'idle', mood='scared' if t > 1.2 else 'focus', phase=0.3, fx=-1, **HERO)
        if t > 1.3: S.add((-0.4, 5.6, -1.8), _big, text="ROAR!", s=0.8*(1+0.08*math.sin(t*30)), col=(255,236,140))
        return S, summer_sky(T), 'sum'
    if si == 5:
        # REVEAL: big close-up baby T-rex pops out from behind the snowman
        op = ease(min(1, max(0, (t-0.1)/0.45)))
        S = mk((0.0, lerp(2.4, 2.2, ease(p)), lerp(5.0, 4.0, ease(p))), (0, 2.1, -1.4), t); street(S, t)
        S.add((-2.6, 0, -3.0), _snowman, s=0.9, mood='happy', scarf=(250,90,110))
        S.shadow((0, 0, -1.2), 1.3*op+0.1)
        S.add((-0.4, 0, -1.2), _trex, s=0.25+0.7*op, t=t, mood='calm' if t < 1.0 else 'happy', fx=1, paste=True, arms='up', stomp=0.5)
        if 0.1 < t < 1.4: sparkle(S, (0, 2.2, -1.0), (t-0.1)*1.1, col=(255,250,200))
        if t > 0.7: S.add((0, 5.9, -1.2), _big, text="BABY T-REX!", s=0.55, col=(255,236,140))
        return S, summer_sky(T), 'sum'
    if si == 6:
        # why: tiny arms can't reach to squeeze the tube, so he stomps on it — squirt!
        S = mk((0.2, 2.2, lerp(5.0, 4.6, ease(p))), (0.2, 1.8, -1.2), t); street(S, t)
        S.shadow((-0.6, 0, -1.2), 1.2)
        stomp = t > DUR[6]*0.55
        S.add((-0.6, 0, -1.2), _trex, s=0.9, t=t, mood='sad' if not stomp else 'calm', fx=1, arms='reach', stomp=1.0 if stomp else 0.0)
        tq = min(1, max(0, (t-DUR[6]*0.55)/0.3))
        squirt_at(S, (1.3, 0, -0.9), (4.0, 2.2, -0.9), tq, s=0.9, arc=0.8, squeeze=1.0 if stomp else 0.0)
        if t > 0.4 and not stomp: S.add((0.4, 4.2, -1.2), _big, text="TOO SHORT!", s=0.5, col=(255,236,140))
        if stomp: S.add((0.6, 4.2, -1.2), _big, text="STOMP!", s=0.55, col=(255,236,140))
        return S, summer_sky(T), 'sum'
    if si == 7:
        # whole town brushes together with him
        S = mk((lerp(-0.4, 0.4, p), 3.6, 8.4), (0, 2.4, -2), t); street(S, t)
        S.shadow((0, 0, -2.6), 1.2)
        S.add((0.4, 0, -2.6), _trex, s=1.1, t=t, mood='happy', fx=1, arms='up', paste=True, brush=False)
        S.add((2.75, 3.15, -2.4), _brush, s=1.1, col=(250,170,60), ang=math.pi+0.15*math.sin(t*12))
        S.add((1.6, 3.3, -2.5), _bubbles, s=0.9, t=t)
        crowd = [(-4.6, -2.0, TOWN[0], 'kid'), (-4.0, 0.4, None, 'mayor'), (3.4, 0.2, GRAN, 'kid'), (4.6, -2.0, TOWN[1], 'kid')]
        for k, (x0, z0, who, kind) in enumerate(crowd):
            fx = 1 if x0 < 0 else -1
            if kind == 'mayor': mayor(S, (x0, 0, z0), t, 0.9, anim='point', mood='joy', phase=k, fx=fx)
            else: kid(S, (x0, 0, z0), t, 0.9, anim='point', mood='joy', phase=k, fx=fx, **who)
            hold_brush(S, (x0, 0, z0), 0.9, fx=fx, col=[(80,200,240), (250,120,160), (140,220,120), (250,200,70)][k])
            S.add((x0+fx*1.2, 2.6, z0+0.1), _bubbles, s=0.45, t=t+k)
        kid(S, (-2.5, 0, 1.4), t, 1.0, anim='point', mood='joy', phase=0.3, fx=1, **HERO)
        hold_brush(S, (-2.5, 0, 1.4), 1.0, fx=1)
        if t > 0.6: hearts(S, 0, 6.0, -2.6, t, 4)
        if t > 0.3: S.add((0, 7.8, -2), _big, text="BRUSH TIME!", s=0.7, col=(255,236,140))
        return S, summer_sky(T), 'sum'
    S = mk((0, 3.0, lerp(7.0, 6.4, ease(p))), (0.2, 2.8, -1), t); street(S, t)
    kid(S, (-1.6, 0, 0.6), t, 1.15, anim='cheer', mood='joy', phase=0.3, **HERO)
    S.shadow((1.6, 0, -0.6), 1.0)
    S.add((1.6, 0, -0.6), _trex, s=0.8, t=t, mood='happy', fx=-1, arms='up', stomp=0.6)
    return S, summer_sky(T), 'sum'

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
    chips(img, t, [("T-rex", (180,230,160)), ("Triceratops", (255,200,160)), ("Stegosaurus", (255,230,140)), ("Raptor", (210,190,255)), ("Long-neck", (170,220,255)), ("Flying dino", (255,180,200))])
TESTPTS = [(0, 0.0), (0, 2.0), (1, 1.4), (2, 0.6), (2, 1.6), (2, 2.8), (3, 2.2), (4, 2.0), (5, 1.0), (6, 2.8), (7, 2.0), (8, 2.0)]

def audio():
    A = Audio(__import__(__name__)); S_ = START; tot = A.total
    sc = [523.3, 587.3, 659.3, 784, 880, 1046.5]
    def splort(at, v=0.35):
        k = ar(0.3); A.put(A.sfx, lp(A.rng.standard_normal(len(k)), 900)*np.exp(-k*10)*v+np.sin(2*np.pi*(220*np.exp(-k*4))*k)*np.exp(-k*9)*v*0.6, at)
    groove(A, 0, S_[3], sc, [65.4, 87.3, 98, 65.4], 120, [[0,-1,2,-1,4,-1,2,-1,3,-1,1,-1,2,-1,-1,-1]], v=0.09)
    splort(0.05, 0.45); whoosh(A, 0.0, 0.35); splort(1.3, 0.25); splort(2.55, 0.25)
    for j in range(5): pop(A, S_[1]+0.1+j*0.16, 0.12)
    whoosh(A, S_[1]+0.85, 0.4); splort(S_[1]+1.15, 0.5)
    for k in range(3): whoosh(A, S_[2]+segs()[k]+0.02, 0.3); splort(S_[2]+segs()[k]+0.35, 0.45)
    tension(A, S_[3], S_[5]+0.1, 69.3, 0.12)
    for j in range(8):
        kk = ar(0.08); A.put(A.sfx, lp(A.rng.standard_normal(len(kk)), 500)*np.exp(-kk*40)*0.15, S_[3]+0.1+j*1.8/8)
    for j in range(6):
        kk = ar(0.06); A.put(A.sfx, lp(A.rng.standard_normal(len(kk)), 2500)*np.exp(-kk*50)*0.1, S_[4]+0.95+j*0.07)
    kk = ar(0.7); A.put(A.sfx, np.sin(2*np.pi*(260+60*np.sin(kk*30))*kk*(1-kk*0.4))*np.minimum(1, kk*20)*np.exp(-kk*2.5)*0.3, S_[4]+1.3)
    pop(A, S_[5]+0.12, 0.5)
    for j, f in enumerate((1568, 1975.5, 2349.3, 3136)): ding(A, S_[5]+0.15+j*0.08, f, 0.13)
    for i, f in enumerate((440, 415, 392, 370)): A.put(A.mus, pluck(f, 0.9, 0.08), S_[6]+0.2+i*0.35)
    st = S_[6]+DUR[6]*0.55
    for j in range(3): thud(A, st+j*0.45, 0.35)
    splort(st+0.15, 0.45)
    groove(A, S_[7], tot, sc, [65.4, 87.3, 98, 65.4], 128,
           [[0,-1,2,-1,3,-1,4,-1,5,-1,4,-1,3,-1,2,-1], [3,-1,4,-1,5,-1,4,-1,3,-1,2,-1,0,-1,2,-1]], v=0.11)
    cheer(A, S_[7]+0.3, DUR[7]-0.4)
    for j in range(10):
        kk = ar(0.1); A.put(A.sfx, hp(A.rng.standard_normal(len(kk)), 3000)*np.sin(np.pi*kk/0.1)*0.05, S_[7]+0.5+j*0.25)
    for j, f in enumerate((1175, 1568, 1976)): ding(A, S_[8]+0.5+j*0.12, f, 0.16)
    finish_audio(A, f"{V3}/paste_mix.wav")

if __name__ == "__main__": main(__import__(__name__))
