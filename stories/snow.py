import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'engine'))
from common3 import *
from common3 import _fn, _char, _tag, _dot, _star, _heart, _big
from snow_script import SCRIPT
NAME = 'snow'
CAPS = [l for l, _ in SCRIPT]
HOT = {"snowmen", "closer", "move.", "move", "window.", "awake.", "midnight,", "footsteps.", "huge", "yeti.", "wall.", "blizzard", "warm.", "protecting", "own.", "inside?"}
DUR = durations(NAME, 13, [4.6, 2.6, 3.3, 2.4, 3.0, 2.8, 2.8, 3.0, 2.4, 3.8, 2.9, 2.8, 3.6])
START = list(np.cumsum([0]+DUR[:-1]))
IVY = dict(shirt=(80,190,200), hat='beanie', hatcol=(240,120,170), hair=(110,70,40))
WALLS = [(200,112,104), (214,184,124), (116,148,208), (124,188,154), (198,126,176), (214,204,134)]
_sm = _fn(draw_snowman); _yeti = _fn(draw_yeti); _pine = _fn(draw_snowpine); _sh = _fn(draw_snowhouse); _fp = _fn(draw_footprint); _ig = _fn(draw_igloo)
def _lamp(d, x, y, k): draw_lamp(d, x, y, k)
def _windline(d, x, y, k, t=0.0, L=3.0):
    d.line([x-L*k, y, x+L*k, y+0.2*k], fill=(230,240,255), width=max(2, int(k*0.06)))

def ground_fn(path=True):
    def fn(cx, cz, par):
        if path and abs(cx) < 2.3 and cz > -12: return (214,224,246) if par else (206,218,242)
        return (236,242,252) if par else (228,236,250)
    return fn
def town(S, t, glow=1.0, snowmen=True, step=0):
    S.hills([(-100, (40,52,96), 26, 1), (-82, (60,74,124), 18, 2), (-66, (90,104,156), 10, 3)])
    for i, x in enumerate((-22, -13.5, -5, 5, 13.5, 22)):
        S.add((x, 0, -14), _sh, wall=WALLS[i], warm=True)
        for sg in (-1, 1): S.glow((x+sg*1.9, 2.5, -13.5), 2.8, (255,200,110), 0.8*glow)
        if snowmen:
            z = -9.5+step*2.0
            S.shadow((x+2.0, 0, z), 0.9); S.add((x+2.0, 0, z), _sm, s=0.8, scarf=[(220,60,70), (70,150,230), (250,200,60), (120,200,120), (200,110,220), (250,150,70)][i])
    for x, z, s_ in ((-26, -6, 1.2), (26, -6, 1.2), (-18, -20, 1.4), (18, -20, 1.4), (-9, -22, 1.1), (9, -22, 1.3)): S.add((x, 0, z), _pine, s=s_)
    for x in (-8.5, 8.5):
        S.add((x, 0, -6.5), _lamp); S.glow((x, 4.8, -6.5), 3.4, (255,220,150), 0.8)
def mk(cam, tgt, t, storm=0.0):
    return Scene(cam, tgt, t, amb=lerpc((176,186,232), (190,196,214), storm), haze=lerpc((60,74,124), (190,196,214), storm), rain=0.0)

def build(si, t, p):
    T = START[si]+t
    if si == 0:
        a = lerp(-0.4, 0.3, ease(p)); S = mk((math.sin(a)*14, 3.8, math.cos(a)*14), (0, 2.6, -4), t)
        S.ground(ground_fn()); town(S, t, step=min(1.0, max(0.0, (t-2.4)*3)) * 1.0); snowfall(S, t)
        return S, snow_sky(T), 'snow'
    if si == 1:
        S = mk((lerp(-1, 1, ease(p)), 2.6, 11.5), (0, 2.3, 0), t); S.ground(ground_fn()); town(S, t, snowmen=False); snowfall(S, t)
        for j, x in enumerate((-4.5, 0.2, 4.6)):
            look = 0.3 if (t*1.3+j) % 2 < 1 else -0.3
            S.shadow((x, 0, 1.0), 0.9); S.add((x, 0, 1.0), _sm, s=1.0, scarf=[(220,60,70), (70,150,230), (250,200,60)][j], lean=look*0.15)
        wx = lerp(-9, 9, p)
        kid(S, (wx, 0, 4.0), t, 1.0, shirt=(200,110,90), hat='beanie', hatcol=(70,150,230), anim='walk', mood='happy', phase=1.0, fx=1)
        kid(S, (-wx*0.7, 0, -2.5), t, 0.95, shirt=(130,110,200), hat='beanie', hatcol=(250,200,60), anim='walk', mood='happy', phase=2.0, fx=-1)
        return S, snow_sky(T), 'snow'
    if si == 2:
        S = mk((0, 3.2, lerp(9.5, 8.0, ease(p))), (0, 3.2, -4), t); S.ground(ground_fn(False))
        S.hills([(-100, (40,52,96), 26, 1)])
        S.add((0, 0, -6.0), _sh, wall=(116,148,208), warm=True); S.glow((-1.9, 2.5, -5.5), 2.8, (255,200,110), 0.9); S.glow((1.9, 2.5, -5.5), 2.8, (255,200,110), 0.9)
        kid(S, (1.9, 0.7, -5.95), t, 0.55, shadow=False, anim='idle', mood='shock' if t > 0.9 else 'calm', phase=0.3, **IVY)
        z = -4.0 if t > 0.7 else -3.0
        S.shadow((1.9, 0, z), 1.0); S.add((1.9, 0, z), _sm, s=1.2, scarf=(220,60,70), lean=-0.1)
        snowfall(S, t, 60)
        if t > 0.9: S.add((-1.8, 6.6, -5.0), _big, text="!!", s=0.9, col=(255,120,110))
        return S, snow_sky(T), 'snow'
    if si == 3:
        S = mk((0.4, 2.6, lerp(10.0, 8.6, ease(p))), (0, 2.2, 1.0), t); S.ground(ground_fn()); town(S, t, snowmen=False); snowfall(S, t)
        kid(S, (0, 0, 2.5), t, 1.3, anim='hands', mood='focus', phase=0.3, **IVY)
        S.add((1.6*1.3, 1.9*1.3, 2.6), _fn(lambda d, x, y, U: (rr(d, x-0.25*U, y-0.5*U, x+0.25*U, y+0.1*U, 0.08*U, (255,214,110), max(2, int(U*0.05)), shade=False, gloss=False))), s=1.3)
        S.glow((2.1, 2.3, 2.6), 3.2, (255,214,130), 0.8)
        return S, snow_sky(T), 'snow'
    if si == 4:
        steps = [0.5, 1.3, 2.1]; sh = 0.0
        for st_ in steps:
            if t > st_: sh = max(sh, 0.16*math.exp(-(t-st_)*6)*math.sin((t-st_)*60))
        S = mk((sh, 2.4+sh, 10.0), (0, 1.8, 0), t); S.ground(ground_fn()); town(S, t, snowmen=False); snowfall(S, t)
        for k, st_ in enumerate(steps):
            if t > st_: S.add((-5+k*3.6, 0.02, -1.0+k*0.4), _fp, s=1.6)
        kid(S, (2.4, 0, 3.4), t, 1.2, anim='idle', mood='scared', phase=0.3, look=-1, **IVY)
        if t > 0.5: S.add((-1.5, 6.0, 0.0), _big, text="THUMP", s=0.5+0.1*math.sin(t*12), col=(220,236,255))
        return S, snow_sky(T), 'snow'
    if si == 5:
        S = mk((0, 3.0, 13.0), (0, 4.6, -2), t); S.ground(ground_fn()); town(S, t, snowmen=False, glow=0.6); snowfall(S, t)
        yx = lerp(-9, 7, p)
        S.shadow((yx, 0, -3.0), 2.6); S.add((yx, 0, -3.0), _yeti, s=0.75, t=t, mood='scary', carry=True)
        S.add((yx, 8.6, -2.9), _sm, s=0.6, scarf=(70,150,230))
        kid(S, (-3.8, 0, 3.6), t, 1.1, anim='idle', mood='shock', phase=0.3, look=1, back=False, **IVY)
        return S, snow_sky(T), 'snow'
    if si == 6:
        z = lerp(7.0, -1.0, p); S = mk((0.5, 2.8, z+8.0), (0, 2.2, z-6), t); S.ground(ground_fn(False))
        S.hills([(-100, (40,52,96), 26, 1), (-82, (60,74,124), 18, 2)])
        for k in range(12): S.add((0.8*(1 if k % 2 else -1), 0.02, 8-k*2.6), _fp, s=1.6)
        for x, zz, s_ in ((-7, -4, 1.3), (7, -6, 1.4), (-6, -14, 1.5), (6, -16, 1.3), (-8, 4, 1.2), (8, 2, 1.3)): S.add((x, 0, zz), _pine, s=s_)
        kid(S, (0.2, 0, z), t, 1.2, anim='walk', mood='scared', phase=0.3, back=True, **IVY)
        snowfall(S, t)
        return S, snow_sky(T), 'snow'
    if si in (7, 9):
        storm = 0.0 if si == 7 else 0.85
        S = mk((lerp(-1.5, 1.0, ease(p)), 3.2, 15.0), (0, 4.0, -2), t, storm=storm*0.6) if si == 7 else mk((lerp(-1.0, 1.0, ease(p)), 7.5, 15.5), (0, 2.6, -7), t, storm=0.5); S.ground(ground_fn(False))
        S.hills([(-100, (40,52,96), 26, 1), (-82, (60,74,124), 18, 2)])
        for i, x in enumerate(range(-12, 13, 3)):
            if si == 7 and x > 3: continue
            S.shadow((x, 0, -4.0), 0.9); S.add((x, 0, -4.0), _sm, s=0.95, scarf=[(220,60,70), (70,150,230), (250,200,60), (120,200,120), (200,110,220)][i % 5], tiny=(i % 2 == 0))
        if si == 7:
            yx = lerp(7.5, 6.2, ease(min(1, t/1.2)))
            S.shadow((yx, 0, -3.0), 2.6); S.add((yx, 0, -3.0), _yeti, s=0.72, t=t, mood='calm', carry=t < 1.2)
            if t < 1.2: S.add((yx, 8.3, -2.9), _sm, s=0.58, scarf=(120,200,120))
            else: S.shadow((6.0, 0, -4.0), 0.9); S.add((6.0, 0, -4.0), _sm, s=0.95, scarf=(120,200,120))
            S.add((-6.0, 0, 3.0), _pine, s=1.2)
            kid(S, (-4.4, 0, 3.6), t, 1.05, anim='idle', mood='shock', phase=0.3, look=1, **IVY)
            snowfall(S, t)
        else:
            # town behind the wall, warm
            for i, x in enumerate((-14, -5, 5, 14)):
                S.add((x, 0, -16), _sh, wall=WALLS[i], warm=True)
                for sg in (-1, 1): S.glow((x+sg*1.9, 2.5, -15.5), 3.0, (255,200,110), 0.9)
            for j in range(26):
                q = (t*1.6+j*0.37) % 1.0; yy = 1.0+(j % 6)*0.9
                xx = -16+(j % 4)*0.3; zz = lerp(9, -3.2, q)
                if zz > -3.6: S.add((xx+j*1.3, yy, zz), _windline, L=1.5)
            snowfall(S, t, 120, wind=0.8)
            S.shadow((10.5, 0, 2.0), 2.6); S.add((10.5, 0, 2.0), _yeti, s=0.6, t=t, mood='happy', arms='push')
            kid(S, (-3.0, 0, -6.5), t, 0.9, anim='cheer', mood='joy', phase=0.3, **IVY)
        return S, snow_sky(T, storm), 'snow'
    if si == 8:
        sh = 0.14*math.sin(t*40)*math.exp(-t*0.8)
        S = mk((sh, 2.8, 11.0), (0, 3.0, 0), t, storm=0.8); S.ground(ground_fn(False))
        S.shadow((2.6, 0, -1.0), 2.6); S.add((2.6, 0, -1.0), _yeti, s=0.65, t=t, mood='calm', arms='hug')
        kid(S, (-1.0, 0, 1.8), t, 1.1, anim='hands', mood='scared', phase=0.3, **IVY)
        snowfall(S, t, 160, wind=1.4, speed=2.0)
        for j in range(20):
            q = (t*2.2+j*0.13) % 1.0; S.add((lerp(-12, 12, q), 0.6+(j % 7)*1.1, -3+(j % 5)*2.0), _windline, L=1.6)
        return S, snow_sky(T, 1.0), 'snow'
    if si in (10, 11):
        S = mk((lerp(-0.8, 0.8, ease(p)), 2.6, lerp(12.0, 10.5, ease(p))), (0, 3.6, 0), t); S.ground(ground_fn(False))
        S.hills([(-100, (40,52,96), 26, 1), (-82, (60,74,124), 18, 2)])
        for i, x in enumerate(range(-12, 13, 3)):
            S.add((x, 0, -7.0), _sm, s=0.85, scarf=[(220,60,70), (70,150,230), (250,200,60), (120,200,120), (200,110,220)][i % 5], tiny=(i % 2 == 0))
        S.shadow((2.6, 0, -1.0), 2.6); S.add((2.6, 0, -1.0), _yeti, s=0.68, t=t, mood='happy', tear=(si == 11 and t > 1.0), arms='wave' if si == 10 else 'down')
        if si == 10:
            kid(S, (-1.8, 0, 2.0), t, 1.1, anim='cheer', mood='joy', phase=0.3, **IVY)
            hearts(S, 1.0, 7.5, 0.0, t, 4)
        else:
            kid(S, (-3.6, 0, 2.4), t, 1.1, anim='point', mood='joy', phase=0.3, fx=1, **IVY)
            g = ease(min(1, t/1.0))
            S.shadow((-1.2, 0, 2.2), 0.7*g+0.01); S.add((-1.2, 0, 2.2), _sm, s=0.75*g+0.01, scarf=(240,120,170), tiny=True)
            if t > 1.0: sparkle(S, (-1.2, 2.0, 2.3), (t-1.0)*0.8, col=(255,236,180)); hearts(S, 2.6, 8.2, -0.5, t, 3)
        snowfall(S, t, 60)
        return S, snow_sky(T), 'snow'
    # 12 invite inside
    S = mk((0, 2.8, lerp(12.0, 10.5, ease(p))), (0, 3.4, -2), t); S.ground(ground_fn(False))
    S.hills([(-100, (40,52,96), 26, 1)])
    S.add((-1.0, 0, -6.0), _sh, wall=(200,112,104), warm=True); S.glow((-1.0, 1.0, -5.6), 3.5, (255,200,110), 1.0)
    for sg in (-1, 1): S.glow((-1.0+sg*1.9, 2.5, -5.5), 3.0, (255,200,110), 0.9)
    S.shadow((4.0, 0, -2.0), 2.6); S.add((4.0, 0, -2.0), _yeti, s=0.62, t=t, mood='happy', arms='wave')
    kid(S, (-1.0, 0, -1.0), t, 1.0, anim='wave', mood='joy', phase=0.3, **IVY)
    snowfall(S, t, 60)
    return S, snow_sky(T), 'snow'

def frame(si, t, p): return frame_generic(__import__(__name__), si, t, p)
def ending(img, t): poll(img, t)
TESTPTS = [(0, 2.0), (1, 1.2), (2, 1.6), (3, 1.2), (4, 1.6), (5, 1.4), (6, 1.4), (7, 0.6), (7, 2.2), (8, 1.2), (9, 2.0), (10, 1.6), (11, 2.0), (12, 2.0)]

def audio():
    A = Audio(__import__(__name__)); S_ = START; tot = A.total
    k = ar(tot); wind = lp(A.rng.standard_normal(len(k)), 600)*0.05*(0.7+0.3*np.sin(k*0.5))
    A.sfx += wind
    MB = [659.3, 784, 880, 988, 1175, 1318]
    pats = [[0,-1,2,-1,3,-1,2,-1,1,-1,2,-1,0,-1,-1,-1], [3,-1,4,-1,3,-1,2,-1,3,-1,2,-1,1,-1,0,-1]]
    groove(A, 0, S_[4], MB, [110, 87.3, 98, 82.4], 96, pats, v=0.09, drums=False, sub_v=0.2)
    for i, ts in enumerate(np.arange(0.2, S_[4], 0.42)): A.put(A.mus, bell(MB[[0,2,4,2,1,3][i % 6]], 0.8, 0.05), ts)
    tension(A, S_[4], S_[7]+0.5)
    for st_ in (0.5, 1.3, 2.1): thud(A, S_[4]+st_, 0.8)
    for q in range(6): thud(A, S_[5]+0.3+q*0.5, 0.35)
    for f in (220, 277, 330): A.put(A.mus, pad(f, DUR[7]+0.5, 0.06), S_[7])
    k = ar(DUR[8]+DUR[9]*0.6); A.put(A.sfx, lp(A.rng.standard_normal(len(k)), 1200)*np.minimum(1, k*3)*0.45*np.exp(-np.maximum(0, k-DUR[8])*1.5), S_[8])
    tension(A, S_[8], S_[9], 61.7, 0.18)
    groove(A, S_[9], tot, [523.3, 587.3, 659.3, 784, 880, 1046.5], [65.4, 87.3, 98, 65.4], 112,
           [[0,-1,2,-1,3,-1,4,-1,5,-1,4,-1,3,-1,2,-1], [3,-1,4,-1,5,-1,4,-1,3,-1,2,-1,0,-1,2,-1]], v=0.11)
    for j, f in enumerate((784, 988, 1175, 1568)): ding(A, S_[11]+1.0+j*0.1, f, 0.18)
    cheer(A, S_[10]+0.2, 1.8)
    finish_audio(A, f"{V3}/snow_mix.wav")

if __name__ == "__main__": main(__import__(__name__))
