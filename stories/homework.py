import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'engine'))
from common3 import *
from common3 import _fn, _char, _tag, _dot, _star, _heart, _big
from homework_script import SCRIPT
NAME = 'homework'
CAPS = [l for l, _ in SCRIPT]
HOT = {"homework", "itself", "overnight.", "purple", "fur!", "closet.", "dark,", "shake.", "huge", "floor!", "fuzzy", "monster,", "school.", "big.", "show", "tell.", "screamed.", "hugged", "never", "subject?"}
DUR = durations(NAME, 11, [3.6, 3.0, 2.6, 2.8, 2.8, 3.2, 3.3, 2.8, 3.2, 3.2, 3.4])
START = list(np.cumsum([0]+DUR[:-1]))
MAX = dict(shirt=(240,110,90), hat='cap', hatcol=(70,160,110), hair=(60,40,30))
KIDS = [dict(shirt=(120,200,120), hat=None, hair=(235,200,90)), dict(shirt=(150,120,230), hat='beanie', hatcol=(250,200,60), hair=(40,35,45)), dict(shirt=(250,170,70), hat=None, hair=(180,80,50)), dict(shirt=(90,170,240), hat=None, hair=(30,28,30))]
PURP = (170,110,230)

# ---------- props ----------
def draw_fuzz(d, x, y, U, t=0.0, mood='happy', dark=False, pencil=False, glasses=False, arms='down', star=False, rise=1.0):
    lw = max(3, int(U*0.05)); body = (46,30,70) if dark else PURP; belly = (46,30,70) if dark else (214,176,250)
    y = y+math.sin(t*2.5)*0.06*U
    cx, cy, rx, ry = x, y-1.9*U, 1.7*U, 1.95*U
    for pass_, (col, pad) in enumerate(((OL, lw), (body, 0))):
        for k in range(28):
            a = 2*math.pi*k/28; r = 0.34*U+pad
            bx, by = cx+math.cos(a)*rx, cy+math.sin(a)*ry
            if by > y-0.1*U: continue
            d.ellipse([bx-r, by-r, bx+r, by+r], fill=col)
        d.ellipse([cx-rx-pad, cy-ry-pad, cx+rx+pad, cy+ry+pad], fill=col)
    d.ellipse([cx-1.0*U, cy-0.3*U, cx+1.0*U, cy+1.7*U], fill=belly)
    for sg in (-1, 1):
        hx = cx+sg*0.8*U; hy = cy-ry+0.1*U
        poly(d, [(hx-0.25*U, hy+0.1*U), (hx+sg*0.25*U, hy-0.8*U), (hx+0.25*U, hy+0.1*U)], (60,50,80) if dark else (250,220,110), lw)
        ell(d, cx+sg*0.8*U-0.45*U, y-0.4*U, cx+sg*0.8*U+0.45*U, y+0.15*U, body, lw)
    ey = cy-0.85*U
    for sg in (-1, 1):
        ex = cx+sg*0.6*U
        if dark: d.ellipse([ex-0.22*U, ey-0.16*U, ex+0.22*U, ey+0.16*U], fill=(255,236,120)); continue
        if mood == 'happy': d.arc([ex-0.28*U, ey-0.2*U, ex+0.28*U, ey+0.25*U], 200, 340, fill=K, width=lw+2)
        else:
            d.ellipse([ex-0.33*U, ey-0.36*U, ex+0.33*U, ey+0.36*U], fill=(255,255,255), outline=OL, width=lw)
            d.ellipse([ex-0.14*U, ey-0.12*U, ex+0.14*U, ey+0.2*U], fill=K); d.ellipse([ex-0.1*U, ey-0.08*U, ex-0.02*U, ey+0.0*U], fill=(255,255,255))
            if mood == 'sad':
                d.line([ex-0.3*U, ey-0.45*U+sg*0.08*U, ex+0.3*U, ey-0.45*U-sg*0.08*U], fill=K, width=lw+1)
                q = (t*1.1+(0.5 if sg > 0 else 0)) % 1; d.ellipse([ex-0.08*U, ey+0.35*U+q*0.7*U, ex+0.08*U, ey+0.55*U+q*0.7*U], fill=(130,205,255))
        d.ellipse([cx+sg*1.05*U-0.2*U, ey+0.35*U, cx+sg*1.05*U+0.2*U, ey+0.55*U], fill=(250,140,190))
        if glasses: d.ellipse([ex-0.42*U, ey-0.42*U, ex+0.42*U, ey+0.42*U], outline=(60,50,80), width=lw)
    if glasses and not dark: d.line([cx-0.18*U, ey, cx+0.18*U, ey], fill=(60,50,80), width=lw)
    if not dark:
        my = cy-0.1*U
        if mood == 'shock': d.ellipse([cx-0.3*U, my-0.15*U, cx+0.3*U, my+0.45*U], fill=(80,20,50), outline=OL)
        elif mood == 'sad': d.arc([cx-0.35*U, my+0.05*U, cx+0.35*U, my+0.4*U], 200, 340, fill=K, width=lw+1)
        else:
            d.chord([cx-0.5*U, my-0.2*U, cx+0.5*U, my+0.45*U], 0, 180, fill=(80,20,50), outline=OL)
            d.rectangle([cx-0.12*U, my+0.1*U, cx+0.12*U, my+0.26*U], fill=(255,255,255))
    for sg in (-1, 1):
        if arms == 'up': a = sg*(2.6+0.2*math.sin(t*8))
        elif arms == 'write': a = sg*(1.2 if sg > 0 else 0.4)+(0.12*math.sin(t*14) if sg > 0 else 0)
        elif arms == 'hug': a = sg*1.9
        else: a = sg*0.35
        ax, ay = capsule(d, cx+sg*1.5*U, cy-0.1*U, 1.4*U, 0.65*U, a, body, lw)
        if pencil and sg > 0 and not dark:
            d.line([ax, ay, ax+0.5*U, ay-0.6*U], fill=OL, width=lw+5); d.line([ax, ay, ax+0.5*U, ay-0.6*U], fill=(250,200,60), width=lw+1)
    if star and not dark: star4(d, cx-0.9*U, cy+0.6*U, 0.22*U, (255,210,60))
def draw_desk(d, x, y, U, shake=0.0, crushed=0.0, t=0.0, paper=False, write=0.0):
    lw = max(3, int(U*0.05)); dx = shake*math.sin(t*40+x)*0.08*U; dy = shake*abs(math.sin(t*33+x))*0.1*U
    x = x+dx; y = y-dy
    if crushed > 0:
        for sg in (-1, 1): d.line([x+sg*1.0*U, y, x+sg*1.6*U, y-0.5*U], fill=(150,150,170), width=lw+2)
        poly(d, [(x-1.6*U, y-0.6*U), (x+0.2*U, y-0.2*U), (x+1.7*U, y-0.7*U), (x+1.6*U, y-0.3*U), (x+0.1*U, y+0.1*U), (x-1.5*U, y-0.25*U)], (220,170,110), lw)
        return
    for sg in (-1, 1): d.line([x+sg*1.0*U, y, x+sg*1.0*U, y-1.8*U], fill=OL, width=lw+5); d.line([x+sg*1.0*U, y, x+sg*1.0*U, y-1.8*U], fill=(150,150,170), width=lw+1)
    rr(d, x-1.1*U, y-1.6*U, x+1.1*U, y-1.0*U, 0.05*U, (90,110,140), lw, shade=False, gloss=False)
    rr(d, x-1.35*U, y-2.05*U, x+1.35*U, y-1.75*U, 0.06*U, (220,170,110), lw, shade=False, gloss=False)
    if paper:
        px, py = x-0.1*U, y-2.05*U
        d.polygon([(px-0.6*U, py), (px+0.6*U, py), (px+0.5*U, py-0.35*U), (px-0.5*U, py-0.35*U)], fill=(255,255,250), outline=OL)
        n = int(write*4)
        for k in range(min(4, n+1)):
            L = 0.8 if k < n else 0.8*(write*4-n)
            d.line([px-0.4*U, py-0.07*U-k*0.07*U, px-0.4*U+L*U, py-0.07*U-k*0.07*U], fill=(60,60,120), width=max(1, lw//2))
def draw_pencil(d, x, y, U, t=0.0):
    a = 0.6+0.15*math.sin(t*14); L = 1.4*U; ex, ey = x+math.sin(a)*L, y-math.cos(a)*L
    d.line([x, y, ex, ey], fill=OL, width=max(4, int(U*0.32))); d.line([x, y, ex, ey], fill=(250,200,60), width=max(2, int(U*0.22)))
    d.polygon([(x, y+0.15*U), (x-0.1*U, y-0.1*U), (x+0.12*U, y-0.05*U)], fill=(60,50,70))
    d.ellipse([ex-0.13*U, ey-0.13*U, ex+0.13*U, ey+0.13*U], fill=(250,150,170), outline=OL)
def draw_furpaper(d, x, y, U, t=0.0):
    lw = max(2, int(U*0.05))
    rr(d, x-0.7*U, y-0.9*U, x+0.7*U, y+0.9*U, 0.04*U, (255,255,250), lw, shade=False, gloss=False)
    for k in range(5): d.line([x-0.5*U, y-0.6*U+k*0.28*U, x+0.45*U, y-0.6*U+k*0.28*U], fill=(150,170,220), width=max(1, lw//2))
    rng = np.random.default_rng(4)
    for k in range(9):
        fx, fy = x+rng.uniform(-0.6, 0.6)*U, y+rng.uniform(-0.8, 0.8)*U
        for j in range(5):
            a = j*1.25+k; d.line([fx, fy, fx+math.cos(a)*0.22*U, fy+math.sin(a)*0.22*U], fill=PURP, width=max(2, lw))
def draw_classroom(d, x, y, U, lamp=1.0, night=False):
    wall = (200,234,214) if not night else (70,90,120); lw = max(3, int(U*0.06))
    d.rectangle([x-16*U, y-14*U, x+16*U, y], fill=wall); d.rectangle([x-16*U, y-1.0*U, x+16*U, y], fill=shd(wall, 0.8))
    bx, by = x-1.0*U, y-7.0*U
    rr(d, bx-4.5*U, by-2.6*U, bx+4.5*U, by+2.0*U, 0.15*U, (40,90,70) if not night else (24,50,46), lw, shade=False, gloss=False)
    d.rectangle([bx-4.5*U, by+2.0*U, bx+4.5*U, by+2.3*U], fill=(170,130,90), outline=OL)
    ch = (236,240,230) if not night else (150,160,160)
    d.text((bx-2.0*U, by-1.0*U), "2+2=4", font=F(0.9*U), fill=ch, anchor="mm"); d.text((bx+2.2*U, by-1.0*U), "ABC", font=F(0.9*U), fill=ch, anchor="mm")
    d.text((bx, by+0.9*U), "HOMEWORK!", font=F(0.75*U), fill=(250,220,120) if not night else (150,140,100), anchor="mm")
    cx, cy = x+5.6*U, y-9.0*U
    ell(d, cx-0.9*U, cy-0.9*U, cx+0.9*U, cy+0.9*U, (252,246,228), lw); d.line([cx, cy, cx, cy-0.6*U], fill=OL, width=lw); d.line([cx, cy, cx+0.4*U, cy], fill=OL, width=lw)
    wx, wy = x+8.8*U, y-6.8*U
    rr(d, wx-1.8*U, wy-2.2*U, wx+1.8*U, wy+2.2*U, 0.1*U, (170,220,255) if not night else (24,30,70), lw, shade=False, gloss=False)
    d.line([wx, wy-2.2*U, wx, wy+2.2*U], fill=OL, width=lw); d.line([wx-1.8*U, wy, wx+1.8*U, wy], fill=OL, width=lw)
    if night: d.ellipse([wx-1.2*U, wy-1.8*U, wx-0.5*U, wy-1.1*U], fill=(250,246,220))
    for k, c in enumerate(((250,120,120), (250,200,90), (120,200,120), (120,170,250), (200,140,230))):
        rr(d, x-10.5*U+k*0.0, y-11.5*U+k*1.4*U, x-9.0*U, y-10.6*U+k*1.4*U, 0.08*U, c if not night else shd(c, 0.5), max(2, lw//2), shade=False, gloss=False)
def draw_closet(d, x, y, U, open_=0.3, part='back'):
    lw = max(3, int(U*0.06))
    if part == 'back':
        rr(d, x-1.6*U, y-5.2*U, x+1.6*U, y, 0.1*U, (150,110,80), lw, shade=False, gloss=False)
        d.rectangle([x-1.4*U, y-5.0*U, x+1.4*U, y], fill=(30,24,40))
    else:
        w = 2.8*(1-open_)
        rr(d, x+1.4*U-w*U, y-5.0*U, x+1.4*U, y, 0.06*U, (190,140,100), lw, shade=True, gloss=False)
        d.ellipse([x+1.4*U-w*U+0.2*U, y-2.7*U, x+1.4*U-w*U+0.45*U, y-2.45*U], fill=(250,210,80), outline=OL)
def draw_hatch(d, x, y, U, open_=1.0):
    lw = max(3, int(U*0.05))
    d.ellipse([x-2.2*U-lw, y-0.6*U-lw, x+2.2*U+lw, y+0.6*U+lw], fill=OL); d.ellipse([x-2.2*U, y-0.6*U, x+2.2*U, y+0.6*U], fill=(20,14,30))
    if open_ > 0: S_ = 0
_fuzz = _fn(draw_fuzz); _desk = _fn(draw_desk); _pencil = _fn(draw_pencil); _fp = _fn(draw_furpaper); _room = _fn(draw_classroom); _closet = _fn(draw_closet); _hatch = _fn(draw_hatch)

def room(S, night=False):
    S.ground(lambda cx, cz, par: ((230,210,170) if par else (220,200,160)) if not night else ((80,80,110) if par else (74,74,104)), size=2.0, n=10)
    S.add((0, 0, -6), _room, night=night)
def mk(cam, tgt, t, night=False):
    if night: return Scene(cam, tgt, t, amb=(170,176,236), haze=(40,40,80), rain=0.0)
    return Scene(cam, tgt, t, amb=(255,250,240), haze=(240,230,210), rain=0.0)
def deskkid(S, x, z, t, s=1.0, paper=False, write=0.0, shake=0.0, **kw):
    kid(S, (x, 0, z-0.4), t, s, **kw)
    S.add((x, 0, z+0.3), _desk, s=s, paper=paper, write=write, shake=shake, t=t)
BG = gradient((200,234,214), (180,214,196)); BGN = gradient((30,30,70), (60,60,100))

def build(si, t, p):
    T = START[si]+t
    if si == 0:
        S = mk((lerp(-0.4, 0.4, p), 3.0, lerp(8.0, 7.2, ease(p))), (0, 2.8, -1), t); room(S)
        deskkid(S, 0, 0.4, t, 1.3, paper=True, write=(t*0.5) % 1.0, anim='flail' if t > 0.6 else 'idle', mood='shock', phase=0.3, **MAX)
        S.add((0.55, 2.05*1.3+0.15+0.1*math.sin(t*14), 1.0), _pencil, s=1.0, t=t)
        S.add((2.4, 6.6, 0.8), _big, text="?!", s=0.7, col=(255,236,140))
        for j, kd in enumerate(KIDS[:2]): deskkid(S, [-4.5, 4.5][j], -2.5, t, 1.0, anim='idle', mood='shock', phase=j, **kd)
        return S, BG, 'sum'
    if si == 1:
        S = mk((0, 3.4, lerp(7.6, 6.8, ease(p))), (0, 3.6, -1), t); room(S)
        kid(S, (0, 0, 0), t, 1.3, anim='lift', mood='shock', phase=0.3, **MAX)
        S.add((0, 5.5+0.1*math.sin(t*6), 0.2), _fp, s=1.3, t=t)
        S.add((-2.0, 6.6, 0.4), _big, text="FUR?!", s=0.6, col=(220,170,255))
        return S, BG, 'sum'
    if si in (2, 3):
        S = mk((lerp(-2.4, -1.9, p), 2.8, lerp(8.0, 7.4, ease(p))), (-2.0, 2.6, -2), t, night=True); room(S, night=True)
        sh = 0.0 if si == 2 else min(1.0, t/0.5)
        for j, (x, z) in enumerate(((-0.4, -1.2), (2.4, -1.2), (0.9, 1.4))): S.add((x, 0, z), _desk, s=1.0, shake=sh, t=t+j)
        S.add((-3.2, 0, -3.5), _closet, s=1.1, part='back')
        kid(S, (-3.85, 0, -3.43), t, 1.0, anim='idle', mood='focus' if si == 2 else 'shock', phase=0.3, look=1, shadow=False, **MAX)
        S.add((-3.2, 0, -3.35), _closet, s=1.1, part='front', open_=0.45)
        if si == 3 and t > 0.5: S.add((0.4, 5.4, -0.5), _big, text="RATTLE!", s=0.5, col=(255,236,140))
        return S, BGN, 'night'
    if si in (4, 5):
        S = mk((0.3, 3.4, lerp(11.0, 10.0, ease(p))), (0.3, 3.6, -2), t, night=True); room(S, night=True)
        for x in (-4.2, 4.6): S.add((x, 0, 0.8), _desk, s=1.0)
        if si == 4:
            r = ease(min(1, t/1.8)); S.add((0.3, 0, -1.6), _hatch, s=1.0)
            S.add((0.3, lerp(-3.6, 0.0, r)*1.2, -1.7), _fuzz, s=1.2, t=t, dark=True, arms='up' if r > 0.8 else 'down')
            S.add((0.3, 0, -0.95), _fn(lambda d, x, y, U: d.rectangle([x-4*U, y, x+4*U, y+3*U], fill=(80,80,110))), s=1.0)
            S.add((0.3, 0, -1.0), _fn(lambda d, x, y, U: (d.ellipse([x-2.2*U, y-0.6*U, x+2.2*U, y+0.6*U], outline=OL, width=max(3, int(U*0.05))))), s=1.0)
        else:
            S.add((0.3, 0, -1.7), _fuzz, s=1.2, t=t, mood='happy' if t > 1.2 else 'shock', glasses=True, pencil=True, arms='write')
            for k in range(4): S.add((-1.8, 0.1+k*0.18, -0.6), _fn(lambda d, x, y, U: d.polygon([(x-0.7*U, y), (x+0.7*U, y), (x+0.6*U, y-0.25*U), (x-0.6*U, y-0.25*U)], fill=(255,255,250), outline=OL)), s=1.0)
            S.glow((0.3, 4.0, -1.4), 5.0, (220,180,255), 0.5)
            if t > 0.3: sparkle(S, (0.3, 6.0, -1.4), (t-0.3)*0.8, col=(230,200,255))
        return S, BGN, 'night'
    if si == 6:
        S = mk((0.4, 3.0, lerp(10.0, 9.0, ease(p))), (0.4, 3.0, -2), t, night=True); room(S, night=True)
        crush = 1.0 if t > 1.6 else 0.0
        sit = ease(min(1, max(0, (t-1.0)/0.6)))
        S.add((0.4, 0, -0.4), _desk, s=1.0, crushed=crush)
        S.add((0.4, lerp(1.2, 0.0, sit), -1.0), _fuzz, s=1.1, t=t, mood='sad' if t > 1.8 else 'happy', arms='down')
        if t > 1.6: S.add((2.6, 6.8, -0.5), _big, text="CRUNCH!", s=0.5, col=(255,236,140))
        return S, BGN, 'night'
    if si in (7, 8):
        S = mk((lerp(-0.5, 0.5, p), 3.2, 10.5), (0.3, 3.2, -2), t); room(S)
        for j, (x, z) in enumerate(((-4.6, -2.6), (-2.2, -3.4), (2.8, -3.4), (5.0, -2.6))):
            if si == 7 or t < 1.4: deskkid(S, x, z, t, 0.95, anim='flail' if si == 8 else 'idle', mood='shock' if si == 8 else 'calm', phase=j*1.3, **KIDS[j])
            else:
                q = ease(min(1, (t-1.4)/0.5)); kid(S, (lerp(x, 0.3+(-1 if x < 0 else 1)*(2.2+0.9*(j in (0, 3))), q), 0, lerp(z, 0.6+0.5*(j in (0, 3)), q)), t, 0.95, anim='hands', mood='joy', phase=j*1.3, **KIDS[j])
        if si == 7:
            mx = lerp(-6.0, 0.0, ease(min(1, p*1.3)))
            S.add((mx, 0, 0.0), _fuzz, s=1.0, t=t, mood='happy', arms='down')
            kid(S, (mx+2.4, 0, 0.6), t, 1.0, anim='wave', mood='joy', phase=0.3, **MAX)
        else:
            S.add((0.3, 0, 0.0), _fuzz, s=1.0, t=t, mood='shock' if t < 1.4 else 'happy', arms='up' if t < 1.4 else 'hug')
            if t < 1.4: S.add((0.3, 7.2, 0.4), _big, text="AAAH!", s=0.6, col=(255,236,140))
            else: hearts(S, 0.3, 6.8, 0.4, t, 5)
        return S, BG, 'sum'
    if si == 9:
        S = mk((lerp(-0.4, 0.4, p), 3.2, lerp(9.0, 8.2, ease(p))), (0.6, 3.0, -2), t); room(S)
        S.add((2.8, 0, -2.6), _fuzz, s=1.0, t=t, mood='happy', glasses=True, pencil=True, arms='write', star=t > 1.6)
        if t > 1.6: S.add((2.8, 6.9, -2.4), _big, text="A+", s=0.6, col=(255,210,60))
        deskkid(S, -1.6, 1.0, t, 1.15, paper=True, write=min(1, t/3.0), anim='idle', mood='smug', phase=0.3, **MAX)
        return S, BG, 'sum'
    S = mk((0, 3.2, lerp(9.0, 8.2, ease(p))), (0.4, 3.6, -1), t); room(S)
    S.add((1.8, 0, -1.4), _fuzz, s=1.0, t=t, mood='happy', arms='up', star=True)
    kid(S, (-1.8, 0, 0.0), t, 1.15, anim='cheer', mood='joy', phase=0.3, **MAX)
    return S, BG, 'sum'

def frame(si, t, p): return frame_generic(__import__(__name__), si, t, p)
def ending(img, t):
    chips(img, t, [("Math", (170,220,255)), ("Art", (255,190,210)), ("Recess!", (200,240,180)), ("Science", (220,200,255)), ("Reading", (250,230,140)), ("Lunch!", (255,210,150))])
TESTPTS = [(0, 0.0), (0, 1.5), (1, 1.2), (2, 1.4), (3, 1.4), (4, 0.8), (4, 2.2), (5, 1.6), (6, 0.6), (6, 2.4), (7, 1.6), (8, 0.8), (8, 2.6), (9, 2.4), (10, 2.4)]

def audio():
    A = Audio(__import__(__name__)); S_ = START; tot = A.total
    sc = [523.3, 587.3, 659.3, 784, 880, 1046.5]
    groove(A, 0, S_[2], sc, [65.4, 87.3, 98, 65.4], 110, [[0,-1,2,-1,4,-1,2,-1,3,-1,1,-1,2,-1,-1,-1]], v=0.08)
    for q in range(8): k = ar(0.05); A.put(A.sfx, hp(A.rng.standard_normal(len(k)), 3500)*np.exp(-k*50)*0.2, 0.1+q*0.22)
    pop(A, S_[1]+0.3, 0.3)
    tension(A, S_[2], S_[5]+0.2, 69.3, 0.13)
    for q in range(10): thud(A, S_[3]+0.4+q*0.2, 0.25)
    riser(A, S_[4], DUR[4], 0.3); thud(A, S_[4]+1.8, 0.8)
    for j, f in enumerate((784, 988, 1175, 1568)): ding(A, S_[5]+1.2+j*0.08, f, 0.16)
    thud(A, S_[6]+1.6, 0.8)
    for i, f in enumerate((440, 415, 392, 370)): A.put(A.mus, pluck(f, 0.9, 0.08), S_[6]+1.8+i*0.45)
    groove(A, S_[7], tot, [523.3, 587.3, 659.3, 784, 880, 1046.5], [65.4, 87.3, 98, 65.4], 120,
           [[0,-1,2,-1,3,-1,4,-1,5,-1,4,-1,3,-1,2,-1], [3,-1,4,-1,5,-1,4,-1,3,-1,2,-1,0,-1,2,-1]], v=0.11)
    k = ar(0.9); A.put(A.sfx, lp(hp(A.rng.standard_normal(len(k)), 900), 4000)*np.minimum(1, k*10)*np.exp(-k*2.5)*0.35, S_[8]+0.1)
    cheer(A, S_[8]+1.4, 2.2)
    for j, f in enumerate((1175, 1568, 1976)): ding(A, S_[9]+1.6+j*0.12, f, 0.2)
    finish_audio(A, f"{V3}/homework_mix.wav")

if __name__ == "__main__": main(__import__(__name__))
