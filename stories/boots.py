import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'engine'))
from common3 import *
from common3 import _fn, _char, _tag, _dot, _star, _heart, _big
from boots_script import SCRIPT
NAME = 'boots'
CAPS = [l for l, _ in SCRIPT]
HOT = {"boots", "walk", "away", "themselves.", "walked", "off", "ME", "mayor's,", "Grandma's,", "mailman's!", "marched", "frozen", "pond.",
       "popped", "tiny", "baby", "octopus!", "eight", "cold", "feet,", "no", "whole", "town", "boots!", "away...", "pond!", "YOUR", "color"}
DUR = durations(NAME, 9, [3.2, 2.8, 3.4, 2.8, 2.8, 3.2, 3.2, 3.4, 3.2])
START = list(np.cumsum([0]+DUR[:-1]))
HERO = dict(shirt=(80,170,240), hat='beanie', hatcol=(250,200,60), hair=(120,70,40))
TOWN = [dict(shirt=(120,200,120), hat='beanie', hatcol=(240,110,130), hair=(235,200,90)),
        dict(shirt=(150,120,230), hat='cap', hatcol=(250,170,70), hair=(40,35,45)),
        dict(shirt=(240,110,130), hat=None, hair=(180,80,50)),
        dict(shirt=(250,170,70), hat='beanie', hatcol=(90,150,240), hair=(60,40,30))]
MAYOR = dict(shirt=(70,70,110), hat=None, hair=(200,200,210))
GRAN = dict(shirt=(200,110,170), hat=None, hair=(228,228,238), pants=(110,80,120))
MAIL = dict(shirt=(80,120,200), hat='cap', hatcol=(80,120,200), hair=(60,40,30))
RED = (230,60,70); YEL = (250,200,50); GRN = (90,190,110); PUR = (160,110,230); BLU = (70,150,240); ORA = (250,150,60); PNK = (255,130,190); TEA = (60,200,200)
RAINBOW = [RED, ORA, YEL, GRN, TEA, BLU, PUR, PNK]
ICE = (196,228,250); ICE2 = (210,236,252)

# ---------- props ----------
def boot(d, x, y, U, col, fx=1):
    """one rubber snow boot standing with its sole at (x, y)."""
    lw = max(2, int(U*0.06))
    rr(d, x-0.3*U, y-1.0*U, x+0.24*U, y-0.15*U, 0.1*U, col, lw, shade=True, gloss=True)
    if fx > 0: rr(d, x-0.3*U, y-0.48*U, x+0.55*U, y, 0.2*U, col, lw, shade=False, gloss=False)
    else: rr(d, x-0.61*U, y-0.48*U, x+0.24*U, y, 0.2*U, col, lw, shade=False, gloss=False)
    x0, x1 = (x-0.3*U, x+0.55*U) if fx > 0 else (x-0.61*U, x+0.24*U)
    rr(d, x0, y-0.14*U, x1, y+0.04*U, 0.06*U, (60,50,70), lw, shade=False, gloss=False)
    ell(d, x-0.38*U, y-1.14*U, x+0.32*U, y-0.86*U, (255,255,255), lw)
    d.ellipse([x-0.2*U, y-0.8*U, x-0.08*U, y-0.4*U], fill=lit(col, 1.35))
def draw_pair(d, x, y, U, col=RED, t=0.0, phase=0.0, fx=1, walk=1.0):
    for i, sg in enumerate((-1, 1)):
        lift = max(0.0, math.sin(t*9+phase+i*math.pi))*0.4*U*walk
        boot(d, x+sg*0.36*U, y-lift, U, col, fx)
_pair = _fn(draw_pair)
def draw_feet(d, x, y, U, col=RED, anim='idle', t=0.0, phase=0.0, fx=1):
    """boots drawn over draw_char's feet, same leg math."""
    jump = 0.0; sw = 0.0
    if anim == 'cheer': jump = abs(math.sin(t*5+phase))*0.4
    if anim == 'walk': sw = math.sin(t*8+phase); jump = abs(sw)*0.08
    if anim == 'run': sw = math.sin(t*16+phase); jump = abs(sw)*0.18
    y = y-jump*U; hipy = y-1.0*U
    for sg in (-1, 1):
        lift = max(0.0, sw*sg)*(0.28 if anim == 'walk' else 0.45) if anim in ('walk', 'run') else 0.0
        if anim == 'flail': lift = max(0.0, math.sin(t*14+sg))*0.3
        lx = x+sg*0.27*U; sy = hipy+(0.8-lift)*U
        boot(d, lx-fx*0.06*U, sy+0.23*U, U*0.72, col, fx)
_feet = _fn(draw_feet)
def bkid(S, pos, t, s=1.0, boots=RED, **kw):
    kid(S, pos, t, s, **kw)
    S.add((pos[0], pos[1], pos[2]+0.01), _feet, s=s, col=boots, anim=kw.get('anim', 'idle'), t=t, phase=kw.get('phase', 0.0), fx=kw.get('fx', 1))
def draw_tophat(d, x, y, U):
    lw = max(2, int(U*0.05))
    rr(d, x-0.42*U, y-1.1*U, x+0.42*U, y-0.05*U, 0.06*U, (40,36,56), lw, shade=False, gloss=False)
    d.rectangle([x-0.42*U+lw, y-0.35*U, x+0.42*U-lw, y-0.2*U], fill=(220,70,80))
    ell(d, x-0.72*U, y-0.14*U, x+0.72*U, y+0.08*U, (40,36,56), lw)
_tophat = _fn(draw_tophat)
def draw_hole(d, x, y, U, w=1.6):
    lw = max(2, int(U*0.05))
    ell(d, x-w*U-0.12*U, y-0.42*U, x+w*U+0.12*U, y+0.42*U, (240,248,255), lw)
    d.ellipse([x-w*U, y-0.3*U, x+w*U, y+0.3*U], fill=(40,90,150))
    d.ellipse([x-w*0.7*U, y-0.18*U, x+w*0.2*U, y+0.05*U], fill=(70,130,190))
_hole = _fn(draw_hole)
OCT = (255,140,175); OCTL = (255,190,210)
def draw_octo(d, x, y, U, t=0.0, mood='happy', nboots=0, shiver=0.0, wave=False, dance=0.0):
    lw = max(3, int(U*0.065))
    x = x+math.sin(t*60)*0.05*U*shiver
    by = y-abs(math.sin(t*6))*0.25*U*dance
    hx, hy = x, by-1.75*U
    # tentacles: 8 curling legs fanned along the ground
    for k in range(8):
        a = -1+2*k/7
        root = (hx+a*0.55*U, hy+0.55*U)
        tip = (x+a*1.9*U, y-0.05*U-(0.15 if k % 2 else 0)*U)
        if wave and k == 7: tip = (x+2.2*U, y-1.9*U-0.3*U*math.sin(t*10))
        if dance and k in (0, 7): tip = (tip[0], tip[1]-0.6*U*abs(math.sin(t*6+k)))
        pts = []
        for j in range(9):
            q = j/8
            px = lerp(root[0], tip[0], q)+math.sin(q*3.0+t*5+k)*0.12*U*(1-q*0.3)
            py = lerp(root[1], tip[1], q**0.8)
            pts.append((px, py))
        for j in range(8):
            w = int((0.38-0.22*j/8)*U)
            d.line([pts[j], pts[j+1]], fill=OL, width=w+2*lw)
        for j in range(8):
            w = int((0.38-0.22*j/8)*U)
            c = OCT
            if shiver > 0 and j >= 6 and k >= nboots: c = (150,190,250)
            d.line([pts[j], pts[j+1]], fill=c, width=w)
            r = w/2; d.ellipse([pts[j+1][0]-r, pts[j+1][1]-r, pts[j+1][0]+r, pts[j+1][1]+r], fill=c)
        for j in (3, 5):
            r = 0.05*U; d.ellipse([pts[j][0]-r, pts[j][1]+0.02*U-r, pts[j][0]+r, pts[j][1]+0.02*U+r], fill=OCTL)
        if k < nboots:
            boot(d, tip[0]-0.05*U, tip[1]+0.3*U, U*0.55, RAINBOW[k], 1 if a >= 0 else -1)
    # head
    ell(d, hx-1.05*U, hy-1.15*U, hx+1.05*U, hy+0.75*U, OCT, lw)
    d.ellipse([hx-0.62*U, hy-0.95*U, hx-0.15*U, hy-0.55*U], fill=OCTL)
    for px, py, r in ((0.6, -0.7, 0.1), (0.75, -0.35, 0.07), (-0.8, -0.2, 0.08)): d.ellipse([hx+(px-r)*U, hy+(py-r)*U, hx+(px+r)*U, hy+(py+r)*U], fill=(240,110,150))
    ey = hy-0.05*U
    for sg in (-1, 1):
        ex = hx+sg*0.38*U; r = 0.22*U
        if mood == 'happy': d.arc([ex-r, ey-r*0.8, ex+r, ey+r], 200, 340, fill=K, width=lw+1)
        else:
            d.ellipse([ex-r, ey-r*1.25, ex+r, ey+r*1.25], fill=(40,30,60))
            d.ellipse([ex-r*0.6, ey-r*0.85, ex+r*0.05, ey-r*0.2], fill=(255,255,255))
            d.ellipse([ex+r*0.15, ey+r*0.3, ex+r*0.45, ey+r*0.6], fill=(255,255,255))
            if mood == 'sad': d.line([ex-r*1.2, ey-r*1.8-sg*0.07*U, ex+r*1.2, ey-r*1.8+sg*0.07*U], fill=K, width=lw)
        d.ellipse([ex+sg*0.12*U-0.15*U, ey+0.3*U, ex+sg*0.12*U+0.15*U, ey+0.44*U], fill=(255,90,130))
    my = ey+0.42*U
    if mood == 'sad':
        d.arc([hx-0.16*U, my+0.02*U, hx+0.16*U, my+0.2*U], 200, 340, fill=K, width=lw)
        ty = ey+0.2*U+((t*0.8) % 1)*0.4*U; ell(d, hx+0.6*U, ty, hx+0.74*U, ty+0.2*U, (140,200,255), max(2, lw//2))
    elif mood == 'calm': d.ellipse([hx-0.1*U, my, hx+0.1*U, my+0.2*U], fill=(110,40,60), outline=OL)
    else: d.chord([hx-0.22*U, my-0.1*U, hx+0.22*U, my+0.26*U], 0, 180, fill=(110,40,60), outline=K, width=max(2, lw//2))
_octo = _fn(draw_octo)
def draw_prints(d, x, y, U, n=4, fx=1):
    for k in range(n):
        px = x-fx*k*0.9*U; py = y+(0.15*U if k % 2 else -0.15*U)
        d.ellipse([px-0.28*U, py-0.1*U, px+0.28*U, py+0.1*U], fill=(190,206,236))
_prints = _fn(draw_prints)
_snowh = _fn(draw_snowhouse); _pine = _fn(draw_snowpine)

# ---------- helpers ----------
def street_ground(cx, cz, par): return (246,250,255) if par else (234,240,252)
def pond_ground(cx, cz, par):
    if (cx/8.5)**2+((cz+3.5)/4.5)**2 < 1: return ICE if par else ICE2
    return street_ground(cx, cz, par)
def street(S, t):
    S.hills([(-100, (214,228,250), 20, 1), (-80, (232,240,255), 12, 2)])
    S.ground(street_ground, size=2.0, n=24)
    walls = [(250,190,190), (250,230,160), (170,210,250), (190,240,200), (230,190,250)]
    for i, x in enumerate((-14, -7, 0, 7, 14)): S.add((x, 0, -9), _snowh, wall=walls[i], warm=False)
    for x, z in ((-10.5, -4), (10.5, -4)): S.add((x, 0, z), _pine, s=0.9)
def pond(S, t, hole=True):
    S.hills([(-100, (214,228,250), 20, 1), (-80, (232,240,255), 12, 2)])
    S.ground(pond_ground, size=1.0, n=34)
    for x, z in ((-9, -9), (-4, -11), (2, -11.5), (7, -10), (11, -7), (-12, -6)): S.add((x, 0, z), _pine, s=1.0)
    if hole: S.add((0, 0.0, -3.6), _hole, s=1.0)
def mk(cam, tgt, t): return Scene(cam, tgt, t, amb=(255,253,250), haze=(214,230,250), rain=0.0)
def pair(S, pos, t, col, s=1.0, phase=0.0, fx=1, walk=1.0):
    S.shadow((pos[0], 0, pos[2]), 0.6*s)
    S.add(pos, _pair, s=s, col=col, t=t, phase=phase, fx=fx, walk=walk)
def mayor(S, pos, t, s=1.0, boots=RED, **kw):
    bkid(S, pos, t, s, boots=boots, **{**MAYOR, **kw})
    jump = abs(math.sin(t*16+kw.get('phase', 0)))*0.18 if kw.get('anim') == 'run' else 0
    S.add((pos[0], pos[1]+(3.05-jump)*s, pos[2]+0.02), _tophat, s=s)

def build(si, t, p):
    T = START[si]+t
    if si == 0:
        S = mk((lerp(-0.3, 0.3, p), 3.6, lerp(9.0, 8.3, ease(p))), (0, 3.4, -1), t); street(S, t)
        for k, (x0, z0, col, fx) in enumerate(((-3.6, -3.4, YEL, 1), (1.2, -2.4, GRN, -1), (-2.6, -0.6, PUR, 1))):
            x = x0+fx*t*0.9
            S.add((x-fx*0.6, 0.01, z0+0.05), _prints, s=1.0, fx=fx)
            pair(S, (x, 0, z0), t, col, s=1.1, phase=k*1.7, fx=fx)
        kid(S, (2.6, 0, -3.4), t, 0.95, anim='flail', mood='shock', phase=1.1, **TOWN[0])
        bkid(S, (1.7, 0, 2.6), t, 1.15, boots=BLU, anim='point', mood='shock', phase=0.3, fx=-1, **HERO)
        bx = -1.2-t*0.9
        S.add((bx+0.7, 0.01, 1.85), _prints, s=1.1, fx=-1)
        pair(S, (bx, 0, 1.8), t, RED, s=1.35, phase=0.5, fx=-1)
        if t > 0.3: S.add((0.2, 8.4, -2), _big, text="WALKING?!", s=0.62, col=(255,236,140))
        return S, summer_sky(T), 'sum'
    if si == 1:
        q = ease(min(1, max(0, (t-0.3)/(DUR[1]-0.3))))
        hx = lerp(1.6, -2.6, q)
        S = mk((lerp(0.6, -1.2, q), 3.0, 6.6), (lerp(0.6, -1.4, q), 2.8, 0), t); street(S, t)
        S.add((hx+1.2, 0.01, 0.55), _prints, s=1.1, n=5, fx=-1)
        bkid(S, (hx, 0, 0.5), t, 1.2, boots=RED, anim='run' if t > 0.3 else 'idle', mood='shock', phase=0.3, fx=-1, **HERO)
        if t > 0.5: S.add((hx+0.2, 5.6, 0.5), _big, text="HEY!", s=0.62, col=(255,236,140))
        return S, summer_sky(T), 'sum'
    if si == 2:
        S = mk((lerp(-0.2, 0.2, p), 3.1, 8.2), (0.6, 2.6, -1), t); street(S, t)
        n = DUR[2]/3; seg = min(2, int(t/n))
        plan = [(-3.0, 'mayor', "MAYOR!", YEL), (-0.2, 'gran', "GRANDMA!", PNK), (3.0, 'mail', "MAILMAN!", GRN)]
        for k, (x0, who, lab, col) in enumerate(plan):
            t0 = k*n+0.25; go = t > t0; dx = max(0, t-t0)*0.8
            pos = (x0+dx, 0, -1.0+(k % 2)*0.6)
            kw = dict(anim='run' if go else 'idle', mood='shock' if go else 'happy', phase=k*1.3, fx=1)
            if who == 'mayor': mayor(S, pos, t, 0.95, boots=col, **kw)
            elif who == 'gran': bkid(S, pos, t, 0.95, boots=col, **{**GRAN, **kw})
            else: bkid(S, pos, t, 0.95, boots=col, **{**MAIL, **kw})
            if go: S.add((pos[0]-0.9, 0.01, pos[2]+0.05), _prints, s=0.9, n=min(4, 1+int(dx*1.5)))
            if k == seg and go: S.add((0, 7.2, -0.8), _big, text=lab, s=0.55, col=(255,236,140))
        return S, summer_sky(T), 'sum'
    if si == 3:
        S = mk((lerp(-0.4, 0.3, p), 3.6, lerp(8.2, 7.4, ease(p))), (0, 1.8, -3), t); pond(S, t)
        cols = [YEL, GRN, PUR, PNK, ORA, TEA]
        for k in range(6):
            sg = -1 if k % 2 == 0 else 1; j = k//2
            q = min(1, t/2.4+0.1*j)
            x = sg*lerp(9.5-j*1.2, 2.4+j*0.9, ease(q)); z = -3.6+(j-1)*1.3
            pair(S, (x, 0, z), t, cols[k], s=1.0, phase=k*1.1, fx=-sg, walk=1.0 if q < 1 else 0.2)
        for k in range(3):
            a = t*4+k*2.1; S.add((0.3*math.cos(a), 0.15+0.3*((t*1.2+k*0.33) % 1), -3.5), _dot, size=0.12, col=(220,240,255))
        hx = lerp(2.7, 2.1, ease(min(1, t/1.6)))
        bkid(S, (hx, 0, 1.6), t, 1.05, boots=RED, anim='run' if t < 1.6 else 'point', mood='shock', phase=0.3, fx=-1, **HERO)
        if t > 1.0: S.add((0, 5.6, -3.5), _big, text="?!", s=0.8, col=(255,236,140))
        return S, summer_sky(T), 'sum'
    if si == 4:
        op = ease(min(1, max(0, (t-0.25)/0.6)))
        S = mk((0.0, lerp(2.8, 2.2, ease(p)), lerp(6.0, 4.0, ease(p))), (0, 1.8, -3.6), t); pond(S, t)
        for k, (x, col) in enumerate(((-2.8, YEL), (-1.8, PUR), (1.9, GRN), (2.9, PNK))):
            pair(S, (x, 0, -4.4+abs(x)*0.25), t, col, s=0.7, phase=k, walk=0.15)
        if op > 0: S.add((0, 0.0, -3.5), _octo, s=0.15+0.85*op, t=t, mood='calm' if t < 1.3 else 'happy')
        else:
            for k in range(4): S.add((0.4*math.sin(t*9+k), 0.2+0.5*((t*2+k*0.25) % 1), -3.5), _dot, size=0.14, col=(220,240,255))
        if 0.3 < t < 1.6: sparkle(S, (0, 1.2, -3.3), (t-0.3)*1.1, col=(255,255,255))
        return S, summer_sky(T), 'sum'
    if si == 5:
        S = mk((0.0, 2.2, lerp(4.4, 4.0, ease(p))), (0, 1.6, -3.6), t); pond(S, t)
        S.add((0, 0.0, -3.5), _octo, s=0.85, t=t, mood='sad', shiver=1.0)
        if t > 0.5: S.add((-1.4, 3.4, -3.0), _big, text="BRRR!", s=0.32, col=(200,230,255))
        if t > 0.9: S.add((0, 3.0, -3.2), _big, text="8 COLD FEET!", s=0.3, col=(255,236,140))
        return S, summer_sky(T), 'sum'
    if si == 6:
        S = mk((lerp(-0.4, 0.4, p), 3.6, 8.6), (0, 2.4, -3), t); pond(S, t, hole=False)
        nb = min(8, int(t/(DUR[6]*0.75)*8)+1)
        S.add((0.9, 0, -3.4), _octo, s=0.95, t=t, mood='happy', nboots=nb, dance=1.0 if nb >= 8 else 0.3)
        crowd = [(-4.4, -2.2, TOWN[0], 'kid'), (-3.0, -0.2, MAYOR, 'mayor'), (2.9, -0.2, GRAN, 'kid'), (4.4, -2.2, MAIL, 'kid')]
        for k, (x0, z0, who, kind) in enumerate(crowd):
            if kind == 'mayor': mayor(S, (x0, 0, z0), t, 0.9, boots=YEL, anim='cheer', mood='joy', phase=k)
            else: bkid(S, (x0, 0, z0), t, 0.9, boots=RAINBOW[k*2+1], anim='cheer', mood='joy', phase=k, **who)
        bkid(S, (-1.9, 0, 1.6), t, 1.0, boots=RED, anim='cheer', mood='joy', phase=0.3, **HERO)
        if t > 0.6: hearts(S, 0, 5.2, -3.4, t, 4)
        if t > 0.3: S.add((-2.4, 8.4, -3), _big, text=f"{nb} BOOTS!", s=0.6, col=(255,236,140))
        return S, summer_sky(T), 'sum'
    if si == 7:
        q = ease(min(1, max(0, (t-0.5)/(DUR[7]-0.6))))
        S = mk((lerp(-0.5, 0.6, q), 3.6, 8.4), (lerp(-0.4, 0.8, q), 2.8, -2.5), t); pond(S, t, hole=False)
        S.add((2.6, 0, -4.2), _octo, s=0.6, t=t, mood='happy', nboots=8, wave=True)
        hx = lerp(-2.4, 0.6, q)
        S.add((hx-1.0, 0.01, 1.25), _prints, s=1.0, n=4, fx=1)
        bkid(S, (hx, 0, 1.2), t, 1.1, boots=RED, anim='run' if 0.5 < t < DUR[7]-0.2 else 'idle', mood='joy', phase=0.3, fx=1, **HERO)
        if t > 1.5: S.add((-0.6, 7.2, -2), _big, text="TO THE POND!", s=0.48, col=(255,236,140))
        return S, summer_sky(T), 'sum'
    S = mk((0, 3.2, lerp(7.8, 7.2, ease(p))), (0.2, 3.4, -1.5), t); pond(S, t, hole=False)
    bkid(S, (-1.5, 0, 0.6), t, 1.15, boots=RED, anim='cheer', mood='joy', phase=0.3, **HERO)
    S.add((2.0, 0, -0.8), _octo, s=0.65, t=t, mood='happy', nboots=8, dance=0.6)
    return S, summer_sky(T), 'sum'

def frame(si, t, p): return frame_generic(__import__(__name__), si, t, p)
def ending(img, t):
    chips(img, t, [("Red", (255,140,140)), ("Rainbow", (255,220,140)), ("Sparkly gold", (250,215,90)), ("Blue", (150,200,255)), ("Pink", (255,180,215)), ("Glow-in-dark", (180,240,160))])
TESTPTS = [(0, 0.0), (0, 1.6), (1, 0.3), (1, 1.4), (1, 2.4), (2, 0.6), (2, 1.9), (2, 3.1), (3, 0.8), (3, 2.2), (4, 0.4), (4, 1.2), (4, 2.5), (5, 1.6), (6, 0.8), (6, 2.8), (7, 0.4), (7, 2.4), (8, 0.3), (8, 2.6)]

def audio():
    A = Audio(__import__(__name__)); S_ = START; tot = A.total
    sc = [523.3, 587.3, 659.3, 784, 880, 1046.5]
    groove(A, 0, S_[3], sc, [65.4, 87.3, 98, 65.4], 120, [[0,-1,2,-1,4,-1,2,-1,3,-1,1,-1,2,-1,-1,-1]], v=0.09)
    def steps(a, b, dt=0.22, v=0.12):
        k = 0
        while a+k*dt < b:
            kk = ar(0.07); A.put(A.sfx, lp(A.rng.standard_normal(len(kk)), 700)*np.exp(-kk*40)*v, a+k*dt); k += 1
    steps(0.1, S_[1]-0.1)
    pop(A, S_[1]+0.3, 0.4); steps(S_[1]+0.3, S_[2]-0.1, 0.12, 0.16); whoosh(A, S_[1]+0.5, 0.4)
    for k in range(3): pop(A, S_[2]+k*DUR[2]/3+0.25, 0.35); steps(S_[2]+k*DUR[2]/3+0.25, S_[2]+(k+1)*DUR[2]/3, 0.14, 0.12)
    steps(S_[3], S_[3]+2.4, 0.18, 0.12)
    tension(A, S_[3], S_[4]+0.3, 69.3, 0.12)
    for j in range(5):
        kk = ar(0.12); A.put(A.sfx, np.sin(2*np.pi*(300+200*kk/0.12)*kk)*np.exp(-kk*25)*0.12, S_[3]+0.6+j*0.4)
    pop(A, S_[4]+0.3, 0.5)
    for j, f in enumerate((1568, 1975.5, 2349.3, 3136)): ding(A, S_[4]+0.35+j*0.08, f, 0.13)
    for i, f in enumerate((440, 415, 392, 370)): A.put(A.mus, pluck(f, 0.9, 0.08), S_[5]+0.2+i*0.4)
    groove(A, S_[6], tot, sc, [65.4, 87.3, 98, 65.4], 128,
           [[0,-1,2,-1,3,-1,4,-1,5,-1,4,-1,3,-1,2,-1], [3,-1,4,-1,5,-1,4,-1,3,-1,2,-1,0,-1,2,-1]], v=0.11)
    for k in range(8): pop(A, S_[6]+k*DUR[6]*0.75/8, 0.3)
    cheer(A, S_[6]+0.3, DUR[6]-0.4)
    steps(S_[7]+0.5, S_[8]-0.2, 0.12, 0.12)
    for j, f in enumerate((1175, 1568, 1976)): ding(A, S_[8]+0.5+j*0.12, f, 0.16)
    finish_audio(A, f"{V3}/boots_mix.wav")

if __name__ == "__main__": main(__import__(__name__))
