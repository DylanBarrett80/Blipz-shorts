import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'engine'))
from common3 import *
from common3 import _fn, _char, _tag, _dot, _star, _heart, _big
from crab_script import SCRIPT
NAME = 'crab'
CAPS = [l for l, _ in SCRIPT]
HOT = {"house", "moves", "crazy", "night.", "my", "house", "top", "bakery!", "neighbor's", "pond.", "mayor's", "tree!",
       "shake.", "tiny", "lifting", "claws!", "baby", "hermit", "crab!", "no", "shell!", "trying", "every", "fit.",
       "dollhouse.", "perfect", "fit!", "Everybody", "back,", "party!", "tree...", "trying", "on!", "YOUR", "dream", "be?"}
DUR = durations(NAME, 11, [3.4, 3.0, 3.6, 3.0, 3.0, 3.2, 3.2, 3.4, 3.4, 3.4, 3.4])
START = list(np.cumsum([0]+DUR[:-1]))
HERO = dict(shirt=(80,200,170), hat='cap', hatcol=(250,120,80), hair=(70,45,30))
NEIGH = dict(shirt=(240,140,190), hat=None, hair=(235,200,90))
MAYOR = dict(shirt=(70,70,110), pants=(50,50,80), hat=None, hair=(200,200,210))
BAKER = dict(shirt=(250,250,250), hat=None, hair=(150,90,50))
TOWN = [dict(shirt=(120,200,120), hat='beanie', hatcol=(250,200,60), hair=(235,200,90)),
        dict(shirt=(240,110,130), hat=None, hair=(180,80,50)),
        dict(shirt=(90,170,230), hat='cap', hatcol=(250,250,250), hair=(60,40,30)),
        dict(shirt=(250,220,90), hat=None, hair=(200,200,210)),
        dict(shirt=(150,120,230), hat='beanie', hatcol=(240,120,170), hair=(40,35,45)),
        dict(shirt=(250,160,60), hat=None, hair=(110,60,35))]
WALLS = [(250,190,190), (250,230,160), (190,240,200), (230,200,250), (250,210,170), (170,210,250)]
ROOFS = [(200,90,90), (220,150,70), (80,160,110), (150,100,200), (210,120,80), (80,110,200)]
MYWALL = (255,214,120); MYROOF = (60,150,200)
CONF = [(255,90,110), (255,200,60), (120,220,110), (110,170,255), (200,120,255), (255,150,60)]

_bush = _fn(draw_bush2); _stree = _fn(draw_sumtree)
def _safe_char(d, x, y, k, s=1.0, **kw):
    try: draw_char(d, x, y, k*s, **kw)
    except ValueError: draw_char(d, x, y+0.5, k*s*1.003, **kw)
import common3; common3._char = _safe_char
def _house(d, x, y, k, **kw): draw_house(d, x, y, k, **kw)
def _lamp(d, x, y, k): draw_lamp(d, x, y, k)
def _tree(d, x, y, k, s=1.0, t=0.0): draw_tree(d, x, y, k, t=t, s=s)

# ---------- props ----------
def draw_pond(d, x, y, U, w=5.0):
    lw = max(3, int(U*0.05))
    d.ellipse([x-w*U-lw, y-0.9*U-lw, x+w*U+lw, y+0.9*U+lw], fill=(230,220,160))
    d.ellipse([x-w*U, y-0.9*U, x+w*U, y+0.9*U], fill=(80,160,230), outline=OL, width=lw)
    for k in range(4):
        d.arc([x-(w*0.7-k*0.5)*U, y-0.5*U, x+(w*0.2+k*0.6)*U, y+0.3*U], 200, 330, fill=(190,230,255), width=lw)
_pond = _fn(draw_pond)
def draw_ripple(d, x, y, U, w=3.6, t=0.0):
    lw = max(3, int(U*0.06))
    for k in range(2):
        r = w+0.3*k+0.15*math.sin(t*4+k)
        d.arc([x-r*U, y-0.5*U, x+r*U, y+0.5*U], 10, 170, fill=(200,236,255), width=lw)
_ripple = _fn(draw_ripple)

def draw_tophat(d, x, y, U):
    lw = max(3, int(U*0.05))
    rr(d, x-0.7*U, y-0.12*U, x+0.7*U, y+0.08*U, 0.05*U, (30,30,40), lw, shade=False, gloss=False)
    rr(d, x-0.45*U, y-0.95*U, x+0.45*U, y-0.05*U, 0.06*U, (30,30,40), lw, shade=False, gloss=False)
    d.rectangle([x-0.45*U+lw, y-0.3*U, x+0.45*U-lw, y-0.15*U], fill=(200,60,70))
_tophat = _fn(draw_tophat)

def draw_sign(d, x, y, U, text="BAKERY", col=(255,236,200)):
    f = F(0.62*U); w = d.textlength(text, font=f)+0.6*U; h = 0.9*U; lw = max(3, int(U*0.05))
    d.rounded_rectangle([x-w/2-lw, y-h/2-lw, x+w/2+lw, y+h/2+lw], 0.2*U, fill=OL)
    d.rounded_rectangle([x-w/2, y-h/2, x+w/2, y+h/2], 0.18*U, fill=col)
    d.text((x, y), text, font=f, fill=(120,60,40), anchor="mm")
_sign = _fn(draw_sign)

def draw_crab(d, x, y, U, t=0.0, mood='happy', claws='up', sil=False, walk=0.0):
    """Cute baby hermit crab, feet at (x,y). claws: up / wave / hold / down."""
    lw = max(3, int(U*0.06))
    body = (255,130,100) if not sil else (26,24,46); dark = shd(body, 0.8) if not sil else body
    soft = (255,190,190) if not sil else body
    bob = abs(math.sin(t*6))*0.05*U*(1+walk); y = y-bob
    # legs (3 each side)
    for sg in (-1, 1):
        for j in range(3):
            ph = math.sin(t*12*walk+j*1.7+sg)*0.15 if walk else 0
            a0 = x+sg*(0.55+j*0.18)*U; b0 = y-0.55*U
            kx = x+sg*(0.95+j*0.28)*U; ky = y-0.75*U+ph*U
            fx = x+sg*(1.1+j*0.3)*U; fy = y
            d.line([a0, b0, kx, ky, fx, fy], fill=OL, width=lw+5, joint='curve')
            d.line([a0, b0, kx, ky, fx, fy], fill=dark, width=lw+1, joint='curve')
    # soft curly tail (no shell!)
    if not sil:
        ell(d, x+0.35*U, y-1.25*U, x+1.25*U, y-0.35*U, soft, lw)
        d.arc([x+0.55*U, y-1.05*U, x+1.05*U, y-0.55*U], 180, 450, fill=shd(soft, 0.85), width=max(2, lw-1))
    # body
    ell(d, x-0.95*U, y-1.55*U, x+0.95*U, y-0.3*U, body, lw)
    if not sil: d.ellipse([x-0.6*U, y-1.42*U, x+0.1*U, y-1.1*U], fill=lit(body, 1.15))
    # eye stalks
    for sg in (-1, 1):
        sx = x+sg*0.38*U; top = y-2.35*U
        d.line([sx, y-1.4*U, sx, top+0.2*U], fill=OL, width=lw+5); d.line([sx, y-1.4*U, sx, top+0.2*U], fill=dark, width=lw)
        if sil:
            d.ellipse([sx-0.16*U, top-0.12*U, sx+0.16*U, top+0.2*U], fill=(255,240,150))
            continue
        ell(d, sx-0.34*U, top-0.34*U, sx+0.34*U, top+0.34*U, (255,255,255), lw)
        if mood == 'joy':
            d.arc([sx-0.2*U, top-0.12*U, sx+0.2*U, top+0.2*U], 200, 340, fill=K, width=lw)
        else:
            d.ellipse([sx-0.2*U, top-0.2*U, sx+0.2*U, top+0.22*U], fill=K)
            d.ellipse([sx-0.11*U, top-0.14*U, sx-0.01*U, top-0.04*U], fill=(255,255,255))
            if mood == 'sad':
                d.line([sx-0.3*U, top-0.42*U-sg*0.08*U, sx+0.3*U, top-0.42*U+sg*0.08*U], fill=K, width=lw)
                q = (t*1.2+(0.5 if sg > 0 else 0)) % 1
                d.ellipse([sx-0.06*U, top+0.3*U+q*0.6*U, sx+0.07*U, top+0.46*U+q*0.6*U], fill=(130,205,255))
    if not sil:
        for sg in (-1, 1): d.ellipse([x+sg*0.5*U-0.15*U, y-0.95*U, x+sg*0.5*U+0.15*U, y-0.8*U], fill=(255,90,120))
        if mood == 'sad': d.arc([x-0.22*U, y-0.85*U, x+0.22*U, y-0.6*U], 200, 340, fill=K, width=lw)
        elif mood == 'shock': d.ellipse([x-0.12*U, y-0.95*U, x+0.12*U, y-0.65*U], fill=K)
        else: d.chord([x-0.25*U, y-1.05*U, x+0.25*U, y-0.68*U], 0, 180, fill=K)
    # claws
    for sg in (-1, 1):
        if claws == 'up': a = sg*0.6+0.15*math.sin(t*8+sg)
        elif claws == 'wave': a = sg*0.5+(0.35*math.sin(t*9) if sg > 0 else 0)
        elif claws == 'hold': a = sg*0.15
        else: a = sg*1.4
        bx = x+sg*0.85*U; by = y-1.0*U; L = 0.9*U
        ex = bx+math.sin(a)*L; ey = by-math.cos(a)*L
        d.line([bx, by, ex, ey], fill=OL, width=lw+6); d.line([bx, by, ex, ey], fill=dark, width=lw+1)
        r = 0.36*U
        ell(d, ex-r, ey-r*1.2, ex+r, ey+r*0.8, body, lw)
        snip = 0.2+0.2*abs(math.sin(t*10)) if claws in ('up', 'wave') else 0.15
        d.polygon([(ex, ey-0.1*U), (ex-0.16*U, ey-r*1.25), (ex+0.16*U, ey-r*1.25)], fill=(135,206,250) if sil else K)
        if not sil: d.polygon([(ex, ey-0.05*U), (ex-snip*0.6*U, ey-r*1.3), (ex+snip*0.6*U, ey-r*1.3)], fill=(150,210,250))
_crab = _fn(draw_crab)

def plaza(cx, cz, par):
    if cx*cx+(cz+2)*(cz+2) < 15*15: return (214,200,186) if par else (200,186,172)
    return (120,200,96) if par else (112,190,90)
def plaza_n(cx, cz, par): return shd(plaza(cx, cz, par), 0.55)

_ns = {}
def night_sky(t):
    if 'b' not in _ns:
        img = gradient((22,26,74), (92,84,150)).copy(); d = ImageDraw.Draw(img); rng = np.random.default_rng(5)
        for i in range(110):
            x = rng.uniform(0, RW); y = rng.uniform(0, RH*0.6); r = rng.uniform(1.2, 3.0)
            d.ellipse([x-r, y-r, x+r, y+r], fill=(255,252,230))
        mx, my = 820, 300
        for r, c in ((150, (80,80,140)), (110, (120,120,176)), (78, (250,246,220))): d.ellipse([mx-r, my-r, mx+r, my+r], fill=c)
        _ns['b'] = img
    return _ns['b']

def town(S, t, night=False, skip=(), lamps=True):
    S.hills([(-100, (150,200,150) if not night else (50,60,100), 20, 1), (-80, (120,190,130) if not night else (40,50,90), 12, 2)])
    S.ground(plaza_n if night else plaza, size=2.0, n=22)
    for i, x in enumerate((-22, -13, -4.5, 4.5, 13, 22)):
        if i in skip: continue
        S.add((x, 0, -17), _house, w=6, h=4.2, wall=WALLS[i], roof=ROOFS[i], warm=night)
    for x in (-17, 17): S.add((x, 0, -9), _stree, s=1.2)
    if not night and lamps:
        for x in (-7, 7): S.add((x, 0, -4), _lamp)

def mk(cam, tgt, t, night=False):
    if night: return Scene(cam, tgt, t, amb=(188,190,240), haze=(40,40,80), rain=0.0)
    return Scene(cam, tgt, t, amb=(255,252,244), haze=(200,226,250), rain=0.0)

def myhouse(S, x=0.0, y=0.0, z=-5.0, night=False, s=1.0):
    S.add((x, y, z), _house, w=6*s, h=4.2*s, wall=MYWALL, roof=MYROOF, warm=night)
def bakery(S, x, z, night=False):
    S.add((x, 0, z), _house, w=6.6, h=4.4, wall=(255,236,210), roof=(170,100,70), warm=night)
    S.add((x, 3.7, z+0.3), _sign, text="BAKERY", s=1.0)
def stacked(S, x, z, t, wob=0.0):
    """my house balanced on the bakery roof"""
    bakery(S, x, z)
    myhouse(S, x=x+0.15*math.sin(t*3)*wob, y=4.75, z=z+0.25)
def treehouse(S, x, z, t, wall, roof, s=1.0):
    S.add((x, 0, z-0.4), _tree, s=2.6*s, t=t)
    S.add((x, 7.0*s, z), _house, w=4.6*s, h=3.2*s, wall=wall, roof=roof, warm=False)
def pondhouse(S, x, z, t, wall, roof):
    S.add((x, -1.1, z), _house, w=6, h=4.2, wall=wall, roof=roof, warm=False)
    S.add((x, 0.0, z+1.6), _pond, w=4.8)
    S.add((x, 0.05, z+1.7), _ripple, w=3.4, t=t)

def build(si, t, p):
    T = START[si]+t
    if si == 0:
        # bright town: my house on the bakery, a house in the pond, hero big front facing camera
        S = mk((lerp(-0.6, 0.3, p), 4.6, lerp(11.4, 10.2, ease(p))), (0, 4.6, -2), t); town(S, t, skip=(2, 3))
        stacked(S, -2.2, -7.0, t, wob=1.0)
        for k, (px, pz) in enumerate(((-6.2, -2.0), (5.6, -2.4))):
            kid(S, (px, 0, pz), t, 1.0, anim='flail', mood='shock', phase=k*1.3, **TOWN[k])
        kid(S, (2.4, 0, 2.6), t, 1.3, anim='point', mood='shock', phase=0.3, fx=-1, **HERO)
        if t > 0.3: S.add((2.4, 7.0, 2.4), _big, text="?!", s=0.6, col=(255,236,140))
        return S, summer_sky(T), 'sum'
    if si == 1:
        # close: my house on top of the bakery, me in its window, baker shocked
        S = mk((0.4, 5.4, lerp(9.6, 8.6, ease(p))), (0, 5.6, -3), t); town(S, t, skip=(2, 3))
        stacked(S, 0.0, -5.0, t, wob=1.0)
        kid(S, (1.9, 4.75+1.0, -4.7), t, 0.5, shadow=False, anim='flail', mood='shock', phase=0.3, **HERO)
        kid(S, (-3.8, 0, -1.0), t, 1.1, anim='flail', mood='shock', phase=0.8, **BAKER)
        S.add((-3.8, 3.05*1.1+0.1, -0.95), _fn(lambda d, x, y, U: (ell(d, x-0.5*U, y-0.9*U, x+0.5*U, y, (255,255,255), max(3, int(U*0.05))))), s=1.1)
        if t > 0.6: S.add((3.2, 11.6, -4.0), _big, text="WHAT?!", s=0.55+0.04*math.sin(t*12), col=(255,236,140))
        return S, summer_sky(T), 'sum'
    if si == 2:
        half = DUR[2]*0.52
        if t < half:
            q = t/half
            S = mk((lerp(-6.6, -5.8, q), 3.8, 9.6), (-6.0, 2.8, -2), t); town(S, t, lamps=False)
            pondhouse(S, -6.0, -5.5, t, WALLS[3], ROOFS[3])
            kid(S, (-3.4, 0, 1.6), t, 1.2, anim='point', mood='shock', phase=0.6, fx=-1, **NEIGH)
            S.add((-4.4, 6.0, 2.5), _tag, text="NEIGHBOR", s=1.0, col=(230,210,255))
            if t > 0.4: S.add((-8.6, 4.8, -4.0), _big, text="SPLASH!", s=0.45, col=(190,230,255))
        else:
            q = (t-half)/(DUR[2]-half)
            S = mk((lerp(5.6, 6.4, q), 5.6, 11.0), (6.0, 6.0, -3), t); town(S, t)
            treehouse(S, 6.0, -5.5, t, WALLS[1], ROOFS[1])
            kid(S, (6.6, 0, 1.0), t, 1.2, anim='flail', mood='shock', phase=0.2, **MAYOR)
            S.add((6.6, 3.05*1.2+0.12, 1.05), _tophat, s=1.2)
            S.add((6.6, 6.2, 2.5), _tag, text="MAYOR", s=1.0, col=(255,236,140))
        return S, summer_sky(T), 'sum'
    if si == 3:
        # night: my house (back on the ground) shaking, me at the window
        S = mk((lerp(0.6, 0.2, p), 3.4, lerp(10.0, 8.6, ease(p))), (0, 3.2, -4), t, night=True)
        S.ground(plaza_n, size=2.0, n=22); S.hills([(-100, (50,60,100), 20, 1), (-80, (40,50,90), 12, 2)])
        sh = (0.12+0.2*p)*math.sin(t*38)
        myhouse(S, x=sh, z=-5.0, night=True)
        S.glow((1.9+sh, 2.5, -4.9), 2.8, (255,200,110), 0.8); S.glow((-1.9+sh, 2.5, -4.9), 2.6, (255,200,110), 0.6)
        kid(S, (1.9+sh, 1.0, -4.95), t, 0.5, shadow=False, anim='flail' if t > 1.0 else 'idle', mood='shock' if t > 0.8 else 'calm', phase=0.3, **HERO)
        S.add((-3.6, 0, -1.0), _bush, s=1.1); S.add((4.6, 0, -1.6), _bush, s=1.0)
        if t > 0.7: S.add((0.0, 8.2, -4.0), _big, text="RUMBLE", s=0.5+0.03*math.sin(t*30), col=(255,236,140))
        return S, night_sky(T), 'night'
    if si == 4:
        # house lifting up, tiny silhouette with glowing eyes and claws underneath
        lift = 0.2+1.4*ease(min(1, t/(DUR[4]*0.6)))
        S = mk((0.2, 2.6, 8.0), (0.0, 2.4, -4), t, night=True)
        S.ground(plaza_n, size=2.0, n=22); S.hills([(-100, (50,60,100), 20, 1)])
        wob = 0.12*math.sin(t*9)
        myhouse(S, x=wob, y=lift, z=-5.0, night=True)
        S.glow((1.9+wob, 2.5+lift, -4.9), 2.6, (255,200,110), 0.7)
        kid(S, (1.9+wob, 1.0+lift, -4.95), t, 0.5, shadow=False, anim='flail', mood='shock', phase=0.3, **HERO)
        S.add((0.0, 0.0, -4.2), _crab, s=0.95, t=t, sil=True, claws='hold', walk=0.6)
        S.glow((0.0, 1.0, -4.2), 2.2, (255,236,150), 0.5)
        if t > 0.9: S.add((-2.8, 1.4, -3.6), _big, text="snip!", s=0.4, col=(255,236,140))
        if t > 1.6: S.add((2.8, 1.0, -3.6), _big, text="snip!", s=0.4, col=(255,200,170))
        return S, night_sky(T), 'night'
    if si == 5:
        # REVEAL: big cute crab close-up, no shell
        S = mk((lerp(-0.2, 0.2, p), 2.4, lerp(7.4, 6.6, ease(p))), (0.0, 2.2, 0), t, night=True)
        S.ground(plaza_n, size=2.0, n=22); S.hills([(-100, (50,60,100), 20, 1)])
        myhouse(S, x=-1.0, y=1.6, z=-6.5, night=True)
        S.shadow((0.0, 0, 0.0), 1.6)
        mood = 'happy' if t < DUR[5]*0.5 else 'shock'
        S.add((0.0, 0.0, 0.0), _crab, s=1.25, t=t, mood=mood, claws='wave')
        S.glow((0.0, 2.2, 0.0), 5.0, (255,220,200), 0.35)
        sparkle(S, (0.0, 3.6, 0.3), (t % 1.2)/1.2, col=(255,240,180))
        if t > DUR[5]*0.5: S.add((1.9, 1.3, 0.4), _big, text="no shell!", s=0.35, col=(255,200,210))
        return S, night_sky(T), 'night'
    if si == 6:
        # trying on houses: too big, wobbles... then sad
        S = mk((0.4, 3.0, 8.4), (0.2, 2.8, -1), t, night=True)
        S.ground(plaza_n, size=2.0, n=22); S.hills([(-100, (50,60,100), 20, 1)])
        sad = t > DUR[6]*0.55
        if not sad:
            wob = 0.5*math.sin(t*6)
            S.add((wob, 2.1, -0.75), _house, w=5.0, h=3.4, wall=WALLS[0], roof=ROOFS[0], warm=True)
            S.add((0.0, 0.0, -0.6), _crab, s=1.0, t=t, mood='shock', claws='up', walk=0.8)
            S.shadow((0.0, 0, -0.6), 2.4)
            S.add((0.0, 8.0, -1.0), _big, text="TOO BIG!", s=0.5, col=(255,236,140))
        else:
            S.add((-3.2, 0, -3.2), _house, w=5.0, h=3.4, wall=WALLS[0], roof=ROOFS[0], warm=True)
            S.add((3.2, 0, -3.2), _house, w=5.0, h=3.4, wall=WALLS[2], roof=ROOFS[2], warm=True)
            S.shadow((0.0, 0, 0.6), 1.1)
            S.add((0.0, 0.0, 0.6), _crab, s=1.2, t=t, mood='sad', claws='down')
        return S, night_sky(T), 'night'
    if si == 7:
        # I give him my old dollhouse: perfect fit
        S = mk((lerp(-0.3, 0.3, p), 2.6, lerp(7.4, 6.6, ease(p))), (0.2, 2.4, 0), t, night=True)
        S.ground(plaza_n, size=2.0, n=22); S.hills([(-100, (50,60,100), 20, 1)])
        myhouse(S, x=-2.0, z=-7.0, night=True)
        fit = t > DUR[7]*0.45
        if not fit:
            kid(S, (1.8, 0, 0.6), t, 1.05, anim='reach', mood='happy', phase=0.3, fx=-1, **HERO)
            S.add((0.35, 1.7, 0.75), _house, w=1.6, h=1.2, wall=(255,170,210), roof=(170,110,230), warm=True)
            S.add((-1.3, 0.0, 0.3), _crab, s=0.9, t=t, mood='shock', claws='up')
        else:
            kid(S, (2.0, 0, 0.6), t, 1.05, anim='cheer', mood='joy', phase=0.3, **HERO)
            S.add((-0.9, 1.05, -0.05), _house, w=1.9, h=1.4, wall=(255,170,210), roof=(170,110,230), warm=True)
            S.add((-0.9, 0.0, 0.3), _crab, s=1.0, t=t, mood='joy', claws='up')
            S.shadow((-0.9, 0, 0.3), 1.2)
            hearts(S, -0.9, 4.6, 0.4, t, 3, 0.9)
            S.add((0.4, 6.4, 0.6), _big, text="PERFECT!", s=0.42+0.03*math.sin(t*10), col=(255,236,140))
        return S, night_sky(T), 'night'
    if si == 8:
        # day: every house back in place, whole town party around the crab
        S = mk((lerp(-0.8, 0.8, p), 4.6, 11.0), (0, 3.6, -1.5), t); town(S, t)
        S.add((-5.0, 0, -8.0), _house, w=6, h=4.2, wall=MYWALL, roof=MYROOF, warm=False)
        S.add((5.0, 0, -8.0), _house, w=6, h=4.4, wall=(255,236,210), roof=(170,100,70), warm=False)
        S.add((5.0, 3.7, -7.7), _sign, text="BAKERY", s=1.0)
        pos = [(-4.6, 0.6), (-2.8, 2.4), (2.8, 2.2), (4.6, 0.4), (6.0, -1.8), (-6.0, -1.6)]
        for k, (px, pz) in enumerate(pos):
            kid(S, (px, 0, pz), t, 1.05, anim='cheer' if k % 2 == 0 else 'wave', mood='joy', phase=k*1.1, **TOWN[k])
        kid(S, (1.2, 0, 3.4), t, 1.0, anim='cheer', mood='joy', phase=0.3, **HERO)
        S.add((-0.9, 1.05, 1.15), _house, w=1.9, h=1.4, wall=(255,170,210), roof=(170,110,230), warm=False)
        S.add((-0.9, 0.0, 1.5), _crab, s=1.0, t=t, mood='joy', claws='up')
        rng = np.random.default_rng(4)
        for i in range(40):
            x = rng.uniform(-9, 9); z = rng.uniform(-4, 4); ph = rng.uniform(0, 10)
            S.add((x+0.3*math.sin(t*3+i), 10-((t*2.2+ph) % 10), z), _dot, size=0.12, col=CONF[i % 6])
        if t > 0.5: S.add((0.0, 9.6, -2.0), _big, text="PARTY!", s=0.6+0.03*math.sin(t*8), col=(255,236,140))
        return S, summer_sky(T), 'sum'
    if si == 9:
        # loop: my house up a tree, crab waving from the window, me laughing
        S = mk((lerp(0.4, 1.0, p), 6.0, lerp(11.6, 10.6, ease(p))), (0.4, 6.0, -3), t); town(S, t, skip=(2, 3))
        treehouse(S, -0.8, -5.5, t, MYWALL, MYROOF)
        S.add((-0.8+1.45, 7.0+1.45, -5.3), _crab, s=0.55, t=t, mood='joy', claws='wave')
        kid(S, (3.2, 0, 1.4), t, 1.15, anim='wave', mood='joy', phase=0.3, fx=-1, **HERO)
        if (t % 2.0) > 1.0: S.add((-0.8, 13.0, -5.0), _big, text="hi!", s=0.45, col=(255,236,140))
        return S, summer_sky(T), 'sum'
    # 10: question - kid + crab in dollhouse, town behind
    S = mk((0, 3.8, lerp(9.6, 8.8, ease(p))), (0.4, 3.6, -1.5), t); town(S, t)
    kid(S, (2.0, 0, 0.6), t, 1.1, anim='cheer', mood='joy', phase=0.3, **HERO)
    S.add((-1.2, 1.05, 0.25), _house, w=1.9, h=1.4, wall=(255,170,210), roof=(170,110,230), warm=False)
    S.add((-1.2, 0.0, 0.6), _crab, s=1.0, t=t, mood='joy', claws='wave')
    S.shadow((-1.2, 0, 0.6), 1.2)
    return S, summer_sky(T), 'sum'

def frame(si, t, p): return frame_generic(__import__(__name__), si, t, p)
def ending(img, t):
    chips(img, t, [("Candy house", (255,190,210)), ("Treehouse", (200,230,170)), ("Castle", (220,200,255)), ("Igloo", (180,220,255)),
                   ("Rocket ship", (255,220,140)), ("Pizza house", (255,200,160))])
TESTPTS = [(2, 0.8), (2, 1.4), (0, 0.0), (1, 2.2), (2, 0.8), (2, 2.8), (3, 0.6), (3, 2.2), (4, 0.4), (4, 2.2), (5, 0.6), (5, 2.4),
           (6, 0.6), (6, 2.6), (7, 0.6), (7, 2.6), (8, 1.5), (9, 1.6), (10, 2.4)]

def audio():
    A = Audio(__import__(__name__)); S_ = START; tot = A.total
    sc = [523.3, 587.3, 659.3, 784, 880, 1046.5]
    groove(A, 0, S_[3], sc, [65.4, 87.3, 98, 65.4], 116, [[0,-1,2,-1,4,-1,2,-1,3,-1,1,-1,2,-1,-1,-1]], v=0.09)
    thud(A, 0.2, 0.3)
    for j, f in enumerate((784, 988, 1175)): ding(A, S_[1]+0.4+j*0.12, f, 0.12)
    thud(A, S_[1]+0.3, 0.35)
    whoosh(A, S_[2]+0.3, 0.35); pop(A, S_[2]+0.5, 0.3)
    whoosh(A, S_[2]+DUR[2]*0.52, 0.35)
    tension(A, S_[3], S_[5]+0.1, 69.3, 0.12)
    for q in range(8): thud(A, S_[3]+0.6+q*0.28, 0.22)
    for q in range(4): pop(A, S_[4]+0.9+q*0.35, 0.25)
    for j, f in enumerate((784, 988, 1175, 1568)): ding(A, S_[5]+0.15+j*0.1, f, 0.16)
    thud(A, S_[6]+DUR[6]*0.5, 0.3)
    for i, f in enumerate((440, 415, 392, 370)): A.put(A.mus, pluck(f, 0.9, 0.08), S_[6]+DUR[6]*0.55+i*0.3)
    for j, f in enumerate((1046, 1318, 1568, 2093)): ding(A, S_[7]+DUR[7]*0.45+j*0.08, f, 0.16)
    groove(A, S_[8], tot, sc, [65.4, 87.3, 98, 65.4], 124,
           [[0,-1,2,-1,3,-1,4,-1,5,-1,4,-1,3,-1,2,-1], [3,-1,4,-1,5,-1,4,-1,3,-1,2,-1,0,-1,2,-1]], v=0.11)
    cheer(A, S_[8]+0.2, DUR[8]-0.4)
    for j, f in enumerate((1175, 1568, 1976)): ding(A, S_[10]+0.8+j*0.12, f, 0.16)
    finish_audio(A, f"{V3}/crab_mix.wav")

if __name__ == "__main__": main(__import__(__name__))
