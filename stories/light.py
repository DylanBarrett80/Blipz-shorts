import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'engine'))
from common3 import *
from common3 import _fn, _char, _tag, _dot, _star, _heart, _big
from light_script import SCRIPT
NAME = 'light'
CAPS = [l for l, _ in SCRIPT]
CAPS[3] = "At 11:59, he flipped the switch."
HOT = {"lighthouse", "dark", "broken.", "not.", "hid", "switch.", "black.", "glow.", "giant", "light.", "lost.", "bright.", "them.", "secret?", "11:59,"}
DUR = durations(NAME, 12, [4.3, 3.0, 2.7, 3.0, 2.4, 2.4, 3.0, 3.4, 3.8, 3.9, 2.6, 3.6])
START = list(np.cumsum([0]+DUR[:-1]))
NORA = dict(shirt=(240,190,70), hat=None, hair=(150,70,40))
_lh = _fn(draw_lighthouse); _cliff = _fn(draw_cliff); _wave = _fn(draw_wave); _whale = _fn(draw_whale); _keeper = _fn(draw_keeper); _lever = _fn(draw_lever); _stairs = _fn(draw_stairs); _boat = _fn(draw_boat)
def _clock(d, x, y, k, mina=0.0, houra=0.0): draw_clock(d, x, y, k, mina, houra, 1.4)
def _house(d, x, y, k, **kw): draw_house(d, x, y, k, **kw)
def _cover(d, x, y, k, col=(30,40,80), w=8.0, h=6.0):
    d.rectangle([x-w*k, y, x+w*k, y+h*k], fill=col)
def _ring(d, x, y, k, r=1.0, col=(150,240,250)):
    d.ellipse([x-r*k, y-r*0.3*k, x+r*k, y+r*0.3*k], outline=col, width=max(2, int(k*0.07)))

LH = (-6.0, 0, -9.0)
def sea_ground(glow=0.0, dark=0.0):
    def fn(cx, cz, par):
        if cz < -5.5 and not (cx < -2 and cz > -14):
            c = lerpc((40,58,110), (14,18,40), dark)
            g = glow*max(0.0, 1-math.hypot(cx-3, (cz+22)*0.6)/14)
            c = lerpc(c, (70,210,220), g)
            return c if par else shd(c, 0.95)
        c = lerpc((86,130,96), (30,44,40), dark)
        return c if par else shd(c, 0.94)
    return fn
def coast(S, t, dark=0.0, glow=0.0, on=1.0, town=True):
    S.hills([(-110, lerpc((60,50,110), (16,16,40), dark), 20, 4)])
    S.ground(sea_ground(glow, dark), size=2.0, n=24)
    for j in range(7): S.add((0, 0.05, -8-j*3.2), _wave, t=t, L=60, crest=lerpc((150,180,230), (50,70,110), dark) if glow < 0.3 else (160,250,250), ph=j)
    S.add(LH, _lh, on=on, t=t)
    if on > 0.5: S.glow((LH[0], 16.5, LH[2]), 4.5, (255,240,180), 0.9*on)
    if town:
        for i, (x, z) in enumerate(((-12, -3), (-15, -8), (-10, 3))):
            S.add((x, 0, z), _house, w=5, h=3.8, wall=[(200,112,104), (116,148,208), (214,184,124)][i], roof=(70,60,90), warm=True)
            for sg in (-1, 1): S.glow((x+sg*1.6, 2.3, z+0.5), 2.2, (255,200,110), 0.75*(1-dark*0.5))
    S.add((8, 0, -20), _boat, t=t)
def mk(cam, tgt, t, dark=0.0):
    return Scene(cam, tgt, t, amb=lerpc((200,186,236), (160,170,220), dark), haze=lerpc((90,80,140), (14,16,40), dark), rain=0.0)

def build(si, t, p):
    T = START[si]+t
    if si == 0:
        a = lerp(-0.3, 0.25, ease(p)); S = mk((math.sin(a)*15, 5.0, math.cos(a)*15), (-2, 5.0, -6), t)
        on = 0.0 if 2.6 < t < 3.6 else 1.0
        coast(S, t, on=on, dark=0.6*(1-on)); S.beam = ((LH[0], 16.5, LH[2]), 0.3+t*1.2, on)
        kid(S, (1.5, 0, 2.5), t, 1.1, anim='idle', mood='shock' if t > 2.6 else 'calm', phase=0.3, look=-1, **NORA)
        return S, sea_sky(T, dark=0.6*(1-on)), 'sea'
    if si == 1:
        S = mk((0.6, 2.8, lerp(10.5, 9.0, ease(p))), (-1, 2.6, -2), t); coast(S, t, town=False)
        S.beam = ((LH[0], 16.5, LH[2]), 0.3+T*1.2, 1.0)
        S.shadow((-2.4, 0, 0.0), 0.9); S.add((-2.4, 0, 0.0), _keeper, s=1.25, t=t, anim='wave' if t < 1.2 else 'idle', mood='happy')
        kid(S, (1.6, 0, 1.0), t, 1.1, anim='idle', mood='calm' if t < 1.3 else 'focus', phase=0.3, fx=-1, **NORA)
        if t > 1.4: S.add((1.6, 5.4, 1.1), _big, text="?!", s=0.7, col=(255,236,140))
        return S, sea_sky(T), 'sea'
    if si in (2, 3, 10):
        S = Scene((0, 3.0, lerp(13.5, 12.0, ease(p))), (0, 3.2, 0), t, amb=(220,196,180), haze=(60,40,50), rain=0.0)
        S.ground(lambda cx, cz, par: (120,86,64) if par else (110,78,58), size=2.0, n=10)
        on = 1.0
        if si == 3: on = 0.0 if t > 1.6 else 1.0
        if si == 10: on = 0.0 if t > 1.3 else 1.0
        S.add((0, 0, -6), _fn(lambda d, x, y, U: d.rectangle([x-12*U, y-14*U, x+12*U, y], fill=(82,62,70))))
        for wx in (-5.5, 5.5): S.add((wx, 5.0, -5.9), _fn(lambda d, x, y, U: (rr(d, x-1.8*U, y-3*U, x+1.8*U, y, 0.2*U, (24,26,60), max(3, int(U*0.06)), shade=False, gloss=False))))
        S.add((0, 4.0, -4.5), _fn(lambda d, x, y, U, on=on: (rr(d, x-2.0*U, y-3.6*U, x+2.0*U, y, 0.5*U, lerpc((60,60,90), (255,244,190), on), max(3, int(U*0.06)), shade=False))))
        if on > 0.5: S.glow((0, 6.0, -4.4), 6.0, (255,240,180), 0.9)
        S.add((3.6, 0, -1.6), _lever, s=1.3, on=on)
        if si == 3: S.add((-5.0, 8.4, -4.0), _clock, mina=lerp(-0.6, 0.0, min(1, t/1.6)), houra=-0.1)
        if si == 2:
            S.add((-4.6, 0, 1.5), _stairs, n=6, s=1.1)
            kid(S, (-3.6, 0.9, 1.6), t, 1.0, anim='idle', mood='focus', phase=0.3, look=1, shadow=False, **NORA)
            S.shadow((0.6, 0, -1.0), 0.9); S.add((0.6, 0, -1.0), _keeper, s=1.2, t=t, anim='idle', mood='calm')
        if si == 3:
            S.shadow((0.6, 0, -1.0), 0.9); S.add((0.6, 0, -1.0), _keeper, s=1.2, t=t, anim='reach' if t > 1.2 else 'idle', mood='calm')
            kid(S, (-3.8, 0, 1.8), t, 1.0, anim='idle', mood='shock' if t > 1.6 else 'focus', phase=0.3, look=1, **NORA)
        if si == 10:
            S.shadow((0.2, 0, -0.6), 0.9); S.add((0.2, 0, -0.6), _keeper, s=1.2, t=t, anim='reach', mood='happy')
            kid(S, (4.9, 0, 0.6), t, 1.0, anim="reach", mood="joy", phase=0.3, fx=-1, **NORA)
            if t > 1.3: hearts(S, 2.6, 7.5, 0, t, 3)
        return S, gradient((40,30,50), (90,64,70)), 'warmin'
    if si == 4:
        S = mk((0, 5.0, 15.0), (-1, 4.0, -8), t, dark=1.0); coast(S, t, dark=1.0, on=0.0)
        kid(S, (1.5, 0, 3.0), t, 1.1, anim='idle', mood='scared', phase=0.3, **NORA)
        return S, sea_sky(T, dark=1.0), 'sea'
    if si in (5, 6, 7, 8, 9):
        glow = {5: ease(min(1, t/1.6)), 6: 1.0, 7: 1.0, 8: 0.4, 9: 1.0}[si]
        dark = 0.0 if si == 8 else 1.0
        cam = {5: ((0, 5.0, 15.0), (0, 3.0, -10)), 6: ((1.0, 3.2, 12.0), (2, 4.5, -12)), 7: ((lerp(1, 3, ease(p)), 4.0, 13.0), (4, 4.0, -14)),
               8: ((2, 5.0, 14.0), (4, 4.0, -14)), 9: ((lerp(1, 2, ease(p)), 4.0, 13.5), (3, 4.0, -14))}[si]
        S = mk(cam[0], cam[1], t, dark=dark*0.9); coast(S, t, dark=dark, glow=glow, on=1.0 if si == 8 else 0.0)
        if si == 8: S.beam = ((LH[0], 16.5, LH[2]), 0.25+0.15*math.sin(t*1.5), 1.0)
        mom = (1.5, 0, -17.0)
        if si == 5:
            for j in range(6):
                a = j*1.1+t*0.8; S.add((3+math.cos(a)*5, 0.1, -20+math.sin(a)*3), _ring, r=1.0+(t*0.8+j*0.3) % 1.5)
        if si >= 6:
            rise = ease(min(1, t/1.6)) if si == 6 else 1.0
            S.add((mom[0], -3.5+rise*5.0, mom[2]), _whale, s=1.9, t=t, glow=1.0 if si != 8 else 0.5, mood='happy' if si == 9 and t > 1.6 else 'sad')
            S.add((mom[0], 0.0, mom[2]+1.2), _cover, col=lerpc((40,58,110), (40,140,160), glow), w=14, h=5)
            S.glow((mom[0], 2.0, mom[2]), 10, (90,230,240), 0.55 if si != 8 else 0.2)
        if si in (7, 8, 9):
            bx = {7: 10.0, 8: 10.0+0.6*math.sin(t*2), 9: lerp(10.0, 6.5, ease(min(1, t/2.2)))}[si]
            bz = -11.0 if si != 9 else lerp(-11, -15, ease(min(1, t/2.2)))
            S.add((bx, 0.9, bz), _whale, s=2.0, baby=True, t=t, glow=1.0 if si != 8 else 0.3, mood='happy' if si == 9 and t > 2.2 else ('closed' if si == 8 else 'sad'))
            S.add((bx, 0.0, bz+0.6), _cover, col=lerpc((40,58,110), (40,140,160), glow), w=5, h=3)
            S.glow((bx, 1.2, bz), 3.5, (120,240,250), 0.6 if si != 8 else 0.15)
            if si == 9 and t > 2.2: hearts(S, (bx+mom[0])/2, 7.0, -18, t, 4)
            if si == 8: S.add((bx+1.2, 4.0, bz), _big, text="?", s=0.6, col=(200,240,255))
        if si in (6, 9):
            kid(S, (-2.5, 0, 3.0), t, 1.1, anim='idle' if si == 6 else 'cheer', mood='shock' if si == 6 else 'joy', phase=0.3, **NORA)
            if si == 9: S.shadow((-4.2, 0, 2.0), 0.9); S.add((-4.2, 0, 2.0), _keeper, s=1.2, t=t, anim='idle', mood='happy')
        return S, sea_sky(T, dark=dark, glow=glow*0.8), 'sea'
    # 11: secret
    S = mk((1.0, 3.6, lerp(13.5, 12.0, ease(p))), (2, 3.6, -8), t, dark=1.0); coast(S, t, dark=1.0, glow=1.0, on=0.0, town=False)
    S.add((2.0, 1.4, -18), _whale, s=1.9, t=t, glow=1.0, mood='happy'); S.add((7.5, 0.9, -15), _whale, s=2.0, baby=True, t=t, glow=1.0, mood='happy')
    S.add((4.0, 0.0, -14.2), _cover, col=(40,140,160), w=16, h=5); S.glow((3.0, 2.0, -17), 11, (90,230,240), 0.6)
    kid(S, (-2.4, 0, 2.5), t, 1.25, anim='point', mood='smug', phase=0.3, fx=1, **NORA)
    return S, sea_sky(T, dark=1.0, glow=0.8), 'sea'

def frame(si, t, p): return frame_generic(__import__(__name__), si, t, p)
def ending(img, t): poll(img, t)
TESTPTS = [(0, 1.5), (0, 3.0), (1, 1.6), (2, 1.2), (3, 2.0), (4, 1.2), (5, 1.6), (6, 1.8), (7, 2.0), (8, 2.0), (9, 2.8), (10, 1.8), (11, 2.0)]

def audio():
    A = Audio(__import__(__name__)); S_ = START; tot = A.total
    k = ar(tot); waves = lp(A.rng.standard_normal(len(k)), 900)*0.08*(0.55+0.45*np.sin(k*0.9)**2)
    A.sfx += waves
    D = [587.3, 659.3, 698.5, 784, 880, 1046.5]
    groove(A, 0, S_[3], D, [73.4, 98, 87.3, 65.4], 88, [[0,-1,-1,2,-1,-1,4,-1,3,-1,-1,1,-1,-1,0,-1], [2,-1,-1,4,-1,-1,5,-1,4,-1,-1,3,-1,-1,2,-1]], v=0.08, drums=False, sub_v=0.18)
    for i in range(12): ding(A, S_[3]+i*0.12, 1800, 0.04) if i < 8 else None
    k = ar(0.3); A.put(A.sfx, lp(A.rng.standard_normal(len(k)), 400)*np.exp(-k*20)*0.6, S_[3]+1.6)
    tension(A, S_[3]+1.4, S_[6]+0.4, 61.7, 0.14)
    riser(A, S_[5], DUR[5]+DUR[6]*0.6, 0.25)
    for f in (293.7, 370, 440, 587.3): A.put(A.mus, pad(f, DUR[6]+DUR[7]+0.5, 0.06), S_[6])
    for j in range(3):
        k = ar(2.2); A.put(A.sfx, np.sin(2*np.pi*(180+60*np.sin(k*2.5))*k)*np.minimum(1, k*3)*np.exp(-k*1.2)*0.18, S_[6]+0.6+j*2.4)
    k = ar(1.6); A.put(A.sfx, np.sin(2*np.pi*(380+90*np.sin(k*3))*k)*np.minimum(1, k*4)*np.exp(-k*1.6)*0.12, S_[7]+1.2)
    groove(A, S_[9], tot, [523.3, 587.3, 659.3, 784, 880, 1046.5], [65.4, 87.3, 98, 65.4], 104,
           [[0,-1,2,-1,3,-1,4,-1,5,-1,4,-1,3,-1,2,-1], [3,-1,4,-1,5,-1,4,-1,3,-1,2,-1,0,-1,2,-1]], v=0.1)
    for j, f in enumerate((784, 988, 1175, 1568)): ding(A, S_[9]+2.2+j*0.1, f, 0.16)
    k = ar(0.3); A.put(A.sfx, lp(A.rng.standard_normal(len(k)), 400)*np.exp(-k*20)*0.6, S_[10]+1.3)
    finish_audio(A, f"{V3}/light_mix.wav")

if __name__ == "__main__": main(__import__(__name__))
