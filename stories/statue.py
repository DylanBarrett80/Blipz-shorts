import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'engine'))
from common3 import *
from common3 import _fn, _char, _tag, _dot, _star, _heart, _big
from statue_script import SCRIPT
NAME = 'statue'
CAPS = [l for l, _ in SCRIPT]
HOT = {"statue", "square", "moves", "night.", "pointing", "house!", "hid", "midnight,", "crack.", "stepped", "down,", "me!",
       "scary.", "lonely", "stone", "kid!", "ball.", "play!", "kicked", "back!", "whole", "town", "plays", "moved...", "game", "YOU"}
DUR = durations(NAME, 11, [3.4, 2.8, 2.8, 2.8, 3.0, 3.2, 3.2, 3.0, 3.0, 3.2, 3.4])
START = list(np.cumsum([0]+DUR[:-1]))
HERO = dict(shirt=(250,160,60), hat='cap', hatcol=(220,60,70), hair=(110,60,35))
STONE = dict(shirt=(162,164,182), pants=(142,144,164), skin=(184,186,200), hair=(150,152,170))
TOWN = [dict(shirt=(120,200,120), hat='beanie', hatcol=(250,200,60), hair=(235,200,90)),
        dict(shirt=(150,120,230), hat=None, hair=(40,35,45)),
        dict(shirt=(240,110,130), hat=None, hair=(180,80,50)),
        dict(shirt=(90,170,230), hat='cap', hatcol=(250,250,250), hair=(60,40,30)),
        dict(shirt=(250,220,90), hat=None, hair=(200,200,210))]
PED = (0.0, 0.0, -2.0); PH = 1.7; SS = 1.7

_bush = _fn(draw_bush2); _stree = _fn(draw_sumtree)
def _house(d, x, y, k, **kw): draw_house(d, x, y, k, **kw)
def _lamp(d, x, y, k): draw_lamp(d, x, y, k)

def draw_pedestal(d, x, y, U, plaque=True):
    lw = max(3, int(U*0.05))
    rr(d, x-1.9*U, y-0.5*U, x+1.9*U, y, 0.08*U, (150,140,150), lw, shade=True, gloss=False)
    rr(d, x-1.5*U, y-PH*U, x+1.5*U, y-0.45*U, 0.08*U, (196,190,200), lw, shade=True, gloss=False)
    rr(d, x-1.75*U, y-(PH+0.12)*U, x+1.75*U, y-(PH-0.22)*U, 0.06*U, (176,170,182), lw, shade=False, gloss=False)
    if plaque:
        rr(d, x-0.8*U, y-1.25*U, x+0.8*U, y-0.75*U, 0.05*U, (214,170,80), max(2, lw-1), shade=False, gloss=False)
        d.line([x-0.5*U, y-1.0*U, x+0.5*U, y-1.0*U], fill=(150,110,50), width=max(2, lw-1))
_ped = _fn(draw_pedestal)

def draw_cracks(d, x, y, U, amt=1.0, seed=2):
    if amt <= 0: return
    rng = np.random.default_rng(seed); lw = max(2, int(U*0.05))
    for k in range(9):
        if k/9 > amt: break
        sx = x+rng.uniform(-0.6, 0.6)*U; sy = y-rng.uniform(0.6, 3.0)*U
        pts = [(sx, sy)]
        for j in range(4):
            sx += rng.uniform(-0.22, 0.22)*U; sy += rng.uniform(0.05, 0.25)*U; pts.append((sx, sy))
        d.line(pts, fill=(70,66,84), width=lw)
        d.line([(p[0]+lw*0.6, p[1]) for p in pts], fill=(230,232,240), width=max(1, lw//2))
_cracks = _fn(draw_cracks)

def draw_ball(d, x, y, U, spin=0.0):
    lw = max(2, int(U*0.05)); r = 0.42*U
    d.ellipse([x-r-lw, y-r-lw, x+r+lw, y+r+lw], fill=OL); d.ellipse([x-r, y-r, x+r, y+r], fill=(250,250,252))
    for k in range(5):
        a = spin+2*math.pi*k/5; px, py = x+math.cos(a)*0.62*r, y+math.sin(a)*0.62*r
        d.regular_polygon((px, py, 0.2*r), 5, rotation=math.degrees(a), fill=(40,40,56))
    d.regular_polygon((x, y, 0.26*r), 5, rotation=math.degrees(spin), fill=(40,40,56))
    d.ellipse([x-0.55*r, y-0.7*r, x-0.15*r, y-0.4*r], fill=(255,255,255))
_ballf = _fn(draw_ball)

def _foot(d, x, y, k, s=1.0):
    k = k*s; d.ellipse([x-0.32*k, y-0.13*k, x+0.32*k, y+0.13*k], fill=(150,150,166))
def _tear(d, x, y, k, s=1.0, q=0.0):
    d.ellipse([x-0.09*k, y-0.13*k+q*0.5*k, x+0.09*k, y+0.13*k+q*0.5*k], fill=(130,205,255), outline=OL)

def plaza(cx, cz, par):
    if cx*cx+(cz+2)*(cz+2) < 15*15: return (214,200,186) if par else (200,186,172)
    return (120,200,96) if par else (112,190,90)
def plaza_n(cx, cz, par):
    c = plaza(cx, cz, par); return shd(c, 0.55)

_ns = {}
def night_sky(t):
    if 'b' not in _ns:
        img = gradient((16,20,60), (64,62,124)).copy(); d = ImageDraw.Draw(img); rng = np.random.default_rng(5)
        for i in range(110):
            x = rng.uniform(0, RW); y = rng.uniform(0, RH*0.6); r = rng.uniform(1.2, 3.0)
            d.ellipse([x-r, y-r, x+r, y+r], fill=(255,252,230))
        mx, my = 820, 300
        for r, c in ((150, (70,74,130)), (110, (110,114,170)), (78, (250,246,220))): d.ellipse([mx-r, my-r, mx+r, my+r], fill=c)
        _ns['b'] = img
    return _ns['b']

def square(S, t, night=False):
    S.hills([(-100, (150,200,150) if not night else (50,60,100), 20, 1), (-80, (120,190,130) if not night else (40,50,90), 12, 2)])
    S.ground(plaza_n if night else plaza, size=2.0, n=22)
    walls = [(250,190,190), (250,230,160), (190,240,200), (230,200,250), (250,210,170), (170,210,250)]
    roofs = [(200,90,90), (220,150,70), (80,160,110), (150,100,200), (210,120,80), (80,110,200)]
    for i, x in enumerate((-22, -13, -4.5, 4.5, 13, 22)):
        S.add((x, 0, -17), _house, w=6, h=4.2, wall=walls[i], roof=roofs[i], warm=night)
    for x in (-17, 17): S.add((x, 0, -9), _stree, s=1.2)
    for x in (-7, 7):
        S.add((x, 0, -4), _lamp)
        if night: S.glow((x, 4.9, -4), 3.2, (255,220,150), 0.75)

def statue(S, pos, t, anim='wave', mood='happy', alive=False, cracks=0.0, phase=0.4, fx=1, shake=0.0):
    x, y, z = pos
    x += shake*math.sin(t*60)*0.06
    if y < 0.6: S.shadow((x, 0, z), 0.85*SS)
    S.add((x, y, z), _char, s=SS, t=t if alive else 0.0, anim=anim, mood=mood, phase=phase, fx=fx, **STONE)
    if cracks > 0: S.add((x, y, z+0.05), _cracks, s=SS, amt=cracks)

def mk(cam, tgt, t, night=False):
    if night: return Scene(cam, tgt, t, amb=(178,182,236), haze=(40,40,80), rain=0.0)
    return Scene(cam, tgt, t, amb=(255,252,244), haze=(200,226,250), rain=0.0)

def ball_arc(a, b, q, h=2.4):
    q = min(1, max(0, q))
    return (lerp(a[0], b[0], q), lerp(a[1], b[1], q)+math.sin(math.pi*q)*h, lerp(a[2], b[2], q))

def build(si, t, p):
    T = START[si]+t
    if si == 0:
        S = mk((lerp(-0.6, 0.3, p), 4.4, lerp(10.5, 9.4, ease(p))), (0, 4.4, -2), t); square(S, t)
        S.add(PED, _ped); statue(S, (0, PH, -2.0), t, anim='flail', mood='smug')
        for k, (fx_, fz) in enumerate(((-0.6, -0.3), (-0.2, 0.4), (0.3, 1.1))): S.add((fx_+1.6, 0.02, fz), _foot, s=1.0)
        for k, (px, pz) in enumerate(((-4.0, 0.6), (-2.9, 2.6), (2.9, 2.6), (4.0, 0.6))):
            kid(S, (px, 0, pz), t, 1.1, anim='flail', mood='shock', phase=k*1.3, **TOWN[k])
        if t > 0.3: S.add((0.0, 10.6, -1.6), _big, text="?!", s=0.9, col=(255,236,140))
        return S, summer_sky(T), 'sum'
    if si == 1:
        S = mk((lerp(3.4, 4.2, p), 4.4, 9.6), (4.4, 4.0, -3.5), t); square(S, t)
        S.add((8.6, 0, -8.5), _house, w=6, h=4.2, wall=(170,210,250), roof=(80,110,200), warm=False)
        S.add((8.0, 9.4, -8.4), _tag, text="MY HOUSE", s=1.2, col=(255,236,140))
        S.add(PED, _ped); statue(S, (0, PH, -2.0), t, anim='point', mood='focus', fx=1)
        kid(S, (6.0, 0, 0.8), t, 1.15, anim='flail', mood='shock', phase=0.3, **HERO)
        for k in range(4):
            q = ((t*0.9+k*0.25) % 1.0)
            S.add((lerp(3.4, 9.0, q), lerp(5.2, 6.4, q), lerp(-2.0, -7.5, q)), _dot, size=0.12, col=(255,236,140))
        return S, summer_sky(T), 'sum'
    if si == 2:
        S = mk((lerp(4.2, 3.6, p), 2.8, lerp(9.0, 8.2, ease(p))), (0.8, 3.6, -2), t, night=True); square(S, t, True)
        S.add(PED, _ped); statue(S, (0, PH, -2.0), t, anim='point', mood='focus')
        S.glow((0, 5.5, -2.0), 7.0, (180,190,255), 0.35)
        kid(S, (3.0, 0, 1.2), t, 1.0, anim='reach', mood='focus', phase=0.3, look=-1, fx=-1, **HERO)
        S.add((2.0, 0, 1.6), _bush, s=1.15)
        return S, night_sky(T), 'night'
    if si == 3:
        S = mk((lerp(-0.4, 0.4, p), 6.6, lerp(7.0, 6.2, ease(p))), (0, 6.2, -2), t, night=True); square(S, t, True)
        amt = ease(min(1, t/(DUR[3]*0.85)))
        S.add(PED, _ped); statue(S, (0, PH, -2.0), t, anim='point', mood='focus', cracks=amt, shake=amt)
        S.glow((0, 6.0, -2.0), 6.0, (180,190,255), 0.4)
        rng = np.random.default_rng(int(t*10))
        for k in range(int(amt*10)):
            S.add((rng.uniform(-1.3, 1.3), PH+rng.uniform(0.5, 5.0)-((t*2) % 1.0), -1.6), _dot, size=0.07, col=(200,200,214))
        return S, night_sky(T), 'night'
    if si == 4:
        S = mk((lerp(1.0, 1.6, p), 4.0, 10.0), (0.8, 3.6, -1), t, night=True); square(S, t, True)
        q = ease(min(1, max(0, (t-0.3)/0.8)))
        y = PH*(1-q)+math.sin(math.pi*q)*1.2; z = lerp(-2.0, 0.0, q)
        S.add(PED, _ped); statue(S, (0, y, z), t, anim='hands' if q < 1 else 'idle', mood='focus', alive=True, cracks=0.4)
        if 1.1 < t < 1.6:
            for k in range(8):
                a = 2*math.pi*k/8; r = (t-1.1)*5
                S.add((math.cos(a)*r, 0.3, math.sin(a)*r*0.6), _dot, size=0.14, col=(200,196,210))
        kid(S, (3.4, 0, 2.2), t, 1.0, anim='flail', mood='shock', phase=0.3, fx=-1, **HERO)
        if t > 1.2: S.add((3.4, 4.7, 2.3), _big, text="!!!", s=0.55, col=(255,236,140))
        return S, night_sky(T), 'night'
    if si == 5:
        S = mk((0.6, 3.8, lerp(9.0, 8.2, ease(p))), (0.6, 3.8, -1), t, night=True); square(S, t, True)
        S.add(PED, _ped)
        statue(S, (-0.6, 0, 0.0), t, anim='sad', mood='sad', alive=True, cracks=0.3)
        q = (t*0.9) % 1.0
        S.add((-0.6+0.2*SS, 2.6*SS, 0.1), _tear, s=1.0, q=q)
        S.add((-0.6-0.2*SS, 2.6*SS, 0.1), _tear, s=1.0, q=(q+0.5) % 1)
        relax = t > DUR[5]*0.45
        kid(S, (2.6, 0, 1.2), t, 1.0, anim='hands' if relax else 'flail', mood='sad' if relax else 'shock', phase=0.3, **HERO)
        return S, night_sky(T), 'night'
    if si == 6:
        S = mk((lerp(0.2, 0.8, p), 3.4, 9.2), (0.6, 3.2, -1), t, night=True); square(S, t, True)
        S.add(PED, _ped)
        statue(S, (-1.6, 0, -0.2), t, anim='point', mood='happy', alive=True, fx=1, cracks=0.3)
        S.add((1.2, 0.42, 1.2), _ballf, s=1.0, spin=t*0.5)
        S.shadow((1.2, 0, 1.2), 0.45)
        kid(S, (2.8, 0, 0.8), t, 1.0, anim='point' if t < DUR[6]*0.5 else 'cheer', mood='shock' if t < DUR[6]*0.5 else 'joy', fx=-1, phase=0.3, **HERO)
        if t > DUR[6]*0.5: hearts(S, -1.6, 6.8, -0.1, t, 3)
        return S, night_sky(T), 'night'
    if si == 7:
        S = mk((lerp(0.0, 0.6, p), 4.2, 10.4), (0.3, 3.6, -1), t, night=True); square(S, t, True)
        S.add(PED, _ped)
        A_ = (2.4, 0.42, 1.0); B_ = (-1.6, 0.42, -0.4)
        if t < 1.3: bp = ball_arc(A_, B_, (t-0.3)/1.0)
        else: bp = ball_arc(B_, A_, (t-1.4)/1.0, 3.0)
        statue(S, (-2.2, 0, -0.6), t, anim='cheer' if t > 1.3 else 'hands', mood='joy', alive=True, cracks=0.3)
        kid(S, (3.0, 0, 1.0), t, 1.0, anim='cheer' if t > 0.4 else 'run', mood='joy', phase=0.3, **HERO)
        S.add(bp, _ballf, s=1.0, spin=t*8); S.shadow((bp[0], 0, bp[2]), 0.4)
        for tt, pos in ((0.32, A_), (1.32, B_), (2.42, A_)):
            if tt < t < tt+0.6: sparkle(S, pos, (t-tt)*1.6, col=(255,240,180))
        return S, night_sky(T), 'night'
    if si == 8:
        S = mk((lerp(-0.8, 0.8, p), 4.6, 11.2), (0, 4.0, -1.5), t, night=True); square(S, t, True)
        S.add(PED, _ped)
        statue(S, (-0.4, 0, -1.0), t, anim='cheer', mood='joy', alive=True)
        pos = [(-4.2, 0.6), (-2.6, 2.4), (2.4, 2.2), (4.2, 0.4), (5.8, -1.6)]
        for k, (px, pz) in enumerate(pos):
            kid(S, (px, 0, pz), t, 1.05, anim='cheer' if k % 2 else 'run', mood='joy', phase=k*1.1, **TOWN[k])
        kid(S, (1.0, 0, 3.4), t, 1.0, anim='cheer', mood='joy', phase=0.3, **HERO)
        bq = (t*0.7) % 1.0
        bp = ball_arc((-4.0, 0.42, 1.0), (4.0, 0.42, 1.0), bq if int(t*0.7) % 2 == 0 else 1-bq, 5.0)
        S.add(bp, _ballf, s=1.0, spin=t*8); S.shadow((bp[0], 0, bp[2]), 0.4)
        if t > 1.0: hearts(S, -0.4, 7.8, -0.8, t, 4)
        return S, night_sky(T), 'night'
    if si == 9:
        S = mk((lerp(0.8, 1.4, p), 4.8, lerp(10.6, 9.6, ease(p))), (0.8, 4.6, -2), t); square(S, t)
        S.add(PED, _ped); statue(S, (0, PH, -2.0), t, anim='wave', mood='smug')
        S.add((0.9, PH+0.42, -1.6), _ballf, s=0.9)
        kid(S, (3.2, 0, 1.4), t, 1.05, anim='wave', mood='smug', phase=0.3, **HERO)
        if (t % 2.0) > 1.3: S.add((0.6, 8.2, -1.6), _big, text="wink!", s=0.45, col=(255,236,140))
        return S, summer_sky(T), 'sum'
    S = mk((0, 4.0, lerp(9.6, 8.8, ease(p))), (0.4, 4.0, -1.5), t); square(S, t)
    S.add(PED, _ped)
    statue(S, (-1.4, 0, -0.4), t, anim='cheer', mood='joy', alive=True)
    kid(S, (1.8, 0, 0.6), t, 1.1, anim='cheer', mood='joy', phase=0.3, **HERO)
    S.add((0.4, 0.42, 1.6), _ballf, s=1.0, spin=t)
    return S, summer_sky(T), 'sum'

def frame(si, t, p): return frame_generic(__import__(__name__), si, t, p)
def ending(img, t):
    chips(img, t, [("Soccer", (180,230,160)), ("Tag", (255,190,150)), ("Hide and seek", (200,190,255)), ("Freeze tag", (170,220,255)), ("Catch", (255,230,140)), ("Tug of war", (255,180,200))])
TESTPTS = [(0, 0.0), (0, 1.6), (1, 1.2), (2, 1.4), (3, 0.5), (3, 2.4), (4, 0.6), (4, 1.6), (5, 0.6), (5, 2.4), (6, 0.8), (6, 2.6), (7, 0.9), (7, 2.0), (8, 1.5), (9, 1.2), (10, 2.4)]

def audio():
    A = Audio(__import__(__name__)); S_ = START; tot = A.total
    sc = [523.3, 587.3, 659.3, 784, 880, 1046.5]
    groove(A, 0, S_[2], sc, [65.4, 87.3, 98, 65.4], 112, [[0,-1,2,-1,4,-1,2,-1,3,-1,1,-1,2,-1,-1,-1]], v=0.08)
    pop(A, 0.2, 0.35); for_ = None
    for j, f in enumerate((784, 988)): ding(A, S_[1]+0.3+j*0.15, f, 0.14)
    tension(A, S_[2], S_[5]+0.2, 69.3, 0.13)
    for q in range(9):
        k = ar(0.12); at = S_[3]+0.3+q*0.28
        A.put(A.sfx, hp(A.rng.standard_normal(len(k)), 1800)*np.exp(-k*30)*0.35, at)
    riser(A, S_[4], 1.1, 0.25); thud(A, S_[4]+1.1, 0.8)
    for i, f in enumerate((440, 415, 392, 370)): A.put(A.mus, pluck(f, 0.9, 0.08), S_[5]+0.2+i*0.4)
    for j, f in enumerate((784, 988, 1175)): ding(A, S_[6]+DUR[6]*0.5+j*0.1, f, 0.15)
    groove(A, S_[7], tot, sc, [65.4, 87.3, 98, 65.4], 120,
           [[0,-1,2,-1,3,-1,4,-1,5,-1,4,-1,3,-1,2,-1], [3,-1,4,-1,5,-1,4,-1,3,-1,2,-1,0,-1,2,-1]], v=0.11)
    for at in (S_[7]+0.3, S_[7]+1.4, S_[7]+2.4): thud(A, at, 0.35); pop(A, at, 0.3)
    cheer(A, S_[8]+0.3, DUR[8]-0.5)
    pop(A, S_[9]+1.3, 0.3)
    for j, f in enumerate((1175, 1568, 1976)): ding(A, S_[10]+0.8+j*0.12, f, 0.16)
    finish_audio(A, f"{V3}/statue_mix.wav")

if __name__ == "__main__": main(__import__(__name__))
