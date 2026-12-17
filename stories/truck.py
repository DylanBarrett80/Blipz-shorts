import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'engine'))
from common3 import *
from common3 import _fn, _char, _tag, _dot, _star, _heart, _big
from truck_script import SCRIPT
NAME = 'truck'
CAPS = [l for l, _ in SCRIPT]
HOT = {"ice", "cream", "noon.", "driver.", "perfect.", "melted.", "chased", "woods.", "peeked", "dragon.", "bite.", "fast.", "smoke", "ever.", "flavor"}
DUR = durations(NAME, 13, [4.0, 2.7, 3.2, 2.4, 2.6, 3.2, 2.6, 3.4, 2.6, 2.8, 3.6, 2.8, 3.8])
START = list(np.cumsum([0]+DUR[:-1]))
ZOE = dict(shirt=(250,120,160), hat='cap', hatcol=(80,170,240), hair=(60,40,30))
KIDS = [dict(shirt=(120,200,120), hat='beanie', hatcol=(250,200,60), hair=(235,200,90)), dict(shirt=(150,120,230), hat=None, hair=(40,35,45)), dict(shirt=(250,170,70), hat='cap', hatcol=(220,60,70), hair=(180,80,50))]
_truck = _fn(draw_truck); _dragon = _fn(draw_dragon); _cone = _fn(draw_cone); _bush = _fn(draw_bush2); _stree = _fn(draw_sumtree); _spr = _fn(draw_sprinkler)
def _house(d, x, y, k, **kw): draw_house(d, x, y, k, **kw)
def _fence(d, x, y, k, L=5.0): draw_fence(d, x, y, k, L)
def _heat(d, x, y, k, t=0.0):
    for j in range(3):
        pts = [(x+(j-1)*0.8*k+0.15*k*math.sin(i*1.3+t*8), y-i*0.25*k) for i in range(8)]
        d.line(pts, fill=(255,236,190), width=max(2, int(k*0.06)))
def _clocktag(d, x, y, k): nametag(d, x, y, k*1.3, "12:00", (255,236,140))
def _bill(d, x, y, k):
    rr(d, x-0.4*k, y-0.22*k, x+0.4*k, y+0.22*k, 0.05*k, (130,210,130), max(2, int(k*0.04)), shade=False, gloss=False)
    d.ellipse([x-0.12*k, y-0.12*k, x+0.12*k, y+0.12*k], outline=(60,130,70), width=max(2, int(k*0.04)))
def _puddle(d, x, y, k, s=1.0, col=(250,170,200)): k = k*s; d.ellipse([x-1.0*k, y-0.25*k, x+1.0*k, y+0.25*k], fill=col, outline=OL)
def _scoop(d, x, y, k, s=1.0, col=(250,170,200)): k = k*s; ell(d, x-0.45*k, y-0.45*k, x+0.45*k, y+0.45*k, col, max(2, int(k*0.05)))

def street_ground(cx, cz, par):
    if -1.5 < cz < 4.5: return (120,124,138) if par else (112,116,130)
    if 4.5 <= cz < 6.5 or -3.5 < cz <= -1.5: return (214,210,204) if par else (204,200,196)
    return (120,200,96) if par else (112,190,90)
def woods_ground(cx, cz, par):
    if abs(cx-0.2*cz) < 2.4: return (196,166,120) if par else (186,156,112)
    return (90,170,80) if par else (84,160,74)
def street(S, t):
    S.hills([(-100, (150,200,150), 20, 1), (-80, (120,190,130), 12, 2)])
    S.ground(street_ground, size=2.0, n=24)
    for i, x in enumerate((-20, -11, -2, 7, 16, 25)):
        S.add((x, 0, -10), _house, w=6, h=4.2, wall=[(250,190,190), (190,220,250), (250,230,160), (190,240,200), (230,200,250), (250,210,170)][i], roof=[(200,90,90), (90,120,200), (220,150,70), (80,160,110), (150,100,200), (210,120,80)][i], warm=False)
        S.add((x, 0, -5.5), _fence, L=5.5)
    for x in (-24, -15, 11.5, 20): S.add((x, 0, -7), _stree, s=1.1)
    for x in (-6, 2.5): S.add((x, 0, -6.6), _bush)
    S.add((5, 0, -7.5), _spr, t=t)
def woods(S, t):
    S.hills([(-100, (110,170,120), 22, 1), (-80, (90,150,100), 14, 2)])
    S.ground(woods_ground, size=2.0, n=24)
    for (x, z, s_, c) in ((-7, -2, 1.4, (80,160,80)), (6.5, -4, 1.5, (70,150,90)), (-9, -10, 1.7, (90,170,90)), (9, -12, 1.6, (80,160,80)), (-5, -16, 1.8, (70,150,80)), (4, -20, 1.9, (80,160,90)), (-11, 3, 1.3, (90,170,90)), (11, 2, 1.3, (80,160,80)), (-14, -6, 1.6, (70,150,90)), (14, -7, 1.6, (90,170,90))):
        S.add((x, 0, z), _stree, s=s_, col=c)
    for x, z in ((-4.5, 1), (4.8, -0.5), (-6, -7), (6, -9)): S.add((x, 0, z), _bush, col=(70,150,80))
def mk(cam, tgt, t, woodsy=False):
    return Scene(cam, tgt, t, amb=(255,250,240) if not woodsy else (236,250,230), haze=(200,230,250) if not woodsy else (180,220,190), rain=0.0)

def build(si, t, p):
    T = START[si]+t
    if si == 0:
        tx = lerp(-4, 8, p); a = lerp(-0.25, 0.2, ease(p)); S = mk((tx-3+math.sin(a)*15, 3.6, math.cos(a)*15), (tx-3.5, 2.6, 0), t); street(S, t); S.shadow((tx, 0, 1.5), 3.6, 0.35); S.add((tx, 0, 1.5), _truck, t=t, fx=1, bounce=0.03, music=True)
        for j, kd in enumerate(KIDS):
            kx = tx-6.0-j*2.1; kid(S, (kx, 0, 4.8+(j % 2)*0.6), t, 0.95, anim='run', mood='joy', phase=j*1.3, fx=1, **kd)
            S.add((kx+1.4, 2.2, 4.9+(j % 2)*0.6), _bill)
        S.add((tx, 8.2, 1.6), _clocktag)
        return S, summer_sky(T), 'sum'
    if si == 1:
        S = mk((1.0, 2.6, lerp(10.0, 8.6, ease(p))), (2.0, 2.6, 0), t); street(S, t)
        S.shadow((0, 0, 0.5), 3.6, 0.35); S.add((0, 0, 0.5), _truck, t=t, fx=1)
        S.add((4.5, 5.6, 0.6), _big, text="?", s=1.0+0.1*math.sin(t*6), col=(255,236,140))
        for j, kd in enumerate(KIDS[:2]):
            kid(S, (4.4+j*2.0, 0, 3.6), t, 1.05, anim='idle', mood='focus', phase=j, fx=1, look=1, back=True, **kd)
        return S, summer_sky(T), 'sum'
    if si == 2:
        S = mk((0, 2.8, lerp(9.0, 7.8, ease(p))), (0, 2.6, 1.0), t); street(S, t)
        S.add((-7, 0, -2), _truck, t=t, fx=1)
        kid(S, (0, 0, 2.5), t, 1.35, anim='hands', mood='joy', phase=0.3, **ZOE)
        S.add((1.6*1.35+0.1, 1.85*1.35+0.3, 2.6), _cone, s=1.2)
        if t > 0.6: sparkle(S, (2.2, 4.0, 2.65), ((t-0.6)*0.8) % 1.0, col=(255,240,200))
        for j in range(3): S.add((-3.5+j*3.5, 0.3, 0.5), _heat, t=t+j)
        S.add((-3.6, 7.0, 1.0), _big, text="HOT!", s=0.55, col=(255,150,90))
        return S, summer_sky(T), 'sum'
    if si == 3:
        S = mk((lerp(-6, 4, p), 3.0, 12.5), (lerp(-4, 6, p), 2.4, 0.5), t); street(S, t)
        tx = lerp(2, 13, p); S.shadow((tx, 0, 1.0), 3.6, 0.35); S.add((tx, 0, 1.0), _truck, t=t, fx=1, bounce=0.03)
        zx = lerp(-6, 6, p); kid(S, (zx, 0, 4.0), t, 1.15, anim='run', mood='focus', phase=0.3, fx=1, **ZOE)
        for j in range(4): S.add((zx-1.3-j*0.6, 0.3+0.1*j, 4.05), _dot, size=0.15-0.025*j, col=(230,220,210))
        return S, summer_sky(T), 'sum'
    if si == 4:
        S = mk((0.5, 3.0, 13.0), (0, 2.6, -6), t, woodsy=True); woods(S, t)
        tz = lerp(2, -14, ease(p)); tx = 0.2*tz
        S.shadow((tx, 0, tz), 3.6, 0.35); S.add((tx, 0, tz), _truck, t=t, fx=1, bounce=0.04)
        kid(S, (-3.0, 0, 5.0), t, 1.1, anim='idle', mood='shock', phase=0.3, look=1, **ZOE)
        return S, summer_sky(T), 'sum'
    if si == 5:
        S = mk((lerp(-2, -0.5, ease(p)), 2.6, 11.0), (0, 2.6, -2), t, woodsy=True); woods(S, t)
        S.shadow((1.0, 0, -3.0), 3.6, 0.35); S.add((1.0, 0, -3.0), _truck, t=t, fx=1, door=1.0)
        S.glow((1.0, 3.0, -2.9), 4.0, (255,220,150), 0.7)
        S.add((-3.4, 0, 1.0), _stree, s=1.2, col=(80,160,80))
        kid(S, (-2.4, 0, 1.4), t, 1.1, anim='idle', mood='focus', phase=0.3, look=1, **ZOE)
        return S, summer_sky(T), 'sum'
    if si in (6, 7, 8, 9, 10):
        cam = {6: ((0, 3.0, lerp(9.0, 7.0, ease(p))), (0.8, 3.0, -1.5)), 7: ((0.5, 3.4, 7.0), (0.8, 3.4, -1.5)), 8: ((0.5, 3.2, 6.8), (0.8, 3.2, -1.5)),
               9: ((0, 3.0, 8.5), (0.5, 3.0, -1.0)), 10: ((0, 3.2, lerp(8.0, 7.0, ease(p))), (0.6, 3.4, -1.5))}[si]
        S = mk(cam[0], cam[1], t, woodsy=True); woods(S, t)
        S.add((1.0, 0, -3.0), _truck, t=t, fx=1, door=1.0); S.glow((1.0, 3.0, -2.9), 4.0, (255,220,150), 0.5)
        dpos = (1.0, 1.9, -2.9)
        if si == 6:
            S.add(dpos, _dragon, s=0.95, t=t, mood='shock' if t > 0.6 else 'happy', wing=1.0)
            kid(S, (-2.6, 0, 1.0), t, 1.1, anim='idle', mood='shock', phase=0.3, look=1, **ZOE)
            if t > 0.5: sparkle(S, (1.0, 4.5, -2.8), (t-0.5)*0.9, col=(255,236,150))
        if si == 7:
            lick = (t % 1.4) < 0.7; melt = min(1.0, max(0.0, (t-0.6)/1.6))
            S.add(dpos, _dragon, s=1.0, t=t, mood='happy' if melt < 0.4 else 'shock', mouth=0.6 if lick else 0.0, fire=0.6 if lick and t > 0.5 else 0.0)
            S.add((dpos[0]-1.3, 3.8, dpos[2]+0.1), _cone, s=0.9, melt=melt)
        if si == 8:
            S.add(dpos, _dragon, s=1.0, t=t, mood='sad', wing=0.2)
            S.add((dpos[0]-1.2, 3.4, dpos[2]+0.1), _fn(lambda d, x, y, U: poly(d, [(x-0.5*U, y-0.3*U), (x+0.5*U, y-0.3*U), (x, y+1.2*U)], (226,170,96), max(2, int(U*0.06)))), s=0.9)
            S.add((dpos[0]-0.6, 1.95, dpos[2]+0.2), _puddle, s=0.8)
        if si == 9:
            fly = ease(min(1.0, max(0.0, (t-0.6)/0.6)))
            S.add(dpos, _dragon, s=1.0, t=t, mood='shock' if t < 1.2 else 'happy', mouth=0.9 if t < 1.25 else 0.0)
            kid(S, (-1.8, 0, 0.4), t, 1.15, anim='reach', mood='focus', phase=0.3, fx=1, **ZOE)
            if t < 1.25: S.add((lerp(0.2, dpos[0], fly), lerp(2.2, 4.4, fly)+0.8*math.sin(math.pi*fly), lerp(0.5, -2.7, fly)), _scoop, s=0.9)
            if 1.2 < t < 2.0: S.add((2.6, 6.2, -2.6), _big, text="GULP!", s=0.5, col=(255,170,200))
        if si == 10:
            S.add(dpos, _dragon, s=1.05, t=t, mood='happy', smoke=1.0, wing=1.0)
            kid(S, (-2.2, 0, 0.6), t, 1.15, anim='cheer', mood='joy', phase=0.3, **ZOE)
            hearts(S, 1.0, 6.6, -2.5, t, 4, 1.0)
        return S, summer_sky(T), 'sum'
    if si == 11:
        S = mk((lerp(-3, 3, p), 3.4, 13.0), (lerp(-3, 3, p), 2.8, 0), t); street(S, t)
        tx = lerp(-6, 6, p); S.shadow((tx, 0, 1.0), 3.6, 0.35); S.add((tx, 0, 1.0), _truck, t=t, fx=1, bounce=0.03, door=1.0, music=True)
        S.add((tx, 1.9, 1.1), _dragon, s=0.8, t=t, mood='happy', wing=0.6)
        S.add((tx+4.4, 2.0, 1.12), _char, s=0.75, t=t, anim='wave', mood='joy', phase=0.3, pants=(60,66,96), **ZOE)
        for j, kd in enumerate(KIDS):
            kid(S, ([-8, 9, 12][j], 0, 5.2), t, 0.95, anim='cheer', mood='joy', phase=j*1.3, **kd)
        return S, summer_sky(T), 'sum'
    S = mk((0, 3.0, lerp(10.0, 8.8, ease(p))), (0, 3.2, 0), t); street(S, t)
    S.add((0.0, 0, -3.5), _truck, t=t, fx=1, door=1.0); S.add((0.0, 1.9, -3.4), _dragon, s=0.9, t=t, mood='happy', cone=True)
    kid(S, (-2.8, 0, 2.0), t, 1.15, anim='hands', mood='joy', phase=0.3, **ZOE)
    S.add((-2.8+1.6*1.15, 1.85*1.15+0.3, 2.1), _cone, s=1.0, flavor=(140,90,60))
    return S, summer_sky(T), 'sum'

def frame(si, t, p): return frame_generic(__import__(__name__), si, t, p)
def ending(img, t):
    chips(img, t, [("Strawberry", (255,190,210)), ("Chocolate", (214,170,140)), ("Mint chip", (180,240,210)), ("Cookie dough", (240,220,180)), ("Spicy?!", (255,170,120)), ("Rainbow", (220,200,255))])
TESTPTS = [(0, 2.0), (1, 1.2), (2, 1.6), (3, 1.2), (4, 1.4), (5, 1.6), (6, 1.2), (7, 1.4), (8, 1.2), (9, 0.9), (9, 1.6), (10, 1.6), (11, 1.4), (12, 2.0)]

def audio():
    A = Audio(__import__(__name__)); S_ = START; tot = A.total
    k = ar(tot); A.sfx += lp(A.rng.standard_normal(len(k)), 500)*0.02
    jingle = [784, 880, 988, 1175, 1319, 1568]
    jp = [0, 2, 4, 2, 5, 4, 2, 0, 1, 3, 5, 3, 4, 2, 1, -1]
    for i, ts in enumerate(np.arange(0.1, S_[3], 0.24)):
        ix = jp[i % 16]
        if ix >= 0: A.put(A.mus, bell(jingle[ix], 0.5, 0.07), ts)
    groove(A, 0, S_[4], [523.3, 587.3, 659.3, 784, 880, 1046.5], [65.4, 87.3, 98, 65.4], 116, [[0,-1,2,-1,3,-1,4,-1,5,-1,4,-1,3,-1,2,-1]], v=0.05)
    tension(A, S_[4], S_[6]+0.3, 82.4, 0.12)
    for q in range(10): k = ar(0.1); A.put(A.sfx, lp(A.rng.standard_normal(len(k)), 300)*np.exp(-k*30)*0.3, S_[3]+q*0.22)
    k = ar(0.7); A.put(A.sfx, lp(2*((60+30*np.sin(k*9))*k % 1.0)-1, 500)*np.minimum(1, k*10)*np.exp(-k*2)*0.25, S_[4]+0.2)
    for j, f in enumerate((784, 988, 1175, 1568, 1976)): ding(A, S_[6]+0.5+j*0.08, f, 0.18)
    for q in (0.6, 2.0): k = ar(0.6); A.put(A.sfx, lp(A.rng.standard_normal(len(k)), 900)*np.minimum(1, k*8)*np.exp(-k*3)*0.35, S_[7]+q)
    for i, f in enumerate((440, 415, 392, 370)): A.put(A.mus, pluck(f, 0.9, 0.08), S_[8]+0.2+i*0.45)
    pop(A, S_[9]+1.2, 0.5)
    for j, f in enumerate((1175, 1568, 1976)): ding(A, S_[10]+0.3+j*0.12, f, 0.2)
    groove(A, S_[10], tot, [523.3, 587.3, 659.3, 784, 880, 1046.5], [65.4, 87.3, 98, 65.4], 120,
           [[0,-1,2,-1,3,-1,4,-1,5,-1,4,-1,3,-1,2,-1], [3,-1,4,-1,5,-1,4,-1,3,-1,2,-1,0,-1,2,-1]], v=0.11)
    cheer(A, S_[11]+0.2, 2.2)
    finish_audio(A, f"{V3}/truck_mix.wav")

if __name__ == "__main__": main(__import__(__name__))
