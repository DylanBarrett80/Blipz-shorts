import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'engine'))
from common3 import *
from common3 import _fn, _char, _tag, _dot, _star, _heart, _big
from bike_script import SCRIPT
NAME = 'bike'
CAPS = [l for l, _ in SCRIPT]
HOT = {"bike", "itself", "night.", "slide!", "leaves", "midnight,", "wobble.", "tiny", "ghost!", "falling", "ride", "seat", "go.", "herself!", "borrow", "ghost?"}
DUR = durations(NAME, 11, [3.8, 3.0, 2.8, 2.8, 2.6, 3.2, 2.8, 2.9, 3.4, 3.9, 3.6])
START = list(np.cumsum([0]+DUR[:-1]))
JUN = dict(shirt=(80,160,240), hat=None, hair=(40,30,36))
GR['dusk'] = ((255,236,214), (220,190,220), 0.3, 1.12, 1.05, 0.22)

# ---------- props ----------
def draw_bike(d, x, y, U, t=0.0, fx=1, rot=0.0, spin=0.0, col=(235,70,90), basket=True):
    lw = max(3, int(U*0.07)); c, s = math.cos(rot), math.sin(rot)
    def P(px, py): px *= fx; return (x+(px*c-py*s)*U, y+(px*s+py*c)*U)
    for wx in (-1.1, 1.1):
        cx, cy = P(wx, -0.72); r = 0.72*U
        d.ellipse([cx-r-lw, cy-r-lw, cx+r+lw, cy+r+lw], fill=OL); d.ellipse([cx-r+lw, cy-r+lw, cx+r-lw, cy+r-lw], fill=(250,246,236))
        d.ellipse([cx-r*0.78, cy-r*0.78, cx+r*0.78, cy+r*0.78], outline=(120,120,140), width=max(1, lw//2))
        for k in range(4):
            a = spin+k*math.pi/4
            d.line([cx-math.cos(a)*r*0.75, cy-math.sin(a)*r*0.75, cx+math.cos(a)*r*0.75, cy+math.sin(a)*r*0.75], fill=(150,150,170), width=max(1, lw//3))
        d.ellipse([cx-0.12*U, cy-0.12*U, cx+0.12*U, cy+0.12*U], fill=(90,90,110))
    rear, front, crank = P(-1.1, -0.72), P(1.1, -0.72), P(-0.05, -0.8)
    seat, head, hb = P(-0.5, -1.85), P(0.8, -1.9), P(0.62, -2.35)
    for a, b in ((rear, crank), (crank, seat), (seat, head), (crank, head), (rear, seat), (head, front)):
        d.line([a, b], fill=OL, width=lw*2+2)
    for a, b in ((rear, crank), (crank, seat), (seat, head), (crank, head), (rear, seat), (head, front)):
        d.line([a, b], fill=col, width=lw*2-2)
    d.line([head, hb], fill=OL, width=lw+2)
    h1, h2 = P(0.4, -2.42), P(0.95, -2.42)
    d.line([h1, h2], fill=OL, width=lw+4); d.line([h1, h2], fill=(60,60,80), width=lw)
    sx, sy = seat; d.ellipse([sx-0.36*U, sy-0.2*U, sx+0.36*U, sy+0.06*U], fill=(60,52,70), outline=OL, width=max(2, lw//2))
    d.ellipse([crank[0]-0.18*U, crank[1]-0.18*U, crank[0]+0.18*U, crank[1]+0.18*U], fill=(90,90,110), outline=OL)
    if basket:
        bx, by = P(1.2, -2.0)
        rr(d, bx-0.4*U, by-0.35*U, bx+0.4*U, by+0.25*U, 0.08*U, (226,190,120), max(2, lw//2), shade=False, gloss=False)
        for k in (-0.2, 0.0, 0.2): d.line([bx+k*U, by-0.3*U, bx+k*U, by+0.2*U], fill=(170,130,80), width=max(1, lw//3))
def draw_ghost(d, x, y, U, t=0.0, mood='happy', fade=1.0, arms='down', bg=(40,40,80), tilt=0.0):
    lw = max(3, int(U*0.06)); body = lerpc(bg, (248,250,255), fade); ol = lerpc(bg, OL, fade)
    y = y+math.sin(t*3)*0.08*U; x = x+tilt*U
    pts = []
    for i in range(25):
        a = math.pi+math.pi*i/24; pts.append((x+math.cos(a)*0.85*U, y-1.25*U+math.sin(a)*0.95*U))
    for i in range(13):
        q = i/12; xx = x+0.85*U-1.7*U*q; pts.append((xx, y-0.05*U+0.14*U*math.sin(q*math.pi*3+t*6)))
    d.polygon(pts, fill=body); d.line(pts+[pts[0]], fill=ol, width=lw, joint="curve")
    d.ellipse([x-0.55*U, y-2.0*U, x-0.2*U, y-1.75*U], fill=lerpc(body, (255,255,255), 0.6))
    for sg in (-1, 1):
        if arms == 'up': ax, ay = x+sg*1.05*U, y-1.45*U-0.15*U*math.sin(t*10)
        elif arms == 'hold': ax, ay = x+0.95*U, y-1.0*U
        else: ax, ay = x+sg*0.95*U, y-0.85*U
        d.ellipse([ax-0.22*U, ay-0.2*U, ax+0.22*U, ay+0.2*U], fill=body, outline=ol, width=max(2, lw//2))
    if fade < 0.35: return
    ec = lerpc(bg, K, fade); ey = y-1.3*U
    for sg in (-1, 1):
        cx = x+sg*0.3*U
        if mood == 'happy':
            d.arc([cx-0.16*U, ey-0.12*U, cx+0.16*U, ey+0.16*U], 200, 340, fill=ec, width=lw+1)
        elif mood == 'shock':
            d.ellipse([cx-0.15*U, ey-0.2*U, cx+0.15*U, ey+0.2*U], fill=(255,255,255), outline=ec, width=max(2, lw//2)); d.ellipse([cx-0.06*U, ey-0.06*U, cx+0.06*U, ey+0.08*U], fill=ec)
        else:
            d.ellipse([cx-0.13*U, ey-0.18*U, cx+0.13*U, ey+0.18*U], fill=ec); d.ellipse([cx-0.08*U, ey-0.13*U, cx-0.01*U, ey-0.05*U], fill=(255,255,255))
            if mood == 'sad':
                d.line([cx-0.2*U, ey-0.3*U+sg*0.05*U, cx+0.2*U, ey-0.3*U-sg*0.05*U], fill=ec, width=lw)
                q = (t*1.1+(0.5 if sg > 0 else 0)) % 1; d.ellipse([cx-0.06*U, ey+0.22*U+q*0.5*U, cx+0.06*U, ey+0.38*U+q*0.5*U], fill=(130,205,255))
        d.ellipse([x+sg*0.55*U-0.13*U, ey+0.2*U, x+sg*0.55*U+0.13*U, ey+0.32*U], fill=lerpc(body, (250,150,170), fade))
    if mood in ('happy', 'calm'): d.arc([x-0.16*U, ey+0.1*U, x+0.16*U, ey+0.36*U], 20, 160, fill=ec, width=lw)
    elif mood == 'sad': d.arc([x-0.14*U, ey+0.3*U, x+0.14*U, ey+0.5*U], 200, 340, fill=ec, width=lw)
    else: d.ellipse([x-0.1*U, ey+0.22*U, x+0.1*U, ey+0.48*U], fill=(78,24,46))
    bx, by = x+0.45*U, y-2.1*U
    for sg in (-1, 1): d.polygon([(bx, by), (bx+sg*0.35*U, by-0.22*U), (bx+sg*0.35*U, by+0.22*U)], fill=(255,120,170), outline=OL)
    d.ellipse([bx-0.1*U, by-0.1*U, bx+0.1*U, by+0.1*U], fill=(255,160,200), outline=OL)
def draw_slide(d, x, y, U):
    lw = max(3, int(U*0.06))
    for lx in (-2.4, -1.4):
        d.line([x+lx*U, y, x+lx*U, y-3.4*U], fill=OL, width=lw+4); d.line([x+lx*U, y, x+lx*U, y-3.4*U], fill=(250,200,60), width=lw)
    for k in range(5):
        yy = y-0.6*U-k*0.65*U; d.line([x-2.4*U, yy, x-1.4*U, yy], fill=(250,200,60), width=lw)
    rr(d, x-2.7*U, y-3.6*U, x-0.2*U, y-3.2*U, 0.08*U, (70,170,240), lw, shade=False, gloss=False)
    poly(d, [(x-0.3*U, y-3.6*U), (x+3.4*U, y-0.5*U), (x+3.4*U, y), (x+2.6*U, y), (x-0.3*U, y-2.9*U)], (240,90,90), lw)
    d.line([x-0.2*U, y-3.45*U, x+3.3*U, y-0.4*U], fill=(255,150,150), width=lw)
    for lx in (-0.4, 1.6):
        d.line([x+lx*U, y, x+lx*U, y-(3.0-0.83*(lx+0.4))*U], fill=OL, width=lw)
def draw_leafpile(d, x, y, U, w=2.2, t=0.0, shake=0.0, h=1.3):
    lw = max(2, int(U*0.05)); rng = np.random.default_rng(int(w*10))
    d.chord([x-w*U-lw, y-h*U-lw, x+w*U+lw, y+h*U+lw], 180, 360, fill=OL); d.chord([x-w*U, y-h*U, x+w*U, y+h*U], 180, 360, fill=(220,120,50))
    for i in range(60):
        a = rng.uniform(math.pi*1.04, math.pi*1.96); r = math.sqrt(rng.uniform(0.05, 0.93))
        px = x+math.cos(a)*w*U*r+shake*math.sin(t*30+i)*0.08*U; py = y+math.sin(a)*h*U*r
        c = [(240,150,50), (230,90,60), (250,200,70), (200,100,40)][i % 4]
        d.ellipse([px-0.24*U, py-0.14*U, px+0.24*U, py+0.14*U], fill=c, outline=shd(c, 0.7))
def draw_leaf(d, x, y, U, t=0.0, col=(240,150,50)):
    a = t*3; dx, dy = math.cos(a)*0.2*U, math.sin(a)*0.12*U
    d.ellipse([x-0.2*U+dx, y-0.12*U+dy, x+0.2*U+dx, y+0.12*U+dy], fill=col, outline=shd(col, 0.7))
def dusk_sky(t):
    img = gradient((110,100,200), (255,190,130)).copy(); d = ImageDraw.Draw(img)
    for r, c in ((170, (255,214,150)), (120, (255,190,110)), (95, (255,160,90))): d.ellipse([800-r, 900-r, 800+r, 900+r], fill=c)
    rng = np.random.default_rng(6)
    for i in range(5):
        cx = ((rng.uniform(0, RW)+t*14) % (RW+500))-250; cy = rng.uniform(200, 700); sc = rng.uniform(24, 34)
        for ox, oy, rx, ry in ((0, 0, 5.5, 1.4), (-2.5, -1, 3, 1.8), (1.5, -1.5, 3.2, 2.0)):
            d.ellipse([cx+(ox-rx)*sc, cy+(oy-ry)*sc, cx+(ox+rx)*sc, cy+(oy+ry)*sc], fill=(255,200,190))
    return img
def night_sky(t):
    img = gradient((18,22,64), (70,64,130)).copy(); d = ImageDraw.Draw(img); rng = np.random.default_rng(8)
    for i in range(130):
        x = rng.uniform(0, RW); y = rng.uniform(0, RH*0.6); r = rng.uniform(1.2, 3.0)*(0.8+0.3*math.sin(t*3+i))
        d.ellipse([x-r, y-r, x+r, y+r], fill=(255,252,230))
    mx, my = 790, 330
    for r, c in ((150, (60,64,130)), (110, (90,92,160))): d.ellipse([mx-r, my-r, mx+r, my+r], fill=c)
    d.ellipse([mx-85, my-85, mx+85, my+85], fill=(252,248,226)); d.ellipse([mx-35, my-40, mx-5, my-10], fill=(236,230,200)); d.ellipse([mx+20, my+15, mx+45, my+40], fill=(236,230,200))
    return img
_bike = _fn(draw_bike); _ghost = _fn(draw_ghost); _slide = _fn(draw_slide); _pile = _fn(draw_leafpile); _leaf = _fn(draw_leaf); _stree = _fn(draw_sumtree)
def _house(d, x, y, k, **kw): draw_house(d, x, y, k, **kw)
def _fence(d, x, y, k, L=5.0): draw_fence(d, x, y, k, L)
def _lamp(d, x, y, k): draw_lamp(d, x, y, k)
NIGHTBG = (50,52,104)

def park_ground(night):
    def fn(cx, cz, par):
        if -1.8 < cz < 1.8 and cx > -30: c = (200,186,170) if not night else (120,116,140)
        else: c = (170,170,80) if not night else (70,96,80)
        return c if par else shd(c, 0.95)
    return fn
TREECOLS = [(240,150,50), (230,90,60), (250,200,70), (220,120,50)]
def park(S, t, night=False, houses=True):
    S.hills([(-100, (200,140,140) if not night else (40,44,90), 18, 1), (-80, (210,160,110) if not night else (50,60,96), 11, 2)])
    S.ground(park_ground(night), size=2.0, n=24)
    if houses:
        for i, x in enumerate((-20, -11, -2, 7, 16, 25)):
            S.add((x, 0, -12), _house, w=6, h=4.2, wall=[(250,200,170), (190,210,250), (250,230,160), (200,236,200), (230,200,250), (250,210,170)][i], roof=[(190,90,80), (90,110,190), (210,140,70), (80,150,100), (150,100,190), (200,110,80)][i], warm=night)
            if night:
                for sg in (-1, 1): S.glow((x+sg*1.9, 2.6, -11.5), 2.6, (255,200,110), 0.7)
    for j, (x, z) in enumerate(((-15, -6), (-6.5, -7), (10, -6.5), (19, -7), (-24, -3), (26, -3))): S.add((x, 0, z), _stree, s=1.2, col=TREECOLS[j % 4])
    for x in (-9, 4.5):
        S.add((x, 0, -3.0), _lamp)
        if night: S.glow((x, 4.8, -3.0), 3.0, (255,220,150), 0.8)
    for j in range(10):
        q = (t*0.25+j*0.1) % 1; S.add((-10+j*2.4+math.sin(t+j)*0.6, 8-q*8, -1+(j % 3)), _leaf, t=t+j, col=TREECOLS[j % 4])
def mk(cam, tgt, t, night=False, day=False):
    if night: return Scene(cam, tgt, t, amb=(176,184,236), haze=(50,56,104), rain=0.0)
    if day: return Scene(cam, tgt, t, amb=(255,250,240), haze=(200,230,250), rain=0.0)
    return Scene(cam, tgt, t, amb=(255,236,220), haze=(230,180,170), rain=0.0)
def ghost_on(S, bx, bz, s, t, fx=1, rot=0.0, **kw):
    # seat at (-0.5,-1.85) bike units
    c, sn = math.cos(rot), math.sin(rot); px, py = -0.45*fx, 1.75
    S.add((bx+(px*c+py*sn)*s, (py*c-px*sn)*s-0.1, bz+0.05), _ghost, s=s*0.95, t=t, **kw)

def build(si, t, p):
    T = START[si]+t
    if si == 0:
        a = lerp(-0.2, 0.15, ease(p)); S = mk((math.sin(a)*12+0.6, 3.2, math.cos(a)*12), (1.1, 3.0, -1), t); park(S, t)
        bx = lerp(-3.2, 6, p); S.shadow((bx, 0, -0.5), 1.6, 0.3); S.add((bx, 0, -0.5), _bike, s=1.1, t=t, spin=-t*6)
        if t > 0.5: S.add((bx+0.5, 4.6, -0.4), _big, text="?!", s=0.7, col=(255,236,140))
        kid(S, (2.3, 0, 4.4), t, 1.35, anim='point', mood='shock', phase=0.3, fx=-1 if bx < 2.3 else 1, look=-1 if bx < 2.3 else 1, **JUN)
        return S, dusk_sky(T), 'dusk'
    if si == 1:
        S = mk((lerp(0.5, -0.5, p), 3.2, lerp(12.0, 10.5, ease(p))), (0.5, 3.4, -1), t, day=True); park(S, t)
        S.add((0.5, 0, -2.0), _slide, s=1.25)
        S.add((0.5-1.45*1.25, 3.6*1.25, -1.95), _bike, s=0.62, rot=0.06*math.sin(t*4))
        kid(S, (3.2, 0, 1.6), t, 1.2, anim='flail', mood='shock', phase=0.3, fx=-1, look=-1, **JUN)
        S.add((-3.8, 8.0, -1.5), _big, text="HOW?!", s=0.6+0.05*math.sin(t*8), col=(255,236,140))
        return S, summer_sky(T), 'sum'
    if si in (2, 3, 4):
        S = mk((lerp(0, 0.6, p), 2.6, lerp(10.0, 9.0, ease(p))) if si != 4 else (0.3, 2.6, lerp(8.0, 6.8, ease(p))), (0.5, 2.6, -1), t, night=True); park(S, t, night=True)
        wob = 0.0 if si == 2 else 0.12*math.sin(t*9)*min(1, t)
        S.shadow((1.6, 0, -1.0), 1.6, 0.3); S.add((1.6, 0, -1.0), _bike, s=1.1, rot=wob, spin=wob*4)
        if si == 4:
            f = ease(min(1, max(0, (t-0.4)/1.6)))*0.32
            ghost_on(S, 1.6, -1.0, 1.1, t, rot=wob, fade=f, bg=(70,80,140), mood='calm', arms='hold')
            S.glow((1.3, 2.8, -0.9), 3.0, (200,220,255), 0.5*f/0.32)
        if si == 3 and t > 0.8: S.add((3.8, 4.4, -0.9), _big, text="RING!", s=0.45, col=(255,236,140))
        kid(S, (-1.6, 0, 2.2), t, 1.1, anim='idle', mood='focus' if si == 2 else 'shock', phase=0.3, look=1, shadow=False, **JUN)
        S.add((-1.6, 0, 2.5), _pile, w=2.2, h=2.35, t=t, shake=1.0 if si == 3 else 0.0)
        return S, night_sky(T), 'night'
    if si in (5, 6):
        S = mk((0.4, 2.6, lerp(10.0, 9.2, ease(p))), (0.6, 2.4, -1), t, night=True); park(S, t, night=True)
        if si == 5:
            tip = ease(min(1, max(0, (t-1.2)/0.5)))
            rot = -0.1*math.sin(t*10)*(1-tip)+tip*1.25
            S.add((-0.4, 0, -1.0), _bike, s=1.1, rot=rot, spin=t*4)
            if t < 1.3: ghost_on(S, -0.4, -1.0, 1.1, t, rot=rot, mood='shock' if t > 0.9 else 'happy', arms='hold', bg=NIGHTBG)
            else:
                S.add((lerp(-0.8, 2.2, tip), lerp(2.0, 0.2, tip), -0.6), _ghost, s=1.0, t=t, mood='shock', arms='up', bg=NIGHTBG)
                S.add((2.2, 4.4, -0.5), _big, text="BONK!", s=0.5, col=(255,236,140))
                for k in range(3): S.add((2.2+math.cos(t*5+k*2.1)*0.9, 2.6+math.sin(t*5+k*2.1)*0.3, -0.4), _star, r=0.12, col=(255,240,160))
            S.glow((0.6, 2.0, -0.9), 3.0, (200,220,255), 0.5)
        else:
            S.add((-1.6, 0, -1.4), _bike, s=1.1, rot=1.3)
            S.add((0.6, 0.1, -0.6), _ghost, s=1.05, t=t, mood='sad', arms='down', bg=NIGHTBG)
            S.glow((0.6, 1.4, -0.5), 3.0, (200,220,255), 0.5)
            kid(S, (3.2, 0, 0.8), t, 1.0, anim='idle', mood='sad', phase=0.3, fx=-1, look=-1, **JUN)
        return S, night_sky(T), 'night'
    if si in (7, 8):
        bx = lerp(-4, 3, p) if si == 7 else lerp(-1, 7, ease(p))
        S = mk((bx-1.4, 2.8, 10.5), (bx-0.7, 2.6, -1), t, night=True); park(S, t, night=True)
        wob = 0.05*math.sin(t*7) if si == 7 else 0.0
        S.shadow((bx, 0, 0.0), 1.6, 0.3); S.add((bx, 0, 0.0), _bike, s=1.1, rot=wob, spin=-t*8)
        ghost_on(S, bx, 0.0, 1.1, t, rot=wob, mood='happy' if (si == 8 or t > 1.4) else 'shock', arms='up' if si == 8 and t > 0.8 else 'hold', bg=NIGHTBG)
        S.glow((bx-0.3, 2.8, 0.1), 3.0, (200,220,255), 0.5)
        if si == 7: kid(S, (bx-2.2, 0, 1.0), t, 1.05, anim='reach', mood='focus', phase=0.3, fx=1, **JUN)
        else:
            kid(S, (lerp(-3, -1.5, p), 0, 1.0), t, 1.05, anim='cheer' if t > 1.0 else 'reach', mood='joy', phase=0.3, fx=1, **JUN)
            if t > 1.0: S.add((bx+0.5, 6.0, 0.1), _big, text="WHEE!", s=0.5, col=(255,236,140)); sparkle(S, (bx, 3.6, 0.2), (t-1.0)*0.7, col=(220,236,255))
        return S, night_sky(T), 'night'
    if si == 9:
        S = mk((lerp(-1, 1, p), 3.0, 12.5), (0, 2.8, -2), t, night=True); park(S, t, night=True)
        bx = lerp(-1.0, 9.0, ease(p)); S.shadow((bx, 0, -1.6), 1.6, 0.3); S.add((bx, 0, -1.6), _bike, s=1.1, spin=-t*8, fx=1)
        ghost_on(S, bx, -1.6, 1.1, t, mood='happy', arms='up', bg=NIGHTBG); S.glow((bx-0.3, 2.8, -1.5), 3.0, (200,220,255), 0.5)
        kid(S, (-3.0, 0, 2.0), t, 1.15, anim='wave', mood='joy', phase=0.3, **JUN)
        hearts(S, bx-0.5, 5.4, -1.4, t, 3, 0.9)
        return S, night_sky(T), 'night'
    S = mk((0, 3.0, lerp(9.5, 8.6, ease(p))), (0.3, 3.4, -1), t, night=True); park(S, t, night=True)
    S.shadow((1.3, 0, -0.8), 1.6, 0.3); S.add((1.3, 0, -0.8), _bike, s=1.1)
    ghost_on(S, 1.3, -0.8, 1.1, t, mood='happy', arms='up', bg=NIGHTBG); S.glow((1.0, 2.8, -0.7), 3.0, (200,220,255), 0.5)
    kid(S, (-1.8, 0, 0.6), t, 1.1, anim='cheer', mood='joy', phase=0.3, **JUN)
    return S, night_sky(T), 'night'

def frame(si, t, p): return frame_generic(__import__(__name__), si, t, p)
def ending(img, t):
    chips(img, t, [("Ride a bike", (255,190,210)), ("Swim", (170,220,255)), ("Skateboard", (200,240,180)), ("Bake cookies", (240,220,180)), ("Do a cartwheel", (255,210,150)), ("Whistle", (220,200,255))])
TESTPTS = [(0, 0.0), (0, 2.0), (1, 1.2), (2, 1.4), (3, 1.4), (4, 1.8), (5, 0.8), (5, 2.2), (6, 1.4), (7, 0.3), (7, 1.4), (8, 1.6), (9, 1.6), (10, 2.4)]

def audio():
    A = Audio(__import__(__name__)); S_ = START; tot = A.total
    k = ar(tot); A.sfx += lp(A.rng.standard_normal(len(k)), 400)*0.015
    sc = [587.3, 659.3, 784, 880, 987.8, 1174.7]
    groove(A, 0, S_[2], sc, [73.4, 98, 82.4, 110], 108, [[0,-1,2,-1,3,-1,2,-1,4,-1,3,-1,2,-1,1,-1]], v=0.07)
    for i, ts in enumerate(np.arange(0.15, S_[2], 0.45)): A.put(A.mus, bell(sc[[0,2,4,3,1,5][i % 6]], 0.7, 0.04), ts)
    tension(A, S_[2], S_[5]+0.2, 73.4, 0.13)
    for q in range(3): ding(A, S_[3]+0.8+q*0.18, 2093, 0.16); ding(A, S_[3]+0.88+q*0.18, 2637, 0.1)
    riser(A, S_[4], DUR[4], 0.25)
    for j, f in enumerate((784, 988, 1175, 1568)): ding(A, S_[5]+0.1+j*0.08, f, 0.16)
    thud(A, S_[5]+1.6, 0.7); pop(A, S_[5]+1.7, 0.3)
    for i, f in enumerate((440, 415, 392, 370)): A.put(A.mus, pluck(f, 0.9, 0.08), S_[6]+0.2+i*0.5)
    groove(A, S_[7], tot, [523.3, 587.3, 659.3, 784, 880, 1046.5], [65.4, 87.3, 98, 65.4], 120,
           [[0,-1,2,-1,3,-1,4,-1,5,-1,4,-1,3,-1,2,-1], [3,-1,4,-1,5,-1,4,-1,3,-1,2,-1,0,-1,2,-1]], v=0.11)
    for j, f in enumerate((1175, 1568, 1976)): ding(A, S_[8]+1.0+j*0.12, f, 0.2)
    cheer(A, S_[8]+1.0, 2.0)
    finish_audio(A, f"{V3}/bike_mix.wav")

if __name__ == "__main__": main(__import__(__name__))
