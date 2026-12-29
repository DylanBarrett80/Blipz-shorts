import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'engine'))
from common3 import *
from common3 import _fn, _char, _tag, _dot, _star, _heart, _big
from bed_script import SCRIPT
NAME = 'bed'
CAPS = [l for l, _ in SCRIPT]
HOT = {"bed", "rolls", "away", "sleep.", "woke", "middle", "street!", "Grandma", "roof,", "mayor", "pond,", "dog", "tree!", "tiny", "paw",
       "prints", "MY", "snore!", "sleepy", "baby", "sloth!", "bedtime", "story.", "whole", "town", "reads", "home!", "YOUR", "story?"}
DUR = durations(NAME, 9, [3.2, 2.8, 4.0, 2.8, 2.8, 2.8, 3.0, 3.4, 3.2])
START = list(np.cumsum([0]+DUR[:-1]))
HERO = dict(shirt=(120,170,250), hat='beanie', hatcol=(90,110,220), hair=(120,70,40), pants=(120,170,250))
TOWN = [dict(shirt=(120,200,120), hat='beanie', hatcol=(240,110,130), hair=(235,200,90)),
        dict(shirt=(150,120,230), hat='cap', hatcol=(250,170,70), hair=(40,35,45)),
        dict(shirt=(240,110,130), hat=None, hair=(180,80,50))]
MAYOR = dict(shirt=(70,70,110), hat=None, hair=(200,200,210))
GRAN = dict(shirt=(200,110,170), hat=None, hair=(228,228,238), pants=(110,80,120))
MAIL = dict(shirt=(80,120,200), hat='cap', hatcol=(80,120,200), hair=(60,40,30))
WOOD = (176,112,70); ICE = (196,228,250); ICE2 = (210,236,252)

# ---------- props ----------
def draw_bedback(d, x, y, U, wood=WOOD, pillow=True):
    lw = max(3, int(U*0.06))
    rr(d, x-1.35*U, y-3.0*U, x+1.35*U, y-0.8*U, 0.5*U, wood, lw)
    for k in (-0.6, 0, 0.6): d.ellipse([x+k*U-0.12*U, y-2.65*U, x+k*U+0.12*U, y-2.41*U], fill=lit(wood, 1.3))
    if pillow: ell(d, x-0.95*U, y-2.05*U, x+0.95*U, y-1.4*U, (250,250,255), lw)
_bedback = _fn(draw_bedback)
def draw_bedfront(d, x, y, U, wood=WOOD, quilt=(250,120,120), roll=0.0, t=0.0):
    lw = max(3, int(U*0.06))
    for sg in (-1, 1):
        wx, wy, r = x+sg*1.05*U, y-0.2*U, 0.22*U
        ell(d, wx-r, wy-r, wx+r, wy+r, (60,56,80), lw)
        a = roll+sg
        d.line([wx-math.cos(a)*r*0.7, wy-math.sin(a)*r*0.7, wx+math.cos(a)*r*0.7, wy+math.sin(a)*r*0.7], fill=(160,160,190), width=max(2, lw//2))
    rr(d, x-1.45*U, y-0.85*U, x+1.45*U, y-0.3*U, 0.12*U, wood, lw, shade=False, gloss=False)
    top = []
    for k in range(9):
        q = k/8; top.append((x-1.55*U+3.1*U*q, y-1.38*U-0.06*U*math.sin(q*9+t*2)))
    poly(d, top+[(x+1.62*U, y-0.6*U), (x-1.62*U, y-0.6*U)], quilt, lw)
    for i in range(4):
        for j in range(2):
            if (i+j) % 2: d.rectangle([x-1.4*U+i*0.72*U, y-1.25*U+j*0.33*U, x-1.4*U+i*0.72*U+0.6*U, y-1.25*U+j*0.33*U+0.25*U], fill=lit(quilt, 1.18))
_bedfront = _fn(draw_bedfront)
def draw_dog(d, x, y, U, t=0.0, shock=False):
    lw = max(2, int(U*0.05)); c = (200,150,100)
    hx, hy = x, y-1.5*U
    ell(d, hx-0.6*U, hy-0.5*U, hx+0.6*U, hy+0.45*U, c, lw)
    ell(d, hx-0.75*U, hy-0.45*U, hx-0.4*U, hy+0.3*U, (150,100,70), lw); ell(d, hx+0.4*U, hy-0.45*U, hx+0.75*U, hy+0.3*U, (150,100,70), lw)
    for sg in (-1, 1):
        r = 0.09*U*(1.6 if shock else 1); d.ellipse([hx+sg*0.2*U-r, hy-0.12*U-r, hx+sg*0.2*U+r, hy-0.12*U+r], fill=K)
    d.ellipse([hx-0.12*U, hy+0.08*U, hx+0.12*U, hy+0.22*U], fill=K)
    if shock: d.ellipse([hx-0.08*U, hy+0.25*U, hx+0.08*U, hy+0.38*U], fill=(110,40,60))
_dog = _fn(draw_dog)
def draw_tophat(d, x, y, U):
    lw = max(2, int(U*0.05))
    rr(d, x-0.42*U, y-1.1*U, x+0.42*U, y-0.05*U, 0.06*U, (40,36,56), lw, shade=False, gloss=False)
    d.rectangle([x-0.42*U+lw, y-0.35*U, x+0.42*U-lw, y-0.2*U], fill=(220,70,80))
    ell(d, x-0.72*U, y-0.14*U, x+0.72*U, y+0.08*U, (40,36,56), lw)
_tophat = _fn(draw_tophat)
def draw_book(d, x, y, U, col=(230,70,80), opened=False):
    lw = max(2, int(U*0.06))
    if opened:
        poly(d, [(x, y-0.1*U), (x-0.85*U, y-0.3*U), (x-0.85*U, y-1.0*U), (x, y-0.8*U)], (252,250,240), lw)
        poly(d, [(x, y-0.1*U), (x+0.85*U, y-0.3*U), (x+0.85*U, y-1.0*U), (x, y-0.8*U)], (252,250,240), lw)
        for k in range(3):
            for sg in (-1, 1): d.line([x+sg*0.15*U, y-0.68*U+k*0.16*U, x+sg*0.7*U, y-0.82*U+k*0.16*U], fill=(170,170,190), width=max(2, lw//2))
        return
    rr(d, x-0.6*U, y-1.6*U, x+0.6*U, y, 0.08*U, col, lw, shade=False, gloss=False)
    d.rectangle([x-0.6*U+lw, y-1.6*U+lw, x-0.45*U, y-lw], fill=shd(col, 0.8))
    star4(d, x+0.05*U, y-1.05*U, 0.28*U, (255,230,120))
    d.text((x+0.05*U, y-0.45*U), "STORY", font=F(0.26*U), fill=(255,250,230), anchor="mm")
_book = _fn(draw_book)
FUR = (165,130,100); FACE = (238,220,190)
def draw_sloth(d, x, y, U, t=0.0, mood='happy', yawn=0.0, cap=True, book=False, arms='down', lie=False):
    lw = max(3, int(U*0.06)); y = y-math.sin(t*2.2)*0.04*U
    if lie:
        ell(d, x-1.1*U, y-0.9*U, x+1.1*U, y, FUR, lw)
        hx, hy = x-0.7*U, y-0.75*U
    else:
        ell(d, x-0.85*U, y-1.7*U, x+0.85*U, y, FUR, lw)
        ell(d, x-0.5*U, y-1.3*U, x+0.5*U, y-0.15*U, lit(FUR, 1.2), lw)
        hx, hy = x, y-2.15*U
    # arms
    if not lie:
        for sg in (-1, 1):
            if arms == 'up': a = -sg*0.5+math.sin(t*3+sg)*0.1; L = 1.25
            elif book: a = sg*1.15; L = 0.9
            else: a = sg*0.25; L = 1.1
            sx, sy = x+sg*0.7*U, y-1.35*U
            if arms == 'up': tx, ty = sx+sg*0.5*U, sy-1.1*U
            elif book: tx, ty = x+sg*0.3*U, y-1.0*U
            else: tx, ty = sx+sg*0.35*U, sy+0.95*U
            d.line([sx, sy, tx, ty], fill=OL, width=int(0.36*U)+2*lw); d.line([sx, sy, tx, ty], fill=FUR, width=int(0.36*U))
            for c in (-1, 0, 1): d.line([tx, ty, tx+c*0.12*U, ty+0.2*U*(1 if arms != 'up' else -1)], fill=(250,245,230), width=max(2, lw))
    # head
    ell(d, hx-0.9*U, hy-0.75*U, hx+0.9*U, hy+0.7*U, FUR, lw)
    d.ellipse([hx-0.72*U, hy-0.55*U, hx+0.72*U, hy+0.6*U], fill=FACE)
    for sg in (-1, 1):
        d.polygon([(hx+sg*0.12*U, hy-0.2*U), (hx+sg*0.62*U, hy-0.05*U), (hx+sg*0.6*U, hy+0.22*U), (hx+sg*0.12*U, hy+0.1*U)], fill=(110,80,60))
        ex, ey = hx+sg*0.36*U, hy+0.02*U; r = 0.12*U
        if mood == 'sleep' or yawn > 0.5: d.arc([ex-r, ey-r*0.6, ex+r, ey+r], 20, 160, fill=K, width=lw)
        elif mood == 'happy': d.arc([ex-r, ey-r*0.8, ex+r, ey+r], 200, 340, fill=(255,255,255), width=lw)
        else:
            rr_ = 0.15*U if mood == 'puppy' else r
            d.ellipse([ex-rr_, ey-rr_*1.2, ex+rr_, ey+rr_*1.2], fill=K)
            d.ellipse([ex-rr_*0.6, ey-rr_*0.9, ex, ey-rr_*0.2], fill=(255,255,255))
            if mood == 'puppy': d.ellipse([ex+rr_*0.1, ey+rr_*0.2, ex+rr_*0.45, ey+rr_*0.55], fill=(255,255,255))
        d.ellipse([ex+sg*0.1*U-0.13*U, ey+0.28*U, ex+sg*0.1*U+0.13*U, ey+0.4*U], fill=(250,160,160))
    ell(d, hx-0.16*U, hy+0.14*U, hx+0.16*U, hy+0.32*U, (70,50,45), max(2, lw//2))
    my = hy+0.42*U
    if yawn > 0.05: ell(d, hx-0.13*U, my, hx+0.13*U, my+0.3*U*yawn, (110,40,60), max(2, lw//2))
    elif mood in ('puppy',): d.arc([hx-0.12*U, my, hx+0.12*U, my+0.12*U], 200, 340, fill=K, width=lw)
    else: d.arc([hx-0.2*U, my-0.1*U, hx+0.2*U, my+0.12*U], 20, 160, fill=K, width=lw)
    if cap:
        poly(d, [(hx-0.78*U, hy-0.45*U), (hx+0.6*U, hy-0.75*U), (hx+1.35*U, hy-0.05*U+0.1*U*math.sin(t*2))], (110,140,240), lw)
        ell(d, hx+1.2*U, hy-0.2*U, hx+1.55*U, hy+0.15*U, (255,255,255), lw)
    if book and not lie: draw_book(d, x, y+0.25*U, U*0.75)
_sloth = _fn(draw_sloth)
def draw_paw(d, x, y, U):
    c = (176,190,226)
    d.ellipse([x-0.2*U, y-0.08*U, x+0.2*U, y+0.12*U], fill=c)
    for j in range(3): d.ellipse([x+(-0.16+j*0.16)*U-0.06*U, y-0.24*U, x+(-0.16+j*0.16)*U+0.06*U, y-0.12*U], fill=c)
_paw = _fn(draw_paw)
_snowh = _fn(draw_snowhouse); _pine = _fn(draw_snowpine); _speed = _fn(draw_speed); _tree = _fn(draw_sumtree)
_house = _fn(draw_snowhouse)

# ---------- helpers ----------
def street_ground(cx, cz, par): return (246,250,255) if par else (234,240,252)
def pond_ground(cx, cz, par):
    if (cx/8.5)**2+((cz+1.5)/5.0)**2 < 1: return ICE if par else ICE2
    return street_ground(cx, cz, par)
def street(S, t, gfn=street_ground, houses=True):
    S.hills([(-100, (214,228,250), 20, 1), (-80, (232,240,255), 12, 2)])
    S.ground(gfn, size=2.0 if gfn is street_ground else 1.0, n=24 if gfn is street_ground else 34)
    walls = [(250,190,190), (250,230,160), (170,210,250), (190,240,200), (230,190,250)]
    if houses:
        for i, x in enumerate((-14, -7, 0, 7, 14)): S.add((x, 0, -10), _snowh, wall=walls[i], warm=False)
        for x, z in ((-10.5, -5), (10.5, -5)): S.add((x, 0, z), _pine, s=0.9)
    else:
        for x, z in ((-9, -9), (-4, -11), (2, -11.5), (7, -10), (11, -7), (-12, -6)): S.add((x, 0, z), _pine, s=1.0)
def mk(cam, tgt, t): return Scene(cam, tgt, t, amb=(255,253,250), haze=(214,230,250), rain=0.0)
def bed(S, pos, t, s=1.0, who=None, quilt=(250,120,120), roll=0.0, shadow=True, **kw):
    x, y, z = pos
    if shadow and y < 0.5: S.shadow((x, 0, z), 1.5*s, 0.5)
    S.add((x, y, z-0.3*s), _bedback, s=s)
    if who == 'dog': S.add((x, y+0.15*s, z), _dog, s=s, t=t, shock=kw.get('mood') == 'shock')
    elif who == 'sloth': S.add((x, y+1.05*s, z+0.4*s), _sloth, s=0.6*s, t=t, mood='sleep', lie=True)
    elif who is not None:
        S.add((x, y+0.2*s, z), _char, s=s, t=t, **{'pants': (60,66,96), **who, **kw})
        if who is MAYOR: S.add((x, y+(0.2+3.05)*s, z+0.02), _tophat, s=s)
    S.add((x, y, z+0.3*s), _bedfront, s=s, quilt=quilt, roll=roll, t=t)
def zzz(S, pos, t, n=3, s=0.35):
    for k in range(n):
        q = (t*0.6+k/n) % 1.0
        S.add((pos[0]+q*1.2+0.2*math.sin(t*3+k), pos[1]+q*2.0, pos[2]), _big, text="Z", s=s*(0.6+q), col=(200,220,255))

_SEG = []
def segs():
    if not _SEG:
        w, tm = word_times(sys.modules[__name__], 2); _SEG.extend([0.0, tm[6]-0.08, tm[11]-0.08, DUR[2]])
    return _SEG
def seginfo(t):
    b = segs(); seg = 2 if t >= b[2] else (1 if t >= b[1] else 0)
    return seg, t-b[seg], b[seg+1]-b[seg]
def build(si, t, p):
    T = START[si]+t
    if si == 0:
        bx = lerp(-1.2, 1.8, p)
        S = mk((bx*0.6-0.3, 3.2, 6.6), (bx*0.6, 2.6, -1), t); street(S, t)
        S.add((bx-2.0, 0.6, 0.3), _speed, s=1.3, fx=1)
        for k in range(5): S.add((bx-1.6-k*0.5, 0.25+0.2*math.sin(t*12+k), 0.4), _dot, size=0.14-k*0.02, col=(255,255,255))
        bed(S, (bx, 0.08*abs(math.sin(t*14)), 0.2), t, 1.3, who=HERO, quilt=(250,120,120), roll=t*20, anim='flail', mood='shock', phase=0.3)
        kid(S, (bx+4.6-p*2.4, 0, -3.0), t, 0.95, anim='flail', mood='shock', phase=1.2, fx=-1, **TOWN[0])
        S.add((bx-0.2, 5.9, 0), _big, text="WHOA!", s=0.62, col=(255,236,140))
        return S, summer_sky(T), 'sum'
    if si == 1:
        S = mk((lerp(0.3, -0.2, p), 3.0, lerp(7.4, 6.6, ease(p))), (0, 2.6, -1), t); street(S, t)
        bed(S, (0, 0, 0), t, 1.1, who=HERO, anim='idle' if t < 0.8 else 'flail', mood='happy' if t < 0.6 else 'shock', phase=0.3)
        mx = lerp(-4.5, -2.4, min(1, t/1.4))
        kid(S, (mx, 0, -1.2), t, 1.0, anim='walk' if t < 1.4 else 'point', mood='shock' if t > 1.0 else 'happy', phase=0.8, fx=1, **MAIL)
        kid(S, (3.0, 0, -2.2), t, 0.95, anim='point', mood='shock', phase=1.6, fx=-1, **TOWN[1])
        if t > 0.8: S.add((0, 6.2, 0), _big, text="HUH?!", s=0.62, col=(255,236,140))
        return S, summer_sky(T), 'sum'
    if si == 2:
        seg, tt, n = seginfo(t)
        if seg == 0:
            S = mk((lerp(-0.4, 0.0, tt/n), 7.4, 5.6), (0, 6.8, -3), t); street(S, t)
            S.add((0, 0, -3.0), _house, s=1.0, wall=(250,200,170), warm=False)
            bed(S, (0, 6.4, -2.9), t, 0.85, who=GRAN, shadow=False, quilt=(170,140,240), anim='flail', mood='shock', phase=0.5)
            lab = "GRANDMA!"
        elif seg == 1:
            S = mk((lerp(0.4, -0.2, tt/n), 3.0, 6.4), (0, 2.6, -1.5), t); street(S, t, pond_ground, houses=False)
            bed(S, (math.sin(tt*2)*0.4, 0, -1.5), t, 1.05, who=MAYOR, quilt=(120,200,150), anim='flail', mood='shock', phase=1.0)
            lab = "MAYOR!"
        else:
            S = mk((lerp(-0.3, 0.3, tt/n), 5.6, 5.4), (0, 5.4, -3), t); street(S, t)
            S.add((0, 0, -3.3), _tree, s=1.5, col=(110,180,120))
            for k in range(5): S.add((-1.6+k*0.8, 7.9-abs(k-2)*0.35, -3.2), _dot, size=0.35, col=(250,252,255))
            bed(S, (0, 4.2, -3.0), t, 0.8, who='dog', shadow=False, quilt=(250,200,90), mood='shock')
            lab = "THE DOG!"
        S.labels = lab
        return S, summer_sky(T), 'sum'
    if si == 3:
        S = mk((0.4, 3.6, lerp(6.4, 5.8, ease(p))), (0.2, 1.0, -0.5), t); street(S, t)
        bed(S, (0, 0, -1.0), t, 1.0, quilt=(250,120,120))
        npaw = int(min(1, t/1.6)*18)
        for k in range(npaw):
            a = k/18*2*math.pi*1.0
            S.add((math.cos(a)*2.3, 0.02, -1.0+math.sin(a)*1.5), _paw, s=1.4)
        kid(S, (2.4, 0, 1.0), t, 1.0, anim='point', mood='focus' if t < 1.6 else 'shock', phase=0.3, fx=-1, **HERO)
        if t > 1.2: S.add((-0.2, 4.4, -1), _big, text="PAW PRINTS?", s=0.45, col=(255,236,140))
        return S, summer_sky(T), 'sum'
    if si == 4:
        S = mk((0.2, 2.4, lerp(6.0, 5.0, ease(p))), (0, 1.4, -1), t); street(S, t)
        rock = math.sin(t*14)*0.06 if t > 0.5 else 0
        bed(S, (rock, abs(rock)*0.8, -1.0), t, 1.0, quilt=(250,120,120))
        if t > 0.5: zzz(S, (0.6, 0.4, -0.85), t-0.5, n=3, s=0.4)
        kid(S, (-1.7, 0, 0.4), t, 1.0, anim='flail' if t > 0.7 else 'idle', mood='scared' if t > 0.6 else 'happy', phase=0.3, fx=1, **HERO)
        if t > 0.6: S.add((0.6, 4.4, -1), _big, text="SNORE!", s=0.5, col=(255,236,140))
        return S, summer_sky(T), 'sum'
    if si == 5:
        op = ease(min(1, max(0, (t-0.2)/0.6)))
        S = mk((0.0, lerp(2.4, 2.0, ease(p)), lerp(5.6, 3.6, ease(p))), (0, 1.6, -1.6), t); street(S, t)
        bed(S, (0, 0, -2.4), t, 1.0, quilt=(250,120,120))
        S.shadow((0, 0, -1.0), 0.9*op+0.1)
        S.add((0, 0, -1.0), _sloth, s=0.2+0.72*op, t=t, mood='calm' if t < 1.0 else 'happy', yawn=max(0, math.sin(min(math.pi, max(0, t-0.9)*2.6))), cap=True)
        if 0.2 < t < 1.5: sparkle(S, (0, 1.2, -0.8), (t-0.2)*1.1, col=(255,240,190))
        return S, summer_sky(T), 'sum'
    if si == 6:
        S = mk((0.0, 2.0, lerp(3.8, 3.4, ease(p))), (0, 1.7, -1.0), t); street(S, t)
        bed(S, (0, 0, -2.4), t, 1.0, quilt=(250,120,120))
        S.shadow((0, 0, -1.0), 1.0)
        S.add((0, 0, -1.0), _sloth, s=0.92, t=t, mood='puppy', book=True)
        if t > 0.8: hearts(S, 0, 3.4, -1.2, t, 3, spread=0.9)
        return S, summer_sky(T), 'sum'
    if si == 7:
        S = mk((lerp(-0.4, 0.4, p), 4.0, 8.4), (0, 2.4, -2), t); street(S, t)
        beds = [(-4.6, -2.6, GRAN, (170,140,240)), (-2.4, -3.6, TOWN[0], (120,200,240)), (2.4, -3.6, 'dog', (250,200,90)), (4.6, -2.6, TOWN[2], (250,170,90))]
        for k, (x0, z0, who, q) in enumerate(beds):
            bed(S, (x0, 0, z0), t, 0.85, who=who, quilt=q, anim='cheer' if who != 'dog' else None, mood='joy', phase=k) if who != 'dog' else bed(S, (x0, 0, z0), t, 0.85, who='dog', quilt=q)
        kid(S, (-1.6, 0, 0.6), t, 1.0, anim='idle', mood='happy', phase=0.5, **MAYOR); S.add((-1.6, 3.05, 0.61), _tophat, s=1.0)
        S.add((-0.9, 1.15, 0.7), _book, s=0.9, opened=True)
        bed(S, (1.4, 0, 0.6), t, 1.0, who=HERO, quilt=(250,120,120), anim='idle', mood='happy', phase=0.3)
        S.add((1.4, 1.15, 1.05), _sloth, s=0.62, t=t, mood='sleep', lie=True)
        zzz(S, (1.0, 2.0, 0.6), t, n=3, s=0.32)
        if t > 0.5: hearts(S, 0, 5.4, -2, t, 4)
        if t > 0.3: S.add((-2.2, 7.6, -2), _big, text="STORY TIME!", s=0.5, col=(255,236,140))
        return S, summer_sky(T), 'sum'
    S = mk((0, 3.0, lerp(7.0, 6.4, ease(p))), (0.2, 2.8, -1), t); street(S, t)
    bed(S, (0, 0, 0), t, 1.15, who=HERO, quilt=(250,120,120), anim='cheer', mood='joy', phase=0.3)
    S.add((1.1, 1.3, 0.55), _sloth, s=0.55, t=t, mood='sleep', lie=True)
    zzz(S, (0.9, 2.1, 0.1), t, n=3, s=0.3)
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
    chips(img, t, [("Three Little Pigs", (255,180,200)), ("Goldilocks", (255,230,140)), ("Dinosaurs", (180,230,160)), ("Dragons", (210,190,255)), ("Superheroes", (170,220,255)), ("Princesses", (255,200,160))])
TESTPTS = [(0, 0.0), (0, 1.6), (1, 0.3), (1, 1.6), (2, 0.6), (2, 2.0), (2, 3.4), (3, 0.6), (3, 2.0), (4, 0.4), (4, 1.6), (5, 0.3), (5, 1.0), (5, 2.2), (6, 1.4), (7, 0.8), (7, 2.6), (8, 0.3), (8, 2.6)]

def audio():
    A = Audio(__import__(__name__)); S_ = START; tot = A.total
    sc = [523.3, 587.3, 659.3, 784, 880, 1046.5]
    groove(A, 0, S_[3], sc, [65.4, 87.3, 98, 65.4], 120, [[0,-1,2,-1,4,-1,2,-1,3,-1,1,-1,2,-1,-1,-1]], v=0.09)
    k_ = ar(DUR[0]); A.put(A.sfx, lp(A.rng.standard_normal(len(k_)), 400)*0.2*(0.7+0.3*np.sin(k_*40)), 0)
    whoosh(A, 0.2, 0.5); whoosh(A, 1.6, 0.4)
    pop(A, S_[1]+0.8, 0.45)
    for k in range(3): pop(A, S_[2]+segs()[k]+0.2, 0.4); whoosh(A, S_[2]+segs()[k], 0.35)
    for j in range(8): ding(A, S_[3]+0.1+j*0.2, 1318.5 if j % 2 else 1568, 0.04)
    tension(A, S_[3], S_[5]+0.2, 69.3, 0.12)
    for j in range(3):
        k_ = ar(0.7); A.put(A.sfx, lp(A.rng.standard_normal(len(k_)), 220)*np.sin(np.pi*k_/0.7)**2*0.5, S_[4]+0.5+j*0.8)
    pop(A, S_[5]+0.2, 0.5)
    for j, f in enumerate((1568, 1975.5, 2349.3, 3136)): ding(A, S_[5]+0.25+j*0.08, f, 0.13)
    for i, f in enumerate((440, 415, 392, 370)): A.put(A.mus, pluck(f, 0.9, 0.08), S_[6]+0.2+i*0.4)
    groove(A, S_[7], tot, sc, [65.4, 87.3, 98, 65.4], 124,
           [[0,-1,2,-1,3,-1,4,-1,5,-1,4,-1,3,-1,2,-1], [3,-1,4,-1,5,-1,4,-1,3,-1,2,-1,0,-1,2,-1]], v=0.11)
    cheer(A, S_[7]+0.3, DUR[7]-0.4)
    for j, f in enumerate((1175, 1568, 1976)): ding(A, S_[8]+0.5+j*0.12, f, 0.16)
    finish_audio(A, f"{V3}/bed_mix.wav")

if __name__ == "__main__": main(__import__(__name__))
