import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'engine'))
from common3 import *
from common3 import _fn, _char, _tag, _dot, _star, _heart, _big
from gnome_script import SCRIPT
NAME = 'gnome'
CAPS = [l for l, _ in SCRIPT]
HOT = {"garden", "gnomes", "move", "night.", "every", "gnome", "MY", "yard!", "roof.", "mailbox.", "cereal!", "tapped",
       "window.", "tiny", "baby", "shivering!", "lights", "broken,", "mine.", "whole", "town", "light", "show!", "glows",
       "likes", "YOU", "name"}
DUR = durations(NAME, 10, [3.2, 3.0, 3.8, 2.8, 3.0, 3.4, 3.0, 2.8, 3.2, 3.4])
START = list(np.cumsum([0]+DUR[:-1]))
HERO = dict(shirt=(110,180,250), hat='beanie', hatcol=(232,64,84), hair=(110,60,35))
TOWN = [dict(shirt=(120,200,120), hat='beanie', hatcol=(250,200,60), hair=(235,200,90)),
        dict(shirt=(150,120,230), hat=None, hair=(40,35,45)),
        dict(shirt=(240,140,90), hat='cap', hatcol=(90,150,240), hair=(180,80,50)),
        dict(shirt=(90,200,200), hat=None, hair=(60,40,30)),
        dict(shirt=(250,210,90), hat='beanie', hatcol=(170,120,230), hair=(90,60,40))]
GCOLS = [((220,50,60), (80,140,220)), ((220,50,60), (80,170,100)), ((240,120,40), (150,100,200)), ((220,50,60), (240,190,60)), ((60,140,220), (220,80,80))]

def draw_gnome(d, x, y, U, t=0.0, mood='happy', hat=(220,50,60), coat=(80,140,220), baby=False, glow=False, shiver=0.0, look=0.0):
    lw = max(2, int(U*0.06)); x = x+shiver*math.sin(t*55)*0.05*U
    skin = (255,214,190); beard = (250,250,252)
    for sg in (-1, 1): ell(d, x+sg*0.28*U-0.22*U, y-0.2*U, x+sg*0.28*U+0.22*U, y+0.02*U, (90,60,40), lw)
    ell(d, x-0.6*U, y-1.25*U, x+0.6*U, y-0.1*U, coat, lw)
    d.rectangle([x-0.58*U, y-0.6*U, x+0.58*U, y-0.48*U], fill=(60,40,30))
    hy = y-1.6*U
    ell(d, x-0.5*U, hy-0.45*U, x+0.5*U, hy+0.42*U, skin, lw)
    if not baby:
        poly(d, [(x-0.5*U, hy), (x+0.5*U, hy), (x+0.35*U, hy+0.75*U), (x, hy+1.05*U), (x-0.35*U, hy+0.75*U)], beard, lw)
    hc = (255,160,200) if baby else hat
    poly(d, [(x-0.62*U, hy-0.2*U), (x+0.62*U, hy-0.2*U), (x+0.2*U+math.sin(t*2)*0.06*U, hy-1.55*U)], hc, lw)
    if baby: ell(d, x+0.05*U, hy-1.7*U, x+0.35*U, hy-1.4*U, (255,255,255), lw)
    for sg in (-1, 1):
        ex, ey = x+sg*0.2*U+look*0.08*U, hy-0.04*U; r = 0.1*U
        if mood == 'happy': d.arc([ex-r, ey-r*0.8, ex+r, ey+r], 200, 340, fill=K, width=lw+1)
        else:
            d.ellipse([ex-r, ey-r*1.3, ex+r, ey+r*1.3], fill=K); d.ellipse([ex-r*0.6, ey-r*0.9, ex-r*0.1, ey-r*0.35], fill=(255,255,255))
            if mood == 'sad': d.line([ex-r*1.3, ey-r*1.9-sg*0.04*U, ex+r*1.3, ey-r*1.9+sg*0.04*U], fill=K, width=lw)
        if baby: d.ellipse([ex+sg*0.08*U-0.08*U, ey+0.14*U, ex+sg*0.08*U+0.08*U, ey+0.22*U], fill=(250,150,180))
    ell(d, x-0.15*U, hy+0.05*U, x+0.15*U, hy+0.32*U, (250,160,150), max(2, lw-1))
    if baby:
        my = hy+0.3*U
        if shiver > 0.3:
            d.rectangle([x-0.12*U, my, x+0.12*U, my+0.08*U], fill=(255,255,255), outline=OL, width=2)
        elif mood == 'sad': d.arc([x-0.1*U, my, x+0.1*U, my+0.12*U], 200, 340, fill=K, width=lw)
        else: d.chord([x-0.12*U, my-0.04*U, x+0.12*U, my+0.12*U], 0, 180, fill=(110,40,60), outline=OL)
_gnome = _fn(draw_gnome)

def draw_lights(d, x, y, U, w=6.0, sag=0.5, t=0.0, broken=False):
    pts = [(x+(i/14-0.5)*w*U, y+math.sin(math.pi*i/14)*sag*U) for i in range(15)]
    d.line(pts, fill=(40,60,50), width=max(2, int(U*0.04)))
    cols = [(255,90,90), (255,220,80), (120,200,255), (150,255,150), (255,150,240)]
    for i, (px, py) in enumerate(pts[1:-1]):
        on = (not broken) and math.sin(t*5+i) > -0.4
        c = cols[i % 5] if on else (90,90,100); r = 0.13*U
        d.ellipse([px-r, py, px+r, py+2.2*r], fill=c, outline=OL)
_lights = _fn(draw_lights)

def draw_mailbox(d, x, y, U):
    lw = max(2, int(U*0.05))
    rr(d, x-0.1*U, y-1.6*U, x+0.1*U, y, 0.04*U, (120,90,60), lw, shade=False, gloss=False)
    rr(d, x-0.8*U, y-2.4*U, x+0.8*U, y-1.5*U, 0.3*U, (90,120,200), lw, shade=False, gloss=False)
    d.rectangle([x+0.55*U, y-2.9*U, x+0.65*U, y-2.3*U], fill=(230,60,60))
_mailbox = _fn(draw_mailbox)
def draw_bowl(d, x, y, U):
    lw = max(3, int(U*0.06))
    d.chord([x-2.2*U-lw, y-1.4*U-lw, x+2.2*U+lw, y+0.6*U+lw], 0, 180, fill=OL); d.chord([x-2.2*U, y-1.4*U, x+2.2*U, y+0.6*U], 0, 180, fill=(250,250,255))
    d.ellipse([x-2.2*U, y-0.7*U, x+2.2*U, y-0.2*U], fill=(250,246,236), outline=OL, width=lw)
    rng = np.random.default_rng(3)
    for i in range(16):
        cx = x+rng.uniform(-1.8, 1.8)*U; cy = y-rng.uniform(0.35, 0.6)*U
        d.ellipse([cx-0.18*U, cy-0.1*U, cx+0.18*U, cy+0.1*U], fill=(240,180,80), outline=OL)
_bowl = _fn(draw_bowl)

_snowh = _fn(draw_snowhouse); _pine = _fn(draw_snowpine)
def day_ground(cx, cz, par): return (246,250,255) if par else (232,238,252)
def night_ground(cx, cz, par): return (206,214,246) if par else (194,204,240)
def street(S, t, day=True, home=True):
    S.hills([(-100, (214,228,250) if day else (150,160,210), 20, 1), (-80, (232,240,255) if day else (180,190,230), 12, 2)])
    S.ground(day_ground if day else night_ground, size=2.0, n=24)
    walls = [(250,190,190), (250,230,160), (170,210,250), (190,240,200), (230,200,250)]
    for i, x in enumerate((-15, -7.5, 0, 7.5, 15)):
        if x == 0 and not home: continue
        S.add((x, 0, -6), _snowh, s=1.0 if x else 1.1, wall=walls[i], warm=not day)
    if home: S.add((0, 4.45, -5.9), _lights, s=1.1, w=5.8, sag=0.35, t=t)
    for x in (-19, 19): S.add((x, 0, -4), _pine, s=1.0)
    if not day: snowfall(S, t, n=50)
def mk(cam, tgt, t, day=True):
    if day: return Scene(cam, tgt, t, amb=(255,253,250), haze=(214,230,250), rain=0.0)
    return Scene(cam, tgt, t, amb=(232,230,255), haze=(70,70,130), rain=0.0)
def gnome(S, pos, t, k=0, s=1.0, alive=False, **kw):
    h, c = GCOLS[k % len(GCOLS)]
    S.shadow((pos[0], 0, pos[2]), 0.6*s)
    S.add(pos, _gnome, s=s, t=t if alive else 0.0, hat=h, coat=c, **kw)

YARD = [(-3.2, -2.2), (-1.8, -1.0), (-0.4, -2.4), (1.2, -1.2), (2.8, -2.2), (-2.6, 0.4), (2.4, 0.3), (0.6, 0.8), (-4.2, -0.4), (4.0, -0.8)]
def build(si, t, p):
    T = START[si]+t
    if si == 0:
        S = mk((lerp(-0.4, 0.4, p), 4.6, lerp(12.0, 11.0, ease(p))), (0, 4.0, -2), t); street(S, t)
        for k, (gx, gz) in enumerate(YARD): gnome(S, (gx, 0, gz), t, k, 1.25, look=-0.5 if gx > 0 else 0.5)
        gnome(S, (1.6, 4.6, -6.2), t, 3, 1.1); gnome(S, (-1.8, 4.6, -6.2), t, 1, 1.1)
        kid(S, (0.4, 0, 3.0), t, 1.15, anim='flail', mood='shock', phase=0.3, **HERO)
        kid(S, (-5.6, 0, 2.0), t, 1.05, anim='point', mood='shock', phase=1.1, **TOWN[1])
        kid(S, (5.8, 0, 2.0), t, 1.05, anim='point', mood='joy', fx=-1, phase=2.0, **TOWN[2])
        if t > 0.3: S.add((0, 10.4, -3), _big, text="?!", s=0.8, col=(255,236,140))
        return S, summer_sky(T), 'sum'
    if si == 1:
        S = mk((0.2, 3.2, lerp(7.0, 6.2, ease(p))), (0.2, 2.6, -1), t); street(S, t)
        ring = [(-2.6, -0.4), (-1.8, -1.8), (0.0, -2.4), (1.8, -1.8), (2.6, -0.4), (-2.2, 1.2), (2.2, 1.2)]
        for k, (gx, gz) in enumerate(ring): gnome(S, (gx, 0, gz), t, k, 1.25, look=-gx/3)
        kid(S, (0, 0, 0), t, 1.1, anim='flail', mood='shock', phase=0.3, **HERO)
        if t > 0.6: S.add((0, 6.2, 0.2), _big, text="MY YARD?!", s=0.45, col=(255,236,140))
        return S, summer_sky(T), 'sum'
    if si == 2:
        seg = min(2, int(t/(DUR[2]/3)))
        if seg == 0:
            S = mk((0.6, 5.6, 7.0), (0.4, 5.0, -5), t); street(S, t)
            gnome(S, (0.4, 4.6, -6.1), t, 0, 1.6)
            S.add((-2.6, 7.6, -5.8), _big, text="ROOF!", s=0.45, col=(255,236,140))
        elif seg == 1:
            S = mk((0.8, 3.0, 5.6), (0.6, 2.4, -1), t); street(S, t)
            S.add((0.6, 0, -1.0), _mailbox, s=1.3)
            gnome(S, (0.4, 2.1, -1.1), t, 2, 0.9)
            S.add((0.6, 0, -1.05), _fn(lambda d, x, y, U: rr(d, x-0.8*U, y-2.4*U, x+0.8*U, y-2.0*U, 0.1*U, (90,120,200), max(2, int(U*0.05)), shade=False, gloss=False)), s=1.3)
            S.add((0.6, 4.9, -0.9), _big, text="MAILBOX!", s=0.4, col=(255,236,140))
        else:
            S = mk((0.0, 2.6, 5.2), (0.0, 1.6, -1), t); street(S, t)
            S.add((0, 0.8, -0.6), _gnome, s=0.8, t=0.0, hat=(220,50,60), coat=(80,170,100))
            S.add((0, 0.6, -0.4), _bowl, s=0.8)
            kid(S, (2.6, 0, -1.6), t, 1.0, anim='flail', mood='shock', fx=-1, phase=0.3, **HERO)
            S.add((0, 3.4, -0.3), _big, text="MY CEREAL!", s=0.4, col=(255,236,140))
        return S, summer_sky(T), 'sum'
    if si == 3:
        S = mk((lerp(0.9, 0.5, p), 2.6, lerp(3.4, 2.8, ease(p))), (0.4, 2.0, -4), t, False); street(S, t, False)
        tap = (t % 0.8) < 0.15
        S.add((1.8+(0.06 if tap else 0), 1.4, -5.6), _gnome, s=0.55, t=t, baby=True, mood='calm')
        if t > 0.5 and (t % 0.8) < 0.4: S.add((2.8, 3.6, -5.4), _big, text="tap tap", s=0.35, col=(255,236,140))
        kid(S, (-1.2, 0, -3.0), t, 1.0, anim='reach', mood='scared', phase=0.3, fx=1, look=1, **HERO)
        return S, snow_sky(T), 'night'
    if si == 4:
        S = mk((0.2, 2.2, lerp(4.4, 3.8, ease(p))), (0.0, 1.6, -1), t, False); street(S, t, False)
        S.add((0.0, 0.3, -1.0), _gnome, s=1.25, t=t, baby=True, mood='sad', shiver=1.0)
        S.glow((0.0, 1.6, -0.9), 2.6, (255,220,170), 0.35)
        return S, snow_sky(T), 'night'
    if si == 5:
        S = mk((lerp(-0.4, 0.4, p), 3.4, 9.0), (0, 3.6, -3), t, False); street(S, t, False)
        for k, gx in enumerate((-2.6, -1.3, 0.0, 1.3, 2.6)):
            gnome(S, (gx, 0, -0.4), t, k, 1.0, alive=True, mood='sad' if t < DUR[5]*0.5 else 'happy', look=0)
        S.add((0, 0.35, 0.8), _lights, s=0.8, w=5.0, sag=0.25, t=t, broken=True)
        S.add((0.8, 0.3, 0.3), _gnome, s=0.5, t=t, baby=True, mood='happy')
        S.glow((0, 4.6, -5.8), 7.0, (255,210,160), 0.4)
        return S, snow_sky(T), 'night'
    if si == 6:
        S = mk((lerp(-0.6, 0.6, p), 4.4, lerp(12.0, 11.0, ease(p))), (0, 4.0, -2), t, False); street(S, t, False)
        for k, gx in enumerate((-2.4, -1.2, 0.0, 1.2, 2.4)): gnome(S, (gx, 0, 2.2), t, k, 1.05, alive=True, mood='happy')
        S.add((0.6, 0.3, 2.8), _gnome, s=0.5, t=t, baby=True, mood='happy')
        for k, (px, pz) in enumerate(((-5.0, 0.6), (-2.4, -0.8), (2.4, -0.8), (5.0, 0.6))):
            kid(S, (px, 0, pz), t, 1.05, anim='cheer', mood='joy', phase=k*1.1, **TOWN[k])
        kid(S, (0, 0, -1.6), t, 1.1, anim='cheer', mood='joy', phase=0.3, **HERO)
        for j, y in enumerate((5.6, 6.6, 7.6)):
            S.add((0, y, -1.0-j*0.3), _lights, s=1.0, w=8.0-j, sag=0.6, t=t+j)
        if t > 0.8: hearts(S, 0, 8.6, -1, t, 4)
        return S, snow_sky(T), 'night'
    if si == 7:
        S = mk((lerp(-2, 2, p), 3.6, 9.0), (lerp(-2, 2, p), 2.4, -2), t, False); street(S, t, False)
        for k, (gx, gz) in enumerate(YARD[:8] + [(-9, -1), (9, -1), (-11, 0.5), (11, 0.5)]):
            gnome(S, (gx, 0, gz), t, k, 1.1, alive=True, mood='happy')
            S.glow((gx, 1.4, gz+0.1), 2.2, [(255,120,120), (255,230,120), (130,210,255), (160,255,160)][k % 4], 0.95)
        return S, snow_sky(T), 'night'
    if si == 8:
        S = mk((0.4, 3.0, lerp(7.6, 6.8, ease(p))), (0.4, 2.6, -1), t); street(S, t)
        wink = (t % 1.6) > 1.0
        gnome(S, (1.6, 0, -0.6), t, 0, 1.5, alive=True, mood='happy' if wink else 'calm')
        kid(S, (-1.4, 0, 0.6), t, 1.1, anim='wave', mood='smug', phase=0.3, **HERO)
        if wink: S.add((1.6, 5.4, -0.5), _big, text="wink!", s=0.35, col=(255,236,140))
        return S, summer_sky(T), 'sum'
    S = mk((0, 3.4, lerp(8.0, 7.4, ease(p))), (0.2, 3.4, -1), t); street(S, t)
    for k, gx in enumerate((-3.0, 3.2)): gnome(S, (gx, 0, -1.0), t, k, 1.2, alive=True, mood='happy')
    S.add((1.4, 0.0, 0.4), _gnome, s=0.75, t=t, baby=True, mood='happy')
    kid(S, (-0.8, 0, 0.6), t, 1.15, anim='cheer', mood='joy', phase=0.3, **HERO)
    return S, summer_sky(T), 'sum'

def frame(si, t, p): return frame_generic(__import__(__name__), si, t, p)
def ending(img, t):
    chips(img, t, [("Gnorman", (255,180,160)), ("Sparkles", (255,230,140)), ("Pickles", (180,230,160)), ("Captain Beard", (170,220,255)), ("Tiny Tim", (255,200,230)), ("Bob", (210,190,255))])
TESTPTS = [(0, 0.0), (0, 1.6), (1, 1.2), (2, 0.6), (2, 1.8), (2, 3.2), (3, 1.4), (4, 1.4), (5, 0.6), (5, 2.6), (6, 1.4), (7, 1.4), (8, 1.4), (9, 2.4)]

def audio():
    A = Audio(__import__(__name__)); S_ = START; tot = A.total
    sc = [659.3, 784, 880, 987.8, 1174.7, 1318.5]
    groove(A, 0, S_[3], sc, [82.4, 110, 98, 82.4], 120, [[0,-1,2,-1,4,-1,2,-1,3,-1,1,-1,2,-1,-1,-1]], v=0.09)
    for k in range(4): pop(A, 0.2+k*0.12, 0.2)
    for j, f in enumerate((784, 988)): ding(A, S_[1]+0.4+j*0.15, f, 0.14)
    for k in range(3): pop(A, S_[2]+k*DUR[2]/3+0.05, 0.35); ding(A, S_[2]+k*DUR[2]/3+0.1, [988, 1175, 1568][k], 0.12)
    tension(A, S_[3], S_[4]+0.4, 73.4, 0.12)
    for k in range(int(DUR[3]/0.8)):
        for j in range(2):
            q = ar(0.04); A.put(A.sfx, np.sin(2*np.pi*900*q)*np.exp(-q*120)*0.35, S_[3]+k*0.8+j*0.12)
    for q in range(12):
        k = ar(0.05); A.put(A.sfx, hp(A.rng.standard_normal(len(k)), 3000)*0.1, S_[4]+0.3+q*0.12)
    for i, f in enumerate((440, 415, 392, 370)): A.put(A.mus, pluck(f, 0.9, 0.08), S_[5]+0.2+i*0.4)
    groove(A, S_[6], tot, sc, [82.4, 110, 98, 82.4], 126,
           [[0,-1,2,-1,3,-1,4,-1,5,-1,4,-1,3,-1,2,-1], [3,-1,4,-1,5,-1,4,-1,3,-1,2,-1,0,-1,2,-1]], v=0.11)
    cheer(A, S_[6]+0.3, DUR[6]-0.4)
    for k in range(int(DUR[7]/0.3)): ding(A, S_[7]+k*0.3, [1568, 1975.5, 2349.3, 1975.5][k % 4], 0.06)
    pop(A, S_[8]+1.0, 0.25)
    for j, f in enumerate((1318.5, 1568, 1975.5)): ding(A, S_[9]+0.5+j*0.12, f, 0.16)
    finish_audio(A, f"{V3}/gnome_mix.wav")

if __name__ == "__main__": main(__import__(__name__))
