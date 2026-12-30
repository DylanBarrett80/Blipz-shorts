import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'engine'))
from common3 import *
from common3 import _fn, _char, _tag, _dot, _star, _heart, _big
from bubble_script import SCRIPT
from snowball import draw_dog, draw_tophat
NAME = 'bubble'
CAPS = [l for l, _ in SCRIPT]
HOT = {"bath", "bubbles", "float", "away.", "ME", "tub!", "Mayor.", "Grandma.", "dog!", "water", "tower.", "shook,", "HIC!",
       "tiny", "baby", "hippo,", "hiccups!", "hiccup", "bubble", "grabbed", "someone!", "whole", "town", "BOO,", "popped",
       "bath", "night.", "YOU", "hiccups?"}
DUR = durations(NAME, 10, [3.2, 2.8, 3.8, 2.8, 2.8, 3.0, 3.4, 3.2, 2.8, 3.4])
START = list(np.cumsum([0]+DUR[:-1]))
HERO = dict(shirt=(250,160,60), hat=None, hair=(110,60,35))
GRAN = dict(shirt=(176,120,206), hat=None, hair=(236,236,244))
MAYOR = dict(shirt=(70,70,110), hat=None, hair=(200,200,210))
TOWN = [dict(shirt=(120,200,120), hat='beanie', hatcol=(250,200,60), hair=(235,200,90)),
        dict(shirt=(150,120,230), hat=None, hair=(40,35,45)),
        dict(shirt=(240,110,130), hat='cap', hatcol=(90,150,240), hair=(180,80,50)),
        dict(shirt=(90,200,200), hat=None, hair=(60,40,30))]

def draw_bubble(d, x, y, U, r=2.0, t=0.0):
    R = r*U*(1+0.03*math.sin(t*5)); lw = max(3, int(U*0.07))
    d.ellipse([x-R, y-R, x+R, y+R], outline=(160,210,255), width=lw)
    for j, c in enumerate(((255,150,200), (255,230,140), (150,240,200))):
        a0 = (t*60+j*40) % 360
        d.arc([x-R*0.9, y-R*0.9, x+R*0.9, y+R*0.9], a0, a0+50, fill=c, width=max(2, lw-1))
    d.ellipse([x-R*0.6, y-R*0.72, x-R*0.25, y-R*0.45], fill=(255,255,255))
    d.ellipse([x-R*0.18, y-R*0.8, x-R*0.06, y-R*0.68], fill=(255,255,255))
_bub = _fn(draw_bubble)
_dogf = _fn(draw_dog); _top = _fn(draw_tophat)

def draw_tower(d, x, y, U, t=0.0, shake=0.0):
    lw = max(3, int(U*0.05)); x = x+shake*math.sin(t*60)*0.12*U
    leg = (120,140,170)
    for lx in (-1.6, -0.55, 0.55, 1.6):
        d.line([x+lx*U, y-8.0*U, x+lx*1.25*U, y], fill=OL, width=lw*4); d.line([x+lx*U, y-8.0*U, x+lx*1.25*U, y], fill=leg, width=lw*2)
    for yy in (-2.5, -5.0):
        d.line([x-1.9*U, y+yy*U, x+1.9*U, y+yy*U], fill=leg, width=lw*2)
    rr(d, x-2.3*U, y-11.2*U, x+2.3*U, y-7.8*U, 0.3*U, (160,206,236), lw, shade=True, gloss=False)
    d.rectangle([x-2.3*U+lw, y-8.6*U, x+2.3*U-lw, y-8.3*U], fill=(120,170,210))
    nametag(d, x, y-9.6*U, U*1.0, "BLIPZ", (255,246,214))
_tower = _fn(draw_tower)
def _tank_rim(d, x, y, k, s=1.0, t=0.0, shake=0.0):
    U = k*s; x = x+shake*math.sin(t*60)*0.12*U; lw = max(3, int(U*0.05))
    rr(d, x-2.3*U, y-11.2*U, x+2.3*U, y-9.9*U, 0.2*U, (160,206,236), lw, shade=False, gloss=False)

def draw_hippo(d, x, y, U, t=0.0, mood='calm', hic=0.0):
    lw = max(3, int(U*0.06)); c = (176,156,214); bel = (240,190,214)
    y = y-hic*0.25*U
    ell(d, x-1.4*U, y-2.0*U, x+1.4*U, y, c, lw); ell(d, x-0.8*U, y-1.4*U, x+0.8*U, y-0.1*U, bel, max(2, lw-1))
    hx, hy = x, y-2.6*U
    for sg in (-1, 1): ell(d, hx+sg*0.75*U-0.22*U, hy-1.35*U, hx+sg*0.75*U+0.22*U, hy-0.95*U, c, lw)
    ell(d, hx-1.0*U, hy-1.2*U, hx+1.0*U, hy+0.2*U, c, lw)
    ell(d, hx-1.25*U, hy-0.3*U, hx+1.25*U, hy+0.95*U, shd(c, 1.06), lw)
    for sg in (-1, 1):
        d.ellipse([hx+sg*0.45*U-0.12*U, hy-0.05*U, hx+sg*0.45*U+0.12*U, hy+0.15*U], fill=shd(c, 0.6))
        ex, ey = hx+sg*0.42*U, hy-0.6*U; r = 0.2*U
        if mood == 'happy': d.arc([ex-r, ey-r*0.8, ex+r, ey+r], 200, 340, fill=K, width=lw+1)
        else:
            rs = r*(1.4 if mood == 'shock' else 1.0)
            d.ellipse([ex-rs, ey-rs*1.2, ex+rs, ey+rs*1.2], fill=K); d.ellipse([ex-rs*0.55, ey-rs*0.85, ex-rs*0.05, ey-rs*0.3], fill=(255,255,255))
        d.ellipse([ex+sg*0.25*U-0.17*U, ey+0.45*U, ex+sg*0.25*U+0.17*U, ey+0.6*U], fill=(255,160,190))
    my = hy+0.55*U
    if hic > 0.3: d.ellipse([hx-0.3*U, my-0.15*U, hx+0.3*U, my+0.3*U], fill=(120,40,70), outline=OL, width=lw)
    elif mood == 'shock': d.ellipse([hx-0.22*U, my-0.1*U, hx+0.22*U, my+0.3*U], fill=(120,40,70), outline=OL, width=lw)
    else: d.chord([hx-0.4*U, my-0.15*U, hx+0.4*U, my+0.25*U], 0, 180, fill=(120,40,70), outline=OL)
_hippo = _fn(draw_hippo)
def hic_amt(t, period=0.9, off=0.2):
    q = (t-off) % period
    return max(0, 1-q*5) if t > off else 0.0

_snowh = _fn(draw_snowhouse); _pine = _fn(draw_snowpine)
def day_ground(cx, cz, par): return (246,250,255) if par else (232,238,252)
def night_ground(cx, cz, par): return (206,214,246) if par else (194,204,240)
def street(S, t, day=True, tower=False):
    S.hills([(-100, (214,228,250) if day else (150,160,210), 20, 1), (-80, (232,240,255) if day else (180,190,230), 12, 2)])
    S.ground(day_ground if day else night_ground, size=2.0, n=24)
    walls = [(250,190,190), (250,230,160), (170,210,250), (190,240,200), (230,200,250)]
    for i, x in enumerate((-15, -7.5, 0, 7.5, 15)):
        if tower and x == 0: continue
        S.add((x, 0, -8), _snowh, wall=walls[i], warm=not day)
    for x in (-19, 19): S.add((x, 0, -5), _pine, s=1.0)
def mk(cam, tgt, t, day=True):
    if day: return Scene(cam, tgt, t, amb=(255,253,250), haze=(214,230,250), rain=0.0)
    return Scene(cam, tgt, t, amb=(232,230,255), haze=(70,70,130), rain=0.0)
def inbub(S, pos, t, s=1.0, who=None, look=None, mood='shock', anim='flail', phase=0.3, dog=False, top=False):
    x, y, z = pos; bob = math.sin(t*2.2+phase)*0.2
    if dog: S.add((x-0.4*s, y+bob, z), _dogf, s=s, t=t, shock=True)
    else:
        kid(S, (x, y+bob, z), t, s, anim=anim, mood=mood, phase=phase, **who)
        if top: S.add((x, y+bob+3.0*s, z+0.05), _top, s=s)
    S.add((x, y+bob+1.6*s, z+0.3), _bub, s=s, r=2.05, t=t+phase)

def build(si, t, p):
    T = START[si]+t
    if si == 0:
        S = mk((lerp(-0.3, 0.3, p), 4.6, lerp(10.0, 9.2, ease(p))), (0, 5.0, -1), t); street(S, t)
        inbub(S, (0.2, 2.6+t*0.5, 0.8), t, 1.0, HERO)
        for k, (bx, bz) in enumerate(((-4.0, -2.0), (3.8, -1.6), (-2.6, -3.6), (5.4, -4.0))):
            S.add((bx, ((t*1.2+k*2.1) % 8)+1.0, bz), _bub, s=0.5, r=1.4, t=t+k)
        kid(S, (-3.6, 0, -0.8), t, 1.05, anim='point', mood='shock', phase=1.0, fx=1, **TOWN[0])
        kid(S, (3.8, 0, -0.6), t, 1.05, anim='flail', mood='shock', phase=2.0, **TOWN[1])
        if t > 0.3: S.add((0.2, 10.2, 0), _big, text="?!", s=0.7, col=(255,236,140))
        return S, summer_sky(T), 'sum'
    if si == 1:
        S = mk((0.4, lerp(3.4, 5.2, p), 5.4), (0.4, lerp(3.4, 5.6, p), -4), t); street(S, t)
        y = lerp(0.6, 4.6, ease(min(1, t/DUR[1])))
        inbub(S, (0.6, y, -6.4), t, 0.95, HERO)
        if t > 0.6: S.add((-2.0, y+4.6, -6.2), _big, text="HEY!", s=0.5, col=(255,236,140))
        return S, summer_sky(T), 'sum'
    if si == 2:
        n = DUR[2]/3; seg = min(2, int(t/n)); tt = t-seg*n
        S = mk((0.2, 4.4, 7.6), (0.2, 4.6, -1), t); street(S, t)
        y = 1.6+tt*0.8
        if seg == 0: inbub(S, (0.2, y, 0), t, 1.05, MAYOR, top=True); lab = "MAYOR!"
        elif seg == 1: inbub(S, (0.2, y, 0), t, 1.05, GRAN, phase=1.0); lab = "GRANDMA!"
        else: inbub(S, (0.2, y, 0), t, 1.05, dog=True); lab = "THE DOG!"
        S.add((0.2, 7.9, 0.2), _big, text=lab, s=0.42, col=(255,236,140))
        if tt < 0.3: sparkle(S, (0.2, 3.6, 0.4), tt*3, col=(200,230,255))
        return S, summer_sky(T), 'sum'
    if si == 3:
        S = mk((lerp(-1.0, 1.0, p), 6.0, 15.0), (0, 7.4, -8), t); street(S, t, tower=True)
        S.add((0, 0, -9), _tower)
        for k in range(6):
            q = ((t*0.32+k/6) % 1.0); sd = -1 if k % 2 else 1
            sx = lerp(sd*10, sd*2.2, q); sy = lerp(3.0, 9.0, q); sz = lerp(2.0, -8.0, q)
            if k in (0, 3): inbub(S, (sx, sy, sz), t, 0.6, [HERO, GRAN][k % 2], phase=k)
            else: S.add((sx, sy+1.0, sz), _bub, s=0.6, r=1.6, t=t+k)
        return S, summer_sky(T), 'sum'
    if si == 4:
        sh = 1.0 if t > 0.5 else 0.0
        S = mk((0.4, 6.2, 13.0), (0, 7.6, -8), t); street(S, t, tower=True)
        S.add((0, 0, -9), _tower, t=t, shake=sh)
        if t > 1.2:
            q = (t-1.2)
            S.add((0.4, 11.6+q*2.4, -8.6), _bub, s=1.0, r=1.0+min(1, q*2)*0.8, t=t)
            S.add((0, 15.0, -8), _big, text="HIC!", s=1.0, col=(255,236,140))
        for k, px in enumerate((-4.6, 4.6)):
            inbub(S, (px, 4.0+math.sin(t*6)*0.6*sh, -4.0), t, 0.75, [MAYOR, GRAN][k], phase=k, top=(k == 0))
        return S, summer_sky(T), 'sum'
    if si == 5:
        S = mk((0.2, 11.2, lerp(5.6, 4.8, ease(p))), (0, 11.0, -9), t); street(S, t, tower=True)
        S.add((0, 0, -9), _tower)
        h = hic_amt(t, 0.9, 0.5)
        S.add((0, 9.8, -9.2), _hippo, s=0.9, t=t, mood='calm', hic=h)
        S.add((0, 0, -8.9), _tank_rim)
        q = ((t-0.5) % 0.9) if t > 0.5 else -1
        if q >= 0: S.add((0.6+q*1.4, 13.6+q*2.2, -8.8), _bub, s=0.5, r=0.6+q*0.8, t=t)
        if h > 0.3: S.add((-2.0, 14.6, -8.8), _big, text="hic!", s=0.45, col=(255,236,140))
        return S, summer_sky(T), 'sum'
    if si == 6:
        S = mk((lerp(1.6, 2.6, p), 5.6, 13.0), (2.2, 6.0, -5), t); street(S, t, tower=True)
        S.add((-3.0, 0, -9), _tower)
        S.add((-3.0, 9.8, -9.2), _hippo, s=0.9, t=t, hic=hic_amt(t, 1.4, 0.2)); S.add((-3.0, 0, -8.9), _tank_rim)
        for k, (px, pz) in enumerate(((3.0, -1.0), (6.0, 0.6))):
            t0 = 0.2+k*1.4; q = t-t0
            if q < 0: kid(S, (px, 0, pz), t, 1.0, anim='idle', mood='happy', phase=k, **TOWN[k+2]); continue
            fq = min(1, q/0.8)
            if fq < 1: S.add((lerp(-2.4, px, fq), lerp(12.0, 1.8, fq)+math.sin(math.pi*fq)*2, lerp(-8.8, pz, fq)), _bub, s=1.0, r=1.0+fq*1.0, t=t)
            else: inbub(S, (px, (q-0.8)*1.6, pz), t, 1.0, TOWN[k+2], phase=k)
            if fq < 1: kid(S, (px, 0, pz), t, 1.0, anim='flail', mood='shock', phase=k, **TOWN[k+2])
        return S, summer_sky(T), 'sum'
    if si == 7:
        S = mk((lerp(-0.4, 0.4, p), 6.0, 14.0), (0, 7.0, -6), t); street(S, t, tower=True)
        S.add((0, 0, -9), _tower)
        boo = t > 0.7
        S.add((0, 9.8, -9.2), _hippo, s=0.9, t=t, mood='shock' if boo and t < 2.0 else ('happy' if boo else 'calm'), hic=0 if boo else hic_amt(t, 0.9, 0.1))
        S.add((0, 0, -8.9), _tank_rim)
        for k, (px, pz) in enumerate(((-5.0, -2.0), (-2.6, -0.4), (2.6, -0.4), (5.0, -2.0))):
            kid(S, (px, 0, pz), t, 1.05, anim='flail' if boo else 'idle', mood='joy' if boo else 'focus', phase=k*1.1, fx=-1 if px > 0 else 1, **TOWN[k])
        kid(S, (0, 0, 1.4), t, 1.1, anim='flail' if boo else 'idle', mood='joy', phase=0.3, **HERO)
        if boo: S.add((0, 15.2, -6), _big, text="BOO!", s=1.1, col=(255,236,140))
        if 0.7 < t < 1.8:
            for k, bx in enumerate((-6, -3, 3, 6)): sparkle(S, (bx, 7.0+k % 2, -6), (t-0.7)*1.2, col=(200,230,255))
        if t > 1.8: hearts(S, 0, 14.0, -8.6, t, 4)
        return S, summer_sky(T), 'sum'
    if si == 8:
        S = mk((0.6, 5.4, 12.0), (0, 7.4, -7), t, False); street(S, t, False, tower=True)
        S.add((0, 0, -9), _tower)
        h = hic_amt(t, 1.6, 0.8)
        S.add((0, 9.8, -9.2), _hippo, s=0.9, t=t, mood='happy' if h < 0.3 else 'calm', hic=h)
        S.add((0, 0, -8.9), _tank_rim)
        if t > 0.8: S.add((0.6+((t-0.8) % 1.6)*0.8, 13.4+((t-0.8) % 1.6)*1.6, -8.8), _bub, s=0.4, r=0.8, t=t)
        S.glow((0, 11.0, -8.8), 5.0, (255,220,170), 0.3)
        kid(S, (2.2, 0, 1.2), t, 1.1, anim='wave', mood='smug', phase=0.3, **HERO)
        return S, snow_sky(T), 'night'
    S = mk((0, 3.6, lerp(8.0, 7.4, ease(p))), (0.4, 3.8, -1), t); street(S, t)
    S.add((2.0, 0, -0.6), _hippo, s=0.9, t=t, mood='happy')
    kid(S, (-1.4, 0, 0.6), t, 1.15, anim='cheer', mood='joy', phase=0.3, **HERO)
    S.add((-3.4, ((t*1.2) % 6)+1.5, -1.0), _bub, s=0.5, r=1.2, t=t)
    return S, summer_sky(T), 'sum'

def frame(si, t, p): return frame_generic(__import__(__name__), si, t, p)
def ending(img, t):
    chips(img, t, [("Hold my breath", (170,220,255)), ("Drink water", (180,230,160)), ("Get scared", (255,180,160)), ("Eat sugar", (255,200,230)), ("Stand on my head", (255,230,140)), ("Pickle juice", (210,190,255))])
TESTPTS = [(0, 0.0), (0, 1.6), (1, 1.4), (2, 0.6), (2, 1.9), (2, 3.2), (3, 1.4), (4, 1.6), (5, 0.6), (5, 2.0), (6, 0.8), (6, 2.4), (7, 0.4), (7, 1.4), (8, 1.4), (9, 2.4)]

def audio():
    A = Audio(__import__(__name__)); S_ = START; tot = A.total
    sc = [523.3, 587.3, 659.3, 784, 880, 1046.5]
    groove(A, 0, S_[3], sc, [65.4, 87.3, 98, 65.4], 120, [[0,-1,2,-1,4,-1,2,-1,3,-1,1,-1,2,-1,-1,-1]], v=0.09)
    def bloop(at, v=0.3, f0=500):
        q = ar(0.18); A.put(A.sfx, np.sin(2*np.pi*(f0+1400*q)*q)*np.exp(-q*14)*v, at)
    for k in range(4): bloop(0.1+k*0.3, 0.25)
    bloop(S_[1]+0.2, 0.35)
    for k in range(3): bloop(S_[2]+k*DUR[2]/3+0.05, 0.35, 400+k*150)
    for k in range(5): bloop(S_[3]+0.4+k*0.45, 0.15)
    tension(A, S_[3], S_[5]+0.5, 69.3, 0.12)
    thud(A, S_[4]+0.5, 0.5); thud(A, S_[4]+0.75, 0.4)
    def hic(at, v=0.45):
        q = ar(0.12); A.put(A.sfx, np.sin(2*np.pi*(900-600*q)*q)*np.exp(-q*30)*v, at)
    hic(S_[4]+1.2, 0.6)
    for k in range(int((DUR[5]-0.5)/0.9)+1): hic(S_[5]+0.5+k*0.9)
    for j, f in enumerate((1568, 1975.5, 2349.3)): ding(A, S_[5]+0.6+j*0.08, f, 0.12)
    groove(A, S_[6], tot, sc, [65.4, 87.3, 98, 65.4], 126,
           [[0,-1,2,-1,3,-1,4,-1,5,-1,4,-1,3,-1,2,-1], [3,-1,4,-1,5,-1,4,-1,3,-1,2,-1,0,-1,2,-1]], v=0.11)
    for k in range(2): hic(S_[6]+0.2+k*1.4); bloop(S_[6]+1.0+k*1.4, 0.3)
    cheer(A, S_[7]+0.7, DUR[7]-0.8)
    for k in range(6): pop(A, S_[7]+0.8+k*0.12, 0.25)
    hic(S_[8]+0.8, 0.3)
    for j, f in enumerate((1175, 1568, 1976)): ding(A, S_[9]+0.5+j*0.12, f, 0.16)
    finish_audio(A, f"{V3}/bubble_mix.wav")

if __name__ == "__main__": main(__import__(__name__))
