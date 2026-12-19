import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'engine'))
from common3 import *
from common3 import _fn, _char, _tag, _dot, _star, _heart, _big
from pancake_script import SCRIPT
NAME = 'pancake'
CAPS = [l for l, _ in SCRIPT]
HOT = {"bites", "pancakes", "night.", "birthday", "stack!", "hid", "table", "flashlight.", "midnight,", "silver.", "floated", "mouth!",
       "moon!", "tiny,", "hungry", "thin.", "round", "biggest", "stack", "ever.", "glowed", "round!", "full,", "tiny", "bite.", "topping?"}
DUR = durations(NAME, 11, [3.4, 2.8, 2.8, 2.8, 3.0, 3.0, 3.6, 2.8, 3.0, 3.6, 3.4])
START = list(np.cumsum([0]+DUR[:-1]))
HERO = dict(shirt=(245,120,170), hat=None, hair=(110,60,35))
MOONC = (255,232,140)

# ---------- masked drawing (for bites and the crescent) ----------
def masked(d, box, paint, cuts, lw):
    x0, y0, x1, y1 = [int(v) for v in box]; w, h = max(2, x1-x0), max(2, y1-y0)
    L = Image.new('RGBA', (w, h), (0,0,0,0)); paint(ImageDraw.Draw(L), -x0, -y0)
    if cuts:
        ring = Image.new('L', (w, h), 0); rd = ImageDraw.Draw(ring)
        cut = Image.new('L', (w, h), 0); cd = ImageDraw.Draw(cut)
        for cx, cy, r in cuts:
            rd.ellipse([cx-x0-r-lw, cy-y0-r-lw, cx-x0+r+lw, cy-y0+r+lw], fill=255)
            cd.ellipse([cx-x0-r, cy-y0-r, cx-x0+r, cy-y0+r], fill=255)
        L.paste(OL+(255,), (0, 0, w, h), ImageChops.multiply(L.getchannel('A'), ring))
        L.putalpha(ImageChops.subtract(L.getchannel('A'), cut))
    d._image.paste(L, (x0, y0), L)

# ---------- props ----------
def draw_stack(d, x, y, U, n=4, bite=1.0, syrup=True, candle=False, t=0.0, crumbs=False):
    lw = max(3, int(U*0.05)); top = y-0.15*U-n*0.34*U
    def paint(q, ox, oy):
        X, Y = x+ox, y+oy
        q.ellipse([X-1.45*U, Y-0.28*U, X+1.45*U, Y+0.28*U], fill=OL); q.ellipse([X-1.45*U+lw, Y-0.28*U+lw, X+1.45*U-lw, Y+0.28*U-lw], fill=(250,250,255))
        q.ellipse([X-1.0*U, Y-0.16*U, X+1.0*U, Y+0.12*U], fill=(222,226,240))
        for k in range(n):
            py = Y-0.12*U-k*0.34*U; j = 0.06*U*math.sin(k*2.1)
            q.rounded_rectangle([X-1.08*U+j, py-0.36*U, X+1.08*U+j, py], radius=0.16*U, fill=(214,146,62), outline=OL, width=lw)
            q.rounded_rectangle([X-0.98*U+j, py-0.33*U, X+0.98*U+j, py-0.2*U], radius=0.07*U, fill=(246,196,110))
        if n and syrup:
            T = Y-0.12*U-(n-1)*0.34*U-0.36*U
            q.ellipse([X-0.9*U, T-0.12*U, X+0.7*U, T+0.16*U], fill=(150,78,30))
            for dx, L_ in ((-0.75, 0.5), (-0.2, 0.75), (0.45, 0.4)): q.rounded_rectangle([X+dx*U-0.08*U, T, X+dx*U+0.08*U, T+L_*U], radius=0.08*U, fill=(150,78,30))
            if not candle: q.rounded_rectangle([X-0.45*U, T-0.3*U, X+0.05*U, T-0.02*U], radius=0.05*U, fill=(255,236,120), outline=OL, width=max(2, lw-1))
    tcut = top-0.0*U
    cuts = [] if bite <= 0 else [(x+1.0*U, tcut+0.22*U*bite, 0.42*U*bite), (x+1.12*U, tcut+0.7*U*bite, 0.36*U*bite), (x+0.62*U, tcut+0.02*U, 0.33*U*bite)]
    masked(d, (x-1.6*U, top-1.6*U, x+1.6*U, y+0.4*U), paint, cuts, lw)
    if candle and n:
        T = top-0.02*U; cx = x-0.35*U
        rr(d, cx-0.12*U, T-0.95*U, cx+0.12*U, T, 0.05*U, (120,200,255), lw, shade=False, gloss=False)
        for k in range(3): d.line([cx-0.12*U, T-0.2*U-k*0.28*U, cx+0.12*U, T-0.35*U-k*0.28*U], fill=(255,255,255), width=max(2, lw))
        fl = 1+0.15*math.sin(t*20)
        d.ellipse([cx-0.14*U, T-1.35*U*fl, cx+0.14*U, T-0.95*U], fill=(255,190,60), outline=OL); d.ellipse([cx-0.06*U, T-1.18*U, cx+0.06*U, T-1.0*U], fill=(255,250,200))
    if crumbs and bite > 0:
        rng = np.random.default_rng(int(t*8))
        for k in range(6):
            a = rng.uniform(-1.2, 1.2); r = rng.uniform(0.6, 1.4)*U
            d.ellipse([x+1.0*U+math.cos(a)*r-0.07*U, top+math.sin(a)*r-0.07*U, x+1.0*U+math.cos(a)*r+0.07*U, top+math.sin(a)*r+0.07*U], fill=(230,170,80), outline=OL)

def draw_moon(d, x, y, U, full=0.5, mood='happy', mouth=0.0, t=0.0, mystery=False, tear=False):
    lw = max(3, int(U*0.06)); R = 1.0*U; y = y+math.sin(t*2.2)*0.08*U
    o = 2*R*max(0.18, min(1.0, full)); col = (244,246,255) if mystery else MOONC
    def paint(q, ox, oy):
        X, Y = x+ox, y+oy
        q.ellipse([X-R-lw, Y-R-lw, X+R+lw, Y+R+lw], fill=OL); q.ellipse([X-R, Y-R, X+R, Y+R], fill=col)
        if not mystery:
            for cx_, cy_, r_ in ((0.45, -0.45, 0.16), (0.62, 0.35, 0.12), (-0.3, 0.55, 0.14), (-0.5, -0.2, 0.1)):
                q.ellipse([X+cx_*R-r_*R, Y+cy_*R-r_*R, X+cx_*R+r_*R, Y+cy_*R+r_*R], fill=(240,206,110))
    cuts = [] if o >= 2*R-1 else [(x-o, y, R)]
    masked(d, (x-R-2*lw, y-R-2*lw, x+R+2*lw, y+R+2*lw), paint, cuts, lw)
    fx = x+R-o/2; sc = max(0.55, min(1.0, o/R)); ey = y-0.22*R
    if mystery:
        if mouth > 0:
            mh = 0.5*R*mouth
            d.ellipse([fx-0.32*R*sc, y+0.05*R, fx+0.32*R*sc, y+0.05*R+mh], fill=(60,30,70), outline=OL, width=lw)
            for k in (-1, 1): d.polygon([(fx+k*0.15*R*sc-0.07*R, y+0.08*R), (fx+k*0.15*R*sc+0.07*R, y+0.08*R), (fx+k*0.15*R*sc, y+0.2*R)], fill=(255,255,255))
        for sg in (-1, 1): d.ellipse([fx+sg*0.22*R*sc-0.09*R, ey-0.05*R, fx+sg*0.22*R*sc+0.09*R, ey+0.05*R], fill=(120,120,170))
        return
    for sg in (-1, 1):
        ex = fx+sg*0.24*R*sc; r = 0.13*R
        if mood == 'happy' or (mood == 'wink' and sg < 0):
            d.arc([ex-r, ey-r*0.8, ex+r, ey+r], 200, 340, fill=K, width=lw+1)
        else:
            d.ellipse([ex-r, ey-r*1.2, ex+r, ey+r*1.2], fill=K); d.ellipse([ex-r*0.55, ey-r*0.8, ex-r*0.05, ey-r*0.3], fill=(255,255,255))
            if mood == 'sad': d.line([ex-r*1.1, ey-r*1.6-sg*0.04*R, ex+r*1.1, ey-r*1.6+sg*0.04*R], fill=K, width=lw)
        d.ellipse([ex+sg*0.08*R-0.1*R, ey+0.2*R, ex+sg*0.08*R+0.1*R, ey+0.32*R], fill=(250,150,170))
    my = y+0.12*R
    if mouth > 0.05:
        mh = 0.36*R*mouth; d.ellipse([fx-0.16*R, my-0.02*R, fx+0.16*R, my+mh], fill=(110,40,60), outline=OL, width=max(2, lw-1))
    elif mood == 'sad': d.arc([fx-0.15*R, my+0.02*R, fx+0.15*R, my+0.22*R], 200, 340, fill=K, width=lw)
    else: d.chord([fx-0.18*R, my-0.06*R, fx+0.18*R, my+0.2*R], 0, 180, fill=(110,40,60), outline=OL)
    if tear:
        q = (t*1.1) % 1; ex = fx+0.24*R*sc
        d.ellipse([ex-0.06*R, ey+0.2*R+q*0.6*R, ex+0.06*R, ey+0.36*R+q*0.6*R], fill=(130,205,255))

def draw_table(d, x, y, U):
    lw = max(3, int(U*0.05)); tc = (190,120,80)
    for sg in (-1, 1): rr(d, x+sg*1.9*U-0.16*U, y-2.4*U, x+sg*1.9*U+0.16*U, y, 0.05*U, shd(tc, 0.8), lw, shade=False, gloss=False)
    rr(d, x-2.5*U, y-2.62*U, x+2.5*U, y-2.3*U, 0.06*U, tc, lw, shade=False, gloss=False)
    for k in range(10):
        c = (230,70,80) if k % 2 == 0 else (255,250,245)
        d.rectangle([x-2.45*U+k*0.49*U, y-2.6*U, x-2.45*U+(k+1)*0.49*U, y-2.45*U], fill=c)

def draw_stove(d, x, y, U, t=0.0, flip=0.0):
    lw = max(3, int(U*0.05))
    rr(d, x-1.5*U, y-3.0*U, x+1.5*U, y, 0.1*U, (236,236,244), lw, shade=True, gloss=False)
    rr(d, x-1.2*U, y-2.2*U, x+1.2*U, y-0.4*U, 0.1*U, (70,70,90), lw, shade=False, gloss=False)
    d.rectangle([x-1.0*U, y-2.0*U, x+1.0*U, y-0.6*U], fill=(255,150,60) if flip >= 0 else (90,90,110))
    for k in range(3): d.ellipse([x-0.9*U+k*0.9*U-0.12*U, y-2.75*U, x-0.9*U+k*0.9*U+0.12*U, y-2.5*U], fill=(60,60,80))
    py = y-3.1*U
    d.line([x+0.9*U, py-0.05*U, x+2.1*U, py-0.25*U], fill=OL, width=lw+6); d.line([x+0.9*U, py-0.05*U, x+2.1*U, py-0.25*U], fill=(60,60,70), width=lw+2)
    d.ellipse([x-1.0*U, py-0.25*U, x+1.0*U, py+0.2*U], fill=(50,50,60), outline=OL, width=lw)
    if flip >= 0:
        h = math.sin(math.pi*flip)*2.0*U; sq = abs(math.cos(math.pi*flip*2))
        d.ellipse([x-0.7*U, py-0.15*U-h-0.2*U*sq, x+0.7*U, py-0.05*U-h+0.2*U*sq], fill=(226,160,70), outline=OL, width=lw)
        for k in range(3):
            q = (t*0.8+k*0.33) % 1
            d.ellipse([x-0.6*U+k*0.6*U-0.15*U*(1+q), py-0.6*U-q*2.0*U, x-0.6*U+k*0.6*U+0.15*U*(1+q), py-0.4*U-q*2.0*U], outline=(250,250,255), width=max(2, lw-1))

def draw_kitchen(d, x, y, U, night=False, win=0.0, t=0.0):
    lw = max(3, int(U*0.06)); wall = (255,226,170) if not night else (74,82,128)
    d.rectangle([x-16*U, y-14*U, x+16*U, y], fill=wall)
    for i in range(16):
        for j in range(3):
            c = (170,220,230) if (i+j) % 2 else (240,250,250)
            if night: c = shd(c, 0.5)
            d.rectangle([x-12*U+i*0.6*U, y-5.0*U+j*0.6*U, x-12*U+(i+1)*0.6*U, y-5.0*U+(j+1)*0.6*U], fill=c)
    cab = (120,190,150) if not night else (60,96,96)
    rr(d, x-12.2*U, y-3.2*U, x-2.6*U, y, 0.1*U, cab, lw, shade=False, gloss=False)
    rr(d, x-12.4*U, y-3.5*U, x-2.4*U, y-3.1*U, 0.05*U, (240,236,228) if not night else (130,130,150), lw, shade=False, gloss=False)
    for k in range(4):
        rr(d, x-12.2*U+k*2.4*U, y-11.0*U, x-10.0*U+k*2.4*U, y-8.0*U, 0.1*U, cab, lw, shade=False, gloss=False)
        d.ellipse([x-10.6*U+k*2.4*U, y-8.8*U, x-10.3*U+k*2.4*U, y-8.5*U], fill=(250,210,80))
    wx, wy = x+3.5*U, y-8.0*U
    sky = lerpc((170,215,255), (30,36,90), 1.0 if night else 0.0); sky = lerpc(sky, (235,240,255), win)
    rr(d, wx-2.4*U, wy-2.6*U, wx+2.4*U, wy+2.6*U, 0.12*U, sky, lw, shade=False, gloss=False)
    if night:
        rng = np.random.default_rng(3)
        for k in range(10):
            sx, sy = wx+rng.uniform(-2.0, 2.0)*U, wy+rng.uniform(-2.2, 2.2)*U
            star4(d, sx, sy, 0.12*U*(0.7+0.3*math.sin(t*3+k)), (255,250,210))
    else:
        d.ellipse([wx-2.0*U, wy+0.6*U, wx+0.4*U, wy+1.6*U], fill=(255,255,255)); d.ellipse([wx-1.2*U, wy+0.2*U, wx+0.2*U, wy+1.3*U], fill=(255,255,255))
    d.line([wx, wy-2.6*U, wx, wy+2.6*U], fill=OL, width=lw); d.line([wx-2.4*U, wy, wx+2.4*U, wy], fill=OL, width=lw)
    rr(d, wx-2.7*U, wy+2.6*U, wx+2.7*U, wy+2.95*U, 0.05*U, (250,250,250) if not night else (150,150,170), lw, shade=False, gloss=False)
    fr = (236,240,250) if not night else (120,126,160)
    rr(d, x+8.0*U, y-8.0*U, x+11.4*U, y, 0.25*U, fr, lw, shade=True, gloss=False)
    d.line([x+8.0*U, y-5.2*U, x+11.4*U, y-5.2*U], fill=OL, width=lw); d.line([x+8.5*U, y-6.8*U, x+8.5*U, y-5.8*U], fill=OL, width=lw+2)
    for k, c in enumerate(((250,110,110), (110,180,250), (250,210,80))): d.ellipse([x+9.4*U+k*0.6*U, y-7.4*U+k*0.4*U, x+9.8*U+k*0.6*U, y-7.0*U+k*0.4*U], fill=c if not night else shd(c, 0.5), outline=OL)
    cx, cy = x-1.0*U, y-10.5*U
    ell(d, cx-0.8*U, cy-0.8*U, cx+0.8*U, cy+0.8*U, (252,246,228) if not night else (170,170,180), lw)
    d.line([cx, cy, cx, cy-0.6*U], fill=OL, width=lw); d.line([cx, cy, cx, cy-0.45*U] if night else [cx, cy, cx+0.4*U, cy], fill=OL, width=lw)
_stack = _fn(draw_stack); _moon = _fn(draw_moon); _table = _fn(draw_table); _stove = _fn(draw_stove); _kit = _fn(draw_kitchen)

def room(S, night=False, win=0.0, t=0.0):
    S.ground(lambda cx, cz, par: ((236,214,180) if par else (222,198,164)) if not night else ((84,80,116) if par else (76,72,106)), size=2.0, n=10)
    S.add((0, 0, -6), _kit, night=night, win=win, t=t)
def mk(cam, tgt, t, night=False):
    if night: return Scene(cam, tgt, t, amb=(176,180,236), haze=(40,40,80), rain=0.0)
    return Scene(cam, tgt, t, amb=(255,250,240), haze=(250,236,210), rain=0.0)
BG = gradient((255,226,170), (240,210,160)); BGN = gradient((30,30,70), (60,60,100))
WIN = (3.5, 8.0, -5.9)

def build(si, t, p):
    if si == 0:
        S = mk((lerp(-0.4, 0.4, p), 3.4, lerp(7.4, 6.6, ease(p))), (0, 3.3, -1), t); room(S)
        kid(S, (-1.3, 0, -0.9), t, 1.3, anim='flail' if t > 0.5 else 'point', mood='shock', phase=0.3, **HERO)
        S.add((0.6, 0, 0.6), _table, s=1.0)
        S.add((1.2, 2.55, 0.75), _stack, s=1.15, n=4, bite=1.0, t=t)
        S.add((1.6, 6.4, 0.4), _big, text="?!", s=0.7, col=(255,236,140))
        return S, BG, 'sum'
    if si == 1:
        S = mk((0.0, 3.4, lerp(6.0, 5.4, ease(p))), (0.0, 3.4, 0), t); room(S)
        kid(S, (-1.4, 0, -1.4), t, 1.25, anim='flail', mood='shock', phase=0.3, **HERO)
        S.add((0.3, 0, 0.2), _table, s=1.0)
        S.add((0.6, 2.55, 0.45), _stack, s=1.2, n=5, bite=1.25, candle=True, t=t)
        S.add((-0.9, 6.1, -0.5), _big, text="HEY!", s=0.55, col=(255,150,150))
        return S, BG, 'sum'
    if si in (2, 3, 4):
        win = 0.0 if si == 2 else (ease(min(1, t/1.2)) if si == 3 else 1.0)
        if si == 2: S = mk((lerp(-0.7, -0.2, p), 2.4, lerp(6.6, 6.0, ease(p))), (0, 2.0, -1), t, night=True)
        else: S = mk((lerp(0.4, 0.8, p), 3.6, 9.4), (1.2, 4.2, -2.5), t, night=True)
        room(S, night=True, win=win, t=t)
        S.add((0, 0, 0.3), _table, s=1.0)
        mood = 'focus' if si == 2 else 'shock'
        kid(S, (0, 0, 0.0), t, 0.58, anim='reach', mood=mood, phase=0.3, look=1, **HERO)
        S.add((0.2, 2.55, 0.4), _stack, s=1.0, n=4, bite=0.0, t=t)
        S.glow((0.9, 1.2, 0.2), 1.0, (255,240,180), 0.8)
        S.beam = ((0.9, 1.2, 0.2), -0.6, 0.6)
        if win > 0: S.glow(WIN, 4.0+2*win, (230,236,255), 0.9*win)
        if si == 4:
            r = ease(min(1, t/1.6))
            mp = (lerp(WIN[0], 0.9, r), lerp(WIN[1], 4.6, r), lerp(WIN[2], 0.2, r))
            S.add(mp, _moon, s=lerp(0.6, 1.1, r), full=0.45, mystery=True, mouth=ease(min(1, max(0, (t-1.6)/0.4))), t=t)
            S.glow(mp, 3.5, (240,244,255), 1.0)
            if t > 1.8: S.add((-2.2, 6.2, 0.2), _big, text="!!!", s=0.6, col=(255,236,140))
        return S, BGN, 'night'
    if si in (5, 6):
        S = mk((0.3, 3.8, lerp(6.8, 6.1, ease(p))), (0.3, 3.7, 0), t, night=True); room(S, night=True, win=0.6, t=t)
        S.add((1.0, 0, 0.0), _table, s=1.0)
        if si == 5:
            S.add((0.6, 2.55, 0.25), _stack, s=1.0, n=4, bite=min(1.3, 0.5+t*0.3), crumbs=True, t=t)
            S.add((1.45, 4.3, 0.3), _moon, s=1.15, full=0.45, mood='happy', mouth=abs(math.sin(t*9)), t=t)
            S.glow((1.45, 4.3, 0.3), 3.0, (255,240,170), 0.45)
            kid(S, (-1.7, 0, -0.6), t, 1.0, anim='hands', mood='shock' if t < 1.4 else 'joy', phase=0.3, **HERO)
            if t > 0.15: sparkle(S, (1.45, 4.3, 0.3), (t-0.15)*0.9, col=(255,240,180))
        else:
            eat = t > 1.7; g = ease(min(1, max(0, (t-1.8)/0.8)))
            S.add((0.6, 2.55, 0.25), _stack, s=1.0, n=3, bite=1.0 if not eat else 1.3, crumbs=eat, t=t)
            S.add((1.5, 4.4, 0.3), _moon, s=1.15, full=lerp(0.3, 0.5, g), mood='sad' if not eat else 'happy', tear=not eat,
                  mouth=abs(math.sin(t*9)) if 1.7 < t < 2.6 else 0.0, t=t)
            S.glow((1.5, 4.4, 0.3), 2.6+g, (255,240,170), 0.35+0.3*g)
            kid(S, (-1.7, 0, -0.6), t, 1.0, anim='sad' if not eat else 'hands', mood='sad' if not eat else 'joy', phase=0.3, **HERO)
        return S, BGN, 'night'
    if si == 7:
        S = mk((lerp(-0.2, 0.6, p), 3.6, 9.6), (0.4, 3.9, -1), t, night=True); room(S, night=True, win=0.4, t=t)
        S.add((-3.4, 0, -0.6), _stove, s=1.0, t=t, flip=(t*1.1) % 1)
        S.glow((-3.4, 2.0, -0.4), 2.5, (255,190,120), 0.6)
        kid(S, (-0.7, 0, 0.0), t, 1.0, anim='cheer', mood='joy', phase=0.3, **HERO)
        S.add((2.9, 0, 0.0), _table, s=1.0)
        n = 3+int(min(1, p*1.2)*7)
        S.add((2.9, 2.55, 0.15), _stack, s=0.9, n=n, bite=0.0, t=t)
        S.add((2.9, 3.0+n*0.31+1.3, 0.1), _moon, s=0.8, full=0.5, mood='happy', t=t)
        S.glow((2.9, 3.0+n*0.31+1.3, 0.1), 2.5, (255,240,170), 0.6)
        return S, BGN, 'night'
    if si == 8:
        S = mk((0.4, 3.9, lerp(8.4, 7.4, ease(p))), (0.4, 4.4, -1), t, night=True); room(S, night=True, win=0.5, t=t)
        g = ease(min(1, max(0, (t-0.3)/1.5)))
        S.add((1.8, 0, 0.4), _table, s=1.0)
        S.add((1.8, 2.55, 0.55), _stack, s=1.0, n=0, t=t)
        S.add((0.3, 5.2, -0.6), _moon, s=lerp(1.0, 1.45, g), full=lerp(0.5, 1.0, g), mood='happy', t=t)
        S.glow((0.3, 5.2, -0.6), 4+4*g, (255,244,190), 0.6+0.5*g)
        if t > 1.6: sparkle(S, (0.3, 5.2, -0.6), (t-1.6)*0.9, col=(255,244,190))
        kid(S, (-1.9, 0, 0.6), t, 1.0, anim='cheer', mood='joy', phase=0.3, **HERO)
        if t > 1.8: hearts(S, 0.3, 7.6, -0.4, t, 4)
        return S, BGN, 'night'
    if si == 9:
        S = mk((lerp(0.8, 1.4, p), 4.4, lerp(9.6, 8.8, ease(p))), (1.4, 5.0, -3), t, night=True); room(S, night=True, t=t)
        S.add((3.5, 8.0, -5.8), _moon, s=0.95, full=1.0, mood='wink' if (t % 2.0) > 1.4 else 'happy', t=t)
        S.glow((3.5, 8.0, -5.8), 4.0, (255,244,190), 0.9)
        S.add((1.4, 0, 0.0), _table, s=1.0)
        S.add((1.6, 2.55, 0.15), _stack, s=1.1, n=4, bite=0.45 if t > 1.0 else 0.0, t=t)
        if 1.0 < t < 1.5: S.add((2.4, 4.7, 0.4), _big, text="nom!", s=0.45, col=(255,236,140))
        kid(S, (-1.8, 0, -0.6), t, 1.05, anim='wave', mood='smug', phase=0.3, **HERO)
        return S, BGN, 'night'
    S = mk((0, 3.6, lerp(8.0, 7.4, ease(p))), (0.6, 4.4, -1.5), t); room(S, t=t)
    S.add((3.5, 8.0, -5.8), _moon, s=0.9, full=1.0, mood='happy', t=t)
    kid(S, (-1.3, 0, -1.0), t, 1.2, anim='cheer', mood='joy', phase=0.3, **HERO)
    S.add((0.8, 0, 0.5), _table, s=1.0)
    S.add((1.2, 2.55, 0.65), _stack, s=1.1, n=6, bite=0.0, t=t)
    return S, BG, 'sum'

def frame(si, t, p):
    S, skyimg, grade = build(si, t, p)
    img = S.render(skyimg, blur_bg=True)
    img = apply_beam(S, img, getattr(S, 'beam', None))
    return post(img.resize((OW, OH), Image.LANCZOS), grade)
def ending(img, t):
    chips(img, t, [("Syrup", (250,210,140)), ("Chocolate", (220,180,150)), ("Berries", (255,170,190)), ("Banana", (250,236,140)), ("Whipped cream", (240,240,255)), ("Sprinkles", (210,200,255))])
TESTPTS = [(0, 0.0), (0, 1.5), (1, 1.2), (2, 1.4), (3, 1.6), (4, 0.8), (4, 2.4), (5, 1.6), (6, 0.6), (6, 2.6), (7, 1.6), (8, 0.4), (8, 2.4), (9, 1.2), (10, 2.4)]

def audio():
    A = Audio(__import__(__name__)); S_ = START; tot = A.total
    sc = [523.3, 587.3, 659.3, 784, 880, 1046.5]
    groove(A, 0, S_[2], sc, [65.4, 87.3, 98, 65.4], 112, [[0,-1,2,-1,4,-1,2,-1,3,-1,1,-1,2,-1,-1,-1]], v=0.08)
    pop(A, 0.2, 0.35); pop(A, S_[1]+0.3, 0.35)
    tension(A, S_[2], S_[5]+0.2, 69.3, 0.13)
    for j, f in enumerate((1568, 1760, 2093)): ding(A, S_[3]+0.4+j*0.25, f, 0.12)
    riser(A, S_[4], DUR[4], 0.3); thud(A, S_[4]+1.7, 0.7)
    for j, f in enumerate((784, 988, 1175, 1568)): ding(A, S_[5]+0.2+j*0.08, f, 0.16)
    for q in range(6): pop(A, S_[5]+0.4+q*0.35, 0.22)
    for i, f in enumerate((440, 415, 392, 370)): A.put(A.mus, pluck(f, 0.9, 0.08), S_[6]+0.2+i*0.4)
    for q in range(3): pop(A, S_[6]+1.75+q*0.3, 0.22)
    groove(A, S_[7], tot, sc, [65.4, 87.3, 98, 65.4], 120,
           [[0,-1,2,-1,3,-1,4,-1,5,-1,4,-1,3,-1,2,-1], [3,-1,4,-1,5,-1,4,-1,3,-1,2,-1,0,-1,2,-1]], v=0.11)
    k = ar(DUR[7]); A.put(A.sfx, hp(A.rng.standard_normal(len(k)), 4000)*0.05*(0.6+0.4*np.sin(k*30)), S_[7])
    riser(A, S_[8]+0.2, 1.4, 0.2)
    for j, f in enumerate((1046.5, 1318.5, 1568, 2093)): ding(A, S_[8]+1.6+j*0.1, f, 0.18)
    cheer(A, S_[8]+1.7, 1.2)
    pop(A, S_[9]+1.0, 0.3)
    for j, f in enumerate((1175, 1568, 1976)): ding(A, S_[10]+0.8+j*0.12, f, 0.16)
    finish_audio(A, f"{V3}/pancake_mix.wav")

if __name__ == "__main__": main(__import__(__name__))
